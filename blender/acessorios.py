"""Jaqueta, saia, avental, beca, mochila e acessórios de cabeça."""
import numpy as np
from corpo import *
from corpo import _v
from cabelos import CC, CR, az, tubo, unir, sobre
from rosto import BASE, crosta, do_olho


def assentar(fn, P, alvo, n=14):
    """Encosta uma lista de pontos na superfície fn, à distância alvo."""
    P = np.asarray(P, F).copy()
    for _ in range(n):
        P -= ((fn(P) - alvo) * .8)[:, None] * grad(fn, P)
    return P


def suave(pts, n):
    """Curva suave (Catmull-Rom) por pontos de controle."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for t in np.linspace(0, len(p) - 3 - 1e-6, n):
        i = int(t)
        u = t - i
        a, b, c, d = p[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out)


def peca(nome, partes, cor=(1, 1, 1)):
    o = objeto(nome, *juntar(partes))
    arrumar_normais(o)
    pintar(o, cor)
    return o


# ---------- jaqueta do ensino médio ----------
def jaqueta(P):
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    b, a, m = _v('braco'), _v('anteb'), _v('mao')
    d = loft(S, TORSO) - 1.35
    mg = caminho(S, [b - DB * 3.5, b + DB * 10, a, a + DA * 12, m - DA * 1.5], [6.9, 7.1, 6.3, 5.8, 5.2], 3)
    # sanfona do punho e dobras do cotovelo
    t = plano(S, a, DA)
    mg = mg - .42 * np.sin(t * .95 + 1.2 * np.sin(np.arctan2(f, z - 100))) * np.exp(-((t - 1) / 13) ** 2)
    mg = smin(mg, cone(S, m - DA * 4.6, m + DA * 3, 4.35, 4.2), .8)
    d = smin(d, mg, 5.0)
    w = degrau(114, 94, z) + .6 * gau2(S, (15, 0, 126), (7, 12, 8))
    d = d - .5 * w * np.sin(z * .70 + 1.7 * np.sin(ang(S) * 2.0 + .6) + .16 * x) * degrau(88, 93, z)
    # barra canelada
    d = smin(d, smax(loft(S, TORSO) - 1.0, z - 91.0, .8), .8)
    # abertura da frente
    larg = np.interp(z, [86, 92, 118, 134, 140], [1.9, 2.0, 3.6, 5.6, 6.2]).astype(F)
    d = smax(d, -np.maximum(x - larg, 2 - f), .5)
    # gola e capuz
    d = np.maximum(d, -pescoco(S, .9))
    d = smax(d, z - 143, .5)
    cap = caminho(S, [(6.4, 7.8, 133.0), (9.2, 4.2, 137.8), (10.2, -2.6, 141.2), (6.0, -9.4, 143.0), (0, -10.8, 143.2)], [1.1, 1.6, 2.1, 2.4, 2.4], .8)
    sac = smax(elip(S, (0, -11.4, 137.4), (10.2, 4.4, 8.6)), -elip(S, (0, -9.0, 145.5), (6.6, 4.4, 6.5)), 1.0)
    d = smin(d, smin(cap, sac, 2.0), .9)
    # bolsos
    d = d - .22 * degrau(.35, -.2, caixa(S, (9.4, 11.5, 97.5), (3.6, 4, 5.2), 1.2, rotmat(0, -12, 0)))
    return d


def beca(P):
    tab = [(20, 28.5, 24.5, -.5), (50, 23.6, 19.6, -.2), (80, 19.8, 15.2, 0), (100, 17.8, 12.9, .2), (118, 17.8, 12.4, .4), (126, 18.0, 12.4, .2), (131, 16.6, 11.2, -.3), (135, 13.8, 9.8, -.8), (139, 10.3, 8.7, -1.0), (143, 8.0, 7.7, -1.0), (148, 7.2, 7.0, -.8)]
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    b, m = _v('braco'), _v('mao')
    a = ang(S)
    d = loft(S, tab, 2.15) - 1.35 * np.sin(a * 10 + .5 * np.sin(z * .05)) * degrau(112, 40, z)
    c1 = m - DA * 1.0
    mg = cone(S, b - DB * 3.5, c1 + DA * 4 + [0, 0, -3.5], 6.8, 10.2)
    t = plano(S, b, DB)
    mg = mg - .5 * np.sin(t * .55 + 2 * np.sin(np.arctan2(f, plano(S, b, [.71, 0, .71])))) * degrau(8, 26, t)
    d = smin(d, mg, 5.0)
    # decote em V
    dec = np.maximum((x - (z - 124) * .42) * .9, 0 - f)
    d = smax(d, -dec, .5)
    d = np.maximum(d, -pescoco(S, .8))
    return smax(d, z - 144.5, .4)


def estola(P):
    """Faixa colorida que cai pela frente da beca."""
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    base = beca(P)
    cx = np.interp(z, [70, 100, 124, 134, 141, 146], [7.6, 7.4, 6.9, 7.6, 8.0, 8.0]).astype(F)
    faixa_ = np.maximum(np.abs(x - cx) - 2.7, 72 + 1.6 * np.abs(x - cx) - z)
    faixa_ = np.maximum(faixa_, np.where(z < 133, -f, -1))
    atras = np.maximum(np.abs(z - 141.5 - .0 * x) - 2.6, f - 1.0)
    reg = np.minimum(faixa_, np.maximum(atras, x - 10.5))
    return smax(np.abs(base - .30) - .38, reg, .25)


def avental(P):
    tab = [(56, 17.6, 13.6, .5), (75, 17.4, 13.2, .3), (90, 17.3, 12.7, 0), (100, 15.9, 11.5, .3), (108, 15.1, 10.7, .6), (118, 16.2, 11.2, .6), (125, 16.9, 11.3, .3), (130, 16.4, 10.4, -.2), (134, 13.6, 9.2, -.8), (140, 9, 7.6, -1.1)]
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    b = loft(S, tab) - .35 * np.sin(ang(S) * 9) * degrau(95, 66, z)
    corpo = np.maximum(np.maximum(x - np.interp(z, [58, 64, 96, 104, 112, 130], [13.2, 14.4, 15.0, 13.6, 9.6, 7.8]).astype(F), np.maximum(z - 129.5, 62 - z)), -f)
    cinta = np.maximum(np.abs(z - 104) - 1.3, -999)
    d = smax(np.abs(b - .62) - .34, np.minimum(corpo, cinta), .25)
    # bolso da frente
    d = smin(d, smax(np.abs(b - .95) - .55, np.maximum(np.maximum(x - 7.6, np.abs(z - 82) - 6.0), -f), .3), .15)
    # laço nas costas
    d = smin(d, elip(S, (3.2, -12.2, 104.2), (3.1, .9, 1.7), rotmat(0, -14, 0)), .3)
    return smin(d, caminho(S, [(.6, -12.2, 103.6), (2.2, -12.8, 97), (3.0, -13.0, 91.5)], [.6, .75, .9], .2), .3)


def alcas_avental():
    fn = lambda Q: tronco(espelho(Q), 0, 17, dobras=0)
    p = assentar(fn, suave([(7.0, 11, 128.5), (8.2, 7, 136), (7.8, -2, 142), (4, -7.4, 143), (0, -8, 143)], 14), .5)
    p[-1, 0] = 0
    return peca('avental_alcas', [espelhar(fita('a', p, np.full(14, .85), np.full(14, .3), grad(fn, p), 6))])


# ---------- mochila ----------
def mochila(P):
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    af = np.array([1, 1, 1], F)
    d = caixa(S, (0, -18.6, 118.5), (12.2 - 0, 6.0, 15.2), 5.6)
    d = smax(d, (x - 12.4 + .10 * np.maximum(z - 116, 0)) * .95, 2)
    b = caixa(S, (0, -24.6, 111.8), (9.4, 3.2, 7.4), 2.9)
    d = smin(d, b, .5)
    d = smin(d, caixa(S, (12.2, -18.4, 109.6), (2.0, 4.0, 5.8), 1.9), .5)
    # vinco dos zíperes
    d = d + .30 * np.exp(-((plano(S, (0, -20.4, 0), (0, 1, 0))) / .42) ** 2) * degrau(110, 113, z)
    d = d + .26 * np.exp(-((z - 116.4) / .36) ** 2) * (f < -24.5)
    d = d - .12 * np.sin(x * .5 + z * .35) * np.sin(z * .4)
    return smin(d, toro(S, (0, -15.2, 133.6), 2.6, .62, rotmat(0, 90, 0) @ rotmat(90, 0, 0), (1.0, 1.0)), .3)


def alcas_mochila():
    fn = lambda Q: tronco(espelho(Q), 0, 17, dobras=0)
    c = suave([(6.4, -12.5, 131), (7.6, -8.4, 138.5), (8.8, -1, 140), (9.6, 6, 136), (10.4, 11, 128), (12.0, 11, 119), (14.6, 7, 111.5), (15.0, -2, 107.5), (12, -11, 106)], 26)
    p = assentar(fn, c, 1.15)
    p[0], p[-1] = c[0], c[-1]
    N = grad(fn, p)
    t = np.linspace(0, 1, 26)
    lar = np.interp(t, [0, .1, .55, .68, .74, 1], [1.9, 2.35, 2.25, 1.8, .95, .95])
    alt = np.interp(t, [0, .1, .55, .68, .74, 1], [.7, .95, .9, .7, .4, .4])
    return peca('mochila_alcas', [espelhar(fita('a', p, lar, alt, N, 8))], (.62, .62, .66))


# ---------- cabeça ----------
def bone(P):
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    c = elip(S, CC + [0, .1, .4], CR + [1.75, 1.7, 2.3])
    c = c - .16 * np.cos(np.arctan2(P[..., 0], f + 1.2) * 6) * degrau(17, 12, z)
    corte = 6.3 - .10 * (f + 1.2) * -1 - z
    c = boca_roupa(c, corte * .98, .55, 3.0, .3)
    c = smin(c, elip(S, (0, -1.0, 17.0), (1.15, 1.15, .75)), .15)
    # aba curva
    q = np.sqrt((x / 9.6) ** 2 + ((f - 7.5) / 14.6) ** 2)
    zz = 7.9 - .034 * x * x - .055 * np.maximum(f - 9, 0) ** 1.25
    ab = np.maximum((q - 1) * 8.4, np.maximum(np.abs(z - zz) - .34, 5 - f))
    return smin(c, ab - .14, .25)


def capelo(P):
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    c = elip(S, CC + [0, 0, .3], CR + [1.7, 1.6, 2.0])
    c = boca_roupa(c, 6.6 + .10 * (f + 1.2) - z, .55, 3.0, .3)
    R = rotmat(-5, 0, 45)
    q = caixa(P, (0, -1.0, 16.6), (14.0, 14.0, .55), .3, rotmat(-5, 0, 0) @ rotmat(0, 0, 45))
    d = smin(smax(c, z - 16.5, .5), q, .5)
    return smin(d, elip(S, (0, -1.0, 17.4), (1.2, 1.2, .55)), .2)


def pingente():
    t = np.linspace(0, 1, 9)
    a = suave([(0, -1, 17.8), (6, 2.2, 17.5), (12.9, 5.6, 17.4), (14.6, 6.4, 15.6), (14.7, 6.5, 9.4)], 14)
    n = np.tile([0, .3, 1.], (14, 1)); n[-5:] = [1, 0, 0]
    P = [fita('p', a, np.full(14, .30), np.full(14, .30), n, 5)]
    b = np.array([[14.7, 6.5, 9.8], [14.7, 6.5, 9.0], [14.7, 6.5, 8.4], [14.7, 6.5, 5.6], [14.7, 6.5, 3.9]])
    P.append(fita('p', b, np.array([.45, .8, .62, 1.05, 1.25]), np.array([.45, .8, .62, 1.05, 1.25]), np.tile([1., 0, 0], (5, 1)), 8))
    return peca('capelo_pingente', P)


def anel_lente(c, rx, rz, gira, n=20, k=2.6):
    P, N = [], []
    R = rotmat(0, 0, -gira)
    for i in range(n + 1):
        t = 2 * np.pi * i / n
        x, z = np.cos(t), np.sin(t)
        e = (abs(x) ** k + abs(z) ** k) ** (-1 / k)
        P.append(c + R @ np.array([x * e * rx, -.018 * (x * e * rx) ** 2, z * e * rz]))
        N.append(R @ np.array([x, 0, z]))
    return np.array(P), np.array(N)


def oculos(escuro=False):
    c = np.array([4.75, 11.35, .1])
    P, N = anel_lente(c, 4.25, 3.75, 11)
    n = len(P)
    ps = [fita('o', P, np.full(n, .34), np.full(n, .30), N, 6, False)]
    po = np.array([[.95, 12.05, .9], [.45, 12.45, 1.15], [0, 12.55, 1.2]])
    ps.append(fita('o', po, np.full(3, .32), np.full(3, .30), np.tile([0, 0, 1.], (3, 1)), 6, False))
    h = suave([(8.7, 10.5, 1.1), (10.6, 8.2, 1.6), (11.4, 3, 2.2), (11.7, -1.0, 2.6), (11.4, -3.4, 1.0), (11.0, -4.2, -1.4)], 10)
    ps.append(fita('o', h, np.full(10, .30), np.full(10, .42), np.tile([0, 0, 1.], (10, 1)), 6))
    arm = peca('oculos_armacao', [espelhar(juntar(ps))])
    if not escuro:
        return [arm]
    m = n - 1
    V = np.vstack([P[:-1] + [0, .05, 0], [c + rotmat(0, 0, -11) @ np.array([0, .35, 0])]])
    Q = [[i, m, (i + 1) % m] for i in range(m)]
    V2 = V - [0, .3, 0]
    ln = peca('oculos_lente', [espelhar(juntar([(V, Q), (V2, [q[::-1] for q in Q])]))])
    return [arm, ln]


def fone():
    n = 22
    t = np.linspace(-.02, 1.02, n) * np.pi
    P = np.stack([13.3 * np.cos(t), np.full(n, -1.2), 2.2 + 16.0 * np.abs(np.sin(t)) ** .85 * np.sign(np.sin(t) + 1e-9)], -1)
    N = np.stack([np.cos(t), 0 * t, np.sin(t)], -1)
    arco_ = peca('fone_arco', [fita('f', P, np.full(n, 1.25), np.interp(np.abs(t / np.pi - .5), [0, .3, .5], [.75, .55, .4]), N, 8)])

    def concha(P):
        S = espelho(P)
        q = S - np.array([12.5, -1.0, -.3], F)
        r = np.sqrt((q[..., 1] / 1.0) ** 2 + (q[..., 2] / 1.12) ** 2)
        return smax(r - 4.0, np.abs(q[..., 0] - .6) - 1.35, 1.0) + .35 * np.exp(-((q[..., 0] + .15) / .28) ** 2) - .25 * degrau(2.4, 1.9, r) * (q[..., 0] > 1)
    return arco_, concha


def cachecol(P):
    S = espelho(P)
    x, f, z = P[..., 0], P[..., 1], P[..., 2]
    a = np.arctan2(x, f + .9)
    r = np.sqrt((x / 1.04) ** 2 + (f + .9) ** 2)
    d = None
    for z0, R, rr, fase in ((139.6, 8.8, 2.35, 0.), (143.0, 8.1, 2.2, 2.)):
        zc = z0 - 1.9 * np.cos(a) + .5 * np.sin(2 * a + fase)
        q = np.sqrt((r - R - .9 * np.cos(a)) ** 2 + ((z - zc) * .92) ** 2) - rr - .16 * np.sin(a * 13 + z * 1.2)
        d = q if d is None else smin(d, q, .5)
    pt = [(3.4, 10.6, 137.6), (4.8, 12.6, 132), (5.8, 13.2, 125), (6.4, 13.4, 116.5)]
    q = P * np.array([1, 1.7, 1], F)
    tail = caminho(q, [np.array(p) * [1, 1.7, 1] for p in pt], [2.0, 2.9, 3.1, 3.2], .5)
    tail = smax(tail, 115 + .8 * np.sin(x * 4.2) - z, .15) - .14 * np.sin(x * 2.6)
    return smin(d, tail, .6)


def coroa():
    n = 40
    V, Q = [], []
    for i in range(n):
        a = 2 * np.pi * i / n
        p = i % 5
        alto = [5.4, 3.3, 2.1, 2.1, 3.3][p]
        for z, k in ((0, 1.0), (1.3, 1.0), (alto * .75, 1.045), (alto, 1.07)):
            V.append([np.sin(a) * 11.6 * k, -1.2 + np.cos(a) * 12.6 * k, 9.4 + z + .06 * 12 * -np.cos(a) * .6])
    for i in range(n):
        j = (i + 1) % n
        for k in range(3):
            Q.append([i * 4 + k, j * 4 + k, j * 4 + k + 1, i * 4 + k + 1])
    o = objeto('coroa', np.array(V), Q)
    arrumar_normais(o)
    aplicar(o, 'SOLIDIFY', thickness=.006, offset=1.)
    aplicar(o, 'EDGE_SPLIT', split_angle=.9)
    o.data.shade_smooth()
    pintar(o, (1, 1, 1))
    jo = []
    for i in range(0, 8):
        a = 2 * np.pi * i / 8
        jo.append(icos([np.sin(a) * 12.9, -1.2 + np.cos(a) * 13.9, 9.4 + 2.2 - .43 * np.cos(a)], .8))
        jo.append(icos([np.sin(a) * 13.0, -1.2 + np.cos(a) * 14.0, 9.4 + 6.0 - .43 * np.cos(a)], .72))
    j = peca('coroa_joias', jo)
    c = np.ones((len(j.data.vertices), 3), F)
    cores = [(.85, .12, .16), (1, .82, .3), (.12, .42, .85), (1, .82, .3), (.10, .60, .30), (1, .82, .3), (.62, .20, .70), (1, .82, .3)]
    k = len(jo[0][0])
    for i in range(16):
        c[i * k:(i + 1) * k] = cores[i // 2 * 2 % 8] if i % 2 == 0 else (1, .86, .42)
    pintar(j, c)
    return o, j


def icos(c, r, esc=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2 if r > 2 else 1, radius=r)
    v = np.array([x.co[:] for x in bm.verts]) * esc + np.asarray(c, float)
    q = [[x.index for x in f.verts] for f in bm.faces]
    bm.free()
    return v, q


def distintivo(fn, x=7.8, z=125.5, r=2.4, nome='distintivo'):
    """Escudo redondo da escola, assentado no peito."""
    n = 14
    c = assentar(fn, [(x, 14, z)], .1)
    N = grad(fn, c)[0]
    u = uni(np.cross([0, 0, 1.], N))
    w = np.cross(N, u)
    V, Q, C = [], [], []
    for k, (rr, h, cor) in enumerate([(r, .0, (1, .80, .25)), (r, .45, (1, .80, .25)), (r * .80, .55, (1, .80, .25)), (r * .78, .40, (.98, .96, .90)), (0, .45, (.98, .96, .90))]):
        for i in range(n):
            t = 2 * np.pi * i / n
            V.append(c[0] + (u * np.cos(t) + w * np.sin(t)) * rr + N * h)
            C.append(cor)
    for k in range(4):
        for i in range(n):
            Q.append([k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i])
    b = len(V)
    for i in range(10):          # estrela
        t = 2 * np.pi * i / 10 + np.pi / 2
        rr = r * (.62 if i % 2 == 0 else .27)
        V.append(c[0] + (u * np.cos(t) + w * np.sin(t)) * rr + N * .62)
        C.append((.80, .16, .12))
    V.append(c[0] + N * .85); C.append((.95, .25, .18))
    Q += [[b + i, b + (i + 1) % 10, b + 10] for i in range(10)]
    o = objeto(nome, np.array(V), Q)
    arrumar_normais(o)
    pintar(o, np.array(C))
    return o


def pulseira():
    m, n = _v('mao') - DA * 2.4, 18
    E = eixo_mao()
    t = 2 * np.pi * np.arange(n + 1) / n
    P = np.array([m + E[:, 1] * np.cos(a) * 3.05 + E[:, 2] * np.sin(a) * 2.85 for a in t])
    N = np.array([E[:, 1] * np.cos(a) + E[:, 2] * np.sin(a) for a in t])
    v, q = fita('p', P, np.full(n + 1, .72), np.full(n + 1, .34), N, 6, False)
    o = objeto('pulseira', v, q)
    arrumar_normais(o)
    cores = np.array([(.85, .25, .18), (.16, .40, .79), (.14, .54, .29), (.80, .42, .10)])
    pintar(o, np.repeat(cores[(np.arange(n + 1) // 2) % 4], 6, 0))
    return o


def laco(c=(9.6, .4, 12.6), nome='laco'):
    """Laço de fita cheio: duas alças com vinco, nó no meio e duas pontas."""
    c, R = np.array(c, float), rotmat(8, 40, -10)

    def fn(P):
        q = (P - np.asarray(c, F)) @ R
        x, f, z = np.abs(q[..., 0]), q[..., 1], q[..., 2]
        abre = .75 + .42 * np.clip(x, 0, 4.6)                       # a alça abre para fora
        d = elip(np.stack([x, f, z], -1), (2.75, 0, .35), (2.75, 1.25, 2.35))
        d = smax(d, np.abs(z - .35) - abre, .5)
        d = d + .26 * np.exp(-((z - .35 - .10 * x) / .34) ** 2) * degrau(4.6, 1.0, x) * (np.abs(f) > .2)
        pont = cone(np.stack([x, f, z], -1), (.5, -.1, -.6), (2.3, -.1, -3.7), .55, 1.05)
        d = smin(d, smax(pont, np.abs(f + .1) - .42, .2), .25)
        return smin(d, elip(q, (0, .15, .1), (1.02, 1.25, 1.15)), .12)
    lo, hi = c - 8, c + 8
    o = esculpir(nome, fn, lo, hi, .2, 520, sim=False)
    pintar(o, (1, 1, 1))
    return o


def liga_coque():
    n = 16
    t = 2 * np.pi * np.arange(n + 1) / n
    c, R = np.array([0, -9.4, 11.8]), rotmat(-38)
    P = np.array([c + R @ np.array([np.cos(a) * 3.9, np.sin(a) * 3.9, 0]) for a in t])
    N = np.array([R @ np.array([np.cos(a), np.sin(a), 0]) for a in t])
    return peca('cabelo_coque_liga', [fita('l', P, np.full(n + 1, .9), np.full(n + 1, .6), N, 6, False)])


def saia_pregas(barra=55.5, n=22):
    """Saia de pregas modelada em malha: cada prega tem face larga, dobra e fundo."""
    perfil = [(101.5, 14.2, 10.0, .3, .0), (94, 14.7, 10.3, .2, .1), (88.4, 15.5, 11.1, .2, .3), (84, 16.9, 12.5, .1, .6), (70, 19.6, 15.8, .2, 1.0), (barra, 22.0, 18.6, .2, 1.35)]
    dentro = [(0., 0.), (.62, 0.), (.80, -1.55), (.90, -1.55)]
    V, Q = [], []
    m = n * len(dentro)
    for z, a, b, c, k in perfil:
        for i in range(n):
            for u, dr in dentro:
                t = 2 * np.pi * (i + u + .19) / n
                sx, cy = np.sin(t), np.cos(t)
                e = (np.abs(sx) ** 2.15 + np.abs(cy) ** 2.15) ** (-1 / 2.15)
                V.append((sx * e * (a + dr * k), c + cy * e * (b + dr * k), z))
    for r_ in range(len(perfil) - 1):
        for i in range(m):
            j = (i + 1) % m
            Q.append([r_ * m + i, r_ * m + j, (r_ + 1) * m + j, (r_ + 1) * m + i])
    o = objeto('saia', np.array(V), Q)
    arrumar_normais(o)
    aplicar(o, 'SOLIDIFY', thickness=.006, offset=-1.)
    aplicar(o, 'EDGE_SPLIT', split_angle=.75)
    o.data.shade_smooth()
    c = np.ones((len(o.data.vertices), 3), F)
    pintar(o, c)
    return o
