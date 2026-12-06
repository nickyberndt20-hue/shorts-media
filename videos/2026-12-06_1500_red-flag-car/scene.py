import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M

TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']; DUR = TM['total']
def wt(sent, word, which='t0', occ=0):
    k = 0
    for w in WORDS:
        if w['s'] == sent and w['w'].strip(".,?!:'").lower().startswith(word.lower()):
            if k == occ: return w[which]
            k += 1
    raise KeyError((sent, word))
def cl(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, x):
    if b == a: return 1.0 if x >= a else 0.0
    t = cl((x-a)/(b-a)); return t*t*(3-2*t)
def ease(t): t = cl(t); return t*t*t*(t*(6*t-15)+10)
def eob(t): t = cl(t); c = 1.7; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

SENT_NAMES = ['hook', 'worse', 'law', 'flag', 'how', 'abc', 'guess', 'reveal', 'town', 'wait', 'nope', 'dropped', 'end']
EXTRA = [('hook2', wt(0, 'walking') - 0.06), ('worse2', wt(1, 'even') - 0.06), ('law2', wt(2, 'strict') - 0.06),
         ('flag2', wt(3, 'red') - 0.06), ('how2', wt(4, 'country') - 0.06), ('abc2', wt(5, 'b') - 0.06), ('abc3', wt(5, 'c') - 0.06),
         ('guess2', en(6) + 0.03), ('reveal2', wt(7, 'four') - 0.06), ('town2', wt(8, 'slower') - 0.06), ('town3', wt(8, 'just') - 0.06),
         ('wait2', wt(9, 'surely') - 0.06), ('nope2', wt(10, 'early') - 0.06), ('nope3', wt(10, 'obey') - 0.06),
         ('dropped2', wt(11, 'walker') - 0.06), ('dropped3', wt(11, 'dropped') - 0.06), ('law3', wt(2, 'sixty') - 0.06),
         ('end2', wt(12, 'comment') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] in '23' else n

T_WALK = wt(0, 'walking'); T_WORSE = wt(1, 'worse'); T_1865 = wt(2, 'eighteen'); T_STRICT = wt(2, 'strict'); T_RED = wt(3, 'red')
T_COUNTRY = wt(4, 'country'); T_A = wt(5, 'a'); T_B = wt(5, 'b'); T_C = wt(5, 'c'); T_GUESS = wt(6, 'guess'); T_TICK0 = en(6)
T_ITS = wt(7, 'it'); T_FOUR = wt(7, 'four'); T_TWO = wt(8, 'two'); T_SLOWER = wt(8, 'slower'); T_WAIT = wt(9, 'wait')
T_PASS = wt(9, 'pass'); T_NOPE = wt(10, 'nope'); T_OBEY = wt(10, 'obey'); T_1896 = wt(11, 'eighteen'); T_DROP = wt(11, 'dropped')
T_DID = wt(12, 'did')
T_BALL = T_ITS          # breakdown/riser drops into the reveal

BG = (0.72, 0.84, 0.95)
def BG_FOR(t): return BG
def SHADOW_FOR(n, t):
    bn = base(n)
    if bn in ('abc', 'guess', 'reveal'): return ((0, 1, -30), 6)
    if bn == 'law': return ((0, 0.8, 30), 4)
    cx = car_x(t)
    return ((cx + 1.5, 0.6, 0), 5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('ell', g.superellipsoid(1, 1, 16, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

SKIN = (0.93, 0.78, 0.65); FLAGRED = (0.9, 0.12, 0.1); GREEN = (0.40, 0.62, 0.30); ROAD = (0.62, 0.56, 0.46)

# ---------- motion ----------
def car_speed(t):
    bn = base(shot_of(t)[1])
    if bn == 'dropped': return 0.25 + 3.5*ss(T_DROP - 0.2, T_DROP + 0.4, t)
    if bn == 'town': return 0.12
    return 0.3
def car_x(t):
    # integrate speed roughly per shot (continuity is not needed across hard cuts)
    k, n, a, b = shot_of(t)
    bn = base(n)
    if bn == 'dropped':
        x0 = -1.0
        # numeric integral inside the shot
        N_ = 40; dt = (t - a)/N_ if t > a else 0
        return x0 + sum(car_speed(a + i*dt)*dt for i in range(N_))
    return -1.0 + (t - a)*car_speed(t)
def walker_x(t):
    bn = base(shot_of(t)[1])
    k, n, a, b = shot_of(t)
    if bn == 'town': return car_x(t) + 1.6 + (t - a)*0.35      # walker pulls away from the car
    if bn == 'dropped': return 1.0 + (t - a)*0.3
    return car_x(t) + 2.0
def walker_side(t):
    if shot_of(t)[1] in ('dropped2', 'dropped3'):
        return ss(T_1896 + 0.2, T_DROP + 0.1, t)*1.6
    return 0.0

def person(r, I, p, col, sc_=1.0, walk=0.0, t=0.0, face_dir=1):
    x, y, z = p
    sw = math.sin(t*9)*0.35*walk
    Pm = M(T(x, y, z), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.95, 0), S(0.2, 0.36, 0.15)), col, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.45, 0), S(0.15)), SKIN, spec=0.2))
    I.append(it(r, 'cyl', M(Pm, T(0, 1.58, 0), S(0.15, 0.04, 0.15)), (0.15, 0.12, 0.1)))   # hat brim
    I.append(it(r, 'cyl', M(Pm, T(0, 1.6, 0), S(0.1, 0.15, 0.1)), (0.15, 0.12, 0.1)))      # top hat
    for sgn in (-1, 1):
        a_ = sw*sgn
        hip = np.array([x, y + 0.62*sc_, z + sgn*0.08*sc_])
        foot = hip + np.array([math.sin(a_)*0.6*sc_*face_dir, -0.6*sc_, 0])
        I.append(it(r, 'cyl', seg(foot, hip, 0.055*sc_), (0.2, 0.2, 0.25)))
    I.append(it(r, 'sph', M(Pm, T(0.15*face_dir, 1.45, 0.06), S(0.02)), (0.1, 0.1, 0.1)))
    I.append(it(r, 'sph', M(Pm, T(0.15*face_dir, 1.45, -0.06), S(0.02)), (0.1, 0.1, 0.1)))

def flag_walker(r, I, t, x, z=0.0, sc_=1.0):
    person(r, I, (x, 0, z), (0.25, 0.3, 0.45), sc_=sc_, walk=1.0, t=t)
    hand = np.array([x + 0.12*sc_, 1.05*sc_, z + 0.18*sc_])
    top = hand + np.array([0.05, 1.0*sc_, 0.0])
    I.append(it(r, 'cyl', seg((x, 1.3*sc_, z + 0.12*sc_), hand, 0.04*sc_), (0.25, 0.3, 0.45)))
    I.append(it(r, 'cyl', seg(hand - [0, 0.2*sc_, 0], top, 0.02*sc_), (0.45, 0.3, 0.15)))
    # waving flag made of 4 strips
    for j in range(4):
        ph = math.sin(t*10 - j*0.9)*0.12
        I.append(it(r, 'box', M(T(*(top + np.array([0.08 + j*0.13, -0.17, ph*j*0.6])*sc_)), R((0, 1, 0), ph*2), S(0.15*sc_, 0.34*sc_, 0.015)),
                    FLAGRED, spec=0.3, emis=0.1))

def old_car(r, I, t, x, z=0.0, col=(0.15, 0.25, 0.18), petrol=False, spin_speed=0.3):
    B = M(T(x, 0, z))
    I.append(it(r, 'box', M(B, T(0, 0.7, 0), S(1.5, 0.32, 0.8)), col, spec=0.5, shin=60))
    I.append(it(r, 'box', M(B, T(-0.45, 1.05, 0), S(0.25, 0.5, 0.8)), (0.35, 0.2, 0.12), spec=0.3))      # seat back
    if not petrol:
        # boiler + chimney (road engine look)
        I.append(it(r, 'cyl', M(B, T(0.45, 0.86, 0), S(0.25, 0.45, 0.25)), (0.2, 0.2, 0.22), spec=0.7))
        I.append(it(r, 'cyl', M(B, T(0.45, 1.3, 0), S(0.07, 0.55, 0.07)), (0.12, 0.12, 0.12), spec=0.6))
    else:
        I.append(it(r, 'box', M(B, T(0.55, 0.9, 0), S(0.4, 0.15, 0.7)), (0.75, 0.6, 0.25), spec=0.9))      # brass bonnet
        I.append(it(r, 'cyl', M(B, T(0.25, 0.9, 0), R((0, 0, 1), -0.5), S(0.03, 0.45, 0.03)), (0.1, 0.1, 0.1)))  # tiller
    # driver
    I.append(it(r, 'rb', M(B, T(-0.25, 1.1, 0), S(0.18, 0.3, 0.14)), (0.3, 0.2, 0.15), spec=0.2))
    I.append(it(r, 'sph', M(B, T(-0.22, 1.52, 0), S(0.14)), SKIN))
    I.append(it(r, 'cyl', M(B, T(-0.22, 1.63, 0), S(0.11, 0.12, 0.11)), (0.15, 0.12, 0.1)))
    ang = -x/0.38
    for wx, wr in ((0.5, 0.3), (-0.5, 0.38)):
        for sz in (-0.45, 0.45):
            W = M(B, T(wx, wr, sz), R((0, 0, 1), ang))
            I.append(it(r, 'cyl', M(W, R((1, 0, 0), math.pi/2), T(0, -0.04, 0), S(wr, 0.08, wr)), (0.12, 0.1, 0.08)))
            I.append(it(r, 'cyl', M(W, R((1, 0, 0), math.pi/2), T(0, -0.05, 0), S(wr*0.82, 0.1, wr*0.82)), (0.75, 0.55, 0.3)))
            for k in range(4):
                I.append(it(r, 'box', M(W, R((0, 0, 1), k*math.pi/4), T(0, 0, sz*0.13), S(0.03, wr*1.8, 0.03)), (0.35, 0.22, 0.12)))

def countryside(r, I, town=False):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(200, 0.1, 200)), GREEN, spec=0.05))
    I.append(it(r, 'box', M(T(0, 0.005, 0), S(200, 0.02, 2.6)), ROAD, spec=0.05))
    for k in range(-30, 30):
        x = k*2.2
        if not town:
            I.append(it(r, 'cyl', M(T(x + 0.6, 0, -3.2 - (k % 3)), S(0.1, 0.9, 0.1)), (0.4, 0.27, 0.15)))
            I.append(it(r, 'sph', M(T(x + 0.6, 1.3, -3.2 - (k % 3)), S(0.6, 0.65, 0.6)), (0.25, 0.5, 0.22)))
            # fence posts
            I.append(it(r, 'box', M(T(x, 0.3, 1.8), S(0.08, 0.6, 0.08)), (0.55, 0.4, 0.25)))
            I.append(it(r, 'box', M(T(x + 1.1, 0.45, 1.8), S(2.2, 0.06, 0.04)), (0.55, 0.4, 0.25)))
        else:
            h = 1.6 + (k % 3)*0.4
            col = [(0.75, 0.45, 0.35), (0.85, 0.8, 0.7), (0.6, 0.5, 0.45)][k % 3]
            I.append(it(r, 'box', M(T(x, h/2, -2.6), S(2.0, h, 1.5)), col, spec=0.1))
            I.append(it(r, 'box', M(T(x, h, -2.6), R((1, 0, 0), 0.785), S(2.05, 0.75, 0.75)), (0.35, 0.22, 0.2)))
            for wx in (-0.5, 0.5):
                I.append(it(r, 'box', M(T(x + wx, h*0.6, -1.84), S(0.35, 0.45, 0.02)), (0.75, 0.88, 1.0), emis=0.15))
            I.append(it(r, 'box', M(T(x, 0.06, -1.6), S(2.2, 0.12, 0.6)), (0.7, 0.7, 0.7)))

SIGN_X = (-1.3, 0.0, 1.3); SIGN_Z = -30.0
def sign(r, I, x, z, col_ring, pop=1.0, tilt=0.0, h=1.6):
    B = M(T(x, 0, z), R((0, 0, 1), tilt))
    I.append(it(r, 'cyl', M(B, S(0.05, h, 0.05)), (0.5, 0.5, 0.52), spec=0.6))
    D = M(B, T(0, h + 0.55*pop, 0), R((1, 0, 0), math.pi/2), S(pop))
    I.append(it(r, 'cyl', M(D, T(0, -0.04, 0), S(0.6, 0.06, 0.6)), col_ring, spec=0.4))
    I.append(it(r, 'cyl', M(D, T(0, -0.05, 0), S(0.47, 0.1, 0.47)), (0.97, 0.97, 0.95), spec=0.2))

def law_scene(r, t, I):
    Z = 30.0
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(20, 0.1, 20)), (0.45, 0.3, 0.18), spec=0.2))
    I.append(it(r, 'box', M(T(0, 0.45, Z), S(2.6, 0.9, 1.6)), (0.4, 0.25, 0.13), spec=0.3))
    # paper with text lines
    I.append(it(r, 'box', M(T(0, 0.91, Z), R((0, 1, 0), 0.1), S(1.1, 0.01, 1.4)), (0.95, 0.92, 0.82)))
    for j in range(9):
        I.append(it(r, 'box', M(T(-0.05 + 0.03*(j % 2), 0.92, Z - 0.55 + j*0.11), R((0, 1, 0), 0.1), S(0.8 - 0.25*(j % 3 == 2), 0.005, 0.03)), (0.3, 0.3, 0.3)))
    # stamp slams on "strict"
    k, n, a, b = shot_of(t)
    u = t - (T_STRICT + 0.05)
    y = 0.95 + (1.4 if u < -0.3 else (1.4*(1 - eob((u + 0.3)/0.3)) if u < 0 else 0.03*max(0, 1 - u*4)))
    I.append(it(r, 'cyl', M(T(0.2, y, Z + 0.3), S(0.25, 0.12, 0.25)), (0.5, 0.1, 0.1), spec=0.4))
    I.append(it(r, 'cyl', M(T(0.2, y + 0.12, Z + 0.3), S(0.06, 0.35, 0.06)), (0.35, 0.2, 0.1)))
    I.append(it(r, 'sph', M(T(0.2, y + 0.5, Z + 0.3), S(0.12)), (0.35, 0.2, 0.1)))
    if t > T_STRICT + 0.05:
        I.append(it(r, 'cyl', M(T(0.2, 0.915, Z + 0.3), S(0.24, 0.006, 0.24)), (0.85, 0.1, 0.1), emis=0.3))

def abc_scene(r, t, I):
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(0, -0.05, SIGN_Z), S(60, 0.1, 60)), GREEN))
    I.append(it(r, 'box', M(T(0, 0.005, SIGN_Z + 1.0), S(60, 0.02, 2.4)), ROAD))
    for j in range(8):
        I.append(it(r, 'sph', M(T(-7 + j*2, 1.2, SIGN_Z - 4 - (j % 2)), S(0.8)), (0.25, 0.5, 0.22)))
    times = (T_A, T_B, T_C)
    cols = ((0.9, 0.15, 0.12),)*3
    for j, x in enumerate(SIGN_X):
        pop = eob((t - times[j] + 0.05)/0.3) if bn == 'abc' else 1.0
        tilt = 0.0; ring = cols[j]
        if bn == 'guess':
            pop = 1 + 0.06*math.sin((t - a)*12 + j*2)
        if bn == 'reveal':
            if j == 0:
                pop = 1 + 0.35*eob((t - T_ITS)/0.3); ring = (0.2, 0.75, 0.3)
            else:
                tilt = (1 if j == 2 else -1)*1.4*ease((t - T_ITS - 0.1)/0.5)
        if pop > 0.02: sign(r, I, x, SIGN_Z, ring, pop, tilt)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'law': law_scene(r, t, I); return I
    if bn in ('abc', 'guess', 'reveal'): abc_scene(r, t, I); return I
    town = bn in ('town', 'nope')
    countryside(r, I, town=town)
    cx = car_x(t)
    if bn in ('wait', 'nope', 'dropped'):
        old_car(r, I, t, cx, col=(0.7, 0.12, 0.1), petrol=True)
    else:
        old_car(r, I, t, cx)
    if bn == 'worse':
        # speed sign with a question mark next to the road
        sign(r, I, cx + 4.0, -1.6, (0.9, 0.15, 0.12), 0.6 + 0.4*eob((t - a)/0.3))
    if bn == 'how':
        sign(r, I, cx + 3.4, -1.6, (0.9, 0.15, 0.12), 1.0)
    wx = walker_x(t)
    if bn != 'wait' or True:
        flag_walker(r, I, t, wx, z=0.5 + walker_side(t))
    if False:
        # a snail would win too: snail just ahead of the car
        sx = cx + 1.0 + (t - a)*0.16
        I.append(it(r, 'sph', M(T(sx, 0.12, 1.0), S(0.12)), (0.75, 0.55, 0.3), spec=0.4))
        I.append(it(r, 'rb', M(T(sx + 0.1, 0.04, 1.0), S(0.2, 0.04, 0.06)), (0.6, 0.65, 0.4)))
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((600, 4))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('law', 'abc', 'guess', 'reveal'):
        if bn == 'reveal' and t > T_ITS:
            for kk in range(120):
                sd = PS[kk]; u = (t - T_ITS)*1.5 + sd[0]*0.2
                p = np.array([SIGN_X[0] + (sd[1] - 0.5)*3*u, 2.2 + 2.5*u - 3*u*u, SIGN_Z + 0.5 + (sd[2] - 0.5)])
                c = [(1, 0.85, 0.2), (0.3, 0.8, 0.4), (0.3, 0.6, 1.0)][kk % 3]
                out.append([*p, 0.03, *c])
        return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
    cx = car_x(t)
    sp = car_speed(t)
    if base(n) not in ('wait', 'nope', 'dropped'):
        # chimney smoke puffs
        for kk in range(60):
            sd = PS[kk]; u = ((t*0.6 + sd[0]) % 1.0)
            p = np.array([cx + 0.45 - u*1.2 + (sd[1] - 0.5)*0.2, 1.9 + u*1.2, (sd[2] - 0.5)*0.3])
            out.append([*p, 0.04 + 0.08*u, 0.75, 0.75, 0.78])
    # dust behind the wheels, more when fast
    nd = int(30 + 120*min(1, sp/3))
    for kk in range(nd):
        sd = PS[100 + kk]; u = ((t*1.5 + sd[0]) % 1.0)
        p = np.array([cx - 0.7 - u*(0.6 + sp*0.5), 0.05 + u*0.3*sd[1], (sd[2] - 0.5)*1.0])
        out.append([*p, 0.03 + 0.04*u, 0.7, 0.62, 0.5])
    if bn == 'dropped' and t > T_DROP:
        for kk in range(80):
            sd = PS[300 + kk]
            L_ = (t*4 + sd[0]) % 1.0
            p = np.array([cx - 1.0 - L_*2.5, 0.3 + sd[1]*1.2, (sd[2] - 0.5)*1.2])
            out.append([*p, 0.02, 1.0, 1.0, 1.0])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')

def arrows(t):
    k, n, a, b = shot_of(t)
    if n == 'flag':
        cx = car_x(t); wx = walker_x(t)
        u = ss(a + 0.1, a + 0.5, t)
        return [((cx + 0.9, 0.25, 1.4), (cx + 0.9 + (wx - cx - 1.1)*u, 0.25, 1.4), (255, 210, 63), u)]
    return []

def anchors(t):
    cx = car_x(t); wx = walker_x(t)
    return dict(flag=np.array([wx + 0.45, 1.85, 0.5 + walker_side(t)]), walker=np.array([wx, 1.45, 0.5 + walker_side(t)]),
                car=np.array([cx, 1.0, 0.0]), driver=np.array([cx - 0.22, 1.55, 0.0]),
                signA=np.array([SIGN_X[0], 2.15, SIGN_Z]), signB=np.array([SIGN_X[1], 2.15, SIGN_Z]), signC=np.array([SIGN_X[2], 2.15, SIGN_Z]),
                sign=np.array([cx + 4.0, 2.15, -1.6]))

IMPACTS = sorted([(0.2, 1.0), (T_WALK, 0.7), (T_WORSE, 0.8), (T_STRICT + 0.05, 1.0), (T_RED, 0.7), (T_A, 0.6), (T_B, 0.6), (T_C, 0.6),
                  (T_ITS, 1.0), (T_TWO, 0.7), (T_SLOWER, 0.6), (T_NOPE, 1.0), (T_OBEY, 0.6), (T_DROP, 0.9)])
GLITCH = [T_WAIT, T_NOPE + 0.02]

def cam_follow(n, t):
    pass

C = {
 'hook': [((4.8, 1.0, 2.2), (0.6, 1.0, 0.1), 44), ((4.2, 1.0, 1.9), (0.6, 1.0, 0.1), 42)],
 'hook2': [((-2.6, 1.6, 2.4), (1.4, 1.0, 0.3), 44), ((-2.2, 1.5, 2.1), (1.5, 1.0, 0.3), 42)],
 'worse': [((1.2, 1.6, 3.8), (3.4, 1.5, -1.2), 46), ((1.5, 1.6, 3.4), (3.6, 1.6, -1.3), 44)],
 'worse2': [((3.6, 2.0, 1.6), (3.0, 2.0, -1.6), 44), ((3.5, 2.0, 1.3), (3.0, 2.1, -1.6), 42)],
 'law': [((0, 2.6, 32.0), (0, 0.9, 30.1), 44), ((0.2, 2.4, 31.7), (0, 0.9, 30.1), 42)],
 'law3': [((0.8, 1.8, 31.6), (0.0, 0.9, 30.0), 42), ((0.6, 1.7, 31.4), (0.0, 0.9, 30.0), 40)],
 'law2': [((0.5, 1.6, 31.4), (0.2, 0.95, 30.3), 40), ((0.45, 1.5, 31.2), (0.2, 0.95, 30.3), 38)],
 'flag': [((-2.8, 1.7, 4.4), (1.2, 0.9, 0.3), 46), ((-2.4, 1.6, 4.0), (1.3, 0.9, 0.3), 44)],
 'flag2': [((3.6, 1.6, 2.6), (1.9, 1.6, 0.5), 42), ((3.4, 1.7, 2.3), (2.0, 1.7, 0.5), 40)],
 'how': [((4.6, 1.3, 3.0), (0.8, 1.1, -0.3), 46), ((4.2, 1.3, 2.8), (0.8, 1.1, -0.3), 44)],
 'how2': [((1.0, 3.5, 6.0), (1.0, 0.6, -0.5), 48), ((1.0, 3.8, 6.6), (1.0, 0.6, -0.8), 50)],
 'abc': [((-1.2, 2.2, SIGN_Z + 3.2), (-1.3, 2.1, SIGN_Z), 46), ((-1.1, 2.2, SIGN_Z + 3.0), (-1.2, 2.1, SIGN_Z), 44)],
 'abc2': [((0.1, 2.2, SIGN_Z + 3.2), (0.0, 2.1, SIGN_Z), 46), ((0.05, 2.2, SIGN_Z + 3.0), (0.0, 2.1, SIGN_Z), 44)],
 'abc3': [((1.0, 2.2, SIGN_Z + 5.0), (0.8, 2.0, SIGN_Z), 52), ((0.2, 2.2, SIGN_Z + 7.0), (0.0, 1.9, SIGN_Z), 54)],
 'guess': [((0, 2.0, SIGN_Z + 8.8), (0, 1.9, SIGN_Z), 52), ((0, 2.0, SIGN_Z + 8.2), (0, 1.9, SIGN_Z), 52)],
 'guess2': [((0, 2.0, SIGN_Z + 8.2), (0, 1.9, SIGN_Z), 52), ((0, 2.0, SIGN_Z + 7.4), (0, 1.9, SIGN_Z), 52)],
 'reveal': [((-0.6, 2.2, SIGN_Z + 6.6), (-0.6, 1.9, SIGN_Z), 52), ((-0.9, 2.2, SIGN_Z + 5.6), (-0.9, 2.0, SIGN_Z), 50)],
 'reveal2': [((-1.3, 2.3, SIGN_Z + 4.4), (-1.3, 2.2, SIGN_Z), 46), ((-1.3, 2.3, SIGN_Z + 4.0), (-1.3, 2.2, SIGN_Z), 44)],
 'town': [((5.0, 1.4, 2.6), (1.0, 1.0, -0.2), 46), ((4.6, 1.4, 2.4), (1.0, 1.0, -0.2), 44)],
 'town3': [((-2.6, 1.5, 3.0), (1.0, 1.0, 0.2), 46), ((-2.3, 1.4, 2.7), (1.1, 1.0, 0.2), 44)],
 'town2': [((-0.3, 1.9, 7.4), (-0.3, 0.9, 0.0), 46), ((-0.1, 1.9, 7.0), (-0.1, 0.9, 0.0), 44)],
 'wait': [((-2.4, 1.3, 3.2), (-0.8, 0.9, 0.0), 46), ((-2.0, 1.2, 3.0), (-0.6, 0.9, 0.0), 44)],
 'wait2': [((0.2, 1.4, 2.4), (-0.6, 1.0, 0.0), 42), ((0.1, 1.4, 2.2), (-0.6, 1.0, 0.0), 40)],
 'nope': [((4.8, 1.6, 2.8), (0.6, 1.0, 0.0), 46), ((4.4, 1.5, 2.6), (0.6, 1.0, 0.0), 44)],
 'nope2': [((-1.6, 1.0, 2.6), (-0.6, 0.9, 0.0), 44), ((-1.4, 1.0, 2.4), (-0.4, 0.9, 0.0), 42)],
 'nope3': [((-3.4, 1.7, 4.2), (0.0, 0.9, 0.1), 46), ((-3.1, 1.7, 3.9), (0.1, 0.9, 0.1), 44)],
 'dropped': [((4.6, 1.3, 2.6), (0.4, 1.0, 0.3), 46), ((4.2, 1.3, 2.4), (0.4, 1.0, 0.3), 44)],
 'dropped2': [((2.4, 1.5, 4.6), (1.0, 1.0, 1.0), 46), ((2.5, 1.5, 4.4), (1.1, 1.0, 1.2), 44)],
 'dropped3': [((4.4, 0.8, 2.6), (0.0, 0.9, 0.0), 46), ((4.4, 0.8, 2.6), (1.0, 0.9, 0.0), 46)],
 'end': [((-2.4, 1.5, 2.2), (1.4, 1.0, 0.3), 44), ((-2.1, 1.4, 2.0), (1.5, 1.0, 0.3), 42)],
 'end2': [((4.0, 1.0, 1.9), (0.6, 1.0, 0.1), 42), ((4.8, 1.0, 2.2), (0.6, 1.0, 0.1), 44)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
FOLLOW = ('hook', 'hook2', 'worse', 'worse2', 'flag', 'flag2', 'how', 'how2', 'town', 'town2', 'town3', 'wait', 'wait2', 'nope', 'nope2', 'nope3', 'end', 'end2')
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n in FOLLOW:
        dx = car_x(t) + 1.0
        e = e + np.array([dx, 0, 0]); tg = tg + np.array([dx, 0, 0])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
