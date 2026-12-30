"""Monta o elenco: junta as peças, cria esqueletos, pesos, oclusão de ambiente, versões leves e animações.

Uso: python montar.py <pasta de cache> <pasta de saída>
Gera oficina.blend (tudo editável) e modelos.js (o pacote que vai dentro do jogo).
"""
import sys, time, json, base64
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from elenco import *
from animar import *
import rosto as R

t0 = time.time()
CACHE, SAIDA = sys.argv[1], sys.argv[2]
diz = lambda *a: print('[%5.1fs]' % (time.time() - t0), *a, flush=True)

limpar_cena()
estudio()
T = abrir_pecas(CACHE)
diz('peças', len(T))
DOG = [n for n in T if n.startswith('dog_')]

# ---------- oclusão de ambiente: cada peça é assada junto do que costuma ficar perto dela ----------
BASE_ = ['cabeca', 'olhos', 'sobrancelhas_m', 'camiseta', 'gola', 'calca', 'bracos', 'sola', 'cabedal', 'cadarcos']
CENAS = [
    (BASE_ + ['dentes', 'lingua', 'cilios_m', 'pulseira'], ['cabelo_curto']), (['distintivo'], ['camiseta']), (['distintivo_jaqueta'], ['jaqueta']), (['gola_jaqueta'], ['cabeca', 'peitilho', 'jaqueta']),
    (['sobrancelhas_f', 'cilios_f', 'cabelo_comprido'], ['cabeca', 'olhos', 'camiseta', 'gola']),
    (['sobrancelhas_g', 'cabelo_topete'], ['cabeca', 'olhos']), (['cabelo_cacheado'], ['cabeca']), (['cabelo_curto'], ['cabeca']), (['cabelo_franja'], ['cabeca']), (['cabelo_cacheado2'], ['cabeca', 'gola', 'camiseta']),
    (['cabelo_coque', 'cabelo_coque_liga'], ['cabeca']), (['cabelo_careca', 'barba', 'bigode'], ['cabeca']),
    (['jaqueta', 'peitilho'], ['cabeca', 'gola_jaqueta', 'calca', 'bracos']), (['beca', 'estola'], ['cabeca', 'gola', 'calca', 'cabedal', 'bracos']),
    (['bermuda', 'pernas'], ['camiseta', 'sola', 'cabedal']), (['saia'], ['camiseta', 'pernas']), (['avental', 'avental_alcas'], ['camiseta', 'calca', 'gola']), (['mochila', 'mochila_alcas'], ['camiseta', 'gola', 'cabeca']),
    (['bone'], ['cabeca']), (['capelo', 'capelo_pingente'], ['cabeca']), (['oculos_armacao', 'oculos_lente'], ['cabeca']), (['fone_arco', 'fone_conchas'], ['cabeca', 'cabelo_curto']), (['coroa', 'coroa_joias'], ['cabeca']), (['laco'], ['cabeca', 'cabelo_comprido']), (['laco_alto'], ['cabelo_cacheado2']),
    (['cachecol'], ['cabeca', 'camiseta']), (DOG, [])]


def alisa(o, v, vezes):
    """Tira o granulado da oclusão: média com os vizinhos."""
    e = np.empty(len(o.data.edges) * 2, np.int32)
    o.data.edges.foreach_get('vertices', e)
    e = e.reshape(-1, 2)
    n = np.maximum(np.bincount(e.ravel(), minlength=len(v)), 1)
    for _ in range(vezes):
        v = .5 * v + .5 * (np.bincount(e[:, 0], v[e[:, 1]], len(v)) + np.bincount(e[:, 1], v[e[:, 0]], len(v))) / n
    return v


def assar():
    s = bpy.context.scene
    s.cycles.samples = 128
    s.cycles.use_denoising = False
    s.render.bake.target = 'VERTEX_COLORS'
    s.world.light_settings.distance = .22
    for alvos, vizinhos in CENAS:
        bpy.ops.object.select_all(action='DESELECT')
        for o in T.values():
            o.hide_render = True
        for n in alvos + vizinhos:
            T[n].hide_render = False
        for n in alvos:
            o = T[n]
            a = o.data.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT')
            o.data.color_attributes.active_color = a
            o.select_set(True)
            bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='AO')
    for o in T.values():
        a = o.data.color_attributes.get('AO')
        if not a:
            print('sem oclusão:', o.name)
            continue
        v = np.empty(len(a.data) * 4, F)
        a.data.foreach_get('color', v)
        ao = alisa(o, np.clip(v.reshape(-1, 4)[:, 0], 0, 1), 4 if o.name == 'cabeca' else 2)
        c = o.data.color_attributes['Cor']
        k = np.empty(len(c.data) * 4, F)
        c.data.foreach_get('color', k)
        k = k.reshape(-1, 4)
        forca = {'olhos': .22, 'dentes': .10, 'lingua': .30, 'cabeca': .66, 'dog_olhos': .30, 'dog_lingua': .4, 'sobrancelhas_m': .4, 'sobrancelhas_f': .4, 'sobrancelhas_g': .4}.get(o.name, .80)
        so = 1 - forca * (1 - ao ** 1.15)
        # sombra quente: o vermelho cai menos que o azul, como na pele e no tecido de verdade
        k[:, :3] *= np.stack([so ** .92, so, so ** 1.06], 1)
        c.data.foreach_set('color', k.ravel())
        o.data.color_attributes.remove(a)
        o.data.color_attributes.active_color = o.data.color_attributes['Cor']


assar()
diz('oclusão de ambiente')

# ---------- esqueletos e pesos ----------
hum, cao_ = armadura('humano'), armadura('cachorro')
man = manequim()
Pz, W, nomes = calor(man, hum)
pele = Pele(Pz, W, nomes)
Pd, Wd, nd = calor(T['dog_corpo'], cao_)
PESOS = {}


def pesar(o, nome):
    if nome.startswith('dog_'):
        if nome == 'dog_corpo':
            w = Wd if len(o.data.vertices) == len(Wd) else Wd[cKDTree(Pd).query(coords(o))[1]]
        else:
            w = np.zeros((len(o.data.vertices), len(nd)))
            w[:, nd.index('cabeca' if nome in ('dog_olhos', 'dog_nariz', 'dog_lingua') else 'pescoco')] = 1
        return aplicar_pesos(o, cao_, w, nd)
    return aplicar_pesos(o, hum, pele(nome, coords(o)), nomes)


for n, o in T.items():
    PESOS[n] = pesar(o, n)
diz('pesos')

# ---------- versões leves, para quem está longe ----------
LEVE = dict(cabeca=1000, camiseta=420, peitilho=180, gola=110, gola_jaqueta=110, calca=360, bermuda=260, saia=352, pernas=300, bracos=620, jaqueta=640, beca=640, estola=200, avental=260, avental_alcas=60, sola=130, cabedal=190, mochila=240, mochila_alcas=120, bone=240, capelo=180, capelo_pingente=101, oculos_armacao=120, oculos_lente=40,
            fone_arco=80, fone_conchas=140, cachecol=320, coroa=160, laco=120, laco_alto=120, barba=200, bigode=90, cabelo_topete=520, cabelo_cacheado=640, cabelo_curto=320, cabelo_careca=220, cabelo_comprido=560, cabelo_cacheado2=760, cabelo_franja=560, cabelo_coque=520, cabelo_coque_liga=40, sobrancelhas_m=48, sobrancelhas_f=48, sobrancelhas_g=48,
            dog_corpo=900, dog_nariz=50, dog_lingua=60, dog_coleira=70, dog_medalha=16)
L = {}


def soldar(o):
    """Une as ilhas separadas nas costuras; sem isso a redução achata as peças menores (as mangas, por exemplo)."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-5)
    bm.to_mesh(o.data)
    bm.free()


for n, k in LEVE.items():
    a = T[n]
    o = bpy.data.objects.new(n + '_leve', a.data.copy())
    bpy.context.scene.collection.objects.link(o)
    if o.data.shape_keys:
        o.shape_key_clear()
    soldar(o)
    reduzir(o, k)
    o.data.shade_smooth()
    # normais e cores vêm da peça detalhada
    ti = cKDTree(coords(a)).query(coords(o))[1]
    na = np.zeros((len(a.data.vertices), 3))
    ln = np.empty(len(a.data.loops) * 3, F)
    a.data.corner_normals.foreach_get('vector', ln)
    lv = np.empty(len(a.data.loops), np.int32)
    a.data.loops.foreach_get('vertex_index', lv)
    np.add.at(na, lv, ln.reshape(-1, 3))
    if n not in ('saia', 'capelo', 'coroa'):
        q = na[ti]
        ok = np.linalg.norm(q, axis=1) > .5
        q[ok] /= np.linalg.norm(q[ok], axis=1, keepdims=True)
        q[~ok] = 0
        o.data.normals_split_custom_set_from_vertices(q.tolist())
    PESOS[n + '_leve'] = pesar(o, n)
    L[n + '_leve'] = o
ol = R.olhos(R.BASE, 12, False)
ol.name = 'olhos_leve'
mover(ol, coords(ol) * ECAB + CAB)
vestir_mat(ol, *T['olhos'].data.materials)
PESOS['olhos_leve'] = pesar(ol, 'olhos')
L['olhos_leve'] = ol
diz('versões leves', sum(len(o.data.polygons) for o in L.values()))

# ---------- animações ----------
ACOES = {}
for arm, lista in ((hum, HUMANO), (cao_, CACHORRO)):
    for nome, (fn, seg, loop) in lista.items():
        ACOES[arm.name, nome] = (gravar(arm, nome if arm is hum else 'cachorro_' + nome, fn, seg, loop), seg, loop)
    arm.animation_data.action = ACOES[arm.name, 'parado'][0]
diz('animações', len(ACOES))

# ---------- pacote do jogo ----------
LUGARES = list(LUGAR)
bruto, pos = [], [0]


def guarda(a):
    b = a.tobytes()
    b += b'\0' * (-len(b) % 4)
    r = pos[0]
    bruto.append(b)
    pos[0] += len(b)
    return r


jogo = lambda v: np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)   # Blender -> eixos do jogo


def empacotar(o, nome, W, nossos):
    me = o.data
    me.calc_loop_triangles()
    nl, nt = len(me.loops), len(me.loop_triangles)
    lv = np.empty(nl, np.int32); me.loops.foreach_get('vertex_index', lv)
    ln = np.empty(nl * 3, F); me.corner_normals.foreach_get('vector', ln)
    ln = np.round(jogo(ln.reshape(-1, 3)) * 127).astype(np.int8)
    tl = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('loops', tl)
    tm = np.empty(nt, np.int32); me.loop_triangles.foreach_get('material_index', tm)
    mats = [LUGARES.index(m.name.split('.')[0]) for m in me.materials]
    lm = np.zeros(nl, np.int32)
    lm[tl] = np.repeat(np.array(mats)[tm], 3)
    ch = np.concatenate([lv[:, None], lm[:, None], ln], 1)[tl]
    u, inv = np.unique(ch, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    vi = u[:, 0]
    co = np.empty(len(me.vertices) * 3, F); me.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    c = np.empty(len(me.vertices) * 4, F); me.color_attributes['Cor'].data.foreach_get('color', c)
    c = c.reshape(-1, 4)[:, :3]
    w = W[vi]
    k = min(4, w.shape[1])
    j = np.argsort(-w, 1)[:, :k]
    p = np.take_along_axis(w, j, 1)
    p = p / p.sum(1, keepdims=True)
    pb8 = np.floor(p * 255 + .5).astype(int)
    pb8[:, 0] += 255 - pb8.sum(1)
    j = np.where(pb8 > 0, j, 0)
    r = dict(v=len(u), t=nt, p=guarda(np.round(jogo(co[vi]) * 10000).astype('<i2')), n=guarda(u[:, 2:].astype(np.int8)), c=guarda(np.clip(np.round(np.sqrt(np.clip(c[vi], 0, 2) / 2) * 255), 0, 255).astype(np.uint8)), l=guarda(u[:, 1].astype(np.uint8)))
    if (pb8[:, 0] == 255).all() and (j[:, 0] == j[0, 0]).all():
        r['o'] = int(j[0, 0])          # peça rígida: um osso só
    else:
        r['j'], r['w'] = guarda(j.astype(np.uint8)), guarda(pb8.astype(np.uint8))
    r['i'] = guarda(inv.astype('<u2'))
    if me.shape_keys:
        r['k'] = {}
        for key in me.shape_keys.key_blocks[1:]:
            q = np.empty(len(me.vertices) * 3, F); key.data.foreach_get('co', q)
            d = jogo(q.reshape(-1, 3) - co)[vi]
            m = float(np.abs(d).max())
            if m < 2e-5:
                continue
            r['k'][key.name] = [round(m, 6), guarda(np.round(d / m * 127).astype(np.int8))]
            if key.name.startswith('v_') and nome == 'cabeca':
                N = ler_vetor(o, 'N_' + key.name[2:])
                r['k'][key.name].append(guarda(np.round(np.stack([N[:, 0], N[:, 2], N[:, 1]], 1)[vi] * 127).astype(np.int8)))
    return r


pac = dict(lugares=LUGARES, ossos={}, anim={}, pecas={})
for arm in (hum, cao_):
    B = [b.name for b in arm.data.bones]
    H = jogo(np.array([b.head_local[:] for b in arm.data.bones]))
    pac['ossos'][arm.name] = [[b.name, B.index(b.parent.name) if b.parent else -1] + [round(float(x), 5) for x in h] for b, h in zip(arm.data.bones, H)]
    pac['anim'][arm.name] = {}
    for (an, nome), (ac, seg, loop) in ACOES.items():
        if an != arm.name:
            continue
        arm.animation_data.action = ac
        n = quadros(seg)
        fr = range(n) if loop else range(n + 1)
        Q, D = np.zeros((len(fr), len(B), 4)), np.zeros((len(fr), 3))
        for k in fr:
            bpy.context.scene.frame_set(k)
            for i, b in enumerate(arm.pose.bones):
                Rb = b.bone.matrix_local.to_quaternion()
                Q[k, i] = blender_jogo(Rb @ b.rotation_quaternion @ Rb.inverted())
            q = arm.pose.bones['quadril']
            v = q.bone.matrix_local.to_3x3() @ q.location
            D[k] = v[0], v[2], -v[1]
        Q /= np.linalg.norm(Q, axis=-1, keepdims=True)
        pac['anim'][arm.name][nome] = [len(fr), round(seg, 3), int(loop), guarda(np.round(Q * 32767).astype('<i2')), guarda(np.round(D * 10000).astype('<i2'))]
    arm.animation_data.action = ACOES[arm.name, 'parado'][0]
bpy.context.scene.frame_set(0)
diz('ações lidas')
for n, o in list(T.items()) + list(L.items()):
    pac['pecas'][n] = empacotar(o, n, PESOS[n], None)
dados = b''.join(bruto)
js = 'const MODELOS=' + json.dumps(pac, separators=(',', ':')) + ';\nMODELOS.dados="' + base64.b64encode(dados).decode() + '";\n'
open(SAIDA + '/modelos.js', 'w').write(js)
diz('pacote', len(js) // 1024, 'KB', '| vértices', sum(p['v'] for p in pac['pecas'].values()), '| maior peça', max(p['v'] for p in pac['pecas'].values()))

# ---------- arquivo do Blender, organizado em coleções ----------
bpy.data.objects.remove(man)
cena = bpy.context.scene
grupos = {}
for n, o in list(T.items()) + list(L.items()):
    g = 'Versões leves' if n.endswith('_leve') else 'Caramelo' if n.startswith('dog_') else 'Rosto e cabelo' if n.startswith(('cab', 'olhos', 'sobr', 'cil', 'dent', 'ling', 'barba', 'bigode')) and n != 'cabedal' else 'Acessórios' if n in ('mochila', 'mochila_alcas', 'distintivo', 'distintivo_jaqueta', 'bone', 'capelo', 'capelo_pingente', 'oculos_armacao', 'oculos_lente', 'fone_arco', 'fone_conchas', 'cachecol', 'coroa', 'coroa_joias', 'pulseira', 'laco') else 'Corpo e roupas'
    if g not in grupos:
        grupos[g] = bpy.data.collections.new(g)
        cena.collection.children.link(grupos[g])
    for c in list(o.users_collection):
        c.objects.unlink(o)
    grupos[g].objects.link(o)
    o.hide_render = o.hide_viewport = False
bpy.ops.wm.save_as_mainfile(filepath=SAIDA + '/oficina.blend', compress=True)
diz('blend')
