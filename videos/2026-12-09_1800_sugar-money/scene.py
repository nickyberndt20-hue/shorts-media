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

SENT_NAMES = ['hook', 'villain', 'heart', 'point', 'harvard', 'money', 'journal', 'blamed', 'wait', 'nope', 'years', 'now', 'end']
EXTRA = [('hook2', wt(0, 'secretly') - 0.06), ('hook3', wt(0, 'scientists') - 0.06), ('villain2', wt(1, 'villain') - 0.06),
         ('heart2', wt(2, 'hurts') - 0.06), ('point2', wt(3, 'pointing') - 0.06), ('harvard2', wt(4, 'harvard') - 0.06),
         ('money2', wt(5, 'thousand') - 0.06), ('journal2', wt(6, 'review') - 0.06), ('journal3', wt(6, 'top') - 0.06),
         ('blamed2', wt(7, 'blamed') - 0.06), ('wait2', wt(8, 'said') - 0.06), ('nope2', wt(9, 'never') - 0.06),
         ('years2', wt(10, '50') - 0.06), ('now2', wt(11, 'say') - 0.06), ('end2', wt(12, 'trusted') - 0.06)]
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

T_1965 = wt(0, '1965'); T_SECRET = wt(0, 'secretly'); T_PAID = wt(0, 'paid'); T_SCI = wt(0, 'scientists')
T_FAT = wt(1, 'fat'); T_VILLAIN = wt(1, 'villain'); T_HURTS = wt(2, 'hurts'); T_HEART = wt(2, 'heart')
T_POINT = wt(3, 'pointing'); T_SUGAR3 = wt(3, 'sugar'); T_GROUP = wt(4, 'group'); T_HARV = wt(4, 'harvard')
T_SIX = wt(5, 'six'); T_THOUS = wt(5, 'thousand'); T_1967 = wt(6, '1967'); T_REVIEW = wt(6, 'review'); T_TOP = wt(6, 'top')
T_EASY = wt(7, 'easy'); T_BLAMED = wt(7, 'blamed'); T_WAIT = wt(8, 'wait'); T_SAID = wt(8, 'said'); T_NOPE = wt(9, 'nope')
T_NEVER = wt(9, 'never'); T_NOBODY = wt(10, 'nobody'); T_50 = wt(10, '50'); T_NOW = wt(11, 'now'); T_SAY = wt(11, 'say')
T_WOULD = wt(12, 'would'); T_STUDY = wt(12, 'study')
T_BALL = T_NOPE

OFFBG = (0.09, 0.07, 0.06); STAGEBG = (0.04, 0.03, 0.05); BODYBG = (0.10, 0.03, 0.04); PAPERBG = (0.08, 0.08, 0.1)
WHITE = (0.97, 0.97, 0.98); BUTTER = (1.0, 0.85, 0.35); CASH = (0.45, 0.65, 0.42); WOOD = (0.45, 0.28, 0.16)
SKIN = (0.88, 0.68, 0.55); COAT = (0.94, 0.95, 0.97); HAIR = (0.25, 0.18, 0.12)
ZV, ZH, ZJ, ZA, ZF = 40.0, 80.0, 120.0, 160.0, 200.0
def zone(b):
    return {'villain': ZV, 'point': ZV, 'blamed': ZV, 'heart': ZH, 'journal': ZJ, 'wait': ZJ, 'nope': ZJ, 'years': ZA, 'now': ZF}.get(b, 0.0)
def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b in ('villain', 'point', 'blamed'): return STAGEBG
    if b == 'heart': return BODYBG
    if b in ('journal', 'wait', 'nope', 'now'): return PAPERBG
    return OFFBG
def SHADOW_FOR(n, t):
    return ((0, 1.0, zone(base(n))), 3.0)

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
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(12, 18))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('cone', tcone())
    ring = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*np.pi, 40, endpoint=False)]
    r.mesh('ring', g.tube(ring, 0.12, n=10, closed=True))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))
def wp(Mx, p): v = Mx @ np.array([*p, 1.0], 'f4'); return v[:3]

def person(r, I, p, yaw, t, coat=True, ph=0.0, hand=None, tie=(0.6, 0.12, 0.12), glasses=True):
    Pm = M(T(*p), R((0, 1, 0), yaw))
    br = 0.01*math.sin(t*3 + ph)
    I.append(it(r, 'rb', M(Pm, T(0, 0.6, 0), S(0.27, 0.6 + br, 0.18)), COAT if coat else (0.2, 0.22, 0.28), spec=0.3))
    I.append(it(r, 'box', M(Pm, T(0, 0.98, 0.17), S(0.1, 0.24, 0.02)), (0.85, 0.85, 0.9)))
    I.append(it(r, 'box', M(Pm, T(0, 0.93, 0.185), S(0.04, 0.22, 0.02)), tie))
    H = M(Pm, T(0, 1.4, 0), R((0, 1, 0), 0.2*math.sin(t*1.3 + ph)))
    I.append(it(r, 'sph', M(H, S(0.19)), SKIN, spec=0.2))
    I.append(it(r, 'sph', M(H, T(0, 0.08, -0.03), S(0.2, 0.13, 0.19)), HAIR))
    if glasses:
        for sx in (-0.075, 0.075):
            I.append(it(r, 'ring', M(H, T(sx, 0.02, 0.18), S(0.055)), (0.05, 0.05, 0.05)))
    shL = wp(Pm, (-0.27, 1.08, 0)); shR = wp(Pm, (0.27, 1.08, 0))
    hL = wp(Pm, (-0.32, 0.5, 0.05)); hR = hand if hand is not None else wp(Pm, (0.32, 0.5, 0.05))
    col = COAT if coat else (0.2, 0.22, 0.28)
    for s0, h in ((shL, hL), (shR, hR)):
        I.append(it(r, 'cyl', seg(s0, h, 0.055), col, spec=0.3))
        I.append(it(r, 'sph', M(T(*h), S(0.06)), SKIN))

def cubes(r, I, c, n, t, seed=1, spread=0.25):
    rng = np.random.default_rng(seed)
    for k in range(n):
        a = rng.random()*6.28; rr = spread*math.sqrt(rng.random())
        h = 0.06*(1 - rr/spread)*3*rng.random()
        I.append(it(r, 'box', M(T(c[0] + rr*math.cos(a), c[1] + h + 0.04, c[2] + rr*math.sin(a)), R((0, 1, 0), rng.random()*3), S(0.08)), WHITE, spec=0.5, emis=0.1))

def envelope(r, I, p, u_open=0.0, rot=0.0):
    B = M(T(*p), R((0, 1, 0), rot))
    I.append(it(r, 'box', M(B, S(0.55, 0.04, 0.32)), (0.85, 0.75, 0.55), spec=0.2))
    I.append(it(r, 'box', M(B, T(0, 0.025, 0.0), S(0.42, 0.03, 0.2), T(0, 0, 0)), CASH))
    I.append(it(r, 'box', M(B, T(0, 0.03, 0.16), R((1, 0, 0), -2.6*u_open), S(0.55, 0.01, 0.16), T(0, 0, -0.5)), (0.8, 0.7, 0.5)))

def office(r, I, t, Z=0.0):
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.3, 0.22, 0.16), spec=0.3))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.6), S(20, 5, 0.2)), (0.32, 0.36, 0.3)))
    I.append(it(r, 'box', M(T(-1.5, 1.9, Z - 1.48), S(0.9, 1.1, 0.04)), (0.05, 0.08, 0.2), spec=0.9))
    I.append(it(r, 'box', M(T(0, 0.75, Z), S(2.4, 0.08, 1.1)), WOOD, spec=0.4))
    for sx in (-1.1, 1.1):
        for sz in (-0.45, 0.45):
            I.append(it(r, 'box', M(T(sx, 0.37, Z + sz), S(0.08, 0.74, 0.08)), WOOD))
    # lamp
    I.append(it(r, 'cyl', M(T(-0.95, 0.8, Z - 0.3), S(0.12, 0.03, 0.12)), (0.1, 0.3, 0.15), spec=0.8))
    I.append(it(r, 'cyl', seg((-0.95, 0.8, Z - 0.3), (-0.85, 1.25, Z - 0.3), 0.02), (0.1, 0.3, 0.15)))
    I.append(it(r, 'sph', M(T(-0.75, 1.25, Z - 0.25), S(0.16, 0.1, 0.16)), (0.1, 0.35, 0.18), spec=0.8))
    I.append(it(r, 'sph', M(T(-0.75, 1.18, Z - 0.25), S(0.06)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))
    # sugar bowl + cubes
    I.append(it(r, 'cyl', M(T(0.75, 0.79, Z - 0.25), S(0.2, 0.14, 0.2)), (0.9, 0.9, 0.95), spec=0.9))
    cubes(r, I, (0.75, 0.88, Z - 0.25), 14, t, seed=2, spread=0.14)
    # envelope sliding across the desk to the scientist
    u = ease(ss(0.0, T_PAID + 0.2, t))
    envelope(r, I, (-0.6 + 1.0*u, 0.81, Z + 0.25), u_open=ss(T_PAID, T_PAID + 0.4, t), rot=0.2)
    # sugar boss (suit) and scientist (coat)
    person(r, I, (-0.6, 0.0, Z - 0.75), 0.3, t, coat=False, glasses=False, hand=np.array([-0.2 + 0.6*u, 0.84, Z + 0.15]))
    person(r, I, (0.6, 0.0, Z - 0.75), -0.3, t, coat=True, ph=1.0, hand=np.array([0.45, 0.84 + 0.05*math.sin(t*4), Z + 0.1]))

def scale(r, I, t, tilt):
    Z = ZV
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.15, 0.12, 0.14)))
    I.append(it(r, 'box', M(T(0, 0.05, Z), S(0.8, 0.1, 0.5)), (0.6, 0.5, 0.25), spec=0.9, shin=80))
    I.append(it(r, 'cyl', M(T(0, 0.1, Z), S(0.05, 1.4, 0.05)), (0.75, 0.6, 0.25), spec=1.0, shin=90))
    Bm = M(T(0, 1.5, Z), R((0, 0, 1), tilt))
    I.append(it(r, 'box', M(Bm, S(2.6, 0.07, 0.07)), (0.75, 0.6, 0.25), spec=1.0, shin=90))
    for sx, kind in ((-1.2, 'sugar'), (1.2, 'fat')):
        top = wp(Bm, (sx, 0, 0)); pan = top + np.array([0, -0.8, 0])
        for a in (0, 2.1, 4.2):
            I.append(it(r, 'cyl', seg(pan + [0.3*math.cos(a), 0.02, 0.3*math.sin(a)], top, 0.008), (0.8, 0.7, 0.4)))
        I.append(it(r, 'cyl', M(T(*pan), S(0.38, 0.04, 0.38)), (0.75, 0.6, 0.25), spec=1.0, shin=90))
        if kind == 'sugar':
            cubes(r, I, pan + [0, 0.02, 0], 22, t, seed=4, spread=0.25)
        else:
            I.append(it(r, 'rb', M(T(*(pan + [0, 0.16, 0])), S(0.32, 0.14, 0.2)), BUTTER, spec=0.5))
    return Bm

def stage(r, I, t):
    b = base(shot_of(t)[1]); n = shot_of(t)[1]
    tilt = 0.0
    if b == 'point': tilt = 0.35*ss(T_POINT - 0.2, T_SUGAR3 + 0.2, t)   # sugar side goes down
    if b == 'blamed': tilt = 0.35*(1 - ss(T_EASY - 0.1, T_EASY + 0.3, t)) - 0.4*ss(T_BLAMED - 0.1, T_BLAMED + 0.3, t)
    Bm = scale(r, I, t, tilt)
    # spotlight cone + red ring on the "villain"
    if b == 'villain' and t > T_FAT - 0.1:
        u = eob(ss(T_FAT - 0.1, T_FAT + 0.25, t))
        p = wp(Bm, (1.2, -0.55, 0))
        I.append(it(r, 'ring', M(T(*p), S(0.5*u + 0.01)), (0.9, 0.12, 0.1), emis=0.5))
        if t > T_VILLAIN - 0.1:
            # devil horns on the butter
            for sx in (-1, 1):
                I.append(it(r, 'cone', M(T(*(p + [sx*0.15, 0.1, 0])), R((0, 0, 1), -sx*0.3), S(0.05, 0.22*eob(ss(T_VILLAIN - 0.1, T_VILLAIN + 0.2, t)) + 0.001, 0.05)), (0.85, 0.1, 0.1), emis=0.3))
    if b == 'point' and t > T_POINT - 0.1:
        p = wp(Bm, (-1.2, -0.55, 0))
        u = eob(ss(T_POINT - 0.1, T_POINT + 0.3, t))
        I.append(it(r, 'ring', M(T(*p), S(0.5*u + 0.01)), (0.9, 0.12, 0.1), emis=0.5))
        # pointing fingers (arrows) from studies (paper sheets)
        for k, sx in enumerate((-2.2, -0.2)):
            I.append(it(r, 'box', M(T(sx, 1.3 + 0.3*k, ZV + 0.6), R((0, 0, 1), 0.2), S(0.4, 0.55, 0.01)), WHITE))
    if b == 'blamed' and t > T_BLAMED - 0.1:
        p = wp(Bm, (1.2, -0.55, 0))
        u = eob(ss(T_BLAMED - 0.1, T_BLAMED + 0.25, t))
        I.append(it(r, 'ring', M(T(*p), S(0.5*u + 0.01)), (0.9, 0.12, 0.1), emis=0.5))
        for sx in (-1, 1):
            I.append(it(r, 'cone', M(T(*(p + [sx*0.15, 0.1, 0])), R((0, 0, 1), -sx*0.3), S(0.05, 0.22*u + 0.001, 0.05)), (0.85, 0.1, 0.1), emis=0.3))
    if b == 'blamed' and t < T_BLAMED and t > T_EASY:
        p = wp(Bm, (-1.2, -0.5, 0))
        I.append(it(r, 'ring', M(T(*p), S(0.45*eob(ss(T_EASY - 0.1, T_EASY + 0.2, t)) + 0.01)), (0.3, 0.85, 0.4), emis=0.5))

def heart(r, I, t):
    Z = ZH
    beat = 1 + 0.08*max(0, math.sin(t*7))**8 + (0.12*math.exp(-(t - T_HURTS)*4) if t > T_HURTS else 0)
    H = M(T(0, 1.2, Z), S(beat))
    col = (0.8, 0.12, 0.15)
    for sx in (-1, 1):
        I.append(it(r, 'sph', M(H, T(sx*0.28, 0.2, 0), S(0.38, 0.38, 0.3)), col, spec=0.6, shin=60))
    I.append(it(r, 'cone', M(H, T(0, 0.12, 0), R((1, 0, 0), math.pi), S(0.6, 0.75, 0.3)), col, spec=0.6, shin=60))
    # floating question marks: small spheres + ring segments
    if t > T_HURTS - 0.1:
        for k in range(3):
            a = t*1.5 + k*2.1
            p = np.array([1.0*math.cos(a), 1.3 + 0.5*math.sin(a*1.3), Z + 0.5*math.sin(a)])
            I.append(it(r, 'sph', M(T(*p), S(0.08)), (1.0, 0.85, 0.3), emis=0.6))

def harvard(r, I, t):
    b = base(shot_of(t)[1])
    Z = 0.0
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.34, 0.25, 0.18)))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.6), S(20, 5, 0.2)), (0.45, 0.2, 0.18)))
    # bookshelf
    for k in range(4):
        I.append(it(r, 'box', M(T(1.6, 0.5 + k*0.45, Z - 1.3), S(1.2, 0.04, 0.4)), WOOD))
        for j in range(9):
            c = [(0.6, 0.15, 0.15), (0.2, 0.3, 0.55), (0.25, 0.45, 0.3)][(j + k) % 3]
            I.append(it(r, 'box', M(T(1.1 + j*0.12, 0.68 + k*0.45, Z - 1.3), S(0.09, 0.32, 0.3)), c))
    for k, x in enumerate((-0.9, 0.0, 0.9)):
        person(r, I, (x, 0, Z - 0.2), 0.0, t, coat=True, ph=k*1.3)
    if b == 'money':
        u = ss(T_SIX - 0.1, T_THOUS + 0.6, t)
        for k in range(int(26*u)):
            col_ = k % 2; h = k//2
            I.append(it(r, 'box', M(T(-0.35 + col_*0.7, 0.05 + h*0.05, Z + 0.9), R((0, 1, 0), 0.15*math.sin(k)), S(0.5, 0.045, 0.25)), CASH, spec=0.2))
    else:
        u = ease(ss(T_GROUP, T_HARV + 0.2, t))
        envelope(r, I, (-2.5 + 2.5*u, 1.0 + 0.4*math.sin(u*math.pi), Z + 0.5), rot=u*6)

def book(r, I, t):
    Z = ZJ
    b = base(shot_of(t)[1]); n = shot_of(t)[1]
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.25, 0.2, 0.17)))
    op = ss(T_1967 - 0.2, T_REVIEW + 0.2, t) if b == 'journal' else 1.0
    I.append(it(r, 'box', M(T(0, 0.03, Z), S(1.6, 0.06, 1.1)), (0.15, 0.2, 0.4), spec=0.4))
    # right page (flat) + left cover swinging open
    I.append(it(r, 'box', M(T(0.4, 0.075, Z), S(0.76, 0.02, 1.0)), (0.96, 0.95, 0.9)))
    I.append(it(r, 'box', M(T(0, 0.08, Z), R((0, 0, 1), math.pi*(1 - op)), T(-0.4, 0, 0), S(0.8, 0.03, 1.05)), (0.96, 0.95, 0.9) if op > 0.5 else (0.15, 0.2, 0.4)))
    # text lines on the right page
    for k in range(11):
        w_ = 0.6 if k % 4 else 0.4
        I.append(it(r, 'box', M(T(0.4 - (0.6 - w_)/2, 0.088, Z - 0.42 + k*0.075), S(w_, 0.004, 0.03)), (0.3, 0.3, 0.32)))
    # big "FAT" bars headline (red block) on left page
    if op > 0.6:
        I.append(it(r, 'box', M(T(-0.4, 0.1, Z - 0.3), S(0.6, 0.01, 0.18)), (0.85, 0.15, 0.12), emis=0.2))
        I.append(it(r, 'rb', M(T(-0.4, 0.15, Z + 0.1), S(0.22, 0.07, 0.14)), BUTTER, spec=0.5))
    if b in ('wait', 'nope'):
        # empty "funded by" line at the bottom, magnifier sweeping
        I.append(it(r, 'box', M(T(0.4, 0.09, Z + 0.42), S(0.6, 0.006, 0.05)), (1.0, 0.85, 0.3), emis=0.4*(0.5 + 0.5*math.sin(t*8))))
        mx = 0.1 + 0.35*math.sin(t*2.0)
        I.append(it(r, 'ring', M(T(mx, 0.35, Z + 0.4), R((1, 0, 0), -1.2), S(0.2)), (0.2, 0.2, 0.22), spec=1.0))
        I.append(it(r, 'cyl', seg((mx + 0.18, 0.4, Z + 0.55), (mx + 0.5, 0.55, Z + 0.85), 0.03), (0.3, 0.2, 0.12)))
        if b == 'nope' and t > T_NOPE - 0.05:
            u = eob((t - T_NOPE + 0.05)/0.3)
            for sg in (-1, 1):
                I.append(it(r, 'box', M(T(0.4, 0.2, Z + 0.42), R((0, 1, 0), sg*0.785), S(0.7*u + 0.01, 0.03, 0.08)), (0.9, 0.12, 0.1), emis=0.35))

def archive(r, I, t):
    Z = ZA
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.3, 0.27, 0.24)))
    for sx in (-1.3, 1.3):
        for k in range(4):
            I.append(it(r, 'box', M(T(sx, 0.3 + k*0.6, Z - 0.6), S(1.4, 0.04, 0.6)), (0.4, 0.4, 0.42), spec=0.6))
            for j in range(3):
                I.append(it(r, 'box', M(T(sx - 0.45 + j*0.45, 0.5 + k*0.6, Z - 0.6), S(0.38, 0.35, 0.5)), (0.65, 0.55, 0.38)))
    # one box on the floor opens, papers fly out (found in 2011)
    u = ss(T_50 - 0.2, T_50 + 0.3, t) if base(shot_of(t)[1]) == 'years' else 0.0
    I.append(it(r, 'box', M(T(0, 0.2, Z + 0.3), S(0.5, 0.4, 0.4)), (0.68, 0.57, 0.4)))
    I.append(it(r, 'box', M(T(0, 0.41, Z + 0.1), R((1, 0, 0), -2.0*u), S(0.5, 0.02, 0.4), T(0, 0, 0.5)), (0.65, 0.53, 0.37)))
    for k in range(10):
        if u <= 0: break
        a = k*0.63
        v = cl((t - T_50 + 0.2 - k*0.04)*1.3)
        p = np.array([0.6*math.cos(a)*v, 0.45 + 1.6*v - 1.0*v*v, Z + 0.3 + 0.5*math.sin(a)*v])
        I.append(it(r, 'box', M(T(*p), R((0, 1, 0), k + t*2), R((1, 0, 0), 0.5 + t*3 + k), S(0.22, 0.005, 0.3)), WHITE))
    # magnifier person
    person(r, I, (0.9, 0, Z + 0.7), -0.8, t, coat=False, ph=0.5, tie=(0.2, 0.3, 0.6), hand=np.array([0.45, 0.9, Z + 0.55]))

def form(r, I, t):
    Z = ZF
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.3, 0.24, 0.18)))
    I.append(it(r, 'box', M(T(0, 0.75, Z), S(2.4, 0.08, 1.1)), WOOD, spec=0.4))
    I.append(it(r, 'box', M(T(0, 0.8, Z), S(0.9, 0.02, 1.0)), (0.55, 0.4, 0.25)))
    I.append(it(r, 'box', M(T(0, 0.815, Z + 0.03), S(0.8, 0.01, 0.9)), WHITE))
    I.append(it(r, 'box', M(T(0, 0.83, Z - 0.45), S(0.3, 0.04, 0.08)), (0.7, 0.7, 0.72), spec=1.0))
    for k in range(4):
        z = Z - 0.25 + k*0.18
        I.append(it(r, 'box', M(T(-0.3, 0.825, z), S(0.08, 0.01, 0.08)), (0.2, 0.2, 0.22)))
        I.append(it(r, 'box', M(T(0.08, 0.825, z), S(0.5, 0.005, 0.025)), (0.35, 0.35, 0.37)))
        u = eob(ss(T_SAY - 0.3 + k*0.15, T_SAY + k*0.15, t))
        if u > 0:
            I.append(it(r, 'box', M(T(-0.33, 0.84, z + 0.01), R((0, 1, 0), 0.8), S(0.03, 0.012, 0.08*u)), (0.2, 0.8, 0.35), emis=0.5))
            I.append(it(r, 'box', M(T(-0.29, 0.84, z - 0.0), R((0, 1, 0), -0.6), S(0.03, 0.012, 0.13*u)), (0.2, 0.8, 0.35), emis=0.5))
    person(r, I, (0.0, 0.0, Z - 0.85), 0.0, t, coat=True, ph=2.0, hand=np.array([0.25, 0.86, Z + 0.1 + 0.1*math.sin(t*3)]))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('villain', 'point', 'blamed'): stage(r, I, t); return I
    if bn == 'heart': heart(r, I, t); return I
    if bn in ('harvard', 'money'): harvard(r, I, t); return I
    if bn in ('journal', 'wait', 'nope'): book(r, I, t); return I
    if bn == 'years': archive(r, I, t); return I
    if bn == 'now': form(r, I, t); return I
    office(r, I, t)
    return I

PS = np.random.default_rng(7).random((2000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'end'):
        for kk in range(70):
            sd = PS[kk]
            u = (t*0.6 + sd[0]) % 1.0
            p = np.array([(sd[1] - 0.5)*3.0, 2.6 - u*2.0, (sd[2] - 0.5)*1.5])
            out.append([p[0], p[1], p[2], 0.022, 0.98, 0.98, 1.0])
    if bn == 'years':
        for kk in range(90):
            sd = PS[400 + kk]
            x = (sd[0] - 0.5)*3 + 0.1*math.sin(t*0.4 + sd[3]*6); y = 0.2 + sd[1]*2.4; z = ZA + (sd[2] - 0.5)*2
            out.append([x, y, z, 0.01, 0.9, 0.85, 0.7])
    if bn in ('villain', 'point', 'blamed'):
        for kk in range(60):
            sd = PS[700 + kk]
            x = (sd[0] - 0.5)*4; y = 0.2 + sd[1]*3; z = ZV + (sd[2] - 0.5)*2
            out.append([x, y, z, 0.01, 0.95, 0.9, 0.8])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(env=np.array([0.2, 0.85, 0.25]), sugarpan=np.array([-1.2, 0.95, ZV]), fatpan=np.array([1.2, 0.95, ZV]),
                book=np.array([0.4, 0.1, ZJ + 0.42]), box=np.array([0, 0.45, ZA + 0.3]), cash=np.array([0, 0.6, 0.9]))

IMPACTS = sorted([(0.2, 1.0), (T_1965, 0.8), (T_SECRET, 0.7), (T_PAID, 0.9), (T_FAT, 0.8), (T_VILLAIN, 1.0), (T_HURTS, 0.8),
                  (T_POINT, 0.7), (T_SUGAR3, 0.9), (T_HARV, 0.8), (T_THOUS, 1.0), (T_1967, 0.7), (T_TOP, 0.7), (T_BLAMED, 1.0),
                  (T_SAID, 0.5), (T_NOPE, 1.0), (T_NEVER, 0.7), (T_50, 1.0), (T_SAY, 0.7), (T_STUDY, 0.7)])
GLITCH = [T_SECRET, T_WAIT, T_NEVER + 0.1]

C = {
 'hook': [((0.2, 1.6, 2.6), (0.0, 0.95, 0), 44), ((0.15, 1.5, 2.3), (0.05, 0.95, 0), 40)],
 'hook2': [((1.0, 1.25, 1.2), (0.2, 0.85, 0.2), 40), ((0.9, 1.2, 1.05), (0.3, 0.85, 0.2), 36)],
 'hook3': [((-0.6, 1.5, 2.0), (0.5, 1.2, -0.6), 44), ((-0.5, 1.45, 1.8), (0.55, 1.25, -0.6), 40)],
 'villain': [((0.0, 1.5, ZV + 4.2), (0, 1.1, ZV), 46), ((0.4, 1.4, ZV + 3.6), (0.4, 1.0, ZV), 42)],
 'villain2': [((1.6, 1.2, ZV + 1.9), (1.2, 0.95, ZV), 40), ((1.5, 1.15, ZV + 1.7), (1.2, 0.95, ZV), 36)],
 'heart': [((0.0, 1.3, ZH + 4.8), (0, 0.95, ZH), 46), ((0.0, 1.3, ZH + 4.4), (0, 0.95, ZH), 44)],
 'heart2': [((0.9, 1.6, ZH + 3.6), (0, 0.95, ZH), 46), ((0.8, 1.5, ZH + 3.3), (0, 0.95, ZH), 42)],
 'point': [((0.0, 1.6, ZV + 4.4), (0, 1.1, ZV), 48), ((-0.3, 1.5, ZV + 4.0), (-0.3, 1.0, ZV), 46)],
 'point2': [((-1.6, 1.3, ZV + 2.2), (-1.2, 0.9, ZV), 42), ((-1.5, 1.2, ZV + 2.0), (-1.2, 0.85, ZV), 38)],
 'harvard': [((0.0, 1.6, 4.2), (0, 1.1, 0), 46), ((0.2, 1.5, 3.8), (0, 1.1, 0), 44)],
 'harvard2': [((-1.2, 1.3, 2.6), (0, 1.1, 0), 44), ((-1.0, 1.25, 2.3), (0, 1.1, 0), 40)],
 'money': [((0.0, 1.5, 3.4), (0, 0.6, 0.6), 44), ((0.0, 1.4, 3.1), (0, 0.6, 0.6), 42)],
 'money2': [((0.9, 0.9, 2.3), (0, 0.5, 0.9), 40), ((0.8, 0.85, 2.1), (0, 0.55, 0.9), 36)],
 'journal': [((0.0, 2.0, ZJ + 1.6), (0, 0.1, ZJ), 46), ((0.0, 1.8, ZJ + 1.4), (0, 0.1, ZJ), 44)],
 'journal2': [((-0.9, 1.2, ZJ + 1.3), (-0.2, 0.1, ZJ), 44), ((-0.8, 1.1, ZJ + 1.2), (-0.2, 0.1, ZJ), 40)],
 'journal3': [((0.0, 1.6, ZJ + 0.7), (0, 0.1, ZJ - 0.1), 48), ((0.0, 1.5, ZJ + 0.6), (0, 0.1, ZJ - 0.1), 44)],
 'blamed': [((0.0, 1.5, ZV + 4.2), (0, 1.1, ZV), 46), ((0.0, 1.45, ZV + 3.9), (0, 1.1, ZV), 44)],
 'blamed2': [((1.7, 1.2, ZV + 2.0), (1.2, 0.85, ZV), 40), ((1.6, 1.15, ZV + 1.8), (1.2, 0.85, ZV), 36)],
 'wait': [((0.0, 1.8, ZJ + 1.5), (0, 0.1, ZJ + 0.1), 46), ((0.1, 1.6, ZJ + 1.4), (0.1, 0.1, ZJ + 0.1), 42)],
 'wait2': [((0.9, 0.9, ZJ + 1.4), (0.3, 0.1, ZJ + 0.4), 42), ((0.8, 0.85, ZJ + 1.3), (0.3, 0.1, ZJ + 0.4), 38)],
 'nope': [((0.4, 1.0, ZJ + 1.5), (0.4, 0.1, ZJ + 0.4), 44), ((0.4, 0.95, ZJ + 1.35), (0.4, 0.1, ZJ + 0.4), 40)],
 'nope2': [((-0.5, 1.3, ZJ + 1.6), (0.2, 0.1, ZJ + 0.2), 46), ((-0.4, 1.2, ZJ + 1.5), (0.2, 0.1, ZJ + 0.2), 42)],
 'years': [((0.0, 1.6, ZA + 3.6), (0, 1.0, ZA), 48), ((0.1, 1.5, ZA + 3.2), (0, 1.0, ZA), 44)],
 'years2': [((-0.8, 0.9, ZA + 2.2), (0, 0.8, ZA + 0.3), 46), ((-0.7, 0.85, ZA + 2.0), (0, 0.85, ZA + 0.3), 42)],
 'now': [((0.0, 2.2, ZF + 1.6), (0, 0.8, ZF), 46), ((0.1, 2.0, ZF + 1.4), (0, 0.8, ZF), 42)],
 'now2': [((-0.6, 1.4, ZF + 0.9), (-0.2, 0.8, ZF), 42), ((-0.5, 1.35, ZF + 0.8), (-0.2, 0.8, ZF), 38)],
 'end': [((-0.5, 1.45, 1.8), (0.55, 1.25, -0.6), 40), ((0.2, 1.6, 2.6), (0.0, 0.95, 0), 44)],
 'end2': [((0.2, 1.6, 2.6), (0.0, 0.95, 0), 44), ((0.2, 1.6, 2.6), (0.0, 0.95, 0), 44)],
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
