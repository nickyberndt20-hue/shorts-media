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

SENT_NAMES = ['hook', 'summer', 'night', 'pool', 'wall', 'notclose', 'cones', 'mortar', 'wait', 'right', 'kind', 'bro', 'pit', 'today']
EXTRA = [('hook2', wt(0, 'ice') - 0.06), ('summer2', wt(1, 'all') - 0.06), ('night2', wt(2, 'just') - 0.06),
         ('pool2', wt(3, 'shallow') - 0.06), ('wall2', wt(4, 'sun') - 0.06), ('notclose2', wt(5, 'not') - 0.06),
         ('cones2', wt(6, 'so') - 0.06), ('cones3', wt(6, 'mud') - 0.06), ('mortar2', wt(7, 'egg') - 0.06),
         ('wait2', wt(8, 'goat') - 0.06), ('kind2', wt(10, 'thick') - 0.06), ('bro2', wt(11, 'fridge') - 0.06),
         ('pit2', wt(12, 'ice') - 0.06), ('today2', wt(13, 'call') - 0.06)]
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

T_ICE = wt(0, 'ice'); T_DESERT = wt(0, 'desert'); T_FROZEN = wt(1, 'frozen'); T_SUMMER = wt(1, 'summer'); T_FRIDGES = wt(2, 'fridges')
T_COLD = wt(2, 'cold'); T_FROZE = wt(3, 'froze'); T_POOLS = wt(3, 'pools'); T_WALL = wt(4, 'wall'); T_SUN = wt(4, 'sun')
T_NOT = wt(5, 'not'); T_MELT = wt(6, 'melt'); T_CONES = wt(6, 'cones'); T_MUD = wt(7, 'mud'); T_LIME = wt(7, 'lime')
T_EGG = wt(7, 'egg'); T_GOAT = wt(7, 'goat'); T_WAIT = wt(8, 'wait'); T_GOAT2 = wt(8, 'goat'); T_RIGHT = wt(9, 'right')
T_KIND = wt(10, 'kind'); T_THICK = wt(10, 'thick'); T_WATER = wt(10, 'waterproof'); T_BRO = wt(11, 'bro'); T_FRIDGE = wt(11, 'fridge')
T_PIT = wt(12, 'pit'); T_DEEP = wt(12, 'deep'); T_TODAY = wt(13, 'today'); T_YAKH = wt(13, 'yakhchal')
T_BALL = T_KIND

XN, XM, XP, XK = 40.0, 80.0, -40.0, -80.0
SANDBG = (0.95, 0.78, 0.55); NIGHTBG = (0.04, 0.06, 0.16); WORKBG = (0.9, 0.74, 0.52); PITBG = (0.85, 0.7, 0.5); KITBG = (0.75, 0.8, 0.85)
SAND = (0.86, 0.68, 0.45); MUD = (0.72, 0.52, 0.34); DKMUD = (0.55, 0.38, 0.24); SKIN = (0.78, 0.58, 0.42)
WHITE = (0.95, 0.95, 0.96); ICE = (0.8, 0.93, 1.0); WATER = (0.2, 0.45, 0.7); CLOTH = (0.85, 0.82, 0.72); BLUE = (0.25, 0.35, 0.6)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('night', 'pool'): return 'night'
    if b in ('mortar', 'wait', 'right', 'bro'): return 'work'
    if b in ('pit', 'kind'): return 'pit'
    if b == 'today': return 'kitchen'
    return 'desert'
def BG_FOR(t): return {'desert': SANDBG, 'night': NIGHTBG, 'work': WORKBG, 'pit': PITBG, 'kitchen': KITBG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    c = {'desert': 0.0, 'night': XN, 'work': XM, 'pit': XP, 'kitchen': XK}[l]
    return ((c, 1.2, 0), 9.0 if l in ('desert', 'night') else 5.0)
FOG = (60.0, 260.0)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(14, 22))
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
def wp(Mx, p): v = Mx @ np.array([*p, 1.0], 'f4'); return v[:3]

def person(r, I, Pm, t, coat=CLOTH, arms=0.0, jaw=0.0, lift=False, lean=0.0, hold=None, modern=False):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.6, 0.55, 0.45)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.0, 0), S(0.28, 0.5, 0.18)), coat, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.15)), SKIN))
    if modern:
        I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(0.16, 0.12, 0.16)), (0.15, 0.1, 0.08)))
    else:
        I.append(it(r, 'sph', M(Pm, T(0, 1.74, -0.01), S(0.17, 0.1, 0.17)), WHITE))     # head cloth against the sun
        I.append(it(r, 'sph', M(Pm, T(0, 1.52, 0.1), S(0.1, 0.08, 0.06)), (0.2, 0.15, 0.12)))
    if jaw > 0.3:
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, 0.15), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex, 1.67, 0.15), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        if lift:
            hd = wp(Pm, (sx*0.3, 1.95, 0.2))
        else:
            up = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*up, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))
    if lift:
        I.append(it(r, 'box', M(Pm, T(0, 2.15, 0.2), S(0.8, 0.4, 0.5)), ICE, spec=1.0, shin=80.0, alpha=0.85, order=2))

def cone(r, I, X, Z, s=1.0, alpha=1.0, steps=9):
    """stepped mud cone (like the yakhchal at Meybod)"""
    for k in range(steps):
        rad = (3.0 - 3.0*k/steps)*s + 0.1; h = 0.75*s
        kw = dict(alpha=alpha, order=1) if alpha < 1 else {}
        I.append(it(r, 'cyl', M(T(X, (k + 0.5)*h, Z), S(rad, h, rad)), MUD if k % 2 == 0 else DKMUD, **kw))
    I.append(it(r, 'cyl', M(T(X, steps*0.75*s + 0.2*s, Z), S(0.25*s, 0.4*s, 0.25*s)), DKMUD, **({'alpha': alpha, 'order': 1} if alpha < 1 else {})))
    I.append(it(r, 'box', M(T(X, 0.6*s, Z + 3.0*s), S(0.7*s, 1.2*s, 0.3*s)), (0.25, 0.15, 0.1)))   # door

def ground(r, I, X, col=SAND, w=60, d=40):
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(w, 0.1, d)), col, mat=5))
def dunes(r, I, X, col=SAND):
    for k in range(7):
        I.append(it(r, 'sph', M(T(X - 18 + 6*k, -0.5, -16 - 3*(k % 2)), S(5, 2.2, 3)), col))

def pool(r, I, X, Z, frz):
    I.append(it(r, 'box', M(T(X, 0.05, Z), S(6.0, 0.12, 1.4)), DKMUD))
    I.append(it(r, 'box', M(T(X, 0.1, Z), S(5.8, 0.1, 1.2)), mix(WATER, ICE, frz), spec=0.9, shin=90.0))
def shade_wall(r, I, X, Z, h=1.0):
    I.append(it(r, 'box', M(T(X, 2.5*h, Z), S(7.0, 5.0*h, 0.6)), MUD))
    for k in range(8):
        I.append(it(r, 'box', M(T(X - 3.0 + 0.85*k, 5.0*h + 0.15, Z), S(0.4, 0.3, 0.6)), DKMUD))

def desert(r, I, t, bn):
    ground(r, I, 0.0); dunes(r, I, 0.0)
    cone(r, I, -1.5, -6.5)
    shade_wall(r, I, 3.0, -4.0)
    frz = 1.0
    if bn == 'notclose': frz = 1 - ss(T_NOT - 0.2, en(5), t)
    if bn == 'cones': frz = 0.0
    pool(r, I, 3.0, -2.8, frz)
    # sun
    pul = 1.0 + 0.06*math.sin(t*6)
    I.append(it(r, 'sph', M(T(-7.0, 9.5, -14), S(1.6*pul)), (1.0, 0.85, 0.3), emis=1.0, noshadow=True))
    # worker lifting a big ice block (hook / summer / end)
    if bn in ('hook', 'summer'):
        bob = 0.08*math.sin(t*8)
        person(r, I, M(T(0.6, bob*0.5, 0.6), R((0, 1, 0), -0.4)), t, lift=True, lean=0.05*math.sin(t*8))
        for k in range(4):
            I.append(it(r, 'box', M(T(-0.6 + 0.5*k, 0.22 + 0.44*(k % 2), 1.3 - 0.1*k), R((0, 1, 0), 0.3*k), S(0.7, 0.4, 0.5)), ICE,
                        spec=1.0, shin=80.0, alpha=0.88, order=2))
    if bn == 'notclose':   # the pool melts back to water under the sun
        pass
    if bn == 'cones':
        u = eob(ss(T_CONES - 0.2, T_CONES + 0.4, t))
        if u > 0.01: cone(r, I, 1.2, -1.5, s=0.55*u)

def night(r, I, t, bn):
    X = XN
    ground(r, I, X, col=(0.4, 0.36, 0.42)); dunes(r, I, X, col=(0.3, 0.28, 0.36))
    frz = ss(T_FROZE - 0.2, T_POOLS + 0.8, t) if bn == 'pool' else 0.0
    pool(r, I, X, 0.0, frz)
    I.append(it(r, 'sph', M(T(X - 3.5, 8.0, -15), S(0.9)), (0.95, 0.95, 0.85), emis=1.0, noshadow=True))   # moon
    person(r, I, M(T(X - 1.6, 0, 1.3), R((0, 1, 0), 0.6)), t, coat=(0.5, 0.45, 0.4), arms=0.3)

def goat(r, I, Pm, t, shock=0.0):
    I.append(it(r, 'sph', M(Pm, T(0, 0.75, 0), S(0.55, 0.3, 0.28)), (0.9, 0.88, 0.82)))
    for sx in (-1, 1):
        for sz in (-1, 1):
            I.append(it(r, 'cyl', M(Pm, T(sx*0.35, 0.25, sz*0.15), S(0.05, 0.5, 0.05)), (0.5, 0.45, 0.4)))
    hp = M(Pm, T(0.55, 1.05 + 0.06*shock, 0), R((0, 0, 1), 0.3 + 0.2*shock))
    I.append(it(r, 'sph', M(hp, S(0.22, 0.15, 0.14)), (0.9, 0.88, 0.82)))
    I.append(it(r, 'sph', M(hp, T(0.05, -0.15, 0), S(0.05, 0.1, 0.05)), (0.85, 0.83, 0.77)))   # beard
    for sz in (-1, 1):
        I.append(it(r, 'cyl', M(hp, T(-0.05, 0.15, sz*0.06), R((0, 0, 1), 0.7), S(0.03, 0.25, 0.03)), (0.45, 0.4, 0.3)))
        I.append(it(r, 'sph', M(hp, T(0.1, 0.05, sz*0.12), S(0.03 + 0.03*shock)), (0.05, 0.05, 0.05)))
def work(r, I, t, bn):
    X = XM
    ground(r, I, X, col=SAND); dunes(r, I, X)
    cone(r, I, X - 2.0, -7.5, s=0.9)
    # big mixing trough
    I.append(it(r, 'cyl', M(T(X, 0.35, -0.6), S(1.3, 0.7, 1.0)), DKMUD))
    fill = 0.4 + 0.25*ss(T_MUD, T_GOAT + 0.5, t)
    I.append(it(r, 'cyl', M(T(X, 0.35 + fill*0.5, -0.6), S(1.2, 0.05, 0.9)), (0.62, 0.47, 0.32)))
    swirl = t*3
    for k in range(5):
        a = swirl + k*1.26
        I.append(it(r, 'sph', M(T(X + 0.7*math.cos(a), 0.62 + fill*0.5, -0.6 + 0.5*math.sin(a)), S(0.12, 0.05, 0.12)), (0.95, 0.95, 0.9) if k % 2 else (0.5, 0.36, 0.22)))
    # eggs bounce in
    if bn == 'mortar':
        for k in range(3):
            u = cl((t - T_EGG - 0.1*k)/0.5)
            if 0 < u < 1:
                p = lerp((X + 1.8 - 0.3*k, 2.2, 0.2), (X, 0.8, -0.6), u) + np.array([0, 0.9*math.sin(math.pi*u), 0])
                I.append(it(r, 'sph', M(T(*p), S(0.09, 0.12, 0.09)), WHITE))
    shock = 1.0 if bn in ('wait', 'right') else 0.0
    goat(r, I, M(T(X + 1.8, 0, 0.6), R((0, 1, 0), -0.8)), t, shock=shock)
    jaw = 1.0 if bn == 'right' else 0.0
    person(r, I, M(T(X - 1.5, 0, 0.5), R((0, 1, 0), 0.7)), t, coat=CLOTH, jaw=jaw, arms=0.7 if bn == 'bro' else 0.0)
    if bn == 'bro':   # mini mud fridge with a door that opens
        u = ease(ss(T_FRIDGE - 0.2, T_FRIDGE + 0.4, t))
        for (px, py, pz, sx_, sy_, sz_) in ((0, 0.9, -0.33, 0.9, 1.8, 0.06), (-0.42, 0.9, 0, 0.08, 1.8, 0.7), (0.42, 0.9, 0, 0.08, 1.8, 0.7),
                                            (0, 1.78, 0, 0.9, 0.08, 0.7), (0, 0.04, 0, 0.9, 0.08, 0.7)):
            I.append(it(r, 'box', M(T(X + 0.2 + px, py, 1.4 + pz), S(sx_, sy_, sz_)), MUD))
        I.append(it(r, 'box', M(T(X - 0.25, 0.9, 1.76), R((0, 1, 0), -1.9*u), T(0.45, 0, 0), S(0.9, 1.75, 0.06)), DKMUD))
        for k in range(3):
            I.append(it(r, 'box', M(T(X + 0.2, 0.4 + 0.5*k, 1.45), S(0.55, 0.3, 0.4)), ICE, spec=1.0, alpha=0.9, order=2))

def pitscene(r, I, t, bn):
    X = XP
    # cross-section: earth block cut open at z=0
    for (x0, x1, y0, y1) in ((-9, -1.6, -4, 0), (1.6, 9, -4, 0), (-1.6, 1.6, -4, -2.6)):
        I.append(it(r, 'box', M(T(X + (x0 + x1)/2, (y0 + y1)/2, -3), S(x1 - x0, y1 - y0, 6)), (0.6, 0.45, 0.3)))
    I.append(it(r, 'box', M(T(X, -1.3, -5.9), S(3.2, 2.6, 0.2)), (0.45, 0.33, 0.22)))   # pit back wall
    I.append(it(r, 'box', M(T(X, -0.05, -9), S(30, 0.1, 6)), SAND, mat=5))
    dunes(r, I, X)
    fill = ss(st(12), T_PIT + 0.4, t) if bn == 'pit' else (1.0 if bn == 'pit' else 0.6)
    n = int(14*fill)
    for k in range(n):
        x = -1.1 + 0.75*(k % 4); y = -2.35 + 0.45*(k // 4); z = -1.0 - 0.6*((k*7) % 3)
        I.append(it(r, 'box', M(T(X + x, y, z), R((0, 1, 0), 0.2*((k*3) % 5)), S(0.65, 0.4, 0.5)), ICE, spec=1.0, shin=80.0))
    # cone above, sliced: only the back half drawn translucent
    cone(r, I, X, -3.0, s=0.75, alpha=0.55)
    if bn == 'kind':   # thick wall slab + heat arrows bouncing off
        th = eob(ss(T_THICK - 0.2, T_THICK + 0.3, t))
        I.append(it(r, 'box', M(T(X + 2.3, 1.5, -1.0), S(1.3*th + 0.01, 3.0, 1.6)), MUD))
    I.append(it(r, 'sph', M(T(X + 5.0, 6.5, -12), S(1.2)), (1.0, 0.85, 0.3), emis=1.0, noshadow=True))

def kitchen(r, I, t, bn):
    X = XK
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.85, 0.85, 0.82), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -2.2), S(14, 6, 0.2)), (0.7, 0.78, 0.82)))
    I.append(it(r, 'box', M(T(X + 1.5, 0.45, -1.6), S(2.0, 0.9, 1.0)), (0.55, 0.4, 0.3)))
    # modern fridge
    u = ease(ss(T_TODAY + 0.1, T_YAKH, t))
    for (px, py, pz, sx_, sy_, sz_) in ((0, 1.1, -0.42, 1.2, 2.2, 0.06), (-0.58, 1.1, 0, 0.06, 2.2, 0.9), (0.58, 1.1, 0, 0.06, 2.2, 0.9),
                                        (0, 2.18, 0, 1.2, 0.06, 0.9), (0, 0.03, 0, 1.2, 0.06, 0.9)):
        I.append(it(r, 'box', M(T(X - 0.6 + px, py, -1.4 + pz), S(sx_, sy_, sz_)), (0.92, 0.93, 0.95), spec=0.8))
    I.append(it(r, 'box', M(T(X - 0.6, 1.1, -1.8), S(1.1, 2.1, 0.02)), (0.75, 0.88, 1.0), emis=0.6*u))
    I.append(it(r, 'box', M(T(X - 1.2, 1.1, -0.92), R((0, 1, 0), -1.9*u), T(0.6, 0, 0.03), S(1.18, 2.1, 0.08)), (0.95, 0.96, 0.97), spec=0.8))
    for k in range(3):
        I.append(it(r, 'box', M(T(X - 0.6, 0.45 + 0.6*k, -1.4), S(0.95, 0.04, 0.7)), (0.8, 0.9, 1.0), emis=0.4*u))
    I.append(it(r, 'box', M(T(X - 0.6, 0.62, -1.35), S(0.55, 0.3, 0.4)), ICE, spec=1.0, alpha=0.9, order=2))
    person(r, I, M(T(X + 0.6, 0, 0.6), R((0, 1, 0), -0.7)), t, coat=(0.3, 0.45, 0.65), jaw=0.6 if t > T_YAKH else 0.0, modern=True)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'night': night(r, I, t, bn)
    elif l == 'work': work(r, I, t, bn)
    elif l == 'pit': pitscene(r, I, t, bn)
    elif l == 'kitchen': kitchen(r, I, t, bn)
    else: desert(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    def mist(src, cnt, seed, spread=0.8, rate=0.5):
        for j in range(cnt):
            sd = RNG[seed + j]; u = (t*rate + sd[0]) % 1.0
            p = np.array(src) + np.array([(sd[1] - 0.5)*spread*2, 0.7*u - 0.3*u*u, (sd[2] - 0.5)*spread])
            out.append([*p, 0.02 + 0.045*u, 0.92, 0.97, 1.0])
    def heat(x0, x1, cnt, seed, y=0.3):
        for j in range(cnt):
            sd = RNG[seed + j]; u = (t*0.7 + sd[0]) % 1.0
            p = (x0 + (x1 - x0)*sd[1], y + 3.0*u, -3 + 4*sd[2])
            out.append([*p, 0.03, 1.0, 0.6 + 0.2*sd[3], 0.2])
    if l == 'desert':
        if bn in ('hook', 'summer'):
            mist((0.6, 2.2, 0.8), 40, 0, 0.5); mist((0.2, 0.6, 1.3), 40, 100, 1.2)
        heat(-4, 6, 50, 300)
    if l == 'night':
        for j in range(120):   # stars
            sd = RNG[600 + j]
            tw = 0.6 + 0.4*math.sin(t*5 + sd[3]*20)
            out.append([XN - 25 + 50*sd[0], 4 + 14*sd[1], -20 - 3*sd[2], 0.06, tw, tw, tw*0.9])
        if bn == 'pool' and t > T_FROZE:
            mist((XN, 0.25, 0.0), 40, 800, 2.6, 0.4)
    if l == 'pit':
        mist((XP, -1.6, -1.5), 50, 1000, 1.3, 0.3)
        if bn == 'kind':
            for j in range(30):   # sun heat flying in and bouncing back off the thick wall
                sd = RNG[1200 + j]; u = (t*0.9 + sd[0]) % 1.0
                xw = XP + 3.0
                x = xw + 3.5*(1 - 2*u) if u < 0.5 else xw + 3.5*(2*u - 1)
                y = 0.6 + 2.0*sd[1]; z = -1.0 + (sd[2] - 0.5)
                out.append([x if x > xw else xw, y + (0.6 if u > 0.5 else 0), z, 0.07, 1.0, 0.45, 0.1])
    if l == 'kitchen' and t > T_TODAY + 0.3:
        mist((XK - 0.6, 0.9, -0.7), 40, 1500, 0.6, 0.6)
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(pool=np.array([XN + 1.0, 0.2, 0.0]), wall=np.array([3.0, 4.0, -3.7]), pit=np.array([XP + 0.6, -1.6, -1.0]),
                goat=np.array([XM + 1.8, 1.1, 0.6]), cone=np.array([-1.5, 4.0, -6.5]))

IMPACTS = sorted([(0.2, 1.0), (T_ICE, 0.9), (T_FROZEN, 0.8), (T_FRIDGES, 0.8), (T_COLD, 0.6), (T_FROZE, 0.7), (T_WALL, 0.8),
                  (T_NOT, 0.9), (T_MELT, 0.8), (T_CONES, 1.0), (T_MUD, 0.6), (T_EGG, 0.7), (T_GOAT, 0.9), (T_GOAT2, 0.6),
                  (T_RIGHT, 1.0), (T_KIND, 0.9), (T_THICK, 0.8), (T_FRIDGE, 0.8), (T_PIT, 0.9), (T_YAKH, 0.9)])
GLITCH = [T_FRIDGES, T_NOT, T_WAIT, T_YAKH]

C = {
 'hook': [((1.6, 2.0, 4.6), (0.4, 1.9, -0.5), 56), ((1.5, 1.9, 4.0), (0.4, 1.9, -0.5), 52)],
 'hook2': [((0.0, 1.2, 7.5), (0.2, 2.5, -4.0), 56), ((0.1, 1.1, 7.0), (0.2, 2.6, -4.0), 54)],
 'summer': [((2.0, 2.6, 3.0), (0.5, 2.0, 0.6), 46), ((1.8, 2.5, 2.7), (0.5, 2.0, 0.6), 42)],
 'summer2': [((1.0, 1.2, 4.5), (0.5, 5.0, -10.0), 56), ((0.9, 1.1, 4.0), (1.0, 6.0, -12.0), 54)],
 'night': [((XN + 0.2, 2.0, 7.0), (XN, 2.4, -2.0), 56), ((XN + 0.1, 2.0, 6.4), (XN, 2.6, -2.0), 54)],
 'night2': [((XN - 0.8, 2.5, 5.0), (XN - 2.5, 6.0, -12), 52), ((XN - 0.7, 2.4, 4.5), (XN - 2.8, 6.8, -12), 48)],
 'pool': [((XN + 0.6, 2.6, 3.8), (XN, 0.2, -0.3), 54), ((XN + 0.5, 2.4, 3.4), (XN, 0.2, -0.3), 52)],
 'pool2': [((XN - 2.0, 1.6, 3.4), (XN + 0.6, 0.3, -0.3), 52), ((XN - 1.8, 1.5, 3.0), (XN + 0.6, 0.3, -0.3), 48)],
 'wall': [((6.0, 2.0, 5.0), (3.0, 2.4, -4.0), 56), ((5.6, 1.9, 4.4), (3.0, 2.6, -4.0), 54)],
 'wall2': [((3.6, 0.5, -1.6), (3.6, 4.5, -6.5), 56), ((3.5, 0.5, -1.9), (3.6, 5.0, -6.5), 52)],
 'notclose': [((-2.0, 3.4, 3.0), (2.8, 0.3, -2.8), 54), ((-1.8, 3.2, 2.6), (2.8, 0.3, -2.8), 52)],
 'notclose2': [((-3.0, 1.0, 3.0), (-7.0, 9.0, -14), 54), ((-3.1, 0.9, 2.8), (-7.0, 9.5, -14), 50)],
 'cones': [((4.0, 2.2, 6.0), (2.0, 1.4, -2.0), 54), ((3.6, 2.2, 5.4), (2.0, 1.4, -2.0), 52)],
 'cones2': [((3.5, 1.8, 3.8), (1.2, 1.0, -1.5), 52), ((3.2, 1.8, 3.4), (1.2, 1.1, -1.5), 50)],
 'cones3': [((-0.5, 1.0, 6.5), (-1.5, 4.0, -6.5), 56), ((-0.6, 0.9, 5.8), (-1.5, 4.4, -6.5), 54)],
 'mortar': [((XM + 0.4, 3.6, 3.0), (XM, 0.6, -0.6), 54), ((XM + 0.35, 3.4, 2.7), (XM, 0.6, -0.6), 50)],
 'mortar2': [((XM + 3.2, 1.6, 3.2), (XM + 1.2, 1.0, 0.0), 52), ((XM + 3.0, 1.5, 2.9), (XM + 1.4, 1.0, 0.2), 48)],
 'wait': [((XM - 0.2, 2.0, 4.2), (XM - 0.6, 1.3, 0.0), 54), ((XM - 0.15, 1.9, 3.8), (XM - 0.6, 1.3, 0.0), 52)],
 'wait2': [((XM + 3.4, 1.3, 1.6), (XM + 2.2, 1.1, 0.7), 44), ((XM + 3.2, 1.25, 1.5), (XM + 2.2, 1.1, 0.7), 40)],
 'right': [((XM - 0.65, 1.6, 2.0), (XM - 1.4, 1.5, 0.4), 44), ((XM - 0.7, 1.58, 1.85), (XM - 1.4, 1.5, 0.4), 40)],
 'kind': [((XP + 0.5, 1.6, 6.5), (XP + 0.8, 0.6, -1.5), 56), ((XP + 0.6, 1.5, 6.0), (XP + 1.0, 0.7, -1.5), 54)],
 'kind2': [((XP + 4.6, 1.6, 4.0), (XP + 2.4, 1.5, -1.0), 52), ((XP + 4.3, 1.5, 3.6), (XP + 2.4, 1.5, -1.0), 48)],
 'bro': [((XM + 0.2, 2.2, 5.5), (XM - 0.2, 1.2, 0.5), 54), ((XM + 0.15, 2.0, 5.0), (XM - 0.2, 1.2, 0.5), 52)],
 'bro2': [((XM + 0.5, 1.4, 4.8), (XM + 0.2, 1.0, 1.4), 50), ((XM + 0.5, 1.35, 4.4), (XM + 0.2, 1.0, 1.4), 46)],
 'pit': [((XP + 0.2, 0.4, 6.5), (XP, -0.6, -2.0), 58), ((XP + 0.2, 0.2, 5.8), (XP, -0.8, -2.0), 56)],
 'pit2': [((XP + 0.4, -0.8, 3.4), (XP + 0.2, -1.7, -1.5), 52), ((XP + 0.35, -0.9, 3.0), (XP + 0.2, -1.8, -1.5), 48)],
 'today': [((XK + 1.5, 1.8, 4.2), (XK - 0.3, 1.2, -1.0), 54), ((XK + 1.4, 1.7, 3.8), (XK - 0.4, 1.2, -1.0), 52)],
 'today2': [((XK - 0.2, 1.4, 2.4), (XK - 0.6, 1.0, -1.3), 50), ((XK - 0.25, 1.35, 2.1), (XK - 0.6, 1.0, -1.3), 46)],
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
