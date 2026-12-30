"""Corpo e roupas. Medidas de um adulto de 172 cm em pose A; o jogo encolhe e engorda os ossos para cada idade."""
import numpy as np, bpy, bmesh
from scipy.interpolate import PchipInterpolator
from escultura import *
from rosto import fita, juntar, espelhar, arrumar_normais, frente, cabeca as _cab

# articulações (lado esquerdo do personagem = +x)
J = dict(raiz=(0, 0, 0), quadril=(0, 0, 95), coluna=(0, .3, 105), peito=(0, -.2, 118), pescoco=(0, -1.2, 141), cabeca=(0, -.2, 151), topo=(0, 1.6, 178),
         ombro=(3, -.6, 136), braco=(15.8, -1, 132.8), anteb=(34.4, -1.6, 113.8), mao=(50.8, 0, 97.2), dedos=(56.9, .8, 91.1), dedosf=(62.8, .6, 83.8), polegar=(52.9, 3.0, 95.2), polegarf=(57.9, 6.2, 90.8),
         coxa=(8.8, 0, 91), canela=(9.6, .6, 49), pe=(9.9, -1.8, 8.5), ponta=(10.8, 10.5, 2.6), pontaf=(11, 17, 2.4))
CAB = np.array([0, 1.7, 161.], F)  # centro da cabeça no corpo
ECAB = 1.14  # a cabeça é esculpida em tamanho natural e entra no corpo um pouco maior, como em desenho animado


def _v(n):
    return np.asarray(J[n], float)


def uni(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


DB = uni(_v('anteb') - _v('braco'))
DA = uni(_v('mao') - _v('anteb'))
DM = uni(_v('dedos') - _v('mao'))


def curvas(tab, z):
    t = np.asarray(tab, float)
    g = np.linspace(t[0, 0], t[-1, 0], 240)
    return [np.interp(z, g, PchipInterpolator(t[:, 0], t[:, i])(g)).astype(F) for i in range(1, t.shape[1])]


def loft(P, tab, n=2.4):
    """Seções superelípticas empilhadas. tab: (z, meia-largura, meia-profundidade, centro em f)."""
    a, b, c = curvas(tab, P[..., 2])
    x, y = np.abs(P[..., 0]) + 1e-4, np.abs(P[..., 1] - c) + 1e-4
    u, v = x / a, y / b
    s = u ** n + v ** n
    r = s ** (1 / n)
    k = r / s
    g = np.sqrt((k * u ** (n - 1) / a) ** 2 + (k * v ** (n - 1) / b) ** 2)
    return (r - 1) / np.maximum(g, 1e-3)


def plano(P, c, n):
    """Positivo do lado para onde n aponta."""
    return (P - np.asarray(c, F)) @ np.asarray(uni(n), F)


def ang(P, c=0.):
    return np.arctan2(P[..., 0], P[..., 1] - c)


def boca_roupa(d, corte, esp=.9, fundo=2.2, k=.25):
    """Corta a peça num plano e cava a abertura, para a barra ter espessura."""
    return np.maximum(smax(d, corte, k), -np.maximum(d + esp, -(corte + fundo)))


# ---------- tronco ----------
TORSO = [(82, 17.4, 12.6, 0), (90, 17.0, 12.3, 0), (100, 15.7, 11.2, .3), (108, 14.9, 10.4, .6), (118, 16.0, 10.9, .6), (125, 16.9, 11.1, .3), (130, 16.4, 10.2, -.2), (134, 13.6, 9.0, -.8), (138, 9.9, 7.9, -1.1), (142, 7.4, 7.0, -1.1), (147, 6.6, 6.4, -.8)]


def pescoco(P, folga=0.):
    return cone(P, (0, -1.4, 136), (0, .1, 151), 6.2 + folga, 5.4 + folga)


def tronco(S, folga=0., manga=17., rm=(5.7, 6.9), dobras=.44, k=5.5, esp=.8):
    d = loft(S, TORSO) - folga
    s0, s1 = _v('braco') - DB * 3.5, _v('braco') + DB * manga
    m = cone(S, s0, s1 + DB * 6, rm[0] + folga, rm[1] + folga)
    d = smin(d, m, k)
    if dobras:
        x, f, z = S[..., 0], S[..., 1], S[..., 2]
        w = degrau(112, 92, z) * .9 + .55 * gau2(S, (15, 0, 128), (7, 12, 8))
        d = d - dobras * w * np.sin(z * .82 + 1.6 * np.sin(ang(S) * 2.0 + .6) + .16 * x) - dobras * .5 * w * np.sin(z * .45 - x * .5 + f * .22 + 1.)
    return d


def gau2(P, c, s):
    q = (P - np.asarray(c, F)) / np.asarray(s, F)
    return np.exp(-np.einsum('...i,...i->...', q, q))


MANGA, BARRA = 16.5, 88.5


def camiseta(P):
    S = espelho(P)
    d = tronco(S, 0, MANGA) - .55 * degrau(97, 89, S[..., 2])      # a barra abre um pouco por cima da calça
    return np.maximum(smax(d, S[..., 2] - 141.4 + .22 * S[..., 1], .3), -pescoco(S, .55))


def calca(barra=4.4, larg=(8.2, 6.5, 6.6, 6.0), dobra=.6):
    """Calça (ou bermuda, com a barra mais alta)."""
    tab = [(76, 14.5, 10.4, -.2), (86, 15.0, 10.8, -.2), (94, 14.9, 10.6, 0), (104, 14.0, 9.9, .3)]
    q, j, t = _v('coxa'), _v('canela'), _v('pe')

    def fn(P):
        S = espelho(P)
        z = S[..., 2]
        pel = smax(loft(S, tab), 81.5 - z, 5)
        perna = caminho(S, [q + [-1.2, -.2, -5], j + [0, .5, 3], j + [0, -.8, -13], t + [0, .3, -4]], larg, 3.0)
        d = smin(pel, perna, 5)
        # por baixo da camiseta a calça fica sempre para dentro
        d = smax(d, loft(S, TORSO) + 1.0 - 4 * degrau(87.5, 82, z), .6)
        a = np.arctan2(S[..., 0] - 9.6, S[..., 1])
        if dobra:
            w = degrau(27, 7, z) * dobra + .34 * np.exp(-((z - 50) / 8) ** 2) + .22 * np.exp(-((z - 79) / 7) ** 2)
            d = d - w * np.sin(z * .98 + 1.5 * np.sin(a + 1.) + .8 * np.sin(2 * a))
            d = smin(d, S_perna(S, z), 2.5)
        # bolsos de trás e costura lateral
        d = d - .28 * degrau(.35, -.15, caixa(S, (7.6, -10.6, 84), (3.6, 3, 4.2), 1.0))
        d = d + .22 * np.exp(-((S[..., 1] + .4) / .34) ** 2) * (S[..., 0] > 9.6) * degrau(100, 96, z)
        return smax(d, z - 99.5, .3)
    return fn


def S_perna(S, z):
    """Tecido acumulado sobre o tênis."""
    return toro(S, (10.0, -.4, 7.8), 5.9, 1.5, rotmat(-9, 0, 0), (1.0, 1.12))


def bermuda():
    return calca(53.0, (8.6, 9.0, 9.2, 9.2), .0)


# ---------- pele: pernas, braços e mãos ----------
def pernas(alto=64.):
    j, t = _v('canela'), _v('pe')

    def fn(P):
        S = espelho(P)
        d = caminho(S, [_v('coxa') - [0, 0, 10], j + [0, .3, 3], j + [0, -.3, -5]], [7.6, 5.7, 5.2], 2)
        d = smin(d, esf(S, j + [0, 2.0, .5], 4.3), 3)
        d = smin(d, caminho(S, [j + [0, -.4, -4], j + [.3, -2.2, -14], t + [0, .3, 6], t + [0, .3, -3]], [5.1, 5.5, 3.75, 3.7], 3), 3)
        return smax(d, S[..., 2] - alto, .3)
    return fn


def eixo_mao():
    u = DM
    n = uni(np.array([.71, 0, .70]) - np.dot([.71, 0, .70], u) * u)
    v = np.cross(n, u)
    v = v if v[1] > 0 else -v
    return np.stack([u, v, n], -1).astype(F)


def mao_pts(p):
    return _v('mao') + eixo_mao() @ np.asarray(p, float)


DEDOS = [((8.2, 2.95, .1), 6.7, 7, .98), ((8.7, .98, .25), 7.3, 1.5, 1.02), ((8.4, -.95, .15), 6.8, -4, .98), ((7.7, -2.75, -.1), 5.5, -10, .88)]


def bracos():
    b, a, m = _v('braco'), _v('anteb'), _v('mao')
    E = eixo_mao()

    def fn(P):
        S = espelho(P)
        d = caminho(S, [b, b + DB * 13, a], [5.0, 4.55, 3.95], 3)
        d = smin(d, caminho(S, [a, a + DA * 7, m - DA * 2, m + DA * 1], [3.9, 4.15, 2.75, 2.7], 3), 2.5)
        d = smax(d, -plano(S, b + DB * 7, DB), .3)
        L = (S - np.asarray(m, F)) @ E
        L2 = L * np.array([1, 1, 1.32], F)
        p = caixa(L2, (4.7, 0, 0), (4.4, 3.75, 1.75), 1.7)
        p = smin(p, capsula(L2, (-2, 0, 0), (2.4, 0, 0), 2.75), 2.2)
        p = smin(p, elip(L2, (3.1, 2.4, -.9), (2.9, 1.7, 1.5)), 1.6)
        ded = None
        for (o, c, an, r) in DEDOS:
            o = np.array(o)
            t = np.radians(an)
            d1 = np.array([np.cos(t) * .985, np.sin(t), -.17])
            d2 = np.array([np.cos(t) * .86, np.sin(t) * .8, -.52])
            k1 = o - d1 * 1.5
            k2 = o + d1 * c * .47
            k3 = k2 + d2 * c * .50
            e = np.minimum(cone(L, k1, k2, r, r * .97), cone(L, k2, k3, r * .97, r * .82))
            ded = e if ded is None else smin(ded, e, .22)
        p = smin(p, ded, 1.1)
        pol = caminho(L, [(1.6, 2.2, -.7), (4.4, 4.9, -1.2), (7.2, 6.1, -1.6)], [1.5, 1.18, .92], .5)
        p = smin(p, pol, 1.2)
        return smin(d, p, 1.6)
    return fn


# ---------- tênis ----------
def sola_2d(S, f=0.):
    q = np.stack([S[..., 0], S[..., 1]], -1)
    a, b = np.array([9.7, -5.2], F), np.array([10.9, 10.2], F)
    ba = b - a
    h = np.clip((q - a) @ ba / (ba @ ba), 0, 1)
    return comp(q - a - h[..., None] * ba) - (4.35 + .75 * degrau(.1, .95, h) - .55 * np.exp(-((h - .42) / .2) ** 2)) - f


ETEN = 1.13


def _tenis(P):
    """O tênis é desenhado em tamanho real e entra um pouco maior."""
    c = np.array([10.2, -1.5, 0], F)
    return (espelho(P) - c) / ETEN + c


def solado(P):
    S = _tenis(P)
    f, z = S[..., 1], S[..., 2]
    b = .06 * np.maximum(f - 9, 0) ** 1.6 * .35
    s = sola_2d(S, .1 + .16 * np.sin(z * 4.2))
    q = np.stack([s + .5, np.abs(z - b - 1.35) - .85], -1)
    d = comp(np.maximum(q, 0)) + np.minimum(q.max(-1), 0) - .5
    # sulcos e biqueira
    d = smin(d, smax(np.maximum(sola_2d(S, .18), 10.5 + .05 * (S[..., 0] - 10.9) ** 2 - f), np.abs(z - 2.9) - 1.5, .5), .4)
    return d


def cabedal(P):
    S = _tenis(P)
    f, z = S[..., 1], S[..., 2]
    d = smax(sola_2d(S, -.35), 1.2 - z, .4)
    # altura do peito do pé ao bico
    topo = np.interp(f, [-11, -6, -1, 3, 8, 12, 16], [10.0, 10.2, 9.9, 8.6, 6.3, 5.0, 3.4]).astype(F)
    d = smax(d, (z - topo) * .86, 3.0)
    lado = np.abs(S[..., 0] - 10.2) - np.interp(z, [1, 4, 8, 11], [5.3, 5.0, 3.9, 3.7]).astype(F)
    d = smax(d, lado, 1.6)
    d = smin(d, toro(S, (9.9, -2.2, 9.6), 3.9, .85, rotmat(8, 0, 0), (1.0, 1.12)), .8)
    d = smax(d, -cone(S, (9.9, -2.0, 6), (9.9, -2.4, 14), 3.5, 3.9), .3)
    # lingueta e reforço do calcanhar
    d = smin(d, caixa(S, (10.0, 3.0, 8.7), (2.2, .55, 2.0), .5, rotmat(-34, 0, 0)), .5)
    d = d - .16 * degrau(.3, -.2, elip(S, (9.7, -8.2, 5), (5, 3.2, 3.6)))
    return d


def cadarcos():
    ps = []
    for i, (f, l) in enumerate([(5.0, 2.3), (6.7, 2.4), (8.4, 2.4)]):
        n = 7
        t = np.linspace(-1, 1, n)
        x = 10.15 + .06 * f + t * l
        P = np.stack([(x - 10.2) * ETEN + 10.2, np.full(n, (f + 1.5) * ETEN - 1.5), np.full(n, 13.)], -1).astype(F)
        for _ in range(30):
            P[:, 2] -= cabedal(P) * .8
        N = grad(cabedal, P)
        P = P + N * .10
        ps.append(fita('l', P, np.full(n, .52), np.full(n, .30), N, 6))
    o = objeto('cadarcos', *espelhar(juntar(ps)))
    arrumar_normais(o)
    return o


# ---------- gola polo e distintivo ----------
def gola(sobre, aba=3.4):
    """Gola dobrada em volta do pescoço, aberta na frente."""
    n, m = 25, 4
    V, Q = [], []
    for i in range(n):
        t = -1 + 2 * i / (n - 1)          # -1 .. 1 (frente-esq -> trás -> frente-dir)
        a = np.pi - t * (np.pi - .20)     # 0 = frente
        ca, sa = np.cos(a), np.sin(a)
        fr = (1 + ca) / 2                 # 1 na frente
        topo = np.array([sa * (7.3 - .2 * fr), -.7 + ca * (7.0 + .5 * fr), 146.0 - 4.4 * fr ** 1.3])
        ponta = np.exp(-((abs(t) - 1) / .16) ** 2)
        fora = np.array([sa, ca, 0.])
        ab = aba * (1 + .55 * ponta)
        base = topo + fora * (2.35 - .5 * ponta) + np.array([sa * 1.0 * ponta, .5 * ponta, -ab])
        for j in range(m):
            s = j / (m - 1)
            p = topo * (1 - s) + base * s + fora * .75 * np.sin(np.pi * s) ** .8 + np.array([0, 0, .45 * np.sin(np.pi * s)])
            V.append(p)
        V.append(topo + np.array([-sa * .5, -ca * .5, -3.0]))   # parte interna, encostada no pescoço
    V = np.array(V, F)
    L = m + 1
    fora_ = np.arange(len(V)) % L != m
    for _ in range(12):   # nada da gola pode atravessar a camiseta
        d = sobre(V) - .42
        V[fora_] -= (np.minimum(d, 0)[:, None] * grad(sobre, V))[fora_]
    for i in range(n - 1):
        for j in range(m - 1):
            Q.append([i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j])
        Q.append([i * L + m, i * L, (i + 1) * L, (i + 1) * L + m])
    o = objeto('gola', V, Q)
    arrumar_normais(o)
    aplicar(o, 'SOLIDIFY', thickness=.0042, offset=1.)
    arrumar_normais(o)
    o.data.shade_smooth()
    aplicar(o, 'WEIGHTED_NORMAL', keep_sharp=False)
    return o


def gola_por_baixo():
    """Gola da camiseta com a jaqueta por cima: pontas soltas na abertura e só a borda aparecendo em volta do pescoço."""
    n, m = 49, 6
    V, Q, solta = [], [], []
    for i in range(n):
        t = -1 + 2 * i / (n - 1)
        a = np.pi - t * (np.pi - .20)                  # 0 = frente
        ca, sa = np.cos(a), np.sin(a)
        fr = (1 + ca) / 2
        q = np.clip((np.pi - abs(np.pi - a) - .42) / .42, 0, 1)
        q = q * q * (3 - 2 * q)                        # 0 na abertura da jaqueta, 1 onde a jaqueta cobre
        ponta = np.exp(-((abs(t) - 1) / .13) ** 2)
        fora = np.array([sa, ca, 0.])
        topo = np.array([sa * (7.05 + .25 * fr), -.7 + ca * (6.9 + .6 * fr), 146.4 - 4.7 * fr ** 1.3])
        sai = (2.3 - .5 * ponta) * (1 - q) + .5 * q
        cai = 3.3 * (1 + .55 * ponta) * (1 - q) + 4.6 * q
        base = topo + fora * sai + np.array([sa * ponta, .5 * ponta, -cai])
        for j in range(m):
            k = j / (m - 1)
            V.append(topo * (1 - k) + base * k + fora * (.75 - .4 * q) * np.sin(np.pi * k) ** .8 + np.array([0, 0, .45 * np.sin(np.pi * k)]))
            solta.append(1 - q)
        V.append(topo + np.array([-sa * .5, -ca * .5, -3.0]))
        solta.append(0)
    V, solta = np.array(V, F), np.array(solta, F)
    for _ in range(20):                                # a parte solta pousa sobre a camiseta
        V -= (np.minimum(camiseta(V) - .42, 0) * solta)[:, None] * grad(camiseta, V)
    L = m + 1
    for i in range(n - 1):
        for j in range(m - 1):
            Q.append([i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j])
        Q.append([i * L + m, i * L, (i + 1) * L, (i + 1) * L + m])
    o = objeto('gola_jaqueta', V, Q)
    arrumar_normais(o)
    aplicar(o, 'SOLIDIFY', thickness=.0042, offset=1.)
    arrumar_normais(o)
    o.data.shade_smooth()
    aplicar(o, 'WEIGHTED_NORMAL', keep_sharp=False)
    return o
