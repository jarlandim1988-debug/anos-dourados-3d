"""Animações: pernas por cinemática inversa, para os pés pisarem no chão, e curvas suaves no resto."""
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from esqueleto import *

QPS = 24
g2 = lambda v: np.array([v[0], v[2], v[1]], float)      # escultura (lado, frente, cima) -> jogo (lado, cima, frente)
conj = lambda q: q * [1, -1, -1, -1]


def ciclo(*k):
    """Curva periódica por pontos (fase, valor)."""
    t = np.array([a for a, _ in k] + [k[0][0] + 1.0])
    v = np.array([b for _, b in k] + [k[0][1]], float)
    c = CubicSpline(t, v, bc_type='periodic')
    return lambda p: c((p - t[0]) % 1.0 + t[0])


def trilha(*k):
    """Curva de ida, sem ultrapassar os pontos (tempo, valor)."""
    c = PchipInterpolator([a for a, _ in k], np.array([b for _, b in k], float), extrapolate=False)
    a, b = k[0][0], k[-1][0]
    return lambda t: c(np.clip(t, a, b))


class Perna:
    def __init__(s, D, a, b, c, dobra=1):
        s.h, s.j, s.t = (g2(D[k]) for k in (a, b, c))
        s.l1, s.l2 = np.hypot(*(s.j - s.h)[1:]), np.hypot(*(s.t - s.j)[1:])
        ang_ = lambda v: np.degrees(np.arctan2(v[2], -v[1]))
        s.a1, s.a2, s.d = ang_(s.j - s.h), ang_(s.t - s.j), dobra

    def __call__(s, dy, dz):
        """Ângulos absolutos (graus em x) para levar o tornozelo a (dy, dz) em relação ao quadril."""
        r = np.clip(np.hypot(dy, dz), abs(s.l1 - s.l2) + 1, (s.l1 + s.l2) * .9985)
        base = np.degrees(np.arctan2(dz, -dy))
        A = np.degrees(np.arccos(np.clip((s.l1 ** 2 + r * r - s.l2 ** 2) / (2 * s.l1 * r), -1, 1)))
        B = np.degrees(np.arccos(np.clip((s.l2 ** 2 + r * r - s.l1 ** 2) / (2 * s.l2 * r), -1, 1)))
        return -(base + s.d * A - s.a1), -(base - s.d * B - s.a2)


PERNA = Perna(J, 'coxa', 'canela', 'pe')
CALC, BOLA = np.array([-5.4, 8.5]), np.array([12.6, 6.0])      # (z, y) do tornozelo ao calcanhar e à bola do pé


def tornozelo(z, y, passo):
    """Posição do tornozelo com o pé girado sobre o calcanhar (passo<0) ou sobre a ponta (passo>0)."""
    t = np.radians(passo)
    c, s = np.cos(t), np.sin(t)
    if passo > 0:
        vz, vy = -BOLA[0], BOLA[1]
        return z + BOLA[0] + vz * c + vy * s, y + (8.5 - BOLA[1]) + vy * c - vz * s
    vz, vy = -CALC[0], CALC[1]
    return z + CALC[0] + vz * c + vy * s, y + vy * c - vz * s


def quadro_(a, b):
    """Base ortonormal: eixo principal a, segundo eixo próximo de b."""
    a = a / np.linalg.norm(a)
    b = b - a * (a @ b)
    b = b / np.linalg.norm(b)
    return np.stack([a, b, np.cross(a, b)], 1)


def q_de(M):
    q = Matrix(M.tolist()).to_quaternion()
    return np.array([q.w, q.x, q.y, q.z])


def braco_ik(S, alvo, polo, s):
    """Rotações absolutas de braço e antebraço para o punho chegar em alvo, com o cotovelo apontando para polo."""
    m = np.array([s, 1, 1.])
    a0, b0 = (g2(J['anteb']) - g2(J['braco'])) * m, (g2(J['mao']) - g2(J['anteb'])) * m
    l1, l2 = np.linalg.norm(a0), np.linalg.norm(b0)
    v = np.asarray(alvo, float) - S
    r = np.clip(np.linalg.norm(v), 8, l1 + l2 - .25)
    u = v / np.linalg.norm(v)
    c = (l1 * l1 + r * r - l2 * l2) / (2 * l1 * r)
    p = np.asarray(polo, float)
    p = p - u * (p @ u)
    p /= np.linalg.norm(p)
    d1 = u * c + p * np.sqrt(max(1 - c * c, 0))
    d2 = u * r - d1 * l1
    h0, h1 = np.cross(a0, [0, 0, 1.]), np.cross(d1, d2)
    return q_de(quadro_(d1, h1) @ quadro_(a0, h0).T), q_de(quadro_(d2, h1) @ quadro_(b0, h0).T)


def humano(quadril=(0, 0, 0), tronco=(0, 0, 0), cabeca=(0, 0, 0), desl=(0, 0, 0), pes=None, bracos=None, maos=None, ombros=(0, 0), abre=(0, 0), alvos=None):
    """Monta a pose completa. Ângulos absolutos (x frente/trás, y giro, z inclinação); pes: {lado: (z, y, passo, x)}."""
    P = {}
    qp, qt, qc = euler(*quadril), euler(*tronco), euler(*cabeca)
    meio = np.array(qp) + np.array(qt)
    meio /= np.linalg.norm(meio)
    P['quadril'] = qp
    P['coluna'] = qmul(conj(qp), meio)
    P['peito'] = qmul(conj(meio), qt)
    nk = np.array(qt) + np.array(qc)
    nk /= np.linalg.norm(nk)
    P['pescoco'] = qmul(conj(qt), nk)
    P['cabeca'] = qmul(conj(nk), qc)
    R = lambda q, v: qmul(qmul(q, np.r_[0, v]), conj(q))[1:]
    for i, (l, s) in enumerate((('.L', 1), ('.R', -1))):
        z, y, passo, lado = (list((pes or {}).get(l[1], (0, 0, 0, 0))) + [0, 0, 0, 0])[:4]
        q0 = g2(J['quadril'])
        h = q0 + np.array(desl) + R(qp, (g2(J['coxa']) - q0) * [s, 1, 1])
        az, ay = tornozelo(z - 1.8, y, passo)
        ax = 9.9 * s + lado
        inc = np.degrees(np.arctan2(ax - h[0] - 1.1 * s, h[1] - ay)) if (pes or {}).get(l[1]) is not None or True else 0
        a1, a2 = PERNA((ay - h[1]) / np.cos(np.radians(inc)), az - h[2])
        ql = quat((0, 0, 1), inc)
        c1, c2 = qmul(ql, quat((1, 0, 0), a1)), qmul(ql, quat((1, 0, 0), a2))
        yaw = quat((0, 1, 0), s * abre[i])
        pf = qmul(yaw, quat((1, 0, 0), passo))
        P['coxa' + l] = qmul(conj(qp), c1)
        P['canela' + l] = qmul(conj(c1), c2)
        P['pe' + l] = qmul(conj(c2), pf)
        P['ponta' + l] = quat((1, 0, 0), -max(passo, 0) * .85)
        d = g2(DB) * [s, 1, 1]
        df = g2(DA) * [s, 1, 1]
        b = (bracos or {}).get(l[1], {})
        sw, ab, cot, tor = b.get('s', 0), b.get('a', 7), b.get('c', 10), b.get('t', 0)
        P['ombro' + l] = euler(0, -s * b.get('of', 0), s * (ombros[i] + max(ab - 70, 0) * .22))
        P['braco' + l] = qmul(qmul(quat((1, 0, 0), -sw), quat((0, 0, 1), s * (ab - 44.7 - max(ab - 70, 0) * .22))), quat(d, s * tor))
        P['anteb' + l] = qmul(quat(np.cross(d, [0, 0, 1]), cot), quat(df, s * b.get('g', 0)))
        ik = (alvos or {}).get(l[1])
        if ik:
            q0 = g2(J['quadril']) + np.array(desl)
            c0 = q0 + R(qp, g2(J['coluna']) - g2(J['quadril']))
            c1_ = c0 + R(meio, g2(J['peito']) - g2(J['coluna']))
            sinal = np.array([s, 1, 1.])
            c2_ = c1_ + R(qt, g2(J['ombro']) * sinal - g2(J['peito']))
            pai = qmul(np.array(qt), P['ombro' + l])
            qa, qb = braco_ik(c2_ + R(pai, (g2(J['braco']) - g2(J['ombro'])) * sinal), np.array(ik[0]) * sinal, np.array(ik[1]) * sinal, s)
            P['braco' + l] = qmul(conj(pai), qa)
            P['anteb' + l] = qmul(qmul(conj(qa), qb), quat(df, s * (ik[2] if len(ik) > 2 else 0)))
        m = (maos or {}).get(l[1], {})
        E = eixo_mao()
        v, u = g2(E[:, 1]) * [s, 1, 1], g2(E[:, 0]) * [s, 1, 1]
        P['mao' + l] = qmul(quat(v, -s * m.get('p', 0)), quat(g2(E[:, 2]) * [s, 1, 1], s * m.get('l', 0)))
        P['dedos' + l] = quat(v, -s * m.get('d', 12))
        P['polegar' + l] = quat(np.cross(v, u) + .5 * u, m.get('t', 0) * s)
    return P, np.array(desl, float)


sen = lambda p, f=0.: np.sin(2 * np.pi * (p + f))
cos = lambda p, f=0.: np.cos(2 * np.pi * (p + f))


# ---------- ciclos ----------
def parado(p):
    r = sen(2 * p)
    x = 1.7 * sen(p)
    b = lambda s, f: dict(s=2 + 1.6 * sen(p, f), a=7.5 + .8 * r, c=15 + 2 * sen(p, f + .2), t=8)
    return humano((0, 1.5 * sen(p), -1.1 * sen(p)), (1.2 - 1.3 * r, -1.0 * sen(p), .9 * sen(p)), (1.0 + .8 * r, 5 * sen(p, .12), 1.6 * sen(p, .3)), (x, -.55 + .2 * r, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), dict(L=b(1, 0), R=b(-1, .45)),
                  dict(L=dict(d=20), R=dict(d=20)), (1.3 * r, 1.3 * r), (9, 9))


def _marcha(p, A, apoio, alto, dorso):
    """Trajetória do pé: apoio andando para trás no chão, depois balanço para a frente."""
    p = p % 1
    if p < apoio:
        u = p / apoio
        z = A * (1 - 2 * u)
        passo = trilha((0, dorso), (.16, 0), (.55, 0), (1, 42))(u)
        return z, 0., float(passo)
    u = (p - apoio) / (1 - apoio)
    e = u - np.sin(2 * np.pi * u) / (2 * np.pi) * .55
    passo = trilha((0, 42), (.22, 46), (.62, 4), (.86, dorso * 1.1), (1, dorso))(u)
    return -A + 2 * A * e, alto * np.sin(np.pi * u ** .8) ** 1.2, float(passo)


def andar(p):
    L, R = _marcha(p, 30, .58, 6.5, -20), _marcha(p + .5, 30, .58, 6.5, -20)
    c = cos(p, -.03)
    b = lambda s: dict(s=-s * 27 * c + 3, a=9, c=20 - s * 11 * cos(p, -.10), t=8)
    return humano((3, -7 * c, 3.0 * sen(p, .02)), (4, 7.5 * c, -1.6 * sen(p)), (1.5 + 1.2 * cos(2 * p, -.1), -1.5 * c, 0), (1.5 * sen(p, .02), -3.5 - 2.1 * cos(2 * p, -.03), 0), dict(L=L, R=R), dict(L=b(1), R=b(-1)),
                  dict(L=dict(d=24), R=dict(d=24)), (1.5 * cos(2 * p), 1.5 * cos(2 * p)), (5, 5))


CZ = ciclo((0, 25), (.15, -3), (.31, -33), (.45, -45), (.60, -20), (.75, 20), (.89, 37))
CY = ciclo((0, 0), (.08, 0), (.15, 0), (.24, 0), (.31, 1.5), (.45, 27), (.60, 40), (.75, 27), (.89, 8.5))
CP = ciclo((0, -6), (.15, 0), (.31, 46), (.45, 78), (.60, 62), (.75, 18), (.89, -12))


def correr(p):
    f = lambda q: (float(CZ(q)), max(float(CY(q)), 0), float(CP(q)))
    c = cos(p, -.02)
    b = lambda s: dict(s=-s * 48 * c + 6, a=13, c=88 - s * 18 * cos(p, -.06), t=20)
    return humano((10, -11 * c, 4 * sen(p)), (15, 13 * c, -2.5 * sen(p)), (3, -2 * c, 0), (1.2 * sen(p), -7.2 - 4.4 * cos(2 * p, -.145), 2), dict(L=f(p), R=f(p + .5)), dict(L=b(1), R=b(-1)),
                  dict(L=dict(d=72, t=20), R=dict(d=72, t=20)), (4, 4), (2, 2))


def falar(p):
    a, b = ciclo((0, 0), (.12, 1), (.30, .7), (.42, 1), (.58, .15), (.80, .1)), ciclo((0, .1), (.35, .1), (.50, .3), (.64, 1), (.78, .75), (.88, 1))
    r = sen(2 * p)
    m = lambda k, f: dict(s=8 + 26 * k, a=11 + 10 * k, c=26 + 62 * k + 7 * sen(4 * p, f) * k, t=14 + 26 * k, g=-52 * k)
    return humano((0, 2 * sen(p), -1), (2 - r, 5 * sen(p, .1), 1.5 * sen(p)), (2 + 3.5 * sen(3 * p), 6 * sen(p, .15), 3.5 * sen(2 * p, .1)), (1.2 * sen(p), -1.4, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), dict(R=m(float(a(p)), 0), L=m(float(b(p)), .2)),
                  dict(L=dict(d=14, p=-10 * float(b(p))), R=dict(d=14, p=-10 * float(a(p)))), (2, 2), (9, 9))


def dancar(p):
    c, s2 = sen(p), np.abs(sen(p))
    k = lambda f: dict(s=30 + 14 * sen(2 * p, f), a=34 + 30 * max(sen(p, f), 0), c=92 + 16 * sen(2 * p, f), t=30)
    pe = lambda s: (0, 7.5 * max(-s * c, 0) ** 1.2, 14 * max(-s * c, 0), s * 2 + 4.5 * c)
    return humano((3, 12 * c, 7 * c), (5, -10 * c, -8 * c), (-2 + 5 * cos(2 * p), 9 * c, 8 * c), (6.5 * c, -5.5 + 3.2 * s2, 0), dict(L=pe(1), R=pe(-1)), dict(L=k(0), R=k(.5)), dict(L=dict(d=55), R=dict(d=55)), (5 * s2, 5 * s2), (14, 14))


def comemorar(p):
    h = trilha((0, -14), (.16, 0), (.40, 24), (.64, 0), (.80, -16), (1, -14))(p)
    ar = max(float(h), 0)
    y = float(min(h, 0))
    abr = trilha((0, 118), (.22, 158), (.62, 152), (.84, 116), (1, 118))(p)
    pe = (-3 * (ar > 0), ar, 34 * min(ar / 9, 1))
    k = lambda f: dict(s=6, a=float(abr) + 5 * sen(2 * p, f), c=30 + 26 * float(trilha((0, 1), (.25, .1), (.62, .1), (1, 1))(p)), t=-40)
    return humano((6 * (y < -3), 4 * sen(p), 0), (-4 + 9 * float(trilha((0, 1), (.2, 0), (.6, 0), (.82, 1), (1, 1))(p)), 0, 2 * sen(p)), (-14 + 6 * float(trilha((0, 1), (.2, 0), (.6, 0), (1, 1))(p)), 6 * sen(p), 4 * sen(p)), (0, y + ar, 0), dict(L=pe, R=pe), dict(L=k(0), R=k(.3)),
                  dict(L=dict(d=78, t=20), R=dict(d=78, t=20)), (7, 7), (8, 8))


def carregar(p):
    r = sen(p)
    k = ((13, 110 + r * .5, 33), (.55, -1, -.35), 70)
    return humano((0, 0, 0), (-3, 0, 0), (0, 0, 0), (0, -.6, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), None, dict(L=dict(d=34, l=10), R=dict(d=34, l=10)), (2, 2), (9, 9), dict(L=k, R=k))


# ---------- gestos de uma vez ----------
def acenar(p):
    k = float(trilha((0, 0), (.20, 1), (.82, 1), (1, 0))(p))
    w = sen(3.5 * p) * k
    P, d = humano((0, 0, -1.5 * k), (0, -4 * k, 2.5 * k), (-2 * k, -5 * k, -5 * k), (1.5 * k, -1.2, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), dict(L=dict(s=2, a=7.5, c=15, t=8), R=dict(s=2 + 14 * k, a=7.5 + 97 * k, c=15 + 78 * k + 20 * w, t=8 - 98 * k, g=-20 * k)),
                  dict(L=dict(d=20), R=dict(d=20 - 22 * k, l=9 * w)), (0, 4 * k), (9, 9))
    return P, d


def chutar(p):
    z = trilha((0, 0), (.30, -36), (.50, 34), (.66, 44), (1, 0))(p)
    y = trilha((0, 0), (.16, 5), (.30, 20), (.44, 3), (.56, 14), (.68, 24), (.88, 5), (1, 0))(p)
    ps = trilha((0, 0), (.30, 58), (.46, 24), (.62, 8), (1, 0))(p)
    k = float(trilha((0, 0), (.30, 1), (.60, -1), (1, 0))(p))
    f = abs(k)
    return humano((6 * k, -14 * k, 2 * f), (6 + 5 * k, 16 * k, 0), (7, 3 * k, 0), (2.0 * f, -3.4 * f - .6, 2), dict(L=(0, 0, 0), R=(float(z), float(y), float(ps))), dict(L=dict(s=34 * k, a=18 + 26 * f, c=26, t=8), R=dict(s=-30 * k, a=16 + 24 * f, c=26, t=8)),
                  dict(L=dict(d=20), R=dict(d=20)), (3 * f, 3 * f), (8, 4))


def pegar(p):
    k = float(trilha((0, 0), (.38, 1), (.52, 1), (1, 0))(p))
    c = float(trilha((0, 0), (.40, 0), (.62, 1), (1, .0))(p))
    return humano((26 * k, 0, 0), (58 * k, -6 * k, 0), (34 * k, 0, 0), (0, -33 * k - .8, -11 * k), dict(L=(7 * k, 0, 0), R=(-13 * k, 0, 24 * k)), dict(L=dict(s=2 + 30 * k, a=10 + 6 * k, c=15 + 42 * k, t=8), R=dict(s=2 + 66 * k + 22 * c, a=10, c=15 + 6 * k + 52 * c, t=8)),
                  dict(L=dict(d=20), R=dict(d=20 + 50 * c)), (0, -2 * k), (8, 8))


def pulo(p):
    """0 = impulso, 0.5 = subindo/topo, 1 = caindo."""
    q = lambda *v: float(trilha((0, v[0]), (.5, v[1]), (1, v[2]))(p))
    L, R = (q(10, 22, 10), q(6, 26, 10), q(20, 24, 26)), (q(-24, -20, -4), q(6, 15, 7), q(46, 52, 30))
    b = lambda s: dict(s=q(30, 24, 8) * (1 if s > 0 else .3), a=q(24, 48, 66), c=q(60, 46, 30), t=8)
    return humano((q(4, 4, 0), 0, 0), (q(8, 4, 6), 0, 0), (q(-6, 0, 10), 0, 0), (0, q(-1, 4, -1), 0), dict(L=L, R=R), dict(L=b(1), R=b(-1)), dict(L=dict(d=8), R=dict(d=8)), (6, 6), (6, 6))


def abraco(p):
    """Foto da turma: a mão esquerda por cima dos ombros do amigo, a direita nas costas do outro."""
    r = sen(p)
    return humano((0, 0, 1.2 * r), (-1 + .8 * r, 0, 1.6 * r), (-2, 3 * sen(p, .2), 3 * r), (1.6 * r, -.6, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), None, dict(L=dict(d=46, p=34, t=10), R=dict(d=16)), (9, 1), (9, 9),
                  dict(L=((61, 144.5, -10.5), (.1, -.3, -1), 30), R=((52, 116, -17.5), (.2, -.5, -1), 0)))


def cintura(p):
    """Mãos na cintura, peito aberto."""
    r = sen(2 * p)
    x = 1.4 * sen(p)
    k = ((18.6, 100.5, 4.5), (1, .1, -.9), -46)
    return humano((0, 0, -1.2 * sen(p)), (-2.5 - 1.1 * r, 3 * sen(p), 1.2 * sen(p)), (1 + r, 7 * sen(p, .2), 2 * sen(p, .3)), (x, -.6, 0), dict(L=(0, 0, 0, 1.5), R=(0, 0, 0, -1.5)), None, dict(L=dict(d=34, l=-22), R=dict(d=34, l=-22)), (2 + r, 2 + r), (12, 12), dict(L=k, R=k))


def maos_atras(p):
    """Mãos dadas atrás das costas."""
    r = sen(2 * p)
    return humano((0, 0, -1.0 * sen(p)), (-1.5 - 1.2 * r, 2 * sen(p), 1.0 * sen(p)), (1 + .8 * r, 6 * sen(p, .15), 2 * sen(p, .3)), (1.4 * sen(p), -.6, 0), dict(L=(0, 0, 0), R=(0, 0, 0)), None, dict(L=dict(d=30), R=dict(d=24)), (r, r), (9, 9),
                  dict(L=((3.5, 95, -16.5), (1, 0, -.35), 40), R=((3.5, 92, -19.5), (1, 0, -.35), 40)))


def sentar(p):
    r = sen(p)
    k = ((13.5, 61, 25), (1, -.1, -.5), 40)
    return humano((-4, 0, 0), (2 - r, 0, 0), (2 + r, 5 * sen(p, .2), 0), (0, -45.5, -8), dict(L=(35, 0, 0), R=(33, 0, 0)), None, dict(L=dict(d=16), R=dict(d=16)), (r, r), (6, 6), dict(L=k, R=k))


# ---------- Caramelo ----------
FR, TR = Perna(JC, 'braco', 'anteb', 'mao', -1), Perna(JC, 'coxa', 'canela', 'pe', 1)


def cao(corpo=(0, 0, 0), peito=(0, 0, 0), pesc=(0, 0, 0), cab=(0, 0, 0), desl=(0, 0, 0), pes=None, cauda=(0, 0), orelha=0.):
    P = {}
    qp, qt = euler(*corpo), euler(*peito)
    P['quadril'], P['coluna'] = qp, qmul(conj(qp), np.array(qt))
    P['peito'] = np.array([1., 0, 0, 0])
    P['pescoco'], P['cabeca'] = euler(*pesc), euler(*cab)
    R = lambda q, v: qmul(qmul(q, np.r_[0, v]), conj(q))[1:]
    q0, pt = g2(JC['quadril']), g2(JC['peito'])
    pch = q0 + np.array(desl) + R(qt, pt - q0)
    for l, s in (('.L', 1), ('.R', -1)):
        for k, base, og, qq, (n1, n2, n3) in (('F', FR, pch, qt, ('braco', 'anteb', 'mao')), ('T', TR, None, qp, ('coxa', 'canela', 'pe'))):
            z, y, g = (pes or {}).get(k + l[1], (0, 0, 0))
            h = (pch + R(qt, (base.h - pt) * [s, 1, 1])) if k == 'F' else (q0 + np.array(desl) + R(qp, (base.h - q0) * [s, 1, 1]))
            a1, a2 = base(base.t[1] + y - h[1], base.t[2] + z - h[2])
            c1, c2, c3 = (quat((1, 0, 0), a) for a in (a1, a2, g))
            P[n1 + l], P[n2 + l], P[n3 + l] = qmul(conj(qq), c1), qmul(conj(c1), c2), qmul(conj(c2), c3)
        P['orelha' + l] = quat((0, 0, 1), s * orelha)
    for i in (1, 2, 3):
        P['cauda%d' % i] = euler(cauda[0] * .6, 0, cauda[1] * (.7 + .25 * i))
    return P, np.array(desl, float)


def dog_parado(p):
    r = sen(2 * p)
    return cao((0, 1.5 * sen(4 * p), 0), (.6 * r, 0, 0), (-2 + 1.5 * r, 6 * sen(p), 0), (3 * r, 8 * sen(p, .1), 9 * sen(p, .2)), (0, -.5 + .25 * r, 0), None, (4, 26 * sen(4 * p)), 3 * r)


def _pata(p, A, alto, apoio=.52):
    p %= 1
    if p < apoio:
        return A * (1 - 2 * p / apoio), 0., 18 * max(p / apoio - .7, 0) / .3
    u = (p - apoio) / (1 - apoio)
    return -A + 2 * A * (u - np.sin(2 * np.pi * u) / (2 * np.pi) * .5), alto * np.sin(np.pi * u) ** 1.1, 46 * np.sin(np.pi * u ** .7)


def dog_andar(p):
    f = lambda q: _pata(p + q, 11, 6)
    return cao((0, 0, 2.2 * sen(p)), (.8 * sen(2 * p), 2 * sen(p), -1.5 * sen(p)), (2 + 3 * cos(2 * p), 0, 0), (-3 * cos(2 * p), 0, 2 * sen(p)), (0, -1.6 - .9 * cos(2 * p, -.05), 0), dict(FL=f(0), TR=f(.04), FR=f(.5), TL=f(.54)), (8, 14 * sen(2 * p)), 6 * cos(2 * p))


def dog_correr(p):
    f = lambda q: _pata(p + q, 19, 9, .40)
    s = sen(p, -.05)
    return cao((-9 * s, 0, 0), (11 * s, 0, 0), (10 - 8 * s, 0, 0), (-8 + 5 * s, 0, 0), (0, -2.2 + 3.4 * cos(p, .30), 0), dict(FL=f(0), FR=f(.09), TL=f(.50), TR=f(.58)), (-22 + 10 * s, 4 * sen(2 * p)), 16 + 14 * cos(p, .2))


def dog_sentar(p):
    r = sen(2 * p)
    return cao((-34, 0, 0), (-33 + .6 * r, 0, 0), (20, 6 * sen(p), 0), (14 + 2 * r, 9 * sen(p, .1), 11 * sen(p, .25)), (0, -21.5, 1), dict(TL=(12, 0, 0), TR=(12, 0, 0), FL=(-6.5, 0, 0), FR=(-6.5, 0, 0)), (24, 28 * sen(5 * p)), 3 * r)


def dog_feliz(p):
    h = max(float(trilha((0, -4), (.18, 0), (.42, 13), (.66, 0), (.82, -5), (1, -4))(p)), -5)
    ar = max(h, 0)
    g = (0, ar, 26 * min(ar / 6, 1))
    return cao((-9 * ar / 13, 6 * sen(2 * p), 0), (-13 * ar / 13 + 3, 0, 0), (-6, 0, 0), (-6, 8 * sen(p), 8 * sen(2 * p)), (0, h, 0), dict(FL=g, FR=g, TL=g, TR=g), (6, 34 * sen(4 * p)), 20 * ar / 13)


# nome: (função, segundos, em ciclo)
HUMANO = dict(parado=(parado, 4.0, 1), andar=(andar, 1.0, 1), correr=(correr, .66, 1), falar=(falar, 3.2, 1), dancar=(dancar, 1.1, 1), comemorar=(comemorar, .80, 1), carregar=(carregar, 2.0, 1), abraco=(abraco, 3.0, 1), sentar=(sentar, 4.0, 1), cintura=(cintura, 4.4, 1), maos_atras=(maos_atras, 4.6, 1),
              acenar=(acenar, 1.9, 0), chutar=(chutar, .62, 0), pegar=(pegar, .90, 0), pulo=(pulo, .50, 0))
CACHORRO = dict(parado=(dog_parado, 3.0, 1), andar=(dog_andar, .50, 1), correr=(dog_correr, .42, 1), sentar=(dog_sentar, 3.0, 1), feliz=(dog_feliz, .66, 1))


def quadros(seg):
    return max(int(round(seg * QPS)), 8)


def gravar(arm, nome, fn, seg, loop):
    """Cria uma Action de verdade, com curvas por osso, para poder ser editada no Blender."""
    n = quadros(seg)
    ac = bpy.data.actions.new(nome)
    ac.use_fake_user = True
    ac.use_frame_range = True
    ac.frame_start, ac.frame_end = 0, n
    ac.use_cyclic = bool(loop)
    arm.animation_data_create()
    arm.animation_data.action = ac
    ossos_ = [b for b in arm.pose.bones if b.name != 'raiz']
    Q = np.zeros((len(ossos_), n + 1, 4))
    D = np.zeros((n + 1, 3))
    for k in range(n + 1):
        pose, d = fn(k / n)
        posar(arm, pose, d)
        for i, b in enumerate(ossos_):
            Q[i, k] = b.rotation_quaternion[:]
        D[k] = arm.pose.bones['quadril'].location[:]
    for k in range(1, n + 1):
        Q[:, k] *= np.where((Q[:, k] * Q[:, k - 1]).sum(-1, keepdims=True) < 0, -1, 1)
    fr = np.arange(n + 1, dtype=float)

    def curva(caminho, i, v, grupo):
        c = ac.fcurve_ensure_for_datablock(arm, caminho, index=i, group_name=grupo)
        c.keyframe_points.add(n + 1)
        c.keyframe_points.foreach_set('co', np.stack([fr, v], 1).ravel())
        c.update()
    for i, b in enumerate(ossos_):
        if np.abs(Q[i] - [1, 0, 0, 0]).max() < 1e-5:
            continue
        for j in range(4):
            curva('pose.bones["%s"].rotation_quaternion' % b.name, j, Q[i, :, j], b.name)
    for j in range(3):
        curva('pose.bones["quadril"].location', j, D[:, j], 'quadril')
    return ac
