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
def mix(a, b, u): return tuple(np.array(a)*(1-u) + np.array(b)*u)

SENT_NAMES = ['hook', 'world', 'knock', 'fix', 'loved', 'notclose', 'exhaust', 'wait', 'nope', 'poison', 'kids', 'last', 'end']
EXTRA = [('hook2', wt(0, 'on') - 0.06), ('world2', wt(1, '100') - 0.06), ('knock2', wt(2, 'knocked') - 0.06),
         ('fix2', wt(3, 'splash') - 0.06), ('loved2', wt(4, 'cheap') - 0.06), ('loved3', wt(4, 'everyone') - 0.06),
         ('notclose2', wt(5, 'not') - 0.06), ('exhaust2', wt(6, 'into') - 0.06), ('wait2', wt(7, 'safe') - 0.06),
         ('nope2', wt(8, 'rubbed') - 0.06), ('poison2', wt(9, 'poisoning') - 0.06), ('kids2', wt(10, 'brains') - 0.06),
         ('last2', wt(11, '2021') - 0.06), ('hook3', wt(0, 'petrol') - 0.06), ('last3', wt(11, 'selling') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] in '234' else n

T_PURP = wt(0, 'purpose'); T_100 = wt(1, '100'); T_KNOCK = wt(2, 'knocked'); T_RATTLE = wt(2, 'rattled')
T_SPLASH = wt(3, 'splash'); T_FUEL = wt(3, 'fuel'); T_CHEAP = wt(4, 'cheap'); T_EVERY = wt(4, 'everyone')
T_NOT = wt(5, 'not'); T_PUFF = wt(6, 'puffed'); T_AIR = wt(6, 'air'); T_WAIT = wt(7, 'wait'); T_SAFE = wt(7, 'safe')
T_NOPE = wt(8, 'nope'); T_RUB = wt(8, 'rubbed'); T_HANDS = wt(8, 'hands'); T_POIS = wt(9, 'poisoning')
T_KIDS = wt(10, 'kids'); T_BRAIN = wt(10, 'brains'); T_STOP = wt(11, 'stopped'); T_2021 = wt(11, '2021'); T_WOULD = wt(12, 'would')
T_BALL = T_NOPE

LEAD = (0.55, 0.58, 0.64); SMOKE = (0.38, 0.38, 0.40)
CAR = (0.72, 0.16, 0.14); TIRE = (0.08, 0.08, 0.09); CHROME = (0.85, 0.86, 0.9)
SKIN = (0.93, 0.78, 0.65); COAT = (0.93, 0.93, 0.95)
BG_DAY = (0.80, 0.84, 0.88); BG_HAZE = (0.62, 0.60, 0.56); BG_SPACE = (0.02, 0.03, 0.07); BG_ENG = (0.10, 0.10, 0.12)
def BG_FOR(t):
    n = base(shot_of(t)[1])
    if n in ('world', 'last'): return BG_SPACE
    if n == 'knock': return BG_ENG
    if n in ('exhaust', 'kids', 'notclose'): return mix(BG_DAY, BG_HAZE, 0.3 + 0.7*ss(T_PUFF, T_AIR + 0.4, t)) if n == 'exhaust' else BG_HAZE
    if n in ('hook', 'end'): return mix(BG_DAY, BG_HAZE, 0.6)
    return BG_DAY
def SHADOW_FOR(n, t):
    b = base(n)
    if b in ('world', 'last'): return ((0, 1, 80), 3)
    if b == 'knock': return ((0, 1, 40), 3)
    if b in ('wait', 'nope', 'poison'): return ((0, 0.8, -40), 3)
    if b == 'kids': return ((0, 0.8, 120), 3.5)
    return ((0, 0.6, 0), 4.5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

# ---------------- street ----------------
def car_x(t):
    n = base(shot_of(t)[1]); a = shot_of(t)[2]
    if n in ('loved', 'notclose'): return -1.0 + (t - a)*1.6
    if n == 'exhaust': return 0.3 + (t - a)*0.9
    return 0.0
def car(r, I, x, z, t, col=CAR, rough=0.0):
    jig = rough*0.03*math.sin(t*41)
    B = M(T(x, 0.0 + jig, z))
    I.append(it(r, 'rb', M(B, T(0, 0.42, 0), S(0.95, 0.2, 0.42)), col, spec=0.7, shin=60))
    I.append(it(r, 'rb', M(B, T(-0.15, 0.72, 0), S(0.45, 0.17, 0.38)), mix(col, (0.1, 0.1, 0.1), 0.25), spec=0.6))
    I.append(it(r, 'box', M(B, T(-0.15, 0.73, 0), S(0.8, 0.22, 0.7)), (0.6, 0.75, 0.85), spec=1.0, alpha=0.85, order=1, center=(x, 0.7, z)))
    for sx in (-0.6, 0.6):
        for sz in (-0.42, 0.42):
            I.append(it(r, 'cyl', M(B, T(sx, 0.22, sz), R((1, 0, 0), math.pi/2), R((0, 1, 0), -t*8), S(0.22, 0.08, 0.22), T(0, -0.5, 0)), TIRE))
            I.append(it(r, 'cyl', M(B, T(sx, 0.22, sz + 0.06*np.sign(sz)), R((1, 0, 0), math.pi/2), S(0.1, 0.02, 0.1)), CHROME, spec=1.0))
    for sz in (-0.25, 0.25):
        I.append(it(r, 'sph', M(B, T(0.94, 0.48, sz), S(0.07)), (1.0, 0.95, 0.7), emis=0.6))
    I.append(it(r, 'cyl', M(B, T(-0.95, 0.27, 0.25), R((0, 0, 1), math.pi/2), S(0.05, 0.2, 0.05), T(0, -0.5, 0)), CHROME, spec=1.0))
EXH_OFF = np.array([-1.08, 0.27, 0.25])

def street(r, I, t, ncars=1):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(60, 0.1, 30)), (0.36, 0.36, 0.38), spec=0.1))
    I.append(it(r, 'box', M(T(0, 0.0, -2.0), S(60, 0.12, 1.6)), (0.62, 0.6, 0.56)))
    for k in range(-12, 13):
        I.append(it(r, 'box', M(T(k*1.4, 0.01, 1.0), S(0.6, 0.02, 0.08)), (0.9, 0.85, 0.5)))
    rng = np.random.default_rng(3)
    for k in range(-10, 11):
        h = 1.6 + rng.random()*2.6; c = mix((0.62, 0.48, 0.38), (0.78, 0.74, 0.66), rng.random())
        I.append(it(r, 'box', M(T(k*1.5, h/2, -3.6 - rng.random()*0.5), S(1.35, h, 1.2)), c, spec=0.05))
        for wy in np.arange(0.6, h - 0.3, 0.55):
            for wx in (-0.35, 0.35):
                I.append(it(r, 'box', M(T(k*1.5 + wx, wy, -2.95), S(0.22, 0.28, 0.02)), (0.25, 0.3, 0.38), spec=0.8))
    # fuel pump (1920s style)
    P = np.array([-2.0, 0, -1.2])
    I.append(it(r, 'cyl', M(T(*P), S(0.22, 1.5, 0.22)), (0.85, 0.75, 0.15), spec=0.5))
    I.append(it(r, 'sph', M(T(*(P + [0, 1.68, 0])), S(0.26, 0.26, 0.26)), (0.95, 0.95, 0.85), emis=0.3))
    I.append(it(r, 'box', M(T(*(P + [0, 0.95, 0.2])), S(0.3, 0.3, 0.04)), (0.25, 0.27, 0.32), spec=0.6))
    cx = car_x(t)
    car(r, I, cx, 0.3, t, rough=0.0)
    if ncars > 1:
        cols = [(0.15, 0.3, 0.6), (0.1, 0.45, 0.25), (0.75, 0.6, 0.15), (0.2, 0.2, 0.22)]
        for j in range(ncars - 1):
            x = ((t*1.2 + j*3.1) % 14) - 7
            car(r, I, x if j % 2 == 0 else -x - 3, -0.75, t, col=cols[j % 4])

# ---------------- globe ----------------
CONT = [(0.3, 0.5), (-0.4, 0.2), (1.2, 0.8), (2.2, -0.2), (3.0, 0.6), (4.2, -0.5), (5.0, 0.3), (0.9, -0.6)]
def globe(r, I, t, haze=0.0, pump=False):
    Z = 80.0; C0 = np.array([0, 1.0, Z])
    spin = t*0.5 + (2.5*ss(T_100 - 0.2, T_100 + 0.8, t) if base(shot_of(t)[1]) == 'world' else 0)
    I.append(it(r, 'sph', M(T(*C0), S(1.0)), mix((0.15, 0.4, 0.8), SMOKE, haze*0.4), spec=0.6, shin=50))
    for (lo, la) in CONT:
        a = lo + spin
        p = C0 + np.array([math.cos(la)*math.sin(a), math.sin(la), math.cos(la)*math.cos(a)])*0.93
        I.append(it(r, 'sph', M(T(*p), S(0.32, 0.25, 0.32)), mix((0.25, 0.6, 0.3), (0.45, 0.42, 0.38), haze*0.6), spec=0.2))
    if haze > 0:
        I.append(it(r, 'sph', M(T(*C0), S(1.12)), SMOKE, alpha=0.35*haze, order=1, center=tuple(C0)))
    if pump:
        P = C0 + np.array([0.0, 1.0, 0.0])
        sq = ss(T_2021 - 0.1, T_2021 + 0.25, t)
        I.append(it(r, 'cyl', M(T(*P), S(0.09, 0.45*(1 - 0.4*sq), 0.09)), (0.85, 0.75, 0.15), spec=0.5))
        I.append(it(r, 'sph', M(T(*(P + [0, 0.5*(1 - 0.4*sq), 0])), S(0.11)), (0.95, 0.95, 0.85), emis=0.3))

# ---------------- engine ----------------
def engine(r, I, t):
    Z = 40.0
    n = shot_of(t)[1]
    knock = 1.0 if n == 'knock2' else 0.45
    jx = knock*0.05*math.sin(t*53) ; jy = knock*0.04*math.sin(t*67 + 1)
    B = M(T(jx, jy, Z))
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(20, 0.1, 20)), (0.18, 0.18, 0.2)))
    I.append(it(r, 'box', M(B, T(0, 0.55, 0), S(2.0, 1.1, 0.9)), (0.45, 0.47, 0.5), alpha=0.35, order=1, center=(0, 0.6, Z), spec=0.8))
    I.append(it(r, 'box', M(B, T(0, 0.08, 0), S(2.1, 0.16, 1.0)), (0.3, 0.3, 0.33), spec=0.5))
    for k in range(4):
        x = -0.72 + k*0.48
        ph = t*14 + k*math.pi/2
        y = 0.55 + 0.22*math.sin(ph) + knock*0.12*max(0, math.sin(t*23 + k*2.1))**8
        I.append(it(r, 'cyl', M(B, T(x, y, 0), S(0.19, 0.22, 0.19)), CHROME, spec=1.0, shin=80))
        I.append(it(r, 'cyl', seg((x + jx, y - 0.02 + jy, Z), (x + jx + 0.08*math.cos(ph), 0.2 + jy, Z), 0.04), (0.6, 0.6, 0.62), spec=0.8))
        # spark/flash at the top
        if math.sin(ph) > 0.9:
            I.append(it(r, 'sph', M(B, T(x, 1.0, 0), S(0.12)), (1.0, 0.7, 0.2), emis=2.0))
    I.append(it(r, 'cyl', M(B, T(0, 0.12, 0.55), R((1, 0, 0), math.pi/2), S(0.12, 0.12, 0.12)), (0.25, 0.25, 0.27)))
    for sx in (-1, 1):
        for sz in (-1, 1):
            I.append(it(r, 'box', M(B, T(sx*1.0, 0.6, sz*0.45), S(0.05, 1.1, 0.05)), (0.55, 0.57, 0.6), spec=0.8))
    I.append(it(r, 'box', M(B, T(0, 1.12, 0), S(2.05, 0.06, 0.95)), (0.5, 0.52, 0.55), alpha=0.5, order=1, center=(0, 1.1, Z)))

# ---------------- lab / inventor ----------------
def person(r, I, p, t, sc_=1.0, col=COAT, skin=SKIN, sick=0.0, wob=0.0, hands=None, coat_hand=0.0):
    rot = wob*0.12*math.sin(t*6)
    Pm = M(T(*p), R((0, 0, 1), rot), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.24, 0.55, 0.17)), col, spec=0.2))
    face = mix(skin, (0.62, 0.72, 0.52), sick)
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), face, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.44, -0.03), S(0.18, 0.1, 0.17)), (0.3, 0.22, 0.15), spec=0.3))
    for sx in (-0.065, 0.065):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.36, 0.17), S(0.025, 0.025*(1 - 0.7*sick), 0.025)), (0.08, 0.08, 0.08)))
    I.append(it(r, 'box', M(Pm, T(0, 1.24, 0.18), S(0.09 - 0.03*sick, 0.022, 0.02)), (0.5, 0.2, 0.2)))
    if hands is not None:
        for sh, hp in zip(((-0.24, 1.05, 0), (0.24, 1.05, 0)), hands):
            shw = np.array(p) + np.array(sh)*sc_
            I.append(it(r, 'cyl', seg(shw, hp, 0.045*sc_), col))
            I.append(it(r, 'sph', M(T(*hp), S(0.065*sc_)), mix(skin, LEAD, coat_hand), spec=0.2 + 0.8*coat_hand, shin=90))

def lab(r, I, t):
    Z = -40.0
    n = shot_of(t)[1]; bn = base(n)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.55, 0.52, 0.48)))
    I.append(it(r, 'box', M(T(0, 3, Z - 2.5), S(24, 6, 0.2)), (0.78, 0.8, 0.76)))
    I.append(it(r, 'box', M(T(0, 0.75, Z + 0.25), S(2.4, 0.06, 0.8)), (0.4, 0.28, 0.18), spec=0.3))
    for sx in (-1.1, 1.1):
        I.append(it(r, 'box', M(T(sx, 0.37, Z + 0.25), S(0.06, 0.74, 0.6)), (0.3, 0.2, 0.12)))
    # can of lead additive + open dish
    I.append(it(r, 'cyl', M(T(-0.6, 0.78, Z + 0.35), S(0.14, 0.34, 0.14)), (0.75, 0.2, 0.15), spec=0.6))
    I.append(it(r, 'cyl', M(T(-0.6, 0.95, Z + 0.35), S(0.142, 0.1, 0.142)), (0.95, 0.85, 0.3), spec=0.6))
    I.append(it(r, 'cyl', M(T(0.0, 0.78, Z + 0.4), S(0.24, 0.04, 0.24)), (0.85, 0.88, 0.92), spec=0.9))
    I.append(it(r, 'cyl', M(T(0.0, 0.8, Z + 0.4), S(0.2, 0.03, 0.2)), LEAD, spec=1.0, shin=100))
    sick = 0.0; wob = 0.0; coat = 0.0
    if bn == 'nope': coat = ss(T_RUB - 0.1, T_HANDS + 0.2, t)
    if bn == 'poison':
        coat = 1.0; sick = 0.4 + 0.6*ss(T_POIS - 0.2, T_POIS + 0.4, t); wob = sick
    if bn == 'nope' or bn == 'poison':
        ph = t*9
        c0 = np.array([0, 1.0, Z + 0.1])
        hands = [c0 + [-0.06 + 0.05*math.sin(ph), 0.02*math.cos(ph), 0.18], c0 + [0.06 - 0.05*math.sin(ph), -0.02*math.cos(ph), 0.2]]
        if bn == 'poison': hands = [c0 + [-0.25, -0.25, 0.12], c0 + [0.15, 0.25, 0.25]]
    else:
        hands = [np.array([-0.35, 0.85, Z + 0.25]), np.array([0.3, 1.25 + 0.05*math.sin(t*4), Z + 0.35])]
    person(r, I, (0, 0.0, Z - 0.15), t, sc_=1.0, sick=sick, wob=wob, hands=hands, coat_hand=coat)
    if bn == 'wait' and n == 'wait2':
        # big glowing question: a green check that wobbles (is it safe?)
        u = eob((t - T_SAFE + 0.05)/0.3)
        s2 = 0.3 + 0.7*u
        I.append(it(r, 'box', M(T(0.95, 1.75, Z + 0.3), R((0, 0, 1), 0.8 + 0.2*math.sin(t*10)), S(0.1*s2, 0.42*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))
        I.append(it(r, 'box', M(T(0.74, 1.64, Z + 0.3), R((0, 0, 1), -0.75 + 0.2*math.sin(t*10)), S(0.1*s2, 0.24*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))

# ---------------- kids ----------------
def kids(r, I, t):
    Z = 120.0
    n = shot_of(t)[1]
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.4, 0.5, 0.32)))
    I.append(it(r, 'box', M(T(0, 1.5, Z - 3.0), S(24, 3, 0.2)), (0.7, 0.62, 0.5)))
    cols = [(0.85, 0.35, 0.3), (0.3, 0.5, 0.85), (0.95, 0.75, 0.2)]
    for j, x in enumerate((-0.9, 0.0, 0.9)):
        hop = 0.08*max(0, math.sin(t*6 + j*2))
        person(r, I, (x, hop, Z), t, sc_=0.62, col=cols[j], sick=0.25)
    # street + car puffing in the back
    car(r, I, -2.2 + ((t*0.8) % 4.4), Z - 1.8, t)
    if n == 'kids2':
        u = eob((t - T_BRAIN + 0.1)/0.35)
        B = M(T(0, 1.35, Z + 0.6), R((0, 1, 0), t*0.6), S(0.55*u + 0.01))
        for k in range(14):
            a = k/14*2*math.pi; b = (k % 3 - 1)*0.5
            I.append(it(r, 'sph', M(B, T(0.6*math.cos(a), 0.25 + 0.2*b, 0.42*math.sin(a)), S(0.3, 0.22, 0.26)), (0.93, 0.6, 0.65), spec=0.4))
        I.append(it(r, 'sph', M(B, S(0.82, 0.55, 0.6)), (0.9, 0.55, 0.6), spec=0.4))
        I.append(it(r, 'box', M(B, T(0, 0.45, 0), S(0.04, 0.2, 1.1)), (0.6, 0.3, 0.35)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('world', 'last'):
        haze = 1.0 if bn == 'world' else 1.0 - ss(T_2021, T_2021 + 0.8, t)
        globe(r, I, t, haze=haze, pump=(bn == 'last'))
        if bn == 'last' and t > T_2021 - 0.05:
            u = eob((t - T_2021 + 0.05)/0.3); sc2 = 1 + 1.5*(1 - u)
            for sgn in (-1, 1):
                I.append(it(r, 'box', M(T(0, 2.25, 80.3), R((0, 0, 1), sgn*0.785), S(0.7*sc2, 0.1*sc2, 0.06)), (0.9, 0.12, 0.1), emis=0.35))
        return I
    if bn == 'knock': engine(r, I, t); return I
    if bn in ('wait', 'nope', 'poison'): lab(r, I, t); return I
    if bn == 'kids': kids(r, I, t); return I
    nc = 1
    if n in ('loved3', 'notclose', 'notclose2', 'exhaust2', 'hook', 'hook3', 'end'): nc = 5
    street(r, I, t, ncars=nc)
    if bn == 'fix':
        # big lead drop falls into the fuel funnel on the car
        F = np.array([car_x(t) - 0.55, 0.62, 0.72])
        I.append(it(r, 'cyl', M(T(*(F + [0, 0.18, 0])), R((1, 0, 0), math.pi), S(0.16, 0.2, 0.16)), CHROME, spec=1.0))
        for j in range(3):
            tt = T_SPLASH - 0.35 + j*0.35
            u = (t - tt)/0.45
            if 0 <= u <= 1:
                y = F[1] + 1.6*(1 - u*u)
                I.append(it(r, 'sph', M(T(F[0], y, F[2]), S(0.09, 0.13, 0.09)), LEAD, spec=1.0, shin=120))
        # the lead can
        Cn = F + np.array([0.15, 1.55, 0])
        I.append(it(r, 'cyl', M(T(*Cn), R((0, 0, 1), 2.2), S(0.14, 0.3, 0.14)), (0.75, 0.2, 0.15), spec=0.6))
    if bn == 'notclose' and t > T_NOT - 0.05:
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 1.3, 1.2), R((0, 0, 1), sgn*0.785), S(1.4*sc2, 0.16*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((1500, 5))
def smoke_from(src, t, cnt, off, amt=1.0, spread=1.0):
    out = []
    for kk in range(cnt):
        sd = PS[(off + kk) % 1500]
        u = (t*0.55 + sd[0]) % 1.0
        p = src + np.array([-0.2 - u*1.8*spread, u*1.2*spread + (sd[1] - 0.5)*0.3*u, (sd[2] - 0.5)*0.9*u*spread])
        g_ = 0.3 + 0.15*sd[3]
        out.append([p[0], p[1], p[2], (0.03 + 0.11*u)*amt, g_, g_, g_ + 0.02])
    return out
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'end', 'loved', 'notclose', 'exhaust', 'fix'):
        amt = {'hook': 1.4, 'end': 1.4, 'exhaust': 1.2 + 0.6*ss(T_PUFF, T_AIR, t), 'notclose': 1.1, 'loved': 0.7, 'fix': 0.5}[bn]
        src = np.array([car_x(t), 0, 0.3]) + EXH_OFF
        out += smoke_from(src, t, 140, 0, amt)
        if n in ('loved3', 'notclose', 'notclose2', 'exhaust2', 'hook', 'hook3', 'end'):
            # haze over the whole city
            for kk in range(260):
                sd = PS[300 + kk]
                x = (sd[0] - 0.5)*14 + math.sin(t*0.3 + sd[3]*6)*0.3; y = 0.4 + sd[1]*3.0; z = -3.2 + sd[2]*5.5
                g_ = 0.33 + 0.12*sd[4]
                out.append([x, y, z, 0.05 + 0.08*sd[3], g_, g_, g_])
    elif bn == 'world':
        Z = 80.0
        for kk in range(220):
            sd = PS[600 + kk]
            th = sd[0]*2*math.pi + t*0.3; ph = (sd[1] - 0.5)*math.pi
            rr = 1.12 + 0.12*sd[2]
            out.append([rr*math.cos(ph)*math.sin(th), 1 + rr*math.sin(ph), Z + rr*math.cos(ph)*math.cos(th), 0.03, 0.4, 0.4, 0.42])
    elif bn == 'knock' and n == 'knock2':
        Z = 40.0
        for kk in range(60):
            sd = PS[900 + kk]
            u = (t*2.5 + sd[0]) % 1.0
            p = np.array([-0.72 + 0.48*int(sd[1]*4), 1.0 + u*0.8, Z + (sd[2] - 0.5)*0.5]) + (sd[3] - 0.5)*np.array([0.6, 0, 0])*u
            out.append([p[0], p[1], p[2], 0.025*(1 - u), 1.0, 0.65, 0.2])
    elif bn == 'kids':
        Z = 120.0
        for kk in range(220):
            sd = PS[1000 + kk]
            x = (sd[0] - 0.5)*5 + math.sin(t*0.5 + sd[3]*6)*0.2; y = 0.2 + sd[1]*2.4; z = Z - 2 + sd[2]*3.0
            out.append([x, y, z, 0.03 + 0.04*sd[3], 0.38, 0.38, 0.4])
        if n == 'kids2':
            for kk in range(80):
                sd = PS[1300 + kk]
                u = ((t - T_BRAIN)*0.9 + sd[0]) % 1.0
                tgt = np.array([0, 1.35, Z + 0.6]) + (sd[1:4] - 0.5)*0.6
                src = tgt + np.array([(sd[4] - 0.5)*3, 1.4, 1.2])
                p = lerp(src, tgt, ease(u))
                out.append([p[0], p[1], p[2], 0.035, 0.32, 0.32, 0.34])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    cx = car_x(t)
    return dict(exhaust=np.array([cx, 0, 0.3]) + EXH_OFF, pump=np.array([-2.0, 1.7, -1.2]), funnel=np.array([cx - 0.55, 0.85, 0.72]),
                can=np.array([-0.6, 1.1, -39.65]), hands=np.array([0, 1.0, -39.7]), piston=np.array([-0.24, 0.85, 40.0]),
                globe=np.array([0, 2.0, 80.0]))

IMPACTS = sorted([(0.2, 1.0), (T_PURP, 0.9), (T_100, 0.8), (T_KNOCK, 0.9), (T_RATTLE, 0.7), (T_SPLASH + 0.1, 0.8), (T_CHEAP, 0.5),
                  (T_NOT, 0.9), (T_PUFF, 0.7), (T_AIR, 0.6), (T_NOPE, 1.0), (T_RUB, 0.6), (T_POIS, 0.9), (T_BRAIN, 0.8), (T_2021, 1.0)])
GLITCH = [T_NOT, T_WAIT, T_POIS - 0.05]

C = {
 'hook': [((-1.0, 0.8, 3.2), (-0.6, 0.6, 0.2), 48), ((-0.6, 0.7, 2.6), (-0.8, 0.5, 0.2), 44)],
 'hook3': [((-2.4, 0.6, 1.6), (-1.0, 0.45, 0.4), 44), ((-2.1, 0.55, 1.4), (-1.1, 0.4, 0.4), 40)],
 'hook2': [((0.6, 1.6, 4.4), (-0.6, 0.9, 0), 50), ((0.2, 1.4, 3.8), (-0.6, 0.8, 0), 46)],
 'world': [((0, 1.2, 84.2), (0, 1.0, 80), 40), ((0.6, 1.3, 83.6), (0, 1.0, 80), 38)],
 'world2': [((-0.4, 1.4, 83.2), (0, 1.0, 80), 42), ((0, 1.2, 82.8), (0, 1.0, 80), 44)],
 'knock': [((0.5, 1.6, 43.4), (0, 0.6, 40), 44), ((0.2, 1.5, 43.0), (0, 0.6, 40), 42)],
 'knock2': [((0.3, 1.3, 42.0), (-0.2, 0.7, 40), 40), ((0.0, 1.2, 41.7), (-0.2, 0.7, 40), 38)],
 'fix': [((1.6, 1.6, 3.4), (-0.4, 0.9, 0.5), 46), ((1.3, 1.5, 3.1), (-0.5, 0.9, 0.5), 44)],
 'fix2': [((0.4, 1.5, 2.6), (-0.55, 1.0, 0.72), 40), ((0.2, 1.3, 2.3), (-0.55, 0.9, 0.72), 36)],
 'loved': [((0.5, 1.0, 4.2), (0.5, 0.5, 0.3), 46), ((1.5, 0.9, 4.0), (1.5, 0.5, 0.3), 44)],
 'loved2': [((3.6, 0.7, 2.2), (1.6, 0.5, 0.3), 42), ((3.4, 0.6, 2.0), (2.0, 0.5, 0.3), 40)],
 'loved3': [((0, 2.6, 6.8), (0, 0.8, 0), 50), ((0, 2.2, 6.0), (0, 0.8, 0), 48)],
 'notclose': [((0, 2.0, 5.6), (0, 1.0, 0.5), 50), ((0, 1.8, 5.0), (0, 1.0, 0.5), 48)],
 'notclose2': [((2.0, 1.4, 4.4), (0, 1.0, 0.5), 46), ((1.7, 1.3, 4.0), (0, 1.0, 0.5), 44)],
 'exhaust': [((-1.2, 0.5, 2.2), (-0.4, 0.4, 0.3), 42), ((-0.6, 0.5, 2.0), (0.0, 0.45, 0.3), 40)],
 'exhaust2': [((0, 3.2, 7.0), (0, 1.2, -1), 52), ((0, 3.8, 7.6), (0, 1.4, -1), 54)],
 'wait': [((1.4, 1.6, -37.0), (0, 1.1, -40), 44), ((1.1, 1.5, -37.3), (0, 1.1, -40), 42)],
 'wait2': [((0.3, 1.5, -37.6), (0.4, 1.3, -40), 44), ((0.4, 1.5, -37.9), (0.5, 1.35, -40), 42)],
 'nope': [((-1.2, 1.5, -37.6), (0, 1.1, -40), 44), ((-1.0, 1.4, -37.8), (0, 1.1, -40), 42)],
 'nope2': [((0.45, 1.35, -38.4), (0, 1.05, -39.75), 40), ((0.35, 1.3, -38.6), (0, 1.05, -39.75), 38)],
 'poison': [((0.9, 1.5, -37.8), (0, 1.15, -40), 44), ((0.7, 1.45, -38.1), (0, 1.15, -40), 42)],
 'poison2': [((0.0, 1.4, -38.6), (0, 1.3, -40.1), 40), ((0.0, 1.38, -38.9), (0, 1.3, -40.1), 36)],
 'kids': [((0, 1.5, 125.2), (0, 0.8, 120), 46), ((0.4, 1.4, 124.8), (0, 0.8, 120), 44)],
 'kids2': [((0.6, 1.6, 123.6), (0, 1.2, 120.4), 46), ((0.3, 1.5, 123.3), (0, 1.25, 120.4), 44)],
 'last': [((0, 1.6, 84.4), (0, 1.4, 80), 42), ((0.5, 1.7, 84.0), (0, 1.5, 80), 40)],
 'last3': [((-0.6, 2.0, 83.2), (0, 1.7, 80), 40), ((-0.3, 2.0, 83.0), (0, 1.7, 80), 38)],
 'last2': [((0, 2.0, 83.6), (0, 1.8, 80), 44), ((0, 1.9, 84.2), (0, 1.6, 80), 46)],
 'end': [((0.6, 1.6, 4.4), (-0.6, 0.9, 0), 50), ((-1.0, 0.8, 3.2), (-0.6, 0.6, 0.2), 48)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if base(n) == 'knock': sh = max(sh, 0.02 if n == 'knock' else 0.035)
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
