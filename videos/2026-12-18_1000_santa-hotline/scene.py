"""The 1955 Santa hotline legend (fact-or-fake, brand TLTY 2i). Sets: war, kid, phones, ad, base, ring, line, draw, wipe, press, sky."""
import kit
from kit import *
HERO0 = ((0.0, 1.35, 4.6), (0.0, 1.75, 0.0), 58)
HERO = ((0.35, 1.4, 5.1), (0.0, 1.75, 0.0), 58)
SPEC = [
 (0, None, 'war', HERO0, HERO),
 (1, None, 'kid', ((0.7, 1.5, 4.0), (0.0, 1.15, 0.0), 54), ((0.5, 1.4, 3.4), (0.0, 1.15, 0.0), 52)),
 (1, 'war', 'war', ((-1.1, 1.5, 3.9), (0.0, 1.7, 0.0), 56), ((-0.9, 1.5, 3.4), (0.0, 1.7, 0.0), 54)),
 (2, None, 'phones', ((0.0, 2.0, 5.0), (0.0, 1.7, 0.0), 56), ((0.0, 1.9, 4.2), (0.0, 1.7, 0.0), 56)),
 (2, 'rang', 'phones', ((-0.9, 1.4, 3.4), (0.0, 1.7, 0.0), 58), ((-0.7, 1.4, 2.9), (0.0, 1.75, 0.0), 58)),
 (3, None, 'ad', ((0.5, 1.8, 4.5), (0.0, 1.75, 0.0), 54), ((0.35, 1.8, 3.9), (0.0, 1.75, 0.0), 52)),
 (3, 'secret', 'vault', ((0.8, 1.7, 4.0), (0.0, 1.35, 0.0), 54), ((0.5, 1.6, 3.4), (0.0, 1.35, 0.0), 52)),
 (3, 'phone', 'vault', ((-0.5, 1.6, 2.9), (0.0, 1.45, 0.0), 50), ((-0.35, 1.55, 2.5), (0.0, 1.45, 0.0), 48)),
 (4, None, 'vault', ((0.0, 1.1, 3.6), (0.0, 1.55, 0.0), 60), ((0.0, 1.1, 3.1), (0.0, 1.55, 0.0), 60)),
 (5, None, 'base', ((1.4, 1.2, 6.4), (0.0, 2.4, 0.0), 58), ((1.0, 1.1, 5.7), (0.0, 2.5, 0.0), 58)),
 (5, 'watched', 'base', ((-1.6, 0.9, 5.0), (0.1, 2.9, 0.0), 60), ((-1.3, 0.9, 4.5), (0.1, 3.0, 0.0), 60)),
 (5, 'bombers', 'base', ((0.3, 1.0, 4.6), (0.3, 4.3, -2.0), 62), ((0.3, 1.0, 4.2), (0.3, 4.5, -2.0), 60)),
 (6, None, 'ring', ((0.6, 1.6, 3.6), (0.0, 1.3, 0.0), 52), ((0.45, 1.5, 3.0), (0.0, 1.3, 0.0), 50)),
 (6, 'weeks', 'ring', ((-0.5, 1.7, 3.3), (-0.1, 1.5, -0.4), 54), ((-0.4, 1.6, 2.8), (-0.1, 1.5, -0.4), 52)),
 (7, None, 'line', ((0.0, 1.6, 5.2), (0.0, 1.35, 0.0), 54), ((0.0, 1.55, 4.6), (0.0, 1.35, 0.0), 54)),
 (7, 'normal', 'ring', ((0.1, 1.55, 2.4), (0.0, 1.15, 0.2), 48), ((0.05, 1.5, 2.0), (0.0, 1.15, 0.2), 46)),
 (8, None, 'draw', ((0.9, 1.6, 4.8), (0.0, 1.9, -0.6), 54), ((0.6, 1.6, 4.1), (0.0, 1.95, -0.6), 54)),
 (8, 'sleigh', 'draw', ((-0.3, 1.9, 3.3), (0.0, 2.25, -0.8), 54), ((-0.2, 1.9, 2.8), (0.0, 2.3, -0.8), 54)),
 (9, None, 'wipe', ((1.1, 1.6, 4.4), (0.0, 1.8, -0.5), 54), ((0.8, 1.6, 3.7), (0.0, 1.85, -0.5), 54)),
 (10, None, 'wipe', ((0.3, 1.7, 2.9), (0.1, 1.95, -0.5), 52), ((0.25, 1.7, 2.6), (0.1, 1.95, -0.5), 50)),
 (11, None, 'press', ((-0.8, 1.7, 4.6), (0.0, 1.6, 0.0), 54), ((-0.6, 1.6, 4.0), (0.0, 1.6, 0.0), 54)),
 (11, 'press', 'press', ((0.7, 1.8, 3.6), (0.0, 1.65, 0.0), 54), ((0.5, 1.7, 3.1), (0.0, 1.7, 0.0), 52)),
 (11, 'tracking', 'sky', ((0.9, 1.3, 6.0), (0.0, 3.0, 0.0), 58), ((0.6, 1.2, 5.4), (0.0, 3.1, 0.0), 58)),
 (12, None, 'volun', ((0.7, 1.7, 4.4), (0.0, 1.5, 0.0), 54), ((0.5, 1.6, 3.8), (0.0, 1.5, 0.0), 54)),
 (12, 'every', 'sky', ((-0.9, 1.2, 6.3), (0.1, 3.1, 0.0), 58), ((-0.7, 1.2, 5.7), (0.1, 3.15, 0.0), 58)),
 (13, None, 'war', ((0.0, 1.3, 5.6), (0.0, 1.7, 0.0), 57), ((0.0, 1.3, 5.2), (0.0, 1.7, 0.0), 57)),
 (13, 'chad', 'war', ((1.3, 1.3, 5.0), (0.0, 1.7, 0.0), 57), ((1.2, 1.3, 4.7), (0.0, 1.7, 0.0), 57)),
 (13, 'soyjak', 'war', ((-1.3, 1.3, 5.0), (0.0, 1.7, 0.0), 57), ((-1.2, 1.3, 4.7), (0.0, 1.7, 0.0), 57)),
 (14, None, 'war', ((-0.2, 1.4, 5.1), (0.0, 1.75, 0.0), 58), ((0.2, 1.4, 5.0), (0.0, 1.75, 0.0), 58)),
 (14, 'hoped', 'war', HERO, HERO0),
]
NAMES, SHOT_T, JWIN, C, SETOF, SOF = build_shots(SPEC)
def vis(t):
    for a, b in JWIN:
        if a <= t < b: return b
    return t
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.16, 0.16, 0.22))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), SH.get(SETOF[n], 7.0))
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def dust(out, t, base, n=60, col=(1.0, 0.85, 0.55), w=5.0, r=0.014, v=-0.2):
    for j in range(n): a = RNG[base + j]; u = (t*abs(v) + a[0]) % 1; out.append([(a[1] - .5)*w, 4.2*((1 - u) if v < 0 else u), -2 + 3*a[2], r, *col])
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
FOG = (18.0, 70.0)
T_BALL = wt(11, 'nope'); T_SL = wt(8, 'drew')
BGS = dict(war=(0.05, 0.1, 0.1), kid=(0.4, 0.2, 0.16), phones=(0.3, 0.08, 0.1), ad=(0.35, 0.28, 0.2), vault=(0.16, 0.05, 0.08), base=(0.1, 0.14, 0.32), ring=(0.2, 0.2, 0.26), line=(0.25, 0.2, 0.3), draw=(0.05, 0.1, 0.1), wipe=(0.05, 0.1, 0.1), press=(0.22, 0.2, 0.32), sky=(0.08, 0.12, 0.32), volun=(0.2, 0.3, 0.42))
SH = dict(base=9.0, sky=9.0)
BLUE = (0.2, 0.3, 0.5); GRN = (0.25, 1.0, 0.5); SNOW = (0.85, 0.9, 1.0); PINE = (0.1, 0.42, 0.22)
def build(r): kit.build(r)
def colonel(r, I, Pm, t, **kw):
    person(r, I, Pm, t, coat=BLUE, legs=(0.14, 0.2, 0.35), hat='cap', hatcol=BLUE, hair=(0.45, 0.42, 0.4), wide=1.2, **kw); I.append(it(r, 'cone', M(Pm, T(0, 1.18, 0.23), S(0.05, 0.26, 0.03)), BLACK))
    for k in range(6): I.append(it(r, 'box', M(Pm, T(0.1 + 0.06*(k % 3), 1.24 - 0.05*(k//3), 0.235), S(0.05, 0.035, 0.02)), [RED, GOLD, GREEN, WHITE, GOLD, RED][k], emis=0.3))
    for sx in (-1, 1): I.append(it(r, 'box', M(Pm, T(sx*0.27, 1.4, 0), S(0.16, 0.04, 0.16)), GOLD, spec=1.2))
def crew(r, I, Pm, t, q=0, **kw): person(r, I, Pm, t, coat=[(0.45, 0.5, 0.38), (0.5, 0.44, 0.32), (0.38, 0.46, 0.5)][q % 3], legs=(0.28, 0.3, 0.24), hair=[(0.3, 0.2, 0.1), (0.75, 0.55, 0.25), (0.12, 0.1, 0.1)][q % 3], **kw)
def phone(r, I, m, s, t, col=RED, ring=1.0, handset=True, glow=0.1):   # desk phone, base ~1 wide
    j = ring*math.sin(t*47)*0.06; Q = M(m, RZ(j), S(s)); I.append(it(r, 'cone', M(Q, T(0, 0.62, 0), RY(0.785), S(0.72, -0.62, 0.72)), col, spec=1.4, emis=glow)); I.append(it(r, 'box', M(Q, T(0, 0.05, 0), S(1.06, 0.12, 1.06)), col, spec=1.4, emis=glow))
    I.append(it(r, 'cyl', M(Q, T(0, 0.28, 0.33), RX(0.85), S(0.28, 0.06, 0.28)), CREAM, spec=1.0, emis=0.15)); I.append(it(r, 'cyl', M(Q, T(0, 0.32, 0.36), RX(0.85), S(0.1, 0.06, 0.1)), col))
    for k in range(10): a = k*0.56 + 0.3; p = wp(Q, (0.2*math.cos(a), 0.28 + 0.0*a, 0.33)); I.append(it(r, 'cyl', M(Q, T(0, 0.28, 0.33), RX(0.85), T(0.2*math.cos(a), 0.04, 0.2*math.sin(a)), S(0.035, 0.04, 0.035)), BLACK))
    if handset:
        u = ring*(0.12*abs(math.sin(t*23))); H = M(Q, T(0.04*ring*math.sin(t*31), 0.72 + u, 0), RZ(0.12*ring*math.sin(t*29))); hset(r, I, H, 1.0, col)
def hset(r, I, H, s, col=RED):
    Q = M(H, S(s)); I.append(it(r, 'rb', M(Q, S(0.5, 0.08, 0.09)), col, spec=1.4, emis=0.1)); [I.append(it(r, 'cyl', M(Q, T(sx*0.48, -0.16, 0), S(0.17, 0.17, 0.17)), col, spec=1.4, emis=0.1)) for sx in (-1, 1)]
def rings(r, I, c, t, n=3, col=(1, 0.8, 0.3), s=1.0):
    for k in range(n): u = (t*1.8 + k/n) % 1; I.append(it(r, 'ring', M(T(c[0], c[1], c[2] + 0.4*u), S((0.4 + 0.9*u)*s, (0.4 + 0.9*u)*s, 0.6*(1 - u) + .05)), col, emis=1.0, alpha=1 - u, order=2))
def bolt(r, I, c, t, n=6, rad=1.0, col=(1, 0.9, 0.3)):
    for q in range(n): a = q*6.283/n + 0.5; e = np.array([math.cos(a), math.sin(a), 0]); f = rad + 0.1*math.sin(t*25 + q); cyl(r, I, np.array(c) + e*f, np.array(c) + e*(f + 0.28), 0.045, col, emis=1.0)
ART = [((-.9, 0), (.5, 0)), ((-.9, 0), (-1.05, .18)), ((.5, 0), (.7, .15)), ((-.6, 0), (-.6, .2)), ((.2, 0), (.2, .2)), ((-.75, .2), (.4, .2)), ((-.75, .2), (-.85, .7)), ((.4, .2), (.5, .42)), ((-.85, .7), (-.5, .45)), ((-.5, .45), (.5, .42)),
       ((-.35, .5), (-.3, .95)), ((-.3, .95), (.0, .95)), ((.0, .95), (.05, .5)), ((-.3, 1.0), (.0, 1.0)), ((-.3, 1.0), (-.12, 1.35)), ((.0, 1.0), (-.12, 1.35)), ((.5, .42), (1.1, .5)),
       ((1.1, .5), (1.75, .5)), ((1.1, .5), (1.0, .1)), ((1.25, .5), (1.3, .1)), ((1.6, .5), (1.55, .1)), ((1.75, .5), (1.9, .15)), ((1.75, .5), (1.95, .9)), ((1.95, .9), (2.2, .8)), ((1.95, .9), (1.85, 1.25)), ((1.95, .9), (2.1, 1.25)), ((1.88, 1.1), (1.7, 1.2)), ((2.06, 1.1), (2.25, 1.2))]
def art(r, I, p, s, u=1.0, col=(1, 0.95, 0.5)):    # chalk line drawing of the sleigh
    n = u*len(ART); P = lambda q: np.array([p[0] + (q[0] - 0.5)*s, p[1] + q[1]*s, p[2]])
    for k, (a, b) in enumerate(ART):
        if k < n: f = min(1, n - k); A = P(a); cyl(r, I, A, A + (P(b) - A)*f + 1e-4, 0.035*s, col, emis=1.0)
    k = min(len(ART) - 1, int(n)); f = cl(n - k); return P(ART[k][0]) + (P(ART[k][1]) - P(ART[k][0]))*f
def board(r, I, t, c=(0, 2.35, -1.9), R_=1.75):
    c = np.array(c, float); box(r, I, c + np.array([0, 0, -0.12]), (2*R_ + 0.9, 2*R_ + 0.5, 0.15), (0.25, 0.28, 0.3)); box(r, I, c, (2*R_ + 0.6, 2*R_ + 0.2, 0.12), (0.02, 0.16, 0.12), emis=0.5, spec=0.5)
    for k in (0.33, 0.66, 1.0): I.append(it(r, 'ring', M(T(c[0], c[1], c[2] + 0.09), S(R_*k, R_*k, 0.5)), GRN, emis=0.7))
    for a in (0, math.pi/2): I.append(it(r, 'box', M(T(c[0], c[1], c[2] + 0.08), RZ(a), S(2*R_, 0.025, 0.02)), GRN, emis=0.6))
    for k in range(5): a = -t*2.2 + 0.09*k; I.append(it(r, 'box', M(T(c[0], c[1], c[2] + 0.1), RZ(a), T(R_/2, 0, 0), S(R_, 0.05, 0.02)), GRN, emis=1.0, alpha=1.0 - 0.19*k, order=1))
    for q in range(7): a = RNG[q + 20]; x, y = (a[0]*2 - 1)*R_*0.65, (a[1]*2 - 1)*R_*0.65; b = 0.5 + 0.5*math.sin(t*5 + q*2); sph(r, I, (c[0] + x, c[1] + y, c[2] + 0.12), 0.04 + 0.04*b, (1, 0.35, 0.2), emis=1.0)
def warwalls(r, I, t):
    room(r, I, (0.1, 0.15, 0.17), (0.14, 0.17, 0.18)); [box(r, I, (sx*2.75, 1.1, -1.6), (0.9, 2.2, 0.8), (0.3, 0.36, 0.36)) for sx in (-1, 1)]
    for q in range(24): sx = -1 if q < 12 else 1; k = q % 12; box(r, I, (sx*2.75 - 0.25 + 0.25*(k % 3), 1.2 + 0.24*(k//3), -1.18), (0.14, 0.12, 0.04), [(1, 0.6, 0.15), GRN, RED][(q*5) % 3], emis=1.0 if (int(t*6) + q*3) % 4 else 0.1)
def war(r, I, t, s):
    warwalls(r, I, t); board(r, I, t); on = 0.5 + 0.5*math.sin(t*16); [sph(r, I, (sx*2.3, 4.35, -1.6), 0.22, (1, 0.12, 0.08), emis=0.3 + 0.7*on) for sx in (-1, 1)]
    art(r, I, (0.55, 3.05, -1.74), 0.3, 1.0)
    box(r, I, (0, 0.35, 0.55), (2.7, 0.7, 1.0), (0.26, 0.3, 0.32)); box(r, I, (0, 0.72, 0.55), (2.9, 0.07, 1.1), (0.4, 0.44, 0.46))
    b = abs(math.sin(t*9)); phone(r, I, M(T(0.0, 0.76 + 0.1*b, 0.7), RY(0.12*math.sin(t*5))), 0.85, t, RED, 1.2, glow=0.3); rings(r, I, (0.0, 1.3, 1.0), t, 3, (1, 0.5, 0.2), 0.7); bolt(r, I, (0, 1.28, 0.8), t, 8, 0.95)
    P = M(T(-1.1, 0.1, -0.4), RY(0.35)); colonel(r, I, P, t, hands=[wp(P, (-0.45, 1.75 + 0.1*math.sin(t*15), 0.3)), wp(P, (0.4, 1.7 - 0.1*math.sin(t*15), 0.4))], jaw=1.3)
    P = M(T(1.15, 0.0, -0.5), RY(-0.4)); crew(r, I, P, t, 1, hands=[wp(P, (-0.12, 1.62, 0.28)), wp(P, (0.14, 1.62, 0.28))], jaw=1.1)
def tree(r, I, p, s, t):
    p = np.array(p, float); cyl(r, I, p, p + np.array([0, 0.4*s, 0]), 0.09*s, DKWOOD)
    for k in range(3): I.append(it(r, 'cone', M(T(*(p + np.array([0, (1.1 + 0.5*k)*s, 0]))), S((0.75 - 0.18*k)*s, -0.85*s, (0.75 - 0.18*k)*s)), PINE))
    for q in range(16): k = q % 3; a = q*2.4; R_ = (0.66 - 0.18*k)*s; sph(r, I, p + np.array([R_*math.cos(a), (0.36 + 0.5*k)*s, R_*math.sin(a)]), 0.07*s, [RED, GOLD, (0.3, 0.6, 1)][q % 3], emis=0.9 if (int(t*4) + q) % 3 else 0.2)
    sph(r, I, p + np.array([0, 2.15*s, 0]), 0.12*s, (1, 0.9, 0.3), emis=1.0)
def littlegirl(r, I, P, t, **kw):
    person(r, I, P, t, coat=(0.95, 0.35, 0.45), skirt=True, hair=(0.95, 0.7, 0.25), **kw); [I.append(it(r, 'sph', M(P, T(sx*0.22, 1.62, -0.04), S(0.09, 0.16, 0.09)), (0.95, 0.7, 0.25))) for sx in (-1, 1)]; [I.append(it(r, 'sph', M(P, T(sx*0.2, 1.76, -0.02), S(0.06)), RED)) for sx in (-1, 1)]
def kid(r, I, t, s):
    room(r, I, (0.62, 0.3, 0.24), (0.42, 0.25, 0.14)); tree(r, I, (-1.25, 0, -1.3), 1.35, t); box(r, I, (1.5, 2.4, -2.9), (1.3, 1.5, 0.05), (0.1, 0.16, 0.35), emis=0.4); [box(r, I, (1.5, 2.4, -2.85), q, WHITE) for q in ((0.06, 1.5, 0.05), (1.3, 0.06, 0.05))]
    box(r, I, (0.85, 0.4, 0.1), (0.8, 0.8, 0.7), WOOD); phone(r, I, M(T(0.85, 0.8, 0.1), RY(-0.4)), 0.6, t, (0.12, 0.12, 0.14), 0.0, False)
    P = M(T(-0.05, 0.35 + 0.05*abs(math.sin(t*8)), 0.15), RY(0.35), S(0.78)); box(r, I, (-0.05, 0.16, 0.12), (0.7, 0.32, 0.6), DKWOOD); h = wp(P, (0.26, 1.62, 0.1)); littlegirl(r, I, P, t, hands=[wp(P, (-0.5, 1.5 + 0.25*math.sin(t*10), 0.3)), h], jaw=0.5 + 0.6*abs(math.sin(t*12))); hset(r, I, M(T(*h), RY(0.35), RZ(1.35)), 0.3, (0.12, 0.12, 0.14))
    for q in range(8): a = q/7; A = h*(1 - a) + np.array([0.75, 1.05, 0.15])*a; sph(r, I, A + np.array([0, -0.35*math.sin(math.pi*a), 0]), 0.03, BLACK)
    for q in range(3): box(r, I, (-1.6 + 0.5*q, 0.17, -0.3 + 0.1*q), (0.36, 0.34, 0.36), [RED, (0.3, 0.6, 1), GOLD][q]); box(r, I, (-1.6 + 0.5*q, 0.17, -0.3 + 0.1*q), (0.38, 0.35, 0.07), WHITE)
def phones(r, I, t, s):
    room(r, I, (0.42, 0.1, 0.12), (0.25, 0.12, 0.12)); 
    for k in range(4): box(r, I, (0, 0.55 + 0.95*k, -1.9 + 0.0*k), (4.6, 0.08, 0.9), DKWOOD)
    for q in range(20): i, j = q % 5, q//5; x = -1.8 + 0.9*i; y = 0.6 + 0.95*j; b = abs(math.sin(t*11 + q*1.7)); phone(r, I, M(T(x, y + 0.1*b, -1.8), RY(0.2*math.sin(t*6 + q))), 0.52, t + q, RED if q % 3 else (0.95, 0.5, 0.1), 1.3, glow=0.25)
    for q, x in enumerate((-0.95, 0.0, 0.95)): P = M(T(x, 0.0, -0.1 + 0.2*(q == 1)), RY(0.3*math.sin(t*9 + q*2)), RZ(0.08*math.sin(t*13 + q))); (colonel if q == 1 else crew)(r, I, P, t, hands=[wp(P, (-0.24, 1.66, 0.1)), wp(P, (0.24, 1.66, 0.1))] if q == 1 else [wp(P, (-0.5, 1.9 + 0.2*math.sin(t*14 + q), 0.2)), wp(P, (0.24, 1.62, 0.1))], jaw=1.3)
    bolt(r, I, (0, 2.6, -0.9), t, 10, 1.9)
def miniSanta(r, I, Q):
    I.append(it(r, 'cyl', M(Q, T(0, 0.02, 0), RX(math.pi/2), S(0.36, 0.03, 0.36)), SKIN, emis=0.15)); I.append(it(r, 'sph', M(Q, T(0, -0.22, 0.02), S(0.38, 0.32, 0.06)), WHITE, emis=0.3)); I.append(it(r, 'cone', M(Q, T(0.06, 0.78, 0.02), S(0.38, -0.55, 0.06)), RED, emis=0.2)); I.append(it(r, 'box', M(Q, T(0, 0.24, 0.05), S(0.8, 0.13, 0.08)), WHITE, emis=0.3)); I.append(it(r, 'sph', M(Q, T(0.06, 0.82, 0.04), S(0.1, 0.1, 0.06)), WHITE, emis=0.3))
    [I.append(it(r, 'sph', M(Q, T(sx*0.13, 0.08, 0.06), S(0.045, 0.06, 0.03)), BLACK)) for sx in (-1, 1)]; I.append(it(r, 'sph', M(Q, T(0, -0.03, 0.09), S(0.07, 0.06, 0.05)), (0.9, 0.4, 0.3)))
def ad(r, I, t, s):
    room(r, I, (0.5, 0.4, 0.28), (0.3, 0.2, 0.12)); w = 0.04*math.sin(t*6); m = M(T(0, 1.95, -0.2), RZ(w), RX(-0.08)); I.append(it(r, 'box', M(m, S(2.2, 2.9, 0.05)), (0.93, 0.89, 0.76), emis=0.15)); I.append(it(r, 'box', M(m, T(0, 1.22, 0.03), S(1.9, 0.26, 0.03)), BLACK)); miniSanta(r, I, M(m, T(0, 0.35, 0.05), S(0.95)))
    for k in range(3): I.append(it(r, 'box', M(m, T(0, -0.35 - 0.13*k, 0.03), S(1.5 - 0.2*k, 0.055, 0.02)), (0.35, 0.33, 0.3)))
    b = 1 + 0.08*math.sin(t*14); I.append(it(r, 'box', M(m, T(0, -1.05, 0.04), S(1.75*b, 0.46*b, 0.05)), RED, emis=0.4))
    for k in range(7): I.append(it(r, 'box', M(m, T((-0.66 + 0.22*k)*b, -1.05, 0.08), S(0.13, 0.26, 0.03)), WHITE, emis=0.6) if k != 2 else it(r, 'box', M(m, T((-0.66 + 0.22*k)*b, -1.05, 0.08), S(0.16, 0.05, 0.03)), WHITE, emis=0.6))
    for sx in (-1, 1): P = M(T(sx*1.35, 0, 0.25), RY(-0.5*sx), S(0.62)); h = wp(P, (-sx*0.5, 1.6 + 0.2*math.sin(t*11 + sx), 0.3)); (littlegirl if sx < 0 else (lambda *a, **k: person(*a, coat=(0.25, 0.45, 0.75), hair=(0.4, 0.22, 0.1), **k)))(r, I, P, t, hands=[None, h] if sx < 0 else [h, None], jaw=1.0)
def vault(r, I, t, s):
    room(r, I, (0.22, 0.08, 0.1), (0.12, 0.1, 0.12)); on = 0.5 + 0.5*math.sin(t*14)
    for q in range(8): a = q*math.pi/4; box(r, I, (2.2*math.cos(a), 2.0 + 2.2*math.sin(a), -2.8), (0.6, 0.6, 0.2), (0.95, 0.75, 0.1) if q % 2 else BLACK, rot=RZ(a), emis=0.2)
    cyl(r, I, (0, 0, 0), (0, 0.85, 0), 0.62, (0.4, 0.42, 0.46), spec=1.2); cyl(r, I, (0, 0.82, 0), (0, 0.95, 0), 0.78, GOLD, spec=1.4); phone(r, I, M(T(0, 0.95, 0), RY(0.3*math.sin(t*2))), 0.85, t, RED, 1.0 if s == 4 else 0.35, glow=0.35)
    if s == 3: I.append(it(r, 'sph', M(T(0, 0.95, 0), S(0.95, 1.15, 0.95)), (0.7, 0.9, 1.0), alpha=0.16, spec=2.0, order=3))
    for sx in (-1, 1): sph(r, I, (sx*1.15, 2.75, -0.9), 0.2, (1, 0.15, 0.1), emis=0.3 + 0.7*on); [cyl(r, I, (sx*1.35, 0, 0.7 - 0.9*q), (sx*1.35, 0.95, 0.7 - 0.9*q), 0.05, GOLD, spec=1.5) for q in range(2)]; cyl(r, I, (sx*1.35, 0.8, 0.7), (sx*1.35, 0.8, -0.2), 0.05, RED)
    if s == 4: bolt(r, I, (0, 1.5, 0.2), t, 10, 1.05)
def dish(r, I, p, s, a):
    p = np.array(p, float); cyl(r, I, p, p + np.array([0, 1.1*s, 0]), 0.16*s, GREY); box(r, I, p + np.array([0, 0.2*s, 0]), (1.1*s, 0.4*s, 1.0*s), (0.5, 0.52, 0.5)); m = M(T(*(p + np.array([0, 1.5*s, 0]))), RY(a), RX(-0.35), S(s))
    I.append(it(r, 'cone', M(m, T(0, 0, -0.3), RX(math.pi/2), S(1.15, 0.5, 0.75)), (0.88, 0.9, 0.93), spec=0.8)); I.append(it(r, 'cyl', M(m, T(0, 0, -0.25), RX(math.pi/2), S(0.05, 1.0, 0.05)), GREY)); I.append(it(r, 'sph', M(m, T(0, 0, 0.75), S(0.12)), RED, emis=1.0)); I.append(it(r, 'ring', M(m, T(0, 0, 0.2), S(1.15, 0.75, 0.8)), GREY))
def plane(r, I, p, s, col=(0.3, 0.33, 0.38)):
    m = M(T(*p), RY(0.5), S(s)); I.append(it(r, 'rb', M(m, S(0.16, 0.16, 1.1)), col)); I.append(it(r, 'box', M(m, T(0, 0.02, 0.1), S(2.6, 0.05, 0.4)), col)); I.append(it(r, 'box', M(m, T(0, 0.05, -0.9), S(0.9, 0.04, 0.22)), col)); I.append(it(r, 'box', M(m, T(0, 0.25, -0.92), S(0.04, 0.5, 0.25)), col))
    for x in (-0.9, -0.45, 0.45, 0.9): I.append(it(r, 'cyl', M(m, T(x, -0.02, 0.1), RX(math.pi/2), S(0.07, 0.35, 0.07)), BLACK))
    sph(r, I, wp(m, (1.3, 0.02, 0.1)), 0.06*s*2, RED, emis=1.0)
def snowland(r, I, t):
    box(r, I, (0, -0.1, 0), (60, 0.2, 60), SNOW); [I.append(it(r, 'cone', M(T(-9 + 3*q, 2.2 + 1.5*RNG[q + 60][0], -11), S(2.8, -(2.4 + 1.5*RNG[q + 60][0]), 2.0)), mix((0.3, 0.36, 0.55), SNOW, 0.3*(q % 2)))) for q in range(7)]
    for q in range(8): x = (-1)**q*(2.3 + 0.7*(q//2)); [I.append(it(r, 'cone', M(T(x, 1.0 + 0.5*k, -2.5 - 0.6*(q % 3)), S(0.6 - 0.15*k, -0.8, 0.6 - 0.15*k)), PINE)) for k in range(3)]
def base(r, I, t, s):
    snowland(r, I, t); dish(r, I, (0.0, 0, -0.6), 1.35, 0.9*math.sin(t*1.8)); sph(r, I, (-1.75, 0.6, -0.9), 0.75, (0.92, 0.94, 0.98)); box(r, I, (1.75, 0.45, -0.8), (1.3, 0.9, 1.1), (0.45, 0.5, 0.42)); [box(r, I, (1.45 + 0.6*k, 0.5, -0.23), (0.3, 0.28, 0.04), (1, 0.8, 0.4), emis=0.9) for k in (0, 1)]
    for q in range(5): plane(r, I, (-2.4 + 1.25*q + 0.45*math.sin(t*0.8), 5.4 + 0.45*(q % 2) + 0.05*math.sin(t*4 + q), -4.5 - 0.9*(q % 2)), 0.8, (0.62, 0.66, 0.74))
    for sx in (-1, 1): a = 0.25*math.sin(t*1.3 + sx); I.append(it(r, 'cone', M(T(sx*1.2, 0.1, -1.6), RZ(a*sx), S(0.8, 8, 0.8)), (1, 0.97, 0.8), alpha=0.16, emis=1.0, order=2))
    P = M(T(0.95, 0, 1.0), RY(-0.6)); colonel(r, I, P, t, hands=[wp(P, (-0.1, 1.75, 0.3)), wp(P, (0.1, 1.75, 0.3))], lean=-0.22); [cyl(r, I, wp(P, (x, 1.72, 0.22)), wp(P, (x, 1.86, 0.5)), 0.06, BLACK) for x in (-0.07, 0.07)]
def office(r, I, t):
    room(r, I, (0.42, 0.42, 0.5), (0.3, 0.24, 0.2)); box(r, I, (0, 0.45, 0.2), (2.5, 0.9, 1.0), WOOD); box(r, I, (0, 0.93, 0.2), (2.7, 0.07, 1.1), DKWOOD)
def calendar(r, I, p, t, t0):
    p = np.array(p, float); box(r, I, p, (1.0, 1.2, 0.06), WHITE, emis=0.15); box(r, I, p + np.array([0, 0.47, 0.03]), (1.0, 0.26, 0.05), RED, emis=0.2)
    for k in range(30): i, j = k % 7, k//7; q = p + np.array([-0.39 + 0.13*i, 0.2 - 0.15*j, 0.04]); box(r, I, q, (0.09, 0.09, 0.02), (0.6, 0.62, 0.68))
    q = p + np.array([-0.39 + 0.13, 0.2 - 0.6, 0.05]); u = pop(t, t0)
    if u > .01: I.append(it(r, 'ring', M(T(*q), S(0.14*u, 0.14*u, 0.4)), RED, emis=0.8)); box(r, I, q, (0.1, 0.1, 0.03), RED, emis=0.6)
def ring(r, I, t, s):
    office(r, I, t); calendar(r, I, (-0.75, 2.45, -2.8), t, wt(6, 'weeks') - 0.05); n = s == 7; phone(r, I, M(T(0.0 if not n else 0.0, 0.97 + 0.05*abs(math.sin(t*12)), 0.3), RY(0.15)), 0.62, t, (0.13, 0.13, 0.15), 1.0 if s == 6 else 0.4, glow=0.0)
    if s == 6: rings(r, I, (0.0, 1.35, 0.5), t, 3, (1, 0.85, 0.35), 0.5)
    P = M(T(0.1 if not n else -0.1, 0.4 if not n else 0.2, -0.85)); colonel(r, I, P, t, hands=[wp(P, (-0.4, 1.0, 0.5)), wp(P, (0.5, 1.3 + 0.1*math.sin(t*9), 0.4))], lean=0.15, jaw=0.4)
    for q in range(4): box(r, I, (-0.85, 0.98 + 0.03*q, 0.25), (0.5, 0.025, 0.65), CREAM, rot=RY(0.1*q)); 
    cyl(r, I, (0.8, 0.97, 0.3), (0.8, 1.2, 0.3), 0.11, WHITE, spec=1.0)
def line(r, I, t, s):
    room(r, I, (0.4, 0.3, 0.48), (0.26, 0.2, 0.24)); box(r, I, (0, 3.5, -2.97), (0.1, 7, 0.1), GOLD, emis=0.3); box(r, I, (-2.6, 3.5, -2.95), (5.1, 7, 0.05), (0.62, 0.3, 0.24)); tree(r, I, (-1.6, 0, -1.7), 1.0, t)
    P = M(T(-0.85, 0.3, 0), RY(0.5), S(0.8)); box(r, I, (-0.85, 0.14, 0), (0.7, 0.3, 0.6), DKWOOD); h = wp(P, (0.26, 1.62, 0.1)); littlegirl(r, I, P, t, hands=[wp(P, (-0.4, 1.2, 0.3)), h], jaw=0.4 + 0.6*abs(math.sin(t*12))); hset(r, I, M(T(*h), RZ(1.4)), 0.28, BLACK)
    Q = M(T(0.85, 0, -0.05), RY(-0.45)); g_ = wp(Q, (-0.24, 1.64, 0.1)); colonel(r, I, Q, t, hands=[g_, wp(Q, (0.5, 1.3 + 0.1*math.sin(t*6), 0.35))], jaw=0.3); hset(r, I, M(T(*g_), RZ(1.75)), 0.28, BLACK); a = h + np.array([0.08, -0.1, 0]); b = g_ + np.array([-0.05, -0.12, 0])
    for k in range(26): u = k/25; p = a*(1 - u) + b*u + np.array([0, -0.5*math.sin(math.pi*u) + 0.05*math.sin(u*60 + t*20), 0.1]); sph(r, I, p, 0.035, (1, 0.85, 0.3), emis=0.8 if (k - int(t*25)) % 6 < 2 else 0.1)
def draw(r, I, t, s):
    warwalls(r, I, t); board(r, I, t); u = cl((t - T_SL + 0.1)/1.35); tip = art(r, I, (-0.1, 2.05, -1.72), 0.72, u)
    P = M(T(-0.95, 0.1, -0.95), RY(2.6)); h = wp(P, (0.4, 1.5, 0.4)) if u >= 1 else np.array([tip[0], max(1.2, tip[1]), -1.6]); box(r, I, (-0.35, 0.2, -1.0), (1.9, 0.4, 0.5), DKWOOD); P = M(T(float(np.clip(h[0] - 0.35, -1.2, 0.7)), 0.4, -1.05), RY(2.9)); person(r, I, P, t, coat=(0.5, 0.44, 0.32), legs=(0.28, 0.3, 0.24), hair=(0.75, 0.55, 0.25), hands=[h, None]); cyl(r, I, h, h + np.array([0.02, 0.14, 0]), 0.03, WHITE, emis=0.6)
    for q, x in enumerate((-1.35, 1.25)): P = M(T(x, 0, 0.1), RY(2.6 if x > 0 else -2.7), RZ(0.07*math.sin(t*10 + q))); crew(r, I, P, t, q*2, cheer=q == 1, hands=None if q else [wp(P, (-0.1, 1.5, 0.25)), wp(P, (0.5, 1.5, 0.5))])
def wipe(r, I, t, s):
    warwalls(r, I, t); board(r, I, t); art(r, I, (-0.25, 2.05, -1.72), 0.72); fr = 1.0 if s == 10 else cl((t - st(9))/1.1); x = 1.35 - 0.6*ease(fr); P = M(T(x, 0.1, -0.75), RY(-2.2)); w = 0 if s == 10 else math.sin(t*9)*0.05
    h = np.array([x - 0.35, 2.05 + w, -1.15]); colonel(r, I, M(T(x, 0.1, -0.55), RY(-1.1)), t, hands=[h, None], jaw=0.3); box(r, I, h + np.array([-0.1, 0.03, 0]), (0.34, 0.26, 0.2), (1, 0.85, 0.25), emis=0.2); [sph(r, I, h + np.array([-0.15 + 0.08*q, -0.15 - 0.12*((t*1.5 + q*0.3) % 1), 0.08]), 0.025, (0.5, 0.8, 1), emis=0.5) for q in range(4)]
    P = M(T(-1.15, 0, -0.1), RY(0.5)); crew(r, I, P, t, 1, hands=[wp(P, (-0.12, 1.55, 0.25)), wp(P, (0.12, 1.55, 0.25))], jaw=1.2)
def press(r, I, t, s):
    room(r, I, (0.3, 0.28, 0.46), (0.28, 0.2, 0.16)); [box(r, I, (-3 + 0.75*q, 3, -2.8), (0.4, 6, 0.1), (0.2, 0.2, 0.36)) for q in range(9)]; box(r, I, (0, 2.95, -2.6), (2.6, 1.7, 0.1), (0.02, 0.16, 0.12), emis=0.5); art(r, I, (0.0, 2.5, -2.5), 0.75)
    box(r, I, (0, 0.55, 0.1), (1.3, 1.1, 0.6), WOOD); box(r, I, (0, 1.12, 0.1), (1.45, 0.07, 0.7), DKWOOD); P = M(T(0, 0.22, -0.45)); colonel(r, I, P, t, hands=[wp(P, (-0.6, 1.35 + 0.15*math.sin(t*9), 0.5)), wp(P, (0.5, 1.95 + 0.12*math.sin(t*11), 0.2))], jaw=0.5 + 0.7*abs(math.sin(t*12)))
    for x in (-0.35, -0.12, 0.12, 0.35): cyl(r, I, (x, 1.15, 0.25), (x*0.8, 1.42, 0.12), 0.02, GREY); sph(r, I, (x*0.8, 1.46, 0.1), 0.07, GREY, spec=1.6)
    for q in range(4): x = (-1.35, -0.72, 0.72, 1.35)[q]; P = M(T(x, -0.6, 1.15 + 0.2*(q % 2)), RY(math.pi - 0.25*x)); fl = (int(t*7) + q*2) % 5 == 0; h = wp(P, (0.0, 1.95, 0.2)); person(r, I, P, t, coat=[(0.45, 0.35, 0.25), (0.35, 0.35, 0.4)][q % 2], hat='bowler', hatcol=(0.3, 0.22, 0.15), hands=[h, h + np.array([0.05, 0, 0])]); box(r, I, h + np.array([0, 0.12, 0]), (0.28, 0.2, 0.14), BLACK); sph(r, I, h + np.array([0.18, 0.3, -0.05]), 0.28 if fl else 0.1, (1, 1, 0.9), emis=1.0 if fl else 0.3)
def deer(r, I, m, t, q=0, nose=False):
    B = (0.55, 0.33, 0.16); I.append(it(r, 'rb', M(m, T(0, 0.55, 0), S(0.42, 0.17, 0.16)), B)); cyl(r, I, wp(m, (0.33, 0.62, 0)), wp(m, (0.52, 0.98, 0)), 0.08*0.75, B); I.append(it(r, 'rb', M(m, T(0.62, 1.02, 0), S(0.17, 0.1, 0.1)), B)); I.append(it(r, 'sph', M(m, T(0.8, 1.0, 0), S(0.07 if nose else 0.04)), RED if nose else BLACK, emis=1.0 if nose else 0))
    for k, (x, z) in enumerate(((0.28, 0.08), (0.28, -0.08), (-0.3, 0.08), (-0.3, -0.08))): a = 0.5*math.sin(t*9 + q + k*1.6); cyl(r, I, wp(m, (x, 0.45, z)), wp(m, (x + 0.45*a, 0.02, z)), 0.035, B)
    for sz in (-1, 1): cyl(r, I, wp(m, (0.55, 1.1, sz*0.05)), wp(m, (0.45, 1.45, sz*0.2)), 0.022, CREAM); cyl(r, I, wp(m, (0.49, 1.28, sz*0.13)), wp(m, (0.65, 1.42, sz*0.2)), 0.018, CREAM)
def sleigh(r, I, p, s, t):
    m = M(T(*p), RY(-0.25), RZ(0.12 + 0.05*math.sin(t*3)), S(s)); I.append(it(r, 'box', M(m, T(-0.95, 0.45, 0), S(1.2, 0.35, 0.75)), RED, spec=1.2, emis=0.1)); I.append(it(r, 'box', M(m, T(-1.5, 0.8, 0), RZ(0.2), S(0.14, 0.75, 0.75)), RED, spec=1.2, emis=0.1)); I.append(it(r, 'box', M(m, T(-0.95, 0.65, 0), S(1.25, 0.06, 0.8)), GOLD, spec=1.5))
    for sz in (-1, 1): cyl(r, I, wp(m, (-1.6, 0.1, sz*0.35)), wp(m, (-0.2, 0.1, sz*0.35)), 0.04*s, GOLD, spec=1.5); cyl(r, I, wp(m, (-0.2, 0.1, sz*0.35)), wp(m, (0.0, 0.35, sz*0.35)), 0.04*s, GOLD); [cyl(r, I, wp(m, (x, 0.1, sz*0.33)), wp(m, (x, 0.4, sz*0.33)), 0.03*s, GOLD) for x in (-1.3, -0.6)]
    P = M(m, T(-0.75, -0.1, 0), RY(math.pi/2 - 0.5), S(0.8)); santa(r, I, P, t, hands=[wp(P, (-0.4, 1.2, 0.5)), wp(P, (0.5, 1.95 + 0.15*math.sin(t*9), 0.2))], jaw=0.8); sph(r, I, wp(m, (-1.3, 0.95, 0.05)), 0.4*s, (0.5, 0.32, 0.15))
    for q in range(2): deer(r, I, M(m, T(0.55 + 1.15*q, 0.05 + 0.06*math.sin(t*9 + q*2), 0.0)), t, q, q == 1)
    for sz in (-1, 1): cyl(r, I, wp(m, (-0.2, 0.6, sz*0.15)), wp(m, (1.7, 0.65, sz*0.17)), 0.012*s, DKWOOD)
def sky(r, I, t, s):
    snowland(r, I, t); dish(r, I, (-1.5, 0, -0.9), 0.95, 0.6 + 0.3*math.sin(t*2)); dish(r, I, (1.7, 0, -1.4), 0.8, -0.6 + 0.3*math.sin(t*2.4)); sph(r, I, (2.1, 6.6, -11), 1.3, (1, 0.97, 0.85), emis=1.0, noshadow=True); c = (-0.25 + 0.25*math.sin(t*1.5), 3.35 + 0.15*math.sin(t*2.6), -0.6); sleigh(r, I, c, 0.95, t)
    for k in range(3): u = (t*0.9 + k/3) % 1; I.append(it(r, 'ring', M(T(c[0], c[1] + 0.6, c[2] - 0.5), S(1.0 + 1.5*u, 1.0 + 1.5*u, 0.6)), GRN, emis=1.0, alpha=1 - u, order=2))
    for k in range(2): x = -1.5 if k == 0 else 1.7; u = (t*1.4 + k*0.5) % 1; a = np.array([x, 1.6, -0.8]); b = np.array(c); sph(r, I, a*(1 - u) + b*u, 0.09, GRN, emis=1.0)
def volun(r, I, t, s):
    room(r, I, (0.3, 0.44, 0.58), (0.28, 0.28, 0.34)); box(r, I, (0, 2.9, -2.8), (3.2, 1.7, 0.1), (0.05, 0.12, 0.3), emis=0.5); sph(r, I, (-0.9, 2.9, -2.7), (0.6, 0.6, 0.12), (0.2, 0.5, 0.9), emis=0.4); [sph(r, I, (-1.05 + 0.3*k, 2.75 + 0.2*k, -2.6), (0.2, 0.15, 0.04), GREEN, emis=0.3) for k in range(2)]; u = (t*0.5) % 1; sph(r, I, (-0.3 + 1.6*u, 2.8 + 0.4*math.sin(3*u), -2.65), 0.07, RED, emis=1.0); art(r, I, (0.65, 2.75, -2.7), 0.34, 1.0)
    box(r, I, (0, 0.45, 0.25), (3.4, 0.9, 0.7), (0.5, 0.52, 0.58))
    for q, x in enumerate((-0.95, 0.0, 0.95)):
        P = M(T(x, 0.08, -0.5)); h = wp(P, (0.2, 1.64, 0.1)); person(r, I, P, t, coat=[(0.2, 0.45, 0.35), (0.85, 0.2, 0.2), (0.25, 0.35, 0.65)][q], hat='santa', hatcol=RED, hands=[wp(P, (-0.45, 1.25 + 0.25*abs(math.sin(t*9 + q)), 0.4)), h], jaw=0.4 + 0.5*abs(math.sin(t*10 + q*2))); hset(r, I, M(T(*h), RZ(1.4)), 0.26, BLACK); box(r, I, (x, 1.12, 0.35), (0.55, 0.4, 0.05), BLACK); box(r, I, (x, 1.12, 0.32), (0.5, 0.34, 0.03), (0.4, 0.8, 1), emis=0.8)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('base', 'sky'):
        for j in range(200): a = RNG[3000 + j]; u = (t*0.22 + a[0]) % 1; out.append([(a[1] - .5)*9 + 0.4*math.sin(t + j), 7*(1 - u), -4 + 7.5*a[2], 0.02, 1.0, 1.0, 1.0])
    if s_ == 'sky':
        for j in range(120): a = RNG[3300 + j]; u = (t*1.1 + a[0]) % 1; out.append([-1.8 - 2.2*u, 3.5 - 0.5*u + (a[1] - .5)*(0.3 + u), -0.6 + (a[2] - .5)*0.6, 0.045*(1 - u) + .002, 1.0, 0.8, 0.3])
    if s_ in ('war', 'draw', 'wipe', 'kid', 'press', 'volun', 'vault'): dust(out, t, 3500, 50)
    if s_ == 'war':
        for j in range(70): a = RNG[3600 + j]; u = (t*(1.4 + a[4]) + a[0]) % 1; th = a[1]*3.14; out.append([1.5*u*math.cos(th), 1.4 + 1.5*u*math.sin(th) - 0.8*u*u, 0.9, 0.035*(1 - u) + .002, 1.0, 0.6, 0.2])
    if s_ == 'draw':
        for j in range(40): a = RNG[3700 + j]; u = (t*2 + a[0]) % 1; out.append([-1.2 + 2.6*cl((t - T_SL)/1.35) + (a[1] - .5)*0.3, 2.1 - 0.6*u, -1.5, 0.02*(1 - u) + .002, 1, 1, 0.8])
    burst(out, t, T_BALL, (0, 2.0, 0.2), 3800)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(board=np.array([0.2, 2.6, -1.7]), dphone=np.array([0.0, 1.25, 0.4]), sleigh=np.array([0.2, 2.5, -1.7]))
IMPACTS = [(0.05, 1.0), (wt(1, 'war'), 1.0), (wt(1, 'santa'), 0.8), (wt(2, 'rang'), 1.0), (wt(3, 'ad'), 0.7), (wt(3, 'secret'), 1.0), (wt(4, 0), 0.9), (wt(4, 'fake'), 1.0), (wt(5, 'watched'), 0.6), (wt(5, 'bombers'), 1.0), (wt(6, 'one'), 0.8), (wt(6, 'weeks'), 1.0), (wt(7, 0), 0.8), (wt(7, 'normal'), 0.9), (wt(8, 'sleigh'), 0.8), (wt(10, 0), 1.0), (T_BALL, 1.0), (wt(11, 'press'), 0.8), (wt(11, 'tracking'), 1.0), (wt(12, 'every'), 0.9)]
GLITCH = [wt(1, 'war'), wt(4, 0), wt(6, 'weeks'), T_BALL, wt(11, 'tracking')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
