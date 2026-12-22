"""Paul Revere never yelled 'The British are coming' (history myth, brand TLTY 2i). Sets: night, poem, colonists, door, ride, patrol, other.
Riders, colonists and soldiers are generic low-poly figures (no likeness). Hidden loop detail: two lanterns glow in the church steeple."""
import kit
from kit import *
HERO0 = ((2.4, 1.6, 4.4), (0.0, 1.7, 0.0), 56)
HERO = ((2.1, 1.6, 4.0), (0.0, 1.7, 0.0), 56)
SPEC = [
 (0, None, 'night', HERO0, HERO),
 (0, 'paul', 'night', ((-1.4, 2.3, 2.6), (0.2, 2.5, 0.0), 52), ((-1.2, 2.3, 2.3), (0.2, 2.5, 0.0), 50)),
 (1, None, 'night', ((1.6, 2.2, 3.2), (0.0, 2.4, 0.0), 54), ((1.4, 2.2, 2.8), (0.0, 2.4, 0.0), 52)),
 (1, 'british', 'night', ((0.0, 3.2, 6.5), (0.0, 2.6, 0.0), 56), ((0.0, 3.0, 5.8), (0.0, 2.6, 0.0), 56)),
 (2, None, 'poem', ((0.0, 2.6, 3.6), (0.0, 1.2, 0.0), 56), ((0.0, 2.4, 3.2), (0.0, 1.2, 0.0), 56)),
 (2, 'got', 'poem', ((1.6, 1.8, 2.6), (0.0, 1.3, 0.0), 54), ((1.4, 1.7, 2.3), (0.0, 1.3, 0.0), 52)),
 (3, None, 'colonists', ((0.0, 1.8, 6.0), (0.0, 1.4, 0.0), 56), ((0.0, 1.8, 5.4), (0.0, 1.4, 0.0), 56)),
 (3, 'called', 'colonists', ((1.4, 1.7, 3.6), (0.0, 1.6, 0.0), 54), ((1.2, 1.7, 3.2), (0.0, 1.6, 0.0), 52)),
 (4, None, 'door', ((2.6, 1.9, 4.2), (0.0, 1.6, -0.5), 56), ((2.3, 1.9, 3.7), (0.0, 1.6, -0.5), 56)),
 (4, 'regulars', 'door', ((0.3, 2.4, 2.4), (-1.3, 2.2, 0.4), 50), ((0.2, 2.4, 2.1), (-1.3, 2.2, 0.4), 48)),
 (5, None, 'ride', ((0.0, 2.2, 7.5), (0.0, 1.6, 0.0), 56), ((0.0, 2.0, 6.8), (0.0, 1.6, 0.0), 56)),
 (5, 'way', 'ride', ((3.4, 1.4, 4.4), (0.0, 1.8, 0.0), 56), ((3.0, 1.4, 3.9), (0.0, 1.8, 0.0), 56)),
 (6, None, 'ride', ((1.1, 2.55, 1.1), (-0.1, 2.45, 0.2), 48), ((1.0, 2.55, 1.0), (-0.1, 2.45, 0.2), 44)),
 (7, None, 'patrol', ((0.0, 2.6, 7.4), (0.0, 1.5, 0.0), 56), ((0.0, 2.4, 6.6), (0.0, 1.5, 0.0), 56)),
 (7, 'caught', 'patrol', ((-2.6, 1.6, 3.8), (0.0, 1.8, 0.0), 56), ((-2.3, 1.6, 3.4), (0.0, 1.8, 0.0), 54)),
 (8, None, 'other', ((0.0, 2.0, 7.0), (0.0, 1.6, 0.0), 56), ((0.0, 2.0, 6.3), (0.0, 1.6, 0.0), 56)),
 (8, 'concord', 'other', ((3.0, 1.5, 3.8), (1.5, 1.7, 0.0), 56), ((2.7, 1.5, 3.4), (1.5, 1.7, 0.0), 54)),
 (9, None, 'poem', ((0.0, 2.8, 4.2), (0.0, 1.2, 0.0), 56), ((0.0, 2.6, 3.8), (0.0, 1.2, 0.0), 56)),
 (9, 'chad', 'poem', ((1.6, 2.2, 3.2), (0.0, 1.2, 0.0), 56), ((1.4, 2.1, 2.9), (0.0, 1.2, 0.0), 56)),
 (10, None, 'night', ((2.8, 1.7, 5.0), (0.0, 1.7, 0.0), 56), HERO),
 (10, 'hoped', 'night', HERO, HERO0),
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
NIGHT = (0.1, 0.13, 0.28); BROWN = (0.42, 0.26, 0.14); HORSE = (0.45, 0.28, 0.15); HORSE2 = (0.85, 0.82, 0.78); COAT = (0.25, 0.32, 0.5)
REDC = (0.78, 0.1, 0.08); ROAD = (0.4, 0.33, 0.24); GRASS = (0.18, 0.32, 0.2); HOUSE = (0.75, 0.68, 0.55); ROOF = (0.3, 0.2, 0.18)
BGS = dict(night=NIGHT, poem=(0.32, 0.22, 0.14), colonists=(0.55, 0.72, 0.85), door=NIGHT, ride=NIGHT, patrol=(0.16, 0.08, 0.12), other=NIGHT)
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.2, 0.25))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (25.0, 90.0)
T_BALL = wt(7, 'nope'); T_YELL = wt(1, 'never')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def tricorn(r, I, Pm, col=BLACK):
    I.append(it(r, 'cyl', M(Pm, T(0, 1.79, 0), S(0.17, 0.1, 0.17)), col))
    for q in range(3):
        a = q*2.094 + 0.52; I.append(it(r, 'box', M(Pm, T(0, 1.79, 0), RY(a), T(0, 0, 0.14), S(0.36, 0.07, 0.07)), col))
def colonist(r, I, P, t, coat=BROWN, hatc=BLACK, **kw):
    person(r, I, P, t, coat=coat, legs=(0.85, 0.82, 0.72), hair=(0.85, 0.85, 0.85), **kw)
    if hatc is not None: tricorn(r, I, M(P, RX(-0.25*kw.get('jaw', 0.0) - kw.get('lean', 0.0))), hatc)
def redcoat(r, I, P, t, **kw):
    person(r, I, P, t, coat=REDC, legs=WHITE, hair=(0.3, 0.2, 0.1), **kw); tricorn(r, I, M(P, RX(-0.25*kw.get('jaw', 0.0))))
    I.append(it(r, 'box', M(P, T(0, 1.1, 0.19), S(0.3, 0.06, 0.02)), WHITE)); I.append(it(r, 'box', M(P, RZ(0.7), T(0, 1.15, 0.2), S(0.05, 0.55, 0.02)), WHITE))
def horse(r, I, P, t, col=HORSE, gallop=1.0, rider=True, rcoat=COAT, jaw=0.0, rear=0.0, hands=None):
    H = M(P, T(0, 0.15*rear, 0), RZ(0.35*rear))
    ph = t*11*gallop; bob = 0.06*gallop*abs(math.sin(ph))
    B = M(H, T(0, 1.15 + bob, 0))
    I.append(it(r, 'rb', M(B, S(0.85, 0.34, 0.3)), col, spec=0.6))
    cyl(r, I, wp(B, (0.55, 0.15, 0)), wp(B, (0.85, 0.7, 0)), 0.15, col)
    hd = wp(B, (1.02, 0.72, 0)); I.append(it(r, 'rb', M(T(*hd), RZ(-0.5), S(0.32, 0.13, 0.13)), col, spec=0.6))
    for sz in (-1, 1): I.append(it(r, 'cone', M(T(*wp(B, (0.86, 0.95, 0.07*sz))), S(0.04, -0.14, 0.04)), col))
    cyl(r, I, wp(B, (0.5, 0.55, 0)), wp(B, (-0.1, 0.42, 0)), 0.05, BLACK)   # mane
    cyl(r, I, wp(B, (-0.82, 0.1, 0)), wp(B, (-1.05, -0.45 + 0.1*math.sin(ph), 0)), 0.06, BLACK)
    for j, (x, sz) in enumerate(((0.55, 1), (0.55, -1), (-0.6, 1), (-0.6, -1))):
        sw = 0.5*gallop*math.sin(ph + j*1.6)
        top = wp(B, (x, -0.1, 0.15*sz)); foot = wp(B, (x + 0.85*math.sin(sw), -0.1 - 0.85*math.cos(sw), 0.15*sz))
        cyl(r, I, top, foot, 0.06, col); sph(r, I, foot, 0.07, BLACK)
    if rider:
        R_ = M(B, T(-0.1, -0.35, 0), RY(math.pi/2), RX(0.1))
        person(r, I, R_, t, coat=rcoat, legs=(0.85, 0.82, 0.72), hair=(0.3, 0.2, 0.1), jaw=jaw, hands=hands)
        tricorn(r, I, M(R_, RX(-0.25*jaw)))
def houses(r, I, n=5, z=-3.5):
    for q in range(n):
        x = -6 + 3*q; h = 1.8 + 0.4*(q % 2)
        box(r, I, (x, h/2, z), (2.2, h, 2.0), HOUSE); I.append(it(r, 'cone', M(T(x, h + 0.75, z), RY(0.785), S(1.75, -0.8, 1.6)), ROOF))
        box(r, I, (x + 0.5, 1.0, z + 1.01), (0.45, 0.4, 0.03), (1.0, 0.8, 0.4), emis=0.9)
def steeple(r, I, x=4.5, z=-7.0, t=0):
    box(r, I, (x, 2.5, z), (1.6, 5.0, 1.6), WHITE); box(r, I, (x, 5.6, z), (1.0, 1.2, 1.0), WHITE)
    I.append(it(r, 'cone', M(T(x, 8.2, z), RY(0.785), S(0.75, -2.2, 0.75)), (0.6, 0.6, 0.65)))
    for dx in (-0.22, 0.22): sph(r, I, (x + dx, 5.6, z + 0.52), 0.13 + 0.01*math.sin(t*9 + dx*20), (1.0, 0.75, 0.3), emis=1.0)   # the two lanterns
def ground(r, I, col=GRASS):
    box(r, I, (0, -0.06, 0), (60, 0.1, 60), col, spec=0.1); box(r, I, (0, -0.0, 0.2), (60, 0.04, 2.6), ROAD, spec=0.1)
def moon(r, I): sph(r, I, (-5, 9, -20), 1.6, (1, 0.97, 0.85), emis=1.0)
def night(r, I, t, s):
    ground(r, I); houses(r, I); steeple(r, I, t=t); moon(r, I)
    yell = s in (0, 1, 10)
    horse(r, I, M(T(0, 0, 0.3)), t, jaw=1.4 if yell else 0.2, hands=None)
    if s == 1:
        u = pop(t, T_YELL); P = M(T(0, 0, 0.3))
        box(r, I, (-0.6, 3.25, 0.4), (1.6*min(1, (t - st(1))/0.2 + 0.01), 0.6, 0.05), WHITE, emis=0.5)
        redx(r, I, (-0.6, 3.25, 0.5), u, 0.7)
def poem(r, I, t, s):
    box(r, I, (0, 0.45, 0), (3.6, 0.9, 2.2), DKWOOD, spec=0.3)
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(0.7*sx, 0.98, 0), RZ(-0.08*sx), S(1.35, 0.08, 1.6)), CREAM, emis=0.25))
        for q in range(6): box(r, I, (0.7*sx, 1.03 + 0.06*sx*-0.08*0, -0.55 + 0.2*q), (1.0 - 0.2*(q % 2), 0.01, 0.05), (0.25, 0.2, 0.15))
    qx = 0.9 + 0.08*math.sin(t*8); I.append(it(r, 'cone', M(T(qx, 1.55, 0.2), RZ(-0.5), S(0.06, -0.9, 0.06)), WHITE, spec=0.6))
    sph(r, I, (-1.4, 1.15, 0.6), (0.2, 0.25, 0.2), BLACK, spec=1.2)   # ink pot
    if s == 2 and t >= wt(2, 'got') - 0.06:
        redx(r, I, (0.7, 1.6, 0.2), pop(t, wt(2, 'got')), 0.6)
    I.append(it(r, 'cone', M(T(0, 4.0, 0), S(2.5, 4.0, 2.5)), (1, 0.85, 0.6), emis=0.6, alpha=0.08, order=1))
def colonists(r, I, t, s):
    ground(r, I, (0.3, 0.5, 0.25)); houses(r, I)
    for j, x in enumerate((-1.3, 0.0, 1.3)):
        colonist(r, I, M(T(x, 0, 0.4 + 0.2*(j % 2))), t, coat=(BROWN, (0.3, 0.4, 0.3), (0.45, 0.3, 0.35))[j], cheer=t > wt(3, 'called') - 0.1, seed=j, jaw=0.5)
def door(r, I, t, s):
    ground(r, I); moon(r, I)
    box(r, I, (0, 1.2, -1.5), (3.0, 2.4, 2.0), HOUSE); I.append(it(r, 'cone', M(T(0, 3.3, -1.5), RY(0.785), S(2.3, -1.1, 1.9)), ROOF))
    box(r, I, (0.6, 0.9, -0.48), (0.7, 1.6, 0.04), (1.0, 0.8, 0.4), emis=0.9)
    colonist(r, I, M(T(0.6, 0, -0.3), S(0.92)), t, coat=(0.5, 0.45, 0.4), hatc=None, jaw=0.9 if t > wt(4, 'regulars') else 0.3)
    horse(r, I, M(T(-1.5, 0, 0.6), RY(0.4)), t, gallop=0.15, jaw=0.5, hands=None)
    if t > wt(4, 'quietly') - 0.1:
        for q in range(6):
            a = RNG[500 + q]; u = (t*1.2 + a[0]) % 1
            sph(r, I, (-0.6 + 1.0*u, 2.3 + 0.2*math.sin(u*6 + q), 0.0 + 0.3*a[1]), 0.05*(1 - u), (0.8, 0.9, 1.0), emis=0.8)
def fence(r, I, t, sp=6.0):
    for q in range(16):
        x = ((q*1.6 - t*sp) % 25.6) - 12.8
        for z in (-1.6, 1.9): box(r, I, (x, 0.45, z), (0.12, 0.9, 0.12), DKWOOD)
    for z in (-1.6, 1.9): box(r, I, (0, 0.7, z), (25, 0.08, 0.06), WOOD)
def ride(r, I, t, s):
    ground(r, I); moon(r, I); fence(r, I, t)
    horse(r, I, M(T(0, 0, 0.2)), t, gallop=1.2, jaw=1.6 if s == 6 else 0.3, hands=None)
    if s == 6:
        for q in range(4):
            a = RNG[700 + q]; u = (t*1.4 + a[0]) % 1; sx = 1 if q % 2 else -1
            sph(r, I, (0.2*sx + 0.05, 2.55 - 0.3*u, 0.15 + 0.1*sx), 0.035*(1 - 0.4*u), (0.5, 0.8, 1.0), emis=0.7)
def patrol(r, I, t, s):
    ground(r, I); moon(r, I)
    u = ease((t - st(7))/0.5)
    for j, z in enumerate((-0.9, 0.2, 1.3)): redcoat(r, I, M(T(1.6 + 0.1*j, 0, z), RY(-math.pi/2)), t, hands=[None, wp(M(T(1.6, 0, z), RY(-math.pi/2)), (0.4, 1.6, 0.4))])
    horse(r, I, M(T(-1.2 + 0.6*(1 - u), 0, 0.2)), t, gallop=0.3, rear=0.8*math.sin(math.pi*cl((t - st(7))/0.9)), jaw=1.3)
def other(r, I, t, s):
    ground(r, I); moon(r, I); fence(r, I, t, 7.0)
    box(r, I, (3.2, 0.3, 0.2), (2.2, 0.2, 2.8), WOOD); [box(r, I, (2.2 + 0.5*q, 0.65, z), (0.08, 0.5, 0.08), DKWOOD) for q in range(5) for z in (-1.1, 1.5)]
    x = -2.0 + 3.2*ease((t - st(8))/1.8)
    horse(r, I, M(T(x, 0, 0.2)), t, col=HORSE2, gallop=1.2, rcoat=(0.2, 0.4, 0.25), jaw=0.6, hands=None)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('night', 'door', 'ride', 'patrol', 'other'):
        for j in range(60): a = RNG[3300 + j]; out.append([(a[1] - .5)*30, 4 + 8*a[2], -18 + 10*a[0], 0.03, 1.0, 1.0, 0.9])   # stars
    if s_ in ('ride', 'other'):
        for j in range(50): a = RNG[3100 + j]; u = (t*2 + a[0]) % 1; out.append([-0.8 - 2.0*u, 0.1 + 0.4*u*a[2], 0.2 + (a[1] - .5)*0.8, 0.06*(1 - u), *ROAD])
    burst(out, t, T_BALL, (0, 2.2, 0.3), 3600, 130, (0.95, 0.25, 0.2))
    burst(out, t, wt(8, 'concord'), (2.5, 2.0, 0.2), 3500, 110, (0.3, 1.0, 0.5))
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(lanterns=np.array([4.5, 5.6, -6.48]), quill=np.array([0.9, 1.4, 0.2]), poemred=np.array([0.7, 1.1, 0.0]), bridge=np.array([3.0, 0.6, 0.6]), patrol=np.array([1.6, 1.9, 0.2]))
IMPACTS = [(0.05, 1.0), (T_YELL, 1.0), (wt(1, 'british'), 0.8), (wt(2, 'got'), 1.0), (wt(3, 'called'), 0.8), (wt(4, 'regulars'), 0.8),
           (wt(5, 'way'), 0.8), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'caught'), 1.0), (wt(8, 'concord'), 0.9), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [T_YELL, wt(2, 'got'), T_BALL]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()[f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
