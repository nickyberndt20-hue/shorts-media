"""The iron maiden is a fake (fact-or-fake, brand TLTY 2i). No people inside, no gore: only a watermelon gets locked in. Sets: dungeon, museum, demo, desk, archive, forge, living, fair, castle, gents."""
import kit
from kit import *
HERO0 = ((0.0, 1.9, 4.3), (0.0, 2.02, 0.0), 54)
HERO = ((0.4, 1.9, 5.2), (0.0, 2.02, 0.0), 55)
SPEC = [
 (0, None, 'dungeon', HERO0, HERO),
 (1, None, 'dungeon', ((-1.5, 1.4, 3.9), (0.0, 1.55, 0.0), 52), ((-1.3, 1.4, 3.4), (0.0, 1.55, 0.0), 50)),
 (1, 'box', 'dungeon', ((0.3, 2.2, 2.6), (0.0, 2.1, 0.2), 48), ((0.25, 2.25, 2.1), (0.0, 2.2, 0.2), 46)),
 (2, None, 'museum', ((0.8, 1.7, 5.2), (0.0, 1.6, 0.0), 52), ((0.6, 1.6, 4.5), (0.0, 1.6, 0.0), 50)),
 (3, None, 'demo', ((0.9, 1.6, 4.4), (0.0, 1.45, 0.0), 52), ((0.7, 1.5, 3.9), (0.0, 1.45, 0.0), 50)),
 (3, 'spikes', 'demo', ((-0.5, 1.5, 3.4), (0.0, 1.45, 0.0), 50), ((-0.4, 1.5, 3.0), (0.0, 1.45, 0.0), 48)),
 (3, 'fact', 'demo', ((0.0, 1.7, 4.6), (0.0, 1.6, 0.0), 52), ((0.0, 1.7, 4.1), (0.0, 1.6, 0.0), 50)),
 (4, None, 'desk', ((0.8, 1.7, 3.9), (0.0, 1.35, 0.0), 50), ((0.6, 1.65, 3.5), (0.0, 1.35, 0.0), 48)),
 (4, 'german', 'desk', ((-0.9, 1.9, 2.9), (0.0, 1.3, 0.2), 48), ((-0.8, 1.8, 2.6), (0.0, 1.3, 0.2), 46)),
 (4, 'probably', 'desk', ((0.3, 1.5, 3.2), (0.0, 1.75, 0.0), 54), ((0.2, 1.5, 2.9), (0.0, 1.75, 0.0), 54)),
 (5, None, 'desk', ((0.9, 2.4, 2.9), (0.0, 1.2, 0.3), 48), ((0.7, 2.3, 2.6), (0.0, 1.2, 0.3), 46)),
 (5, 'zero', 'archive', ((0.6, 1.7, 4.6), (0.0, 1.5, 0.0), 52), ((0.4, 1.6, 3.9), (0.0, 1.5, 0.0), 50)),
 (6, None, 'archive', ((-0.6, 1.5, 3.2), (0.0, 1.55, 0.2), 48), ((-0.5, 1.5, 2.9), (0.0, 1.55, 0.2), 46)),
 (6, 'not', 'forge', ((1.0, 1.8, 4.8), (0.0, 1.45, 0.0), 54), ((0.8, 1.7, 4.2), (0.0, 1.45, 0.0), 52)),
 (7, None, 'forge', ((-1.0, 1.6, 4.2), (0.0, 1.45, 0.0), 52), ((-0.8, 1.5, 3.7), (0.0, 1.45, 0.0), 50)),
 (7, 'people', 'forge', ((1.4, 1.4, 3.4), (0.2, 1.4, 0.1), 50), ((1.2, 1.4, 3.0), (0.2, 1.4, 0.1), 48)),
 (8, None, 'living', ((0.4, 1.6, 4.9), (0.0, 1.35, 0.0), 54), ((0.3, 1.5, 4.4), (0.0, 1.35, 0.0), 52)),
 (8, 'into', 'living', ((-0.7, 1.5, 3.6), (0.1, 1.4, 0.0), 50), ((-0.6, 1.5, 3.2), (0.1, 1.4, 0.0), 48)),
 (9, None, 'fair', ((0.9, 1.4, 5.8), (0.0, 1.9, 0.0), 54), ((0.7, 1.4, 5.1), (0.0, 1.9, 0.0), 52)),
 (9, 'america', 'fair', ((-0.7, 1.3, 4.6), (0.0, 2.0, 0.0), 52), ((-0.5, 1.3, 4.1), (0.0, 2.0, 0.0), 52)),
 (10, None, 'castle', ((0.8, 1.7, 4.6), (0.0, 1.35, 0.0), 52), ((0.6, 1.6, 3.9), (0.0, 1.35, 0.0), 50)),
 (11, None, 'castle', ((0.1, 2.05, 2.7), (0.0, 1.6, 0.0), 44), ((0.1, 2.05, 2.3), (0.0, 1.62, 0.0), 40)),
 (12, None, 'castle', ((-0.5, 2.3, 3.2), (0.0, 0.95, 0.6), 48), ((-0.4, 2.2, 2.9), (0.0, 0.95, 0.6), 46)),
 (12, 'fake', 'demo', ((0.0, 1.6, 3.8), (0.0, 1.55, 0.0), 50), ((0.0, 1.6, 3.4), (0.0, 1.55, 0.0), 48)),
 (13, None, 'gents', ((0.5, 1.6, 4.9), (0.0, 1.35, 0.0), 54), ((0.4, 1.5, 4.4), (0.0, 1.35, 0.0), 52)),
 (13, 'look', 'gents', ((-0.8, 1.5, 4.0), (0.1, 1.3, 0.0), 52), ((-0.7, 1.5, 3.6), (0.1, 1.3, 0.0), 50)),
 (14, None, 'dungeon', ((0.0, 1.7, 5.2), (0.0, 1.5, 0.0), 54), ((0.0, 1.7, 4.8), (0.0, 1.5, 0.0), 54)),
 (14, 'chad', 'dungeon', ((1.5, 1.7, 4.7), (0.0, 1.5, 0.0), 54), ((1.4, 1.7, 4.4), (0.0, 1.5, 0.0), 54)),
 (14, 'soyjak', 'dungeon', ((-1.5, 1.7, 4.7), (0.0, 1.5, 0.0), 54), ((-1.4, 1.7, 4.4), (0.0, 1.5, 0.0), 54)),
 (15, None, 'dungeon', ((-0.3, 1.9, 5.3), (0.0, 2.02, 0.0), 55), ((-0.1, 1.9, 5.2), (0.0, 2.02, 0.0), 55)),
 (15, 'hoped', 'dungeon', HERO, HERO0),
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
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
T_BALL = wt(12, 'nope'); T_SHUT = wt(3, 'shut'); T_FAKE = wt(12, 'fake')
BGS = dict(dungeon=(0.1, 0.07, 0.1), museum=(0.3, 0.3, 0.38), demo=(0.22, 0.1, 0.14), desk=(0.2, 0.13, 0.09), archive=(0.16, 0.14, 0.18), forge=(0.18, 0.1, 0.07), living=(0.4, 0.45, 0.42), fair=(0.45, 0.65, 0.88), castle=(0.1, 0.12, 0.2), gents=(0.5, 0.62, 0.75))
SH = {}
FOG = (18.0, 70.0)
IRON = (0.42, 0.44, 0.5); DKIRON = (0.24, 0.25, 0.3); STN = (0.4, 0.38, 0.42)
def build(r): kit.build(r)
def maiden(r, I, m, t, op=0.0, melon=False, mood=0.0):   # cabinet with a face, two doors, spikes; op 0 = shut, 1 = wide open
    J = []
    box(r, J, (0, 0.09, 0), (1.5, 0.18, 1.1), DKIRON, spec=0.8); box(r, J, (0, 1.05, -0.42), (1.3, 1.8, 0.1), DKIRON, spec=0.6)
    for sx in (-1, 1): box(r, J, (sx*0.64, 1.05, -0.12), (0.1, 1.8, 0.66), IRON, spec=1.0)
    J.append(it(r, 'cyl', M(T(0, 1.94, -0.05), S(0.78, 0.14, 0.58)), IRON, spec=1.0)); J.append(it(r, 'cone', M(T(0, 2.55, -0.05), S(0.66, -0.5, 0.5)), DKIRON, spec=1.0))
    J.append(it(r, 'sph', M(T(0, 2.42, 0.02), S(0.36, 0.4, 0.34)), IRON, spec=1.2)); J.append(it(r, 'cyl', M(T(0, 2.64, 0), S(0.42, 0.08, 0.4)), DKIRON, spec=1.0)); J.append(it(r, 'cone', M(T(0, 3.02, 0), S(0.34, -0.34, 0.32)), DKIRON, spec=1.0)); sph(r, J, (0, 3.05, 0), 0.07, GOLD, spec=1.4)
    for sx in (-1, 1):
        J.append(it(r, 'sph', M(T(sx*0.13, 2.47, 0.3), RZ(-sx*0.25*mood), S(0.085, 0.05 + 0.02*mood, 0.04)), (1.0, 0.75, 0.2) if mood > 0.5 else BLACK, emis=1.0 if mood > 0.5 else 0.0)); box(r, J, (sx*0.14, 2.57, 0.31), (0.17, 0.035, 0.05), DKIRON, rot=RZ(sx*(0.35*mood)))
    box(r, J, (0, 2.28, 0.32), (0.2, 0.035, 0.05), BLACK); J.append(it(r, 'cone', M(T(0, 2.47, 0.33), S(0.045, -0.1, 0.06)), DKIRON))
    for y in (0.5, 0.95, 1.4):
        for x in (-0.4, -0.13, 0.13, 0.4): spike(r, J, (x, y, -0.37), (x, y, -0.14), 0.045, (0.75, 0.77, 0.82), spec=1.6)
    if melon:
        sph(r, J, (0, 1.02, -0.02), (0.34, 0.42, 0.22), (0.2, 0.55, 0.2)); box(r, J, (0, 0.4, -0.02), (0.4, 0.42, 0.3), WOOD)
        for sx in (-1, 1): sph(r, J, (sx*0.1, 1.15, 0.18), 0.06, WHITE, emis=0.3); sph(r, J, (sx*0.1, 1.15, 0.235), 0.03, BLACK)
        sph(r, J, (0, 0.93, 0.19), (0.07, 0.08, 0.03), (0.3, 0.05, 0.05))
    for sx in (-1, 1):
        D = M(T(sx*0.69, 0.18, 0.24), RY(sx*2.0*op)); K = []
        box(r, K, (-sx*0.345, 0.88, 0), (0.68, 1.74, 0.09), IRON, spec=1.1, shin=40.0)
        for y in (0.25, 0.88, 1.5): box(r, K, (-sx*0.345, y, 0.06), (0.69, 0.1, 0.05), DKIRON, spec=0.8); [sph(r, K, (-sx*x, y, 0.095), 0.03, GOLD) for x in (0.1, 0.35, 0.6)]
        K.append(it(r, 'ring', M(T(-sx*0.58, 1.12, 0.1), S(0.09)), GOLD, spec=1.4))
        for y in (0.45, 0.8, 1.15, 1.5):
            for x in (0.15, 0.35, 0.55): spike(r, K, (-sx*x, y, -0.04), (-sx*x, y, -0.27), 0.045, (0.75, 0.77, 0.82), spec=1.6)
        for x in K: x['model'] = D @ x['model']
        J.extend(K)
    for x in J: x['model'] = m @ x['model']
    I.extend(J)
def torch(r, I, p, t, q=0):
    cyl(r, I, p, np.array(p) + np.array([0, 0.5, 0.1]), 0.05, WOOD); f = 0.9 + 0.25*math.sin(t*17 + q)
    I.append(it(r, 'cone', M(T(p[0], p[1] + 0.5 + 0.45*f, p[2] + 0.1), S(0.13, -0.45*f, 0.13)), (1, 0.55, 0.1), emis=1.0)); sph(r, I, (p[0], p[1] + 0.56, p[2] + 0.1), 0.11, (1, 0.8, 0.3), emis=1.0)
def stonewall(r, I, col=STN):
    room(r, I, col, (0.28, 0.26, 0.28), z=-2.4)
    for q in range(48): x = -3.2 + 0.85*(q % 8) + 0.42*((q//8) % 2); y = 0.3 + 0.6*(q//8); box(r, I, (x, y, -2.38), (0.8, 0.55, 0.12 + 0.08*RNG[q][0]), mix(col, (0.28, 0.26, 0.3), RNG[q][1]*0.7))
def dungeon(r, I, t, s):
    stonewall(r, I); [torch(r, I, (x, 2.2, -2.1), t, q) for q, x in enumerate((-1.45, 1.45))]
    op = 0.5 + 0.5*math.sin(t*3.6 + 1.2); maiden(r, I, T(0, 0, 0), t, op=op**0.7, mood=1.0)
    for sx in (-1, 1):
        for k in range(7): I.append(it(r, 'ring', M(T(sx*1.75, 3.6 - 0.2*k, -1.2 + 0.05*math.sin(t*2 + k)), RY(k*1.57), S(0.09, 0.13, 0.5)), IRON, spec=1.2))
def museum(r, I, t, s):
    room(r, I, (0.62, 0.6, 0.66), (0.5, 0.4, 0.3)); box(r, I, (0, 0.15, -0.3), (2.0, 0.3, 1.6), (0.75, 0.12, 0.15)); maiden(r, I, T(0, 0.3, -0.3), t, op=0.45)
    I.append(it(r, 'cone', M(T(0, 5.6, -0.3), S(1.1, -5.4, 1.1)), (1, 0.95, 0.7), alpha=0.14, emis=1.0, order=2))
    for x in (-1.9, 1.9): box(r, I, (x, 2.5, -2.95), (1.0, 1.3, 0.06), GOLD); box(r, I, (x, 2.5, -2.9), (0.85, 1.15, 0.05), [(0.3, 0.5, 0.6), (0.6, 0.4, 0.3)][x > 0])
    for x in (-1.1, 0, 1.1): cyl(r, I, (x, 0, 0.9), (x, 0.85, 0.9), 0.04, GOLD, spec=1.5); sph(r, I, (x, 0.9, 0.9), 0.07, GOLD)
    for x in (-0.55, 0.55): cyl(r, I, (x - 0.55, 0.8, 0.9), (x, 0.62, 0.9), 0.035, RED); cyl(r, I, (x, 0.62, 0.9), (x + 0.55, 0.8, 0.9), 0.035, RED)
    for q, (x, z) in enumerate([(-1.25, 1.2), (1.25, 1.25), (-1.9, 0.6), (1.95, 0.5)]):
        P = M(T(x, 0, z), RY(math.pi - 0.75*math.copysign(1, x))); hd = wp(P, (0.12, 1.75, 0.4)); person(r, I, M(P, S(0.95)), t, coat=[(0.2, 0.6, 0.8), (0.95, 0.6, 0.2), (0.5, 0.7, 0.3), (0.8, 0.3, 0.5)][q], hands=[hd - np.array([0.15, 0, 0]), hd], hat='cap' if q % 2 else None, hatcol=RED); box(r, I, hd, (0.13, 0.22, 0.03), BLACK)
        if (int(t*7) + q) % 4 == 0: sph(r, I, hd + np.array([0, 0.12, -0.05]), 0.12, WHITE, emis=1.0)
def demo(r, I, t, s):
    room(r, I, (0.45, 0.16, 0.2), (0.25, 0.16, 0.2)); 
    for q in range(9): box(r, I, (-3 + 0.75*q, 3, -2.9), (0.4, 6, 0.12), (0.56, 0.2, 0.24))
    op = 1.0 if s == 12 else 1 - ss(T_SHUT - 0.22, T_SHUT + 0.03, t); sh = 0.05*math.exp(-max(0, t - T_SHUT)*8)*math.sin(t*80)*(t > T_SHUT) if s == 3 else 0
    maiden(r, I, M(T(sh, 0, 0), RZ(0.12*math.sin(t*13) if s == 12 else 0)), t, op=op if s == 3 else 0.5 + 0.4*math.sin(t*20), melon=s == 3, mood=0.0)
    if s == 12: redx(r, I, (0, 1.55, 1.0), eob(ss(T_FAKE - 0.08, T_FAKE + 0.15, t)), 1.05)
def desk(r, I, t, s):
    room(r, I, (0.45, 0.35, 0.28), (0.3, 0.2, 0.13)); box(r, I, (0.9, 2.7, -2.95), (1.3, 1.8, 0.05), (0.3, 0.4, 0.65), emis=0.5); box(r, I, (0.9, 2.7, -2.9), (0.06, 1.8, 0.05), DKWOOD); box(r, I, (0.9, 2.7, -2.9), (1.3, 0.06, 0.05), DKWOOD)
    for q in range(8): box(r, I, (-1.9 + 0.2*q, 2.2, -2.8), (0.16, 0.6 + 0.15*RNG[q][0], 0.3), [RED, (0.2, 0.35, 0.5), GOLD, (0.3, 0.45, 0.3)][q % 4])
    box(r, I, (-1.2, 1.86, -2.8), (1.9, 0.07, 0.4), DKWOOD); box(r, I, (0, 0.5, 0.45), (2.4, 1.0, 1.0), DKWOOD); P0 = M(T(0, 0.1, -0.45)); q_ = np.array([0.28 + 0.1*math.sin(t*13), 1.32 + 0.03*math.sin(t*29), 0.42])
    person(r, I, P0, t, coat=(0.16, 0.3, 0.42), hair=(0.9, 0.9, 0.88), hands=[wp(P0, (-0.45, 1.05, 0.8)), q_], jaw=0.55*abs(math.sin(t*7)), lean=0.1)
    for sx in (-1, 1): [sph(r, I, wp(P0, (sx*0.18, 1.62 - 0.1*k, 0.0)), 0.065, (0.9, 0.9, 0.88)) for k in range(3)]
    cyl(r, I, q_ - np.array([0.06, 0.22, 0]), q_ + np.array([0.12, 0.5, 0.0]), 0.02, WHITE); box(r, I, q_ + np.array([0.14, 0.5, 0]), (0.14, 0.42, 0.02), WHITE, rot=RZ(-0.25))
    box(r, I, (0, 1.04, 0.5), (1.3, 0.05, 0.8), (0.96, 0.92, 0.8)); [box(r, I, (-0.3, 1.072, 0.25 + 0.1*k), (0.5, 0.012, 0.03), (0.3, 0.2, 0.15)) for k in range(6)]
    box(r, I, (0.32, 1.072, 0.5), (0.3, 0.012, 0.42), DKIRON); sph(r, I, (0.32, 1.072, 0.24), (0.1, 0.012, 0.1), DKIRON)   # doodle of the maiden
    cyl(r, I, (-1.0, 1.0, 0.3), (-1.0, 1.4, 0.3), 0.07, CREAM); sph(r, I, (-1.0, 1.48 + 0.02*math.sin(t*20), 0.3), (0.05, 0.09, 0.05), (1, 0.7, 0.2), emis=1.0)
    if s == 4:    # daydream: mini maiden pops out of the thought cloud
        u = eob(ss(wt(4, 'probably') - 0.1, wt(4, 'probably') + 0.25, t))
        if u > 0.02:
            for q, (x, y, z_) in enumerate([(0.42, 2.0, 0.08), (0.55, 2.2, 0.12)]): sph(r, I, (x*0.8, y, -0.2), z_*u, WHITE, emis=0.6)
            for q in range(7): a = q*0.9; sph(r, I, (0.1 + 0.62*math.cos(a), 2.85 + 0.45*math.sin(a), -0.75), 0.42*u, WHITE, emis=0.6)
            maiden(r, I, M(T(0.1, 2.45, -0.15), S(0.3*u)), t, op=0.5 + 0.5*math.sin(t*8))
def archive(r, I, t, s):
    room(r, I, (0.36, 0.32, 0.36), (0.3, 0.22, 0.18))
    for row in range(5):
        box(r, I, (0, 0.5 + 0.8*row, -2.4), (6, 0.07, 0.7), DKWOOD)
        if row: [cyl(r, I, (-2.4 + 0.8*q + .2*RNG[q + row*9][0], 0.62 + 0.8*row, -2.6), (-2.4 + 0.8*q, 0.62 + 0.8*row, -2.1), 0.07, (0.85, 0.78, 0.6)) for q in range(7) if (q + row) % 4 == 0]
    for x in (-2.0, 0, 2.0): box(r, I, (x, 2, -2.5), (0.08, 4.2, 0.7), DKWOOD)
    P = M(T(-0.25, 0, 0), RY(0.3*math.sin(t*3))); hd = wp(P, (0.4, 1.62, 0.5)); person(r, I, P, t, coat=(0.6, 0.48, 0.3), hat='bowler', hatcol=(0.45, 0.35, 0.22), hands=[wp(P, (-0.45, 1.3, 0.4)), hd], jaw=0.4 + 0.4*abs(math.sin(t*5)))
    I.append(it(r, 'ring', M(T(*hd), T(0, 0.28, 0), S(0.2, 0.2, 0.6)), GOLD, spec=1.5)); I.append(it(r, 'cyl', M(T(*hd), T(0, 0.28, 0), RX(math.pi/2), S(0.18, 0.02, 0.18)), (0.7, 0.9, 1.0), alpha=0.35, order=2)); cyl(r, I, hd - np.array([0, 0.1, 0]), hd + np.array([0, 0.08, 0]), 0.03, WOOD)
    box(r, I, wp(P, (-0.45, 1.45, 0.45)), (0.5, 0.65, 0.02), (0.96, 0.93, 0.82), rot=RZ(0.1*math.sin(t*6)))
    for k in range(3):    # moths: the only thing in the archive
        c = np.array([0.8*math.sin(t*2 + k*2) + 0.3, 2.0 + 0.35*math.sin(t*3.1 + k), 0.4]); f = math.sin(t*26 + k)
        for sx in (-1, 1): box(r, I, c + np.array([sx*0.06, 0.03*f, 0]), (0.12, 0.015, 0.1), (0.75, 0.7, 0.6), rot=RZ(sx*0.8*f))
def forge(r, I, t, s):
    stonewall(r, I, (0.42, 0.32, 0.28)); box(r, I, (-1.8, 0.6, -1.5), (1.3, 1.2, 1.2), (0.3, 0.2, 0.18)); box(r, I, (-1.8, 0.85, -0.88), (0.8, 0.5, 0.05), (1.0, 0.45, 0.08), emis=1.0)
    sw = abs(math.sin(t*7)); maiden(r, I, T(0.0, 0, -0.35), t, op=0.65)
    for q, (x, a) in enumerate([(1.15, -1.0), (-1.2, 1.0)]):
        P = M(T(x, 0, 0.45), RY(a)); w = sw if q == 0 else abs(math.cos(t*7)); hd = wp(P, (0.25, 1.3 + 0.75*w, 0.5)); person(r, I, P, t, coat=[(0.5, 0.35, 0.2), (0.35, 0.4, 0.5)][q], hair=(0.3, 0.2, 0.12), beard=(0.3, 0.2, 0.12) if q == 0 else None, hands=[None, hd], jaw=0.6, hat='cap' if q else None, hatcol=(0.3, 0.3, 0.32))
        e = wp(P, (0.22, 1.35 + 0.85*w, 0.95 - 0.1*w)); cyl(r, I, hd, e, 0.03, WOOD); box(r, I, e, (0.16, 0.16, 0.28), GREY, spec=1.4)
def living(r, I, t, s):
    room(r, I, (0.5, 0.66, 0.58), (0.5, 0.32, 0.2)); box(r, I, (0, 0.02, 0.4), (3.4, 0.03, 2.2), (0.7, 0.25, 0.28))
    box(r, I, (-0.95, 0.35, -0.6), (1.3, 0.5, 0.9), (0.85, 0.55, 0.25)); box(r, I, (-0.95, 0.85, -1.0), (1.3, 0.8, 0.25), (0.85, 0.55, 0.25)); [box(r, I, (-0.95 + sx*0.7, 0.55, -0.6), (0.2, 0.6, 0.9), (0.75, 0.45, 0.2)) for sx in (-1, 1)]
    maiden(r, I, M(T(0.62, 0, -0.7), RY(-0.15)), t, op=0.35 + 0.3*math.sin(t*4)); sph(r, I, (0.62, 3.2, -0.7), 0.14, GREEN); [I.append(it(r, 'cone', M(T(0.62, 3.2, -0.7), RY(q*1.26), RZ(0.7), T(0, 0.55, 0), S(0.08, -0.55, 0.08)), GREEN)) for q in range(5)]
    P = M(T(-0.45, 0, 0.5), RY(0.35)); person(r, I, P, t, coat=(0.25, 0.3, 0.5), hat='bowler', beard=(0.4, 0.25, 0.12), hands=[None, wp(P, (0.65, 1.55 + 0.1*math.sin(t*9), 0.1))], jaw=0.9)
    box(r, I, (-1.3, 2.6, -2.95), (1.1, 0.9, 0.06), GOLD); box(r, I, (-1.3, 2.6, -2.9), (0.95, 0.75, 0.05), (0.4, 0.6, 0.75)); cyl(r, I, (1.85, 0, -1.2), (1.85, 1.9, -1.2), 0.04, GOLD); I.append(it(r, 'cone', M(T(1.85, 2.4, -1.2), S(0.4, -0.55, 0.4)), CREAM, emis=0.6))
def fair(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.7, 0.64, 0.5)); box(r, I, (0, 0.4, -0.3), (3.2, 0.8, 2.0), (0.8, 0.15, 0.18)); box(r, I, (0, 0.82, -0.3), (3.3, 0.06, 2.1), GOLD); maiden(r, I, T(0, 0.85, -0.4), t, op=0.5 + 0.45*math.sin(t*5))
    c = np.array([2.2, 3.4, -7]); 
    for q in range(12): a = q*math.pi/6 + t*0.5; e = c + 3.0*np.array([math.cos(a), math.sin(a), 0]); cyl(r, I, c, e, 0.05, WHITE); box(r, I, e, (0.5, 0.45, 0.4), [RED, GOLD, (0.2, 0.5, 0.8)][q % 3]); e2 = c + 3.0*np.array([math.cos(a + .5236), math.sin(a + .5236), 0]); cyl(r, I, e, e2, 0.07, WHITE)
    for q in range(4): box(r, I, (-5.5 + 1.9*q, 1.6, -6), (1.6, 3.2, 1.5), (0.95, 0.93, 0.86)); I.append(it(r, 'sph', M(T(-5.5 + 1.9*q, 3.2, -6), S(0.7, 0.7, 0.7)), (0.9, 0.85, 0.7)))
    for sx in (-1, 1):
        x = sx*1.5; cyl(r, I, (x, 0.8, -1.1), (x, 4.0, -1.1), 0.05, GOLD); w = 0.05*math.sin(t*7)
        for k in range(7): box(r, I, (x - sx*0.45, 3.85 - 0.1*k, -1.1 + w), (0.9, 0.1, 0.03), RED if k % 2 == 0 else WHITE)
        box(r, I, (x - sx*0.18, 3.7, -1.07 + w), (0.36, 0.4, 0.03), NAVY)
    for q in range(7): x = -1.8 + 0.6*q; person(r, I, M(T(x, 0.05*abs(math.sin(t*8 + q)), 1.5 + 0.3*(q % 2)), RY(math.pi), S(0.72)), t, coat=[(0.3, 0.3, 0.45), (0.6, 0.3, 0.35), (0.35, 0.45, 0.35)][q % 3], hat='bowler' if q % 2 == 0 else None, cheer=True, seed=q)
def castle(r, I, t, s):
    stonewall(r, I, (0.36, 0.38, 0.46)); torch(r, I, (-1.4, 2.2, -2.1), t); torch(r, I, (1.4, 2.2, -2.1), t, 3)
    op = ss(wt(10, 'real') - 0.2, wt(10, 'exists'), t); box(r, I, (0.1, 0.35, 0.85), (1.3, 0.7, 0.75), WOOD); [box(r, I, (0.1 + x, 0.36, 0.85), (0.09, 0.74, 0.79), GOLD) for x in (-0.5, 0.5)]; box(r, I, (0.1, 0.71, 0.85), (1.15, 0.03, 0.6), BLACK)
    m = M(T(0.1, 0.72, 0.48), RX(-1.9*op)); I.append(it(r, 'box', M(m, T(0, 0.09, 0.37), S(1.32, 0.18, 0.77)), DKWOOD)); I.append(it(r, 'box', M(m, T(0, 0.09, 0.76), S(0.2, 0.22, 0.05)), GOLD))
    P = M(T(0.0, 0, -0.35)); person(r, I, P, t, coat=(0.6, 0.48, 0.3), hat='bowler', hatcol=(0.45, 0.35, 0.22), hands=[wp(P, (-0.5, 1.15, 0.6)), wp(P, (0.55, 1.9, 0.3))], jaw=1.0 if s >= 11 else 0.5, lean=0.25 if s == 11 else 0.1); lp = wp(P, (0.55, 1.9, 0.3)); box(r, I, lp + np.array([0, -0.25, 0]), (0.18, 0.28, 0.18), (1, 0.85, 0.4), emis=0.9); box(r, I, lp + np.array([0, -0.08, 0]), (0.22, 0.05, 0.22), BLACK)
    if s == 12 or t > wt(10, 'exists'):
        for k in range(3):
            u = t - wt(10, 'exists') + k*0.5; c = np.array([0.1 + 0.4*math.sin(u*3 + k), 0.8 + min(1.0, 0.7*u), 0.95]); f = math.sin(t*26 + k)
            for sx in (-1, 1): box(r, I, c + np.array([sx*0.07, 0.03*f, 0]), (0.14, 0.015, 0.12), (0.85, 0.8, 0.7), rot=RZ(sx*0.8*f))
        for q in range(4): cyl(r, I, (0.1, 0.735, 0.85), (0.1 + 0.4*math.cos(q*1.57 + .4), 0.735, 0.85 + 0.25*math.sin(q*1.57 + .4)), 0.008, WHITE)
def gents(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.5, 0.48, 0.46), mat=1); 
    for q in range(6): box(r, I, (-5 + 2*q, 2, -5), (1.9, 4 + (q % 3)*0.8, 2), [(0.6, 0.36, 0.3), (0.5, 0.45, 0.5)][q % 2], mat=6)
    box(r, I, (-0.8, 0.4, -0.2), (1.5, 0.8, 1.1), GOLD, spec=1.4)
    for q, x in enumerate((-1.15, -0.45)): P = M(T(x, 0.8, -0.2), RY(0.6)); person(r, I, M(P, S(0.95)), t, coat=[(0.14, 0.14, 0.2), (0.4, 0.16, 0.22)][q], hat='bowler', beard=[(0.35, 0.2, 0.1), None][q], hands=[None, wp(P, (0.45, 1.25 + 0.06*math.sin(t*9), 0.65))], jaw=0.5 + 0.5*abs(math.sin(t*11 + q)))
    for q, x in enumerate((0.6, 1.2)): P = M(T(x, 0, 0.3 - 0.4*q), RY(-0.7)); person(r, I, M(P, S(0.9)), t, coat=[(0.5, 0.38, 0.24), (0.4, 0.44, 0.3)][q], legs=(0.4, 0.32, 0.24), hair=(0.45, 0.28, 0.14), hands=[wp(P, (-0.5, 1.15, 0.45)), wp(P, (0.5, 1.15, 0.45))], jaw=0.2)
    if True: maiden(r, I, M(T(1.45, 0, -1.6), RY(-0.3)), t, op=0.4)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ in ('dungeon', 'castle', 'archive', 'forge'):
        for j in range(70): a = RNG[1500 + j]; u = (t*(0.2 + 0.2*a[0]) + a[1]) % 1; out.append([(a[2] - .5)*5, 3.2*u, -1.5 + 3*a[3], 0.016, *((1.0, 0.65, 0.3) if st_ in ('dungeon', 'forge') else (0.85, 0.85, 0.8))])
    if st_ == 'dungeon':
        for j in range(60): a = RNG[1600 + j]; u = (t*0.3 + a[0]) % 1; out.append([(a[1] - .5)*4.5, 0.05 + 0.35*u, -1 + 2.4*a[2], 0.035*math.sin(math.pi*u) + .004, 0.42, 0.38, 0.45])
    if st_ == 'forge':
        for j in range(90): a = RNG[1700 + j]; u = (t*2.2 + a[0]) % 1; th = a[1]*6.283; x0 = 0.55 if j % 2 else -0.55; out.append([x0 + 1.1*u*math.cos(th), 1.45 + 0.9*u*a[2] - 1.3*u*u, 0.45 + 0.6*u*math.sin(th), 0.028*(1 - u) + .002, 1.0, 0.8, 0.3])
    if st_ == 'demo' and s == 3 and 0 < t - T_SHUT < 1.6:    # watermelon juice
        u = t - T_SHUT
        for j in range(150): a = RNG[1800 + j]; th = a[0]*6.283; v = 0.8 + 2.4*a[1]; y = 1.1 + (1.0 + 3.0*a[2])*u - 4.5*u*u; out.append([v*u*math.cos(th), max(0.05, y), 0.35 + v*u*abs(math.sin(th)), 0.05, 0.45 + 0.1*a[3], 0.85, 0.3])
    if st_ == 'fair':
        for j in range(90): a = RNG[2000 + j]; u = (t*0.35 + a[0]) % 1; out.append([(a[1] - .5)*6, 5*(1 - u), -2 + 4*a[2], 0.035, *[(1, 0.2, 0.2), (1, 1, 1), (0.3, 0.5, 1)][j % 3]])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(plant=np.array([0.62, 3.35, -0.6]), face=np.array([0.0, 2.45, 0.3]))
IMPACTS = [(0.05, 1.0), (wt(1, 'medieval'), 0.8), (wt(1, 'isn'), 1.0), (wt(2, 'museums'), 0.8), (T_SHUT, 1.0), (wt(3, 'fact'), 0.7), (wt(4, 'german'), 0.6), (wt(4, 'probably'), 0.9), (wt(5, 'zero'), 0.9), (wt(6, 'not'), 1.0), (wt(7, 'people'), 0.8),
  (wt(8, 'bro'), 0.8), (wt(8, 'furniture'), 0.7), (wt(9, 'america'), 0.9), (wt(10, 'real'), 0.6), (wt(11, 0), 1.0), (T_BALL, 1.0), (T_FAKE, 1.0), (wt(13, 'look'), 0.7)]
GLITCH = [wt(1, 'isn'), wt(6, 'not'), T_BALL, T_FAKE]
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
