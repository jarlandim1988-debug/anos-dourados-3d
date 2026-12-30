"""Cabeça, olhos, sobrancelhas, cílios e boca, com expressões (shape keys)."""
import numpy as np
from escultura import *

# medidas do rosto em cm, a partir do centro da cabeça
BASE = dict(cranio=(10.7, 11.9, 10.9), cranio_c=(0, -1.2, 3.8), rosto=(8.9, 9.4, 9.4), rosto_c=(0, 1.2, -2.8),
            mand=(6.2, 7.2, 4.4), mand_c=(0, 2.2, -8.0), boch=3.6, boch_c=(4.9, 6.0, -4.9), queixo=2.2, queixo_c=(0, 7.7, -10.6),
            olho=(4.45, 6.35, .2), olho_r=3.45, nariz=1.3, nariz_f=1.5, nariz_z=-3.3, asa=.95, orelha=1., boca_z=-7.0, boca_l=3.0,
            labio=1., pescoco=5.0, testa=0.)
PSI = 10.  # os olhos acompanham a curva do rosto (graus para fora)


def olho_local(S, g):
    c, s = np.cos(np.radians(PSI)), np.sin(np.radians(PSI))
    q = S - _a3(g['olho'])
    x, f = q[..., 0] * c - q[..., 1] * s, q[..., 0] * s + q[..., 1] * c
    return x, f, q[..., 2]


def _a3(t):
    return np.asarray(t, F)


def do_olho(x, f, z, g):
    c, s = np.cos(np.radians(PSI)), np.sin(np.radians(PSI))
    return np.stack([x * c + f * s, -x * s + f * c, z], -1) + _a3(g['olho'])


EU, EL, AI, AO_ = 31., 26., 49., 50.


def palp(a):
    """Curvas das pálpebras (graus): elevação de cima e de baixo em função do azimute a."""
    A = np.where(a < 0, AI, AO_)
    t = np.clip(np.abs(a / A), 0, 1)
    inc = .06 * a
    return EU * (1 - t ** 2.3) ** .62 + inc, -EL * (1 - t ** 2.1) ** .72 + inc


def abertura(S, g):
    x, f, z = olho_local(S, g)
    a, e = np.degrees(np.arctan2(x, f)), np.degrees(np.arctan2(z, np.hypot(x, f)))
    u, l = palp(a)
    A = np.where(a < 0, AI, AO_)
    d = np.maximum(np.maximum(e - u, l - e), (np.abs(a) - A) * .8)
    return np.radians(d) * g['olho_r']


def crosta(S, g):
    """Forma geral do rosto, sem olhos nem boca."""
    d = elip(S, g['cranio_c'], g['cranio'])
    d = smin(d, elip(S, g['rosto_c'], g['rosto']), 6)
    d = smin(d, elip(S, g['mand_c'], g['mand']), 5)
    d = smin(d, esf(S, g['boch_c'], g['boch']), 5)
    d = smin(d, esf(S, g['queixo_c'], g['queixo']), 5)
    if g['testa']:
        d = smin(d, esf(S, (0, 5.5, 6.5), 3 + g['testa']), 6)
    return d


FENDA = .30  # meia-altura da boca na escultura (cm)


def frente(g, x, z):
    """Quanto a superfície do rosto avança em (x, z)."""
    x, z = np.broadcast_arrays(np.asarray(x, F), np.asarray(z, F))
    f = np.full(x.shape, 16., F)
    for _ in range(40):
        f = f - crosta(np.stack([np.abs(x), f, z], -1), g) * .9
    return f


def curva_boca(g, x):
    return g['boca_z'] + .042 * x * x


def labios(g, n=9):
    xs = np.linspace(0, g['boca_l'] + .15, n)
    z = curva_boca(g, xs)
    f = frente(g, xs, z)
    t = xs / xs[-1]
    L = g['labio']
    cima = np.stack([xs, f - .28 + .0 * xs, z + (.40 - .16 * np.exp(-(xs / .5) ** 2) + .0 * t) * (1 - t ** 3) * L], -1)
    baixo = np.stack([xs, f - .30, z - .56 * (1 - t ** 2.5) * L], -1)
    return cima, (.62 * (1 - t ** 2.6) + .16) * L, baixo, (.80 * (1 - t ** 2.4) + .14) * L


def cabeca(g, boca=True, orelhas=True, lados=True):
    fb = float(frente(g, 0, g['boca_z']))
    fn0, fn1 = float(frente(g, 0, .9)), float(frente(g, 0, g['nariz_z']))
    cima, rc, baixo, rb = labios(g)
    ox, of, oz = g['olho']
    R = g['olho_r']

    def fn(P):
        S = espelho(P)
        d = crosta(S, g)
        # órbitas e arco das sobrancelhas
        fo = float(frente(g, ox, oz))
        d = smax(d, -elip(S, (ox + .1, fo + 2.2, oz + .2), (4.3, 3.0, 3.6)), 3.0)
        d = smin(d, caminho(S, [(1.6, float(frente(g, 1.6, 4.4)) - 1.0, 4.3), (5., float(frente(g, 5, 5)) - 1.1, 5.0), (8.2, float(frente(g, 8.2, 3.6)) - 1.2, 3.5)], [.9, 1.0, .7]), 2.4)
        # nariz
        n = g['nariz']
        d = smin(d, cone(S, (0, fn0 - .9, 1.2), (0, fn1 + g['nariz_f'] - n, g['nariz_z'] + .25), .75, n), 2.0)
        d = smin(d, elip(S, (g['asa'] * 1.25, fn1 + .15, g['nariz_z'] - .25), (g['asa'], g['asa'] * 1.15, g['asa'] * .85)), .9)
        d = smax(d, -elip(S, (.72, fn1 + .5, g['nariz_z'] - 1.15), (.38, .62, .42)), .35)
        # pescoço
        d = smin(d, cone(S, (0, -1.6, -8), (0, -2.6, -19), g['pescoco'], g['pescoco'] + .6), 3.2)
        if orelhas:
            e = g['orelha']
            r = rotmat(0, 12, 24)
            c = np.array([10.1, -1.2, -.3])
            o = elip(S, c + [.6, 0, 0], np.array([1.05, 2.5, 3.5]) * e, r)
            o = smin(o, elip(S, c + [.45, .5, -2.5 * e], np.array([.8, 1.3, 1.4]) * e, r), 1.0)
            o = smax(o, -elip(S, c + [2.0, .55, .35], np.array([1.15, 1.45, 2.3]) * e, r), .55)
            o = smin(o, elip(S, c + [.75, 1.45, -.4], np.array([.45, .5, .75]) * e, r), .5)
            d = smin(d, o, .9)
        # pálpebras: casca em volta do olho, com abertura amendoada
        esfera = esf(S, g['olho'], R)
        d = smin(d, esfera - .40, .9)
        ab = np.maximum(abertura(S, g), np.maximum(-esfera - .8, esfera - 3.5))
        d = smax(d, -ab, .28)
        d = np.maximum(d, -(esfera - .05))
        if boca:
            d = smin(d, caminho(S, cima, rc), .55)
            d = smin(d, caminho(S, baixo, rb), .75)
            zm = curva_boca(g, S[..., 0])
            fenda = np.maximum(np.maximum(np.abs(S[..., 2] - zm) - FENDA * (1 - .8 * np.clip(S[..., 0] / g['boca_l'], 0, 1) ** 6), S[..., 0] - g['boca_l']), fb - 3.2 - S[..., 1])
            d = smax(d, -fenda, .16)
            d = smax(d, -elip(S, (0, fb - 3.3, g['boca_z'] - .5), (g['boca_l'] + .5, 2.6, 2.1)), .3)
        return d
    return fn


# ---------- expressões: campos de deslocamento em função da posição ----------
def gau(P, c, s):
    q = (P - _a3(c)) / _a3(s)
    return np.exp(-np.einsum('...i,...i->...', q, q))


def lado(P):
    return np.where(P[..., 0] < 0, -1., 1.).astype(F)


def fechar_boca(P, g):
    """A boca é esculpida entreaberta (para os lábios serem separados de verdade) e depois encostada."""
    S = espelho(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    zm = curva_boca(g, np.minimum(x, g['boca_l']))
    fb = float(frente(g, 0, g['boca_z']))
    w = degrau(g['boca_l'] + .2, g['boca_l'] - .7, x) * degrau(fb - 3.4, fb - 1.6, f) * np.exp(-(np.maximum(np.abs(z - zm) - FENDA, 0) / .55) ** 2)
    Q = P.copy()
    Q[..., 2] -= np.sign(z - zm) * (FENDA - .055) * w
    return Q


def expressao(nome, P, g, forca=1.):
    """Desloca pontos do rosto. Todas as peças da face usam os mesmos campos, então nada se separa.

    Os dentes ficam presos ao crânio e não passam por aqui."""
    S, s = espelho(P), lado(P)
    D = np.zeros_like(P)
    x, f, z = S[..., 0], S[..., 1], S[..., 2]
    bl = g['boca_l']
    fc = float(frente(g, bl, curva_boca(g, bl)))
    zc = curva_boca(g, np.minimum(x, bl))
    arco = (np.minimum(x, bl) / bl) ** 1.7 * np.exp(-(np.maximum(x - bl, 0) / 1.7) ** 2) * np.exp(-((z - zc) / 1.9) ** 2) * degrau(fc - 4.5, fc - 1.5, f)
    if nome in ('aberta', 'ooo', 'sorrisao'):
        k = dict(aberta=1., ooo=.55, sorrisao=.62)[nome]
        zm = curva_boca(g, np.minimum(x, bl))
        esp = .02 + 2.6 * degrau(bl - .5, bl + 2.2, x)
        w = degrau(0, 1, (zm - z) / esp + .5)
        # a boca abre em curva: no meio os lábios se separam por inteiro, no canto os dois andam juntos
        canto = 1 - np.clip(1 - (x / (bl + .05)) ** 2, 0, 1) ** .62
        w = w + (.5 - w) * canto * np.exp(-((z - zm) / 1.7) ** 2) * (x < bl + .6)
        w = w * degrau(-2.5, 4.5, f) * degrau(9.5, 5.0, x) * degrau(-16.5, -12.0, z)
        th = np.radians(13 * k) * w
        cy, cz = -1.0, -3.5
        D[..., 1] += (f - cy) * np.cos(th) + (z - cz) * np.sin(th) + cy - f
        D[..., 2] += -(f - cy) * np.sin(th) + (z - cz) * np.cos(th) + cz - z
        cimaw = (1 - w) * gau(S, (0, fc + 1, g['boca_z'] + .6), (2.4, 2.5, 1.0))
        D[..., 2] += .22 * k * cimaw
    if nome in ('sorriso', 'sorrisao'):
        D[..., 0] += .72 * arco
        D[..., 1] -= .45 * arco
        D[..., 2] += .80 * arco
        b = gau(S, (5.6, 8.0, -4.0), (2.6, 3.5, 2.0))
        D[..., 0] += .18 * b
        D[..., 1] += .42 * b
        D[..., 2] += .42 * b
    if nome == 'ooo':
        m = gau(S, (bl * .8, fc + .3, g['boca_z']), (2.2, 3.0, 1.8))
        D[..., 0] -= .46 * np.minimum(x, 3.4) * m
        D[..., 1] += .55 * gau(S, (0, fc + 1, g['boca_z']), (2.6, 3.0, 1.8))
    if nome == 'triste':
        D[..., 2] -= .74 * arco
        D[..., 0] += .10 * arco
    # testa e sobrancelhas
    if nome == 'surpresa':
        D[..., 2] += 1.15 * gau(S, (4.8, 9, 5.2), (4.6, 5, 2.0))
    if nome == 'triste':
        D[..., 2] += 1.05 * gau(S, (1.9, 10, 4.8), (2.0, 5, 2.0)) - .45 * gau(S, (7.6, 7, 4.4), (2.4, 5, 2.0))
    if nome == 'bravo':
        D[..., 2] += -1.15 * gau(S, (1.9, 10, 4.6), (2.3, 5, 2.0)) + .35 * gau(S, (7.6, 7, 4.4), (2.4, 5, 2.0))
        D[..., 0] -= .35 * gau(S, (2.2, 10, 4.6), (2.0, 5, 2.0))
    # pálpebras: giram sobre a esfera do olho
    lid = dict(piscar=(1., 0.), surpresa=(-.20, 0.), sorriso=(.06, .30), sorrisao=(.14, .62), triste=(.16, 0.), bravo=(.22, .12)).get(nome)
    if lid:
        X, Y, Z = olho_local(S, g)
        r = np.sqrt(X * X + Y * Y + Z * Z)
        a, e = np.degrees(np.arctan2(X, Y)), np.degrees(np.arctan2(Z, np.hypot(X, Y)))
        u, l = palp(a)
        fecha = l + .22 * (u - l)
        R = g['olho_r']
        perto = degrau(R + 1.5, R + .55, r) * (Y > 0) * degrau(24, 5, np.abs(a) - np.where(a < 0, AI, AO_))
        meio = (u + l) / 2
        topo = 74.
        wu = np.where(e >= u, np.clip((topo - e) / np.maximum(topo - u, 1), 0, 1) ** 1.2, 1.) * (e > meio)
        base = -66.
        wl = np.where(e <= l, np.clip((e - base) / np.maximum(l - base, 1), 0, 1) ** 1.2, 1.) * (e <= meio)
        cu, cl = lid
        de = perto * (wu * (fecha - u) * cu + wl * (fecha - l) * max(cl, .0 if nome != 'piscar' else .93))
        e2 = np.radians(e + de)
        h = r * np.cos(e2)
        ar = np.radians(a)
        N = do_olho(h * np.sin(ar), h * np.cos(ar), r * np.sin(e2), g)
        D += np.where((np.abs(de) > 1e-4)[..., None], N - S, 0)
    D[..., 0] *= s
    return P + D * forca


EXPR = ['piscar', 'aberta', 'ooo', 'sorriso', 'sorrisao', 'triste', 'bravo', 'surpresa']


# ---------- olhos ----------
GIRO = 18.0     # graus que o olho gira com as chaves olhar_x e olhar_y no máximo


def olhos(g, seg=28, brilhos=True, lado=0, cima=0):
    """Globos com íris em relevo: anéis exatos dão contorno nítido em qualquer distância.
    lado e cima giram os globos (graus); os brilhos ficam parados, como reflexos de verdade."""
    R = g['olho_r']
    V, C, Fc, M = [], [], [], []
    # (ângulo polar, cor interna, material) – anéis duplicados nas trocas de cor
    ri = 33.0
    an = [(0, (.02, .02, .03)), (ri * .46, (.02, .02, .03)), (ri * .50, None), (ri * .72, None), (ri * .90, None), (ri * .93, (.10, .10, .11)), (ri, (.09, .09, .10)), (ri * 1.03, (.80, .82, .85)), (ri * 1.2, (.97, .98, 1)), (54, (1, 1, 1)), (74, (.96, .93, .92)), (98, (.8, .7, .68))]
    rng = np.random.default_rng(4)
    raios = rng.uniform(.80, 1.18, seg)
    for s in (1, -1):
        b0 = len(V)
        for j, (p, c) in enumerate(an):
            for i in range(1 if j == 0 else seg):
                t = 2 * np.pi * i / seg
                pr = np.radians(p)
                rr = R * (1 + (.012 if p < ri else 0))
                x, z, f = rr * np.sin(pr) * np.cos(t), rr * np.sin(pr) * np.sin(t), rr * np.cos(pr)
                q = np.array([x, f, z])
                w = do_olho(*(rotmat(cima, 0, 6.0 - s * lado) @ q), g)
                w[0] *= s
                V.append(w)
                if c is None:  # íris: raios claros, mais luz embaixo
                    k = raios[(i if s > 0 else -i) % seg] * (1.0 + .42 * (-np.sin(t))) * (1.12 if j == 3 else .86)
                    c2 = (k, k, k)
                    M.append(1)
                else:
                    c2 = c
                    M.append(0)
                C.append(c2)
        def id_(j, i):
            return b0 + (0 if j == 0 else 1 + (j - 1) * seg + i % seg)
        for j in range(len(an) - 1):
            for i in range(seg):
                q = [id_(j, i), id_(j + 1, i), id_(j + 1, i + 1), id_(j, i + 1)]
                if j == 0:
                    q = q[:3]
                Fc.append((q if s < 0 else q[::-1], 1 if 2 <= j <= 3 else 0))
        # brilhos
        for (az, el, tam) in ((-13, 15, .74), (11, -13, .34)) if brilhos else ((-13, 15, .74),):
            b1 = len(V)
            m = 16 if brilhos else 5
            cx = np.array([np.sin(np.radians(az)) * np.cos(np.radians(el)), np.cos(np.radians(az)) * np.cos(np.radians(el)), np.sin(np.radians(el))])
            u = np.cross(cx, [0, 0, 1]); u /= np.linalg.norm(u)
            w_ = np.cross(u, cx)
            for i in range(m + 1):
                t = 2 * np.pi * i / m
                q = cx * R + (0 if i == m else 1) * tam * (u * np.cos(t) + w_ * np.sin(t))
                q = q / np.linalg.norm(q) * (R * 1.012 + .06 + (.05 if i == m else 0))
                p_ = do_olho(*q, g) if s > 0 else do_olho(-q[0], q[1], q[2], g) * [1, 1, 1]
                if s < 0:  # o brilho fica do mesmo lado nos dois olhos
                    p_ = do_olho(-q[0], q[1], q[2], g); p_[0] *= -1
                V.append(p_); C.append((1, 1, 1)); M.append(2)
            for i in range(m):
                t3 = [b1 + m, b1 + i, b1 + (i + 1) % m]
                Fc.append((t3, 2))
    o = objeto('olhos', np.array(V), [q for q, _ in Fc])
    pintar(o, np.array(C))
    o.data.polygons.foreach_set('material_index', [m for _, m in Fc])
    o.data.shade_smooth()
    return o


def fita(nome, eixo, larg, alt, normal, n=6, tampa=True):
    """Tubo achatado ao longo de uma curva. larg/alt: meia-largura e meia-altura por ponto."""
    eixo, normal = np.asarray(eixo, float), np.asarray(normal, float)
    m = len(eixo)
    T = np.gradient(eixo, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True)
    N = normal - (normal * T).sum(1, keepdims=True) * T
    N /= np.linalg.norm(N, axis=1, keepdims=True)
    B = np.cross(T, N)
    V, Q = [], []
    for i in range(m):
        for j in range(n):
            t = 2 * np.pi * (j + .5) / n
            V.append(eixo[i] + B[i] * larg[i] * np.cos(t) + N[i] * alt[i] * np.sin(t))
    for i in range(m - 1):
        for j in range(n):
            Q.append([i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j])
    if tampa:
        Q.append(list(range(n))[::-1])
        Q.append([(m - 1) * n + j for j in range(n)])
    return np.array(V), Q


def juntar(partes):
    V, Q, b = [], [], 0
    for v, q in partes:
        V.append(v)
        Q += [[i + b for i in p] for p in q]
        b += len(v)
    return np.concatenate(V), Q


def espelhar(parte):
    v, q = parte
    w = v.copy()
    w[:, 0] *= -1
    return juntar([(v, q), (w, [p[::-1] for p in q])])


def arrumar_normais(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data)
    bm.free()
    o.data.shade_smooth()


def sobrancelhas(g, tipo='m'):
    n = 9
    t = np.linspace(0, 1, n)
    gros, arco, z0 = dict(m=(.62, .85, 4.75), f=(.40, 1.15, 4.95), g=(.82, .6, 4.7))[tipo]
    x = 1.55 + 6.4 * t
    z = z0 + arco * np.sin(np.pi * np.clip(t * .92 + .02, 0, 1)) ** .9 - .75 * t ** 2.2
    f0 = cabeca(g)
    P = np.stack([x, frente(g, x, z) + 2, z], -1).astype(F)
    for _ in range(30):  # assenta sobre a pele esculpida
        P[:, 1] -= f0(P) * .8
    N = grad(f0, P)
    P += N * .16
    perfil = np.minimum(1, (t + .10) * 3.2) * (1 - t ** 2.6) ** .62 + .10
    v, q = fita('s', P, gros * perfil, .30 * perfil ** .5, N, 8)
    o = objeto('sobrancelhas_' + tipo, *espelhar((v, q)))
    arrumar_normais(o)
    pintar(o, (1, 1, 1))
    return o


def cilios(g, tipo='m'):
    R = g['olho_r']
    n = 13
    a = np.linspace(-AI + 3, AO_ - 1.5, n)
    t = (a - a[0]) / (a[-1] - a[0])
    u, l = palp(a)
    partes = []
    esp = dict(m=.17, f=.24)[tipo]
    pr = np.sin(np.pi * np.clip(t * .82 + .12, 0, 1)) ** .7
    def ponto(a_, e_, r_):
        a_, e_ = np.radians(a_), np.radians(e_)
        return do_olho(r_ * np.cos(e_) * np.sin(a_), r_ * np.cos(e_) * np.cos(a_), r_ * np.sin(e_), g)
    eixo = ponto(a, u - .6, R + .36)
    nor = eixo - _a3(g['olho'])
    partes.append(fita('c', eixo, esp * (pr * .8 + .25), (esp * .9) * (pr * .8 + .2), nor, 6))
    if tipo == 'f':  # três cílios no canto de fora
        for a0, comp_, sobe in ((AO_ - 3, 1.35, 16), (AO_ - 12, 1.2, 15), (AO_ - 22, 1.0, 13)):
            u0 = palp(np.array([a0]))[0][0]
            k = np.linspace(0, 1, 4)
            e = ponto(a0 + 11 * k ** 1.3, u0 - .5 + sobe * k ** 1.4, R + .36 + comp_ * .62 * k)
            partes.append(fita('c', e, .17 * (1 - k) + .02, .11 * (1 - k) + .02, e - _a3(g['olho']), 5))
    o = objeto('cilios_' + tipo, *espelhar(juntar(partes)))
    arrumar_normais(o)
    pintar(o, (1, 1, 1))
    return o


def dentes(g):
    """Arcada de cima em uma faixa curva que acompanha os lábios por dentro e some nos cantos da boca."""
    n = 17
    t = np.linspace(-1, 1, n)
    x = t * g['boca_l'] * 1.03
    f = frente(g, np.abs(x), np.full(n, g['boca_z'])) - 1.2 - 1.2 * np.abs(t) ** 3
    V, N, Q = [], [], []
    for z, r, nz in ((1.05, 0, .15), (.1, 0, 0), (-.34, 0, -.2), (-.50, .16, -.8), (-.44, .55, -1)):
        for i in range(n):
            V.append((x[i], f[i] - r, g['boca_z'] + z + .040 * x[i] ** 2))
            N.append(np.array([.42 * t[i], 1, nz]) / np.linalg.norm([.42 * t[i], 1, nz]))
    for j in range(4):
        for i in range(n - 1):
            Q.append([j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i])
    o = objeto('dentes', np.array(V), Q)
    if o.data.polygons[n // 2].normal.y > 0:
        o.data.flip_normals()
    o.data.shade_smooth()
    N = np.array(N)
    o.data.normals_split_custom_set_from_vertices(np.stack([N[:, 0], -N[:, 1], N[:, 2]], -1).tolist())
    pintar(o, (1, 1, 1))
    return o


def lingua(g):
    fb = float(frente(g, 0, g['boca_z']))
    lg = esculpir('lingua', lambda P: elip(P, (0, fb - 3.2, g['boca_z'] - 1.55), (1.9, 2.2, .6)), (-3, fb - 6, g['boca_z'] - 3), (3, fb, g['boca_z'] + .5), .3, 120)
    pintar(lg, (1, 1, 1))
    return lg


# ---------- pintura da pele ----------
def pele(o, g, P=None):
    P = coords(o) if P is None else P
    S = espelho(P)
    c = np.ones((len(P), 3), F)

    def mist(m, cor):
        c[:] = c * (1 - m[:, None]) + c * _a3(cor) * m[:, None]
    mist(.75 * gau(S, (6.0, 8.2, -4.1), (2.5, 4, 1.9)), (1.0, .80, .78))
    mist(.55 * gau(S, (0, 11.5, g['nariz_z'] - .1), (1.7, 2.2, 1.5)), (1.0, .84, .82))
    mist(.6 * degrau(10.4, 11.6, S[:, 0]), (1.0, .82, .80))
    cima, rc, baixo, rb = labios(g)
    dl = np.minimum(caminho(S, cima, rc), caminho(S, baixo, rb))
    mist(.9 * degrau(.16, -.10, dl), (.93, .66, .66))
    x, f, z = olho_local(S, g)
    r = np.sqrt(x * x + f * f + z * z)
    mist(.30 * degrau(g['olho_r'] + 2.2, g['olho_r'] + .5, r) * (f > 0), (.93, .80, .80))
    # dentro da boca
    fb = float(frente(g, 0, g['boca_z']))
    dentro = elip(S, (0, fb - 3.3, g['boca_z'] - .5), (g['boca_l'] + .5, 2.6, 2.1))
    mist(degrau(.55, .12, dentro) * (S[:, 1] < fb - .62), (.30, .07, .08))
    return c


def fazer_cabeca(g, tris=5600, h=.18, base=-18.5):
    fn = cabeca(g)

    def peso(P):
        S = espelho(P)
        x, y, z = olho_local(S, g)
        r = np.sqrt(x * x + y * y + z * z)
        return np.clip(.9 * degrau(g['olho_r'] + 1.8, g['olho_r'] + .6, r) * (y > 0) + 1.0 * gau(S, (0, 11, g['boca_z']), (3.8, 4.5, 1.9)) + .6 * gau(S, (0, 12, g['nariz_z']), (2.2, 3, 2.2)) + .45 * gau(S, (11, -1, 0), (2.2, 3.4, 4.2)), 0, 1)

    def orbita(P):
        S = espelho(P)
        return (comp(S - _a3(g['olho'])) < g['olho_r'] + .16) & (abertura(S, g) > .35)
    o = esculpir('cabeca', fn, (-14, -14.5, base - .5), (14, 16, 16), h, tris, peso, .42, cortes=[((0, 0, base), (0, 0, -1))], tirar=orbita, solto=lambda P: 1 - degrau(.05, .30, peso(P)))
    c = pele(o, g)
    P = coords(o)
    N = grad(fn, P, .06)
    mover(o, fechar_boca(P, g))
    guardar_vetor(o, 'aberta', P)      # a boca entreaberta, como foi esculpida: base para os outros rostos
    o.data.normals_split_custom_set_from_vertices(np.stack([N[:, 0], -N[:, 1], N[:, 2]], -1).tolist())
    pintar(o, c)
    return o


# ---------- variações de rosto ----------
def variar(**kw):
    g = dict(BASE)
    g.update(kw)
    return g


CRIANCA = variar(rosto=(9.5, 9.6, 8.6), rosto_c=(0, 1.0, -2.2), mand=(6.4, 6.8, 3.6), mand_c=(0, 2.2, -6.6), boch=4.5, boch_c=(5.1, 5.4, -4.7), queixo=2.0, queixo_c=(0, 6.9, -8.5),
                 olho=(4.55, 6.2, -.3), olho_r=3.75, nariz=1.05, nariz_f=.95, nariz_z=-3.2, asa=.72, boca_z=-6.2, boca_l=2.7, labio=.86, pescoco=4.3, testa=.7, orelha=.96)
FEMININO = variar(rosto=(8.7, 9.3, 9.2), mand=(5.5, 7.0, 4.1), mand_c=(0, 2.3, -7.6), boch=3.7, boch_c=(4.9, 5.9, -4.4), queixo=1.9, queixo_c=(0, 7.5, -10.1), nariz=1.08, nariz_f=1.2, asa=.78, labio=1.14, boca_l=2.85, pescoco=4.3, orelha=.92, olho_r=3.55)
IDOSO = variar(rosto=(9.1, 9.4, 9.6), mand=(6.9, 7.2, 4.6), boch=3.9, boch_c=(5.5, 5.4, -6.0), queixo=2.4, nariz=1.62, nariz_f=1.8, nariz_z=-3.8, asa=1.15, orelha=1.12, labio=.8)
ROBUSTO = variar(rosto=(10.0, 9.8, 9.6), mand=(7.7, 7.8, 5.0), boch=4.6, boch_c=(5.7, 5.6, -5.6), queixo=2.8, nariz=1.5, asa=1.1, pescoco=6.0)
ROSTOS = dict(base=BASE, crianca=CRIANCA, feminino=FEMININO, idoso=IDOSO, robusto=ROBUSTO)
