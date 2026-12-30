"""Esqueletos, pesos de pele (calor, do próprio Blender) e poses."""
import numpy as np, bpy
from mathutils import Matrix, Vector, Quaternion
from scipy.spatial import cKDTree
from acessorios import *
from corpo import _v, J
from cachorro import JC, corpo_c

CENTRO = [('raiz', None, 'raiz', (0, 0, 20)), ('quadril', 'raiz', 'quadril', 'coluna'), ('coluna', 'quadril', 'coluna', 'peito'), ('peito', 'coluna', 'peito', 'pescoco'), ('pescoco', 'peito', 'pescoco', 'cabeca'), ('cabeca', 'pescoco', 'cabeca', 'topo'),
          ('cabelo1', 'cabeca', (0, -13.5, 157), (0, -15, 146)), ('cabelo2', 'cabelo1', (0, -15, 146), (0, -15, 135))]
LADO = [('ombro', 'peito', 'ombro', 'braco'), ('braco', 'ombro', 'braco', 'anteb'), ('anteb', 'braco', 'anteb', 'mao'), ('mao', 'anteb', 'mao', 'dedos'), ('dedos', 'mao', 'dedos', 'dedosf'), ('polegar', 'mao', 'polegar', 'polegarf'),
        ('coxa', 'quadril', 'coxa', 'canela'), ('canela', 'coxa', 'canela', 'pe'), ('pe', 'canela', 'pe', 'ponta'), ('ponta', 'pe', 'ponta', 'pontaf')]
CENTRO_C = [('raiz', None, 'raiz', (0, 0, 15)), ('quadril', 'raiz', 'quadril', (0, -26, 46)), ('coluna', 'quadril', 'quadril', 'peito'), ('peito', 'coluna', 'peito', 'pescoco'), ('pescoco', 'peito', 'pescoco', 'cabeca'), ('cabeca', 'pescoco', 'cabeca', 'focinho'),
            ('cauda1', 'quadril', 'cauda1', 'cauda2'), ('cauda2', 'cauda1', 'cauda2', 'cauda3'), ('cauda3', 'cauda2', 'cauda3', 'caudaf')]
LADO_C = [('orelha', 'cabeca', 'orelha', 'orelhaf'), ('braco', 'peito', 'braco', 'anteb'), ('anteb', 'braco', 'anteb', 'mao'), ('mao', 'anteb', 'mao', 'maof'), ('coxa', 'quadril', 'coxa', 'canela'), ('canela', 'coxa', 'canela', 'pe'), ('pe', 'canela', 'pe', 'pef')]


def ossos(tipo):
    """[(nome, pai, início, fim)] em cm de escultura."""
    D, C, L = (J, CENTRO, LADO) if tipo == 'humano' else (JC, CENTRO_C, LADO_C)
    p = lambda q: np.array(D[q] if isinstance(q, str) else q, float)
    r = [(n, pai, p(a), p(b)) for n, pai, a, b in C]
    nomes = {n for n, *_ in L}
    for s, e in ((1, '.L'), (-1, '.R')):
        for n, pai, a, b in L:
            r.append((n + e, pai + e if pai in nomes else pai, p(a) * [s, 1, 1], p(b) * [s, 1, 1]))
    return r


def armadura(tipo):
    a = bpy.data.armatures.new(tipo)
    o = bpy.data.objects.new(tipo, a)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for n, pai, h, t in ossos(tipo):
        b = a.edit_bones.new(n)
        b.head, b.tail = pb(h), pb(t)
        b.align_roll(Vector((0, -1, 0)) if abs((pb(t) - pb(h))[1]) < .8 * np.linalg.norm(pb(t) - pb(h)) else Vector((0, 0, 1)))
        if pai:
            b.parent = a.edit_bones[pai]
        b.use_deform = n != 'raiz'
    bpy.ops.object.mode_set(mode='OBJECT')
    o.select_set(False)
    a.display_type = 'OCTAHEDRAL'
    for b in o.pose.bones:
        b.rotation_mode = 'QUATERNION'
    return o


# ---------- pesos ----------
def manequim():
    br = bracos()

    def fn(P):
        S = espelho(P)
        d = loft(S, TORSO)
        d = smin(d, cone(S, _v('braco') - DB * 3.5, _v('braco') + DB * 14, 5.7, 4.6), 5)
        L = smin(caminho(S, [(7.6, -.2, 86), (9.6, .6, 49), (9.9, -1.8, 9)], [8.2, 6.0, 4.4], 2), caminho(S, [(9.9, -5, 4.2), (10.9, 11, 3.2)], [4.2, 4.0]), 2.5)
        d = smin(d, L, 4.5)
        b = np.maximum(cone(S, _v('braco') + DB * 8, _v('anteb'), 4.8, 4.0), -999)
        d = smin(d, np.minimum(b, np.where(S[..., 0] > 20, br(S), 30)), 1.5)
        d = smin(d, cone(S, (0, -1.2, 138), (0, .3, 152), 6.3, 5.8), 3)
        return smin(d, elip(S, CAB + np.array([0, .3, .8]) * ECAB, np.array([10.4, 11.5, 13.4]) * ECAB), 1.5)
    v, f = malhar(fn, (-68, -17, -1), (68, 21, 181), .85)
    o = objeto('manequim', v, f)
    return reduzir(o, 16000)


def calor(o, arm):
    """Pesos automáticos do Blender (difusão de calor a partir dos ossos)."""
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    nomes = [b.name for b in arm.data.bones]
    ix = {g.index: nomes.index(g.name) for g in o.vertex_groups}
    W = np.zeros((len(o.data.vertices), len(nomes)))
    for i, v in enumerate(o.data.vertices):
        for g in v.groups:
            W[i, ix[g.group]] = g.weight
    s = W.sum(1)
    print('pesos:', o.name, 'sem peso =', int((s < .01).sum()), 'de', len(s))
    ok = s > .01
    if (~ok).any():
        P = coords(o)
        W[~ok] = W[ok][cKDTree(P[ok]).query(P[~ok])[1]]
    return coords(o), W / W.sum(1, keepdims=True), nomes


def aplicar_pesos(o, arm, W, nomes, maxi=4):
    W = W.copy()
    if W.shape[1] > maxi:
        W[W < np.sort(W, 1)[:, -maxi][:, None]] = 0
    W[W < .015] = 0
    W /= W.sum(1, keepdims=True)
    o.vertex_groups.clear()
    for j, n in enumerate(nomes):
        i = np.nonzero(W[:, j])[0]
        if len(i):
            g = o.vertex_groups.new(name=n)
            for k in i:
                g.add([int(k)], float(W[k, j]), 'REPLACE')
    for m in list(o.modifiers):
        o.modifiers.remove(m)
    m = o.modifiers.new('esqueleto', 'ARMATURE')
    m.object = arm
    o.parent = arm
    return W


class Pele:
    """Passa os pesos do manequim para cada peça e aplica as regras de cada tipo de roupa."""

    def __init__(s, P, W, nomes):
        s.t, s.W, s.n = cKDTree(P), W, nomes

    def perto(s, P, k=6):
        d, i = s.t.query(P, k=k)
        w = 1 / np.maximum(d, .05) ** 2
        return (s.W[i] * (w / w.sum(1, keepdims=True))[..., None]).sum(1)

    def osso(s, P, **kw):
        W = np.zeros((len(P), len(s.n)))
        for n, x in kw.items():
            W[:, s.n.index(n.replace('_L', '.L').replace('_R', '.R'))] = x
        return W

    def pernas(s, P, alto, baixo, forca, canela=0.):
        """Tecido solto: quadril em cima, coxas embaixo, misturando os dois lados no meio."""
        x, z = P[:, 0], P[:, 2]
        t = degrau(alto, baixo, z) * forca
        e = degrau(-7.5, 7.5, x)
        c = degrau(52, 28, z) * canela
        return s.osso(P, quadril=1 - t, coxa_L=t * e * (1 - c), coxa_R=t * (1 - e) * (1 - c), canela_L=t * e * c, canela_R=t * (1 - e) * c)

    def __call__(s, nome, P):
        x, f, z = P.T
        n = s.n
        if nome.startswith('cabeca'):
            q = degrau(143.5, 150.5, z + .45 * (f - 2))[:, None]
            b = degrau(139.5, 143.5, z)[:, None]
            return q * s.osso(P, cabeca=1) + (1 - q) * (b * s.osso(P, pescoco=1) + (1 - b) * s.osso(P, peito=1))
        if nome in ('cabelo_comprido', 'cabelo_cacheado2'):
            zl = (z - CAB[2]) / ECAB
            q = degrau(-1, -11, zl) * degrau(9.5, 5, (f - CAB[1]) / ECAB)
            r = degrau(-9, -20, zl)
            return s.osso(P, cabeca=1 - q, cabelo1=q * (1 - r), cabelo2=q * r)
        if nome.startswith(('cabelo', 'olhos', 'sobr', 'cil', 'dentes', 'lingua', 'barba', 'bigode', 'bone', 'capelo', 'oculos', 'fone', 'coroa', 'laco')):
            return s.osso(P, cabeca=1)
        if nome in ('sola', 'cabedal', 'cadarcos'):
            t = degrau(6.5, 11.5, f)
            e = x > 0
            return s.osso(P, pe_L=(1 - t) * e, ponta_L=t * e, pe_R=(1 - t) * ~e, ponta_R=t * ~e)
        if nome == 'pulseira':
            return s.osso(P, anteb_L=1)
        if nome == 'mochila':
            return s.osso(P, peito=1)
        W = s.perto(P)
        if nome == 'mochila_alcas':
            return .5 * W + .5 * s.osso(P, peito=1)
        if nome.startswith('distintivo'):
            return np.repeat(W.mean(0)[None], len(P), 0)
        if nome == 'saia':
            return s.pernas(P, 99, 70, .80)
        if nome in ('beca', 'estola'):
            corpo_ = np.abs(x) < np.where(z < 92, 33, 24)
            q = (degrau(108, 98, z) * corpo_)[:, None]
            return W * (1 - q) + q * s.pernas(P, 100, 66, .78, .45)
        if nome == 'avental':
            q = degrau(97, 90, z)[:, None]
            return W * (1 - q) + q * s.pernas(P, 97, 74, .85)
        if nome in ('calca', 'bermuda', 'pernas'):     # o pé não puxa a barra da calça
            for l in ('.L', '.R'):
                W[:, n.index('canela' + l)] += W[:, n.index('pe' + l)] + W[:, n.index('ponta' + l)]
                W[:, n.index('pe' + l)] = W[:, n.index('ponta' + l)] = 0
            for b in [i for i, q in enumerate(n) if q.split('.')[0] in ('braco', 'anteb', 'mao', 'dedos', 'polegar', 'ombro')]:
                W[:, b] = 0
        if nome in ('camiseta', 'peitilho', 'jaqueta', 'gola', 'gola_jaqueta', 'cachecol', 'avental_alcas'):
            q = n.index('cabeca')
            W[:, n.index('pescoco')] += W[:, q]
            W[:, q] = 0
            for b in [i for i, q in enumerate(n) if q.split('.')[0] in ('coxa', 'canela', 'pe', 'ponta')]:   # a barra da camisa segue o quadril
                W[:, n.index('quadril')] += W[:, b] * .65
                W[:, b] *= .35
        if nome == 'cachecol':
            q = degrau(137, 131, z)[:, None]
            W = W * (1 - q) + q * s.osso(P, peito=1)
        return W / np.maximum(W.sum(1, keepdims=True), 1e-9)


# ---------- poses: rotações nos eixos do corpo (x = esquerda, y = cima, z = frente) ----------
def quat(eixo, graus):
    e = np.asarray(eixo, float)
    e = e / np.linalg.norm(e)
    t = np.radians(graus) / 2
    return np.r_[np.cos(t), np.sin(t) * e]


def qmul(a, b):
    w, x, y, z = a
    W, X, Y, Z = b
    return np.array([w * W - x * X - y * Y - z * Z, w * X + x * W + y * Z - z * Y, w * Y - x * Z + y * W + z * X, w * Z + x * Y - y * X + z * W])


def euler(rx=0, ry=0, rz=0):
    """Gira primeiro em z (lateral), depois x (frente/trás), depois y (vertical)."""
    return qmul(quat((0, 1, 0), ry), qmul(quat((1, 0, 0), rx), quat((0, 0, 1), rz)))


def jogo_blender(q):
    """Quaternion nos eixos do jogo -> eixos da armadura no Blender."""
    return Quaternion((q[0], q[1], -q[3], q[2]))


def blender_jogo(q):
    return np.array([q.w, q.x, q.z, -q.y])


def posar(arm, pose, desloc=(0, 0, 0)):
    for b in arm.pose.bones:
        R = b.bone.matrix_local.to_quaternion()
        q = jogo_blender(pose.get(b.name, (1, 0, 0, 0)))
        b.rotation_quaternion = R.inverted() @ q @ R
    r = arm.pose.bones['quadril']
    r.location = r.bone.matrix_local.to_3x3().inverted() @ Vector((desloc[0], -desloc[2], desloc[1])) / 100
