"""Caramelo, o vira-lata: corpo, focinho, orelhas, rabo, coleira e olhos."""
import numpy as np
from acessorios import *

JC = dict(raiz=(0, 0, 0), quadril=(0, -17, 42), coluna=(0, -5, 43), peito=(0, 9, 43), pescoco=(0, 18, 48), cabeca=(0, 27.5, 62), maxilar=(0, 33, 62.5), focinho=(0, 50, 64),
          orelha=(6.2, 27.5, 75), orelhaf=(15, 30, 68), cauda1=(0, -26, 47), cauda2=(0, -33, 55), cauda3=(0, -34.5, 64), caudaf=(0, -28, 71),
          braco=(7.2, 14.5, 37), anteb=(7.4, 12.6, 24), mao=(7.5, 14.6, 8), maof=(7.5, 21, 2.5), coxa=(7.4, -16, 38), canela=(8.0, -10.5, 24.5), pe=(8.0, -20.5, 13), pef=(8, -15, 2.5))
OLHO_C = np.array([4.9, 37.6, 71.4], F)
R_OLHO = 2.75


def boca_c(S):
    """Altura da linha da boca: sorriso que sobe até a bochecha."""
    f = S[..., 1]
    return 60.9 + .040 * np.maximum(43.5 - f, 0) ** 1.75


def abertura_c(S):
    v = S - OLHO_C
    e, a = np.degrees(np.arctan2(v[..., 2], v[..., 1])), np.degrees(np.arctan2(v[..., 0], v[..., 1])) - 6
    t = np.clip(np.abs(a) / 52, 0, 1)
    u = 40 * (1 - t ** 2.4) ** .6
    return np.radians(np.maximum(np.maximum(e - u, -.86 * u - e), (np.abs(a) - 52) * .8)) * R_OLHO


def corpo_c(P):
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    d = elip(S, (0, 12, 42), (10.4, 13.5, 12.6))
    d = smin(d, elip(S, (0, -4, 43.6), (8.7, 16, 9.8)), 9)
    d = smin(d, elip(S, (0, -17, 42.6), (9.4, 10.6, 10.8)), 8)
    # pernas da frente
    pf = caminho(S, [(6.8, 14.5, 38), (7.4, 12.8, 24), (7.5, 14.4, 8.5), (7.5, 15.2, 4)], [5.9, 3.9, 3.0, 3.1], 1.5)
    pf = smin(pf, elip(S, (7.5, 17.6, 3.0), (4.0, 5.4, 3.1)), 1.6)
    # pernas de trás
    pt = caminho(S, [(6.6, -16.5, 38), (8.0, -11.4, 25.5), (8.0, -19.6, 14), (8.0, -18.2, 4.4)], [7.4, 4.7, 2.9, 2.9], 2.2)
    pt = smin(pt, elip(S, (8.0, -14.8, 2.9), (3.9, 5.5, 3.0)), 1.6)
    d = smin(d, smin(pf, pt, .5), 4.5)
    for fc, xc in ((22.0, 7.5), (-10.2, 8.0)):         # dedos das patas
        for dx in (-1.35, 1.35):
            d = d + .55 * np.exp(-(((x - xc - dx) / .34) ** 2 + ((f - fc) / 2.6) ** 2)) * degrau(5.5, 2.5, z)
    d = smax(d, .15 - z, .3)
    # pescoço, crânio e focinho
    d = smin(d, cone(S, (0, 17, 47), (0, 27, 62), 8.8, 7.3), 6)
    d = smin(d, elip(S, (0, 30.5, 69.8), (9.9, 10.4, 9.6)), 4.5)
    d = smin(d, elip(S, (5.0, 34.5, 64.2), (4.6, 5.5, 4.4)), 4)
    foc = cone(S * np.array([.94, 1, 1.08], F), (0, 36, 64.8 * 1.08), (0, 46.5, 63.6 * 1.08), 5.7, 4.5)
    d = smin(d, foc, 3.2)
    d = smin(d, elip(S, (2.0, 46.6, 62.4), (2.7, 3.5, 2.6)), 1.2)
    d = smin(d, elip(S, (4.6, 37.0, 75.2), (2.6, 2.0, 1.2), rotmat(0, 14, 0)), 1.6)   # arco das sobrancelhas
    # boca aberta num sorriso
    zm = boca_c(S)
    fenda = np.maximum(np.maximum(np.abs(z - zm + .55 * degrau(38, 46, f)) - .20 - .85 * degrau(37, 46, f), 36.5 - f), x - 6.4)
    d = smax(d, -fenda, .35)
    # olhos
    d = smin(d, esf(S, OLHO_C, R_OLHO) - .30, .8)
    ab = abertura_c(S)
    d = smax(d, -np.maximum(ab, np.maximum(-esf(S, OLHO_C, R_OLHO) - .8, esf(S, OLHO_C, R_OLHO) - 3)), .25)
    d = np.maximum(d, -(esf(S, OLHO_C, R_OLHO) - .05))
    # orelhas dobradas
    n = np.array([.32, .86, .40]); n /= np.linalg.norm(n)
    c = np.array([6.0, 27.6, 75.0], F)
    q = S - c
    q = c + q + (q @ n.astype(F))[..., None] * (n * 1.15).astype(F)
    o = caminho(q, [(6.0, 27.4, 74.6), (9.4, 26.2, 79.6), (13.4, 26.6, 77.0), (15.6, 28.0, 70.6), (15.2, 29.4, 65.6)], [3.0, 3.7, 4.0, 3.5, 1.3], 1.5)
    d = smin(d, o, 1.3)
    # rabo enrolado para cima
    d = smin(d, caminho(S, [(0, -24, 46), (0, -30.5, 51), (0, -34.6, 58), (0, -34.6, 65), (0, -30.4, 70), (0, -26, 70.4)], [3.0, 2.9, 3.1, 3.2, 2.7, 1.1], 1.5), 2.2)
    return d


def pelagem(P):
    """Caramelo com peito, barriga, focinho, patas e ponta do rabo claros."""
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    base = np.array([.60, .265, .075], F)
    c = np.tile(base, (len(P), 1))

    def mist(m, cor):
        m = np.clip(m, 0, 1)[:, None]
        c[:] = c * (1 - m) + np.array(cor, F) * m
    cr = (.93, .76, .53)
    mist(.35 * degrau(46, 53, z) * degrau(12, -6, f) * (f > -26), (.44, .17, .04))
    mist(degrau(38.5, 34.5, z - .10 * f) * degrau(10, 6, x) * (z > 22), cr)                  # barriga
    mist(degrau(18, 23.5, f - .30 * (z - 42)) * degrau(9.5, 6, x) * (z < 58) * (z > 26), cr)  # peito
    mist(degrau(10.5, 7.5, z), cr)                                                            # patas
    mist(degrau(38.8, 42.5, f + .25 * (62 - z) - .45 * np.maximum(3 - x, 0) * (z > 65)) * (z > 54), cr)          # focinho
    mist(degrau(1.7, .8, x) * degrau(66, 69, z) * degrau(33, 37, f) * (z < 80), cr)           # listra da testa
    mist(degrau(-29.5, -27, f) * (z > 63) * (f < -20), cr)                                    # ponta do rabo
    mist(degrau(9.4, 11.4, x) * degrau(62, 66, z) * (f > 20), (.30, .115, .035))              # orelhas
    mist(.8 * np.exp(-((x - 4.6) / 1.5) ** 2 - ((z - 76.6) / 1.0) ** 2) * (f > 34), cr)       # pintinhas
    dentro = (np.abs(z - boca_c(S) + .5) < 1.2) & (f > 36) & (x < 6.3) & (corpo_c(P) > -9)
    v = grad(corpo_c, P, .15)
    mist(dentro * (np.abs(v[:, 2]) > .55) * (f < 48.5) * (z > 58) * 1.0, (.16, .03, .035))
    return c


def olho_dog():
    seg = 18
    V, C, Q, M = [], [], [], []
    an = [(0, (.01, .01, .01), 0), (24, (.012, .01, .01), 0), (27, (.20, .075, .02), 0), (43, (.33, .13, .035), 0), (46, (.02, .012, .01), 0), (50, (.02, .012, .01), 0), (53, (.92, .92, .92), 0), (95, (.9, .88, .86), 0)]
    for s in (1, -1):
        b = len(V)
        R = rotmat(4, 0, -13)
        for j, (p, c, _) in enumerate(an):
            for i in range(1 if j == 0 else seg):
                t, pr = 2 * np.pi * i / seg, np.radians(p)
                v = OLHO_C + R @ (np.array([np.sin(pr) * np.cos(t), np.cos(pr), np.sin(pr) * np.sin(t)]) * R_OLHO)
                V.append(v * [s, 1, 1])
                C.append(np.array(c) * (1.35 if j in (2, 3) and np.sin(t) < -.2 else 1))
        id_ = lambda j, i: b + (0 if j == 0 else 1 + (j - 1) * seg + i % seg)
        for j in range(len(an) - 1):
            for i in range(seg):
                q = [id_(j, i), id_(j + 1, i), id_(j + 1, i + 1), id_(j, i + 1)]
                q = q[:3] if j == 0 else q
                Q.append(q if s < 0 else q[::-1]); M.append(0)
        for az_, el, tam in ((-18, 20, .72), (16, -16, .32)):
            b1 = len(V)
            cx = np.array([np.sin(np.radians(az_)) * np.cos(np.radians(el)), np.cos(np.radians(az_)) * np.cos(np.radians(el)), np.sin(np.radians(el))])
            u = uni(np.cross(cx, [0, 0, 1])); w = np.cross(u, cx)
            for i in range(9):
                t = 2 * np.pi * i / 8
                q = cx * R_OLHO + (0 if i == 8 else 1) * tam * (u * np.cos(t) + w * np.sin(t))
                V.append(OLHO_C * [s, 1, 1] + q / np.linalg.norm(q) * (R_OLHO * 1.02 + .05)); C.append((1, 1, 1))
            for i in range(8):
                Q.append([b1 + 8, b1 + i, b1 + (i + 1) % 8]); M.append(1)
    o = objeto('dog_olhos', np.array(V), Q)
    arrumar_normais(o)
    pintar(o, np.array(C))
    o.data.polygons.foreach_set('material_index', M)
    return o


def extras_dog():
    """Nariz, língua, coleira e medalha."""
    nz = lambda P: smax(smin(elip(espelho(P), (0, 50.2, 66.4), (2.9, 2.1, 1.75)), elip(espelho(P), (0, 50.4, 64.8), (1.3, 1.4, 1.5)), 1.0), -elip(espelho(P), (1.35, 52.4, 65.8), (.62, .8, .55)), .3)
    n = esculpir('dog_nariz', nz, (-1, 46, 61), (4, 54, 70), .22, 220)
    pintar(n, (.035, .028, .03))
    lg = lambda P: smax(caminho(P * np.array([.52, 1, 1], F), [(0, 38, 60.2), (0, 45, 59.6), (0, 48.4, 57.8), (0, 49.4, 54.2)], [1.0, 1.05, 1.0, .85], .5), -capsula(P, (0, 40, 61.4), (0, 48.6, 59.6), .42), .3)
    l = esculpir('dog_lingua', lg, (-1, 35, 51), (4, 53, 63), .22, 260)
    pintar(l, (.86, .20, .24))
    c0, R = np.array([0, 21.6, 54.4]), rotmat(-57)
    P = np.array([c0 + R @ np.array([np.cos(t) * 10.0, np.sin(t) * 9.4, 0]) for t in np.linspace(0, 2 * np.pi, 25)], F)
    P = assentar(corpo_c, P, .35)
    N = grad(corpo_c, P)
    k = peca('dog_coleira', [fita('c', P, np.full(25, 1.45), np.full(25, .5), N, 8, False)], (.70, .06, .05))
    i = int(np.argmax(P[:, 1] - P[:, 2] * .2))
    p = P[np.argmin(np.abs(P[:, 0]) + 50 * (P[:, 1] < c0[1]))]
    d = np.array([p[0] * 0, p[1] + 1.6, p[2] - 2.4])
    eix = np.array([d + [0, -.5, .1], d + [0, .5, -.1]])
    m = peca('dog_medalha', [fita('m', eix, np.full(2, 2.0), np.full(2, 2.0), np.tile([1., 0, 0], (2, 1)), 14)], (1, .62, .10))
    return [n, l, k, m]


def fazer_cachorro(tris=3600, h=.42):
    def peso(P):
        S = espelho(P)
        return np.clip(.85 * gau2(S, (3, 42, 66), (9, 12, 10)) + .9 * gau2(S, OLHO_C, (4, 4, 4)) + .5 * gau2(S, (8, 0, 2), (6, 40, 4)), 0, 1)

    def tirar(P):
        S = espelho(P)
        return (comp(S - OLHO_C) < R_OLHO + .14) & (abertura_c(S) > .3)
    o = esculpir('dog_corpo', corpo_c, (-1, -40, -.5), (20, 54, 84), h, tris, peso, .5, tirar=tirar)
    pintar(o, pelagem(coords(o)))
    return [o, olho_dog()] + extras_dog()
