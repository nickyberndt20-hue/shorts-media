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

SENT_NAMES = ['hook', 'box', 'genius', 'sprinkle', 'film', 'notclose', 'fibre', 'lungs', 'cancer', 'wait', 'nope', 'banned', 'end']
EXTRA = [('hook2', wt(0, 'asbestos') - 0.06), ('box2', wt(1, 'fire') - 0.06), ('genius2', wt(2, 'genius') - 0.06),
         ('sprinkle2', wt(3, 'and') - 0.06), ('film2', wt(4, 'as') - 0.06), ('notclose2', wt(5, 'not') - 0.06),
         ('fibre2', wt(6, 'tiny') - 0.06), ('lungs2', wt(7, 'stay') - 0.06), ('cancer2', wt(8, 'cancer') - 0.06),
         ('wait2', wt(9, 'gone') - 0.06), ('nope2', wt(10, 'decorations') - 0.06), ('banned2', wt(11, 'banned') - 0.06),
         ('end2', wt(12, 'that') - 0.06)]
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

T_ASB = wt(0, 'asbestos'); T_BOX = wt(1, 'box'); T_FIRE = wt(1, 'fire'); T_PROOF = wt(1, 'proof'); T_GENIUS = wt(2, 'genius')
T_SPRINK = wt(3, 'sprinkled'); T_WREATH = wt(3, 'wreaths'); T_HOLLY = wt(4, 'hollywood'); T_MOVIE = wt(4, 'movie')
T_NOT = wt(5, 'not'); T_ROCK = wt(6, 'rock'); T_TINY = wt(6, 'tiny'); T_BREATHE = wt(7, 'breathe'); T_STAY = wt(7, 'stay')
T_YEARS = wt(8, 'years'); T_CANCER = wt(8, 'cancer'); T_WAIT = wt(9, 'wait'); T_GONE = wt(9, 'gone'); T_NOPE = wt(10, 'nope')
T_DECO = wt(10, 'decorations'); T_HIDE = wt(10, 'hide'); T_BANNED = wt(11, 'banned'); T_WOULD = wt(12, 'would'); T_TREE = wt(12, 'tree')
T_BALL = T_NOPE

ROOMBG = (0.10, 0.07, 0.06); FILMBG = (0.04, 0.04, 0.06); MICRO = (0.02, 0.04, 0.09); BODY = (0.10, 0.03, 0.04); ATTIC = (0.08, 0.06, 0.05)
WHITE = (0.96, 0.96, 0.98); PINE = (0.12, 0.38, 0.2); LUNG = (0.9, 0.55, 0.58)
ZBOX, ZFILM, ZMIC, ZLUNG, ZATT = -40.0, 40.0, 80.0, 120.0, 160.0
def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b == 'film': return FILMBG
    if b == 'fibre': return MICRO
    if b in ('lungs', 'cancer'): return BODY
    if b in ('wait', 'nope'): return ATTIC
    return ROOMBG
def SHADOW_FOR(n, t):
    b = base(n)
    Z = {'box': ZBOX, 'banned': ZBOX, 'film': ZFILM, 'fibre': ZMIC, 'lungs': ZLUNG, 'cancer': ZLUNG, 'wait': ZATT, 'nope': ZATT}.get(b, 0.0)
    return ((0, 1.0, Z), 3.0)

def tcone(n=40):
    a = np.linspace(0, 2*np.pi, n+1); V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]
        for ang, y in [(a0, 0), (a1, 0), (a1, 1), (a0, 0), (a1, 1), (a0, 1)]:
            r = 1 - y
            nn = np.array([math.cos(ang), 0.8, math.sin(ang)]); nn /= np.linalg.norm(nn)
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('tcone', tcone())
    ring = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*np.pi, 48, endpoint=False)]
    r.mesh('ring', g.tube(ring, 0.16, n=12, closed=True))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

RNG = np.random.default_rng(11)
TIERS = [(0.35, 0.9, 0.85), (0.85, 0.8, 0.68), (1.3, 0.7, 0.5), (1.7, 0.6, 0.32)]
FL = []
for k in range(170):
    ti = RNG.integers(0, 4); y0, h, rr = TIERS[ti]; v = RNG.random()*0.85; a = RNG.random()*2*math.pi
    rad = rr*(1 - v) + 0.015
    FL.append((np.array([rad*math.cos(a), y0 + h*v, rad*math.sin(a)]), RNG.random()))
ORN = []
for k in range(16):
    ti = k % 3; y0, h, rr = TIERS[ti]; v = 0.15 + RNG.random()*0.2; a = RNG.random()*2*math.pi
    rad = rr*(1 - v) + 0.04
    ORN.append((np.array([rad*math.cos(a), y0 + h*v, rad*math.sin(a)]), [(0.85, 0.12, 0.12), (0.95, 0.75, 0.2), (0.2, 0.35, 0.8)][k % 3]))

def snow_amt(t):
    b = base(shot_of(t)[1])
    if b in ('hook', 'end', 'genius', 'notclose'): return 1.0
    if b == 'sprinkle': return 0.35 + 0.65*ss(T_SPRINK, en(3), t)
    return 1.0

def snowbox(r, I, C, t, tilt=0.0, sc_=1.0, open_=1.0):
    B = M(T(*C), R((0, 0, 1), tilt), S(sc_))
    I.append(it(r, 'box', M(B, S(0.36, 0.5, 0.2)), (0.82, 0.9, 0.98), spec=0.3))
    I.append(it(r, 'box', M(B, T(0, 0.02, 0), S(0.365, 0.14, 0.205)), (0.8, 0.12, 0.12), spec=0.3))
    I.append(it(r, 'box', M(B, T(0, -0.15, 0.101), S(0.2, 0.08, 0.005)), (0.95, 0.95, 0.95)))
    for k in range(5):
        a = k/5*2*math.pi
        I.append(it(r, 'box', M(B, T(0.0, 0.16, 0.103), R((0, 0, 1), a), S(0.012, 0.11, 0.004)), WHITE, emis=0.3))
    I.append(it(r, 'box', M(B, T(0, 0.26, 0), R((1, 0, 0), -0.9*open_), S(0.36, 0.02, 0.2), T(0, 0, 0.5)), (0.82, 0.9, 0.98)))

def room(r, I, t, pour=False):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 30)), (0.42, 0.26, 0.15), spec=0.3))
    I.append(it(r, 'box', M(T(0, 2.5, -1.6), S(20, 5, 0.2)), (0.25, 0.38, 0.3)))
    I.append(it(r, 'box', M(T(0, 0.15, -1.48), S(20, 0.3, 0.05)), (0.85, 0.8, 0.7)))
    I.append(it(r, 'box', M(T(-1.5, 1.9, -1.48), S(0.9, 1.1, 0.04)), (0.1, 0.12, 0.25), spec=0.9))
    I.append(it(r, 'box', M(T(-1.5, 1.9, -1.47), S(0.05, 1.1, 0.05)), (0.9, 0.88, 0.8)))
    I.append(it(r, 'box', M(T(-1.5, 1.9, -1.47), S(0.9, 0.05, 0.05)), (0.9, 0.88, 0.8)))
    # wreath on the wall
    W0 = np.array([1.45, 1.85, -1.4])
    I.append(it(r, 'ring', M(T(*W0), S(0.33)), PINE, spec=0.2))
    I.append(it(r, 'sph', M(T(*(W0 + [0, -0.33, 0.06])), S(0.09, 0.06, 0.05)), (0.85, 0.1, 0.1)))
    na = 1.0 if base(shot_of(t)[1]) != 'sprinkle' else ss(T_WREATH - 0.1, T_WREATH + 0.5, t)
    for k in range(int(26*na)):
        a = k/26*2*math.pi
        I.append(it(r, 'sph', M(T(*(W0 + [0.33*math.cos(a), 0.33*math.sin(a) + 0.08, 0.1])), S(0.035)), WHITE, emis=0.25))
    # tree
    I.append(it(r, 'cyl', M(T(0, 0, 0), S(0.25, 0.3, 0.25)), (0.6, 0.15, 0.12), spec=0.4))
    I.append(it(r, 'cyl', M(T(0, 0.25, 0), S(0.08, 0.3, 0.08)), (0.35, 0.22, 0.12)))
    for (y0, h, rr) in TIERS:
        I.append(it(r, 'tcone', M(T(0, y0, 0), S(rr, h, rr)), PINE, spec=0.15))
    I.append(it(r, 'ico', M(T(0, 2.33, 0), R((0, 0, 1), t*1.5), S(0.12)), (1.0, 0.85, 0.3), emis=0.9))
    for p, c in ORN:
        I.append(it(r, 'sph', M(T(*p), S(0.06)), c, spec=1.0, shin=90))
    for k in range(18):
        p = FL[k*9][0]*1.03
        tw = 0.5 + 0.5*math.sin(t*5 + k*1.7)
        I.append(it(r, 'sph', M(T(*p), S(0.03)), (1.0, 0.85, 0.4), emis=0.4 + 0.6*tw))
    amt = snow_amt(t)
    for p, u in FL:
        if u < amt: I.append(it(r, 'sph', M(T(*p), S(0.04, 0.03, 0.04)), WHITE, emis=0.2))
    I.append(it(r, 'box', M(T(0, 0.02, 0), S(1.8, 0.04, 1.8)), (0.95, 0.95, 0.97), alpha=0.0 + 0.9*amt, order=1, center=(0, 0.02, 0)))
    if pour:
        tilt = 2.3 + 0.15*math.sin(t*9)
        C0 = np.array([0.55, 2.45, 0.35])
        snowbox(r, I, C0, t, tilt=tilt, sc_=0.9)
        I.append(it(r, 'cyl', seg(C0 + [0.2, 0.05, 0], C0 + [1.6, -0.5, 0.3], 0.07), (0.85, 0.7, 0.6)))
        I.append(it(r, 'cyl', seg(C0 + [0.6, -0.1, 0.1], C0 + [1.6, -0.5, 0.3], 0.1), (0.6, 0.15, 0.15)))

def table_box(r, I, t, banned=0.0):
    Z = ZBOX
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.42, 0.26, 0.15)))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.2), S(20, 5, 0.2)), (0.25, 0.38, 0.3)))
    I.append(it(r, 'box', M(T(0, 0.6, Z), S(2.0, 0.08, 1.0)), (0.5, 0.33, 0.2), spec=0.3))
    snowbox(r, I, (-0.3, 0.9, Z), t, tilt=0.0, sc_=1.0, open_=1.0)
    # pile of snow on the table
    for k in range(40):
        a = k*2.4; rr = 0.04*math.sqrt(k)
        I.append(it(r, 'sph', M(T(0.35 + rr*math.cos(a), 0.66 + 0.1*(1 - rr/0.27), Z + 0.1 + rr*math.sin(a)), S(0.06)), WHITE, emis=0.15))
    n = shot_of(t)[1]
    if n == 'box2':
        # match flame on the snow: it does not catch fire
        u = ss(T_FIRE - 0.1, T_FIRE + 0.2, t); fl = 0.6 + 0.4*math.sin(t*31)
        I.append(it(r, 'cyl', seg((0.9, 0.95, Z + 0.2), (0.5, 0.78, Z + 0.12), 0.015), (0.85, 0.7, 0.45)))
        I.append(it(r, 'sph', M(T(0.47, 0.8 + 0.06*fl, Z + 0.11), S(0.06*u + 0.005, (0.13 + 0.03*fl)*u + 0.005, 0.06*u + 0.005)), (1.0, 0.6, 0.15), emis=1.0))
        I.append(it(r, 'sph', M(T(0.47, 0.77 + 0.03*fl, Z + 0.12), S(0.03*u + 0.003, 0.06*u + 0.003, 0.03*u + 0.003)), (1.0, 0.95, 0.6), emis=1.0))
    if banned > 0:
        u = eob(banned); sc2 = 0.7*u + 0.01 + 1.5*(1 - u)*(banned < 1)
        C0 = (-0.3, 0.95, Z + 0.45)
        I.append(it(r, 'ring', M(T(*C0), S(0.55*u + 0.01)), (0.9, 0.1, 0.1), emis=0.35))
        I.append(it(r, 'box', M(T(*C0), R((0, 0, 1), 0.785), S(1.05*u + 0.01, 0.13, 0.08)), (0.9, 0.1, 0.1), emis=0.35))

def film(r, I, t):
    Z = ZFILM
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.2, 0.2, 0.22)))
    for k in range(14):
        a = k*1.3; rr = 0.12*math.sqrt(k + 2)
        I.append(it(r, 'sph', M(T(-0.8 + rr*math.cos(a)*2.4, 0.0, Z - 0.4 + rr*math.sin(a)), S(0.4, 0.1, 0.4)), WHITE, emis=0.15))
    # set: little house with snowy roof + fake trees
    H0 = np.array([-0.9, 0, Z - 0.8])
    I.append(it(r, 'box', M(T(*(H0 + [0, 0.5, 0])), S(1.0, 1.0, 0.8)), (0.55, 0.35, 0.25)))
    I.append(it(r, 'box', M(T(*(H0 + [0, 1.1, 0])), R((0, 0, 1), 0.0), S(1.15, 0.22, 0.95)), WHITE, emis=0.2))
    I.append(it(r, 'box', M(T(*(H0 + [0.0, 0.55, 0.41])), S(0.3, 0.3, 0.02)), (1.0, 0.8, 0.4), emis=0.9))
    for dx in (-1.6, 0.2):
        I.append(it(r, 'tcone', M(T(H0[0] + dx + 0.7, 0.05, Z - 0.6), S(0.35, 1.0, 0.35)), PINE))
        I.append(it(r, 'tcone', M(T(H0[0] + dx + 0.7, 0.55, Z - 0.6), S(0.22, 0.6, 0.22)), mix(PINE, WHITE, 0.7)))
    # movie camera on tripod
    Cm = np.array([1.1, 1.25, Z + 0.6])
    for a in (0.3, 2.4, 4.4):
        I.append(it(r, 'cyl', seg(Cm + [0, -0.15, 0], Cm + [0.45*math.cos(a), -1.25, 0.45*math.sin(a)], 0.025), (0.15, 0.15, 0.16)))
    I.append(it(r, 'box', M(T(*Cm), R((0, 1, 0), 0.5), S(0.5, 0.32, 0.25)), (0.12, 0.12, 0.13), spec=0.6))
    for dz, ph in ((-0.18, 0.0), (0.16, 1.0)):
        P = Cm + np.array([dz*math.sin(0.5)*0 + dz*0.9, 0.33, dz*0.5])
        I.append(it(r, 'cyl', M(T(*P), R((0, 1, 0), 0.5), R((1, 0, 0), math.pi/2), R((0, 1, 0), t*4 + ph), S(0.2, 0.06, 0.2), T(0, -0.5, 0)), (0.2, 0.2, 0.22), spec=0.8))
    I.append(it(r, 'cyl', M(T(*(Cm + [-0.25, 0, -0.15])), R((0, 1, 0), 0.5 - math.pi/2), R((0, 0, 1), math.pi/2), S(0.09, 0.25, 0.09)), (0.3, 0.3, 0.33), spec=1.0))
    I.append(it(r, 'cyl', M(T(*(Cm + [-0.42, 0, -0.26])), R((0, 1, 0), 0.5 - math.pi/2), R((0, 0, 1), math.pi/2), S(0.07, 0.02, 0.07)), (0.4, 0.6, 0.9), emis=0.5))
    # spotlight
    I.append(it(r, 'cyl', M(T(-2.2, 2.2, Z + 0.4), R((0, 0, 1), -0.9), S(0.22, 0.4, 0.22)), (0.15, 0.15, 0.16)))
    I.append(it(r, 'cyl', M(T(-1.9, 1.97, Z + 0.4), R((0, 0, 1), -0.9), S(0.18, 0.02, 0.18)), (1.0, 0.95, 0.8), emis=1.0))

def fibre(r, I, t):
    Z = ZMIC
    n = shot_of(t)[1]
    if n == 'fibre':
        # a fluffy snow flake (clump of white bits)
        B = M(T(0, 1.2, Z), R((0, 1, 0), t*0.8), R((1, 0, 0), 0.4))
        rng = np.random.default_rng(3)
        for k in range(36):
            d = rng.standard_normal(3); d /= np.linalg.norm(d)
            I.append(it(r, 'sph', M(B, T(*(d*0.35*rng.random())), S(0.12, 0.08, 0.1)), WHITE, emis=0.2))
        rock = ss(T_ROCK - 0.1, T_ROCK + 0.3, t)
        if rock > 0:
            I.append(it(r, 'ico', M(T(-1.0, 0.4, Z - 0.6), R((0, 1, 0), t*0.5), S(0.35*eob(rock) + 0.01)), (0.55, 0.6, 0.55), spec=0.3))
    else:
        u = ss(T_TINY - 0.1, T_TINY + 0.6, t)
        rng = np.random.default_rng(5)
        for k in range(60):
            d = rng.standard_normal(3); d[1] *= 0.3; d /= np.linalg.norm(d)
            c = np.array([0, 1.2, Z]) + rng.standard_normal(3)*0.08
            off = rng.standard_normal(3)*0.5*u; off[1] *= 0.6
            L_ = 0.8 + rng.random()*0.9
            p0 = c + off - d*L_/2; p1 = c + off + d*L_/2
            g_ = 0.82 + 0.15*rng.random()
            I.append(it(r, 'cyl', seg(p0, p1, 0.012 + 0.006*rng.random()), (g_, g_, g_ + 0.03), spec=0.8, shin=80))

def lungs(r, I, t):
    Z = ZLUNG
    n = shot_of(t)[1]; bn = base(n)
    dark = ss(T_YEARS, T_CANCER + 0.3, t) if bn == 'cancer' else 0.0
    br = 1 + 0.04*math.sin(t*3)
    col = mix(LUNG, (0.6, 0.38, 0.4), dark)
    I.append(it(r, 'cyl', M(T(0, 1.55, Z), S(0.09, 0.75, 0.09)), (0.85, 0.65, 0.65)))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg((0, 1.6, Z), (sx*0.35, 1.35, Z), 0.06), (0.85, 0.65, 0.65)))
        I.append(it(r, 'rb', M(T(sx*0.55, 1.05, Z), R((0, 0, 1), -sx*0.12), S(0.42*br, 0.75*br, 0.35*br)), col, spec=0.3))
    # fibres stuck in the lungs
    rng = np.random.default_rng(9)
    stuck = ss(T_STAY - 0.2, T_STAY + 0.5, t) if bn == 'lungs' else 1.0
    for k in range(int(30*stuck)):
        sx = -1 if k % 2 else 1
        p = np.array([sx*0.55 + (rng.random() - 0.5)*0.5, 1.05 + (rng.random() - 0.5)*1.0, Z + 0.36])
        d = rng.standard_normal(3); d[2] = 0; d /= np.linalg.norm(d)
        I.append(it(r, 'cyl', seg(p - d*0.07, p + d*0.07, 0.008), (0.95, 0.95, 0.95), emis=0.3))
    if dark > 0:
        for k in range(7):
            sx = -1 if k % 2 else 1
            p = np.array([sx*0.55 + (rng.random() - 0.5)*0.4, 0.9 + (rng.random() - 0.5)*0.8, Z + 0.37])
            I.append(it(r, 'sph', M(T(*p), S(0.16*ss(T_YEARS + k*0.15, T_YEARS + k*0.15 + 0.6, t) + 0.002, 0.16*ss(T_YEARS + k*0.15, T_YEARS + k*0.15 + 0.6, t) + 0.002, 0.04)), (0.35, 0.1, 0.1)))

def attic(r, I, t):
    Z = ZATT
    n = shot_of(t)[1]; bn = base(n)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.45, 0.33, 0.22)))
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(sx*1.4, 1.6, Z - 0.5), R((0, 0, 1), sx*0.8), S(0.1, 4.0, 6)), (0.36, 0.26, 0.17)))
    for k in range(-3, 4):
        I.append(it(r, 'box', M(T(0, 0.01, Z + k*0.6), S(6, 0.02, 0.05)), (0.3, 0.22, 0.14)))
    I.append(it(r, 'cyl', M(T(0, 2.2, Z - 0.2), S(0.01, 0.6, 0.01)), (0.1, 0.1, 0.1)))
    I.append(it(r, 'sph', M(T(0, 2.15, Z - 0.2), S(0.07, 0.09, 0.07)), (1.0, 0.85, 0.5), emis=1.0))
    # cardboard box of old decorations
    B0 = np.array([0, 0, Z])
    I.append(it(r, 'box', M(T(*(B0 + [0, 0.3, 0])), S(0.9, 0.6, 0.65)), (0.62, 0.48, 0.3)))
    op = 0.0 if bn == 'wait' else ss(T_NOPE - 0.1, T_NOPE + 0.25, t) if n == 'nope' else 1.0
    for sz in (-1, 1):
        I.append(it(r, 'box', M(T(*(B0 + [0, 0.6, sz*0.325])), R((1, 0, 0), -sz*(math.pi*0.85*op)), S(0.9, 0.02, 0.32), T(0, 0, -sz*0.5)), (0.58, 0.44, 0.27)))
    if bn == 'wait':
        I.append(it(r, 'box', M(T(*(B0 + [0, 0.61, 0])), S(0.92, 0.01, 0.1)), (0.75, 0.68, 0.5)))
    if op > 0.3:
        for k in range(26):
            a = k*2.4; rr = 0.045*math.sqrt(k)
            I.append(it(r, 'sph', M(T(*(B0 + [rr*math.cos(a)*1.3, 0.58, rr*math.sin(a)])), S(0.07, 0.04, 0.07)), WHITE, emis=0.15))
        for k, c in enumerate([(0.85, 0.12, 0.12), (0.95, 0.75, 0.2), (0.2, 0.35, 0.8)]):
            I.append(it(r, 'sph', M(T(*(B0 + [-0.25 + k*0.25, 0.63, 0.12 - 0.1*k])), S(0.08)), c, spec=1.0))
        snowbox(r, I, B0 + np.array([0.28, 0.72, -0.12]), t, tilt=0.4, sc_=0.5)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('box', 'banned'):
        table_box(r, I, t, banned=((t - T_BANNED + 0.05)/0.35 if bn == 'banned' and t > T_BANNED - 0.05 else 0.0))
        return I
    if bn == 'film': film(r, I, t); return I
    if bn == 'fibre': fibre(r, I, t); return I
    if bn in ('lungs', 'cancer'): lungs(r, I, t); return I
    if bn in ('wait', 'nope'): attic(r, I, t); return I
    room(r, I, t, pour=(bn in ('hook', 'sprinkle', 'end')))
    if n == 'genius2':
        u = eob((t - T_GENIUS + 0.05)/0.3); s2 = 0.3 + 0.7*u
        I.append(it(r, 'box', M(T(0.95, 1.75, 0.6), R((0, 0, 1), 0.8), S(0.1*s2, 0.42*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))
        I.append(it(r, 'box', M(T(0.74, 1.64, 0.6), R((0, 0, 1), -0.75), S(0.1*s2, 0.24*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))
    if bn == 'notclose' and t > T_NOT - 0.05:
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 1.3, 1.0), R((0, 0, 1), sgn*0.785), S(1.4*sc2, 0.16*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    return I

PS = np.random.default_rng(7).random((2000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'sprinkle', 'end'):
        C0 = np.array([0.55, 2.45, 0.35]) + np.array([-0.3, -0.2, 0])
        for kk in range(260):
            sd = PS[kk]
            u = (t*0.9 + sd[0]) % 1.0
            p = C0 + np.array([(sd[1] - 0.5)*0.25 - u*0.4 + (sd[3] - 0.5)*u*0.9, -u*2.3, (sd[2] - 0.5)*0.25 + (sd[4] - 0.5)*u*0.9])
            out.append([p[0], p[1], p[2], 0.018 + 0.012*sd[3], 0.97, 0.97, 1.0])
    if bn in ('hook', 'genius', 'notclose', 'sprinkle', 'end', 'film'):
        Z = ZFILM if bn == 'film' else 0.0
        cnt = 500 if bn == 'film' else 150
        for kk in range(cnt):
            sd = PS[300 + kk]
            u = (t*(0.35 if bn != 'film' else 0.6) + sd[0]) % 1.0
            x = (sd[1] - 0.5)*5 + 0.15*math.sin(t*1.3 + sd[3]*9); z = Z + (sd[2] - 0.5)*3.5
            out.append([x, 3.2 - u*3.2, z, 0.012 + 0.02*sd[3], 0.95, 0.95, 0.98])
    if bn == 'lungs':
        Z = ZLUNG
        for kk in range(90):
            sd = PS[900 + kk]
            u = (t*0.8 + sd[0]) % 1.0
            if u < 0.5:
                p = np.array([(sd[1] - 0.5)*0.05, 2.6 - u*2*1.1, Z + 0.05])
            else:
                v = (u - 0.5)*2; sx = -1 if sd[2] < 0.5 else 1
                p = np.array([sx*(0.1 + 0.45*v) + (sd[3] - 0.5)*0.3*v, 1.5 - 0.6*v, Z + 0.3])
            out.append([p[0], p[1], p[2], 0.014, 0.95, 0.95, 0.95])
    if n == 'nope2' or (n == 'nope' and t > T_NOPE + 0.1):
        Z = ZATT
        for kk in range(160):
            sd = PS[1200 + kk]
            u = ((t - T_NOPE)*0.35 + sd[0]) % 1.0
            p = np.array([(sd[1] - 0.5)*0.8 + (sd[3] - 0.5)*u*1.4, 0.6 + u*1.6, Z + (sd[2] - 0.5)*0.6 + (sd[4] - 0.5)*u])
            out.append([p[0], p[1], p[2], 0.012 + 0.01*sd[3], 0.92, 0.92, 0.9])
    if bn in ('wait', 'nope'):
        Z = ZATT
        for kk in range(60):
            sd = PS[1500 + kk]
            x = (sd[0] - 0.5)*3 + 0.1*math.sin(t*0.4 + sd[3]*6); y = 0.3 + sd[1]*2.2; z = Z + (sd[2] - 0.5)*2
            out.append([x, y, z, 0.008, 0.95, 0.85, 0.6])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(box=np.array([-0.3, 1.05, ZBOX + 0.1]), pile=np.array([0.35, 0.75, ZBOX + 0.1]), tree=np.array([0.4, 1.4, 0.3]),
                wreath=np.array([1.45, 2.15, -1.35]), lung=np.array([0.55, 1.2, ZLUNG + 0.35]), fib=np.array([0.3, 1.25, ZMIC + 0.1]),
                cam=np.array([1.1, 1.6, ZFILM + 0.6]), dbox=np.array([0.0, 0.62, ZATT + 0.1]), pour=np.array([0.55, 2.45, 0.35]))

IMPACTS = sorted([(0.2, 1.0), (T_ASB, 1.0), (T_FIRE, 0.8), (T_GENIUS, 0.6), (T_SPRINK, 0.5), (T_HOLLY, 0.8), (T_NOT, 0.9),
                  (T_TINY, 0.8), (T_STAY, 0.7), (T_CANCER, 1.0), (T_NOPE, 1.0), (T_DECO, 0.6), (T_BANNED, 1.0), (T_TREE, 0.7)])
GLITCH = [T_NOT, T_WAIT, T_CANCER - 0.05]

C = {
 'hook': [((0.4, 1.9, 3.6), (0.2, 1.5, 0), 48), ((0.3, 1.8, 3.2), (0.2, 1.5, 0), 44)],
 'hook2': [((1.2, 2.0, 2.2), (0.35, 1.7, 0.2), 42), ((1.1, 1.9, 2.0), (0.3, 1.65, 0.2), 38)],
 'box': [((0.3, 1.4, ZBOX + 2.6), (-0.1, 0.9, ZBOX), 40), ((0.1, 1.3, ZBOX + 2.3), (-0.2, 0.9, ZBOX), 36)],
 'box2': [((1.0, 1.1, ZBOX + 1.6), (0.35, 0.8, ZBOX + 0.1), 38), ((0.9, 1.05, ZBOX + 1.45), (0.4, 0.8, ZBOX + 0.1), 34)],
 'genius': [((-0.8, 1.5, 4.4), (0, 1.3, 0), 48), ((-0.5, 1.6, 4.0), (0, 1.35, 0), 46)],
 'genius2': [((0.8, 1.7, 3.6), (0.5, 1.5, 0.3), 46), ((0.7, 1.7, 3.3), (0.5, 1.55, 0.3), 42)],
 'sprinkle': [((1.6, 2.4, 3.4), (0.3, 1.6, 0.1), 46), ((1.4, 2.2, 3.1), (0.2, 1.5, 0.1), 44)],
 'sprinkle2': [((1.0, 2.0, 1.4), (1.45, 1.85, -1.4), 40), ((1.1, 1.95, 1.2), (1.45, 1.85, -1.4), 36)],
 'film': [((2.8, 2.2, ZFILM + 4.0), (-0.2, 1.0, ZFILM), 50), ((2.4, 2.0, ZFILM + 3.6), (-0.2, 1.0, ZFILM), 48)],
 'film2': [((0.8, 1.3, ZFILM + 2.4), (-0.9, 0.9, ZFILM - 0.8), 40), ((0.6, 1.2, ZFILM + 2.2), (-0.9, 0.9, ZFILM - 0.8), 36)],
 'notclose': [((0, 2.0, 5.2), (0, 1.3, 0), 50), ((0, 1.9, 4.6), (0, 1.3, 0), 48)],
 'notclose2': [((0.8, 1.7, 4.2), (0, 1.3, 0.5), 50), ((0.6, 1.6, 3.8), (0, 1.3, 0.5), 48)],
 'fibre': [((0, 1.4, ZMIC + 3.4), (-0.3, 1.0, ZMIC), 44), ((0.2, 1.4, ZMIC + 3.0), (-0.3, 1.0, ZMIC), 40)],
 'fibre2': [((0.3, 1.5, ZMIC + 2.6), (0, 1.2, ZMIC), 46), ((0.1, 1.4, ZMIC + 2.0), (0, 1.2, ZMIC), 40)],
 'lungs': [((0.0, 1.7, ZLUNG + 5.4), (0, 1.35, ZLUNG), 44), ((0.2, 1.6, ZLUNG + 4.9), (0, 1.3, ZLUNG), 42)],
 'lungs2': [((0.8, 1.3, ZLUNG + 2.0), (0.5, 1.1, ZLUNG + 0.3), 40), ((0.7, 1.25, ZLUNG + 1.8), (0.5, 1.1, ZLUNG + 0.3), 36)],
 'cancer': [((-0.3, 1.5, ZLUNG + 4.8), (0, 1.2, ZLUNG), 44), ((-0.2, 1.45, ZLUNG + 4.4), (0, 1.2, ZLUNG), 42)],
 'cancer2': [((0.3, 1.2, ZLUNG + 3.0), (0.4, 1.0, ZLUNG), 40), ((0.3, 1.15, ZLUNG + 2.7), (0.45, 1.0, ZLUNG), 38)],
 'wait': [((1.4, 1.5, ZATT + 3.0), (0, 0.6, ZATT), 46), ((1.1, 1.4, ZATT + 2.6), (0, 0.6, ZATT), 42)],
 'wait2': [((-0.9, 1.2, ZATT + 2.0), (0, 0.5, ZATT), 42), ((-0.8, 1.15, ZATT + 1.8), (0, 0.5, ZATT), 38)],
 'nope': [((0.3, 1.9, ZATT + 2.2), (0, 0.6, ZATT), 44), ((0.2, 1.8, ZATT + 2.0), (0, 0.6, ZATT), 42)],
 'nope2': [((0.6, 1.6, ZATT + 1.4), (0.05, 0.6, ZATT), 40), ((0.5, 1.5, ZATT + 1.3), (0.05, 0.6, ZATT), 36)],
 'banned': [((0.6, 1.3, ZBOX + 2.8), (0, 0.9, ZBOX), 42), ((0.4, 1.25, ZBOX + 2.5), (-0.1, 0.9, ZBOX), 40)],
 'banned2': [((0.0, 1.1, ZBOX + 2.6), (-0.3, 0.95, ZBOX + 0.4), 40), ((-0.1, 1.1, ZBOX + 2.3), (-0.3, 0.95, ZBOX + 0.4), 36)],
 'end': [((0.3, 1.8, 3.2), (0.2, 1.5, 0), 44), ((0.4, 1.9, 3.6), (0.2, 1.5, 0), 48)],
 'end2': [((1.1, 1.9, 2.0), (0.3, 1.65, 0.2), 38), ((0.4, 1.9, 3.6), (0.2, 1.5, 0), 48)],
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
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
