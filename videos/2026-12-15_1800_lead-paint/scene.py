"""Lead paint + the coloring book (history chain, brand TLTY 2i). Sets: nursery, clinic, europe, shop, book, board (health ad), pool (shark), court, house."""
from kit import *
HERO0 = ((0.35, 1.5, 3.3), (0.1, 1.45, 0.0), 50)
HERO = ((0.5, 1.6, 4.1), (0.1, 1.45, 0.0), 52)
SPEC = [
 (0, None, 'nursery', HERO0, HERO),
 (1, None, 'book', ((0.0, 3.1, 3.9), (0.0, 0.95, 0.3), 52), ((0.0, 2.9, 3.4), (0.0, 0.95, 0.3), 50)),
 (1, 'coloring', 'book', ((-1.5, 1.7, 2.4), (-0.2, 0.95, 0.3), 50), ((-1.3, 1.65, 2.1), (-0.2, 0.95, 0.3), 48)),
 (2, None, 'clinic', ((0.4, 1.6, 3.7), (0.0, 1.4, 0.0), 52), ((0.3, 1.6, 3.3), (0.0, 1.4, 0.0), 50)),
 (2, 'warned', 'clinic', ((-0.7, 1.4, 2.4), (-0.2, 1.5, 0.0), 48), ((-0.6, 1.4, 2.1), (-0.2, 1.5, 0.0), 46)),
 (3, None, 'clinic', ((1.5, 1.5, 3.0), (0.75, 1.2, 0.3), 50), ((1.3, 1.45, 2.7), (0.75, 1.2, 0.3), 48)),
 (3, 'lead', 'nursery', ((-1.6, 1.7, 3.3), (-0.6, 1.2, -0.4), 50), ((-1.5, 1.6, 2.9), (-0.6, 1.2, -0.4), 48)),
 (3, 'harming', 'nursery', ((-1.3, 1.1, 1.5), (-1.05, 0.95, -0.7), 46), ((-1.25, 1.1, 1.3), (-1.05, 0.95, -0.7), 42)),
 (4, None, 'europe', ((0.0, 2.0, 6.0), (0.0, 1.3, 0.0), 54), ((0.0, 1.9, 5.4), (0.0, 1.3, 0.0), 52)),
 (4, 'france', 'europe', ((-0.5, 1.5, 3.4), (-0.8, 1.35, 0.0), 50), ((-0.55, 1.5, 3.1), (-0.8, 1.35, 0.0), 48)),
 (4, 'belgium', 'europe', ((0.5, 1.5, 3.4), (0.8, 1.35, 0.0), 50), ((0.55, 1.5, 3.1), (0.8, 1.35, 0.0), 48)),
 (5, None, 'shop', ((0.0, 1.7, 4.6), (0.0, 1.35, 0.0), 54), ((0.0, 1.65, 4.2), (0.0, 1.35, 0.0), 52)),
 (5, 'not', 'shop', ((-1.4, 2.6, 4.2), (0.1, 1.2, 0.2), 54), ((-1.3, 2.4, 3.7), (0.1, 1.2, 0.2), 52)),
 (6, None, 'shop', ((1.1, 1.2, 4.2), (0.3, 1.5, 0.0), 54), ((1.0, 1.2, 3.8), (0.3, 1.5, 0.0), 52)),
 (6, 'cute', 'shop', ((0.75, 1.6, 2.6), (0.75, 1.55, 0.2), 46), ((0.75, 1.6, 2.3), (0.75, 1.55, 0.2), 44)),
 (7, None, 'book', ((0.6, 2.3, 3.1), (0.1, 0.95, 0.2), 50), ((0.5, 2.2, 2.8), (0.1, 0.95, 0.2), 48)),
 (7, 'kids', 'nursery', ((1.9, 1.5, 3.0), (0.2, 1.25, -0.5), 52), ((1.7, 1.5, 2.7), (0.2, 1.25, -0.5), 50)),
 (8, None, 'board', ((0.5, 1.3, 5.0), (0.0, 1.9, 0.0), 54), ((0.4, 1.3, 4.5), (0.0, 1.9, 0.0), 52)),
 (8, 'helps', 'board', ((-0.3, 1.5, 5.0), (0.05, 2.0, 0.0), 50), ((-0.2, 1.5, 4.6), (0.05, 2.0, 0.0), 50)),
 (9, None, 'pool', ((0.9, 2.0, 4.8), (0.0, 1.0, 0.0), 54), ((0.8, 1.9, 4.3), (0.0, 1.0, 0.0), 52)),
 (9, 'swimming', 'pool', ((0.1, 1.3, 3.1), (-0.15, 1.25, 0.0), 50), ((0.05, 1.25, 2.8), (-0.15, 1.25, 0.0), 48)),
 (10, None, 'court', ((0.7, 1.9, 4.3), (0.0, 1.35, 0.0), 52), ((0.6, 1.85, 3.9), (0.0, 1.35, 0.0), 50)),
 (10, 'right', 'court', ((-0.5, 1.9, 3.4), (0.2, 1.75, -0.3), 48), ((-0.45, 1.9, 3.1), (0.2, 1.75, -0.3), 46)),
 (11, None, 'court', ((0.0, 1.9, 2.2), (0.0, 1.85, -0.9), 42), ((0.0, 1.9, 1.9), (0.0, 1.85, -0.9), 38)),
 (12, None, 'court', ((0.8, 1.9, 3.8), (0.3, 1.72, -0.2), 50), ((0.75, 1.85, 3.5), (0.3, 1.72, -0.2), 48)),
 (13, None, 'house', ((2.2, 2.0, 6.8), (0.0, 1.8, 0.0), 54), ((1.8, 1.9, 6.0), (0.0, 1.8, 0.0), 52)),
 (13, 'tested', 'house', ((0.4, 1.4, 4.3), (-0.2, 1.4, 1.4), 48), ((0.3, 1.4, 3.9), (-0.2, 1.4, 1.4), 46)),
 (14, None, 'nursery', ((0.0, 1.7, 4.6), (0.0, 1.3, 0.0), 54), ((0.0, 1.65, 4.3), (0.0, 1.3, 0.0), 52)),
 (14, 'chad', 'nursery', ((1.6, 1.8, 4.2), (0.0, 1.3, 0.0), 54), ((1.5, 1.7, 3.9), (0.0, 1.3, 0.0), 52)),
 (14, 'soyjak', 'nursery', ((-1.5, 1.8, 4.2), (0.0, 1.3, 0.0), 54), ((-1.4, 1.7, 3.9), (0.0, 1.3, 0.0), 52)),
 (15, None, 'nursery', ((-0.3, 1.7, 4.4), (0.1, 1.45, 0.0), 52), ((-0.1, 1.65, 4.2), (0.1, 1.45, 0.0), 52)),
 (15, 'hoped', 'nursery', HERO, HERO0),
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
T_BALL = wt(12, 'nope'); T_1978 = wt(12, '1978'); T_X1 = wt(4, 'france'); T_X2 = wt(4, 'belgium')
BGS = dict(nursery=(0.35, 0.42, 0.5), book=(0.3, 0.2, 0.14), clinic=(0.3, 0.4, 0.42), europe=(0.16, 0.2, 0.32), shop=(0.3, 0.2, 0.14), board=(0.45, 0.65, 0.85), pool=(0.4, 0.68, 0.85), court=(0.2, 0.14, 0.1), house=(0.45, 0.65, 0.85))
def BG_FOR(t): return BGS[SETOF[shot_of(t)[1]]]
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (18.0, 70.0)
PAINT = (0.97, 0.97, 0.86); TOX = (0.55, 1.0, 0.3)
def skull(r, I, m, s=1.0):   # simple warning face on a can
    Q = M(m, S(s)); I.append(it(r, 'sph', M(Q, S(0.17, 0.16, 0.05)), WHITE)); I.append(it(r, 'box', M(Q, T(0, -0.15, 0), S(0.18, 0.1, 0.06)), WHITE))
    for sx in (-1, 1): I.append(it(r, 'sph', M(Q, T(sx*0.065, 0, 0.04), S(0.045, 0.05, 0.03)), BLACK))
    I.append(it(r, 'box', M(Q, T(0, -0.07, 0.045), S(0.025, 0.05, 0.02)), BLACK))
def redx(r, I, p, u, s=1.0):
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def nursery(r, I, t, s):
    room(r, I, (0.55, 0.72, 0.82), (0.6, 0.42, 0.26))
    prog = 0.55 + 0.15*math.sin(t*0.8)   # painted stripe creeping over the wall
    for q in range(7): h = 2.0 + 0.35*math.sin(q*2.3) + 0.3*prog; box(r, I, (-2.1 + 0.6*q, h/2 + 0.2, -2.96), (0.6, h, 0.05), PAINT); box(r, I, (-2.1 + 0.6*q, 0.1 + 0.15*math.sin(q + t), -2.93), (0.12, 0.6, 0.05), PAINT)
    box(r, I, (2.4, 2.7, -2.95), (1.1, 1.3, 0.05), (0.75, 0.9, 1.0), emis=0.6); box(r, I, (2.4, 2.7, -2.9), (0.07, 1.3, 0.05), WHITE); box(r, I, (2.4, 2.7, -2.9), (1.1, 0.07, 0.05), WHITE)
    # crib rail being painted
    for q in range(6): cyl(r, I, (-2.0 + 0.3*q, 0.1, -0.9), (-2.0 + 0.3*q, 1.1, -0.9), 0.04, PAINT)
    for y in (0.15, 1.1): box(r, I, (-1.25, y, -0.9), (1.7, 0.08, 0.1), PAINT)
    box(r, I, (-1.25, 0.35, -1.5), (1.7, 0.3, 1.1), (0.7, 0.75, 0.9))
    for q, c in enumerate([RED, (0.2, 0.4, 0.85), GOLD, GREEN]): box(r, I, (1.5 + 0.3*(q % 2) , 0.16 + 0.3*(q//2), 1.0 - 0.25*q), (0.3, 0.3, 0.3), c, rot=RY(q*0.5))
    # giant toxic can, centre
    bob = 0.04*math.sin(t*7); can(r, I, T(0.75, 0.0, 0.1), 1.35, col=PAINT, drip=1.2, band=(0.25, 0.4, 0.8)); skull(r, I, T(0.75, 0.6, 0.59), 1.15)
    for q, (x, z, a, c, h) in enumerate([(-0.45, 0.3, -0.35, (0.9, 0.6, 0.2), (0.35, 0.18, 0.08)), (-0.05, -1.4, 2.6, (0.85, 0.3, 0.35), (0.75, 0.5, 0.2))]):
        Pm = M(T(x, 0.06*abs(math.sin(t*7 + q)), z), RY(a)); hd = wp(M(Pm, S(0.78)), (0.42, 1.75 + 0.25*math.sin(t*8 + q), 0.4))
        person(r, I, M(Pm, S(0.78)), t, coat=c, hair=h, skirt=q == 1, legs=(0.25, 0.3, 0.5), hands=[None, hd], jaw=0.45 if s not in (3,) else 0.0)
        cyl(r, I, hd - np.array([0, 0.08, 0]), hd + np.array([0, 0.26, 0.02]), 0.025, WOOD); box(r, I, hd + np.array([0, 0.34, 0.02]), (0.14, 0.18, 0.06), PAINT, emis=0.4)
def book(r, I, t, s):
    room(r, I, (0.5, 0.36, 0.26), DKWOOD); box(r, I, (0, 0.8, 0.2), (4.4, 0.12, 2.6), WOOD)
    op = eob((t - SHOT_T[1] + 0.05)/0.5) if s == 1 else 1.0
    for sx in (-1, 1):
        m = M(T(0, 0.9, 0.2), RX(0.18), RZ(sx*(0.1 + 1.2*(1 - op)))); J = []
        box(r, J, (sx*0.72, 0, 0), (1.44, 0.05, 1.8), (0.2, 0.4, 0.8)); box(r, J, (sx*0.68, 0.04, 0), (1.32, 0.05, 1.68), (0.96, 0.95, 0.9))
        def fl(x, z, w, d, c, k='box', y=0.075): J.append(it(r, k, M(T(sx*0.68 + x, y, z), S(w, 0.02, d)), c))
        fill = ss(0, 1, (t*0.55) % 1.6)
        if sx < 0:    # page: kid with a brush
            fl(0, -0.3, 0.17, 0.17, SKIN, 'sph'); fl(0, -0.42, 0.18, 0.08, (0.4, 0.2, 0.1), 'sph', .085); fl(0, 0.08, 0.36, 0.5, mix((0.93, 0.92, 0.88), RED, fill)); fl(-0.09, 0.5, 0.12, 0.35, BLACK); fl(0.09, 0.5, 0.12, 0.35, BLACK)
            fl(0.35, -0.2, 0.06, 0.55, WOOD); fl(0.35, -0.52, 0.16, 0.16, (0.2, 0.7, 0.5))
            for ex in (-0.06, 0.06): fl(ex, -0.3, 0.022, 0.026, BLACK, 'sph', .1)
        else:         # page: room + can
            fl(0, -0.15, 0.95, 0.9, BLACK, y=.068); fl(0, -0.15, 0.89, 0.84, mix((0.93, 0.92, 0.88), (0.45, 0.8, 0.95), fill)); fl(-0.2, 0.05, 0.45, 0.36, mix((0.9, 0.9, 0.86), GOLD, fill), y=.085); fl(0.25, 0.08, 0.26, 0.32, GREY, y=.09); fl(0.25, 0.1, 0.27, 0.15, RED, y=.1); fl(0, 0.5, 0.8, 0.05, BLACK); fl(-0.1, 0.62, 0.6, 0.05, BLACK)
        for x in J: x['model'] = m @ x['model']
        I.extend(J)
    for q, c in enumerate([RED, (0.2, 0.5, 0.9), GOLD, GREEN, (0.6, 0.3, 0.7)]):   # crayons dancing
        x = -1.7 + 0.85*q; h = 0.1*abs(math.sin(t*9 + q)); m = M(T(x, 0.92 + h, 1.35), RY(0.5*q + 0.3*math.sin(t*6 + q)), RZ(math.pi/2)); I.append(it(r, 'cyl', M(m, S(0.06, 0.45, 0.06)), c)); I.append(it(r, 'cone', M(m, T(0, 0.58, 0), S(0.06, -0.13, 0.06)), c))
    can(r, I, T(1.75, 0.86, -0.75), 0.8, col=PAINT, drip=1.0, band=(0.25, 0.4, 0.8)); skull(r, I, T(1.75, 1.22, -0.46), 0.7)
def clinic(r, I, t, s):
    room(r, I, (0.62, 0.75, 0.74), (0.5, 0.45, 0.4), mat=1)
    box(r, I, (-1.5, 2.2, -2.95), (1.3, 1.7, 0.05), WHITE); [box(r, I, (-1.5, 2.8 - 0.28*q, -2.9), (0.9 - 0.12*q, 0.09, 0.03), BLACK) for q in range(5)]
    Pm = M(T(-0.35, 0, -0.3), RY(0.25)); shake = 0.1*math.sin(t*16) if s == 2 else 0
    hd = wp(Pm, (0.5, 1.75 + shake, 0.35)); hl = wp(Pm, (-0.45, 1.2, 0.45))
    person(r, I, Pm, t, coat=WHITE, hair=(0.55, 0.55, 0.57), beard=(0.6, 0.6, 0.62), hands=[hl, hd], jaw=0.9*abs(math.sin(t*10)))
    m = M(T(*hd), RZ(0.1*math.sin(t*13))); I.append(it(r, 'cyl', M(m, T(0, 0, 0), S(0.025, 0.6, 0.025)), WOOD)); box(r, I, hd + np.array([0, 0.78, 0]), (0.66, 0.5, 0.05), RED); box(r, I, hd + np.array([0, 0.85, 0.04]), (0.08, 0.24, 0.03), WHITE); box(r, I, hd + np.array([0, 0.64, 0.04]), (0.08, 0.08, 0.03), WHITE)
    box(r, I, (0.95, 0.45, 0.3), (1.1, 0.9, 0.8), DKWOOD)
    can(r, I, T(0.75, 0.9, 0.3), 0.62, col=PAINT, drip=0.8, band=(0.25, 0.4, 0.8)); skull(r, I, T(0.75, 1.16, 0.53), 0.5)
    for q in range(6): box(r, I, (1.25, 0.94 + 0.07*q, 0.3), (0.5, 0.06, 0.4), [(0.6, 0.2, 0.2), (0.2, 0.35, 0.5), (0.3, 0.45, 0.3)][q % 3], rot=RY(0.2*math.sin(q*2)))
def europe(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 9), (0.3, 0.42, 0.55)); box(r, I, (0, 3.5, -3), (14, 7.2, 0.2), (0.26, 0.34, 0.5))
    for x, cs, tx in ((-0.95, [(0.15, 0.25, 0.7), WHITE, (0.85, 0.15, 0.2)], T_X1), (0.95, [BLACK, (0.98, 0.82, 0.2), (0.85, 0.15, 0.2)], T_X2)):
        I.append(it(r, 'cyl', M(T(x, 0, 0), S(0.6, 0.65, 0.6)), GREY, spec=0.7))
        sq = 1 - 0.25*math.exp(-max(0, t - tx)*7)*(t > tx); can(r, I, M(T(x, 0.65, 0), S(1, sq, 1)), 1.05, col=PAINT, drip=0.8, band=(0.25, 0.4, 0.8))
        cyl(r, I, (x - 0.55, 0, -0.9), (x - 0.55, 3.1, -0.9), 0.04, GOLD)
        for q, c in enumerate(cs):
            w = 0.06*math.sin(t*6 + q); box(r, I, (x - 0.33 + 0.36*q, 2.6 + w*0.4, -0.9 + w), (0.36, 0.75, 0.04), c)
        if t > tx - 0.05: redx(r, I, (x, 1.1, 0.5), eob(ss(tx - 0.05, tx + 0.2, t)), 0.75)
def shop(r, I, t, s):
    room(r, I, (0.6, 0.42, 0.3), (0.45, 0.3, 0.2), mat=0)
    for row in range(4):
        y = 0.7 + 0.85*row; box(r, I, (0, y - 0.05, -2.6), (6, 0.07, 0.7), DKWOOD)
        for q in range(8): can(r, I, T(-2.6 + 0.75*q, y, -2.6), 0.72, col=PAINT, band=[(0.25, 0.4, 0.8), RED, (0.2, 0.55, 0.4)][(q + row) % 3])
    if s == 5:    # avalanche of cans after "not even close"
        tn = wt(5, 'not') - 0.1
        for q in range(26):
            a = RNG[q]; d = t - tn - 0.035*q
            if d < 0: continue
            y = max(0.0 + 0.62*(q//9), 5.5 - 11*d*d); can(r, I, M(T(-1.9 + 0.45*(q % 9) + 0.1*a[0], y, 0.6 - 0.5*(q//9) + 0.2*a[1]), RY(a[2]*6), RZ(0.25*(a[3] - .5))), 0.72, col=PAINT, drip=0.7*a[4], band=[(0.25, 0.4, 0.8), RED, (0.2, 0.55, 0.4)][q % 3])
        person(r, I, M(T(0, 0, -1.3)), t, coat=WHITE, hands=None, cheer=t > tn, jaw=1.0 if t > tn else 0.1)
    if s == 6:    # generic cartoon boy standee with a brush
        w = 0.1*math.sin(t*7); m = M(T(0.75, 0, 0.1), RZ(w)); J = []
        box(r, J, (0, 1.0, -0.1), (1.3, 2.2, 0.06), (0.98, 0.85, 0.35)); kid(r, J, T(0, 0.1, 0), t, s=1.02, coat=(0.2, 0.6, 0.55), legs=(0.55, 0.25, 0.15), hair=(0.3, 0.14, 0.06), jaw=0.5)
        for sx in (-1, 1): sph(r, J, (sx*0.1, 1.71, 0.17), (0.04, 0.03, 0.02), (1, 0.5, 0.5))
        for x in J: x['model'] = m @ x['model']
        I.extend(J); hd = wp(m, (0.62, 1.7, 0.2)); cyl(r, I, wp(m, (0.42, 1.0, 0.2)), hd, 0.03, WOOD); box(r, I, hd, (0.2, 0.26, 0.1), PAINT, emis=0.3)
        person(r, I, M(T(-0.75, 0, -0.5), RY(0.6)), t, coat=(0.25, 0.25, 0.35), hat='bowler', hands=[None, wp(M(T(-0.75, 0, -0.5), RY(0.6)), (0.6, 1.5, 0.5))], jaw=0.6)
        for q in range(4): can(r, I, T(-1.4 + 0.5*q, 0, 1.0), 0.6, col=PAINT, band=(0.25, 0.4, 0.8), drip=0.5)
def board(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.36, 0.6, 0.3)); sph(r, I, (4, 8, -14), 1.3, (1, 0.9, 0.5), emis=1.0, noshadow=True)
    for q in range(4): box(r, I, (-6 + 4*q, 1.5, -7), (3, 3 + q % 2, 2), [(0.75, 0.5, 0.4), (0.8, 0.75, 0.6)][q % 2]); I.append(it(r, 'cone', M(T(-6 + 4*q, 4.6 + (q % 2)*0.5, -7), RY(0.785), S(2.2, -1.5, 2.2)), (0.45, 0.2, 0.18)))
    for x in (-1.2, 1.2): cyl(r, I, (x, 0, -0.1), (x, 3.4, -0.1), 0.07, DKWOOD)
    box(r, I, (0, 2.2, 0), (3.2, 2.3, 0.1), DKWOOD); box(r, I, (0, 2.2, 0.06), (3.0, 2.1, 0.05), (0.98, 0.93, 0.75))
    p = 1 + 0.07*math.sin(t*9); m = M(T(0.75, 2.3, 0.14), S(p))   # shield with a plus
    I.append(it(r, 'box', M(m, T(0, 0.15, 0), S(0.95, 0.75, 0.08)), (0.2, 0.6, 0.35))); I.append(it(r, 'cone', M(m, T(0, -0.75, 0), S(0.55, 0.55, 0.045)), (0.2, 0.6, 0.35))); I.append(it(r, 'box', M(m, T(0, 0.1, 0.06), S(0.5, 0.16, 0.05)), WHITE)); I.append(it(r, 'box', M(m, T(0, 0.1, 0.06), S(0.16, 0.5, 0.05)), WHITE))
    can(r, I, T(-0.75, 1.6, 0.4), 1.25, col=PAINT, drip=1.0, band=(0.25, 0.4, 0.8)); skull(r, I, T(-0.75, 2.12, 0.86), 1.0)
    for q, x in enumerate((-1.7, 1.65)): person(r, I, M(T(x, 0, 1.0), RY(math.pi + 0.5*(1 if q == 0 else -1))), t, coat=[(0.7, 0.35, 0.4), (0.3, 0.4, 0.55)][q], skirt=q == 0, hat='bowler' if q else None, arms=0.6)
def pool(r, I, t, s):
    box(r, I, (0, -0.1, 0), (30, 0.2, 30), (0.85, 0.8, 0.68), mat=1); box(r, I, (0, 0.02, 0.6), (5.2, 0.1, 3.8), WHITE); box(r, I, (0, 0.05, 0.6), (4.8, 0.14, 3.4), (0.15, 0.6, 0.85), spec=1.6, shin=90)
    for q in range(6): box(r, I, (-2 + 0.8*q, 0.14, 0.6 + 0.9*math.sin(q*2 + t)), (0.5, 0.02, 0.06), (0.8, 0.95, 1.0), emis=0.6)
    m = M(T(-0.2, 0.15 + 0.1*math.sin(t*5), -0.2), RY(0.35 + 0.15*math.sin(t*3)), RX(-0.1)); col = (0.42, 0.52, 0.62); J = []
    J.append(it(r, 'sph', M(T(0, 1.0, 0), S(0.62, 1.15, 0.55)), col)); J.append(it(r, 'sph', M(T(0, 0.85, 0.16), S(0.46, 0.95, 0.44)), WHITE)); J.append(it(r, 'cone', M(T(0, 2.45, 0), S(0.42, -0.75, 0.4)), col))
    op = 0.5 + 0.5*abs(math.sin(t*8)); J.append(it(r, 'sph', M(T(0, 1.5, 0.45), S(0.36, 0.08 + 0.14*op, 0.16)), (0.35, 0.04, 0.06)))
    for q in range(7):
        x = -0.27 + 0.09*q; spike(r, J, (x, 1.58 + 0.12*op, 0.58 - abs(x)*0.25), (x, 1.5 + 0.1*op, 0.6 - abs(x)*0.25), 0.045, WHITE); spike(r, J, (x, 1.42 - 0.12*op, 0.58 - abs(x)*0.25), (x, 1.5 - 0.1*op, 0.6 - abs(x)*0.25), 0.045, WHITE)
    for sx in (-1, 1):
        sph(r, J, (sx*0.24, 1.95, 0.42), 0.085, WHITE); sph(r, J, (sx*0.24, 1.95, 0.49), 0.04, BLACK); box(r, J, (sx*0.25, 2.07, 0.45), (0.22, 0.045, 0.06), BLACK, rot=RZ(sx*0.35))
        J.append(it(r, 'cone', M(T(sx*1.15, 1.0 + 0.2*math.sin(t*9)*sx, 0.15), RZ(sx*math.pi/2*0.8), S(0.28, 0.75, 0.1)), col))
    spike(r, J, (0, 1.2, -0.4), (0, 1.7, -1.1), 0.25, col); cyl(r, J, (0, 1.22, 0.58), (0, 1.12, 0.66), 0.05, GOLD, spec=1.4)   # whistle
    for x in J: x['model'] = m @ x['model']
    I.extend(J)
    cyl(r, I, (1.55, 0, -0.7), (1.55, 2.2, -0.7), 0.05, DKWOOD); box(r, I, (1.55, 2.0, -0.66), (1.25, 0.8, 0.07), WHITE)   # $ sign
    for dx, dy, w, h in ((0, 0.18, 0.3, 0.07), (-0.12, 0.09, 0.07, 0.15), (0, 0, 0.3, 0.07), (0.12, -0.09, 0.07, 0.15), (0, -0.18, 0.3, 0.07), (0, 0, 0.05, 0.56)): box(r, I, (1.55 + dx, 2.0 + dy, -0.6), (w, h, 0.04), (0.1, 0.55, 0.25))
    for q, (x, z) in enumerate([(-1.5, 1.4), (0.2, 1.75), (1.45, 1.2)]):   # swimmers with rings
        y = -0.75 + 0.06*math.sin(t*6 + q); Pk = M(T(x, y, z), RY(math.pi + 0.4*(1 - q))); person(r, I, M(Pk, S(0.75)), t, coat=[(0.9, 0.3, 0.3), GOLD, (0.3, 0.6, 0.4)][q], hair=(0.4, 0.22, 0.1), jaw=0.9, cheer=True, seed=q)
        I.append(it(r, 'ring', M(T(x, 0.2 + 0.06*math.sin(t*6 + q), z), RX(math.pi/2), S(0.36, 0.36, 1.2)), [(1, 0.6, 0.2), (0.95, 0.4, 0.6), (1, 0.9, 0.3)][q]))
def court(r, I, t, s):
    room(r, I, (0.42, 0.26, 0.17), (0.32, 0.2, 0.14))
    for q in range(5): box(r, I, (-2.8 + 1.4*q, 2.6, -2.9), (0.3, 5, 0.2), (0.52, 0.34, 0.22))
    box(r, I, (0, 0.65, -0.4), (3.0, 1.3, 0.7), WOOD); box(r, I, (0, 1.33, -0.4), (3.2, 0.08, 0.85), DKWOOD)
    slam = ss(T_1978 - 0.15, T_1978, t) if s == 12 else 0.0; up = 0.9 if s == 12 else 0.55 + 0.1*math.sin(t*4)
    J0 = M(T(0, 0.35, -1.0)); hp = np.array([0.75, 1.75 + up*(1 - slam), 0.0])
    person(r, I, J0, t, coat=BLACK, hair=(0.8, 0.8, 0.8), hands=[wp(J0, (-0.55, 1.1, 0.5)), hp + np.array([-0.35, 0.05, -0.15])], jaw=1.0 if s == 11 else 0.2, lean=0.25*ss(wt(11, 0), wt(11, 0) + .15, t) if s == 11 else 0)
    cyl(r, I, hp + np.array([-0.45, 0.02, -0.15]), hp, 0.035, WOOD); cyl(r, I, hp + np.array([0, -0.2, 0]), hp + np.array([0, 0.2, 0]), 0.14, DKWOOD)
    sq = 1 - 0.75*slam; can(r, I, M(T(0.75, 1.37, 0.0), S(1 + 0.5*slam, sq, 1 + 0.5*slam)), 0.62 if s == 12 else 0.5, col=PAINT, drip=0.5 + slam, band=(0.25, 0.4, 0.8))
def house(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.38, 0.58, 0.3)); sph(r, I, (5, 9, -16), 1.3, (1, 0.9, 0.5), emis=1.0, noshadow=True)
    box(r, I, (0, 1.5, -1.2), (4.2, 3.0, 3.0), (0.86, 0.85, 0.74))
    for q in range(9): box(r, I, (0, 0.2 + 0.33*q, 0.32), (4.22, 0.03, 0.03), (0.6, 0.6, 0.52))
    for q in range(16): a = RNG[q]; box(r, I, (-1.9 + 3.8*a[0], 0.3 + 2.5*a[1], 0.33), (0.12 + 0.2*a[2], 0.1 + 0.15*a[3], 0.03), (0.5, 0.36, 0.25), rot=RZ(a[4]))
    for q in range(5): box(r, I, (0, 3.12 + 0.27*q, -1.2), (3.9 - 0.82*q, 0.3, 2.9), (0.86, 0.85, 0.74))
    box(r, I, (0.0, 2.15, 0.35), (0.3, 0.26, 0.04), (0.5, 0.36, 0.25), rot=RZ(0.5))
    for sx in (-1, 1): box(r, I, (sx*1.25, 3.75, -1.2), (3.0, 0.15, 3.5), (0.42, 0.2, 0.18), rot=RZ(-sx*0.6))
    box(r, I, (0.9, 0.95, 0.35), (0.85, 1.9, 0.08), (0.35, 0.2, 0.14)); sph(r, I, (0.6, 0.95, 0.42), 0.05, GOLD); box(r, I, (-1.0, 1.75, 0.35), (1.0, 1.0, 0.06), (0.45, 0.65, 0.8), spec=1.4); box(r, I, (-1.0, 1.75, 0.4), (0.06, 1.0, 0.04), WHITE); box(r, I, (-1.0, 1.75, 0.4), (1.0, 0.06, 0.04), WHITE)
    Pm = M(T(-0.35, 0, 1.4), RY(2.7)); hd = wp(Pm, (-0.35, 1.5, 0.55)); person(r, I, Pm, t, coat=(0.95, 0.55, 0.1), legs=(0.25, 0.3, 0.45), hands=[hd, None], hat='cap', hatcol=GOLD)
    box(r, I, hd, (0.16, 0.34, 0.12), BLACK); b = 0.5 + 0.5*math.sin(t*18); box(r, I, hd + np.array([-0.0, 0.08, 0.08]), (0.12, 0.12, 0.03), (1.0, 0.2, 0.1), emis=0.3 + 0.7*b)
    I.append(it(r, 'cone', M(seg(hd, (-0.6, 1.25, 0.36), 1.0), S(0.25, 1, 0.25)), TOX, alpha=0.35, emis=1.0, order=2))
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []
    globals()[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    src = dict(nursery=(0.75, 1.15, 0.1, .4), book=(1.75, 1.55, -0.75, .3), clinic=(0.75, 1.45, 0.3, .2), board=(-0.75, 2.65, 0.4, .4), shop=(-0.3, 0.8, -2.2, 0.35)).get(st_)
    if src:   # toxic green fumes
        for j in range(46):
            a = RNG[j]; u = (t*0.55 + a[0]) % 1; out.append([src[0] + (a[1] - .5)*2*src[3] + 0.15*math.sin(t*3 + j), src[1] + 1.1*u, src[2] + (a[2] - .5)*2*src[3], 0.05*math.sin(math.pi*u) + 0.004, *TOX])
    if st_ == 'court' and s == 12 and t > T_1978:
        u = t - T_1978
        for j in range(120):
            a = RNG[400 + j]; th = a[0]*6.283; v = 1 + 3*a[1]; out.append([0.75 + v*u*math.cos(th), 1.5 + 2.2*u*a[3] - 3*u*u, 0.1 + v*u*math.sin(th), 0.05, *PAINT])
    if st_ == 'pool':
        for j in range(60):
            a = RNG[700 + j]; u = (t*1.6 + a[0]) % 1; th = a[1]*6.283; out.append([-0.2 + (0.6 + 0.6*u)*math.cos(th), 0.2 + 1.6*u - 1.7*u*u, -0.1 + (0.6 + 0.6*u)*math.sin(th), 0.035, 0.75, 0.92, 1.0])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def arrows(t): return []
def anchors(t): return dict(can=np.array([0.75, 0.6, 0.6]), chip=np.array([0.0, 2.15, 0.4]), whistle=np.array([-0.1, 1.35, 0.45]), standee=np.array([0.75, 1.8, 0.3]))
IMPACTS = sorted([(0.05, 1.0), (wt(1, 'toxic'), 0.8), (wt(1, 'coloring'), 0.9), (wt(2, 'warned'), 0.9), (wt(3, '1904'), 0.7), (wt(3, 'harming'), 0.7), (T_X1, 1.0), (T_X2, 1.0), (wt(5, 'not'), 1.0),
  (wt(6, 'cute'), 0.7), (wt(7, 'kids'), 0.8), (wt(8, 'guard'), 0.9), (wt(9, 'shark'), 1.0), (wt(9, 'swimming'), 0.7), (wt(10, 'banned'), 0.6), (wt(11, 0), 1.0), (wt(12, 'nope'), 1.0), (T_1978, 1.0), (wt(13, 'tested'), 0.8)])
GLITCH = [wt(1, 'this'), wt(5, 'not'), wt(8, 'one'), wt(12, 'nope')]
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
