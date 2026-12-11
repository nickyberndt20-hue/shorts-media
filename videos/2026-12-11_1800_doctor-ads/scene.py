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

SENT_NAMES = ['hook', 'sneaky', 'throat', 'board', 'brag', 'crowd', 'wait', 'right', 'nope', 'poll', 'studies', 'vanish', 'tv', 'end']
EXTRA = [('hook2', wt(0, 'cigarette') - 0.06), ('sneaky2', wt(1, 'sneaky') - 0.06), ('throat2', wt(2, 'sore') - 0.06),
         ('board2', wt(3, 'doctors') - 0.06), ('brag2', wt(4, 'more') - 0.06), ('crowd2', wt(5, 'asked') - 0.06),
         ('wait2', wt(6, 'fair') - 0.06), ('nope2', wt(8, 'free') - 0.06), ('poll2', wt(9, 'big') - 0.06),
         ('studies2', wt(10, 'lung') - 0.06), ('tv2', wt(12, 'banned') - 0.06), ('end2', wt(13, 'doctor') - 0.06)]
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

T_CIG = wt(0, 'cigarette'); T_SURVEY = wt(1, 'survey'); T_SNEAKY = wt(1, 'sneaky'); T_SORE = wt(2, 'sore'); T_THROAT = wt(2, 'throats')
T_COMP = wt(3, 'companies'); T_DOCS = wt(3, 'doctors'); T_BRAG = wt(4, 'bragged'); T_MORE = wt(4, 'more'); T_113 = wt(5, '113')
T_ASKED = wt(5, 'asked'); T_WAIT = wt(6, 'wait'); T_FAIR = wt(6, 'fair'); T_RIGHT = wt(7, 'right'); T_NOPE = wt(8, 'nope')
T_FREE = wt(8, 'free'); T_POLL = wt(9, 'poll'); T_BIG = wt(9, 'big'); T_1950 = wt(10, '1950'); T_LUNG = wt(10, 'lung')
T_VAN = wt(11, 'vanished'); T_TV = wt(12, 'american'); T_BAN = wt(12, 'banned'); T_TRUST = wt(13, 'trust')
T_BALL = T_NOPE

XB, XS, XL, XT = -40.0, 40.0, 80.0, -80.0
STREETBG = (0.55, 0.62, 0.7); BOARDBG = (0.1, 0.08, 0.07); HALLBG = (0.12, 0.1, 0.09); LABBG = (0.06, 0.07, 0.09); TVBG = (0.1, 0.08, 0.06)
CREAM = (0.95, 0.9, 0.78); WOOD = (0.45, 0.27, 0.13); DKWOOD = (0.28, 0.16, 0.08); SKIN = (0.9, 0.72, 0.6)
WHITE = (0.95, 0.95, 0.96); RED = (0.8, 0.12, 0.1); CARTON = (0.85, 0.78, 0.55)

def loc(t):
    b = base(shot_of(t)[1])
    if b == 'board': return 'board'
    if b in ('crowd', 'wait', 'right', 'nope', 'poll', 'sneaky'): return 'hall'
    if b == 'studies': return 'lab'
    if b == 'tv': return 'tv'
    return 'street'
def BG_FOR(t): return {'street': STREETBG, 'board': BOARDBG, 'hall': HALLBG, 'lab': LABBG, 'tv': TVBG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    c = {'street': 0.0, 'board': XB, 'hall': XS, 'lab': XL, 'tv': XT}[l]
    return ((c, 1.2, 0), 7.0 if l in ('street', 'hall') else 5.0)
FOG = (60.0, 260.0)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), doctor=False, hat=None, cig=False, carton=False, clip=False, arms=0.0, cough=0.0, jaw=0.0, glow=0.0):
    Pm = M(Pm, R((1, 0, 0), 0.2*cough*abs(math.sin(t*11))), R((1, 0, 0), -0.25*jaw))
    trous = (0.85, 0.85, 0.85) if doctor else (0.15, 0.15, 0.17)
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17) if not doctor else (0.25, 0.25, 0.3)))
    c = WHITE if doctor else coat
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.27, 0.45 if doctor else 0.38, 0.17)), c, spec=0.3))
    if doctor:
        I.append(it(r, 'box', M(Pm, T(0, 1.3, 0.16), S(0.12, 0.25, 0.02)), (0.3, 0.45, 0.7)))   # tie
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.15)), SKIN))
    if glow > 0:
        I.append(it(r, 'sph', M(Pm, T(0, 1.45, 0.06), S(0.11)), (1.0, 0.2, 0.15), alpha=0.6*glow, emis=1.0, order=3))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(0.16, 0.12, 0.16)), (0.3, 0.2, 0.12)))
    if doctor:
        I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0.13), R((1, 0, 0), 1.4), S(0.08, 0.02, 0.08)), (0.85, 0.85, 0.9), spec=1.0))  # head mirror
    if hat == 'fedora':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.75, 0), S(0.15, 0.18, 0.15)), (0.3, 0.25, 0.2)))
        I.append(it(r, 'cyl', M(Pm, T(0, 1.75, 0), S(0.27, 0.02, 0.27)), (0.3, 0.25, 0.2)))
    for sx in (-1, 1):
        if cig and sx == 1:
            hd = wp(Pm, (0.25, 1.3, 0.3))
        elif carton:
            hd = wp(Pm, (sx*0.2, 1.05, 0.35))
        elif clip and sx == 1:
            hd = wp(Pm, (0.25, 1.15, 0.3))
        elif cough > 0 and sx == -1:
            hd = wp(Pm, (-0.05, 1.5, 0.17))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), c))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))
        if cig and sx == 1:
            I.append(it(r, 'cyl', M(T(*hd), R((0, 0, 1), -1.2), S(0.018, 0.2, 0.018)), (0.97, 0.97, 0.95)))
            tip = hd + np.array([0.19, 0.07, 0])
            I.append(it(r, 'sph', M(T(*tip), S(0.025)), (1.0, 0.4, 0.1), emis=1.0, noshadow=True))
    if carton:
        I.append(it(r, 'box', M(Pm, T(0, 1.05, 0.42), S(0.5, 0.18, 0.25)), CARTON))
        I.append(it(r, 'box', M(Pm, T(0, 1.05, 0.55), S(0.3, 0.1, 0.01)), RED))
    if clip:
        I.append(it(r, 'box', M(Pm, T(0.25, 1.2, 0.36), R((1, 0, 0), -0.5), S(0.25, 0.33, 0.02)), DKWOOD))
        I.append(it(r, 'box', M(Pm, T(0.25, 1.2, 0.375), R((1, 0, 0), -0.5), S(0.21, 0.28, 0.005)), CREAM))

def billboard(r, I, t, doc=1.0):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 20)), (0.4, 0.4, 0.42), mat=5))
    for k in range(8):
        h = 4 + (k % 3)*1.5
        I.append(it(r, 'box', M(T(-14 + 4*k, h/2, -9), S(3.6, h, 3)), (0.55, 0.45, 0.4), mat=6, win=(0.12, 0.17, 2.0)))
    for x in (-1.6, 1.6):
        I.append(it(r, 'box', M(T(x, 1.2, -1.6), S(0.15, 2.4, 0.15)), (0.2, 0.2, 0.22)))
    I.append(it(r, 'box', M(T(0, 3.6, -1.6), S(4.4, 2.8, 0.12)), CREAM))
    I.append(it(r, 'box', M(T(0, 3.6, -1.52), S(4.2, 2.6, 0.02)), (0.92, 0.82, 0.62)))
    I.append(it(r, 'box', M(T(0, 4.7, -1.5), S(3.6, 0.35, 0.02)), RED))
    I.append(it(r, 'box', M(T(1.2, 3.5, -1.5), S(1.1, 0.4, 0.02)), CARTON))  # plain pack art
    # giant painted doctor on the board
    if doc > 0.01:
        person(r, I, M(T(-0.8, 2.2, -1.48), S(1.2*doc, 1.2*doc, 0.15)), t, doctor=True, cig=True)

def street(r, I, t, bn):
    doc = 1.0
    if bn == 'vanish': doc = 1.0 - ss(T_VAN - 0.15, T_VAN + 0.35, t)
    billboard(r, I, t, doc)
    if bn in ('hook', 'brag', 'end', 'vanish'):
        person(r, I, M(T(1.2, 0, 1.2), R((0, 1, 0), 2.6)), t, coat=(0.35, 0.3, 0.25), hat='fedora', cig=True,
               jaw=1.0 if bn == 'brag' and t > T_MORE else 0.0)
    if bn == 'throat':
        person(r, I, M(T(0.0, 0, 1.0), R((0, 1, 0), 0.3)), t, coat=(0.35, 0.3, 0.25), hat='fedora', cough=1.0 if t > T_SORE - 0.2 else 0.3,
               glow=ss(T_SORE - 0.1, T_SORE + 0.3, t))

def board(r, I, t):
    X = XB
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.13), spec=0.3))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.3, 0.22, 0.18)))
    I.append(it(r, 'box', M(T(X, 0.8, 0), S(3.6, 0.1, 1.4)), DKWOOD, spec=0.6))
    for x in (-1.6, 1.6):
        I.append(it(r, 'box', M(T(X + x, 0.4, 0), S(0.12, 0.8, 1.2)), DKWOOD))
    for k, (x, z, yaw) in enumerate(((-1.2, -1.0, 0.0), (0.0, -1.0, 0.0), (1.2, -1.0, 0.0), (-2.2, 0.3, 1.4))):
        person(r, I, M(T(X + x, 0, z), R((0, 1, 0), yaw)), t + k, coat=(0.15, 0.15, 0.2), cig=(k % 2 == 0), arms=0.0)
    # the doctor walks in
    u = ease(ss(T_COMP, T_DOCS + 0.3, t))
    person(r, I, M(T(X + 3.5 - 1.5*u, 0, 0.9), R((0, 1, 0), -0.9)), t, doctor=True, arms=0.6*(t > T_DOCS))
    I.append(it(r, 'box', M(T(X + 1.5, 2.8, -2.85), S(2.4, 1.5, 0.05)), CREAM))
    for k in range(4):
        h = 0.3 + 0.25*k
        I.append(it(r, 'box', M(T(X + 0.8 + 0.45*k, 2.15 + h/2, -2.8), S(0.3, h, 0.04)), (0.2, 0.6, 0.3)))

def hall(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(20, 0.1, 14)), (0.5, 0.42, 0.35), mat=1))
    I.append(it(r, 'box', M(T(X, 3.5, -4), S(20, 7, 0.2)), (0.55, 0.5, 0.45)))
    I.append(it(r, 'box', M(T(X, 5.0, -3.85), S(5, 0.7, 0.05)), (0.25, 0.3, 0.45)))   # convention banner
    # booth table with cartons
    I.append(it(r, 'box', M(T(X, 0.85, -1.2), S(3.2, 0.1, 1.0)), (0.6, 0.15, 0.15)))
    I.append(it(r, 'box', M(T(X, 0.42, -1.2), S(3.1, 0.84, 0.95)), (0.5, 0.1, 0.1)))
    n = 12 if bn != 'nope' else int(12 - 8*ss(T_FREE, en(8), t))
    for k in range(n):
        I.append(it(r, 'box', M(T(X - 1.2 + 0.55*(k % 5), 1.0 + 0.2*(k // 5), -1.25), S(0.5, 0.18, 0.25)), CARTON))
        I.append(it(r, 'box', M(T(X - 1.2 + 0.55*(k % 5), 1.0 + 0.2*(k // 5), -1.12), S(0.3, 0.1, 0.01)), RED))
    person(r, I, M(T(X - 0.3, 0, -2.0)), t, coat=(0.15, 0.15, 0.2), clip=(bn == 'poll'), arms=0.8 if bn == 'nope' else 0.0)  # company man
    if bn == 'crowd':
        cnt = int(6 + 60*ss(T_113 - 0.2, T_ASKED + 0.3, t))
        for k in range(cnt):
            row = k // 10; col = k % 10
            s_ = eob(ss(T_113 - 0.2 + k*0.012, T_113 + 0.2 + k*0.012, t))
            if s_ < 0.02: continue
            person(r, I, M(T(X - 4.5 + col + 0.5*(row % 2), 0, 0.2 + row*1.1), R((0, 1, 0), math.pi), S(0.8*s_)), t + k*0.3, doctor=True)
        return
    docs = [(-1.4, 0.6), (0.0, 0.9), (1.4, 0.6)]
    for k, (x, z) in enumerate(docs):
        carton = bn in ('nope', 'poll') and (bn == 'poll' or t > T_FREE + 0.25*k)
        jaw = 1.0 if bn == 'right' else 0.0
        person(r, I, M(T(X + x, 0, z), R((0, 1, 0), math.pi + 0.15*(1 - k))), t + k, doctor=True, carton=carton, jaw=jaw)
    if bn == 'poll':
        person(r, I, M(T(X + 2.6, 0, 1.4), R((0, 1, 0), -2.2)), t, coat=(0.15, 0.15, 0.2), clip=True)

def lab(r, I, t):
    X = XL
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.32, 0.35)))
    I.append(it(r, 'box', M(T(X, 3, -2.5), S(14, 6, 0.2)), (0.4, 0.45, 0.5)))
    I.append(it(r, 'box', M(T(X, 0.85, 0), S(3.4, 0.1, 1.4)), (0.85, 0.85, 0.88), spec=0.6))
    for x in (-1.5, 1.5):
        I.append(it(r, 'box', M(T(X + x, 0.42, 0), S(0.1, 0.84, 1.2)), (0.5, 0.5, 0.55)))
    for k in range(6):
        I.append(it(r, 'box', M(T(X - 1.2 + 0.18*k, 0.92 + 0.012*k, 0.1), R((0, 1, 0), 0.1*k), S(0.42, 0.01, 0.56)), (0.97, 0.96, 0.92)))
    # chart: smokers vs non-smokers, rising bar
    I.append(it(r, 'box', M(T(X + 0.6, 2.4, -2.35), S(2.6, 2.2, 0.05)), (0.97, 0.97, 0.97)))
    u = ss(T_1950, T_LUNG + 0.4, t)
    I.append(it(r, 'box', M(T(X + 0.0, 1.45 + 0.15, -2.3), S(0.6, 0.3, 0.05)), (0.3, 0.6, 0.35)))
    h = 0.3 + 1.4*eob(u)
    I.append(it(r, 'box', M(T(X + 1.1, 1.45 + h/2, -2.3), S(0.6, h, 0.05)), RED))
    for k in range(3):
        I.append(it(r, 'cyl', M(T(X + 1.3 + 0.2*k, 0.9, 0.3), S(0.07, 0.3, 0.07)), (0.75, 0.85, 0.95), alpha=0.6))
    person(r, I, M(T(X - 1.8, 0, 0.8), R((0, 1, 0), 0.8)), t, doctor=True, clip=True)

def tvroom(r, I, t, bn):
    X = XT
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.4, 0.3, 0.22), spec=0.2))
    I.append(it(r, 'box', M(T(X, 3, -2.5), S(14, 6, 0.2)), (0.55, 0.5, 0.35)))
    I.append(it(r, 'box', M(T(X, 0.9, 0), S(1.8, 1.4, 1.1)), WOOD, spec=0.4))   # 1960s TV set
    for x in (-0.6, 0.6):
        I.append(it(r, 'cyl', seg((X + x, 0, 0), (X + x*0.8, 0.2, 0), 0.04), DKWOOD))
    ban = ss(T_BAN - 0.05, T_BAN + 0.25, t)
    flick = 0.85 + 0.15*math.sin(t*37)
    I.append(it(r, 'box', M(T(X - 0.15, 1.0, 0.56), S(1.2, 0.95, 0.02)), mix((0.75, 0.78, 0.8), (0.05, 0.05, 0.06), ban), emis=0.6*flick*(1 - ban)))
    if ban < 0.95:   # the ad on screen: tiny doctor smoking
        person(r, I, M(T(X - 0.3, 0.55, 0.58), S(0.42, 0.42, 0.05)), t, doctor=True, cig=True)
    for k in range(2):
        I.append(it(r, 'cyl', M(T(X + 0.72, 1.3 - 0.3*k, 0.56), R((1, 0, 0), 1.5708), S(0.08, 0.04, 0.08)), (0.8, 0.7, 0.4), spec=0.8))
    I.append(it(r, 'cyl', seg((X - 0.3, 1.6, 0), (X - 0.8, 2.4, -0.2), 0.015), (0.3, 0.3, 0.3)))
    I.append(it(r, 'cyl', seg((X + 0.3, 1.6, 0), (X + 0.8, 2.4, -0.2), 0.015), (0.3, 0.3, 0.3)))
    if ban > 0.01:
        for a in (0.785, -0.785):
            I.append(it(r, 'box', M(T(X - 0.15, 1.0, 0.6), R((0, 0, 1), a), S(1.3*eob(ban) + 0.01, 0.14, 0.02)), (0.95, 0.1, 0.1), emis=0.5))
    person(r, I, M(T(X + 1.5, 0, 1.6), R((0, 1, 0), -2.4)), t, coat=(0.35, 0.3, 0.45), arms=0.6 if ban > 0.5 else 0.0)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'board': board(r, I, t)
    elif l == 'hall': hall(r, I, t, bn)
    elif l == 'lab': lab(r, I, t)
    elif l == 'tv': tvroom(r, I, t, bn)
    else: street(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    def smoke(src, cnt, seed):
        for j in range(cnt):
            sd = RNG[seed + j]; u = (t*0.35 + sd[0]) % 1.0
            p = np.array(src) + np.array([0.3*u + 0.15*math.sin(t*2 + sd[1]*6), 1.6*u, 0.2*math.sin(sd[2]*6 + t)])
            gcol = 0.75 + 0.15*sd[3]
            out.append([*p, 0.03 + 0.12*u, gcol, gcol, gcol])
    if l == 'street':
        if base(n) != 'vanish' or t < T_VAN:
            smoke((-0.3, 3.9, -1.3), 50, 0)
        if bn in ('hook', 'brag', 'end', 'throat'):
            smoke((1.0, 1.45, 1.5) if bn != 'throat' else (0.2, 1.5, 1.3), 60, 100)
    if l == 'board':
        smoke((XB - 1.0, 1.4, -0.8), 40, 200); smoke((XB + 1.4, 1.4, -0.8), 40, 260)
    if bn == 'nope' and t > T_FREE - 0.1:
        for j in range(40):
            sd = RNG[400 + j]; u = cl((t - T_FREE)*1.2 - sd[0]*0.4)
            p = lerp((XS - 1.0 + sd[1]*2, 1.1, -1.2), (XS - 1.4 + 1.4*(j % 3), 1.2, 0.8), u) + np.array([0, 1.2*math.sin(math.pi*u), 0])
            if 0 < u < 1: out.append([*p, 0.08, *CARTON])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(board=np.array([-0.8, 4.4, -1.4]), throat=np.array([0.0, 1.45, 1.1]), doc=np.array([XB + 2.2, 1.9, 0.9]),
                cartons=np.array([XS, 1.3, -1.2]), chart=np.array([XL + 1.1, 3.1, -2.3]), tv=np.array([XT - 0.15, 1.5, 0.6]))

IMPACTS = sorted([(0.2, 1.0), (T_CIG, 0.8), (T_SNEAKY, 0.9), (T_SORE, 0.8), (T_DOCS, 0.8), (T_MORE, 0.9), (T_113, 1.0),
                  (T_ASKED, 0.6), (T_FAIR, 0.6), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_FREE, 0.8), (T_BIG, 0.8), (T_1950, 0.7),
                  (T_LUNG, 0.9), (T_VAN, 0.8), (T_BAN, 1.0), (T_TRUST, 0.6)])
GLITCH = [T_SNEAKY, T_WAIT, T_BAN]

C = {
 'hook': [((0.6, 2.4, 6.5), (-0.4, 3.0, -1.5), 54), ((0.5, 2.6, 5.6), (-0.4, 3.2, -1.5), 50)],
 'hook2': [((2.4, 1.6, 2.8), (1.1, 1.5, 1.4), 46), ((2.2, 1.6, 2.5), (1.1, 1.5, 1.4), 42)],
 'sneaky': [((XS + 0.5, 2.6, 6.0), (XS, 1.3, -1.0), 54), ((XS + 0.4, 2.4, 5.4), (XS, 1.3, -1.0), 52)],
 'sneaky2': [((XS + 2.2, 1.7, 2.2), (XS - 0.3, 1.3, -1.5), 46), ((XS + 2.0, 1.7, 1.9), (XS - 0.3, 1.3, -1.5), 42)],
 'throat': [((1.2, 1.6, 3.6), (0.0, 1.4, 1.0), 48), ((1.0, 1.55, 3.2), (0.0, 1.4, 1.0), 44)],
 'throat2': [((0.5, 1.6, 2.6), (0.0, 1.5, 1.0), 40), ((0.45, 1.55, 2.3), (0.0, 1.5, 1.0), 36)],
 'board': [((XB + 0.5, 2.6, 5.5), (XB, 1.2, -0.5), 54), ((XB + 0.4, 2.4, 5.0), (XB, 1.2, -0.5), 52)],
 'board2': [((XB + 0.6, 1.6, 3.0), (XB + 2.1, 1.5, 0.9), 46), ((XB + 0.8, 1.6, 2.8), (XB + 2.1, 1.5, 0.9), 42)],
 'brag': [((0.2, 3.4, 3.8), (-0.3, 3.6, -1.5), 50), ((0.2, 3.5, 3.4), (-0.3, 3.6, -1.5), 46)],
 'brag2': [((-1.8, 2.0, 4.6), (0.0, 3.4, -1.5), 54), ((-1.6, 2.0, 4.2), (0.0, 3.4, -1.5), 50)],
 'crowd': [((XS, 3.2, 12.5), (XS, 1.0, 3.0), 54), ((XS, 3.6, 13.5), (XS, 1.0, 3.0), 56)],
 'crowd2': [((XS + 5.5, 5.0, 12.0), (XS, 0.8, 3.5), 56), ((XS + 5.2, 5.4, 12.5), (XS, 0.8, 3.5), 58)],
 'wait': [((XS + 0.3, 2.2, 5.5), (XS, 1.3, -0.5), 54), ((XS + 0.2, 2.0, 5.0), (XS, 1.3, -0.5), 52)],
 'wait2': [((XS - 2.4, 1.3, 3.4), (XS - 0.2, 1.4, 0.2), 50), ((XS - 2.2, 1.3, 3.0), (XS - 0.2, 1.4, 0.2), 46)],
 'right': [((XS + 0.3, 1.75, -0.45), (XS, 1.55, 0.9), 50), ((XS + 0.25, 1.7, -0.3), (XS, 1.55, 0.9), 46)],
 'nope': [((XS + 2.8, 2.4, 4.6), (XS, 1.2, -0.5), 54), ((XS + 2.5, 2.2, 4.2), (XS, 1.2, -0.5), 52)],
 'nope2': [((XS - 0.4, 1.8, 3.4), (XS - 0.2, 1.1, -0.4), 50), ((XS - 0.3, 1.7, 3.0), (XS - 0.2, 1.1, -0.4), 46)],
 'poll': [((XS + 3.8, 2.0, 4.4), (XS + 1.2, 1.3, 0.5), 52), ((XS + 3.5, 1.9, 4.0), (XS + 1.2, 1.3, 0.5), 48)],
 'poll2': [((XS - 2.2, 1.6, 3.8), (XS + 0.8, 1.3, 0.8), 50), ((XS - 2.0, 1.5, 3.4), (XS + 0.8, 1.3, 0.8), 46)],
 'studies': [((XL - 0.5, 2.4, 4.8), (XL + 0.2, 1.6, -1.0), 54), ((XL - 0.4, 2.3, 4.3), (XL + 0.2, 1.7, -1.0), 50)],
 'studies2': [((XL + 1.2, 2.2, 1.4), (XL + 0.9, 2.3, -2.3), 50), ((XL + 1.1, 2.3, 1.1), (XL + 0.9, 2.4, -2.3), 46)],
 'vanish': [((0.2, 3.6, 4.2), (-0.3, 3.5, -1.5), 52), ((0.2, 3.6, 3.8), (-0.3, 3.5, -1.5), 48)],
 'tv': [((XT + 0.8, 1.6, 3.6), (XT - 0.1, 1.1, 0.2), 48), ((XT + 0.7, 1.5, 3.2), (XT - 0.1, 1.1, 0.2), 44)],
 'tv2': [((XT - 0.15, 1.2, 2.6), (XT - 0.15, 1.0, 0.5), 44), ((XT - 0.15, 1.15, 2.3), (XT - 0.15, 1.0, 0.5), 40)],
 'end': [((0.6, 2.4, 6.5), (-0.4, 3.0, -1.5), 54), ((0.6, 2.4, 6.2), (-0.4, 3.0, -1.5), 54)],
 'end2': [((0.6, 2.4, 6.2), (-0.4, 3.0, -1.5), 54), ((0.6, 2.4, 6.5), (-0.4, 3.0, -1.5), 54)],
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
