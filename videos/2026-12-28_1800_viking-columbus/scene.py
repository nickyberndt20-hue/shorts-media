"""School lied to you about Columbus: Vikings were in America by 1021, at least 470 years earlier (history myth, brand TLTY 2i).
Sets: sea (Viking longship riding big waves toward a green coast), school (classroom, teacher at the board, toy 1492 ship on the desk),
dig (grassy Newfoundland coast, sod houses, digger), wood (log with metal cut marks + tree rings, a sun flare lights one ring).
Hidden loop detail: in the first shot the ship already carries a stack of cut logs; the wood beat explains why they matter."""
import kit
from kit import *
K0 = ((4.4, 2.4, 5.6), (0.0, 1.6, 0.0), 54)
K1 = ((4.0, 2.3, 5.0), (0.0, 1.6, 0.0), 52)
SPEC = [
 (0, None, 'sea', K0, K1),
 (0, 'about', 'sea', ((2.6, 2.6, 5.2), (0.0, 2.0, 0.6), 50), ((2.3, 2.5, 4.7), (0.0, 2.0, 0.6), 48)),
 (1, None, 'sea', ((-6.0, 3.0, 6.5), (2.0, 1.2, -2.0), 56), ((-5.4, 2.8, 5.8), (2.5, 1.2, -2.0), 54)),
 (1, '470', 'sea', ((7.5, 1.4, 3.0), (0.0, 1.5, 0.0), 54), ((6.8, 1.4, 2.8), (0.0, 1.5, 0.0), 52)),
 (2, None, 'school', ((0.6, 1.8, 3.8), (0.0, 1.4, -1.0), 54), ((0.4, 1.75, 3.3), (0.0, 1.4, -1.0), 52)),
 (2, 'credit', 'school', ((-0.6, 1.4, 1.6), (0.4, 0.95, 0.0), 48), ((-0.5, 1.35, 1.4), (0.4, 0.95, 0.0), 46)),
 (3, None, 'dig', ((5.5, 3.2, 7.5), (0.0, 0.6, 0.0), 54), ((5.0, 3.0, 6.8), (0.0, 0.6, 0.0), 52)),
 (3, 'dug', 'dig', ((3.2, 1.7, 4.2), (0.8, 0.7, -0.6), 50), ((2.9, 1.65, 3.8), (0.8, 0.7, -0.6), 48)),
 (4, None, 'school', ((0.9, 1.6, 2.6), (0.0, 1.5, -1.0), 52), ((0.75, 1.6, 2.3), (0.0, 1.5, -1.0), 50)),
 (5, None, 'school', ((-0.15, 1.7, 0.2), (-0.7, 1.6, -0.9), 42), ((-0.2, 1.7, 0.1), (-0.7, 1.6, -0.9), 38)),
 (6, None, 'wood', ((1.6, 1.4, 3.0), (0.0, 0.8, 0.0), 52), ((1.4, 1.3, 2.6), (0.0, 0.8, 0.0), 50)),
 (6, 'metal', 'wood', ((1.0, 2.7, 4.4), (0.2, 1.1, 0.0), 50), ((0.9, 2.6, 4.0), (0.2, 1.1, 0.0), 48)),
 (7, None, 'wood', ((3.2, 1.6, 4.2), (0.4, 2.0, -1.5), 58), ((2.9, 1.6, 3.8), (0.4, 2.0, -1.5), 56)),
 (7, 'date', 'wood', ((-2.6, 1.0, 0.0), (-1.25, 0.8, 0.0), 44), ((-2.4, 1.0, 0.0), (-1.25, 0.8, 0.0), 40)),
 (8, None, 'sea', ((4.8, 2.0, 6.8), (0.0, 1.4, 0.0), 54), ((4.4, 2.0, 6.2), (0.0, 1.4, 0.0), 52)),
 (9, None, 'sea', ((5.8, 2.5, 7.3), (0.0, 1.3, 0.0), 55), K1),
 (9, 'hoped', 'sea', K1, K0),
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
SEA = (0.08, 0.3, 0.5); FOAM = (0.85, 0.92, 1.0); HULL = (0.42, 0.25, 0.12); SAIL1 = (0.85, 0.12, 0.1); SAIL2 = (0.95, 0.9, 0.8)
GRASS = (0.25, 0.5, 0.2); SOD = (0.35, 0.42, 0.18); EARTH = (0.4, 0.28, 0.16); BOARD = (0.1, 0.25, 0.18); IRON = (0.55, 0.57, 0.62); SUN = (1.0, 0.75, 0.2)
BGS = dict(sea=(0.45, 0.55, 0.72), school=(0.6, 0.5, 0.35), dig=(0.55, 0.7, 0.85), wood=(0.08, 0.06, 0.16))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 8.0)
FOG = (30.0, 120.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_DATE = wt(7, 'date')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def longship(r, I, Q, t, crew=True):
    I.append(it(r, 'rb', M(Q, T(0, 0.55, 0), S(0.9, 0.38, 3.2)), HULL, spec=0.8))
    I.append(it(r, 'box', M(Q, T(0, 0.86, 0), S(1.5, 0.05, 5.6)), mix(HULL, BLACK, 0.3)))
    for sz in (-1, 1):   # curled prow / stern
        cyl(r, I, wp(Q, (0, 0.8, sz*3.0)), wp(Q, (0, 1.8, sz*3.4)), 0.12, HULL)
    I.append(it(r, 'cone', M(Q, T(0, 1.95, 3.5), RX(1.2), S(0.18, 0.45, 0.18)), GOLD, spec=1.2))       # dragon head
    sph(r, I, wp(Q, (0, 1.85, 3.42)), 0.19, GOLD, spec=1.2)
    for k in range(7):    # shields along both sides
        for sx in (-1, 1): I.append(it(r, 'cyl', M(Q, T(sx*0.78, 0.82, -2.1 + 0.7*k), RZ(math.pi/2), S(0.22, 0.04, 0.22)), (SAIL1, SAIL2, GOLD)[(k + (sx > 0)) % 3], spec=1.0))
    cyl(r, I, wp(Q, (0, 0.8, 0)), wp(Q, (0, 4.2, 0)), 0.07, DKWOOD)
    cyl(r, I, wp(Q, (-1.4, 3.9, 0)), wp(Q, (1.4, 3.9, 0)), 0.05, DKWOOD)
    bill = 0.25 + 0.08*math.sin(t*2.3)
    for k in range(6): I.append(it(r, 'box', M(Q, T(-1.17 + 0.47*k, 2.55, bill), S(0.47, 2.7, 0.05)), SAIL1 if k % 2 == 0 else SAIL2))
    for k in range(4): cyl(r, I, wp(Q, (-0.4, 0.95 + 0.14*k, -2.0)), wp(Q, (0.4, 0.95 + 0.14*k, -2.0)), 0.07, (0.65, 0.48, 0.28))   # cut logs (hidden detail)
    if crew:
        for k, z in enumerate((-1.2, 1.4)): person(r, I, M(Q, T(0.25*(-1)**k, 0.85, z), S(0.75)), t, coat=(0.35, 0.3, 0.2), hair=(0.85, 0.6, 0.2), beard=(0.85, 0.6, 0.2), seed=k, arms=0.4)
def waves(r, I, t):
    box(r, I, (0, -0.05, 0), (90, 0.1, 70), SEA, spec=1.8, shin=60.0)
    for j in range(26):
        a = RNG[800 + j]; x = (a[0] - .5)*30; z = (a[1] - .7)*26
        box(r, I, (x + 0.6*math.sin(t*1.5 + j), 0.04, z), (1.2, 0.04, 0.12), FOAM, emis=0.2)
def sea(r, I, t, s):
    waves(r, I, t)
    for j in range(5): a = RNG[900 + j]; I.append(it(r, 'ico', M(T(-6 + 3*j, -0.3, -16 - 2*a[0]), S(3.5, 2.0 + a[1], 2.5)), GRASS))     # the green coast ahead
    rock = 0.12*math.sin(t*2.1) if s in (0, 9) else 0.06*math.sin(t*1.7)
    Q = M(T(0, 0.12*math.sin(t*2.5), 0), RY(-0.35), RX(rock), RZ(0.05*math.sin(t*1.3)))
    longship(r, I, Q, t)
def school(r, I, t, s):
    room(r, I, (0.82, 0.74, 0.55), (0.5, 0.35, 0.2), z=-1.8)
    box(r, I, (0, 1.7, -1.86), (2.6, 1.2, 0.04), BOARD)
    for k in range(3): box(r, I, (-0.8 + 0.55*k, 1.95 - 0.12*k, -1.83), (0.4 + 0.1*k, 0.04, 0.01), WHITE, emis=0.5)       # chalk lines
    box(r, I, (0.4, 0.75, 0.0), (1.1, 0.06, 0.7), WOOD); [cyl(r, I, (0.4 + 0.45*sx, 0, 0.25*sz), (0.4 + 0.45*sx, 0.72, 0.25*sz), 0.03, GREY) for sx in (-1, 1) for sz in (-1, 1)]
    q = M(T(0.4, 0.78, 0.0), RY(0.6 + 0.3*math.sin(t*0.8)), S(0.12))           # toy 1492 ship on the desk
    I.append(it(r, 'rb', M(q, T(0, 0.5, 0), S(0.9, 0.5, 2.0)), (0.55, 0.35, 0.18))); cyl(r, I, wp(q, (0, 0.8, 0)), wp(q, (0, 3.6, 0)), 0.08*0.12/0.12*0.1, DKWOOD)
    for k, y in enumerate((1.6, 2.6)): I.append(it(r, 'box', M(q, T(0, y, 0), S(1.4 - 0.3*k, 0.8, 0.05)), WHITE))
    cr = t > wt(2, 'credit') - 0.1
    if s == 2 and cr: I.append(it(r, 'sph', M(T(0.4, 1.4, 0.0), S(0.06 + 0.01*math.sin(t*20))), GOLD, emis=0.9))      # gold "credit" star
    pt = M(T(-0.7, 0, -0.9), RY(0.5))
    kw = dict(hands=(None, wp(pt, (0.5, 1.85 + 0.05*math.sin(t*8), 0.35))))
    if s == 5: kw = dict(jaw=1.4)
    person(r, I, pt, t, coat=(0.45, 0.2, 0.3), hair=(0.25, 0.15, 0.08), hat='bowler' if False else None, **kw)
def sodhouse(r, I, c, w=2.4, d=1.6, rot=0.0):
    Q = M(T(*c), RY(rot)); I.append(it(r, 'box', M(Q, T(0, 0.45, 0), S(w, 0.9, d)), SOD)); I.append(it(r, 'rb', M(Q, T(0, 0.9, 0), S(w*0.55, 0.35, d*0.55)), GRASS))
    I.append(it(r, 'box', M(Q, T(0, 0.35, d/2 + 0.01), S(0.4, 0.7, 0.02)), BLACK))
def dig(r, I, t, s):
    box(r, I, (0, -0.05, 0), (70, 0.1, 50), GRASS); box(r, I, (0, -0.04, -18), (90, 0.1, 20), SEA, spec=1.8)
    u = ss(st(3), wt(3, 'houses'), t) if s == 3 else 1.0
    for k, (x, z) in enumerate(((-2.2, -1.2), (0.6, -1.8), (3.2, -0.8))):
        sodhouse(r, I, (x, -0.9*(1 - u) if k == 1 else 0.0, z), rot=0.2*k)
    box(r, I, (0.6, 0.0, 0.2), (2.0, 0.04, 1.2), EARTH)
    dg = M(T(1.4, 0, 0.6), RY(-0.9)); sh = 0.3*math.sin(t*9)
    person(r, I, dg, t, coat=(0.2, 0.45, 0.65), hair=(0.3, 0.2, 0.1), hat='bowler', hatcol=(0.55, 0.45, 0.3), jaw=1.2 if t > wt(3, 'viking') - 0.1 else 0.2,
           hands=(wp(dg, (-0.2, 1.0 + sh, 0.5)), wp(dg, (0.2, 1.1 + sh, 0.5))))
    cyl(r, I, wp(dg, (0, 0.05 + sh*0.5, 0.75)), wp(dg, (0, 1.2 + sh, 0.45)), 0.03, DKWOOD); box(r, I, tuple(wp(dg, (0, 0.05 + sh*0.5, 0.78))), (0.2, 0.25, 0.04), IRON, spec=1.6)
LOG = np.array([0.0, 0.8, 0.0])
def wood(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), (0.2, 0.16, 0.12))
    I.append(it(r, 'cyl', M(T(1.2, 0.8, 0), RZ(math.pi/2), S(0.62, 2.4, 0.62)), WOOD, spec=0.4))      # log lying along x, end face at x=-1.2
    for k in range(9):    # tree rings on the end face
        rr = 0.07 + 0.06*k; glow = 1.0 if (k == 5 and s == 7 and t > T_DATE - 0.1) else 0.0
        I.append(it(r, 'ring', M(T(-1.215, 0.8, 0), RY(math.pi/2), S(rr, rr, rr)), mix(DKWOOD, (1.0, 0.85, 0.2), glow), emis=0.2 + 1.0*glow))
    for k in range(4):    # clean metal cut marks along the log
        cu = pop(t, T_NOPE + 0.15*k, 0.2) if s == 6 else 1.0
        I.append(it(r, 'box', M(T(-0.4 + 0.45*k, 1.41, 0.05), RY(0.3), S(0.07, 0.05, 0.05 + 0.5*cu)), (1.0, 0.9, 0.62), emis=0.45))
    if s == 6:     # iron blade sweeps in
        u = ss(T_NOPE + 0.2, wt(6, 'metal'), t); bx = 1.8 - 1.2*u
        box(r, I, (bx, 1.45 + 0.1*math.sin(t*12), 0.25), (0.42, 0.28, 0.04), IRON, spec=2.2, shin=80.0); cyl(r, I, (bx + 0.2, 1.45, 0.25), (bx + 1.2, 1.7, 0.25), 0.035, DKWOOD)
    if s == 7:     # the sun throws a storm at the tree
        sph(r, I, (2.2, 3.6, -3.5), 0.9 + 0.05*math.sin(t*6), SUN, emis=1.0)
        for k in range(8): a = k*0.785 + t*0.8; spike(r, I, (2.2 + 0.9*math.cos(a), 3.6 + 0.9*math.sin(a), -3.5), (2.2 + 1.5*math.cos(a), 3.6 + 1.5*math.sin(a), -3.5), 0.12, (1.0, 0.55, 0.1), emis=1.0)
SETF = dict(sea=sea, school=school, dig=dig, wood=wood)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'sea':
        for j in range(120):
            a = RNG[2200 + j]; u = (t*0.9 + a[0]) % 1; th = a[1]*6.283
            out.append([0.9*math.sin(th) + 0.3*math.cos(t), 0.3 + 1.1*u - 1.4*u*u, 3.2*math.cos(th)*0.4 + 2.8, 0.035*(1 - u) + 0.006, *FOAM])
    if s_ == 'wood' and s == 7:
        for j in range(160):
            a = RNG[2600 + j]; u = (t*0.6 + a[0]) % 1
            p0 = np.array([2.2, 3.6, -3.5]); p1 = np.array([-1.2, 0.8, 0.0]) + (a[1:4] - .5)*0.5
            p = p0*(1 - u) + p1*u; out.append([*p, 0.012, 1.0, 0.6 + 0.3*a[4], 0.2])
    if s_ == 'dig':
        burst(out, t, wt(3, 'dug'), (1.0, 0.2, 0.4), 3100, 80, (0.4, 0.28, 0.16), 0.7, 1.6, 0.04)
    burst(out, t, T_NOPE, (0.3, 1.45, 0.25), 3600, 90, (1.0, 0.85, 0.4), 0.6, 1.5, 0.015)
    burst(out, t, T_DATE, (-1.3, 0.8, 0.0), 3800, 80, (1.0, 0.9, 0.3), 0.6, 1.0, 0.01)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(ship=np.array([0.0, 2.2, 0.0]), logs=np.array([0.0, 1.2, -1.9]), houses=np.array([0.6, 1.1, -1.8]), ring=np.array([-1.22, 1.13, 0.0]),
                cuts=np.array([0.05, 1.43, 0.05]), toy=np.array([0.4, 1.05, 0.0]), board=np.array([0.0, 2.2, -1.85]))
IMPACTS = [(0.05, 1.0), (wt(0, 'columbus'), 0.8), (wt(1, 'vikings'), 0.8), (wt(1, '470'), 1.0), (wt(2, 'columbus'), 0.6), (wt(2, 'credit'), 0.7),
           (wt(3, 'dug'), 0.8), (wt(3, 'houses'), 0.7), (wt(4, 'legends'), 0.5), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, 'metal'), 0.9),
           (wt(7, 'storm'), 0.8), (T_DATE, 0.8), (wt(7, '1021'), 1.0), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, '470'), T_NOPE, wt(7, '1021')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
