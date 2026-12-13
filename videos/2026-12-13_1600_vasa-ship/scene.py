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

# one shot per sentence + mid-sentence cuts (2c / 2g.9)
SENT_NAMES = ['hook', 'tested', 'guns', 'castle', 'high', 'run', 'rock', 'wait', 'right', 'nope', 'gust', 'study', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'leaving') - 0.06), ('tested2', wt(1, 'tested') - 0.06), ('guns2', wt(2, 'two') - 0.06),
         ('guns3', wt(2, 'not') - 0.06), ('castle2', wt(3, 'castle') - 0.06), ('high2', wt(4, 'sat') - 0.06),
         ('run2', wt(5, 'side') - 0.06), ('rock2', wt(6, 'they') - 0.06), ('wait2', wt(7, 'fixed') - 0.06),
         ('nope2', wt(9, 'nobody') - 0.06), ('gust2', wt(10, 'gust') - 0.06), ('gust3', wt(10, 'tipped') - 0.06),
         ('study2', wt(11, 'study') - 0.06), ('verdict2', wt(12, 'chad') - 0.06), ('end2', wt(13, 'and') - 0.06)]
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

T_SANK = wt(0, 'sank'); T_TESTED = wt(1, 'tested'); T_1628 = wt(2, '1628'); T_TWO = wt(2, 'two'); T_NOT = wt(2, 'not')
T_CASTLE = wt(3, 'castle'); T_CANOE = wt(3, 'canoe'); T_HIGH = wt(4, 'high'); T_RAN = wt(5, 'ran'); T_SIDE = wt(5, 'side')
T_ROCK = wt(6, 'rocked'); T_STOP = wt(6, 'stopped'); T_WAIT = wt(7, 'wait'); T_RIGHT = wt(8, 'right'); T_NOPE = wt(9, 'nope')
T_KING = wt(9, 'king'); T_GUST = wt(10, 'gust'); T_TIP = wt(10, 'tipped'); T_STUDY = wt(11, 'study'); T_WARN = wt(11, 'warning')
T_BALL = T_NOPE

XH, XM = 60.0, -60.0
SKY = (0.55, 0.68, 0.82); HALLBG = (0.12, 0.08, 0.06); MUSBG = (0.08, 0.09, 0.12)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.28, 0.16, 0.08); HULL = (0.42, 0.26, 0.13); GOLD = (0.95, 0.72, 0.2); RED = (0.8, 0.12, 0.1)
SKIN = (0.9, 0.72, 0.6); SAIL = (0.93, 0.9, 0.82); WATER = (0.12, 0.3, 0.42); CREAM = (0.95, 0.9, 0.78); BLUE = (0.15, 0.3, 0.7)

def loc(t):
    b = base(shot_of(t)[1])
    if b == 'nope': return 'hall'
    if b == 'study': return 'museum'
    return 'harbor'
def BG_FOR(t): return {'harbor': SKY, 'hall': HALLBG, 'museum': MUSBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'harbor': 0.0, 'hall': XH, 'museum': XM}[loc(t)]
    return ((c, 2.0, 0), 9.0)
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


def roll_of(t, bn):
    """ship roll (rad, + = tipping toward the camera side) and sink depth"""
    if bn in ('hook', 'end', 'verdict'):
        return 0.62 + 0.05*math.sin(t*2.2), 0.5
    if bn == 'run':
        return 0.1*math.sin((t - T_RAN)*4.4)*ss(T_RAN - 0.2, T_RAN + 0.3, t), 0.0
    if bn == 'rock':
        a = 0.14 + 0.16*ss(st(6), T_ROCK + 0.2, t) - 0.18*ss(T_STOP, T_STOP + 0.8, t)
        return a*math.sin((t - T_RAN)*4.4), 0.0
    if bn in ('wait', 'right'):
        return 0.03*math.sin(t*1.5), 0.0
    if bn == 'gust':
        u = ss(T_TIP - 0.1, T_TIP + 0.6, t)
        return 0.05*math.sin(t*2) + 0.08*ss(T_GUST - 0.2, T_GUST + 0.3, t) + 0.85*eob(u)*0.8, 0.6*u
    if bn == 'high':
        return 0.06*math.sin(t*3), 0.0
    return 0.025*math.sin(t*1.3), 0.0

def ship(r, I, Pm, t, bn, guns=(1.0, 1.0), crew=0, run_x=0.0, castle=1.0, cg=0.0, jaw=False):
    # hull below + above water
    I.append(it(r, 'rb', M(Pm, T(0, 0.2, 0), S(5.2, 1.3, 1.2)), HULL, spec=0.25))
    I.append(it(r, 'box', M(Pm, T(0.2, 1.4, 0), S(9.6, 1.7, 2.3)), HULL, spec=0.25))
    I.append(it(r, 'box', M(Pm, T(0.2, 0.62, 0), S(9.8, 0.12, 2.38)), (0.15, 0.1, 0.06)))   # wale stripe
    I.append(it(r, 'box', M(Pm, T(0.2, 2.27, 0), S(9.4, 0.06, 2.1)), (0.6, 0.45, 0.28)))     # deck
    I.append(it(r, 'box', M(Pm, T(5.2, 1.5, 0), R((0, 0, 1), -0.5), S(1.6, 0.3, 0.3)), HULL))  # bow
    # tall stern castle (grows for the canoe joke)
    h = 2.2*castle
    I.append(it(r, 'box', M(Pm, T(-3.7, 2.2 + h/2, 0), S(2.2, h, 2.2)), HULL, spec=0.25))
    I.append(it(r, 'box', M(Pm, T(-3.7, 2.25 + h, 0), S(2.4, 0.15, 2.4)), GOLD, spec=0.9))
    for k in range(3):
        I.append(it(r, 'box', M(Pm, T(-3.7, 2.6 + k*h/3.2, 1.12), S(1.6, 0.18, 0.04)), GOLD, spec=0.9))
    # two rows of gun ports with cannons sticking out
    for row, (y, g) in enumerate(((1.0, guns[0]), (1.75, guns[1]))):
        for k in range(8):
            x = -2.4 + 0.95*k
            I.append(it(r, 'box', M(Pm, T(x, y, 1.16), S(0.34, 0.3, 0.02)), (0.6, 0.1, 0.08) if g > 0.01 else HULL))
            if g > 0.01:
                I.append(it(r, 'cyl', M(Pm, T(x, y, 1.16 + 0.3*g), R((1, 0, 0), 1.5708), S(0.09, 0.6*g, 0.09)), (0.15, 0.15, 0.16), spec=0.8))
    # masts + sails
    for x, hm in ((-1.6, 6.5), (1.2, 7.5), (3.6, 6.0)):
        I.append(it(r, 'cyl', M(Pm, T(x, 2.3 + hm/2, 0), S(0.11, hm, 0.11)), DKWOOD))
        for k, (y, w) in enumerate(((0.45, 2.4), (0.75, 1.9))):
            I.append(it(r, 'box', M(Pm, T(x, 2.3 + hm*y, 0.12), R((0, 1, 0), 0.08), S(0.06, hm*0.26, w)), SAIL))
    I.append(it(r, 'box', M(Pm, T(1.2, 9.9, 0), S(0.02, 0.4, 0.7)), BLUE))   # flag
    # crew running side to side (across the beam = z)
    for k in range(crew):
        x = -2.0 + (k % 6)*0.75; z = run_x*0.8 + 0.12*((k // 6) - 1)
        person(r, I, M(Pm, T(x, 2.3, z), R((0, 1, 0), 1.5708 if run_x >= 0 else -1.5708), S(0.42)), t + k, coat=(0.25, 0.25, 0.4),
               arms=0.6, jaw=1.0 if jaw else 0.0)
    if cg > 0.01:   # the "too high" weight marker
        I.append(it(r, 'sph', M(Pm, T(0.5, 3.4, 0), S(0.35*cg)), RED, emis=0.6))
        I.append(it(r, 'cyl', M(Pm, T(0.5, 1.6, 0), S(0.04, 3.4*cg, 0.04)), RED, emis=0.6))

def harbor(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.6, 0), S(300, 1.2, 300)), WATER, spec=0.9, shin=60.0))
    # quay + town in the back
    I.append(it(r, 'box', M(T(-2, 0.4, -9), S(60, 1.0, 6)), (0.5, 0.48, 0.45), mat=1))
    for k in range(12):
        x = -26 + 4.6*k; hh = 3 + (k*7 % 5)
        I.append(it(r, 'box', M(T(x, 0.9 + hh/2, -11 - (k % 2)), S(3.6, hh, 3)), [(0.75, 0.55, 0.35), (0.8, 0.7, 0.5), (0.65, 0.35, 0.25)][k % 3]))
        I.append(it(r, 'box', M(T(x, 0.9 + hh + 0.6, -11 - (k % 2)), R((0, 0, 1), 0.785), S(2.6, 2.6, 3.05)), (0.45, 0.2, 0.15)))
    # little crowd on the quay
    for k in range(10):
        person(r, I, M(T(-8 + 1.7*k, 0.9, -7.2), S(0.7)), t + k, coat=[(0.5, 0.2, 0.2), (0.2, 0.3, 0.5), (0.3, 0.4, 0.2)][k % 3],
               arms=1.0 if bn in ('hook', 'gust', 'end', 'verdict') else 0.0, jaw=1.0 if bn in ('hook', 'gust', 'end') else 0.0)
    roll, sink = roll_of(t, bn)
    guns = (1.0, 1.0)
    if bn == 'guns':
        guns = (eob(ss(T_TWO - 0.1, T_TWO + 0.25, t)), eob(ss(T_TWO + 0.25, T_TWO + 0.6, t)))
    castle = 1.0
    if bn == 'castle': castle = 1.0 + 1.3*eob(ss(T_CASTLE - 0.1, T_CASTLE + 0.4, t))
    crew = 12 if bn in ('run', 'rock', 'tested', 'wait', 'right') else 0
    run_x = 0.0
    if bn in ('run', 'rock'):
        run_x = math.sin((t - T_RAN)*4.4 - 1.2)
        if bn == 'rock' and t > T_STOP: run_x *= max(0.0, 1 - (t - T_STOP)*2)
    cg = ss(T_HIGH - 0.4, T_HIGH, t) if bn == 'high' else 0.0
    Pm = M(T(0, -sink, 0), R((1, 0, 0), roll))
    ship(r, I, Pm, t, bn, guns=guns, crew=crew, run_x=run_x, castle=castle, cg=cg, jaw=bn in ('right',))
    if bn == 'rock' and t > T_STOP - 0.1:   # an officer on the quay waving STOP
        person(r, I, M(T(-1.5, 0.9, -6.4), S(0.9)), t, coat=(0.6, 0.1, 0.1), arms=1.0, jaw=1.0)

def hall(r, I, t, bn):
    X = XH
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.35, 0.1, 0.1)))
    I.append(it(r, 'box', M(T(X, 3, -3.2), S(14, 6, 0.1)), (0.3, 0.22, 0.15)))
    for k in range(5):
        I.append(it(r, 'cyl', M(T(X - 4 + 2*k, 3, -2.6), S(0.25, 6, 0.25)), (0.6, 0.5, 0.35)))
    # empty throne + crown (the king is away: no likeness)
    I.append(it(r, 'box', M(T(X, 0.5, -1.8), S(1.4, 1.0, 1.2)), (0.55, 0.12, 0.12)))
    I.append(it(r, 'box', M(T(X, 1.6, -2.35), S(1.4, 2.4, 0.2)), (0.55, 0.12, 0.12)))
    I.append(it(r, 'box', M(T(X, 2.9, -2.35), S(1.6, 0.25, 0.25)), GOLD, spec=1.0))
    bob = 0.05*math.sin(t*3)
    I.append(it(r, 'cyl', M(T(X, 1.25 + bob, -1.6), S(0.32, 0.25, 0.32)), GOLD, spec=1.2, emis=0.2))
    for k in range(5):
        a = k*1.2566
        I.append(it(r, 'sph', M(T(X + 0.32*math.cos(a), 1.42 + bob, -1.6 + 0.32*math.sin(a)), S(0.06)), RED, emis=0.3))
    # officials all turning away / shushing
    turn = ss(T_NOPE, T_NOPE + 0.4, t)
    for k, x in enumerate((-2.4, -1.3, 1.3, 2.4)):
        yaw = (math.pi if x > 0 else 0.0)*0 + (1 - turn)*0.0 + turn*math.pi
        person(r, I, M(T(X + x, 0, 0.6 + 0.3*(k % 2)), R((0, 1, 0), yaw)), t + k, coat=[(0.2, 0.2, 0.3), (0.3, 0.2, 0.35)][k % 2],
               mouth=True if t > T_KING - 0.1 else False, hair=(0.2, 0.15, 0.1))

def museum(r, I, t, bn):
    X = XM
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(40, 0.1, 30)), (0.2, 0.2, 0.22), mat=1))
    I.append(it(r, 'box', M(T(X, 6, -9), S(40, 14, 0.2)), (0.18, 0.2, 0.25)))
    for k in range(4):   # spot lights
        I.append(it(r, 'sph', M(T(X - 6 + 4*k, 9.0, -6), S(0.3)), (1, 0.95, 0.8), emis=1.0))
    Pm = M(T(X, 1.5, -3.0), R((0, 1, 0), -0.25), S(0.8))
    I.append(it(r, 'box', M(T(X, 0.6, -3.0), S(6, 1.2, 1.5)), (0.3, 0.3, 0.32)))
    ship(r, I, Pm, t, 'study', castle=1.0)
    # engineers with a clipboard
    for k, x in enumerate((-2.5, 2.8)):
        person(r, I, M(T(X + x, 0, 1.8), R((0, 1, 0), math.pi + (0.5 if x < 0 else -0.5))), t + k, coat=(0.9, 0.9, 0.92),
               reach=(X + x*0.85, 1.5, 1.4), hair=(0.3, 0.25, 0.2))
    if t > T_WARN - 0.1:   # warning triangle sign
        v = eob(ss(T_WARN - 0.1, T_WARN + 0.25, t))
        I.append(it(r, 'box', M(T(X + 3.8, 3.6, -2), R((0, 0, 1), 0.785), S(1.2*v + 0.01, 1.2*v + 0.01, 0.05)), (0.95, 0.8, 0.1), emis=0.4))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'hall': hall(r, I, t, bn)
    elif l == 'museum': museum(r, I, t, bn)
    else: harbor(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if loc(t) == 'harbor' and bn in ('hook', 'gust', 'end', 'verdict'):
        roll, sink = roll_of(t, bn)
        on = bn != 'gust' or t > T_TIP
        if on:
            for j in range(160):   # water rushing in along the low side + splashes
                sd = RNG[j]; u = (t*1.6 + sd[0]) % 1.0
                x = -4 + 9*sd[1]; z = 1.3 + 0.4*sd[2]
                y = 0.15 + 1.4*u*(1 - u)*4*sd[3]
                out.append([x, y, z + u*0.8, 0.07 + 0.1*(1 - u), 0.85, 0.93, 1.0])
        if bn == 'gust':
            for j in range(70):    # wind streaks
                sd = RNG[400 + j]; u = (t*2.5 + sd[0]) % 1.0
                out.append([-14 + 28*u, 2 + 7*sd[1], -3 + 6*sd[2], 0.05, 0.95, 0.97, 1.0])
    if loc(t) == 'harbor' and bn == 'castle' and abs(t - T_CANOE) < 0.6:
        for j in range(30):
            sd = RNG[900 + j]; u = cl((t - T_CANOE + 0.1)*2)
            out.append([-3.7 + (sd[0] - 0.5)*3, 5 + u*2*sd[1], (sd[2] - 0.5)*2, 0.06, 1.0, 0.85, 0.3])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(castle=np.array([-3.7, 4.6, 1.1]), guns=np.array([0.5, 1.4, 1.2]), crown=np.array([XH, 1.4, -1.6]))

IMPACTS = sorted([(0.2, 1.0), (T_SANK, 0.9), (T_TESTED, 0.6), (T_1628, 0.7), (T_TWO + 0.25, 0.8), (T_NOT, 0.7), (T_CASTLE + 0.3, 0.8),
                  (T_HIGH, 0.8), (T_SIDE, 0.6), (T_ROCK, 0.8), (T_STOP, 0.9), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_KING, 0.7),
                  (T_TIP + 0.2, 1.0), (T_WARN, 0.6)])
GLITCH = [T_TESTED, T_CANOE, T_WAIT, T_GUST]

H0 = ((17.0, 2.0, 8.0), (0.0, 3.6, 0.5), 58)
C = {
 'hook': [((15.5, 1.6, 7.0), (0.0, 3.4, 0.5), 56), H0],
 'hook2': [((-6.0, 2.0, 10.0), (-1.0, 2.0, -4.0), 56), ((-5.6, 2.0, 9.4), (-1.0, 2.0, -4.0), 54)],
 'tested': [((6.0, 4.0, 13.0), (0.0, 3.0, 0.0), 58), ((5.4, 3.8, 12.0), (0.0, 3.0, 0.0), 56)],
 'tested2': [((0.5, 4.5, 6.0), (-0.5, 2.6, 0.0), 52), ((0.4, 4.3, 5.5), (-0.5, 2.6, 0.0), 48)],
 'guns': [((-3.0, 2.5, 13.0), (0.0, 3.0, 0.0), 60), ((-2.6, 2.4, 12.0), (0.0, 3.0, 0.0), 58)],
 'guns2': [((2.4, 1.4, 5.6), (0.3, 1.4, 1.0), 52), ((2.2, 1.4, 5.0), (0.3, 1.4, 1.0), 48)],
 'guns3': [((-1.0, 2.2, 7.0), (0.0, 1.6, 0.0), 56), ((-0.9, 2.1, 6.4), (0.0, 1.6, 0.0), 52)],
 'castle': [((-1.0, 3.5, 11.0), (-3.0, 4.0, 0.0), 58), ((-1.2, 4.0, 10.0), (-3.2, 4.8, 0.0), 58)],
 'castle2': [((-3.2, 2.0, 7.5), (-3.6, 4.8, 0.0), 58), ((-3.2, 1.8, 7.0), (-3.6, 5.0, 0.0), 58)],
 'high': [((8.0, 2.5, 11.0), (0.0, 3.0, 0.0), 58), ((7.4, 2.5, 10.0), (0.0, 3.0, 0.0), 56)],
 'high2': [((0.5, 1.5, 7.5), (0.5, 2.6, 0.0), 56), ((0.5, 1.4, 6.8), (0.5, 2.8, 0.0), 54)],
 'run': [((4.0, 5.5, 9.0), (-0.5, 2.5, 0.0), 54), ((3.6, 5.2, 8.4), (-0.5, 2.5, 0.0), 52)],
 'run2': [((-0.5, 7.0, 4.5), (-0.5, 2.4, 0.0), 54), ((-0.5, 6.6, 4.2), (-0.5, 2.4, 0.0), 52)],
 'rock': [((0.0, 2.0, 13.0), (0.0, 3.0, 0.0), 58), ((0.0, 2.0, 12.0), (0.0, 3.0, 0.0), 56)],
 'rock2': [((-4.0, 2.4, -1.0), (-1.5, 1.6, -6.4), 52), ((-3.8, 2.3, -1.6), (-1.5, 1.6, -6.4), 48)],
 'wait': [((3.0, 4.6, 6.0), (-0.5, 2.8, 0.0), 54), ((2.8, 4.4, 5.6), (-0.5, 2.8, 0.0), 50)],
 'wait2': [((-6.0, 3.0, 9.0), (0.0, 3.0, 0.0), 56), ((-5.5, 3.0, 8.4), (0.0, 3.0, 0.0), 54)],
 'right': [((-1.6, 3.3, 2.0), (-2.0, 3.0, 0.0), 40), ((-1.65, 3.28, 1.8), (-2.0, 3.0, 0.0), 36)],
 'nope': [((XH, 2.2, 5.0), (XH, 1.6, -1.4), 56), ((XH, 2.0, 4.4), (XH, 1.5, -1.4), 52)],
 'nope2': [((XH + 1.6, 1.9, 3.2), (XH, 1.4, -1.0), 50), ((XH + 1.4, 1.9, 2.8), (XH, 1.4, -1.0), 46)],
 'gust': [((10.0, 3.0, 15.0), (0.0, 3.0, 0.0), 58), ((9.0, 3.0, 14.0), (0.0, 3.0, 0.0), 56)],
 'gust2': [((-8.0, 6.0, 9.0), (0.0, 4.0, 0.0), 56), ((-7.4, 5.8, 8.4), (0.0, 4.0, 0.0), 54)],
 'gust3': [((11.0, 1.4, 5.0), (0.0, 3.0, 0.5), 58), ((10.0, 1.3, 4.6), (0.0, 3.0, 0.5), 56)],
 'study': [((XM, 4.0, 9.0), (XM, 2.0, -3.0), 56), ((XM + 0.5, 3.8, 8.0), (XM, 2.0, -3.0), 54)],
 'study2': [((XM + 3.0, 2.6, 4.0), (XM + 1.0, 2.0, -2.0), 54), ((XM + 2.8, 2.5, 3.6), (XM + 1.0, 2.0, -2.0), 50)],
 'verdict': [((10.0, 3.0, 9.0), (0.0, 3.2, 0.0), 58), ((9.4, 3.0, 8.4), (0.0, 3.2, 0.0), 58)],
 'verdict2': [((-5.0, 3.0, 15.0), (0.0, 3.0, 0.0), 58), ((-4.6, 3.0, 14.4), (0.0, 3.0, 0.0), 58)],
 'end': [((20.0, 3.0, 10.0), (0.0, 3.8, 0.5), 58), ((18.5, 2.4, 9.0), (0.0, 3.7, 0.5), 58)],
 'end2': [((18.2, 2.3, 8.8), (0.0, 3.7, 0.5), 58), ((15.6, 1.62, 7.05), (0.0, 3.42, 0.5), 56)],
}
FAC = {'guns2': 1.0, 'castle2': 1.25, 'run2': 1.0, 'rock2': 1.0, 'right': 1.0, 'tested2': 1.3, 'wait': 1.3, 'high2': 1.4,
       'hook': 1.0, 'end': 1.0, 'end2': 1.0, 'gust3': 1.0, 'verdict': 1.0, 'nope': 1.0, 'nope2': 1.0, 'study': 1.6, 'study2': 1.3}
SHADOW = {n: ((0, 1.2, 0), 5.0) for n in NAMES}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    fa = FAC.get(n, 1.7); e = tg + (e - tg)*fa
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
