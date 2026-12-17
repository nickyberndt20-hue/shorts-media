"""The space pen myth (fact-or-fake, brand TLTY 2i). Sets: rocket, soyuz, quiz, dinner, cabin, shop, crowd, panel, burn, lab, workshop, pens, both."""
import kit
from kit import *
HERO0 = ((0.3, 1.7, 5.0), (0.1, 2.1, 0.0), 54)
HERO = ((0.6, 1.8, 5.7), (0.1, 2.1, 0.0), 55)
SPEC = [
 (0, None, 'rocket', HERO0, HERO),
 (1, None, 'rocket', ((-1.2, 1.0, 3.9), (0.0, 1.6, 0.0), 54), ((-1.0, 0.9, 3.5), (0.0, 1.5, 0.0), 52)),
 (1, 'pen', 'rocket', ((1.0, 2.3, 3.4), (0.35, 2.4, 0.0), 52), ((0.9, 2.3, 3.0), (0.35, 2.45, 0.0), 50)),
 (1, 'russia', 'soyuz', ((0.7, 1.7, 3.9), (0.0, 1.45, 0.0), 52), ((0.5, 1.6, 3.4), (0.0, 1.5, 0.0), 50)),
 (2, None, 'quiz', ((0.0, 2.0, 4.6), (0.0, 1.35, 0.0), 54), ((0.0, 1.9, 4.0), (0.0, 1.35, 0.0), 54)),
 (3, None, 'dinner', ((0.8, 1.8, 4.5), (0.0, 1.4, 0.0), 52), ((0.6, 1.7, 4.0), (0.0, 1.4, 0.0), 50)),
 (3, 'every', 'dinner', ((-0.5, 1.7, 3.2), (0.0, 1.6, -0.2), 52), ((-0.4, 1.7, 2.8), (0.0, 1.65, -0.2), 50)),
 (4, None, 'cabin', ((-0.8, 1.7, 4.1), (0.0, 1.5, 0.0), 52), ((-0.6, 1.6, 3.5), (0.0, 1.5, 0.0), 50)),
 (5, None, 'shop', ((0.9, 1.7, 4.4), (0.0, 1.4, 0.0), 52), ((0.7, 1.6, 3.9), (0.0, 1.4, 0.0), 50)),
 (5, '128', 'shop', ((-0.5, 1.7, 3.0), (0.0, 1.55, 0.3), 50), ((-0.4, 1.7, 2.6), (0.0, 1.6, 0.3), 48)),
 (5, 'pencil', 'shop', ((0.2, 1.7, 3.6), (0.0, 1.5, 0.0), 54), ((0.1, 1.6, 3.2), (0.0, 1.5, 0.0), 54)),
 (6, None, 'crowd', ((0.7, 1.7, 5.0), (0.0, 1.5, 0.0), 54), ((0.5, 1.6, 4.3), (0.0, 1.5, 0.0), 52)),
 (7, None, 'cabin', ((0.6, 1.7, 3.6), (0.0, 1.55, 0.2), 50), ((0.4, 1.6, 3.1), (0.0, 1.6, 0.2), 48)),
 (7, 'not', 'cabin', ((-0.3, 1.75, 2.6), (0.1, 1.65, 0.4), 50), ((-0.2, 1.75, 2.2), (0.1, 1.7, 0.4), 48)),
 (8, None, 'cabin', ((0.3, 1.8, 2.7), (0.0, 1.75, 0.2), 52), ((0.2, 1.8, 2.3), (0.0, 1.8, 0.2), 50)),
 (8, 'machines', 'panel', ((0.7, 1.6, 3.3), (0.0, 1.5, 0.0), 52), ((0.5, 1.6, 2.8), (0.0, 1.5, 0.0), 50)),
 (9, None, 'burn', ((0.5, 1.6, 3.5), (0.0, 1.6, 0.0), 52), ((0.4, 1.6, 2.9), (0.0, 1.65, 0.0), 50)),
 (10, None, 'lab', ((0.9, 1.9, 5.0), (0.0, 1.6, 0.0), 54), ((0.7, 1.8, 4.3), (0.0, 1.6, 0.0), 52)),
 (10, 'magic', 'lab', ((-0.5, 1.6, 3.6), (0.0, 1.6, 0.0), 52), ((-0.4, 1.6, 3.1), (0.0, 1.65, 0.0), 50)),
 (11, None, 'lab', ((0.1, 1.9, 2.7), (0.0, 1.75, 0.0), 44), ((0.1, 1.9, 2.2), (0.0, 1.78, 0.0), 40)),
 (12, None, 'quiz', ((0.5, 1.9, 3.5), (0.5, 1.2, 0.2), 52), ((0.5, 1.8, 3.0), (0.55, 1.2, 0.2), 50)),
 (12, 'a', 'workshop', ((-0.8, 1.8, 4.1), (0.0, 1.4, 0.0), 52), ((-0.6, 1.7, 3.6), (0.0, 1.4, 0.0), 50)),
 (12, 'himself', 'workshop', ((0.4, 1.7, 3.0), (0.0, 1.45, 0.2), 52), ((0.3, 1.7, 2.6), (0.0, 1.5, 0.2), 50)),
 (13, None, 'pens', ((0.9, 1.8, 4.7), (0.0, 1.4, 0.0), 54), ((0.7, 1.7, 4.1), (0.0, 1.4, 0.0), 52)),
 (13, 'under', 'pens', ((-0.5, 1.6, 3.3), (0.0, 1.35, 0.2), 52), ((-0.4, 1.6, 2.9), (0.0, 1.35, 0.2), 50)),
 (14, None, 'both', ((0.8, 1.7, 4.9), (0.0, 1.5, 0.0), 54), ((0.6, 1.6, 4.3), (0.0, 1.5, 0.0), 52)),
 (14, 'same', 'both', ((-0.3, 1.6, 3.7), (0.0, 1.6, 0.0), 52), ((-0.2, 1.6, 3.2), (0.0, 1.65, 0.0), 50)),
 (15, None, 'rocket', ((0.0, 1.6, 5.4), (0.0, 1.6, 0.0), 54), ((0.0, 1.6, 5.0), (0.0, 1.6, 0.0), 54)),
 (15, 'chad', 'rocket', ((1.5, 1.6, 4.9), (0.0, 1.6, 0.0), 54), ((1.4, 1.6, 4.6), (0.0, 1.6, 0.0), 54)),
 (15, 'soyjak', 'rocket', ((-1.5, 1.6, 4.9), (0.0, 1.6, 0.0), 54), ((-1.4, 1.6, 4.6), (0.0, 1.6, 0.0), 54)),
 (16, None, 'rocket', ((0.1, 1.8, 5.8), (0.1, 2.1, 0.0), 55), ((0.4, 1.8, 5.7), (0.1, 2.1, 0.0), 55)),
 (16, 'hoped', 'rocket', HERO, HERO0),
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
def BG_FOR(t): return BGS[SETOF[shot_of(t)[1]]]
def SHADOW_FOR(n, t): return ((0, 1.2, 0), SH.get(SETOF[n], 7.0))
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
T_BALL = wt(12, 'nope'); T_FAKE = wt(12, 'fake'); T_SNAP = wt(7, 'not')
BGS = dict(rocket=(0.03, 0.04, 0.12), soyuz=(0.14, 0.2, 0.18), quiz=(0.2, 0.12, 0.34), dinner=(0.4, 0.16, 0.14), cabin=(0.16, 0.19, 0.26), shop=(0.2, 0.08, 0.14), crowd=(0.45, 0.65, 0.88), panel=(0.12, 0.14, 0.2), burn=(0.08, 0.05, 0.08), lab=(0.2, 0.26, 0.36), workshop=(0.35, 0.24, 0.16), pens=(0.3, 0.5, 0.6), both=(0.03, 0.05, 0.14))
SH = dict(rocket=9.0, both=9.0)
FOG = (18.0, 80.0)
SUIT = (0.93, 0.94, 0.96); ORSUIT = (1.0, 0.45, 0.1); CHROME = (0.72, 0.76, 0.84); PENCIL = (1.0, 0.75, 0.08)
def build(r): kit.build(r)
def pen(r, I, m, s=1.0, em=0.12):   # along +y, tip at y=0, 1 long
    Q = M(m, S(s)); I.append(it(r, 'cone', M(Q, S(0.055, 0.2, 0.055)), GOLD, spec=1.8, emis=em)); I.append(it(r, 'cyl', M(Q, T(0, 0.2, 0), S(0.062, 0.34, 0.062)), CHROME, spec=2.0, emis=em)); I.append(it(r, 'cyl', M(Q, T(0, 0.53, 0), S(0.074, 0.05, 0.074)), GOLD, spec=1.8, emis=em))
    I.append(it(r, 'cyl', M(Q, T(0, 0.57, 0), S(0.06, 0.36, 0.06)), (0.2, 0.25, 0.4), spec=2.0, emis=em)); I.append(it(r, 'cyl', M(Q, T(0, 0.93, 0), S(0.03, 0.07, 0.03)), CHROME, spec=2.0)); I.append(it(r, 'box', M(Q, T(0, 0.76, 0.075), S(0.025, 0.3, 0.02)), GOLD, spec=1.8))
def pencil(r, I, m, s=1.0, tip=True, em=0.12):
    Q = M(m, S(s)); I.append(it(r, 'cyl', M(Q, T(0, 0.2, 0), S(0.055, 0.62, 0.055)), PENCIL, spec=0.7, emis=em)); I.append(it(r, 'cone', M(Q, T(0, 0.0 if tip else 0.07, 0), S(0.055, 0.2 if tip else 0.13, 0.055)), (0.93, 0.76, 0.52)))
    if tip: I.append(it(r, 'cone', M(Q, T(0, -0.005, 0), S(0.02, 0.07, 0.02)), BLACK))
    I.append(it(r, 'cyl', M(Q, T(0, 0.82, 0), S(0.06, 0.08, 0.06)), CHROME, spec=1.6)); I.append(it(r, 'cyl', M(Q, T(0, 0.9, 0), S(0.055, 0.08, 0.055)), (1.0, 0.5, 0.55)))
def astro(r, I, Pm, t, col=SUIT, hands=None, jaw=0.3, legs_=0.0, helmet=True, seed=0, hair=(0.35, 0.22, 0.12)):
    person(r, I, Pm, t, coat=col, legs=col, hands=hands, jaw=jaw, wide=1.25, hair=hair, arms=0.6, seed=seed)
    I.append(it(r, 'box', M(Pm, T(0, 1.2, -0.28), S(0.5, 0.75, 0.25)), mix(col, GREY, 0.4))); I.append(it(r, 'box', M(Pm, T(0, 1.18, 0.23), S(0.26, 0.18, 0.06)), GREY)); [I.append(it(r, 'sph', M(Pm, T(-0.07 + 0.07*q, 1.18, 0.27), S(0.022)), [RED, GREEN, GOLD][q], emis=0.8)) for q in range(3)]
    I.append(it(r, 'cyl', M(Pm, T(0, 1.42, 0), S(0.23, 0.06, 0.23)), CHROME, spec=1.5))
    if helmet: I.append(it(r, 'sph', M(Pm, T(0, 1.68, 0.02), S(0.3, 0.31, 0.3)), (0.75, 0.9, 1.0), alpha=0.22, spec=2.0, order=3))
def bill(r, I, m, s=1.0): Q = M(m, S(s)); I.append(it(r, 'box', M(Q, S(0.42, 0.2, 0.015)), (0.45, 0.78, 0.45), emis=0.25)); I.append(it(r, 'box', M(Q, S(0.34, 0.13, 0.022)), (0.72, 0.92, 0.68), emis=0.2)); I.append(it(r, 'cyl', M(Q, T(0, 0, -0.015), RX(math.pi/2), S(0.05, 0.03, 0.05)), (0.25, 0.55, 0.28)))
def earth(r, I, p, s, t):
    sph(r, I, p, s, (0.12, 0.4, 0.85), spec=0.8, noshadow=True)
    for q in range(9): a = RNG[q + 60]; th = a[0]*6.283 + t*0.06; ph = (a[1] - .5)*2.2; d = np.array([math.cos(ph)*math.cos(th), math.sin(ph), math.cos(ph)*math.sin(th)]); sph(r, I, np.array(p) + d*s*0.9, s*(0.2 + 0.14*a[2]), (0.25, 0.6, 0.25) if q % 3 else WHITE, noshadow=True)
def stars(r, I, seed=2100):
    for q in range(70): a = RNG[seed + q]; sph(r, I, ((a[0] - .5)*24, (a[1] - .35)*20, -13 - 3*a[2]), 0.03 + 0.05*a[3], WHITE, emis=1.0, noshadow=True)
def rocket(r, I, t, s):
    stars(r, I); earth(r, I, (1.8, -3.2, -6.5), 4.0, t); w = 0.05*math.sin(t*31)
    B = M(T(0.06*math.sin(t*23), 0.95 + 0.1*math.sin(t*2.2), 0), RZ(-0.32 + 0.03*math.sin(t*3)), RY(0.5*math.sin(t)), T(0, 2.9, 0), RX(math.pi)); pen(r, I, M(B), 2.9, 0.15)
    for q in range(3): I.append(it(r, 'box', M(B, RY(q*2.094), T(0.27, 2.45, 0), RZ(0.35), S(0.3, 0.5, 0.05)), RED, spec=0.8))
    base = wp(B, (0, 2.85, 0)); d = base - wp(B, (0, 0, 0)); d = d/np.linalg.norm(d); f = 0.75 + 0.15*math.sin(t*47)
    for k, (c, rr) in enumerate([((1, 0.35, 0.05), 0.27), ((1, 0.7, 0.1), 0.18), ((1, 0.95, 0.7), 0.1)]): I.append(it(r, 'cone', M(seg(base + d*(f*(1.0 - 0.22*k)), base, 1.0), S(rr, 1, rr)), c, emis=1.0))
    for j in range(34):
        a = RNG[2300 + j]; u = (t*(0.5 + 0.35*a[0]) + a[1]) % 1; p = base + d*(0.35 + 3.3*u) + np.array([(a[2] - .5)*2.1*u, 0.2*(a[3] - .5), (a[4] - .5)*1.8*u + 0.25]); bill(r, I, M(T(*p), RY(t*4 + j), RX(t*3 + j*2), RZ(j)), 0.55 + 0.5*u)
    P = M(B, RY(-0.5*math.sin(t)), T(0.0, 1.35, 0), RX(math.pi), T(0.6, -1.15, 0.0), RZ(0.3), S(0.82)); astro(r, I, P, t, jaw=1.0, hands=[wp(P, (-0.55, 1.25, 0.15)), wp(P, (0.55, 2.0 + 0.12*math.sin(t*13), 0.2))])
def cabin_bg(r, I, t, col, win=True):
    room(r, I, col, mix(col, BLACK, 0.4), z=-2.4)
    for sx in (-1, 1): box(r, I, (sx*2.1, 2, -0.8), (0.3, 5, 4), mix(col, WHITE, 0.25))
    for q in range(24): x = -1.7 + 0.48*(q % 8); y = [0.6, 0.95, 3.35][q//8]; sph(r, I, (x, y, -2.3), 0.055, [RED, GREEN, GOLD, (0.3, 0.7, 1)][(q*5) % 4], emis=1.0 if (int(t*5) + q*3) % 4 else 0.2)
    if win:
        I.append(it(r, 'cyl', M(T(1.05, 2.5, -2.35), RX(math.pi/2), S(0.55, 0.1, 0.55)), CHROME, spec=1.4)); I.append(it(r, 'cyl', M(T(1.05, 2.5, -2.28), RX(math.pi/2), S(0.45, 0.1, 0.45)), (0.02, 0.03, 0.1))); sph(r, I, (0.95, 2.35, -2.2), (0.3, 0.3, 0.05), (0.15, 0.45, 0.9), emis=0.4)
    for q in range(4): box(r, I, (-1.5 + 0.1*q, 2.2 + 0.33*q, -2.2), (0.8, 0.26, 0.2), mix(col, WHITE, 0.4))
def soyuz(r, I, t, s):
    cabin_bg(r, I, t, (0.3, 0.42, 0.36)); P = M(T(-0.1, 0.12 + 0.08*math.sin(t*2), 0), RZ(0.08*math.sin(t*1.7))); h = wp(P, (0.55, 1.55, 0.5)); astro(r, I, P, t, col=ORSUIT, hands=[wp(P, (-0.5, 1.1, 0.5)), h], jaw=0.8)
    pencil(r, I, M(T(*(h + np.array([0.0, -0.35, 0.1]))), RZ(-0.2 + 0.15*math.sin(t*7))), 1.0, em=0.25); box(r, I, wp(P, (-0.45, 1.2, 0.62)), (0.4, 0.5, 0.03), (0.66, 0.58, 0.42), rot=RZ(0.1))
def quiz(r, I, t, s):
    room(r, I, (0.3, 0.18, 0.5), (0.2, 0.14, 0.34)); 
    for q in range(14): a = q*math.pi/7 + t*0.3; I.append(it(r, 'cone', M(T(0, 2, -2.85), RZ(a), S(0.5, 6, 0.02)), (0.42, 0.26, 0.66)))
    for k, (x, c) in enumerate([(-0.62, (0.1, 0.75, 0.25)), (0.62, (0.95, 0.1, 0.1))]):
        pr = 0.0
        if s == 12 and k == 1: pr = ss(T_FAKE - 0.12, T_FAKE, t)*0.16
        box(r, I, (x, 0.45, 0.2), (1.1, 0.9, 1.0), (0.85, 0.85, 0.9)); I.append(it(r, 'cyl', M(T(x, 0.88, 0.2), S(0.5, 0.08, 0.45)), GREY, spec=1.4)); gl = 0.6 + 0.4*math.sin(t*10 + k*3.1) if s == 2 else (1.0 if k == 1 else 0.1)
        I.append(it(r, 'cyl', M(T(x, 0.94 - pr, 0.2), S(0.42, 0.22, 0.38)), c, spec=1.0, emis=0.5*gl)); 
        if k == 0: box(r, I, (x - 0.1, 1.75, -0.2), (0.16, 0.42, 0.12), c, rot=RZ(0.75), emis=0.5); box(r, I, (x + 0.16, 1.88, -0.2), (0.16, 0.75, 0.12), c, rot=RZ(-0.6), emis=0.5)
        else: [box(r, I, (x, 1.85, -0.2), (0.16, 0.85, 0.12), c, rot=RZ(a), emis=0.5) for a in (0.785, -0.785)]
    if s == 12: y = 1.22 - 0.16*ss(T_FAKE - 0.12, T_FAKE, t) + 1.1*(1 - ss(T_BALL, T_FAKE, t)); sph(r, I, (0.62, y + 0.1, 0.25), (0.2, 0.14, 0.2), SKIN); cyl(r, I, (0.62, y + 0.12, 0.25), (1.6, y + 1.6, 0.0), 0.13, SUIT)
def dinner(r, I, t, s):
    room(r, I, (0.55, 0.2, 0.18), (0.35, 0.2, 0.12)); 
    for k in range(4): I.append(it(r, 'cone', M(T(-1.45, 3.4 - 0.55*k, -1.9), S(0.4 + 0.17*k, -0.8, 0.4 + 0.17*k)), (0.1, 0.42, 0.18)))
    sph(r, I, (-1.45, 3.5, -1.9), 0.13, GOLD, emis=0.9); [sph(r, I, (-1.45 + (0.3 + 0.17*(q//5))*math.cos(q*1.3), 2.6 - 0.5*(q//5), -1.9 + (0.3 + 0.17*(q//5))*abs(math.sin(q*1.3)) + 0.1), 0.065, [RED, GOLD, (0.3, 0.6, 1)][q % 3], emis=1.0 if (int(t*5) + q) % 3 else 0.2) for q in range(15)]
    box(r, I, (1.5, 2.6, -2.95), (1.1, 1.4, 0.05), (0.1, 0.14, 0.35), emis=0.4); box(r, I, (1.5, 2.6, -2.9), (0.06, 1.4, 0.05), WHITE); box(r, I, (1.5, 2.6, -2.9), (1.1, 0.06, 0.05), WHITE)
    box(r, I, (0, 0.75, 0.5), (2.6, 0.1, 1.1), WHITE); box(r, I, (0, 0.6, 1.05), (2.6, 0.3, 0.03), RED); sph(r, I, (0, 0.98, 0.55), (0.3, 0.2, 0.22), (0.68, 0.36, 0.14), spec=1.0); plate(r, I, (0, 0.8, 0.55), 0.42); [cyl(r, I, (x, 0.8, 0.5), (x, 1.15, 0.5), 0.035, RED) for x in (-0.62, 0.62)]; [sph(r, I, (x, 1.2 + 0.015*math.sin(t*19 + x), 0.5), (0.03, 0.06, 0.03), (1, 0.8, 0.3), emis=1.0) for x in (-0.62, 0.62)]
    P = M(T(0, 0.15, -0.35)); h = [wp(P, (-0.62 - 0.1*math.sin(t*9), 1.65 + 0.2*math.sin(t*8), 0.3)), wp(P, (0.6 + 0.1*math.sin(t*9), 1.65 - 0.2*math.sin(t*8), 0.3))]
    person(r, I, P, t, coat=(0.12, 0.45, 0.2), hat='santa', hatcol=RED, beard=(0.5, 0.3, 0.15), wide=1.35, hands=h, jaw=0.5 + 0.6*abs(math.sin(t*12))); pen(r, I, M(T(*(h[1] + np.array([0, -0.1, 0.1]))), RZ(0.3)), 0.6)
    for q, x in enumerate((-1.1, 1.1)): P2 = M(T(x, 0.0, 0.1), RY(0.5 if x < 0 else -0.5), RX(0.1)); person(r, I, P2, t, coat=[(0.3, 0.4, 0.65), (0.75, 0.4, 0.5)][q], hair=[(0.2, 0.14, 0.1), (0.85, 0.65, 0.3)][q], hands=[wp(P2, (-0.12, 1.42, 0.25)), None], jaw=0.1)
def plate(r, I, p, R_): I.append(it(r, 'cyl', M(T(*p), S(R_, 0.04, R_)), (0.85, 0.88, 0.95), spec=1.2))
def cabin(r, I, t, s):
    cabin_bg(r, I, t, (0.4, 0.46, 0.58)); P = M(T(-0.15, 0.1 + 0.07*math.sin(t*2), -0.1), RZ(0.07*math.sin(t*1.7))); h = wp(P, (0.5, 1.5, 0.6)); broke = s >= 8 or (s == 7 and t >= T_SNAP)
    astro(r, I, P, t, hands=[wp(P, (-0.45, 1.15, 0.6)), h], jaw=1.0 if broke else 0.3, helmet=s == 4); box(r, I, wp(P, (-0.35, 1.08, 0.66)), (0.46, 0.36, 0.03), (0.66, 0.58, 0.42), rot=RX(-0.5))
    pencil(r, I, M(T(*(h + np.array([-0.06, -0.28, 0.12]))), RZ(-0.35 + (0.12*math.sin(t*14) if not broke else 0.05*math.sin(t*40)))), 0.95, tip=not broke, em=0.25)
    if broke:
        u = t - T_SNAP
        for q in range(22): a = RNG[2500 + q]; th = a[0]*6.283; R_ = min(1.3, 0.15 + (0.5 + 0.6*a[1])*u*0.8); sz = 0.02 + 0.035*a[2]; I.append(it(r, 'cone', M(T(h[0] - 0.1 + R_*math.cos(th) - 0.3*min(1, u), h[1] - 0.2 + R_*0.75*math.sin(th) + 0.25*min(1, u), 0.75 + 0.3*(a[3] - .5)), RX(t*3 + q), RZ(t*2 + q), S(sz, sz*2.6, sz)), (0.1, 0.1, 0.12), spec=1.5))
        if s == 8: e = wp(P, (0.06, 1.68, 0.2)); f = np.array([0.32, 0.12, 0.35])*(1 - ss(wt(8, 'float'), wt(8, 'eyes'), t)); I.append(it(r, 'cone', M(T(*(e + f + np.array([0, 0, 0.05]))), RZ(1.2 + t*2), S(0.035, 0.1, 0.035)), BLACK, spec=1.5))
def shop(r, I, t, s):
    room(r, I, (0.34, 0.12, 0.2), (0.2, 0.1, 0.12)); I.append(it(r, 'cone', M(T(0, 4.8, 0.2), S(1.0, -4.0, 1.0)), (1, 0.95, 0.75), alpha=0.14, emis=1.0, order=2))
    for sx in (-1, 1): [cyl(r, I, (sx*(1.75 + 0.22*q), 0, -2.0), (sx*(1.75 + 0.22*q), 5, -2.0), 0.11, (0.6, 0.06, 0.12)) for q in range(4)]
    cyl(r, I, (0, 0, 0.2), (0, 0.85, 0.2), 0.42, GOLD, spec=1.4); I.append(it(r, 'rb', M(T(0, 0.98, 0.2), S(0.48, 0.13, 0.42)), (0.75, 0.05, 0.15))); pencil(r, I, M(T(0, 1.16 + 0.05*math.sin(t*4), 0.2), RY(t*1.5), RZ(0.12)), 1.0, em=0.3)
    for q in range(8): a = q*0.785 + t; sph(r, I, (0.42*math.cos(a), 1.65 + 0.35*math.sin(a*1.7), 0.2 + 0.35*math.sin(a)), 0.025 + 0.02*math.sin(t*9 + q), (1, 0.95, 0.6), emis=1.0)
    u = pop(t, wt(5, '128') - 0.06)
    if u > 0.02:
        for q in range(16): sx = -1 if q % 2 else 1; k = q//2; bill(r, I, M(T(sx*(0.85 + 0.05*RNG[q][0]), (0.05 + 0.11*k)*u, 0.55), RY(0.3*(RNG[q][1] - .5)), RX(-1.57)), 1.6); box(r, I, (sx*0.85, (0.05 + 0.11*k)*u, 0.55), (0.66, 0.09, 0.34), (0.5, 0.82, 0.5))
    P = M(T(-1.05, 0, -0.6), RY(0.5)); person(r, I, P, t, coat=(0.14, 0.14, 0.18), hat='bowler', beard=(0.3, 0.18, 0.1), hands=[None, wp(P, (0.55, 1.45, 0.45))], jaw=0.8*abs(math.sin(t*9))); P = M(T(1.1, 0.05*abs(math.sin(t*9)), -0.6), RY(-0.5)); astro(r, I, P, t, jaw=1.0, helmet=False, hands=[wp(P, (-0.22, 1.72, 0.22)), wp(P, (0.22, 1.72, 0.22))] if u > 0.3 else None)
def crowd(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.5, 0.5, 0.5)); [box(r, I, (-6 + 2.2*q, 2.6, -5), (1.9, 5.2 + (q*5 % 3), 2), [(0.65, 0.4, 0.33), (0.7, 0.62, 0.5), (0.5, 0.45, 0.5)][q % 3], mat=6) for q in range(6)]
    for q in range(14):
        row = q//5 if q < 10 else 2; c = q % 5; x = -1.5 + 0.75*c + (0.37 if row % 2 else 0); z = 0.7 - 0.95*row; P = M(T(x, 0.12*abs(math.sin(t*9 + q*1.3)) + 0.28*row, z), RY(0.2*math.sin(q))); h = wp(P, (0.28, 2.0 + 0.12*math.sin(t*11 + q), 0.2))
        person(r, I, P, t, coat=[(0.3, 0.4, 0.6), (0.7, 0.35, 0.35), (0.4, 0.5, 0.35), (0.85, 0.65, 0.3)][q % 4], hair=[(0.2, 0.14, 0.1), (0.5, 0.3, 0.14), (0.8, 0.65, 0.35)][q % 3], skirt=q % 3 == 1, hat='bowler' if q % 4 == 0 else None, hands=[wp(P, (-0.3, 1.85, 0.2)) if q % 2 else None, h], jaw=1.2, seed=q)
        if q % 3 == 0: pencil(r, I, M(T(*(h + np.array([0, -0.05, 0.05]))), RZ(0.2*math.sin(t*8 + q))), 0.75)
        elif q % 3 == 1: cyl(r, I, h, h + np.array([0, 0.35, 0]), 0.025, WOOD); box(r, I, h + np.array([0, 0.5, 0.02]), (0.6, 0.42, 0.04), WHITE); box(r, I, h + np.array([0, 0.54, 0.05]), (0.09, 0.22, 0.02), RED); sph(r, I, h + np.array([0, 0.37, 0.05]), 0.045, RED)
def panel(r, I, t, s):
    cabin_bg(r, I, t, (0.28, 0.32, 0.42), False); box(r, I, (0, 1.5, -0.3), (2.3, 1.9, 0.3), (0.5, 0.54, 0.62), spec=1.0)
    for q in range(20): x = -0.9 + 0.45*(q % 5); y = 0.85 + 0.42*(q//5); box(r, I, (x, y, -0.13), (0.3, 0.22, 0.08), (0.25, 0.28, 0.34)); sph(r, I, (x, y, -0.07), 0.05, RED if (int(t*12) + q) % 2 else (0.4, 0.05, 0.05), emis=1.0 if (int(t*12) + q) % 2 else 0.1)
    sk = 0.6 + 0.4*math.sin(t*60)
    for q in range(9): a = q*0.7 + int(t*18); e = np.array([0.1, 1.55, 0.0]); p1 = e + np.array([math.cos(a)*0.3, math.sin(a)*0.3, 0.1]); p2 = p1 + np.array([math.cos(a + 0.8)*0.28, math.sin(a + 0.8)*0.28, 0.05]); cyl(r, I, e, p1, 0.022*sk, (0.7, 0.9, 1), emis=1.0); cyl(r, I, p1, p2, 0.016*sk, (0.7, 0.9, 1), emis=1.0)
    I.append(it(r, 'cone', M(T(0.1, 1.55, 0.05), RX(1.2), RZ(0.3), S(0.07, 0.24, 0.07)), BLACK, spec=1.5))
    for q in range(8): a = RNG[2600 + q]; I.append(it(r, 'cone', M(T(-1 + 2*a[0], 1 + 1.3*a[1] + 0.05*math.sin(t*3 + q), 0.5), RX(t*2 + q), S(0.03, 0.09, 0.03)), BLACK, spec=1.5))
def burn(r, I, t, s):
    cabin_bg(r, I, t, (0.22, 0.18, 0.24)); m = M(T(0.0, 1.05 + 0.05*math.sin(t*3), 0.3), RZ(0.25 + 0.06*math.sin(t*4))); pencil(r, I, m, 1.35, em=0.2); c = wp(m, (0, 1.28, 0))
    for q in range(16): a = RNG[2700 + q]; u = (t*(1.6 + a[0]) + a[1]) % 1; sph(r, I, c + np.array([(a[2] - .5)*0.4*(1 + u), -0.25 + 0.95*u, (a[3] - .5)*0.3]), (0.23*(1 - u) + .02), [(1, 0.25, 0.04), (1, 0.55, 0.08), (1, 0.85, 0.3)][q % 3], emis=1.0)
    P = M(T(-0.95, 0.1, -0.8), RY(0.5), RZ(0.1*math.sin(t*9))); astro(r, I, P, t, jaw=1.2, helmet=False, hands=[wp(P, (-0.25, 1.75, 0.2)), wp(P, (0.25, 1.75, 0.2))])
def lab(r, I, t, s):
    room(r, I, (0.34, 0.42, 0.55), (0.4, 0.42, 0.48)); 
    for q in range(5): box(r, I, (-2.4 + 1.2*q, 2.9, -2.8), (1.0, 0.75, 0.1), (0.1, 0.25, 0.3), emis=0.3); [box(r, I, (-2.75 + 1.2*q + 0.18*k, 2.75 + 0.1*math.sin(t*6 + k + q), -2.73), (0.1, 0.1, 0.03), (0.3, 1.0, 0.5), emis=1.0) for k in range(5)]
    cyl(r, I, (0, 0, 0), (0, 0.8, 0), 0.5, (0.8, 0.82, 0.88), spec=1.2); cyl(r, I, (0, 0.8, 0), (0, 0.86, 0), 0.56, GOLD, spec=1.6); pen(r, I, M(T(0, 1.0 + 0.06*math.sin(t*3), 0), RY(t*2)), 1.35, 0.35)
    for q in range(12): a = q*0.5236 + t*0.6; e = np.array([math.cos(a), math.sin(a), 0]); c = np.array([0, 1.7, -0.35]); cyl(r, I, c + e*0.75, c + e*(1.0 + 0.1*math.sin(t*10 + q)), 0.025, (1, 0.9, 0.4), emis=1.0)
    for q, x in enumerate((-1.1, 1.1)):
        P = M(T(x, 0, 0.1), RY(0.9 if x < 0 else -0.9)); person(r, I, P, t, coat=(0.95, 0.96, 0.98), hair=[(0.3, 0.2, 0.12), (0.8, 0.8, 0.8)][q], goggles=True, hands=[wp(P, (-0.2, 1.35, 0.5)), wp(P, (0.2, 1.35, 0.5))], jaw=0.8); b = wp(P, (0, 1.32, 0.6)); sph(r, I, b, (0.2, 0.22, 0.18), (0.72, 0.58, 0.35)); box(r, I, b + np.array([0, 0.0, 0.17]), (0.06, 0.2, 0.02), GREEN)
        for k in range(8): u = (t*0.9 + k/8 + q*0.06) % 1; p = b*(1 - u) + np.array([0, 1.0, 0.3])*u + np.array([0, 1.1*u*(1 - u)*2, 0.2]); bill(r, I, M(T(*p), RY(t*5 + k), RX(t*4 + k)), 0.55)
def workshop(r, I, t, s):
    room(r, I, (0.52, 0.38, 0.26), (0.3, 0.2, 0.13)); box(r, I, (0, 2.5, -2.9), (3.4, 1.6, 0.06), (0.62, 0.45, 0.28)); [pen(r, I, M(T(-1.4 + 0.4*q, 2.0, -2.8)), 0.9) for q in range(8)]
    box(r, I, (0, 0.45, 0.35), (2.6, 0.9, 1.0), WOOD); P = M(T(0, 0.1, -0.5)); hp = np.array([0.35, 1.45 + 0.05*math.sin(t*9), 0.35]); person(r, I, P, t, coat=(0.25, 0.4, 0.62), hair=(0.55, 0.55, 0.57), goggles=True, hands=[np.array([-0.35, 1.3 + 0.3*abs(math.sin(t*8)), 0.2]), hp], jaw=0.6); pen(r, I, M(T(*(hp + np.array([0, -0.35, 0.08]))), RZ(0.15*math.sin(t*5))), 1.0, 0.25)
    sm = ss(wt(12, 'himself') - 0.05, wt(12, 'himself') + 0.1, t)      # piggy bank smash
    pc = np.array([-0.6, 1.1, 0.55]); PK = (1.0, 0.6, 0.68)
    if sm < 0.5:
        sph(r, I, pc, (0.3, 0.22, 0.2), PK, spec=1.0); sph(r, I, pc + np.array([0.28, 0.02, 0.06]), 0.09, (0.95, 0.5, 0.6)); [cyl(r, I, pc + np.array([x, -0.2, z]), pc + np.array([x, -0.05, z]), 0.045, PK) for x in (-0.15, 0.15) for z in (-0.08, 0.1)]; box(r, I, pc + np.array([0, 0.21, 0]), (0.14, 0.03, 0.03), BLACK); sph(r, I, pc + np.array([0.18, 0.1, 0.16]), 0.03, BLACK)
    else:
        u = t - wt(12, 'himself')
        for q in range(26): a = RNG[2800 + q]; th = a[0]*6.283; v = 0.5 + 1.3*a[1]; y = max(0.94, pc[1] + (1.5 + 2.2*a[2])*u - 4.9*u*u); cx = (pc[0] + v*u*math.cos(th), y, pc[2] + 0.4*v*u*math.sin(th)); I.append(it(r, 'cyl', M(T(*cx), RX(u*9 + q), RZ(q), S(0.07, 0.02, 0.07)), GOLD, spec=1.8, emis=0.3)) if q % 3 else box(r, I, cx, (0.15, 0.03, 0.12), PK, rot=RZ(u*8 + q))
def pens(r, I, t, s):
    room(r, I, (0.42, 0.66, 0.76), (0.45, 0.48, 0.52)); box(r, I, (0, 0.8, 0.3), (5, 0.12, 0.8), (0.22, 0.22, 0.26)); [cyl(r, I, (x, 0, 0.3), (x, 0.75, 0.3), 0.07, GREY) for x in (-1.2, 1.2)]
    for q in range(9): u = (t*0.22 + q/9) % 1; x = -2.6 + 5.2*u; box(r, I, (x, 0.98, 0.3), (0.42, 0.24, 0.5), (0.9, 0.8, 0.55)); pen(r, I, M(T(x - 0.1, 0.95, 0.3), RZ(0.12)), 0.75, 0.2); pen(r, I, M(T(x + 0.1, 0.95, 0.35), RZ(-0.12)), 0.75, 0.2)
    P = M(T(-0.55, 0, -0.6), RY(0.15)); astro(r, I, P, t, jaw=0.8, helmet=False, hands=[None, wp(P, (0.45, 1.9 + 0.1*math.sin(t*8), 0.3))]); pen(r, I, M(T(*(wp(P, (0.45, 1.8 + 0.1*math.sin(t*8), 0.4)))), RZ(0.1)), 0.75, 0.3)
    P = M(T(0.7, 0, -0.7), RY(-0.2)); person(r, I, P, t, coat=(0.25, 0.4, 0.62), hair=(0.55, 0.55, 0.57), goggles=True, jaw=0.7, hands=[wp(P, (-0.4, 1.4, 0.45)), None]); u = pop(t, wt(13, 'under') - 0.05)
    if u > 0.02: h = wp(P, (-0.4, 1.4, 0.5)); [bill(r, I, M(T(*(h + np.array([0.1*k - 0.1, 0.1, 0.02*k]))), RZ(1.2 - 0.3*k)), 0.8*u) for k in range(3)]
def both(r, I, t, s):
    stars(r, I, 2200); earth(r, I, (0, -4.3, -5), 4.6, t)
    for q, (x, c) in enumerate([(-0.62, SUIT), (0.62, ORSUIT)]):
        sx = 1 if x < 0 else -1; P = M(T(x, 0.1 + 0.09*math.sin(t*2 + q*2), 0), RY(0.45*sx), RZ(0.1*math.sin(t*1.5 + q))); h = wp(P, (0.45, 1.95, 0.35)) if q else wp(P, (-0.45, 1.95, 0.35)); o = np.array([0.0, 1.25 + 0.04*math.sin(t*14), 0.35]); astro(r, I, P, t, col=c, jaw=0.8, hands=[o, h] if q else [h, o]); pen(r, I, M(T(*(h + np.array([0, -0.2, 0.08]))), RZ(0.2*math.sin(t*4 + q))), 1.05, 0.4)
    for sx in (-1, 1):     # capsules
        c = np.array([sx*2.1, 3.3, -3.5]); I.append(it(r, 'cone', M(T(*(c + np.array([0, 0.9, 0]))), S(0.65, -1.0, 0.65)), CHROME if sx < 0 else (0.35, 0.5, 0.4), spec=1.2)); cyl(r, I, c - np.array([0, 1.2, 0]), c, 0.65, CHROME if sx < 0 else (0.35, 0.5, 0.4), spec=1.2)
        if sx > 0: [box(r, I, c + np.array([k*1.2, -0.6, 0]), (1.4, 0.5, 0.04), (0.1, 0.2, 0.5), spec=1.2) for k in (-1, 1)]
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ in ('rocket', 'both'):
        for j in range(70): a = RNG[3000 + j]; u = (t*(0.5 if st_ == 'rocket' else 0.1) + a[0]) % 1; out.append([(a[1] - .5)*6, 5 - 6*u, -2 + 3*a[2], 0.014, 0.8, 0.9, 1.0])
    if st_ in ('shop', 'lab', 'quiz', 'dinner'):
        for j in range(70): a = RNG[3100 + j]; u = (t*0.3 + a[0]) % 1; out.append([(a[1] - .5)*5, 4.5*(1 - u), -2 + 3*a[2], 0.02, 1.0, 0.85, 0.45])
    if st_ in ('panel', 'burn'):
        for j in range(120): a = RNG[3200 + j]; u = (t*(1.2 + a[4]) + a[0]) % 1; th = a[1]*6.283; R_ = 1.3*u; out.append([0.1 + R_*math.cos(th), (1.55 if st_ == 'panel' else 2.3) + R_*math.sin(th) - 0.3*u*u, 0.1 + 0.6*a[2], 0.026*(1 - u) + .002, 1.0, 0.75, 0.3])
    if st_ == 'cabin':
        for j in range(40): a = RNG[3300 + j]; out.append([(a[0] - .5)*3.5 + 0.1*math.sin(t + j), 0.5 + 3*a[1] + 0.1*math.cos(t*0.8 + j), -1.5 + 2.5*a[2], 0.012, 0.8, 0.85, 1.0])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(tip=np.array([0.1, 1.6, 0.05]), pencil=np.array([0.0, 1.65, 0.2]))
IMPACTS = [(0.05, 1.0), (wt(1, 'nasa'), 0.9), (wt(1, 'pen'), 0.8), (wt(1, 'russia'), 0.9), (wt(2, 0), 0.8), (wt(3, 'every'), 0.7), (wt(4, 'nasa'), 0.7), (wt(5, '128'), 1.0), (wt(5, 'pencil'), 0.7), (wt(6, 'bro'), 0.9), (T_SNAP, 1.0), (wt(8, 'machines'), 1.0), (wt(9, 'burn'), 0.9),
  (wt(10, 'magic'), 0.8), (wt(11, 0), 1.0), (T_BALL, 1.0), (T_FAKE, 1.0), (wt(12, 'himself'), 0.9), (wt(13, 'under'), 0.8), (wt(14, 'same'), 1.0)]
GLITCH = [wt(1, 'russia'), T_SNAP, T_FAKE, wt(14, 'same')]
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
