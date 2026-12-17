"""Bacon breakfast ad trick (fix-chain, brand TLTY 2i). Sets: puppet, doctors, kitchen, factory, office, board, mail, choice, press, machine, exam, sneak, phone."""
import kit
from kit import *
HERO0 = ((0.0, 1.9, 4.4), (0.0, 1.75, 0.0), 54)
HERO = ((0.4, 1.9, 5.2), (0.0, 1.75, 0.0), 55)
SPEC = [
 (0, None, 'puppet', HERO0, HERO),
 (1, None, 'puppet', ((-1.3, 2.1, 3.6), (0.0, 1.2, 0.3), 52), ((-1.1, 2.0, 3.2), (0.0, 1.2, 0.3), 50)),
 (1, 'bacon', 'puppet', ((0.5, 1.7, 2.7), (0.0, 1.55, 0.3), 50), ((0.4, 1.7, 2.3), (0.0, 1.6, 0.3), 48)),
 (2, None, 'doctors', ((0.7, 1.9, 5.0), (0.0, 1.6, 0.0), 54), ((0.5, 1.8, 4.3), (0.0, 1.6, 0.0), 52)),
 (3, None, 'kitchen', ((0.9, 1.7, 4.4), (0.0, 1.2, 0.0), 52), ((0.7, 1.6, 3.9), (0.0, 1.2, 0.0), 50)),
 (3, 'toast', 'kitchen', ((-0.5, 1.8, 2.8), (0.0, 1.15, 0.4), 48), ((-0.4, 1.7, 2.5), (0.0, 1.15, 0.4), 46)),
 (4, None, 'factory', ((0.9, 1.8, 4.9), (0.0, 1.5, 0.0), 54), ((0.7, 1.7, 4.3), (0.0, 1.5, 0.0), 52)),
 (4, 'hated', 'factory', ((-0.3, 1.7, 3.1), (0.0, 1.5, 0.2), 50), ((-0.2, 1.7, 2.7), (0.0, 1.5, 0.2), 48)),
 (5, None, 'office', ((-0.9, 1.7, 4.5), (0.0, 1.4, 0.0), 52), ((-0.7, 1.7, 4.0), (0.0, 1.4, 0.0), 50)),
 (5, 'ad', 'office', ((0.5, 1.6, 3.1), (0.0, 1.75, 0.0), 52), ((0.4, 1.6, 2.7), (0.0, 1.8, 0.0), 50)),
 (6, None, 'board', ((0.9, 1.5, 5.6), (0.0, 2.0, 0.0), 54), ((0.7, 1.4, 5.0), (0.0, 2.0, 0.0), 54)),
 (6, 'not', 'board', ((-0.5, 1.4, 5.0), (0.0, 1.7, 0.0), 54), ((-0.4, 1.4, 4.5), (0.0, 1.6, 0.0), 54)),
 (7, None, 'mail', ((0.9, 1.8, 4.2), (0.0, 1.4, 0.0), 52), ((0.7, 1.7, 3.8), (0.0, 1.4, 0.0), 50)),
 (7, '5,000', 'mail', ((-0.8, 2.2, 4.9), (0.0, 1.8, 0.0), 56), ((-0.6, 2.2, 4.3), (0.0, 1.9, 0.0), 56)),
 (8, None, 'choice', ((-0.9, 1.9, 3.6), (-0.6, 1.2, 0.0), 50), ((-0.8, 1.8, 3.2), (-0.65, 1.2, 0.0), 48)),
 (8, 'small', 'choice', ((0.9, 1.8, 2.9), (0.7, 1.1, 0.0), 48), ((0.85, 1.7, 2.5), (0.72, 1.1, 0.0), 46)),
 (9, None, 'doctors', ((-0.8, 2.0, 4.8), (0.0, 1.6, 0.0), 54), ((-0.6, 1.9, 4.2), (0.0, 1.6, 0.0), 52)),
 (9, '4,500', 'doctors', ((0.2, 1.8, 3.6), (0.0, 1.7, 0.0), 54), ((0.1, 1.8, 3.2), (0.0, 1.7, 0.0), 54)),
 (10, None, 'press', ((0.9, 1.7, 4.7), (0.0, 1.5, 0.0), 54), ((0.7, 1.6, 4.1), (0.0, 1.5, 0.0), 52)),
 (10, 'health', 'press', ((-0.4, 1.5, 3.3), (-0.2, 1.5, 0.4), 50), ((-0.3, 1.5, 2.9), (-0.2, 1.5, 0.4), 48)),
 (11, None, 'machine', ((0.3, 1.7, 5.1), (0.0, 1.45, 0.0), 54), ((0.2, 1.6, 4.5), (0.0, 1.45, 0.0), 52)),
 (11, 'into', 'machine', ((1.5, 1.5, 3.5), (0.75, 1.1, 0.1), 50), ((1.35, 1.5, 3.1), (0.8, 1.1, 0.1), 48)),
 (12, None, 'exam', ((0.7, 1.7, 4.3), (0.0, 1.45, 0.0), 52), ((0.5, 1.6, 3.6), (0.0, 1.45, 0.0), 50)),
 (13, None, 'exam', ((0.1, 1.7, 2.6), (0.0, 1.62, 0.0), 44), ((0.1, 1.7, 2.2), (0.0, 1.64, 0.0), 40)),
 (14, None, 'sneak', ((0.0, 1.9, 3.9), (0.0, 1.3, 0.0), 50), ((0.0, 1.8, 3.5), (0.0, 1.3, 0.0), 48)),
 (14, 'ad', 'sneak', ((-0.6, 2.2, 3.3), (0.0, 1.35, 0.1), 50), ((-0.5, 2.1, 2.9), (0.0, 1.35, 0.1), 48)),
 (15, None, 'phone', ((0.8, 1.7, 4.8), (0.0, 1.6, 0.0), 54), ((0.6, 1.6, 4.2), (0.0, 1.6, 0.0), 52)),
 (15, 'ask', 'phone', ((-0.7, 1.6, 4.0), (0.0, 1.75, 0.0), 52), ((-0.5, 1.6, 3.5), (0.0, 1.8, 0.0), 50)),
 (16, None, 'puppet', ((0.0, 1.9, 5.2), (0.0, 1.6, 0.0), 54), ((0.0, 1.9, 4.8), (0.0, 1.6, 0.0), 54)),
 (16, 'chad', 'puppet', ((1.4, 1.9, 4.7), (0.0, 1.6, 0.0), 54), ((1.3, 1.9, 4.4), (0.0, 1.6, 0.0), 54)),
 (16, 'soyjak', 'puppet', ((-1.4, 1.9, 4.7), (0.0, 1.6, 0.0), 54), ((-1.3, 1.9, 4.4), (0.0, 1.6, 0.0), 54)),
 (17, None, 'puppet', ((-0.3, 1.9, 5.3), (0.0, 1.75, 0.0), 55), ((-0.1, 1.9, 5.2), (0.0, 1.75, 0.0), 55)),
 (17, 'hoped', 'puppet', HERO, HERO0),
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
T_BALL = wt(14, 'nope'); T_ADD = wt(14, 'added'); T_NOT = wt(6, 'not'); T_IDEA = wt(5, 'genius')
BGS = dict(puppet=(0.5, 0.2, 0.16), doctors=(0.35, 0.55, 0.58), kitchen=(0.55, 0.62, 0.5), factory=(0.25, 0.2, 0.2), office=(0.26, 0.2, 0.16), board=(0.45, 0.65, 0.88), mail=(0.3, 0.24, 0.2), choice=(0.2, 0.28, 0.42), press=(0.2, 0.2, 0.24), machine=(0.32, 0.24, 0.4), exam=(0.4, 0.58, 0.6), sneak=(0.16, 0.12, 0.2), phone=(0.14, 0.12, 0.24))
SH = dict(doctors=9.0)
FOG = (18.0, 70.0)
MEAT = (0.72, 0.13, 0.09); FAT = (0.97, 0.78, 0.62); YOLK = (1.0, 0.68, 0.05); COAT = (0.95, 0.96, 0.97); PLATE = (0.9, 0.93, 0.97)
def build(r):
    kit.build(r)
    def strip(z0, z1, dy):   # wavy ribbon, 1 unit long along x, centred
        V = []; n = 12
        P = lambda k, z, y: (k/n - 0.5, 0.055*math.sin(k/n*4*math.pi) + y, z + 0.02*math.sin(k*1.7))
        def quad(a, b, c, d):
            a, b, c, d = [np.array(p, float) for p in (a, b, c, d)]; nn = np.cross(b - a, c - a); nn /= np.linalg.norm(nn) + 1e-9
            for p in (a, b, c, a, c, d): V.append([*p, *nn])
        h = 0.022 + dy
        for k in range(n):
            quad(P(k, z0, h), P(k, z1, h), P(k+1, z1, h), P(k+1, z0, h)); quad(P(k, z0, -h), P(k+1, z0, -h), P(k+1, z1, -h), P(k, z1, -h))
            quad(P(k, z1, -h), P(k+1, z1, -h), P(k+1, z1, h), P(k, z1, h)); quad(P(k, z0, h), P(k+1, z0, h), P(k+1, z0, -h), P(k, z0, -h))
        return np.array(V, 'f4')
    r.mesh('bmeat', strip(-0.14, 0.14, 0.0)); r.mesh('bfat', strip(-0.085, -0.035, 0.006)); r.mesh('bfat2', strip(0.04, 0.075, 0.006)); r.mesh('brim', strip(0.125, 0.155, 0.005))
def bacon(r, I, m, s=1.0, em=0.1):   # strip lies flat along x
    Q = M(m, S(s))
    I.append(it(r, 'bmeat', Q, MEAT, spec=0.8, emis=em))
    for k in ('bfat', 'bfat2', 'brim'): I.append(it(r, k, Q, FAT, spec=0.6, emis=em))
def egg(r, I, p, s, t=0, face=False):
    I.append(it(r, 'cyl', M(T(*p), S(0.5*s, 0.06*s, 0.42*s)), WHITE, spec=0.8, emis=0.15)); I.append(it(r, 'cyl', M(T(p[0] + 0.22*s, p[1], p[2] + 0.16*s), S(0.3*s, 0.05*s, 0.26*s)), WHITE, spec=0.8, emis=0.15))
    I.append(it(r, 'sph', M(T(p[0], p[1] + 0.07*s, p[2]), S(0.2*s, 0.14*s, 0.2*s)), YOLK, spec=1.8, emis=0.2))
def plate(r, I, p, R_): I.append(it(r, 'cyl', M(T(*p), S(R_*0.65, 0.05, R_*0.65)), PLATE, spec=1.0)); I.append(it(r, 'cyl', M(T(p[0], p[1] + 0.04, p[2]), S(R_, 0.05, R_)), PLATE, spec=1.2)); I.append(it(r, 'cyl', M(T(p[0], p[1] + 0.07, p[2]), S(R_*0.78, 0.03, R_*0.78)), (0.75, 0.82, 0.92), spec=0.8))
def toast(r, I, m, s=1.0): Q = M(m, S(s)); I.append(it(r, 'box', M(Q, S(0.5, 0.5, 0.12)), (0.78, 0.5, 0.22))); I.append(it(r, 'box', M(Q, T(0, 0, 0.02), S(0.4, 0.4, 0.12)), (0.95, 0.78, 0.48)))
def mug(r, I, p, t, s=1.0):
    cyl(r, I, p, np.array(p) + np.array([0, 0.28*s, 0]), 0.13*s, WHITE, spec=1.0); cyl(r, I, np.array(p) + np.array([0, 0.27*s, 0]), np.array(p) + np.array([0, 0.29*s, 0]), 0.11*s, (0.2, 0.1, 0.05)); I.append(it(r, 'ring', M(T(p[0] + 0.16*s, p[1] + 0.14*s, p[2]), S(0.08*s)), WHITE))
    for q in range(3): u = (t*0.7 + q/3) % 1; sph(r, I, (p[0] + 0.05*math.sin(t*3 + q*2), p[1] + 0.35*s + 0.5*u, p[2]), 0.02 + 0.06*math.sin(math.pi*u), WHITE, alpha=0.35, order=2)
def adman(r, I, Pm, t, **kw):
    person(r, I, Pm, t, coat=(0.36, 0.1, 0.42), legs=(0.22, 0.07, 0.27), hat='bowler', hatcol=(0.22, 0.07, 0.27), beard=(0.16, 0.1, 0.08), **kw)
    I.append(it(r, 'cone', M(Pm, T(0, 1.15, 0.19), S(0.06, 0.28, 0.03)), GOLD, spec=1.0))
def doc(r, I, Pm, t, mirror=True, **kw):
    person(r, I, Pm, t, coat=COAT, legs=(0.3, 0.35, 0.42), **kw)
    if mirror: I.append(it(r, 'cyl', M(Pm, T(0, 1.83, 0.15), RX(math.pi/2 - 0.2), S(0.09, 0.03, 0.09)), (0.85, 0.9, 1.0), spec=2.0, emis=0.4)); I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0), S(0.188, 0.05, 0.185)), BLACK))
    I.append(it(r, 'ring', M(Pm, T(0, 1.3, 0.17), RX(0.15), S(0.13, 0.2, 0.3)), BLACK))
def checker(r, I, y=0.0):
    for i in range(10):
        for j in range(6): box(r, I, (-3.6 + 0.8*i, y - 0.04, -2.2 + 0.8*j), (0.8, 0.08, 0.8), (0.9, 0.86, 0.78) if (i + j) % 2 else (0.7, 0.16, 0.14), spec=0.5)
def puppet(r, I, t, s):
    room(r, I, (0.62, 0.2, 0.16), (0.3, 0.14, 0.1), z=-2.6); checker(r, I, 0.03)
    for q in range(12): a = q*math.pi/6 + t*0.4; I.append(it(r, 'cone', M(T(0, 2.0, -2.45), RZ(a), S(0.55, 5.0, 0.02)), (0.95, 0.62, 0.25), emis=0.35))
    for sx in (-1, 1): box(r, I, (sx*2.05, 2.2, -1.6), (0.9, 4.6, 0.3), (0.6, 0.05, 0.08)); [cyl(r, I, (sx*(1.7 + 0.25*q), 0, -1.42), (sx*(1.7 + 0.25*q), 4.5, -1.42), 0.08, (0.8, 0.08, 0.1)) for q in range(3)]
    box(r, I, (0, 0.45, 0.35), (2.6, 0.9, 1.3), WOOD); plate(r, I, (0, 0.92, 0.35), 0.95)
    egg(r, I, (-0.42, 1.03, 0.45), 0.85); egg(r, I, (0.42, 1.03, 0.5), 0.85)
    P = M(T(0, 0.55, -0.65), S(1.12)); sw = math.sin(t*6); hl = wp(P, (-0.62, 1.85 + 0.12*sw, 0.55)); hr = wp(P, (0.62, 1.85 - 0.12*sw, 0.55))
    adman(r, I, P, t, hands=[hl, hr], jaw=0.7 + 0.3*math.sin(t*9))
    for h in (hl, hr): box(r, I, h + np.array([0, 0.03, 0.08]), (0.55, 0.05, 0.07), DKWOOD); box(r, I, h + np.array([0, 0.03, 0.08]), (0.07, 0.05, 0.45), DKWOOD)
    for k, h in enumerate((hl, hr)):     # dancing bacon on strings
        c = np.array([(-0.5, 0.5)[k], 1.55 + 0.14*(sw if k == 0 else -sw), 0.55]); a = 1.35 + 0.25*math.sin(t*6 + k*2)
        m = M(T(*c), RZ(a if k == 0 else math.pi - a), RX(1.2)); bacon(r, I, m, 0.95, 0.15)
        for e in (-0.42, 0.0, 0.42): cyl(r, I, wp(m, (e*0.95, 0, 0)), h + np.array([e*0.5, 0.03, 0.08]), 0.008, WHITE, emis=0.5)
        for sx in (-1, 1): f = wp(m, (0.22, 0.07, sx*0.06)) if k == 0 else wp(m, (0.22, 0.07, sx*0.06)); sph(r, I, f + np.array([0, 0, 0.07]), 0.045, WHITE, emis=0.5); sph(r, I, f + np.array([0, 0, 0.11]), 0.022, BLACK)
def doctors(r, I, t, s):
    room(r, I, (0.45, 0.72, 0.74), (0.75, 0.78, 0.8), w=20, z=-3.6)
    for x in (-2.2, 0, 2.2): box(r, I, (x, 4.2, -3.4), (0.3, 1.0, 0.1), RED, emis=0.3); box(r, I, (x, 4.2, -3.38), (1.0, 0.3, 0.1), RED, emis=0.3)
    big = s == 9; t0 = wt(9, '4,500') if big else -9
    for q in range(17):
        row = 0 if q < 4 else (1 if q < 10 else 2); n = (4, 6, 7)[row]; c = q - (0, 4, 10)[row]; x = (c - (n - 1)/2)*(0.78, 0.74, 0.76)[row]; z = 0.7 - 1.0*row; y = 0.5*row
        if row: box(r, I, (x, y/2, z), (0.78, y, 0.95), (0.62, 0.68, 0.7))
        ph = q*1.7; on = t > t0 + 0.03*q; P = M(T(x, y + (0.09*abs(math.sin(t*9 + ph)) if on else 0), z), RY(0.15*math.sin(t*3 + ph)))
        hd = wp(P, (0.24, 1.95 if on else 1.1, 0.25)); doc(r, I, P, t, mirror=q % 3 != 2, hair=[(0.3, 0.2, 0.12), (0.8, 0.8, 0.8), (0.5, 0.3, 0.12), (0.12, 0.1, 0.1)][q % 4], hands=[None, hd], jaw=0.9 if on else 0.2, seed=q, beard=(0.75, 0.75, 0.75) if q % 5 == 1 else None)
        if on and big: box(r, I, hd + np.array([0, 0.3, 0.02]), (0.46, 0.36, 0.04), (0.2, 0.7, 0.3), emis=0.35, rot=RZ(0.15*math.sin(t*8 + q))); box(r, I, hd + np.array([-0.06, 0.26, 0.06]), (0.06, 0.14, 0.03), WHITE, rot=RZ(0.7), emis=0.5); box(r, I, hd + np.array([0.05, 0.32, 0.06]), (0.06, 0.26, 0.03), WHITE, rot=RZ(-0.6), emis=0.5)
        elif on and q < 10: bacon(r, I, M(T(*(hd + np.array([0, 0.28, 0.03]))), RZ(1.57 + 0.2*math.sin(t*8 + q)), RX(1.3)), 0.6)
def kitchen(r, I, t, s):
    room(r, I, (0.66, 0.74, 0.58), (0.55, 0.36, 0.22)); box(r, I, (1.1, 2.6, -2.95), (1.3, 1.5, 0.06), (0.65, 0.85, 1.0), emis=0.5); box(r, I, (1.1, 2.6, -2.9), (0.06, 1.5, 0.06), WHITE); box(r, I, (1.1, 2.6, -2.9), (1.3, 0.06, 0.06), WHITE)
    box(r, I, (-1.3, 0.8, -2.4), (1.4, 1.6, 0.8), (0.16, 0.16, 0.18), spec=1.0); cyl(r, I, (-1.6, 1.6, -2.4), (-1.6, 5, -2.4), 0.14, (0.2, 0.2, 0.22)); box(r, I, (-1.3, 0.7, -1.98), (0.8, 0.6, 0.04), (1.0, 0.5, 0.15), emis=0.5)
    box(r, I, (0, 0.72, 0.4), (2.6, 0.08, 1.2), WOOD); [cyl(r, I, (x, 0, z), (x, 0.7, z), 0.06, DKWOOD) for x in (-1.15, 1.15) for z in (0, 0.8)]
    for q, x in enumerate((-0.75, 0.0, 0.75)):
        P = M(T(x, 0.02 if q != 1 else -0.12, -0.45)); b = 0.5 + 0.5*math.sin(t*5 + q*2); hd = wp(P, (0.18, 1.2 + 0.25*b, 0.42))
        person(r, I, P, t, coat=[(0.4, 0.35, 0.3), (0.85, 0.5, 0.35), (0.35, 0.45, 0.6)][q], hair=[(0.2, 0.14, 0.1), (0.5, 0.3, 0.12), (0.75, 0.55, 0.25)][q], hands=[wp(P, (-0.25, 0.85, 0.5)), hd], jaw=0.8*(1 - b) if q != 2 else 0.2, skirt=q == 1)
        plate(r, I, (x, 0.77, 0.45), 0.26); toast(r, I, M(T(*(hd + np.array([0.0, 0.1, 0.06]))), RZ(0.2)), 0.5) if q != 2 else mug(r, I, hd + np.array([0, -0.05, 0.08]), t, 0.8)
        toast(r, I, M(T(x, 0.9, 0.45), RX(-1.2)), 0.5); mug(r, I, (x + 0.33, 0.77, 0.62), t + q, 0.75)
def factory(r, I, t, s):
    room(r, I, (0.4, 0.3, 0.28), (0.3, 0.28, 0.28)); u = pop(t, wt(4, 'hated') - 0.05)
    for q in range(6): cyl(r, I, (-2.75 + 1.1*q, 4.2, -1.8), (-2.75 + 1.1*q, 3.4, -1.8), 0.02, GREY); box(r, I, (-2.75 + 1.1*q, 3.0 + 0.04*math.sin(t*2 + q), -1.8), (0.7, 0.9, 0.35), (0.65, 0.16, 0.12), rot=RZ(0.08*math.sin(t*2 + q))); box(r, I, (-2.75 + 1.1*q, 3.0, -1.61), (0.5, 0.12, 0.03), FAT); box(r, I, (-2.75 + 1.1*q, 2.75, -1.61), (0.5, 0.08, 0.03), FAT)
    for q in range(10):
        x = -1.9 + 0.95*(q % 5); y = 0.35 + 0.7*(q//5); box(r, I, (x, y, -1.2), (0.85, 0.65, 0.7), WOOD); [bacon(r, I, M(T(x, y + 0.36 + 0.05*k, -1.15 + 0.1*k), RY(0.2*k + q)), 0.8) for k in range(2 if q > 4 else 0)]
    sh = 0.05*math.sin(t*50)*u; st_ = abs(math.sin(t*10))*u; P = M(T(sh, 0.12*st_, 0.3))
    person(r, I, P, t, coat=(0.2, 0.22, 0.28), hat='bowler', beard=(0.5, 0.5, 0.5), wide=1.35, cheer=u > 0.5, hands=None if u > 0.5 else [wp(P, (-0.3, 1.0, 0.35)), wp(P, (0.3, 1.0, 0.35))], jaw=0.3 + 0.9*u)
    if u > 0.3:
        for sx in (-1, 1): v = (t*2.2) % 1; [sph(r, I, (sx*(0.28 + 0.5*((v + k*.33) % 1)), 1.75 + 0.35*((v + k*.33) % 1) , 0.3), 0.05 + 0.12*((v + k*.33) % 1), WHITE, alpha=0.6, emis=0.4, order=2) for k in range(3)]
def office(r, I, t, s):
    room(r, I, (0.42, 0.3, 0.22), (0.28, 0.17, 0.1)); u = pop(t, T_IDEA - 0.05)
    for q in range(6): box(r, I, (-1.9 + 0.75*(q % 3), 2.3 + 0.95*(q//3), -2.9), (0.6, 0.78, 0.04), [(0.9, 0.35, 0.2), (0.25, 0.5, 0.7), CREAM][q % 3]); box(r, I, (-1.9 + 0.75*(q % 3), 2.3 + 0.95*(q//3), -2.86), (0.35, 0.3, 0.03), [GOLD, WHITE, RED][q % 3])
    box(r, I, (1.5, 2.6, -2.95), (1.4, 1.9, 0.05), (0.45, 0.6, 0.85), emis=0.5); [box(r, I, (0.95 + 0.28*q, 1.9 + 0.2*(q*7 % 5), -2.92), (0.24, 0.9 + 0.4*(q*7 % 5), 0.04), (0.2, 0.22, 0.32)) for q in range(5)]
    box(r, I, (0, 0.5, 0.45), (2.6, 1.0, 0.9), DKWOOD); box(r, I, (0, 1.03, 0.45), (2.7, 0.06, 1.0), WOOD); P = M(T(0, 0.12, -0.4)); adman(r, I, P, t, hands=[wp(P, (-0.4, 1.05, 0.8)), wp(P, (0.35, 1.95 if u > 0.4 else 1.45, 0.3))], jaw=0.3 + 0.7*u, lean=0.04*math.sin(t*6))
    for q in range(3): bacon(r, I, M(T(-0.55 + 0.1*q, 1.1 + 0.04*q, 0.55), RY(0.2 + 0.2*q)), 0.7)
    cyl(r, I, (0.85, 1.05, 0.5), (0.85, 1.4, 0.5), 0.05, BLACK); sph(r, I, (0.85, 1.44, 0.5), (0.14, 0.05, 0.06), BLACK)   # old phone
    if u > 0.05:
        sph(r, I, (0, 2.62, -0.2), 0.27*u, (1, 0.92, 0.4), emis=1.0); cyl(r, I, (0, 2.22, -0.2), (0, 2.38, -0.2), 0.11*u, GREY)
        for q in range(10): a = q*0.628 + t; e = np.array([math.cos(a), math.sin(a), 0]); cyl(r, I, np.array([0, 2.62, -0.2]) + e*0.38, np.array([0, 2.62, -0.2]) + e*(0.5 + 0.07*math.sin(t*12 + q)), 0.025, (1, 0.9, 0.3), emis=1.0)
def board(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.46, 0.5, 0.42)); box(r, I, (0, 0.01, 2.6), (40, 0.04, 2.2), (0.3, 0.3, 0.33))
    for q in range(7): box(r, I, (-7 + 2.4*q, 2.4, -6), (2.1, 4.8 + 1.6*(q*5 % 3), 2), [(0.62, 0.42, 0.34), (0.55, 0.5, 0.45), (0.45, 0.35, 0.35)][q % 3], mat=6)
    f = ss(T_NOT - 0.02, T_NOT + 0.3, t) if t > T_NOT - 0.02 else 0; f = f*f; m = M(T(0, 0.0, -0.1), RX(-1.35*f + 0.02*math.sin(t*3)))
    J = []
    for x in (-1.1, 1.1): cyl(r, J, (x, 0, 0), (x, 1.4, 0), 0.08, DKWOOD)
    box(r, J, (0, 2.4, 0), (3.2, 2.2, 0.12), WHITE); box(r, J, (0, 2.4, 0.07), (3.0, 2.0, 0.05), (1.0, 0.8, 0.3))
    for k in range(3): bacon(r, J, M(T(0.1, 3.0 - 0.5*k, 0.2), RZ(0.12), RX(1.4)), 2.2)
    for x in J: x['model'] = m @ x['model']
    I.extend(J)
    for q, x in enumerate((-1.5, 1.45, 1.95)): person(r, I, M(T(x, 0, 1.3 + 0.2*q), RY(math.pi if t < T_NOT else 0.3)), t, coat=[(0.3, 0.35, 0.5), (0.6, 0.35, 0.4), (0.4, 0.4, 0.3)][q], hat='bowler' if q != 1 else None, skirt=q == 1, cheer=t > T_NOT, jaw=0.9)
def letter(r, I, m, s=1.0): Q = M(m, S(s)); I.append(it(r, 'box', M(Q, S(0.5, 0.32, 0.025)), CREAM, emis=0.2)); I.append(it(r, 'box', M(Q, T(0, 0.06, 0.014), RZ(0.785), S(0.22, 0.22, 0.012)), (0.82, 0.76, 0.62))); I.append(it(r, 'sph', M(Q, T(0, -0.02, 0.02), S(0.04, 0.04, 0.02)), RED))
def mail(r, I, t, s):
    room(r, I, (0.48, 0.4, 0.34), (0.36, 0.24, 0.16)); box(r, I, (0, 0.5, 0.35), (2.2, 1.0, 0.9), DKWOOD); box(r, I, (-1.6, 2.5, -2.9), (0.9, 1.2, 0.05), WHITE); box(r, I, (-1.6, 2.5, -2.86), (0.2, 0.7, 0.04), RED); box(r, I, (-1.6, 2.5, -2.86), (0.6, 0.2, 0.04), RED)
    P = M(T(0, 0.1, -0.45)); h = wp(P, (0.3, 1.25 + 0.2*math.sin(t*16), 0.75)); doc(r, I, P, t, hair=(0.8, 0.8, 0.82), beard=(0.8, 0.8, 0.82), hands=[wp(P, (-0.35, 1.1 + 0.15*math.sin(t*16 + 2), 0.7)), h], jaw=0.5)
    for q in range(14): letter(r, I, M(T((-0.8, 0.8)[q % 2], 1.04 + 0.035*(q//2), 0.4), RX(-1.57), RZ(0.3*RNG[q][0])), 0.9)
    k = ss(wt(7, '5,000') - 0.2, wt(7, '5,000') + 0.4, t); n = int(14 + 56*k)
    for j in range(n):
        a = RNG[700 + j]; u = (t*(0.45 + 0.3*a[0]) + a[1]) % 1; th = a[2]*6.283; R_ = 0.3 + 2.4*u; letter(r, I, M(T(R_*math.cos(th), 1.3 + 2.8*u + 0.3*math.sin(5*u + j), -0.2 + 1.3*u*math.sin(th)), RY(t*3 + j), RX(t*2 + j), RZ(j)), 0.75)
    adman(r, I, M(T(1.2, 0, -0.7), RY(-0.5)), t, jaw=0.5, arms=0.5)
def choice(r, I, t, s, dark=False):
    room(r, I, (0.24, 0.34, 0.5), (0.2, 0.22, 0.32)); 
    for sx, w in ((-1, 0.8), (1, 0.5)): cyl(r, I, (sx*0.7, 0, 0), (sx*0.7, 0.85, 0), w*0.6, (0.9, 0.9, 0.92)); cyl(r, I, (sx*0.7, 0.82, 0), (sx*0.7, 0.88, 0), w*0.75, GOLD, spec=1.2)
    for x in (-0.7, 0.7): I.append(it(r, 'cone', M(T(x, 4.6, -0.1), S(0.85, -4.0, 0.85)), (1, 0.95, 0.75), alpha=0.13, emis=1.0, order=2))
    y = 0.9; plate(r, I, (-0.7, y, 0), 0.6); egg(r, I, (-0.9, y + 0.1, 0.12), 0.6); egg(r, I, (-0.52, y + 0.1, 0.2), 0.6)
    for k in range(4): toast(r, I, M(T(-0.72, y + 0.17 + 0.09*k, -0.22), RX(-1.5), RZ(0.3*k)), 0.75)
    for k in range(3): I.append(it(r, 'cyl', M(T(-0.35 + 0.06*k, y + 0.12 + 0.07*k, -0.15), S(0.22, 0.07, 0.22)), (0.82, 0.52, 0.22))); 
    mug(r, I, (-1.12, y - 0.02, 0.3), t, 0.8); sph(r, I, (-0.7, y + 0.66, -0.2), (0.1, 0.06, 0.1), YOLK)
    b = 0.03*math.sin(t*8); plate(r, I, (0.7, y, 0), 0.34); toast(r, I, M(T(0.7, y + 0.22 + b, 0.05), RY(0.4*math.sin(t*3))), 0.5)
def press(r, I, t, s):
    room(r, I, (0.32, 0.32, 0.38), (0.28, 0.26, 0.26))
    for k, (x, y) in enumerate([(-0.9, 2.5), (0.2, 2.9), (1.3, 2.5), (-0.35, 1.75), (0.75, 1.75)]):
        I.append(it(r, 'cyl', M(T(x, y, -1.5), RX(math.pi/2), RY(t*7*(1 if k % 2 else -1)), S(0.5, 1.1, 0.5)), (0.5, 0.52, 0.58), spec=1.5)); a = t*7*(1 if k % 2 else -1)
        for q in range(4): sph(r, I, (x + 0.32*math.cos(a + q*1.57), y + 0.32*math.sin(a + q*1.57), -0.36), 0.07, GOLD)
    box(r, I, (0.2, 0.6, -1.5), (3.8, 1.2, 1.3), (0.35, 0.16, 0.14), spec=0.8)
    for j in range(9): u = (t*0.9 + j/9) % 1; x = -2.6 + 5.2*u; box(r, I, (x, 1.27 + 0.03*math.sin(j*2 + t*9), -0.75), (0.48, 0.03, 0.4), (0.95, 0.93, 0.86)); box(r, I, (x, 1.29 + 0.03*math.sin(j*2 + t*9), -0.75), (0.38, 0.03, 0.06), BLACK)
    P = M(T(-0.2, 0.04*abs(math.sin(t*9)), 0.5), S(0.88)); c = wp(P, (0.05, 2.25, 0.25)); person(r, I, P, t, coat=(0.5, 0.42, 0.3), hat='cap', hatcol=(0.45, 0.38, 0.26), hands=[c + np.array([-0.38, -0.2, 0]), c + np.array([0.38, -0.2, 0])], jaw=1.0)
    w = RZ(0.08*math.sin(t*7)); m = M(T(*(c + np.array([0, 0.12, 0.04]))), w); I.append(it(r, 'box', M(m, S(1.0, 0.75, 0.04)), (0.96, 0.94, 0.86), emis=0.2)); I.append(it(r, 'box', M(m, T(0, 0.27, 0.025), S(0.88, 0.12, 0.02)), BLACK))
    egg(r, I, (0, -50, 0), 0.1); I.append(it(r, 'cyl', M(m, T(-0.22, -0.08, 0.025), RX(math.pi/2), S(0.2, 0.02, 0.2)), (0.55, 0.55, 0.55))); I.append(it(r, 'sph', M(m, T(-0.22, -0.08, 0.05), S(0.08, 0.08, 0.02)), (0.25, 0.25, 0.25)))
    for k in range(5): I.append(it(r, 'box', M(m, T(0.23, 0.1 - 0.09*k, 0.025), S(0.38, 0.03, 0.02)), (0.35, 0.35, 0.35)))
    for q, x in enumerate((1.25, -1.5)): person(r, I, M(T(x, 0, 0.2), RY(-0.7 if q == 0 else 0.7)), t, coat=[(0.25, 0.3, 0.45), (0.6, 0.35, 0.45)][q], hat='bowler' if q == 0 else None, skirt=q == 1, jaw=0.9, arms=0.4)
def machine(r, I, t, s):
    room(r, I, (0.42, 0.32, 0.55), (0.26, 0.2, 0.32)); j_ = 0.02*math.sin(t*60)
    box(r, I, (j_, 1.1, -0.4), (1.5, 1.7, 1.1), (0.2, 0.6, 0.65), spec=1.2); box(r, I, (j_, 1.1, 0.17), (1.2, 0.5, 0.05), (0.1, 0.3, 0.35)); box(r, I, (0, 0.15, -0.4), (1.8, 0.3, 1.3), (0.25, 0.25, 0.3))
    for q in range(4): sph(r, I, (-0.45 + 0.3*q + j_, 1.1, 0.22), 0.09, [RED, YOLK, GREEN, (0.3, 0.6, 1)][q], emis=1.0 if (int(t*10) + q) % 4 == 0 else 0.25)
    I.append(it(r, 'cone', M(T(-0.35 + j_, 1.95, -0.4), S(0.55, 0.65, 0.55)), GOLD, spec=1.4)); cyl(r, I, (0.4, 1.9, -0.5), (0.4, 2.6, -0.5), 0.1, GREY)
    for q in range(4): u = (t*0.9 + q/4) % 1; sph(r, I, (0.4 + 0.15*math.sin(q + t), 2.6 + 1.0*u, -0.5), 0.08 + 0.2*u, WHITE, alpha=0.5, order=2)
    for q in range(7): u = (t*0.8 + q/7) % 1; box(r, I, (-0.35 + 0.35*math.sin(q*2)*(1 - u), 4.2 - 1.8*u, -0.35), (0.36, 0.46, 0.02), WHITE, rot=RZ(t*3 + q), emis=0.2)
    box(r, I, (1.3, 0.75, -0.1), (1.6, 0.1, 0.8), (0.2, 0.2, 0.22)); [cyl(r, I, (x, 0, -0.1), (x, 0.72, -0.1), 0.06, GREY) for x in (0.8, 1.9)]
    for q in range(5): u = (t*0.7 + q/5) % 1; bacon(r, I, M(T(0.75 + 1.35*u, 0.88 + 0.06*abs(math.sin(u*20)), 0.02), RY(1.2 + 0.2*q)), 0.75, 0.2)
    heap_ = [(0.95, 0.12, 0.75), (1.2, 0.2, 0.7), (1.05, 0.28, 0.78), (1.35, 0.1, 0.82)]; [bacon(r, I, M(T(*p), RY(k)), 0.8) for k, p in enumerate(heap_)]
    P = M(T(-1.25, 0, 0.25), RY(0.6)); adman(r, I, P, t, jaw=0.9, hands=[None, np.array([-0.78, 1.45 + 0.2*math.sin(t*12), 0.15])]); sph(r, I, (-0.78, 1.45 + 0.2*math.sin(t*12), 0.15), 0.09, RED); cyl(r, I, (-0.74, 1.0, 0.0), (-0.78, 1.45 + 0.2*math.sin(t*12), 0.12), 0.035, GREY)
def exam(r, I, t, s):
    room(r, I, (0.5, 0.74, 0.76), (0.7, 0.74, 0.76)); box(r, I, (1.5, 2.6, -2.9), (0.9, 1.4, 0.05), WHITE); [box(r, I, (1.5, 3.0 - 0.25*k, -2.86), (0.55 - 0.1*k, 0.09, 0.02), BLACK) for k in range(4)]
    box(r, I, (-1.5, 2.4, -2.8), (1.0, 1.6, 0.4), WHITE); [cyl(r, I, (-1.8 + 0.3*(q % 3), 2.0 + 0.65*(q//3), -2.5), (-1.8 + 0.3*(q % 3), 2.35 + 0.65*(q//3), -2.5), 0.09, [(0.3, 0.6, 0.8), RED, (0.5, 0.35, 0.2)][q % 3], spec=1.2) for q in range(6)]
    b = np.array([-0.3, 1.72 + 0.03*math.sin(t*4), 0.62]); P = M(T(0.15, 0, 0), RY(-0.35)); doc(r, I, P, t, hair=(0.5, 0.3, 0.14), hands=[b + np.array([-0.05, -0.28, -0.05]), wp(P, (0.35, 1.45, 0.5))], jaw=0.9 if s == 13 else 0.3, lean=0.1)
    bacon(r, I, M(T(*b), RZ(1.5 + 0.1*math.sin(t*5)), RX(1.25)), 0.75, 0.2)
    if s == 12:
        for q, x in enumerate((-1.45, 1.35)): P2 = M(T(x, 0, -0.6), RY(0.5 if q == 0 else -0.5)); doc(r, I, P2, t, hair=(0.75, 0.75, 0.75) if q else (0.15, 0.1, 0.1), jaw=0.7, hands=[None, wp(P2, (0.2, 1.7, 0.4))]); bacon(r, I, M(T(*(wp(P2, (0.2, 1.95, 0.45)))), RZ(1.5), RX(1.25)), 0.6)
def sneak(r, I, t, s):
    room(r, I, (0.22, 0.16, 0.3), (0.2, 0.14, 0.2)); I.append(it(r, 'cone', M(T(0, 4.8, 0.1), S(1.3, -4.4, 1.3)), (1, 0.95, 0.75), alpha=0.13, emis=1.0, order=2))
    box(r, I, (0, 0.45, 0.3), (2.2, 0.9, 1.1), DKWOOD); box(r, I, (0, 0.92, 0.3), (2.3, 0.06, 1.2), WHITE); plate(r, I, (0, 0.96, 0.35), 0.62); egg(r, I, (-0.2, 1.06, 0.4), 0.55); toast(r, I, M(T(0.2, 1.2, 0.1), RX(-0.5)), 0.7)
    u = ss(T_ADD - 0.55, T_ADD + 0.05, t); P = M(T(0, 0.1, -0.6), RZ(0.05*math.sin(t*5))); c = np.array([0.15, 2.15 - 0.95*u, 0.15 + 0.35*u]); adman(r, I, P, t, hands=[wp(P, (-0.45, 1.15, 0.5)), c + np.array([0.3, 0.12, -0.05])], jaw=0.5, lean=0.18*u)
    for k in range(3): bacon(r, I, M(T(*(c + np.array([0, 0.05*k, 0.06*k]))), RY(0.15*k), RZ(0.3*(1 - u)*math.sin(t*8 + k))), 0.85, 0.25)
    for sx in (-1, 1): P2 = M(T(sx*1.45, 0, 0.1), RY(-sx*0.5 + sx*2.2)); doc(r, I, P2, t, arms=0.2)
    if t > T_ADD: v = t - T_ADD; [sph(r, I, (0.15 + v*1.6*math.cos(q*.7), 1.25 + 0.5*abs(math.sin(q)) + v*0.5, 0.5 + v*0.8*math.sin(q*.7)), max(0.005, 0.07 - 0.1*v), GOLD, emis=0.9) for q in range(9)]
def phone(r, I, t, s):
    room(r, I, (0.2, 0.17, 0.36), (0.16, 0.14, 0.26)); box(r, I, (0.0, 1.95, -0.7), (1.9, 3.5, 0.18), BLACK, spec=1.5); box(r, I, (0.0, 1.95, -0.6), (1.72, 3.25, 0.03), (0.35, 0.65, 0.85), emis=0.55)
    P = M(T(0, 0.75, -0.42), S(0.95, 0.95, 0.45)); doc(r, I, P, t, hair=(0.3, 0.2, 0.12), jaw=0.4 + 0.5*abs(math.sin(t*11)), hands=[None, wp(P, (0.42, 1.55 + 0.05*math.sin(t*9), 0.6))]); cyl(r, I, wp(P, (0.42, 1.65, 0.65)), wp(P, (0.42, 2.0, 0.65)), 0.11, (0.2, 0.75, 0.35), spec=1.2, emis=0.2)
    for q in range(5): u = (t*0.6 + q/5) % 1; sph(r, I, (0.68 + 0.08*math.sin(t*4 + q), 0.6 + 2.2*u, -0.4), 0.09*math.sin(math.pi*u) + .004, (1, 0.25, 0.4), emis=0.7)
    if s == 15:
        u = pop(t, wt(15, 'ask')); adman(r, I, M(T(1.45, -1.9 + 1.9*u, -0.3), RY(-0.6)), t, jaw=0.6, hands=None, arms=0.3) if u > 0.02 else None
        if u > 0.3: cyl(r, I, (1.2, 1.15, 0.1), (0.5, 1.1, -0.1), 0.015, WHITE)
    P = M(T(-0.95, 0, 0.8), RY(2.5)); person(r, I, P, t, coat=(0.95, 0.6, 0.2), legs=(0.2, 0.3, 0.5), hair=(0.25, 0.15, 0.1), jaw=0.2, hands=[None, wp(P, (0.15, 1.5, 0.3))])
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ == 'puppet':
        for j in range(70): a = RNG[1500 + j]; u = (t*(0.3 + 0.3*a[0]) + a[1]) % 1; out.append([(a[2] - .5)*2.0, 1.1 + 1.6*u, 0.1 + 0.6*a[3], 0.03*math.sin(math.pi*u) + .003, 1.0, 0.85, 0.5])
        for j in range(60): a = RNG[1600 + j]; u = (t*1.6 + a[0]) % 1; th = a[1]*6.283; out.append([(0.2 + 0.9*u)*math.cos(th), 1.05 + 1.1*u*a[2] - 1.2*u*u*a[2], 0.45 + 0.6*u*math.sin(th), 0.018, 1.0, 0.8, 0.3])
    if st_ in ('doctors', 'sneak'):
        for j in range(80): a = RNG[1700 + j]; u = (t*0.35 + a[0]) % 1; out.append([(a[1] - .5)*6, 4.6*(1 - u), -2 + 3.5*a[2], 0.025, *[(1, 0.5, 0.4), (1, 1, 1), (1, 0.85, 0.3)][j % 3]])
    if st_ == 'board' and t > T_NOT + 0.25:
        u = t - T_NOT - 0.25
        for j in range(140): a = RNG[1800 + j]; th = a[0]*6.283; v = 0.8 + 2.6*a[1]; out.append([v*u*math.cos(th)*1.4, 0.1 + 1.6*a[2]*u, -1.6 + v*u*math.sin(th), 0.12 + 0.15*u, 0.75, 0.7, 0.6])
    if st_ in ('factory', 'press', 'machine'):
        for j in range(60): a = RNG[1900 + j]; u = (t*0.25 + a[0]) % 1; out.append([(a[1] - .5)*5, 4*u, -1.5 + 2.5*a[2], 0.016, 1.0, 0.85, 0.6])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(chute=np.array([1.2, 1.0, 0.1]), small=np.array([0.7, 1.15, 0.05]), toast=np.array([0.0, 0.95, 0.5]))
IMPACTS = [(0.05, 1.0), (wt(1, 'your'), 0.8), (wt(1, 'bacon'), 1.0), (wt(2, 'thousands'), 0.8), (wt(3, 'toast'), 0.7), (wt(4, 'hated'), 1.0), (wt(5, 'ad'), 0.7), (T_IDEA, 0.9), (T_NOT + 0.25, 1.0), (wt(7, '5,000'), 0.9), (wt(8, 'big'), 0.7), (wt(8, 'small'), 0.7), (wt(9, '4,500'), 1.0),
  (wt(10, 'health'), 0.8), (wt(11, 'bro'), 0.8), (wt(11, 'bacon'), 0.8), (wt(12, 'picked'), 0.6), (wt(13, 0), 1.0), (T_BALL, 1.0), (T_ADD, 1.0), (wt(15, 'ask'), 0.8)]
GLITCH = [wt(1, 'bacon'), T_NOT, T_BALL, wt(15, 'ask')]
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
