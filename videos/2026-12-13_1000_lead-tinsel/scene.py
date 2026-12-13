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

# one shot per sentence + mid-sentence cuts (2c / 2g.9: shots ~0.5-1.5 s, varied)
SENT_NAMES = ['hook', 'upgrade', 'silver', 'tarnish', 'alu', 'notclose', 'lead', 'bro', 'wait', 'right', 'nope', 'stop', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'dripping') - 0.06), ('silver2', wt(2, 'real') - 0.06), ('tarnish2', wt(3, 'dark') - 0.06),
         ('alu2', wt(4, 'aluminum') - 0.06), ('alu3', wt(4, 'burned') - 0.06), ('notclose2', wt(5, 'not') - 0.06),
         ('lead2', wt(6, 'lead') - 0.06), ('lead3', wt(6, 'heavy') - 0.06), ('bro2', wt(7, 'heavy') - 0.06),
         ('wait2', wt(8, 'kids') - 0.06), ('wait3', wt(8, 'someone') - 0.06), ('nope2', wt(10, 'sold') - 0.06),
         ('stop2', wt(11, 'now') - 0.06), ('wait4', wt(8, 'stopped') - 0.06), ('nope3', wt(10, 'lead') - 0.06), ('stop3', wt(11, 'agreed') - 0.06), ('verdict2', wt(12, 'chad') - 0.06), ('end2', wt(13, 'grandma') - 0.06)]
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

T_LEAD0 = wt(0, 'lead'); T_DRIP = wt(0, 'dripping'); T_UPG = wt(1, 'upgrade'); T_SILV = wt(2, 'silver'); T_REAL = wt(2, 'real')
T_DARK = wt(3, 'dark'); T_ALU = wt(4, 'aluminum'); T_BURN = wt(4, 'burned'); T_NOT = wt(5, 'not')
T_LEAD = wt(6, 'lead'); T_CHEAP = wt(6, 'cheap'); T_HEAVY = wt(6, 'heavy'); T_SHINY = wt(6, 'shiny')
T_BRO = wt(7, 'bro'); T_METAL = wt(7, 'metal'); T_WAIT = wt(8, 'wait'); T_KIDS = wt(8, 'kids'); T_GRAB = wt(8, 'grab')
T_SOME = wt(8, 'someone'); T_RIGHT = wt(9, 'right'); T_NOPE = wt(10, 'nope'); T_SOLD = wt(10, 'sold'); T_1972 = wt(10, '1972')
T_STOP = wt(11, 'stop'); T_PLAST = wt(11, 'plastic'); T_VERD = wt(12, 'lead'); T_BOX = wt(13, 'box')
T_BALL = T_NOPE   # the big reveal (audio breakdown drops into it)

XO, XL, XS = 40.0, 80.0, -40.0
ROOMBG = (0.16, 0.12, 0.12); OLDBG = (0.08, 0.06, 0.05); LABBG = (0.12, 0.13, 0.16); SHOPBG = (0.2, 0.16, 0.12)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.28, 0.16, 0.08); SKIN = (0.9, 0.72, 0.6); RED = (0.85, 0.12, 0.1)
GREEN = (0.12, 0.42, 0.2); SILVER = (0.9, 0.92, 0.96); TARN = (0.2, 0.17, 0.15); ALU = (0.82, 0.84, 0.88); LEADC = (0.55, 0.57, 0.62)
CREAM = (0.95, 0.9, 0.78)
PLAST = [(0.95, 0.2, 0.6), (0.2, 0.8, 0.95), (0.95, 0.85, 0.2), (0.4, 0.95, 0.3), (0.7, 0.35, 0.95)]

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('silver', 'tarnish', 'alu', 'notclose'): return 'old'
    if b == 'lead': return 'lab'
    if b in ('nope', 'stop'): return 'shop'
    return 'room'
def BG_FOR(t): return {'room': ROOMBG, 'old': OLDBG, 'lab': LABBG, 'shop': SHOPBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'room': 0.0, 'old': XO, 'lab': XL, 'shop': XS}[loc(t)]
    return ((c, 1.2, 0), 5.0)
FOG = (60.0, 260.0)

def tcone(n=40):   # apex up at y=1, base radius 1 at y=0, outward normals
    a = np.linspace(0, 2*np.pi, n+1); V = []
    k = 1/math.sqrt(2)
    for i in range(n):
        a0, a1 = a[i], a[i+1]; am = (a0 + a1)/2
        for ang, y in [(a0, 0), (a1, 0), (am, 1)]:
            r = 1 - y; aa = ang
            nn = np.array([math.cos(aa)*k, k, math.sin(aa)*k])
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('tcone', tcone())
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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), arms=0.0, jaw=0.0, kid=False, lean=0.0, hair=(0.3, 0.2, 0.12), reach=None, mouth=False, bun=False):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17) if not kid else (0.25, 0.3, 0.5)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.27, 0.38, 0.17)), coat, spec=0.3))
    hs = 0.18 if kid else 0.15
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(hs)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(hs + 0.01, hs*0.8, hs + 0.01)), hair))
    if bun: I.append(it(r, 'sph', M(Pm, T(0, 1.83, -0.08), S(0.09)), hair))
    if jaw > 0.3:
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, hs - 0.01), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex*(1.2 if kid else 1), 1.67, hs), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        if reach is not None and sx == 1:
            hd = np.asarray(reach, float)
        elif mouth and sx == -1:
            hd = wp(Pm, (0.0, 1.55, hs + 0.08))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))

def tinsel_pts(n=150, seed=4, H=3.2, R0=1.25):
    rs = np.random.default_rng(seed); out = []
    for j in range(n):
        y = 0.35 + (H - 0.7)*rs.random()**0.8
        a = rs.random()*2*math.pi
        rr = R0*(1 - (y - 0.2)/H) + 0.02
        out.append((a, y, rr, rs.random()))
    return out
TP = tinsel_pts()

def tree(r, I, X, Z, t, col, shine=1.0, candles=False, flames=0.0, sway=1.0, glow=0.0, multi=False, front_only=False):
    I.append(it(r, 'cyl', M(T(X, 0.2, Z), S(0.12, 0.4, 0.12)), DKWOOD))
    for k, (y0, rad, h) in enumerate(((0.35, 1.35, 1.5), (1.25, 1.05, 1.35), (2.1, 0.75, 1.2))):
        I.append(it(r, 'tcone', M(T(X, y0, Z), S(rad, h, rad)), GREEN, spec=0.1))
    I.append(it(r, 'sph', M(T(X, 3.45, Z), S(0.12)), (1.0, 0.85, 0.2), emis=0.6))
    for j, (a, y, rr, s) in enumerate(TP):
        if front_only and math.sin(a) < -0.2: continue
        p = (X + rr*math.cos(a), y, Z + rr*math.sin(a))
        sw = sway*0.25*math.sin(t*(3 + 2*s) + s*9)
        c = PLAST[j % 5] if multi else col
        I.append(it(r, 'box', M(T(*p), R((0, 0, 1), sw), R((0, 1, 0), -a), T(0, -0.26, 0), S(0.04, 0.52, 0.015)), c,
                    spec=1.2*shine, shin=80.0, emis=0.25*glow))
    if candles:
        for j in range(10):
            a = j*2.4; y = 0.7 + 0.28*j
            rr = 1.25*(1 - (y - 0.2)/3.2) + 0.05
            p = (X + rr*math.cos(a), y, Z + rr*math.sin(a))
            I.append(it(r, 'cyl', M(T(*p), S(0.035, 0.18, 0.035)), CREAM))
            fl = 0.9 + 0.2*math.sin(t*23 + j)
            I.append(it(r, 'sph', M(T(p[0], p[1] + 0.23, p[2]), S(0.04*fl, 0.08*fl, 0.04*fl)), (1.0, 0.75, 0.3), emis=1.0))

def room(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(14, 0.1, 10)), WOOD, spec=0.3))
    I.append(it(r, 'box', M(T(0, 3, -3.1), S(14, 6, 0.1)), (0.45, 0.22, 0.2)))
    for k in range(7):   # wallpaper stripes
        I.append(it(r, 'box', M(T(-4.5 + 1.5*k, 3, -3.04), S(0.25, 6, 0.02)), (0.55, 0.3, 0.26)))
    I.append(it(r, 'box', M(T(-3.6, 3, 0), S(0.1, 6, 10)), (0.4, 0.2, 0.18)))
    glow = 0.6 + 0.4*math.sin(t*6) if bn in ('hook', 'end', 'verdict') else 0.0
    tree(r, I, 0.0, -1.2, t, LEADC, shine=0.8, glow=glow, sway=1.3 if bn in ('hook', 'bro', 'end') else 0.8)
    # presents
    for k, (x, z, c) in enumerate(((-1.4, -0.4, RED), (1.3, -0.3, (0.2, 0.4, 0.85)), (0.9, 0.3, (0.9, 0.75, 0.2)))):
        I.append(it(r, 'box', M(T(x, 0.22, z), S(0.5, 0.44, 0.5)), c))
        I.append(it(r, 'box', M(T(x, 0.22, z), S(0.52, 0.46, 0.08)), CREAM))
    # kid reaching for a strand
    kid_reach = None; mouth = False; jaw = 0.0
    if bn in ('hook', 'end', 'wait', 'verdict'):
        kid_reach = (-0.55 + 0.08*math.sin(t*5), 1.0, -0.45)
    if bn == 'wait' and t > T_GRAB: mouth = True; kid_reach = None
    if bn == 'right': jaw = 1.0
    if bn == 'right' or (bn == 'wait' and t > T_SOME): jaw = 1.0
    person(r, I, M(T(-0.9, 0, 0.35), R((0, 1, 0), 0.5), S(0.62)), t, coat=(0.9, 0.3, 0.25), kid=True, reach=kid_reach, mouth=mouth, jaw=jaw)
    if mouth:   # a lead strand in the kid's hand
        hd = wp(M(T(-0.9, 0, 0.35), R((0, 1, 0), 0.5), S(0.62)), (0.0, 1.55, 0.26))
        I.append(it(r, 'box', M(T(*hd), R((0, 0, 1), 0.3*math.sin(t*9)), T(0, -0.15, 0), S(0.02, 0.3, 0.02)), LEADC, spec=1.0))
    # grandma throwing tinsel
    arms = 1.0 if bn in ('bro', 'upgrade') else 0.0
    gj = 0.0
    if bn == 'bro' and t > T_METAL: gj = 1.0
    person(r, I, M(T(1.5, 0, 0.6), R((0, 1, 0), -0.7)), t, coat=(0.45, 0.3, 0.6), hair=(0.82, 0.82, 0.85), arms=arms, bun=True, jaw=gj,
           lean=0.25*abs(math.sin(t*9)) if bn == 'bro' and t > T_METAL else 0.0)

def old(r, I, t, bn):
    X = XO
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.12), spec=0.2))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.1)), (0.35, 0.28, 0.2)))
    for k in range(6):   # timber beams
        I.append(it(r, 'box', M(T(X - 5 + 2*k, 3, -3.0), S(0.25, 6, 0.1)), DKWOOD))
    I.append(it(r, 'box', M(T(X, 2.6, -3.0), S(14, 0.25, 0.12)), DKWOOD))
    col = SILVER; shine = 1.0; flames = 0.0
    if bn == 'tarnish':
        u = ss(T_DARK - 0.2, T_DARK + 0.7, t); col = mix(SILVER, TARN, u); shine = 1.0 - 0.8*u
    if bn in ('alu', 'notclose'):
        col = ALU
        if bn == 'alu' and t < T_ALU - 0.06: col = TARN; shine = 0.2
    tree(r, I, X, -1.2, t, col, shine=shine, candles=True)
    # a silver ingot / coins on the table for "real silver"
    I.append(it(r, 'box', M(T(X + 1.8, 0.45, -0.2), S(1.0, 0.9, 0.7)), DKWOOD))
    if bn in ('silver', 'tarnish'):
        u = eob(ss(T_SILV - 0.1, T_SILV + 0.3, t)) if bn == 'silver' else 1.0
        c = col if bn == 'tarnish' else SILVER
        I.append(it(r, 'box', M(T(X + 1.8, 0.98, -0.2), S(0.6*u + 0.01, 0.16*u + 0.01, 0.3*u + 0.01)), c, spec=1.5, shin=90.0))
    if bn in ('alu', 'notclose'):
        # a figure panicking with a bucket after the fire starts
        panic = t > T_BURN
        person(r, I, M(T(X + 1.6, 0, 0.6), R((0, 1, 0), -0.6)), t, coat=(0.35, 0.25, 0.2), arms=1.0 if panic else 0.0, jaw=1.0 if panic else 0.0)

def lab(r, I, t, bn):
    X = XL
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.3, 0.33), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.25, 0.26, 0.3)))
    I.append(it(r, 'box', M(T(X, 0.5, -0.6), S(3.4, 1.0, 1.4)), DKWOOD))
    # the heavy lead bar slams down
    u = ss(T_LEAD - 0.25, T_LEAD + 0.05, t)
    y = 1.0 + 0.2 + 3.5*(1 - u)
    I.append(it(r, 'box', M(T(X - 0.4, y, -0.6), S(1.4, 0.4, 0.7)), LEADC, spec=0.9, shin=60.0))
    # strands pulled out of it (cheap + shiny)
    n = int(14*ss(T_CHEAP - 0.1, T_SHINY + 0.3, t))
    for k in range(n):
        x = X + 0.5 + 0.13*k
        I.append(it(r, 'box', M(T(x, 1.65, -0.6), R((0, 0, 1), 0.12*math.sin(t*4 + k)), T(0, -0.3, 0), S(0.02, 0.6, 0.02)), LEADC, spec=1.4, shin=90.0,
                    emis=0.3 if t > T_SHINY else 0.0))
    I.append(it(r, 'box', M(T(X + 1.4, 1.7, -0.6), S(1.9, 0.05, 0.05)), (0.3, 0.3, 0.3)))
    # price tag: cheap
    if t > T_CHEAP - 0.05:
        v = eob(ss(T_CHEAP - 0.05, T_CHEAP + 0.25, t))
        I.append(it(r, 'box', M(T(X - 1.4, 1.25, -0.2), R((0, 0, 1), 0.2), S(0.5*v + 0.01, 0.3*v + 0.01, 0.03)), (0.95, 0.85, 0.3)))
    # scale tipping for "heavy"
    I.append(it(r, 'cyl', M(T(X + 2.2, 1.2, -1.0), S(0.06, 0.4, 0.06)), (0.6, 0.6, 0.65)))
    tip = 0.35*ss(T_HEAVY - 0.05, T_HEAVY + 0.25, t)
    Pm = M(T(X + 2.2, 1.42, -1.0), R((0, 0, 1), tip))
    I.append(it(r, 'box', M(Pm, S(1.2, 0.04, 0.08)), (0.6, 0.6, 0.65), spec=0.8))
    I.append(it(r, 'box', M(Pm, T(-0.5, 0.12, 0), S(0.3, 0.2, 0.3)), LEADC))

def shop(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.45, 0.35, 0.25), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.5, 0.4, 0.3)))
    plastic = bn == 'stop' and t > wt(11, 'now') - 0.06
    tip = ss(T_STOP - 0.1, T_STOP + 0.35, t) if bn == 'stop' and not plastic else 0.0
    for row in range(3):
        y = 0.9 + 0.85*row
        I.append(it(r, 'box', M(T(X, y - 0.05, -2.6), S(4.4, 0.06, 0.6)), DKWOOD))
        for k in range(8):
            x = X - 1.9 + 0.54*k
            m = M(T(x, y, -2.6), R((1, 0, 0), -1.3*tip*((k + row) % 2)), T(0, 0.25, 0))
            I.append(it(r, 'box', M(m, S(0.42, 0.5, 0.12)), CREAM))
            c = PLAST[(k + row) % 5] if plastic else LEADC
            for j in range(5):
                I.append(it(r, 'box', M(m, T(-0.14 + 0.07*j, 0.0, 0.07), S(0.02, 0.36, 0.01)), c, spec=1.2, shin=80.0))
    # calendar 1972 on the wall
    I.append(it(r, 'box', M(T(X + 2.9, 3.3, -2.85), S(1.1, 1.3, 0.04)), CREAM))
    I.append(it(r, 'box', M(T(X + 2.9, 3.8, -2.82), S(1.1, 0.3, 0.03)), RED))
    if bn == 'stop' and not plastic and tip > 0.01:
        for a in (0.785, -0.785):
            I.append(it(r, 'box', M(T(X, 1.8, -2.1), R((0, 0, 1), a), S(4.6*eob(tip) + 0.01, 0.3, 0.05)), (0.95, 0.1, 0.1), emis=0.5))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'old': old(r, I, t, bn)
    elif l == 'lab': lab(r, I, t, bn)
    elif l == 'shop': shop(r, I, t, bn)
    else: room(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l == 'old' and bn in ('alu', 'notclose') and t > T_BURN - 0.05:
        g_ = cl((t - T_BURN)/1.2) + (1.0 if bn == 'notclose' else 0.0)
        cnt = int(60 + 90*min(1, g_))
        for j in range(cnt):
            sd = RNG[j]; u = (t*1.3 + sd[0]) % 1.0
            a_ = sd[1]*2*math.pi; y0 = 0.5 + sd[2]*2.6*min(1, 0.4 + g_)
            rr = 1.25*(1 - (y0 - 0.2)/3.2)*(0.6 + 0.5*sd[3])
            p = (XO + rr*math.cos(a_) + 0.2*(sd[4] - 0.5), y0 + u*1.2, -1.2 + rr*math.sin(a_))
            out.append([*p, 0.06 + 0.12*(1 - u), 1.0, 0.35 + 0.5*(1 - u), 0.08])
        for j in range(40):   # smoke
            sd = RNG[500 + j]; u = (t*0.6 + sd[0]) % 1.0
            out.append([XO + (sd[1] - 0.5)*1.5, 2.5 + u*2.5, -1.2 + (sd[2] - 0.5)*1.2, 0.15 + 0.3*u, 0.25, 0.23, 0.22])
    if l == 'room' and bn in ('hook', 'end', 'verdict'):
        for j in range(30):   # sparkle glints
            sd = RNG[900 + j]; ph = (t*2 + sd[0]) % 1.0
            if ph < 0.3:
                a_ = TP[j*3][0]; y = TP[j*3][1]; rr = TP[j*3][2] + 0.03
                out.append([rr*math.cos(a_), y - 0.2, -1.2 + rr*math.sin(a_), 0.03*(1 - ph/0.3) + 0.005, 1.0, 1.0, 1.0])
    if l == 'lab' and abs(t - T_LEAD - 0.1) < 0.5:   # dust puff when the bar lands
        d = t - T_LEAD
        if d > 0:
            for j in range(40):
                sd = RNG[1500 + j]
                p = (XL - 0.4 + (sd[0] - 0.5)*2.2*d*3, 1.0 + sd[1]*0.6*d*3, -0.6 + (sd[2] - 0.5)*1.2*d*3)
                out.append([*p, 0.05 + 0.1*d, 0.7, 0.7, 0.72])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(tree=np.array([0.4, 2.2, -0.6]), kid=np.array([-0.9, 1.1, 0.35]), oldtree=np.array([XO + 0.5, 2.2, -0.6]),
                bar=np.array([XL - 0.4, 1.4, -0.6]), shelf=np.array([XS, 2.0, -2.5]))

IMPACTS = sorted([(0.2, 1.0), (T_LEAD0, 0.9), (T_UPG, 0.6), (T_REAL, 0.7), (T_DARK, 0.8), (T_BURN, 1.0), (T_NOT, 0.9),
                  (T_LEAD, 1.0), (T_HEAVY, 0.7), (T_METAL, 0.8), (T_GRAB, 0.7), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_1972, 0.8),
                  (T_STOP, 0.9), (T_PLAST, 0.7)])
GLITCH = [T_UPG, T_BURN, T_WAIT, T_STOP]

H0 = ((-0.3, 1.5, 2.6), (-0.3, 1.5, -0.9), 52)   # hook framing (end shot copies it for the loop)
C = {
 'hook': [((-0.4, 1.4, 2.9), (-0.4, 1.5, -0.9), 54), H0],
 'hook2': [((0.2, 2.1, 1.0), (0.1, 2.0, -1.2), 46), ((0.15, 2.2, 0.8), (0.1, 2.1, -1.2), 42)],
 'upgrade': [((1.8, 1.9, 3.4), (0.5, 1.6, -0.6), 54), ((1.6, 1.8, 3.0), (0.6, 1.6, -0.6), 50)],
 'silver': [((XO + 0.6, 2.0, 4.8), (XO, 1.8, -1.2), 56), ((XO + 0.5, 1.9, 4.2), (XO + 0.1, 1.8, -1.2), 52)],
 'silver2': [((XO + 2.0, 1.5, 1.4), (XO + 1.8, 1.0, -0.2), 46), ((XO + 1.9, 1.4, 1.2), (XO + 1.8, 1.0, -0.2), 42)],
 'tarnish': [((XO - 0.3, 2.3, 2.2), (XO, 2.0, -1.2), 50), ((XO - 0.2, 2.2, 1.9), (XO, 2.0, -1.2), 46)],
 'tarnish2': [((XO + 0.4, 1.4, 1.2), (XO + 0.2, 1.5, -1.0), 46), ((XO + 0.35, 1.45, 1.0), (XO + 0.2, 1.5, -1.0), 42)],
 'alu': [((XO + 1.2, 2.4, 4.4), (XO, 1.8, -1.2), 54), ((XO + 1.0, 2.3, 4.0), (XO, 1.8, -1.2), 52)],
 'alu2': [((XO - 0.8, 1.8, 2.4), (XO, 1.8, -1.2), 50), ((XO - 0.7, 1.8, 2.1), (XO, 1.9, -1.2), 46)],
 'alu3': [((XO + 0.3, 2.0, 3.6), (XO, 2.0, -1.2), 56), ((XO + 0.2, 2.2, 3.0), (XO, 2.2, -1.2), 54)],
 'notclose': [((XO + 2.8, 1.6, 4.0), (XO + 0.6, 1.8, -0.8), 56), ((XO + 2.6, 1.6, 3.6), (XO + 0.6, 1.8, -0.8), 54)],
 'notclose2': [((XO - 1.2, 3.4, 3.4), (XO, 2.0, -1.2), 54), ((XO - 1.0, 3.2, 3.0), (XO, 2.0, -1.2), 50)],
 'lead': [((XL - 0.4, 2.6, 4.0), (XL - 0.2, 1.6, -0.6), 54), ((XL - 0.4, 2.4, 3.6), (XL - 0.2, 1.4, -0.6), 52)],
 'lead2': [((XL - 0.9, 2.2, 3.0), (XL - 0.4, 1.2, -0.6), 50), ((XL - 0.8, 2.0, 2.6), (XL - 0.4, 1.2, -0.6), 46)],
 'lead3': [((XL + 1.5, 1.9, 2.4), (XL + 1.4, 1.4, -0.7), 50), ((XL + 1.4, 1.8, 2.1), (XL + 1.4, 1.4, -0.7), 46)],
 'bro': [((2.6, 2.0, 3.6), (0.6, 1.4, -0.4), 54), ((2.4, 1.9, 3.2), (0.7, 1.4, -0.4), 50)],
 'bro2': [((1.0, 1.8, 2.2), (1.5, 1.6, 0.6), 44), ((1.05, 1.75, 2.0), (1.5, 1.6, 0.6), 40)],
 'wait': [((-0.6, 1.4, 3.0), (-0.5, 1.2, -0.3), 52), ((-0.6, 1.3, 2.6), (-0.6, 1.1, -0.3), 48)],
 'wait2': [((-1.6, 1.0, 1.6), (-0.8, 0.9, 0.3), 48), ((-1.55, 1.0, 1.45), (-0.8, 0.9, 0.3), 44)],
 'wait3': [((0.2, 1.6, 2.6), (-0.6, 1.0, 0.0), 52), ((0.1, 1.5, 2.3), (-0.6, 1.0, 0.0), 48)],
 'right': [((-0.6, 1.0, 1.35), (-0.85, 0.98, 0.35), 40), ((-0.62, 1.0, 1.25), (-0.85, 0.98, 0.35), 36)],
 'nope': [((XS, 2.2, 3.8), (XS, 1.7, -2.6), 56), ((XS, 2.1, 3.4), (XS, 1.7, -2.6), 54)],
 'nope2': [((XS + 1.4, 1.9, 1.4), (XS + 0.4, 1.6, -2.6), 48), ((XS + 1.3, 1.9, 1.2), (XS + 0.4, 1.6, -2.6), 44)],
 'stop': [((XS - 0.4, 2.0, 3.4), (XS, 1.7, -2.6), 54), ((XS - 0.3, 2.0, 3.0), (XS, 1.7, -2.6), 52)],
 'wait4': [((-1.4, 1.5, 2.4), (-0.7, 1.0, 0.2), 50), ((-1.3, 1.45, 2.1), (-0.7, 1.0, 0.2), 46)],
 'nope3': [((XS - 1.5, 1.8, 2.0), (XS - 0.6, 1.6, -2.6), 50), ((XS - 1.4, 1.8, 1.8), (XS - 0.6, 1.6, -2.6), 46)],
 'stop3': [((XS + 0.3, 2.3, 4.0), (XS, 1.6, -2.6), 56), ((XS + 0.2, 2.2, 3.6), (XS, 1.6, -2.6), 54)],
 'stop2': [((XS + 0.6, 1.8, 1.6), (XS + 0.2, 1.8, -2.6), 48), ((XS + 0.5, 1.8, 1.4), (XS + 0.2, 1.8, -2.6), 44)],
 'verdict': [((0.6, 1.9, 4.4), (0.0, 1.6, -0.8), 56), ((0.5, 1.9, 4.0), (0.0, 1.6, -0.8), 54)],
 'verdict2': [((-0.6, 1.9, 4.0), (0.0, 1.6, -0.8), 54), ((-0.5, 1.8, 3.6), (0.0, 1.6, -0.8), 52)],
 'end': [((-0.6, 1.6, 3.4), (-0.4, 1.5, -0.9), 54), ((-0.5, 1.45, 3.0), (-0.4, 1.5, -0.9), 54)],
 'end2': [((-0.45, 1.42, 3.0), (-0.4, 1.5, -0.9), 54), ((-0.4, 1.4, 2.9), (-0.4, 1.5, -0.9), 54)],
}
SHADOW = {n: ((0, 1.2, 0), 5.0) for n in NAMES}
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
