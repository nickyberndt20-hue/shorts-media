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

SENT_NAMES = ['hook', 'reason', 'london', 'letters', 'artist', 'print', 'notclose', 'closer', 'groups', 'wait', 'right', 'nope', 'billions', 'end']
EXTRA = [('hook2', wt(0, 'caused') - 0.06), ('reason2', wt(1, 'picture') - 0.06), ('london2', wt(2, 'henry') - 0.06),
         ('london3', wt(2, 'problem') - 0.06), ('letters2', wt(3, 'ignoring') - 0.06), ('artist2', wt(4, 'one') - 0.06),
         ('print2', wt(5, 'bro') - 0.06), ('closer2', wt(7, 'kids') - 0.06), ('groups2', wt(8, 'not') - 0.06),
         ('wait2', wt(9, 'killed') - 0.06), ('nope2', wt(11, 'others') - 0.06), ('billions2', wt(12, 'mailed') - 0.06),
         ('end2', wt(13, 'wine') - 0.06)]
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

T_SCANDAL = wt(0, 'scandal'); T_PICT = wt(1, 'picture'); T_1843 = wt(2, '1843'); T_COLE = wt(2, 'henry'); T_PROB = wt(2, 'problem')
T_LETTERS = wt(3, 'letters'); T_IGN = wt(3, 'ignoring'); T_RUDE = wt(3, 'rude'); T_ARTIST = wt(4, 'artist'); T_ONE = wt(4, 'one')
T_PRINT = wt(5, 'print'); T_THOUS = wt(5, 'thousand'); T_BRO = wt(5, 'bro'); T_SPAM = wt(5, 'spam'); T_NOT = wt(6, 'not')
T_LOOK = wt(7, 'look'); T_KIDS = wt(7, 'kids'); T_WINE = wt(7, 'wine'); T_ANTI = wt(8, 'anti'); T_AMUSED = wt(8, 'amused')
T_WAIT = wt(9, 'wait'); T_KILLED = wt(9, 'killed'); T_RIGHT = wt(10, 'right'); T_NOPE = wt(11, 'nope'); T_COPIED = wt(11, 'copied')
T_BILL = wt(12, 'billions'); T_MAILED = wt(12, 'mailed'); T_END = wt(13, 'wine')
T_BALL = T_NOPE

XS, XP, XM = -40.0, 40.0, 80.0
CARDBG = (0.1, 0.14, 0.12); STUDYBG = (0.1, 0.07, 0.06); PROTBG = (0.12, 0.1, 0.12); MAILBG = (0.07, 0.1, 0.18)
CREAM = (0.95, 0.9, 0.78); WOOD = (0.45, 0.27, 0.13); DKWOOD = (0.28, 0.16, 0.08); SKIN = (0.9, 0.72, 0.6)
RED = (0.75, 0.1, 0.12); WINE = (0.55, 0.02, 0.12); GREEN = (0.12, 0.42, 0.22); GOLDC = (0.9, 0.72, 0.25)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('london', 'letters', 'artist', 'print'): return 'study'
    if b == 'groups': return 'protest'
    if b == 'billions': return 'mail'
    return 'card'
def BG_FOR(t): return {'card': CARDBG, 'study': STUDYBG, 'protest': PROTBG, 'mail': MAILBG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    if l == 'study': return ((XS, 1.0, 0), 6.0)
    if l == 'protest': return ((XP, 1.0, 0), 6.0)
    if l == 'mail': return ((XM, 1.0, 0), 7.0)
    return ((0, 1.2, 0), 5.0)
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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), hat='top', arms=0.0, glass=False, toast=0.0, shake=0.0, head_in_hands=0.0, sign=None):
    Pm = M(Pm, R((0, 0, 1), 0.08*shake*math.sin(t*16)))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.1, 0), S(0.25, 0.38, 0.16)), coat, spec=0.3))
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.15)), SKIN))
    if hat == 'top':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0), S(0.15, 0.32, 0.15)), (0.06, 0.06, 0.07)))
        I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0), S(0.25, 0.02, 0.25)), (0.06, 0.06, 0.07)))
    elif hat == 'bonnet':
        I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.03), S(0.19, 0.17, 0.18)), (0.85, 0.82, 0.75)))
    elif hat == 'hair':
        I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(0.16, 0.12, 0.16)), (0.35, 0.22, 0.12)))
    for sx in (-1, 1):
        if head_in_hands > 0:
            hd = wp(Pm, (sx*0.14, 1.62, 0.16))
        elif sign is not None:
            hd = wp(Pm, (sx*0.12, 2.0 + 0.15*math.sin(t*10), 0.15))
        elif glass and sx == 1:
            hd = wp(Pm, (0.3, 1.05 + 0.5*toast, 0.3))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.4, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.23, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))
        if glass and sx == 1 and head_in_hands == 0:
            I.append(it(r, 'cyl', M(T(*hd), T(0, 0.04, 0), S(0.07, 0.17, 0.07)), (0.85, 0.9, 0.95), alpha=0.45, order=2))
            I.append(it(r, 'cyl', M(T(*hd), T(0, 0.05, 0), S(0.06, 0.1, 0.06)), WINE, emis=0.25))
    if sign is not None:
        top = wp(Pm, (0, 2.1 + 0.15*math.sin(t*10), 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (0, 1.2, 0.15)), top, 0.03), WOOD))
        I.append(it(r, 'box', M(T(*top), T(0, 0.3, 0), S(0.9, 0.6, 0.05)), sign))

def card(r, I, t, tilt=0.0, glow=0.0):
    """Giant 1843-style card: three panels; the centre is a 3D family-toast scene."""
    Pm = M(T(0, 0, -1.2), R((1, 0, 0), -tilt))
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.12), spec=0.3))
    I.append(it(r, 'box', M(Pm, T(0, 2.3, 0), S(3.2, 4.4, 0.08)), CREAM))
    for sx in (-1, 1):
        I.append(it(r, 'box', M(Pm, T(sx*2.55, 2.3, 0.45), R((0, 1, 0), -sx*0.5), S(2.0, 3.8, 0.08)), CREAM))
        I.append(it(r, 'box', M(Pm, T(sx*2.55, 2.3, 0.5), R((0, 1, 0), -sx*0.5), S(1.8, 3.6, 0.02)), (0.88, 0.82, 0.68)))
    I.append(it(r, 'box', M(Pm, T(0, 3.7, 0.06), S(2.6, 0.45, 0.03)), RED))
    I.append(it(r, 'box', M(Pm, T(0, 3.7, 0.08), S(2.3, 0.08, 0.02)), GOLDC, emis=0.3))
    # vine frame
    for k in range(9):
        a = k/8.0
        I.append(it(r, 'sph', M(Pm, T(-1.5 + 3.0*a, 4.4, 0.08), S(0.14, 0.09, 0.05)), GREEN))
    # centre scene: table + family toasting (glow = hidden detail)
    I.append(it(r, 'box', M(Pm, T(0, 0.55, 0.9), S(2.4, 0.1, 0.9)), RED, spec=0.2))
    I.append(it(r, 'box', M(Pm, T(0, 0.27, 0.9), S(2.2, 0.5, 0.8)), DKWOOD))
    toast = 0.5 + 0.5*math.sin(t*3)
    adults = [(-1.0, 0.25, (0.25, 0.2, 0.35), 'top'), (1.0, -0.3, (0.5, 0.15, 0.2), 'bonnet'), (-0.35, 0.05, (0.2, 0.3, 0.25), 'hair'), (0.4, -0.1, (0.6, 0.45, 0.25), 'bonnet')]
    for x, yaw, c, h in adults:
        person(r, I, M(Pm, T(x, 0, 0.35), R((0, 1, 0), yaw), S(0.85)), t, coat=c, hat=h, glass=True, toast=toast)
    for x in (-0.65, 0.65):   # the kids — small, glass of wine in hand
        Km = M(Pm, T(x, 0, 1.55), R((0, 1, 0), math.pi + (0.3 if x < 0 else -0.3)), S(0.5))
        person(r, I, Km, t, coat=(0.3, 0.45, 0.7), hat='hair', glass=True, toast=1.0)
        gp = wp(Km, (0.3, 1.58, 0.3))
        if glow > 0.01:
            I.append(it(r, 'sph', M(T(*gp), S(0.13 + 0.03*math.sin(t*12))), (1.0, 0.25, 0.2), alpha=0.35*glow, emis=1.0, order=3))
    # side panels: feeding the hungry / clothing the poor (simple figures)
    for sx, cc in ((-1, (0.45, 0.4, 0.35)), (1, (0.4, 0.42, 0.5))):
        bp_ = wp(Pm, (sx*2.4, 0.0, 1.0))
        person(r, I, M(T(*bp_), R((0, 1, 0), -sx*0.6), S(0.65)), t, coat=cc, hat='hair', arms=0.3)
        person(r, I, M(T(*(bp_ + np.array([sx*0.55, 0, 0.2]))), R((0, 1, 0), sx*2.4), S(0.65)), t, coat=(0.5, 0.2, 0.2), hat='top')

def kids_pos(): return np.array([-0.5, 0.85, 0.35])

def study(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.12), spec=0.3))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.35, 0.18, 0.15)))
    for i in range(7):
        I.append(it(r, 'box', M(T(X - 6 + 2*i, 3, -2.85), S(0.12, 6, 0.1)), (0.25, 0.12, 0.1)))
    I.append(it(r, 'box', M(T(X, 0.8, 0), S(2.6, 0.12, 1.2)), WOOD, spec=0.3))
    for x in (-1.15, 1.15):
        I.append(it(r, 'box', M(T(X + x, 0.4, 0), S(0.12, 0.8, 1.0)), DKWOOD))
    fl = 0.85 + 0.15*math.sin(t*19)
    I.append(it(r, 'cyl', M(T(X - 1.0, 0.86, -0.3), S(0.05, 0.3, 0.05)), CREAM))
    I.append(it(r, 'sph', M(T(X - 1.0, 1.22, -0.3), S(0.04, 0.08*fl, 0.04)), (1.0, 0.7, 0.25), emis=1.0, noshadow=True))
    # pile of letters grows with the problem
    grow = ss(T_1843, T_LETTERS + 0.4, t)
    if bn in ('artist', 'print'): grow = 0.6
    nl = int(10 + 60*grow)
    rng = np.random.default_rng(5)
    topple = ss(T_PROB, T_PROB + 0.5, t) if bn == 'london' else (1.0 if bn == 'letters' else 0.0)
    for k in range(nl):
        q = rng.random(4)
        h = 0.9 + 0.035*k
        x = X + 0.3 + (q[0] - 0.5)*0.4 + topple*(k/70.0)*1.4*(q[1] - 0.2)
        y = h - topple*(k/70.0)*(h - 0.9)*0.7
        I.append(it(r, 'box', M(T(x, y, (q[2]-0.5)*0.3), R((0, 1, 0), q[3]*0.8), R((0, 0, 1), topple*(q[1]-0.5)*0.8), S(0.42, 0.03, 0.28)), (0.97, 0.95, 0.9)))
    hih = 1.0 if (bn == 'letters' and t > T_IGN) else 0.0
    if bn in ('london', 'letters'):
        person(r, I, M(T(X - 0.6, 0, 0.9), R((0, 1, 0), math.pi - 0.3)), t, coat=(0.18, 0.18, 0.25), hat='top', head_in_hands=hih, shake=1.0 if bn == 'letters' and t < T_IGN else 0.0)
    if bn == 'artist':
        person(r, I, M(T(X - 0.6, 0, 1.0), R((0, 1, 0), math.pi - 0.5)), t, coat=(0.18, 0.18, 0.25), hat='top', arms=0.0)
        person(r, I, M(T(X + 1.6, 0, 1.2), R((0, 1, 0), -0.8)), t, coat=(0.45, 0.3, 0.2), hat='hair', arms=0.6)
        # easel + canvas with the triptych sketch
        ep = np.array([X + 2.6, 0, 0.6])
        for dx in (-0.4, 0.4):
            I.append(it(r, 'cyl', seg(ep + np.array([dx, 0, 0.2]), ep + np.array([dx*0.4, 2.2, 0]), 0.03), WOOD))
        u = ss(T_ARTIST, T_ONE + 0.3, t)
        I.append(it(r, 'box', M(T(*(ep + np.array([0, 1.5, 0.05]))), R((0, 1, 0), -0.6), S(1.3, 0.9, 0.04)), CREAM))
        for k, cc in enumerate((RED, GREEN, (0.3, 0.4, 0.7))):
            I.append(it(r, 'box', M(T(*(ep + np.array([0, 1.5, 0.05]))), R((0, 1, 0), -0.6), T(-0.4 + 0.4*k, 0, 0.03), S(0.35*u + 0.002, 0.7*u + 0.002, 0.01)), cc))
    if bn == 'print':
        # printing press: frame + roller, cards shoot out
        P = np.array([X + 0.2, 0, 1.4])
        I.append(it(r, 'box', M(T(*(P + np.array([0, 0.6, 0]))), S(1.6, 1.2, 0.9)), (0.2, 0.2, 0.22), spec=0.7))
        I.append(it(r, 'cyl', M(T(*(P + np.array([0, 1.35, 0]))), R((0, 0, 1), 1.5708), R((0, 1, 0), t*8), T(0, -0.8, 0), S(0.25, 1.6, 0.25)), (0.35, 0.35, 0.38), spec=0.9))
        h = 0.1 + 1.2*ss(T_PRINT, T_SPAM + 0.4, t)
        I.append(it(r, 'box', M(T(*(P + np.array([1.4, h/2, 0.2]))), S(0.5, h, 0.35)), CREAM))
        person(r, I, M(T(X - 1.3, 0, 1.6), R((0, 1, 0), 0.8)), t, coat=(0.18, 0.18, 0.25), hat='top', arms=1.0 if t > T_BRO else 0.2)

def protest(r, I, t, bn):
    X = XP
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(16, 0.1, 12)), (0.45, 0.45, 0.48), mat=5))
    for k in range(10):
        h = 3 + (k % 3)
        I.append(it(r, 'box', M(T(X - 7 + 1.55*k, h/2, -4), S(1.5, h, 1.5)), (0.4, 0.3, 0.28), mat=6, win=(0.12, 0.17, 2.0)))
    sh = 1.0 + 1.0*(t > T_AMUSED - 0.1)
    for k in range(7):
        x = X - 2.4 + 0.8*k; z = 0.4*((k*37) % 3) - 0.2
        person(r, I, M(T(x, 0, z), R((0, 1, 0), 0.15*(k - 3)*0.2)), t + k*0.3, coat=[(0.2, 0.2, 0.25), (0.35, 0.2, 0.3), (0.25, 0.3, 0.2)][k % 3],
               hat=['top', 'bonnet', 'top'][k % 3], shake=sh, sign=(0.95, 0.93, 0.88) if k % 2 == 0 else None, arms=0.8 if k % 2 else 0.0)
    # the offending card, held up big
    I.append(it(r, 'box', M(T(X, 2.7, -1.2), R((0, 0, 1), 0.05*math.sin(t*3)), S(1.6, 1.1, 0.05)), CREAM))
    for k, cc in enumerate((GREEN, RED, GREEN)):
        I.append(it(r, 'box', M(T(X - 0.5 + 0.5*k, 2.7, -1.16), S(0.42, 0.9, 0.01)), cc))
    u = ss(T_ANTI, T_ANTI + 0.3, t)
    for a in (0.785, -0.785):
        I.append(it(r, 'box', M(T(X, 2.7, -1.1), R((0, 0, 1), a), S(1.5*eob(u) + 0.01, 0.16, 0.03)), (0.9, 0.1, 0.1), emis=0.4))

def mailscene(r, I, t):
    X = XM
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(20, 0.1, 14)), (0.85, 0.88, 0.92), spec=0.2))   # snowy street
    for k in range(9):
        h = 3.5 + (k % 3)
        I.append(it(r, 'box', M(T(X - 8 + 2.0*k, h/2, -5), S(1.9, h, 1.9)), (0.45, 0.35, 0.3), mat=6, win=(0.12, 0.17, 2.0)))
        I.append(it(r, 'box', M(T(X - 8 + 2.0*k, h + 0.05, -5), S(1.95, 0.12, 1.95)), (0.97, 0.97, 1.0)))
    # pillar box
    I.append(it(r, 'cyl', M(T(X, 0, 0), S(0.45, 1.6, 0.45)), RED, spec=0.6))
    I.append(it(r, 'sph', M(T(X, 1.6, 0), S(0.5, 0.22, 0.5)), RED, spec=0.6))
    I.append(it(r, 'box', M(T(X, 1.25, 0.43), S(0.4, 0.06, 0.05)), (0.05, 0.05, 0.05)))
    # mail sacks pile up
    n = int(2 + 12*ss(T_BILL, en(12), t))
    for k in range(n):
        q = ((k*0.618) % 1.0)
        x = X + 1.0 + 0.55*(k % 5) - 0.2*(k // 5); y = 0.35 + 0.5*(k // 5); z = 0.6 + 0.3*q
        I.append(it(r, 'sph', M(T(x, y, z), R((0, 1, 0), q*3), S(0.32, 0.36, 0.28)), (0.75, 0.65, 0.48)))
    for k in range(5):
        x = X - 2.6 + 0.6*k
        I.append(it(r, 'sph', M(T(x, 0.05, 1.5), S(0.5, 0.25, 0.4)), (1, 1, 1)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'study': study(r, I, t, bn); return I
    if l == 'protest': protest(r, I, t, bn); return I
    if l == 'mail': mailscene(r, I, t); return I
    tilt = 0.0; glow = 0.0
    if bn == 'closer': glow = ss(T_KIDS - 0.1, T_KIDS + 0.3, t)
    if bn in ('hook',): glow = 0.15
    if bn in ('wait', 'right'): tilt = 0.25*ss(T_KILLED, en(9), t) + (0.25 if bn == 'right' else 0.0)
    if bn == 'nope': tilt = 0.5*(1 - eob(ss(T_NOPE, T_NOPE + 0.35, t)))
    if bn == 'notclose': glow = 0.5
    card(r, I, t, tilt=tilt, glow=glow)
    if bn == 'nope' and t > T_COPIED - 0.1:
        for k in range(12):
            u = eob(ss(T_COPIED - 0.1 + k*0.07, T_COPIED + 0.25 + k*0.07, t))
            if u < 0.01: continue
            ang = k*0.52; rr = 3.0 + 0.4*(k % 3)
            p = (-3.3 + 0.6*k, 0.8 + 0.9*(k % 3) + 0.2*math.sin(t*3 + k), 1.6 + 0.5*(k % 2))
            I.append(it(r, 'box', M(T(*p), R((0, 1, 0), -ang*0.3), R((0, 0, 1), 0.2*math.sin(k)), S(0.8*u, 0.55*u, 0.03)), [CREAM, (0.9, 0.85, 0.95), (0.95, 0.85, 0.8)][k % 3]))
            I.append(it(r, 'box', M(T(*p), R((0, 1, 0), -ang*0.3), R((0, 0, 1), 0.2*math.sin(k)), T(0, 0, 0.02), S(0.5*u, 0.3*u, 0.01)), [RED, GREEN, (0.3, 0.4, 0.75)][k % 3]))
    return I

RNG = np.random.default_rng(9).random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l in ('card', 'mail', 'protest'):    # snow
        cx = {'card': 0.0, 'mail': XM, 'protest': XP}[l]
        for j in range(350):
            sd = RNG[j]
            u = (t*0.12 + sd[0]) % 1.0
            out.append([cx + (sd[1]-0.5)*12 + 0.3*math.sin(t + sd[3]*9), 6.0 - 6.0*u, -3 + sd[2]*7, 0.018 + 0.015*sd[4], 1.0, 1.0, 1.0])
    if bn == 'letters':
        for j in range(70):
            sd = RNG[400 + j]; u = ((t - st(3))*0.8 + sd[0]) % 1.0
            out.append([XS + (sd[1]-0.5)*4, 4.0 - 3.2*u, (sd[2]-0.5)*2.5, 0.05, 0.97, 0.95, 0.9])
    if bn == 'print' and t > T_PRINT:
        for j in range(220):
            sd = RNG[700 + j]; u = ((t - T_PRINT)*1.2 + sd[0]) % 1.0
            p = np.array([XS + 0.9 + 2.5*u + (sd[1]-0.5)*0.4, 1.3 + 2.5*u - 3.5*u*u + sd[2]*0.3, 1.4 + (sd[3]-0.5)*1.2])
            out.append([*p, 0.06, 0.97, 0.93, 0.85])
    if bn == 'billions':
        for j in range(400):
            sd = RNG[1000 + j]; u = ((t - st(12))*0.7 + sd[0]) % 1.0
            ang = sd[1]*6.28
            p = np.array([XM + math.cos(ang)*6*u, 1.4 + 3*u + sd[2], math.sin(ang)*3*u])
            out.append([*p, 0.05, *( (0.95, 0.92, 0.85) if j % 3 else (0.85, 0.2, 0.2))])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(kids=np.array([-0.84, 0.82, 0.25]), kids2=np.array([0.45, 0.9, 0.4]), pile=np.array([XS + 0.3, 2.0, 0]),
                easel=np.array([XS + 2.6, 1.9, 0.6]), press=np.array([XS + 1.6, 1.3, 1.6]), box=np.array([XM, 1.8, 0]))

IMPACTS = sorted([(0.2, 1.0), (T_SCANDAL, 1.0), (T_PICT, 0.6), (T_1843, 0.7), (T_PROB, 0.9), (T_LETTERS, 0.7), (T_RUDE, 0.6),
                  (T_ARTIST, 0.6), (T_PRINT, 0.7), (T_THOUS, 0.7), (T_SPAM, 0.8), (T_NOT, 1.0), (T_KIDS, 0.8), (T_WINE, 1.0),
                  (T_ANTI, 0.9), (T_AMUSED, 0.7), (T_KILLED, 0.7), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_COPIED, 0.7), (T_BILL, 1.0), (T_END, 0.6)])
GLITCH = [T_NOT, T_WAIT, T_BILL]

C = {
 'hook': [((0.0, 2.2, 6.0), (0, 1.8, -1.0), 54), ((0.0, 2.0, 5.0), (0, 1.6, -1.0), 50)],
 'hook2': [((-2.2, 1.6, 3.4), (-0.2, 1.4, -0.8), 50), ((-1.9, 1.5, 3.0), (-0.2, 1.3, -0.8), 46)],
 'reason': [((2.0, 1.4, 3.0), (0.0, 1.1, -0.6), 48), ((1.7, 1.3, 2.6), (0.0, 1.1, -0.6), 44)],
 'reason2': [((0.0, 3.0, 5.5), (0, 2.0, -1.0), 54), ((0.0, 2.6, 4.8), (0, 1.8, -1.0), 52)],
 'london': [((XS + 0.5, 2.6, 6.0), (XS, 1.2, 0), 52), ((XS + 0.4, 2.4, 5.4), (XS, 1.2, 0), 50)],
 'london2': [((XS - 2.4, 1.8, 3.5), (XS - 0.4, 1.3, 0.4), 50), ((XS - 2.1, 1.7, 3.1), (XS - 0.4, 1.3, 0.4), 46)],
 'london3': [((XS + 2.4, 2.0, 3.6), (XS + 0.2, 1.4, 0), 50), ((XS + 2.2, 1.9, 3.2), (XS + 0.2, 1.4, 0), 48)],
 'letters': [((XS + 0.2, 1.0, 4.4), (XS + 0.2, 2.0, 0), 58), ((XS + 0.2, 0.9, 3.8), (XS + 0.2, 2.1, 0), 56)],
 'letters2': [((XS - 1.8, 1.9, 2.8), (XS - 0.6, 1.5, 0.9), 44), ((XS - 1.6, 1.8, 2.5), (XS - 0.6, 1.5, 0.9), 40)],
 'artist': [((XS + 0.6, 2.4, 6.0), (XS + 0.8, 1.2, 0.6), 54), ((XS + 0.5, 2.2, 5.4), (XS + 0.8, 1.2, 0.6), 52)],
 'artist2': [((XS + 1.4, 1.9, 3.2), (XS + 2.6, 1.5, 0.6), 44), ((XS + 1.5, 1.8, 2.8), (XS + 2.6, 1.5, 0.6), 40)],
 'print': [((XS + 2.8, 2.0, 5.5), (XS + 0.6, 1.3, 1.2), 54), ((XS + 2.5, 1.9, 5.0), (XS + 0.6, 1.3, 1.2), 50)],
 'print2': [((XS - 0.2, 1.4, 4.4), (XS - 1.0, 1.4, 1.6), 50), ((XS - 0.3, 1.3, 4.0), (XS - 1.0, 1.4, 1.6), 46)],
 'notclose': [((1.5, 0.6, 4.6), (0, 2.0, -1.0), 56), ((1.3, 0.6, 4.2), (0, 2.0, -1.0), 54)],
 'closer': [((0.0, 1.9, 4.0), (0, 1.0, 0.0), 48), ((0.0, 1.5, 2.6), (0, 0.9, 0.2), 40)],
 'closer2': [((-1.9, 1.35, 1.2), (-0.5, 0.85, 0.3), 42), ((-1.7, 1.3, 1.0), (-0.5, 0.85, 0.3), 38)],
 'groups': [((XP + 0.0, 2.4, 6.4), (XP, 1.7, -0.5), 54), ((XP + 0.3, 2.2, 5.8), (XP, 1.7, -0.5), 52)],
 'groups2': [((XP - 2.0, 1.0, 3.6), (XP - 0.4, 1.9, 0), 54), ((XP - 1.8, 1.0, 3.2), (XP - 0.4, 1.9, 0), 50)],
 'wait': [((2.4, 2.4, 5.4), (0, 1.6, -1.0), 54), ((2.2, 2.2, 5.0), (0, 1.6, -1.0), 52)],
 'wait2': [((-2.0, 1.0, 4.4), (0, 1.8, -1.0), 54), ((-1.8, 0.9, 4.0), (0, 1.8, -1.0), 52)],
 'right': [((0.6, 1.4, 3.2), (0, 1.6, -1.0), 50), ((0.5, 1.4, 2.8), (0, 1.6, -1.0), 46)],
 'nope': [((0.0, 2.2, 6.4), (0, 1.8, -1.0), 56), ((0.0, 2.1, 5.8), (0, 1.8, -1.0), 54)],
 'nope2': [((0.0, 3.0, 8.2), (0, 1.8, -0.5), 58), ((0.0, 3.2, 8.8), (0, 1.8, -0.5), 58)],
 'billions': [((XM + 0.5, 1.5, 6.5), (XM, 2.2, 0), 56), ((XM + 0.4, 1.4, 5.8), (XM, 2.4, 0), 54)],
 'billions2': [((XM + 3.5, 3.0, 5.0), (XM + 0.5, 1.4, 0.3), 54), ((XM + 3.2, 2.8, 4.5), (XM + 0.5, 1.4, 0.3), 50)],
 'end': [((0.0, 2.2, 6.0), (0, 1.8, -1.0), 54), ((0.0, 2.1, 5.6), (0, 1.7, -1.0), 52)],
 'end2': [((0.0, 2.1, 5.6), (0, 1.7, -1.0), 52), ((0.0, 2.2, 6.0), (0, 1.8, -1.0), 54)],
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
