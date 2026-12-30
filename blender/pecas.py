"""Fabrica todas as peças, por grupo, e guarda cada grupo num .blend de cache.

Uso: python pecas.py <rosto|cabelos|cabelos2|roupas|acessorios> <pasta de cache>
Cada material é um "lugar de cor": o jogo pinta pele, cabelo, roupa etc. de acordo com o personagem.
"""
import sys, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from acessorios import *
from corpo import _v
import rosto as R
import cabelos as K

# lugar de cor: (cor de exemplo, rugosidade)
LUGAR = dict(fixo=('#ffffff', .6), pele=('#e8b48c', .5), cabelo=('#4a2c1a', .5), iris=('#6b3f1d', .15), brilho=('#ffffff', .2), roupa=('#d8402f', .8), gola=('#fff7e2', .8), calca=('#2b4a7d', .85), meia=('#fff7e2', .85),
             tenis=('#f3efe6', .6), sola=('#ffffff', .6), jaqueta=('#26323a', .8), mochila=('#ffc933', .7), acento=('#d8402f', .6))


def lugar(n):
    cor, rug = LUGAR[n]
    return material(n, cor, rug, sss=.2 if n == 'pele' else 0, emis=1.3 if n == 'brilho' else 0, verniz=1 if n == 'iris' else 0)


def acaba(o, *mats, cor=(1, 1, 1)):
    if cor is not None:
        pintar(o, cor)
    vestir_mat(o, *[lugar(m) for m in mats])
    return o


# ---------- rosto ----------
def marcos(g):
    """Pontos de referência do rosto, para levar a mesma malha de um tipo de rosto a outro."""
    L = []
    R_ = g['olho_r'] + .42
    for a, e in [(0, 0), (0, 30), (0, -28), (-49, 0), (50, 0), (0, 60), (0, -55), (-75, 10), (80, 5)]:
        a_, e_ = np.radians([a, e])
        L.append(R.do_olho(R_ * np.cos(e_) * np.sin(a_), R_ * np.cos(e_) * np.cos(a_), R_ * np.sin(e_), g))
    L.append(np.array(g['olho']) - [0, 3, 0])
    fr = lambda x, z: np.array([x, float(R.frente(g, x, z)), z])
    nz = g['nariz_z']
    bico = fr(0, nz)
    L += [bico + [0, g['nariz_f'], .25], bico + [0, .2, -g['nariz'] - .4], fr(0, 1.2), bico + [g['asa'] * 2.2, .1, -.2]]
    bz, bl = g['boca_z'], g['boca_l']
    for x in (0, bl * .5, bl):
        L += [fr(x, bz + .042 * x * x), fr(x, bz + 1.5), fr(x, bz - 1.7), fr(x, bz) - [0, 3.4, 0]]
    q = np.array(g['queixo_c'])
    L += [q + [0, g['queixo'] * .8, 0], q + [0, 0, -g['queixo']], fr(5, bz), fr(4.9, -4.5), fr(7.5, -3), fr(7.0, -8)]
    m, ms = np.array(g['mand_c']), np.array(g['mand'])
    L += [m + [ms[0], 0, 0], m + [ms[0] * .7, 0, -ms[2] * .7], m + [0, 0, -ms[2]]]
    rc, rs = np.array(g['rosto_c']), np.array(g['rosto'])
    L += [rc + [rs[0], 0, 0], rc + [rs[0] * .7, rs[1] * .7, 0]]
    e = g['orelha']
    c = np.array([10.1, -1.2, -.3])
    L += [c, c + [1, 0, 3.5 * e], c + [1, 0, -3.5 * e], c + [1.5, 2.2 * e, 0], c + [1.5, -2.4 * e, 0]]
    c, s = np.array(g['cranio_c']), np.array(g['cranio'])
    for d in [(1, 0, 0), (0, -1, 0), (0, 0, 1), (.7, .7, .1), (.7, -.7, 0), (0, .7, .7), (0, -.7, .7), (.7, 0, .7), (0, -.8, -.5)]:
        L.append(c + s * d / np.linalg.norm(d))
    L.append([0, 5.5 + 3 + g['testa'], 6.5])
    p = g['pescoco']
    for z in (-13, -18.5):
        L += [[p, -2.2, z], [0, p - 2.2, z], [0, -p - 2.2, z]]
    L = np.array(L, float)
    esp = L[L[:, 0] > .05] * [-1, 1, 1]
    return np.vstack([L, esp])


def levar(P, g0, g1, passos=8):
    """Transforma pontos do rosto g0 no rosto g1: marcos guiam, a superfície esculpida corrige."""
    from scipy.interpolate import RBFInterpolator
    P0 = P.astype(F)
    P = P.astype(float)
    mix = lambda t: {k: (tuple(np.array(g0[k]) * (1 - t) + np.array(g1[k]) * t) if isinstance(g0[k], tuple) else g0[k] * (1 - t) + g1[k] * t) for k in g0}
    a = marcos(g0)
    for i in range(1, passos + 1):
        g = mix(i / passos)
        b = marcos(g)
        P = P + RBFInterpolator(a, b - a, kernel='linear', smoothing=0)(P)
        a = b
    # em volta dos olhos a correspondência é exata: mesmo ângulo na pálpebra, mesma espessura
    S = espelho(P0)
    q = np.stack(R.olho_local(S, g0), -1)
    r = np.maximum(np.linalg.norm(q, axis=1), 1e-3)
    az_ = np.abs(np.degrees(np.arctan2(q[:, 0], q[:, 1])))
    w = degrau(g0['olho_r'] + 2.4, g0['olho_r'] + .9, r) * degrau(92, 62, az_)
    E = R.do_olho(*(q / r[:, None] * (r + g1['olho_r'] - g0['olho_r'])[:, None]).T, g1)
    E[:, 0] *= np.where(P0[:, 0] < 0, -1, 1)
    P = P * (1 - w[:, None]) + E * w[:, None]
    fn = R.cabeca(g1)
    d = fn(P.astype(F))
    ab = R.abertura(espelho(P.astype(F)), g1)
    lab = np.abs(P[:, 2] - g1['boca_z'] - .042 * P[:, 0] ** 2)
    livre = ~((lab < .9) & (np.abs(P[:, 0]) < g1['boca_l'] + .4) & (P[:, 1] > 5)) & (ab > .25) & (P[:, 2] > -18.4)
    Q = projetar(fn, P.astype(F), 2, .25)
    P[livre] = Q[livre]
    return P.astype(F)


VARIA = ['crianca', 'feminino', 'idoso', 'robusto']


def g_rosto():
    g = R.BASE
    o = R.fazer_cabeca(g, 8200, .17)
    acaba(o, 'pele', cor=None)
    P0, ab = coords(o), ler_vetor(o, 'aberta')
    guardar_vetor(o, 'N_base', grad(R.cabeca(g), ab, .06))
    for v in VARIA:
        gv = R.ROSTOS[v]
        Q = levar(ab, g, gv)
        guardar_vetor(o, 'N_' + v, grad(R.cabeca(gv), Q, .06))
        shape(o, 'v_' + v, R.fechar_boca(Q, gv))
    for e in R.EXPR:
        shape(o, e, R.expressao(e, P0, g))
    saida = [o]
    for tipo, fab in [('olhos', R.olhos), ('sobrancelhas_m', lambda g: R.sobrancelhas(g, 'm')), ('sobrancelhas_f', lambda g: R.sobrancelhas(g, 'f')), ('sobrancelhas_g', lambda g: R.sobrancelhas(g, 'g')),
                      ('cilios_m', lambda g: R.cilios(g, 'm')), ('cilios_f', lambda g: R.cilios(g, 'f'))]:
        q = fab(g)
        q.name = tipo
        if tipo == 'olhos':
            acaba(q, 'fixo', 'iris', 'brilho', cor=None)
        elif 'cil' in tipo:
            acaba(q, 'fixo', cor=(.012, .008, .007))
        else:
            acaba(q, 'cabelo')
        B = coords(q)
        for v in VARIA:
            t = fab(R.ROSTOS[v])
            shape(q, 'v_' + v, coords(t))
            bpy.data.objects.remove(t)
        if tipo == 'olhos':
            for eixo in ('lado', 'cima'):
                t = R.olhos(g, **{eixo: R.GIRO})
                shape(q, 'olhar_' + eixo, coords(t))
                bpy.data.objects.remove(t)
        else:
            for e in R.EXPR:
                shape(q, e, R.expressao(e, B, g))
        saida.append(q)
    d, l = R.dentes(g), R.lingua(g)
    acaba(d, 'fixo', cor=(.96, .93, .86))
    acaba(l, 'fixo', cor=(.62, .13, .14))
    for q in (d, l):
        B = coords(q)
        for v in VARIA:
            if q is d:
                t = R.dentes(R.ROSTOS[v])
                shape(q, 'v_' + v, coords(t))
                bpy.data.objects.remove(t)
            else:
                shape(q, 'v_' + v, levar(B, g, R.ROSTOS[v]))
        if q is l:
            for e in R.EXPR:
                shape(q, e, R.expressao(e, B, g))
        saida.append(q)
    for n in ('barba', 'bigode'):
        saida.append(acaba(K.fazer_barba(n, o, g), 'cabelo'))
    return saida


def g_cabelos(nomes):
    s = []
    for n in nomes:
        s.append(acaba(K.fazer_cabelo(n), 'cabelo'))
    if 'coque' in nomes:
        s.append(acaba(liga_coque(), 'acento'))
    return s


# ---------- roupas ----------
MG = _v('braco') + DB * MANGA
so_manga = lambda c: c[..., 0] > 19


def g_roupas():
    s = []
    n = dict(barras=[((0, 0, BARRA), (0, .035, -1), .8, 2.5, lambda c: c[..., 0] < 19), (MG, DB, .8, 3.0, so_manga)])
    s.append(acaba(esculpir('camiseta', camiseta, (-1, -16, 83), (36, 16, 150), .55, 1650, riscos=[(MG - DB * 2.3, DB, so_manga)], cores=[(1, lambda c: so_manga(espelho(c)) & (plano(espelho(c), MG - DB * 2.3, DB) > 0))], **n), 'roupa', 'gola'))
    # só a frente da camiseta, para usar por baixo da jaqueta aberta
    pt = esculpir('peitilho', camiseta, (-1, -16, 83), (36, 16, 150), .55, 1650, barras=n['barras'][:1], cortes=[((9.5, 0, 0), (1, 0, 0)), ((0, 1.5, 0), (0, -1, 0))])
    s.append(acaba(pt, 'roupa'))
    s.append(acaba(gola(camiseta), 'gola'))
    s.append(acaba(gola_por_baixo(), 'gola'))
    bz = lambda z, e=.8: [((0, 0, z), (0, 0, -1), e, 2.4)]
    s.append(acaba(esculpir('calca', calca(), (-1, -16, 0), (20, 16, 102), .55, 1500, barras=bz(4.4)), 'calca'))
    s.append(acaba(esculpir('bermuda', bermuda(), (-1, -16, 47), (21, 16, 102), .5, 950, barras=bz(53), riscos=[((0, 0, 55.2), (0, 0, 1))], cores=[]), 'calca'))
    s.append(acaba(saia_pregas(), 'calca'))
    j, t = _v('canela'), _v('pe')
    s.append(acaba(esculpir('pernas', pernas(), (2, -11, 5), (18, 11, 68), .35, 1000, riscos=[((0, 0, 23), (0, 0, 1)), ((0, 0, 20.8), (0, 0, 1)), ((0, 0, 18.6), (0, 0, 1))], cortes=[((0, 0, 63.5), (0, 0, 1)), ((0, 0, 6), (0, 0, -1))],
                             cores=[(1, lambda c: c[:, 2] < 23), (2, lambda c: (c[:, 2] < 20.8) & (c[:, 2] > 18.6))]), 'pele', 'meia', 'acento'))
    b = _v('braco')
    s.append(acaba(esculpir('bracos', bracos(), (14, -8, 74), (68, 12, 137), .22, 2300, lambda P: .7 * degrau(48, 52, P[:, 0]), .4, cortes=[(b + DB * 10, -DB)]), 'pele'))
    m = _v('mao')
    pu = m - DA * 4.0
    jm = lambda c: c[..., 0] > 17.5
    s.append(acaba(esculpir('jaqueta', jaqueta, (-1, -18, 81), (57, 17, 150), .5, 3000, barras=[((0, 0, 86), (0, 0, -1), 1.0, 2.2, lambda c: c[..., 0] < 22), (m - DA * .2, DA, .9, 2.5, lambda c: c[..., 0] > 40)],
                             riscos=[(b + [1.0, 0, 0], (.986, 0, .166), lambda c: c[..., 0] > 11), ((0, 0, 119), (0, 0, 1), lambda c: 15 < c[..., 0] < 21), (pu, DA, lambda c: c[..., 0] > 40), (pu + DA * 1.1, DA, lambda c: c[..., 0] > 40), (pu + DA * 2.0, DA, lambda c: c[..., 0] > 40), ((0, 0, 90.4), (0, 0, 1), lambda c: c[..., 0] < 22), ((0, 0, 89.0), (0, 0, 1), lambda c: c[..., 0] < 22)],
                             cores=[(1, lambda c: (plano(espelho(c), b + [1.0, 0, 0], (.986, 0, .166)) > 0) & ((c[:, 2] > 119) | (espelho(c)[:, 0] > 19.4)) & (plano(espelho(c), pu, DA) < 0)), (2, lambda c: (espelho(c)[:, 0] > 40) & (np.abs(plano(espelho(c), pu + DA * 1.55, DA)) < .45)), (2, lambda c: (espelho(c)[:, 0] < 20) & (np.abs(c[:, 2] - 89.7) < .7))]), 'jaqueta', 'roupa', 'gola'))
    c1 = m - DA * 1.0
    n1 = uni(DA + [0, 0, .1])
    s.append(acaba(esculpir('beca', beca, (-1, -30, 17), (62, 29, 150), .6, 3000, barras=[((0, 0, 25), (0, 0, -1), 1.4, 6, lambda c: c[..., 0] < 32), (c1, n1, 1.1, 6, lambda c: c[..., 0] > 32)], riscos=[(c1 - n1 * 3.2, n1, lambda c: c[..., 0] > 32)],
                             cores=[(1, lambda c: (espelho(c)[:, 0] > 32) & (plano(espelho(c), c1 - n1 * 3.2, n1) > 0))]), 'jaqueta', 'acento'))
    s.append(acaba(esculpir('estola', estola, (-1, -18, 66), (16, 18, 150), .32, 1100, riscos=[((0, 0, 79), (0, 0, 1)), ((0, 0, 77), (0, 0, 1))], cores=[(1, lambda c: np.abs(c[:, 2] - 78) < 1)]), 'acento', 'gola'))
    s.append(acaba(esculpir('avental', avental, (-1, -17, 58), (20, 19, 133), .4, 1600), 'gola'))
    s.append(acaba(alcas_avental(), 'gola'))
    s.append(acaba(esculpir('sola', solado, (2.5, -14, -.6), (19, 19, 7), .22, 620), 'sola'))
    s.append(acaba(esculpir('cabedal', cabedal, (2.5, -14, 0), (19, 19, 16), .22, 1000), 'tenis'))
    s.append(acaba(cadarcos(), 'acento'))
    return s


def g_acessorios():
    from cachorro import fazer_cachorro
    s = [acaba(esculpir('mochila', mochila, (-1, -31, 98), (17, -8, 139), .4, 1250), 'mochila'), acaba(alcas_mochila(), 'mochila', cor=None)]
    s += [acaba(distintivo(camiseta), 'fixo', cor=None), acaba(distintivo(jaqueta, 8.6, 124.0, 2.5, 'distintivo_jaqueta'), 'fixo', cor=None)]
    s.append(acaba(esculpir('bone', bone, (-1, -17, 3), (15, 25, 20), .3, 1100), 'acento'))
    s += [acaba(esculpir('capelo', capelo, (-21, -23, 3), (21, 21, 20), .35, 760, sim=False), 'jaqueta'), acaba(pingente(), 'fixo', cor=(1, .55, .05))]
    a, l = oculos(True)
    s += [acaba(a, 'fixo', cor=(.03, .02, .022)), acaba(l, 'fixo', cor=(.012, .016, .03))]
    a, c = fone()
    s += [acaba(a, 'fixo', cor=(.03, .03, .035)), acaba(esculpir('fone_conchas', c, (7, -7, -7), (17, 6, 7), .3, 640), 'acento')]
    s.append(acaba(esculpir('cachecol', cachecol, (-14, -14, 110), (14, 18, 149), .4, 1700, sim=False, riscos=[((0, 0, 121), (0, 0, 1)), ((0, 0, 118.5), (0, 0, 1))], cores=[(1, lambda c: np.abs(c[:, 2] - 119.75) < 1.25)]), 'acento', 'gola'))
    a, j = coroa()
    s += [acaba(a, 'fixo', cor=(1, .56, .06)), acaba(j, 'fixo', cor=None), acaba(pulseira(), 'fixo', cor=None), acaba(laco(), 'acento'), acaba(laco((10.8, .8, 14.4), 'laco_alto'), 'acento')]
    for o in fazer_cachorro():
        s.append(acaba(o, 'fixo', 'brilho', cor=None) if 'olhos' in o.name else acaba(o, 'fixo', cor=None))
    return s


GRUPOS = dict(rosto=g_rosto, cabelos=lambda: g_cabelos(['topete', 'cacheado', 'curto', 'careca', 'comprido']), cabelos2=lambda: g_cabelos(['cacheado2', 'franja', 'coque']), roupas=g_roupas, acessorios=g_acessorios)
CABECA = ('cabelo', 'bone', 'capelo', 'oculos', 'fone', 'coroa', 'laco')

if __name__ == '__main__':
    t0 = time.time()
    limpar_cena()
    q = GRUPOS[sys.argv[1]]()
    for o in q:
        if sys.argv[1] == 'rosto' or o.name.startswith(CABECA):   # peças da cabeça vão para o lugar no corpo
            M = lambda P: P * ECAB + CAB
            if o.data.shape_keys:
                for k in o.data.shape_keys.key_blocks:
                    a = np.empty(len(k.data) * 3, F)
                    k.data.foreach_get('co', a)
                    k.data.foreach_set('co', pb(M(bp(a.reshape(-1, 3)))).astype(F).ravel())
            mover(o, M(coords(o)))
    bpy.ops.wm.save_as_mainfile(filepath='%s/%s.blend' % (sys.argv[2], sys.argv[1]))
    print(sys.argv[1], round(time.time() - t0, 1), 's', {o.name: len(o.data.polygons) for o in q})
