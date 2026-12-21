"""Wild West gun bans (history myth, brand TLTY 2i). Sets: town, door, novel, law, corral, sweat, nope, calm. Cowboys/lawmen are generic figures, no likeness."""
import kit
from kit import *
HERO0 = ((0.3, 1.25, 5.4), (0.0, 1.3, 0.0), 58)
HERO = ((-0.3, 1.2, 5.8), (0.0, 1.3, 0.0), 58)
SPEC = [
 (0, None, 'town', HERO0, HERO),
 (0, 'wild', 'town', ((-1.2, 1.0, 4.2), (0.0, 1.6, 0.0), 56), ((-1.0, 1.0, 3.8), (0.0, 1.6, 0.0), 56)),
 (1, None, 'door', ((0.7, 1.7, 4.8), (0.0, 1.3, 0.0), 54), ((0.4, 1.6, 4.2), (0.0, 1.3, 0.0), 54)),
 (1, 'door', 'door', ((-0.8, 1.2, 3.8), (0.3, 1.1, 0.0), 56), ((-0.6, 1.2, 3.4), (0.3, 1.1, 0.0), 56)),
 (2, None, 'novel', ((0.6, 1.6, 5.4), (0.0, 1.8, 0.0), 56), ((0.4, 1.6, 4.9), (0.0, 1.8, 0.0), 56)),
 (2, 'daily', 'novel', ((-0.5, 1.9, 3.6), (0.0, 2.3, -1.5), 56), ((-0.3, 1.9, 3.2), (0.0, 2.3, -1.5), 56)),
 (3, None, 'tomb', ((-0.7, 1.6, 4.8), (0.0, 1.3, 0.0), 54), ((-0.4, 1.6, 4.2), (0.0, 1.3, 0.0), 54)),
 (3, 'handed', 'tomb', ((0.8, 1.3, 3.6), (0.2, 1.1, 0.0), 56), ((0.6, 1.3, 3.2), (0.2, 1.1, 0.0), 56)),
 (4, None, 'law', ((0.7, 1.2, 6.0), (0.0, 1.9, 0.0), 56), ((0.4, 1.2, 5.4), (0.0, 1.9, 0.0), 56)),
 (4, 'no', 'law', ((-0.6, 2.0, 4.2), (0.0, 2.2, 0.0), 54), ((-0.4, 2.0, 3.7), (0.0, 2.2, 0.0), 54)),
 (5, None, 'corral', ((0.0, 1.8, 6.4), (0.0, 1.1, 0.0), 56), ((0.0, 1.6, 5.8), (0.0, 1.1, 0.0), 56)),
 (5, 'gunfight', 'corral', ((2.4, 1.2, 3.6), (0.0, 1.2, 0.0), 54), ((2.1, 1.2, 3.2), (0.0, 1.2, 0.0), 54)),
 (6, None, 'sweat', ((0.1, 1.55, 3.3), (0.0, 1.55, 0.0), 56), ((0.1, 1.55, 3.0), (0.0, 1.55, 0.0), 54)),
 (7, None, 'nope', ((0.0, 1.6, 5.6), (0.0, 1.5, 0.0), 54), ((0.0, 1.6, 5.1), (0.0, 1.5, 0.0), 54)),
 (7, 'enforcing', 'nope', ((-1.1, 1.4, 4.2), (-0.3, 1.5, 0.0), 56), ((-0.9, 1.4, 3.8), (-0.3, 1.5, 0.0), 56)),
 (8, None, 'calm', ((0.6, 1.5, 5.8), (0.0, 1.3, 0.0), 56), ((0.4, 1.5, 5.3), (0.0, 1.3, 0.0), 56)),
 (8, 'killings', 'calm', ((-0.7, 0.9, 4.2), (0.0, 0.9, 0.0), 56), ((-0.5, 0.9, 3.8), (0.0, 0.9, 0.0), 56)),
 (9, None, 'town', ((0.0, 1.5, 6.0), (0.0, 1.5, 0.0), 56), ((0.0, 1.5, 5.6), (0.0, 1.5, 0.0), 56)),
 (9, 'chad', 'town', ((1.2, 1.5, 5.6), (0.0, 1.5, 0.0), 56), ((1.1, 1.5, 5.3), (0.0, 1.5, 0.0), 56)),
 (9, 'soyjak', 'town', ((-1.2, 1.5, 5.6), (0.0, 1.5, 0.0), 56), ((-1.1, 1.5, 5.3), (0.0, 1.5, 0.0), 56)),
 (10, None, 'town', ((0.0, 1.5, 6.2), (0.0, 1.35, 0.0), 56), HERO),
 (10, 'hoped', 'town', HERO, HERO0),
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
SAND = (0.78, 0.6, 0.36); BROWN = (0.36, 0.22, 0.1); LEATHER = (0.55, 0.33, 0.16); METAL = (0.42, 0.44, 0.48); SKY = (0.95, 0.62, 0.32); BADGE = (1.0, 0.8, 0.2)
BGS = dict(town=SKY, law=SKY, corral=(0.98, 0.7, 0.4), calm=(0.55, 0.75, 0.95), novel=(0.12, 0.08, 0.16), sweat=(0.5, 0.12, 0.1))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.14, 0.12))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (30.0, 120.0)
T_BALL = wt(7, 'nope'); T_SIGN = wt(4, 'no'); T_HAND = wt(3, 'handed')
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
def build(r): kit.build(r)
# ---------- props ----------
def gun(r, I, m, col=METAL):      # simple toy-like revolver shape (no detail)
    I.append(it(r, 'box', M(m, T(0.18, 0.0, 0), S(0.42, 0.07, 0.07)), col, spec=1.4)); I.append(it(r, 'cyl', M(m, T(0.0, 0.0, 0), RZ(math.pi/2), S(0.09, 0.14, 0.09)), col, spec=1.4))
    I.append(it(r, 'box', M(m, T(-0.12, -0.13, 0), RZ(-0.35), S(0.1, 0.26, 0.08)), BROWN, spec=0.6))
def hat(r, I, Pm, col=BROWN):
    I.append(it(r, 'cyl', M(Pm, T(0, 1.79, 0), S(0.34, 0.025, 0.34)), col, spec=0.4)); I.append(it(r, 'cyl', M(Pm, T(0, 1.83, 0), S(0.17, 0.16, 0.17)), col, spec=0.4))
    for sx in (-1, 1): I.append(it(r, 'box', M(Pm, T(sx*0.27, 1.82, 0), RZ(-sx*0.5), S(0.13, 0.025, 0.5)), col))
def cowboy(r, I, P, t, coat=LEATHER, holster=True, legs=(0.2, 0.25, 0.42), **kw):
    person(r, I, P, t, coat=coat, legs=legs, hair=BROWN, **kw); hat(r, I, M(P, RX(-0.25*kw.get('jaw', 0.0) - kw.get('lean', 0.0))))
    I.append(it(r, 'box', M(P, T(0, 0.86, 0), S(0.5, 0.07, 0.34)), BROWN))
    I.append(it(r, 'cone', M(P, T(0, 1.36, 0.19), RX(0.1), RZ(math.pi), S(0.1, 0.14, 0.04)), RED))
    if holster: I.append(it(r, 'box', M(P, T(0.27, 0.72, 0.03), S(0.09, 0.26, 0.12)), BROWN)); I.append(it(r, 'box', M(P, T(0.27, 0.9, 0.03), RZ(-0.3), S(0.07, 0.14, 0.07)), DKWOOD))
def lawman(r, I, P, t, **kw):
    person(r, I, P, t, coat=(0.16, 0.16, 0.2), legs=(0.2, 0.2, 0.25), hair=(0.15, 0.1, 0.06), beard=None, **kw); hat(r, I, M(P, RX(-0.25*kw.get('jaw', 0.0) - kw.get('lean', 0.0))), BLACK)
    Q = M(P, RX(-0.25*kw.get('jaw', 0.0) - kw.get('lean', 0.0)))
    for q in range(5): a = q*1.2566; I.append(it(r, 'cone', M(Q, T(-0.12, 1.25, 0.2), RZ(a), T(0, 0.06, 0), S(0.035, 0.07, 0.015)), BADGE, emis=0.5, spec=1.6))
    I.append(it(r, 'sph', M(Q, T(-0.12, 1.25, 0.2), S(0.04, 0.04, 0.015)), BADGE, emis=0.5))
def building(r, I, x, z, w, h, col, rot=0.0):
    m = M(T(x, 0, z), RY(rot)); I.append(it(r, 'box', M(m, T(0, h/2, 0), S(w, h, 1.6)), col, spec=0.3)); I.append(it(r, 'box', M(m, T(0, h + 0.4, 0.75), S(w, 0.8, 0.1)), mix(col, WHITE, 0.2)))
    I.append(it(r, 'box', M(m, T(0, 1.5, 1.2), S(w, 0.08, 0.9)), DKWOOD)); [I.append(it(r, 'box', M(m, T(sx*(w/2 - 0.1), 0.75, 1.6), S(0.08, 1.5, 0.08)), DKWOOD)) for sx in (-1, 1)]
    I.append(it(r, 'box', M(m, T(0, 0.6, 0.81), S(0.6, 1.2, 0.04)), DKWOOD)); [I.append(it(r, 'box', M(m, T(sx*w*0.3, 1.0, 0.81), S(0.5, 0.5, 0.04)), (0.95, 0.8, 0.4), emis=0.4)) for sx in (-1, 1)]
def street(r, I, t):
    box(r, I, (0, -0.05, 0), (30, 0.1, 30), SAND, spec=0.15); sph(r, I, (2.5, 5.0, -14), 1.6, (1, 0.85, 0.4), emis=1.0)
    for k, (x, z, w, h, c, ro) in enumerate(((-3.2, -2.0, 2.2, 2.8, (0.62, 0.38, 0.22), 0.5), (3.2, -2.0, 2.2, 3.2, (0.5, 0.45, 0.35), -0.5), (-3.6, -5.5, 2.6, 3.4, (0.7, 0.5, 0.3), 0.35), (3.7, -5.5, 2.4, 2.6, (0.58, 0.28, 0.2), -0.35), (0, -9, 3.0, 3.0, (0.6, 0.42, 0.25), 0))):
        building(r, I, x, z, w, h, c, ro)
    for q in range(3):   # mesas far away
        box(r, I, (-8 + 8*q, 1.2, -22), (5, 2.4 + q*0.5, 2), (0.75, 0.38, 0.22))
    u = (t*0.35) % 1; c = (-3 + 6*u, 0.3, 1.0); m = M(T(*c), RZ(-t*5))
    for q in range(6): I.append(it(r, 'ring', M(m, RY(q*0.52), S(0.3)), (0.55, 0.4, 0.2)))
def town(r, I, t, s):
    street(r, I, t)
    for k, sx in enumerate((-1, 1)):
        tw = 0.05*math.sin(t*13 + k*2); P = M(T(sx*0.95, 0, 0.1), RY(sx*-math.pi/2 + 0.0), RX(0.05))
        cowboy(r, I, P, t, coat=LEATHER if sx < 0 else (0.25, 0.25, 0.3), hands=[wp(P, (-0.45, 1.0, 0.1)), wp(P, (0.38, 0.95 + tw, 0.12))], jaw=0.2, wide=1.1)
def counter(r, I, wall, pile_n):
    room(r, I, wall, (0.4, 0.26, 0.14)); [box(r, I, (-3 + 0.75*q, 0.005, 0), (0.03, 0.02, 10), (0.28, 0.17, 0.09)) for q in range(9)]
    box(r, I, (0, 2.3, -2.8), (3.6, 1.8, 0.1), DKWOOD)   # gun rack board
    for q in range(12): gun(r, I, M(T(-1.3 + 0.52*(q % 6), 2.8 - 0.55*(q//6)*1.6, -2.7), RZ(0.15), S(0.9)))
    box(r, I, (0, 0.55, 0.0), (2.8, 1.1, 0.7), WOOD, spec=0.6); box(r, I, (0, 1.12, 0.0), (3.0, 0.08, 0.85), DKWOOD, spec=0.8)
    for q in range(pile_n): a = RNG[700 + q]; gun(r, I, M(T(0.55 + (a[0] - .5)*0.9, 1.2 + 0.05*(q % 4), (a[1] - .5)*0.5), RY(a[2]*3), RX(1.57), S(0.85)))
def door(r, I, t, s, wall=(0.45, 0.25, 0.15)):
    t_in = wt(1, 'door'); n = 3 + int(max(0, t - t_in)*6) if s == 1 else 4 + int(max(0, t - T_HAND)*6); counter(r, I, wall, min(n, 14))
    L_ = M(T(-0.55, 0, -0.75), RY(0.5)); lawman(r, I, L_, t, hands=[wp(L_, (-0.42, 1.2, 0.35)), wp(L_, (0.3, 1.22, 0.6))])
    u = cl(((t - (t_in if s == 1 else T_HAND)) % 1.4)/0.6); P = M(T(1.25, 0, 0.15), RY(-math.pi/2 - 0.3)); cowboy(r, I, P, t, holster=False, hands=[wp(P, (0.42, 0.92, 0.18)), wp(P, (-0.12, 1.25 + 0.1*u, 0.45 + 0.15*u))], jaw=0.5)
    gun(r, I, M(T(*wp(P, (-0.12, 1.3 + 0.1*u, 0.5 + 0.15*u))), RY(math.pi/2 + 0.3), S(0.9)))
def tomb(r, I, t, s): door(r, I, t, s, (0.25, 0.35, 0.45))
def novel(r, I, t, s):
    room(r, I, (0.1, 0.08, 0.12), (0.15, 0.1, 0.1)); box(r, I, (0, 2.3, -2.85), (4.6, 2.8, 0.05), (0.95, 0.9, 0.8), emis=0.55)
    for sx in (-1, 1):   # duel silhouettes on the screen
        P = M(T(sx*1.2, 1.0, -2.78), RY(-sx*math.pi/2), S(0.75)); cowboy(r, I, P, t, coat=BLACK, legs=BLACK, holster=False, hands=[wp(P, (0.0, 1.35, 0.6 + 0.08*math.sin(t*9))), wp(P, (-0.42, 0.9, 0))])
    I.append(it(r, 'cone', M(T(0, 2.3, 3.5), RX(-math.pi/2 - 0.05), S(2.1, 6.4, 1.3)), (1, 0.95, 0.75), emis=0.8, alpha=0.12, order=1))
    cols = [RED, GOLD, (0.2, 0.5, 0.85), GREEN, ORANGE, (0.6, 0.2, 0.6)]
    for q in range(14):
        a = RNG[760 + q]; u = (t*0.6 + a[0]) % 1; p = ((a[1] - .5)*3.6, 0.2 + 3.6*u, 0.4 + 1.2*a[2]); m = M(T(*p), RY(t*2 + q), RX(t*1.5 + q*0.7), S(0.55))
        I.append(it(r, 'box', M(m, S(0.7, 1.0, 0.06)), cols[q % 6], spec=0.8)); gun(r, I, M(m, T(0, 0.05, 0.05), S(0.6)), (0.1, 0.1, 0.1))
def sign(r, I, m, t, u=1.0):
    cyl(r, I, wp(m, (0, -2.2, 0)), wp(m, (0, 0.0, 0)), 0.08, DKWOOD); I.append(it(r, 'box', M(m, T(0, 0.45, 0), S(2.0, 1.4, 0.1)), (0.75, 0.55, 0.3), spec=0.4))
    gun(r, I, M(m, T(0, 0.45, 0.08), S(1.6)), (0.15, 0.15, 0.18))
    if u > 0.01:
        I.append(it(r, 'ring', M(m, T(0, 0.45, 0.12), S(0.58*u, 0.58*u, 1.0)), RED, emis=0.5)); I.append(it(r, 'box', M(m, T(0, 0.45, 0.13), RZ(0.785), S(1.15*u, 0.08, 0.05)), RED, emis=0.5))
def law(r, I, t, s):
    street(r, I, t); u = pop(t, vis(T_SIGN) - 0.05, 0.3); drop = 2.5*(1 - cl((t - st(4))/0.25)); sign(r, I, M(T(0, 2.25 + drop, 0.3), RZ(0.05*math.sin(t*3))), t, u)
    for sx in (-1, 1): P = M(T(sx*1.4, 0, 0.5), RY(-sx*0.5)); cowboy(r, I, P, t, coat=(0.3, 0.4, 0.5) if sx < 0 else LEATHER, jaw=1.2 if t > T_SIGN else 0.2)
def fence(r, I):
    for q in range(9): x = -4 + q; cyl(r, I, (x, 0, -1.8), (x, 1.2, -1.8), 0.07, WOOD)
    for y in (0.5, 1.0): box(r, I, (0, y, -1.8), (8.5, 0.1, 0.08), WOOD)
def corral(r, I, t, s):
    street(r, I, t); fence(r, I)
    for sx in (-1, 1):
        for q in range(3): P = M(T(sx*(1.3 + 0.5*q), 0, -0.4 + 0.6*q), RY(-sx*math.pi/2)); (lawman if sx < 0 else cowboy)(r, I, P, t, jaw=0.3, seed=q, hands=[wp(P, (-0.42, 0.95, 0.15)), wp(P, (0.42, 0.95 + 0.04*math.sin(t*8 + q), 0.15))])
def sweat(r, I, t, s):
    room(r, I, (0.55, 0.12, 0.1), (0.28, 0.1, 0.08)); j = 0.02*math.sin(t*45); P = M(T(j, 0.1, 0)); cowboy(r, I, P, t, hands=[wp(P, (-0.3, 1.72, 0.1)), wp(P, (0.3, 1.72, 0.1))], jaw=1.5, wide=1.2)
    for q in range(8): a = RNG[660 + q]; u = (t*1.6 + a[0]) % 1; sx = 1 if q % 2 else -1; sph(r, I, wp(P, (sx*(0.2 + 0.5*u), 1.8 + 0.3*math.sin(math.pi*u) - 0.4*u*a[1], 0.15)), 0.05*(1 - 0.5*u), (0.5, 0.8, 1), emis=0.7)
    for q in range(6): a = -1.0 + 0.4*q; c = np.array([1.2*math.sin(a), 1.6 + 1.1*math.cos(a), -0.5]); gun(r, I, M(T(*c), RZ(-a + 0.3*math.sin(t*6 + q)), S(0.9)), (0.9, 0.85, 0.8))
def nope(r, I, t, s):
    street(r, I, t); sign(r, I, M(T(-1.5, 2.25, -0.8), RY(0.35)), t, 1.0)
    L_ = M(T(-0.5, 0, 0.2), RY(0.5)); lawman(r, I, L_, t, hands=[wp(L_, (-0.9, 2.0, 0.2)), wp(L_, (0.55 + 0.05*math.sin(t*7), 1.3, 0.45))], jaw=0.6)
    P = M(T(0.85, 0, 0.3), RY(-0.6)); u = cl((t - wt(7, 'enforcing'))/0.4); cowboy(r, I, P, t, holster=u < 0.5, hands=[wp(P, (-0.45, 0.95 + 1.0*u, 0.3)), wp(P, (0.45, 0.95 + 1.0*u, 0.3))], jaw=0.8)
    if u > 0.5: gun(r, I, M(T(*wp(L_, (0.6, 1.33, 0.5))), RY(-0.8), S(0.9)))
def calm(r, I, t, s):
    street(r, I, t); box(r, I, (0, 0.02, 0.4), (6.2, 0.04, 1.4), (0.4, 0.26, 0.15))
    for q in range(10):
        h = (0.12, 0.25, 0.12, 0.25, 0.12, 0.25, 0.25, 0.12, 0.12, 0.25)[q]*cl((t - st(8) - JCUT - 0.05*q)/0.3)*1.4 + 0.02
        box(r, I, (-2.7 + 0.6*q, h/2 + 0.04, 0.4), (0.42, h, 0.42), RED, spec=1.0, emis=0.15)
    P = M(T(1.0, 0.0, -0.7), RY(-0.4)); I.append(it(r, 'box', M(P, T(0, 0.45, 0), S(0.6, 0.1, 0.6)), WOOD)); cowboy(r, I, M(P, T(0, 0.02*math.sin(t*2), 0), RX(0.25)), t, hands=[wp(P, (-0.2, 1.8, -0.2)), wp(P, (0.2, 1.8, -0.2))], jaw=1.0 + 0.4*math.sin(t*3))
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('town', 'law', 'corral', 'nope', 'calm'): dust(out, t, 3300, 60, (0.95, 0.8, 0.55), 8.0, 0.02, -0.12)
    if s_ == 'corral':
        for j in range(80): a = RNG[3100 + j]; u = (t*0.5 + a[0]) % 1; out.append([(a[1] - .5)*5, 0.1 + 0.8*u, -0.6 + a[2], 0.07*(1 - u) + 0.01, 0.85, 0.7, 0.5])
    if s_ == 'novel':
        for j in range(60): a = RNG[3700 + j]; out.append([(a[0] - .5)*3, 2.3 + (a[1] - .5)*2.4, 0.5 + 3*a[2], 0.01, 1, 1, 0.9])
    burst(out, t, T_BALL, (0, 1.6, 0.4), 3600, 130, (0.3, 1.0, 0.5)); burst(out, t, vis(T_SIGN), (0, 2.6, 0.5), 3500, 120, (1, 0.2, 0.15), 0.6); burst(out, t, vis(T_HAND), (0.5, 1.4, 0.4), 3800, 90, (1, 0.8, 0.2), 0.5)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(pile=np.array([0.55, 1.25, 0.0]), sign=np.array([0.0, 2.7, 0.4]))
IMPACTS = [(0.05, 1.0), (wt(1, 'took'), 0.8), (wt(1, 'door'), 1.0), (wt(2, 0), 0.8), (wt(2, 'daily'), 1.0), (wt(3, 'tombstone'), 0.7), (T_HAND, 1.0), (wt(4, 'first'), 0.7), (T_SIGN, 1.0),
           (wt(5, 'gunfight'), 1.0), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'enforcing'), 0.9), (wt(8, 'under'), 0.8), (wt(8, 'killings'), 0.9), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [wt(2, 'daily'), T_SIGN, T_BALL, wt(8, 'under')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
