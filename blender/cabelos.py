"""Penteados, barba e bigode, esculpidos sobre o crânio (coordenadas da cabeça)."""
import numpy as np
from scipy.spatial import cKDTree
from escultura import *
from rosto import BASE, crosta, frente, caminho, curva_boca

CC = np.array(BASE['cranio_c'], F)
CR = np.array(BASE['cranio'], F)


def az(P):
    """Azimute em graus: 0 = frente, 90 = orelha, 180 = nuca."""
    return np.degrees(np.arctan2(np.abs(P[..., 0]), P[..., 1] - CC[1]))


def linha(a, tab):
    k, v = zip(*tab)
    return np.interp(a, k, v).astype(F)


RAIZ = [(0, 8.6), (22, 8.5), (38, 7.6), (50, 5.6), (58, 2.4), (64, -1.2), (72, -1.6), (80, 1.8), (88, 3.7), (108, 3.6), (120, -1.5), (138, -6.4), (180, -7.4)]


def touca(P, esp, raiz=RAIZ, k=.7, g=BASE):
    """Volume do cabelo colado na cabeça. esp: espessura (número ou função da posição)."""
    S = espelho(P)
    d = np.minimum(elip(S, CC, CR), crosta(S, g))
    e = esp(S) if callable(esp) else esp
    return smax(d - e, (linha(az(S), raiz) - S[..., 2]) * .8, k)


def sobre(a, z, fora=0.):
    """Ponto sobre o crânio no azimute a (graus, negativo = direita) e altura z."""
    t = np.clip((z - CC[2]) / CR[2], -.999, .999)
    k = np.sqrt(1 - t * t)
    a = np.radians(a)
    r = 1 / np.sqrt((np.sin(a) / CR[0]) ** 2 + (np.cos(a) / CR[1]) ** 2)
    p = CC + np.array([np.sin(a) * r * k, np.cos(a) * r * k, z - CC[2]])
    n = (p - CC) / CR ** 2
    return p + n / np.linalg.norm(n) * fora


def arco(p0, p1, fora0, fora1, n=6, sobe=0.):
    """Caminho sobre o crânio entre dois pontos, com altura variável."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    out = []
    for t in np.linspace(0, 1, n):
        p = p0 * (1 - t) + p1 * t - CC
        p = p / np.linalg.norm(p / CR)
        nn = p / CR ** 2
        out.append(CC + p + nn / np.linalg.norm(nn) * (fora0 * (1 - t) + fora1 * t + sobe * np.sin(np.pi * t)))
    return out


def afina(n, r0, r1, r2, meio=.4):
    t = np.linspace(0, 1, n)
    return np.where(t < meio, r0 + (r1 - r0) * t / meio, r1 + (r2 - r1) * (t - meio) / (1 - meio))


def tubo(P, pts, rs):
    """Tubo afinado, calculado só perto dele (longe, vale a distância até a caixa que o contém)."""
    pts, rs = np.asarray(pts, F), np.asarray(rs, F)
    q = np.maximum(np.maximum((pts - rs[:, None]).min(0) - P, P - (pts + rs[:, None]).max(0)), 0)
    d = comp(q)
    m = d < 1.6
    d = d + .8
    if m.any():
        d[m] = caminho(P[m], pts, rs, 0)
    return d


def unir(P, tubos, k):
    d = None
    for pts, rs in tubos:
        e = tubo(P, pts, rs)
        d = e if d is None else smin(d, e, k)
    return d


def fibo(n):
    i = np.arange(n) + .5
    ph = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** .5) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1)


def bolas(P, C, R, k):
    """União suave de muitas esferas, usando só as vizinhas de cada ponto."""
    arv = cKDTree(C)
    q = P.reshape(-1, 3)
    d, i = arv.query(q, k=9, workers=2)
    d = d - R[i]
    m = d.min(1)
    return (m - k * np.log(np.exp(-np.clip(d - m[:, None], 0, 30 * k) / k).sum(1))).astype(F).reshape(P.shape[:-1])


# ---------- penteados ----------
def topete():
    rng = np.random.default_rng(3)
    T = []
    for i, x in enumerate(np.linspace(-6.4, 6.6, 9)):
        u = x / 6.6
        f0 = 8.2 - 2.6 * u * u
        z0 = 9.0 - 1.0 * u * u
        al = 7.0 * (1 - .46 * u * u) * rng.uniform(.93, 1.07)
        v = 1.2 + .5 * u           # jogado de leve para o lado
        pts = [(x * .96, f0 - .6, z0 - .6), (x * 1.03 + v * .4, f0 + 2.0, z0 + al * .55), (x * 1.0 + v, f0 + .4, z0 + al), (x * .95 + v * 1.4, f0 - 5, z0 + al * 1.08 + .3), (x * .86 + v * 1.2, f0 - 11.5, z0 + al * .72), (x * .74 + v * .6, f0 - 17.5, z0 + .6)]
        T.append((pts, [1.5, 2.1, 2.3, 2.2, 1.9, .7]))
    for s in (1, -1):               # laterais penteadas para trás
        for j, z in enumerate((8.0, 5.4)):
            T.append((arco(sobre(s * 60, z - .6), sobre(s * 150, z - 2.2 - j), -.2, .5, 6, .7), afina(6, .6, 1.6, .5)))

    def fn(P):
        d = touca(P, lambda S: .75 + .7 * degrau(3, 9, S[..., 2]))
        t = unir(P, T, .75)
        d = smin(d, t, .9)
        return d - .10 * np.sin(P[..., 0] * 3.1 + P[..., 1] * .35) * degrau(7, 11, P[..., 2])
    return fn


def curto():
    def fn(P):
        S = espelho(P)
        z = S[..., 2]
        d = touca(P, lambda S: .42 + 1.55 * degrau(7.6, 10.2, S[..., 2]) + .35 * degrau(2, 8, S[..., 1]) * degrau(7, 10, S[..., 2]), k=.45)
        m = degrau(8.5, 11, z)
        n = np.sin(P[..., 0] * 1.9 + 1.4 * np.sin(P[..., 1] * .9)) * np.sin(P[..., 1] * 1.6 + 1.1 * np.sin(P[..., 0] * 1.1))
        return d - .34 * n * m
    return fn


def cacheado(vol=1.0, longo=False):
    rng = np.random.default_rng(8)
    C, R = [], []
    for q in fibo(230):
        q = q + rng.normal(0, .085, 3)      # tira o padrão regular da espiral
        q = q / np.linalg.norm(q)
        p = CC + q * CR
        a = az(p[None])[0]
        lim = linha(a, RAIZ if not longo else [(0, 8.9), (30, 8.4), (48, 5.0), (62, 1.0), (180, -8)])
        if p[2] < lim + .9:
            continue
        alto = degrau(2, 13, p[2])
        fora = (1.0 + 1.6 * alto) * vol + rng.uniform(-.3, .7)
        n = q / CR
        n /= np.linalg.norm(n)
        C.append(p + n * fora)
        R.append(rng.uniform(1.75, 2.7) * (1 + .10 * alto))
    if longo:
        for i, a in enumerate(np.r_[np.linspace(-172, -66, 9), np.linspace(66, 172, 9)]):
            base = sobre(a, 1.0, 1.2)
            fr = degrau(120, 70, abs(a))
            comp_ = 15.5 - 3.0 * fr + rng.uniform(-1, 1)
            m = 8
            for j in range(m):
                t = j / (m - 1)
                abre = 2.6 * np.sin(np.pi * min(t * .9 + .1, 1)) + .4
                r = np.array([np.sin(np.radians(a)), np.cos(np.radians(a)), 0])
                w = 1.15 * np.array([np.cos(j * 2.1 + i), np.sin(j * 2.1 + i), 0])
                C.append(base + r * abre + w + [0, 0, -t * comp_])
                R.append(2.45 * (1 - .40 * t ** 2) * rng.uniform(.92, 1.08))
    C, R = np.array(C), np.array(R)

    def fn(P):
        d = touca(P, .95 * vol, RAIZ if not longo else [(0, 8.7), (30, 8.2), (48, 5.0), (62, 1.0), (72, -3), (180, -8)])
        return smin(d, bolas(P, C, R, .16), .3)
    return fn


def franja():
    rng = np.random.default_rng(5)
    topo = np.array([-2.6, -2.5, 14.9])      # risca deslocada para um lado
    T = []
    for a, zf, fo in [(-54, 2.6, 1.0), (-42, 4.6, 1.4), (-30, 5.8, 1.7), (-17, 6.3, 1.9), (-4, 6.0, 2.0), (9, 5.7, 2.0), (22, 5.2, 1.9), (35, 4.4, 1.7), (47, 3.0, 1.4), (58, .4, 1.0)]:
        fim = sobre(a + 9, zf + rng.uniform(-.3, .3))
        T.append((arco(topo + [.10 * a * .3, 1.0, 0], fim, 1.0, fo * .62, 8, 1.25), afina(8, 1.3, 1.95, .35, .55)))
    for a in list(range(74, 180, 15)) + list(range(-180, -70, 15)):
        zf = np.interp(abs(a), [70, 90, 110, 140, 180], [-1.5, .8, -.6, -6.8, -8.6]) + rng.uniform(-.4, .4)
        T.append((arco(topo + [.012 * a, -1.5, 0], sobre(a, zf), .9, .75, 9, 1.35), afina(9, 1.3, 2.1, .5, .6)))

    def fn(P):
        d = touca(P, lambda S: .9 + .6 * degrau(2, 10, S[..., 2]), [(0, 8.6), (40, 7.4), (55, 3.4), (66, -1.4), (74, -1.6), (84, 1.2), (110, 1.0), (122, -2.5), (140, -7.0), (180, -8.2)])
        return smin(d, unir(P, T, .45), .7)
    return fn


def comprido():
    lin = [(0, 9.4), (14, 9.0), (34, 7.6), (50, 4.6), (62, 0), (70, -4), (180, -8)]
    rng = np.random.default_rng(11)
    T = []
    for a in np.linspace(-180, 180, 14)[:-1]:
        if abs(a) < 78:
            continue
        r = np.array([np.sin(np.radians(a)), np.cos(np.radians(a))])
        p0, p1 = sobre(a * .97, 10.5, -.3), sobre(a, 1.5, .5)
        tr = degrau(85, 150, abs(a))
        fim = -21.0 - 2.4 * tr + rng.uniform(-.7, .7)
        pts = [p0, p1]
        for t in (.34, .66, .9, 1.0):
            x = r[0] * (11.6 - 2.6 * t * t)
            f = -1.2 + r[1] * (12.4 - 1.0 * t) - 3.4 * t * (1 - tr) + (.9 if t == 1 else 0)
            pts.append(np.array([x, f, 1.5 + (fim - 1.5) * t]))
        T.append((pts, [1.6, 2.5, 2.75, 2.6, 1.7, .5]))
    for s, zf in ((1, -12.5), (-1, -14.5)):      # mechas que emolduram o rosto
        T.append(([(s * 1.6, 6.6, 13.2), (s * 6.4, 7.6, 10.2), (s * 9.9, 5.6, 4.8), (s * 11.0, 4.2, -1.5), (s * 10.7, 4.2, -7.5), (s * 9.4, 4.8, zf)], [1.0, 1.75, 1.9, 1.8, 1.5, .4]))

    def fn(P):
        S = espelho(P)
        x, f, z = S[..., 0], S[..., 1], S[..., 2]
        ar = np.degrees(np.arctan2(P[..., 0], P[..., 1] - CC[1]))
        d = touca(P, lambda S: 1.25 + .55 * degrau(4, 12, S[..., 2]), lin)
        d = smin(d, elip(S, (10.4, -1.6, 0), (2.3, 3.6, 5.6)), 1.6)
        d = smin(d, unir(P, T, 1.0), .9)
        gro = np.sin(ar * .24 + .05 * z + 1.1 * np.sin(z * .16)) * .16 + np.sin(ar * .55 + 2 * np.sin(z * .12)) * .09
        risca = .55 * np.exp(-((P[..., 0] - 1.4) / .42) ** 2) * degrau(-4, 2, f) * degrau(8, 11, z)
        return d - gro + risca
    return fn


def coque():
    lin = [(0, 9.0), (26, 8.6), (44, 6.6), (58, 2.4), (66, -1.6), (72, -1.4), (82, 2.6), (110, 2.8), (122, -1.5), (140, -6.2), (180, -7.0)]
    b = np.array([0, -11.4, 14.2])

    def fn(P):
        S = espelho(P)
        d = touca(P, 1.05, lin)
        q = P - b.astype(F)
        # sulcos correndo em direção ao coque
        ax = CC + np.array([0, -1, 1.0]) * 8
        v = P - ax.astype(F)
        an = np.arctan2(v[..., 0], v[..., 1] * .7 + v[..., 2] * .7)
        d = d - .20 * np.sin(an * 17) * degrau(1.5, 6, comp(q) - 4)
        r = comp(q)
        esp = np.arctan2(q[..., 0], q[..., 2]) * 3 + r * .3 + q[..., 1] * .9
        c = elip(P, b, (5.6, 5.1, 5.3), rotmat(-35)) - .32 * np.sin(esp)
        d = smin(d, esf(P, (0, -8.6, 11.0), 3.6), 1.0)
        d = smin(d, c, .35)
        for s, zf in ((1, -4.5), (-1, -3.2)):
            Q = P * np.array([s, 1, 1], F)
            d = smin(d, caminho(Q, [(7.6, 5.4, 7.6), (9.9, 4.4, 3.4), (10.3, 4.2, -.6), (9.7, 4.7, zf)], [.8, .75, .6, .2], .4), .4)
        return d
    return fn


def careca():
    lin = [(0, 30), (60, 30), (66, 4.6), (69, -1.4), (74, -1.6), (82, 3.4), (110, 3.5), (122, -1.5), (140, -6.2), (180, -7.0)]

    def fn(P):
        S = espelho(P)
        alto = 6.6 - .02 * (180 - az(S)) + .25 * np.sin(az(S) * .5)
        return smax(touca(P, .85, lin), S[..., 2] - alto, 1.0) - .10 * np.sin(az(S) * .7 + S[..., 2])
    return fn


# ---------- barba e bigode ----------
def altura_barba(S, g):
    """Altura dos fios sobre a pele, em cada ponto do rosto (negativa = sem barba)."""
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    fb = float(frente(g, 0, g['boca_z']))
    topo = np.interp(x, [0, 2.4, 3.9, 5.2, 7, 8.6, 9.8, 10.8], [-8.0, -7.7, -5.6, -5.3, -4.5, -2.0, .8, 2.6]).astype(F)
    boca = elip(S, (0, fb, g['boca_z'] - .05), (g['boca_l'] + .45, 3.6, 1.35))
    m = degrau(-.2, 1.7, topo - z) * degrau(-.05, 1.0, boca) * degrau(-15.2, -13.0, z) * degrau(-.6, 1.6, f)
    m = np.maximum(m, degrau(.25, -.6, elip(S, (0, fb + .4, g['boca_z'] - 2.1), (.85, 3, .8))) * .55)       # mosca, embaixo do lábio
    fios = .10 * np.sin(x * 3.0 + 1.3 * np.sin(z * .8)) + .06 * np.sin(z * 2.2 + x)
    return np.where(m > 0, m ** .75 * (.95 + .35 * degrau(-8, -12.5, z) + fios), 0) - .16


def altura_bigode(S, g):
    z0 = g['boca_z'] + 1.72
    pts = [(x, float(frente(g, x, z0 + dz)) + .05, z0 + dz) for x, dz in ((.30, .1), (1.6, .12), (3.1, -.4), (4.5, -1.35))]
    d = caminho(S, pts, [.66, .86, .74, .25], .35)
    return np.where(d < .3, -d * 1.05 + .05 * np.sin(S[..., 0] * 4.6 + S[..., 2] * 2), -.3) - .02


ESTILOS = dict(topete=(topete, 2200, False), curto=(curto, 1300, True), cacheado=(cacheado, 3000, False), franja=(franja, 2400, False), cacheado2=(lambda: cacheado(1.1, True), 3800, False),
               comprido=(comprido, 2800, False), coque=(coque, 2300, False), careca=(careca, 800, True))


def fazer_cabelo(nome, h=.34):
    fab, tris, sim = ESTILOS[nome]
    fn = fab()

    def dentro(P):  # o que fica enterrado no crânio não aparece
        S = espelho(P)
        return (np.minimum(elip(S, CC, CR), crosta(S, BASE)) < -1.0)
    o = esculpir('cabelo_' + nome, fn, (-18, -21, -28), (18, 17, 25), h, tris, None, .6, sim=sim, tirar=dentro)
    pintar(o, (1, 1, 1))
    return o


def fazer_barba(nome, cab, g=BASE):
    """Barba feita da própria pele: os mesmos pontos do rosto, levantados pela altura dos fios.
    Assim ela acompanha qualquer tipo de rosto e qualquer expressão sem descolar."""
    P, N = coords(cab), ler_vetor(cab, 'N_base')
    h = dict(barba=altura_barba, bigode=altura_bigode)[nome](espelho(P), g)
    me = cab.data
    fv = np.empty(len(me.polygons) * 3, np.int32)
    me.polygons.foreach_get('vertices', fv)
    fv = fv.reshape(-1, 3)
    fv = fv[(h[fv] > 0).any(1)]
    ids, inv = np.unique(fv, return_inverse=True)
    h = np.maximum(h[ids], -.16)[:, None]
    o = objeto(nome, P[ids] + N[ids] * h, inv.reshape(-1, 3))
    o.data.shade_smooth()
    pintar(o, (1, 1, 1))
    for k in me.shape_keys.key_blocks[1:]:
        q = np.empty(len(me.vertices) * 3, F)
        k.data.foreach_get('co', q)
        n = ler_vetor(cab, 'N_' + k.name[2:]) if k.name.startswith('v_') else N
        shape(o, k.name, bp(q.reshape(-1, 3))[ids] + n[ids] * h)
    return o
