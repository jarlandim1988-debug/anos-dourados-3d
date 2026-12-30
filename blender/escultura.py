"""Ferramentas de escultura: formas por função de distância (SDF), malha, redução e normais.

Unidades de escultura: centímetros, com eixos (x = lado, f = frente, z = cima).
Na hora de virar objeto do Blender: (x, f, z) cm -> (x, -f, z) m, ou seja, o personagem olha para -Y.
"""
import numpy as np, bpy, bmesh
from skimage.measure import marching_cubes

F = np.float32


# ---------- primitivas ----------
def _a(v):
    return np.asarray(v, F)


def comp(p):
    return np.sqrt(np.einsum('...i,...i->...', p, p))


def esf(P, c, r):
    return comp(P - _a(c)) - r


def rotmat(rx=0, ry=0, rz=0):
    """Rotação em graus em torno de x (lado), f (frente) e z (cima)."""
    a, b, c = np.radians([rx, ry, rz])
    X = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    Y = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Z = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return (Z @ Y @ X).astype(F)


def local(P, c, rot=None):
    q = P - _a(c)
    return q if rot is None else q @ rot  # equivale a R^T q


def elip(P, c, r, rot=None):
    q, r = local(P, c, rot), _a(r)
    k0 = comp(q / r)
    k1 = comp(q / (r * r))
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)


def caixa(P, c, b, r=0., rot=None):
    q = np.abs(local(P, c, rot)) - (_a(b) - r)
    return comp(np.maximum(q, 0)) + np.minimum(q.max(-1), 0) - r


def capsula(P, a, b, r):
    a, b = _a(a), _a(b)
    pa, ba = P - a, b - a
    h = np.clip(pa @ ba / (ba @ ba), 0, 1)
    return comp(pa - h[..., None] * ba) - r


def cone(P, a, b, r1, r2):
    """Cone arredondado de a (raio r1) até b (raio r2)."""
    a, b = _a(a), _a(b)
    ba = b - a
    l2 = ba @ ba
    rr = r1 - r2
    a2 = l2 - rr * rr
    il2 = 1 / l2
    pa = P - a
    y = pa @ ba
    z = y - l2
    w = pa * l2 - y[..., None] * ba
    x2 = np.einsum('...i,...i->...', w, w)
    y2, z2 = y * y * l2, z * z * l2
    k = np.sign(rr) * rr * rr * x2
    d = (np.sqrt(np.maximum(x2 * a2 * il2, 0)) + y * rr) * il2 - r1
    m1 = np.sign(z) * a2 * z2 > k
    m2 = np.sign(y) * a2 * y2 < k
    d = np.where(m2, np.sqrt(x2 + y2) * il2 - r1, d)
    return np.where(m1, np.sqrt(x2 + z2) * il2 - r2, d).astype(F)


def caminho(P, pts, raios, k=0.0):
    """Cadeia de cones por vários pontos (tubo afinado)."""
    d = None
    for i in range(len(pts) - 1):
        e = cone(P, pts[i], pts[i + 1], raios[i], raios[i + 1])
        d = e if d is None else (np.minimum(d, e) if k == 0 else smin(d, e, k))
    return d


def toro(P, c, R, r, rot=None, esc=(1, 1)):
    q = local(P, c, rot)
    u = np.sqrt((q[..., 0] / esc[0]) ** 2 + (q[..., 1] / esc[1]) ** 2) - R
    return np.sqrt(u * u + q[..., 2] ** 2) - r


def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * h * k / 6


def smax(a, b, k):
    return -smin(-a, -b, k)


def degrau(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def espelho(P):
    Q = P.copy()
    Q[..., 0] = np.abs(Q[..., 0])
    return Q


# ---------- malha ----------
def malhar(fn, lo, hi, h, bloco=8):
    """Extrai a superfície fn=0. Avalia só os blocos perto da superfície."""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    n = (np.ceil((hi - lo) / h / bloco) * bloco).astype(int) + 1
    nb = (n - 1) // bloco
    meio = [lo[i] + (np.arange(nb[i]) + .5) * bloco * h for i in range(3)]
    C = np.stack(np.meshgrid(*meio, indexing='ij'), -1).reshape(-1, 3).astype(F)
    dc = fn(C)
    viv = np.abs(dc) < bloco * h * .87 * 1.9
    V = np.repeat(np.repeat(np.repeat(np.sign(dc).reshape(nb) * bloco * h, bloco, 0), bloco, 1), bloco, 2)
    V = np.pad(V, ((0, 1),) * 3, mode='edge').astype(F)
    idx = np.argwhere(viv.reshape(nb))
    g = np.arange(bloco + 1)
    G = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    for ini in range(0, len(idx), 1500):
        I = (idx[ini:ini + 1500, None] * bloco + G[None]).reshape(-1, 3)
        V[I[:, 0], I[:, 1], I[:, 2]] = fn((lo + I * h).astype(F))
    v, f, _, _ = marching_cubes(V, 0.0, spacing=(h, h, h))
    return v + lo, f[:, ::-1]


def grad(fn, P, e=.04):
    P = np.asarray(P, F)
    g = np.stack([fn(P + _a(d) * e) - fn(P - _a(d) * e) for d in np.eye(3)], -1)
    return g / np.maximum(np.linalg.norm(g, axis=-1, keepdims=True), 1e-9)


def projetar(fn, P, n=4, lim=9e9):
    """Leva pontos até a superfície fn=0 (serve para criar shape keys com a mesma malha)."""
    P = np.asarray(P, F).copy()
    for _ in range(n):
        P -= np.clip(fn(P), -lim, lim)[:, None] * grad(fn, P)
    return P


# ---------- Blender ----------
def pb(P):
    """cm de escultura -> metros do Blender."""
    P = np.asarray(P, float)
    return np.stack([P[..., 0], -P[..., 1], P[..., 2]], -1) / 100


def bp(P):
    P = np.asarray(P, float) * 100
    return np.stack([P[..., 0], -P[..., 1], P[..., 2]], -1)


def limpar_cena():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def objeto(nome, v, f, col=None):
    me = bpy.data.meshes.new(nome)
    me.from_pydata(pb(v).tolist(), [], [list(map(int, q)) for q in f])
    me.update()
    o = bpy.data.objects.new(nome, me)
    (col or bpy.context.scene.collection).objects.link(o)
    return o


def coords(o):
    a = np.empty(len(o.data.vertices) * 3, F)
    o.data.vertices.foreach_get('co', a)
    return bp(a.reshape(-1, 3))


def mover(o, P):
    o.data.vertices.foreach_set('co', pb(P).astype(F).ravel())
    o.data.update()


def aplicar(o, tipo, **kw):
    m = o.modifiers.new('m', tipo)
    for k, x in kw.items():
        setattr(m, k, x)
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
        bpy.ops.object.modifier_apply(modifier=m.name)
    return o


def reduzir(o, tris, peso=None, fator=1.):
    """Reduz para ~tris triângulos. peso: valor por vértice (0..1) que preserva detalhe."""
    n = len(o.data.polygons)
    if n <= tris:
        return o
    kw = dict(ratio=tris / n)
    if peso is not None:
        g = o.vertex_groups.new(name='peso')
        q20 = np.round(peso * 20)
        for q in np.unique(q20):
            g.add(np.nonzero(q20 == q)[0].tolist(), float(q / 20), 'REPLACE')
        kw.update(vertex_group='peso', invert_vertex_group=True, vertex_group_factor=fator)
    aplicar(o, 'DECIMATE', **kw)
    if peso is not None:
        o.vertex_groups.clear()
    return o


def cortar(o, co, no, fechar=False):
    """Corta por um plano (cm) e descarta o lado para onde a normal aponta."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=pb(co), plane_no=(no[0], -no[1], no[2]), clear_outer=True)
    if fechar:
        bmesh.ops.holes_fill(bm, edges=[e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)], sides=0)
    bm.to_mesh(o.data)
    bm.free()
    return o


def apagar(o, mascara):
    """Remove vértices marcados."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.nonzero(mascara)[0]], context='VERTS')
    bm.to_mesh(o.data)
    bm.free()
    return o


def espelhar_malha(o, tol=.12):
    """Metade x>0 -> modelo inteiro, com a costura soldada em x=0."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    for e in bm.edges:
        if e.is_boundary:
            for v in e.verts:
                if abs(v.co.x) < tol / 100:
                    v.co.x = 0
    g = bmesh.ops.duplicate(bm, geom=bm.verts[:] + bm.faces[:])['geom']
    vs = [x for x in g if isinstance(x, bmesh.types.BMVert)]
    fs = [x for x in g if isinstance(x, bmesh.types.BMFace)]
    for v in vs:
        v.co.x = -v.co.x
    bmesh.ops.reverse_faces(bm, faces=fs)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if v.co.x == 0], dist=1e-5)
    bm.to_mesh(o.data)
    bm.free()
    return o


def normais(o, fn, e=.06):
    """Normais do modelo esculpido em alta, aplicadas na malha leve."""
    n = grad(fn, coords(o), e)
    o.data.shade_smooth()
    o.data.normals_split_custom_set_from_vertices(np.stack([n[:, 0], -n[:, 1], n[:, 2]], -1).tolist())


def _geom(bm, filtro):
    if not filtro:
        return bm.verts[:] + bm.edges[:] + bm.faces[:]
    fs = [f for f in bm.faces if filtro(bp(np.array(f.calc_center_median())))]
    vs, es = set(), set()
    for f in fs:
        vs.update(f.verts)
        es.update(f.edges)
    return list(vs) + list(es) + fs


def linha_corte(o, co, no, filtro=None, tirar=False):
    """Cria uma linha de arestas num plano. tirar: descarta o lado para onde a normal aponta."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    n = (no[0], -no[1], no[2])
    bmesh.ops.bisect_plane(bm, geom=_geom(bm, filtro), dist=2e-5, plane_co=pb(co), plane_no=n)
    if tirar:
        c, m = pb(co), np.array(n) / np.linalg.norm(n)
        fora = [f for f in bm.faces if (np.array(f.calc_center_median()) - c) @ m > 0 and (not filtro or filtro(bp(np.array(f.calc_center_median()))))]
        bmesh.ops.delete(bm, geom=fora, context='FACES')
    bm.to_mesh(o.data)
    bm.free()


def bainha(o, planos, fn):
    """Dobra a borda do tecido para dentro, dando espessura às barras de mangas, camisas e calças."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    n0 = len(bm.verts)
    lay = bm.verts.layers.int.new('bainha')
    for co, no, esp, fundo in planos:
        for sx in (1, -1):
            c, n = pb(np.array(co) * [sx, 1, 1]), np.array([no[0] * sx, -no[1], no[2]], float)
            n /= np.linalg.norm(n)
            if sx < 0 and abs(n[0]) < 1e-6 and abs(c[0]) < 1e-9:
                continue
            es = [e for e in bm.edges if e.is_boundary and all(abs((np.array(v.co) - c) @ n) < 1.2e-4 for v in e.verts) and not any(v[lay] for v in e.verts)]
            vs = {v for e in es for v in e.verts}
            if not vs:
                continue
            P = np.array([v.co[:] for v in vs])
            N = grad(fn, bp(P), .15)
            N = np.stack([N[:, 0], -N[:, 1], N[:, 2]], -1)
            N -= (N @ n)[:, None] * n
            N /= np.linalg.norm(N, axis=1, keepdims=True)
            novo = {}
            for v, p_, m in zip(vs, P, N):
                q = []
                for d in (p_ + n * .0004, p_ - m * esp / 100 + n * .0004, p_ - m * esp / 100 - n * fundo / 100):
                    w = bm.verts.new(d)
                    w[lay] = 1
                    q.append(w)
                w2 = bm.verts.new(q[1].co)
                w2[lay] = 1
                novo[v] = (q[0], q[1], w2, q[2])
            for e in es:
                f = e.link_faces[0]
                a_, b_ = [l for l in f.loops if l.edge == e][0].vert, None
                b_ = e.other_vert(a_)
                A, B = novo[a_], novo[b_]
                bm.faces.new((B[0], A[0], A[1], B[1])).material_index = f.material_index
                bm.faces.new((B[2], A[2], A[3], B[3])).material_index = f.material_index
    bm.normal_update()
    nb = np.array([v.normal[:] if v[lay] else (0, 0, 0) for v in bm.verts])
    m = np.array([bool(v[lay]) for v in bm.verts])
    bm.verts.layers.int.remove(lay)
    bm.to_mesh(o.data)
    bm.free()
    return m, nb


def relaxar(o, fn, livre, vezes=12):
    """Deixa os triângulos mais regulares sem mudar a forma: média dos vizinhos e volta à superfície."""
    e = np.empty(len(o.data.edges) * 2, np.int32)
    o.data.edges.foreach_get('vertices', e)
    e = e.reshape(-1, 2)
    P = coords(o)
    n = np.bincount(e.ravel(), minlength=len(P)).astype(F)[:, None]
    fixo = bordas(o)
    meio = np.abs(P[:, 0]) < 1e-4
    k = (livre * ~fixo)[:, None] * .5
    for _ in range(vezes):
        S = np.zeros((len(P), 3), F)
        np.add.at(S, e[:, 0], P[e[:, 1]])
        np.add.at(S, e[:, 1], P[e[:, 0]])
        Q = P + k * (S / n - P)
        Q[meio, 0] = 0
        Q = projetar(fn, Q.astype(F), 1, .25)
        Q[meio, 0] = 0
        P = np.where(k > 0, Q, P).astype(F)
    mover(o, P)


def esculpir(nome, fn, lo, hi, h, tris, peso=None, fator=.6, sim=True, cortes=(), tirar=None, barras=(), riscos=(), cores=(), solto=None):
    """SDF -> malha densa -> redução -> cortes limpos -> espelho -> encaixe na superfície -> normais em alta.

    sim: esculpe só x>=0 e espelha. barras: (ponto, normal, espessura, fundo[, filtro]) para acabamento de tecido.
    riscos: (ponto, normal[, filtro]) para linhas de cor. cores: (material, teste(P)) por face.
    """
    lo, hi = list(lo), list(hi)
    if sim:
        lo[0] = -2 * h
    v, f = malhar(fn, lo, hi, h)
    o = objeto(nome, v, f)
    if sim:
        cortar(o, (0, 0, 0), (-1, 0, 0))
    for co, no in cortes:
        cortar(o, co, no)
    if tirar:
        apagar(o, tirar(coords(o)))
    reduzir(o, tris // 2 if sim else tris, None if peso is None else peso(coords(o)), fator)
    for b in barras:
        linha_corte(o, b[0], b[1], b[4] if len(b) > 4 else None, True)
    for q in riscos:
        linha_corte(o, q[0], q[1], q[2] if len(q) > 2 else None)
    aplicar(o, 'TRIANGULATE')
    if sim:
        espelhar_malha(o)
    P = coords(o)
    bd = bordas(o)
    Q = projetar(fn, P, 2, .15)
    if sim:
        Q[np.abs(P[:, 0]) < 1e-4, 0] = 0
    fixo = bd.copy()
    for q in riscos:
        for sx in ((1, -1) if sim else (1,)):
            n = np.asarray(q[1], float) * [sx, 1, 1]
            fixo |= np.abs((P - np.asarray(q[0], float) * [sx, 1, 1]) @ (n / np.linalg.norm(n))) < .02
    Q[fixo] = P[fixo]
    mover(o, Q)
    if solto:
        relaxar(o, fn, solto(coords(o)))
    for mat, teste in cores:
        me = o.data
        c = np.empty(len(me.polygons) * 3, F)
        me.polygons.foreach_get('center', c)
        m = np.zeros(len(me.polygons), np.int32)
        me.polygons.foreach_get('material_index', m)
        m[teste(bp(c.reshape(-1, 3)))] = mat
        me.polygons.foreach_set('material_index', m)
    N = grad(fn, coords(o), .06)
    N = np.stack([N[:, 0], -N[:, 1], N[:, 2]], -1)
    if barras:
        m, nb = bainha(o, [b[:4] for b in barras], fn)
        T = nb.copy()
        T[~m] = N
        N = T
        aplicar(o, 'TRIANGULATE')
    o.data.shade_smooth()
    o.data.normals_split_custom_set_from_vertices(N.tolist())
    return o


def bordas(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    m = np.zeros(len(bm.verts), bool)
    for v in bm.verts:
        m[v.index] = v.is_boundary
    bm.free()
    return m


def pintar(o, cor, nome='Cor'):
    """Cor por vértice (multiplicador RGB)."""
    a = o.data.color_attributes.get(nome) or o.data.color_attributes.new(nome, 'FLOAT_COLOR', 'POINT')
    c = np.ones((len(o.data.vertices), 4), F)
    c[:, :3] = cor
    a.data.foreach_set('color', c.ravel())


def guardar_vetor(o, nome, V):
    a = o.data.attributes.get(nome) or o.data.attributes.new(nome, 'FLOAT_VECTOR', 'POINT')
    a.data.foreach_set('vector', np.asarray(V, F).ravel())


def ler_vetor(o, nome):
    a = o.data.attributes[nome]
    v = np.empty(len(a.data) * 3, F)
    a.data.foreach_get('vector', v)
    return v.reshape(-1, 3)


def shape(o, nome, P):
    if not o.data.shape_keys:
        o.shape_key_add(name='Basis', from_mix=False)
    k = o.shape_key_add(name=nome, from_mix=False)
    k.data.foreach_set('co', pb(P).astype(F).ravel())
    k.value = 0
    return k


# ---------- render de conferência ----------
def srgb(h):
    c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return tuple(np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)) + (1.,)


def material(nome, cor='#ffffff', rug=.6, metal=0., sss=0., usa_cor=True, verniz=0., emis=0.):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    if not m.node_tree:
        m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = rug
    b.inputs['Metallic'].default_value = metal
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (1, .35, .2)
        b.inputs['Subsurface Scale'].default_value = .012
    if verniz:
        b.inputs['Coat Weight'].default_value = verniz
        b.inputs['Coat Roughness'].default_value = .03
    c = srgb(cor)
    m.diffuse_color = c
    if emis:
        b.inputs['Emission Color'].default_value = c
        b.inputs['Emission Strength'].default_value = emis
    if usa_cor:
        a = nt.nodes.new('ShaderNodeVertexColor')
        a.layer_name = 'Cor'
        x = nt.nodes.new('ShaderNodeMix')
        x.data_type, x.blend_type = 'RGBA', 'MULTIPLY'
        x.inputs[0].default_value = 1
        x.inputs[6].default_value = c
        nt.links.new(a.outputs['Color'], x.inputs[7])
        nt.links.new(x.outputs[2], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = c
    m['cor'] = cor
    return m


def vestir_mat(o, *mats):
    i = np.zeros(len(o.data.polygons), np.int32)
    o.data.polygons.foreach_get('material_index', i)
    o.data.materials.clear()
    for m in mats:
        o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index', i)


def estudio(fundo='#cfe3ea', forca=.55):
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.use_denoising = True
    s.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('mundo')
    s.world = w
    if not w.node_tree:
        w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = srgb(fundo)
    bg.inputs[1].default_value = forca
    for nome, pos, en, tam, cor in [('chave', (-2.2, -3.2, 3.6), 210, 1.6, (1, .95, .86)), ('preench', (3, -2.4, 1.8), 60, 2.5, (.85, .93, 1)), ('contorno', (1.6, 3.2, 3.2), 200, 1.2, (1, .9, .75))]:
        l = bpy.data.lights.new(nome, 'AREA')
        l.energy, l.size, l.color = en, tam, cor
        o = bpy.data.objects.new(nome, l)
        s.collection.objects.link(o)
        o.location = pos
        mirar(o, (0, 0, 1.2))
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    s.collection.objects.link(c)
    s.camera = c
    return c


def mirar(o, alvo):
    from mathutils import Vector
    o.rotation_euler = (Vector(alvo) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()


def foto(arq, pos, alvo, lente=70, tam=(640, 640), amostras=24):
    s = bpy.context.scene
    c = s.camera
    c.location = pos
    c.data.lens = lente
    mirar(c, alvo)
    s.cycles.samples = amostras
    s.render.resolution_x, s.render.resolution_y = tam
    s.render.filepath = arq
    bpy.ops.render.render(write_still=True)
