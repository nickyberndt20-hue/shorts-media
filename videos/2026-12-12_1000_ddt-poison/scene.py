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

SENT_NAMES = ['hook', 'kids', 'camp', 'fix', 'notclose', 'ad', 'wait', 'right', 'nope', 'bro', 'food', 'book', 'ban', 'end']
EXTRA = [('hook2', wt(0, 'sold') - 0.06), ('kids2', wt(1, 'wallpaper') - 0.06), ('camp2', wt(2, 'malaria') - 0.06),
         ('fix2', wt(3, 'bugs') - 0.06), ('notclose2', wt(4, 'not') - 0.06), ('ad2', wt(5, 'ddt') - 0.06),
         ('wait2', wt(6, 'fine') - 0.06), ('nope2', wt(8, 'ad') - 0.06), ('bro2', wt(9, 'nursery') - 0.06),
         ('food2', wt(10, 'it') - 0.06), ('book2', wt(11, 'raised') - 0.06), ('ban2', wt(12, 'banned') - 0.06),
         ('end2', wt(13, 'ad') - 0.06)]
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

T_POISON = wt(0, 'poison'); T_SAFE = wt(0, 'safe'); T_KIDS = wt(1, 'kids'); T_WALLP = wt(1, 'wallpaper')
T_BUGS = wt(2, 'bugs'); T_MAL = wt(2, 'malaria'); T_DDT = wt(3, 'ddt'); T_DROP = wt(3, 'dropped'); T_NOT = wt(4, 'not')
T_AD = wt(5, 'ad'); T_GOOD = wt(5, 'good'); T_WAIT = wt(6, 'wait'); T_FINE = wt(6, 'fine'); T_RIGHT = wt(7, 'right')
T_NOPE = wt(8, 'nope'); T_RUB = wt(8, 'rub'); T_BRO = wt(9, 'bro'); T_NURS = wt(9, 'nursery'); T_AWAY = wt(10, 'away')
T_PILES = wt(10, 'piles'); T_FOOD = wt(10, 'food'); T_1962 = wt(11, '1962'); T_ALARM = wt(11, 'alarm'); T_1972 = wt(12, '1972')
T_BAN = wt(12, 'banned'); T_SAFE2 = wt(13, 'safe')
T_BALL = T_NOPE

XC, XS, XF, XB = 40.0, 80.0, -40.0, -80.0
ROOMBG = (0.2, 0.17, 0.14); CAMPBG = (0.62, 0.66, 0.6); SHOPBG = (0.18, 0.14, 0.1); FOODBG = (0.55, 0.7, 0.82); BOOKBG = (0.07, 0.07, 0.09)
CREAM = (0.95, 0.9, 0.78); WOOD = (0.5, 0.32, 0.16); DKWOOD = (0.3, 0.18, 0.09); SKIN = (0.9, 0.72, 0.6)
WHITE = (0.95, 0.95, 0.96); RED = (0.85, 0.12, 0.1); OLIVE = (0.33, 0.36, 0.2); GREEN = (0.3, 0.6, 0.3)
PAPER = (0.93, 0.85, 0.62); DOTA = (0.35, 0.6, 0.85); DOTB = (0.9, 0.45, 0.5); FOG_COL = (0.9, 0.92, 0.85)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('camp', 'fix'): return 'camp'
    if b in ('ad', 'ban', 'notclose'): return 'shop'
    if b == 'food': return 'food'
    if b == 'book': return 'book'
    return 'room'
def BG_FOR(t): return {'room': ROOMBG, 'camp': CAMPBG, 'shop': SHOPBG, 'food': FOODBG, 'book': BOOKBG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    c = {'room': 0.0, 'camp': XC, 'shop': XS, 'food': XF, 'book': XB}[l]
    return ((c, 1.2, 0), 7.0 if l in ('camp', 'food') else 5.0)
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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), hat=None, spray=False, arms=0.0, jaw=0.0, kid=False, lean=0.0, hair=(0.3, 0.2, 0.12)):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17) if not kid else (0.25, 0.3, 0.5)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.27, 0.38, 0.17)), coat, spec=0.3))
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.15 if not kid else 0.18)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(0.16, 0.12, 0.16) if not kid else S(0.19, 0.14, 0.19)), hair))
    if jaw > 0.3:   # open mouth
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, 0.14 if not kid else 0.17), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex*(1.2 if kid else 1), 1.67, 0.15 if not kid else 0.17), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    if hat == 'helmet':
        I.append(it(r, 'sph', M(Pm, T(0, 1.72, 0), S(0.2, 0.12, 0.2)), OLIVE))
    for sx in (-1, 1):
        if spray:
            hd = wp(Pm, (sx*0.12 + 0.05, 1.15, 0.38))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))
    if spray:   # hand pump sprayer ("flit gun"): tank in front, pump tube back to the hands
        pump = 0.08*math.sin(t*14)
        I.append(it(r, 'cyl', M(Pm, T(0.05, 1.2, 0.75), R((1, 0, 0), 1.5708), S(0.13, 0.32, 0.13)), (0.25, 0.55, 0.3), spec=0.8))
        I.append(it(r, 'cyl', M(Pm, T(0.05, 1.2, 0.3 + pump), R((1, 0, 0), 1.5708), S(0.035, 0.45, 0.035)), (0.75, 0.75, 0.78), spec=1.0))
        I.append(it(r, 'cyl', M(Pm, T(0.05, 1.2, 1.08), R((1, 0, 0), 1.5708), S(0.03, 0.06, 0.03)), (0.2, 0.2, 0.2)))
def nozzle(Pm): return wp(Pm, (0.05, 1.2, 1.12))

def pattern_wall(r, I, X, z, w, h, y0=0.0, cut=1.0, cols=(DOTA, DOTB)):
    """wallpaper: cream sheet + polka dots; cut<1 shows only the bottom part (unrolling)"""
    hh = h*cut
    if hh < 0.02: return
    I.append(it(r, 'box', M(T(X, y0 + hh/2, z), S(w, hh, 0.04)), PAPER))
    nx = int(w/0.45); ny = int(h/0.45)
    for i in range(nx):
        for j in range(ny):
            y = y0 + 0.25 + j*0.45
            if y > y0 + hh - 0.1: continue
            x = X - w/2 + 0.25 + i*0.45 + (0.22 if j % 2 else 0)
            if x > X + w/2 - 0.1: continue
            I.append(it(r, 'sph', M(T(x, y, z + 0.03), S(0.07, 0.07, 0.02)), cols[(i + j) % 2]))

def room(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(12, 0.1, 10)), WOOD, spec=0.3))
    I.append(it(r, 'box', M(T(0, 3, -3.1), S(12, 6, 0.1)), (0.55, 0.5, 0.42)))
    I.append(it(r, 'box', M(T(-3.2, 3, 0), S(0.1, 6, 10)), (0.5, 0.45, 0.38)))
    cut = 1.0
    if bn == 'bro': cut = 0.15 + 0.85*ease(ss(T_BRO, T_NURS + 0.5, t))   # a fresh roll unrolls
    pattern_wall(r, I, 0.0, -3.03, 6.0, 4.0, cut=cut)
    if bn == 'bro':
        y = 4.0*cut
        I.append(it(r, 'cyl', M(T(0, y + 0.1, -2.9), R((0, 0, 1), 1.5708), S(0.14, 6.1, 0.14)), PAPER))
    # bed + kid
    I.append(it(r, 'box', M(T(-0.7, 0.3, -2.1), S(1.3, 0.35, 2.0)), (0.85, 0.85, 0.9)))
    I.append(it(r, 'box', M(T(-0.7, 0.5, -1.9), S(1.25, 0.12, 1.5)), (0.75, 0.3, 0.3)))
    I.append(it(r, 'box', M(T(-0.7, 0.7, -3.0), S(1.4, 1.2, 0.1)), DKWOOD))
    jaw = 1.0 if bn in ('right', 'wait') and t > T_FINE else (0.7 if bn == 'bro' else 0.0)
    person(r, I, M(T(-0.7, 0.45, -2.0), S(0.62)), t, coat=(0.9, 0.75, 0.3), kid=True, jaw=jaw,
           arms=0.5 if bn in ('hook', 'end') else 0.0)
    # teddy
    I.append(it(r, 'sph', M(T(-0.2, 0.72, -2.4), S(0.14)), (0.6, 0.4, 0.2)))
    I.append(it(r, 'sph', M(T(-0.2, 0.92, -2.4), S(0.1)), (0.6, 0.4, 0.2)))
    # adult with sprayer (hook / end / kids)
    if bn in ('hook', 'end', 'kids', 'wait', 'right', 'nope'):
        lean = 0.15*math.sin(t*14) if bn in ('hook', 'end') else 0.0
        person(r, I, M(T(1.2, 0, 0.4), R((0, 1, 0), -2.55)), t, coat=(0.35, 0.3, 0.25), spray=True, lean=lean,
               jaw=1.0 if bn == 'right' else 0.0)
    # a little desk with a spray can
    I.append(it(r, 'box', M(T(2.0, 0.45, -2.2), S(0.9, 0.9, 0.7)), DKWOOD))
    I.append(it(r, 'cyl', M(T(2.0, 1.05, -2.2), S(0.1, 0.3, 0.1)), (0.9, 0.75, 0.2), spec=0.8))

def tent(r, I, x, z, s=1.0):
    for sgn in (-1, 1):
        I.append(it(r, 'box', M(T(x + sgn*0.55*s, 0.7*s, z), R((0, 0, 1), sgn*0.7), S(0.06, 1.75*s, 2.2*s)), OLIVE))
def camp(r, I, t, bn):
    X = XC
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 20)), (0.55, 0.5, 0.35), mat=5))
    for k, (x, z) in enumerate(((-2.5, -4), (0.5, -5.5), (3.5, -4.5), (-5, -7), (6, -7))):
        tent(r, I, X + x, z, 1.2)
    for k in range(6):   # palm-ish trees
        x = X - 8 + 3.2*k; z = -9 - (k % 2)
        I.append(it(r, 'cyl', M(T(x, 1.5, z), S(0.12, 3.0, 0.12)), (0.4, 0.3, 0.2)))
        I.append(it(r, 'sph', M(T(x, 3.2, z), S(0.9, 0.4, 0.9)), (0.25, 0.45, 0.2)))
    sick = bn == 'camp'
    for k, (x, z, yaw) in enumerate(((-1.0, -1.0, 0.3), (0.9, -0.6, -0.4))):
        scratch = 0.0
        person(r, I, M(T(X + x, 0, z), R((0, 1, 0), yaw)), t + k, coat=OLIVE, hat='helmet', arms=0.7 if sick else 0.0,
               jaw=0.0 if sick else 0.0)
    if bn == 'fix':
        person(r, I, M(T(X + 0.2, 0, 1.0), R((0, 1, 0), math.pi + 0.3)), t, coat=OLIVE, hat='helmet', spray=True,
               lean=0.12*math.sin(t*14))
        u = eob(ss(T_DDT - 0.1, T_DDT + 0.3, t))
        if u > 0.01:   # big DDT tin
            I.append(it(r, 'cyl', M(T(X + 1.6, 0.45*u, 0.2), S(0.35*u, 0.9*u, 0.35*u)), (0.9, 0.75, 0.2), spec=0.8))
            I.append(it(r, 'cyl', M(T(X + 1.6, 0.45*u, 0.2), S(0.36*u, 0.35*u, 0.36*u)), RED))

def shop(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.45, 0.35, 0.25), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.5, 0.4, 0.3)))
    # shelves with cans, powder boxes, wallpaper rolls
    tip = 0.0
    if bn == 'ban': tip = ss(T_BAN, T_BAN + 0.5, t)
    for row in range(3):
        y = 1.0 + 0.8*row
        I.append(it(r, 'box', M(T(X + 1.6, y - 0.05, -2.6), S(2.6, 0.06, 0.6)), DKWOOD))
        for k in range(6):
            x = X + 0.5 + 0.42*k
            m = M(T(x, y, -2.6), R((0, 0, 1), -1.4*tip*((k + row) % 2)), T(0, 0.16, 0))
            if row == 0:
                I.append(it(r, 'box', M(m, S(0.3, 0.32, 0.25)), (0.9, 0.9, 0.85)))
                I.append(it(r, 'box', M(m, T(0, 0, 0.13), S(0.22, 0.1, 0.01)), GREEN))
            elif row == 1:
                I.append(it(r, 'cyl', M(m, S(0.13, 0.32, 0.13)), (0.9, 0.75, 0.2), spec=0.8))
                I.append(it(r, 'cyl', M(m, S(0.135, 0.12, 0.135)), RED))
            else:
                I.append(it(r, 'cyl', M(m, R((0, 0, 1), 1.5708), S(0.12, 0.36, 0.12)), PAPER))
                I.append(it(r, 'sph', M(m, T(0, 0, 0.12), S(0.04, 0.04, 0.01)), DOTA if k % 2 else DOTB))
    # counter
    I.append(it(r, 'box', M(T(X - 0.2, 0.5, -0.6), S(2.6, 1.0, 0.8)), DKWOOD))
    I.append(it(r, 'cyl', M(T(X + 0.3, 1.15, -0.6), S(0.15, 0.3, 0.15)), (0.9, 0.75, 0.2), spec=0.8))
    person(r, I, M(T(X - 0.6, 0, -1.6)), t, coat=(0.9, 0.9, 0.9), arms=0.6 if bn == 'ad' else 0.0)
    # the big ad poster
    u = 1.0
    if bn == 'ad': u = eob(ss(T_AD - 0.15, T_AD + 0.25, t))
    if u > 0.01:
        P = M(T(X - 1.6, 3.4, -2.85), S(u))
        I.append(it(r, 'box', M(P, S(2.2, 2.6, 0.06)), CREAM))
        I.append(it(r, 'box', M(P, T(0, 1.05, 0.04), S(2.0, 0.3, 0.02)), RED))
        happy = 1.0 if bn == 'ad' else 0.4
        person(r, I, M(P, T(0, -1.15, 0.06), S(1.0, 1.0, 0.15)), t, coat=(0.3, 0.5, 0.8), arms=happy, jaw=0.8)
        I.append(it(r, 'cyl', M(P, T(0.65, -0.2, 0.08), S(0.18, 0.5, 0.05)), (0.9, 0.75, 0.2)))
    if bn == 'ban' and tip > 0.01:
        for a in (0.785, -0.785):
            I.append(it(r, 'box', M(T(X + 1.6, 1.8, -2.1), R((0, 0, 1), a), S(3.6*eob(tip) + 0.01, 0.3, 0.05)), (0.95, 0.1, 0.1), emis=0.5))

def creature(r, I, kind, Pm, t):
    if kind == 'bug':
        I.append(it(r, 'sph', M(Pm, S(0.12, 0.08, 0.2)), (0.15, 0.12, 0.1)))
        for sx in (-1, 1):
            I.append(it(r, 'sph', M(Pm, T(sx*0.12, 0.06, 0), R((0, 0, 1), sx*(0.4 + 0.4*math.sin(t*40))), S(0.14, 0.01, 0.07)), (0.85, 0.9, 1.0), alpha=0.6))
    elif kind == 'fish':
        I.append(it(r, 'sph', M(Pm, R((0, 1, 0), 0.25*math.sin(t*6)), S(0.5, 0.28, 0.16)), (0.9, 0.55, 0.2)))
        I.append(it(r, 'box', M(Pm, T(-0.5, 0, 0), R((0, 0, 1), 0.785), S(0.25, 0.25, 0.04)), (0.85, 0.45, 0.15)))
        I.append(it(r, 'sph', M(Pm, T(0.3, 0.08, 0.15), S(0.04)), (0.05, 0.05, 0.05)))
    else:   # bird (eagle-ish)
        I.append(it(r, 'sph', M(Pm, T(0, 0.5, 0), S(0.35, 0.45, 0.3)), (0.35, 0.22, 0.12)))
        I.append(it(r, 'sph', M(Pm, T(0, 1.05, 0.05), S(0.2)), WHITE))
        I.append(it(r, 'box', M(Pm, T(0, 1.02, 0.25), R((1, 0, 0), 0.6), S(0.07, 0.07, 0.15)), (0.95, 0.75, 0.1)))
        for sx in (-1, 1):
            I.append(it(r, 'sph', M(Pm, T(sx*0.35, 0.55, -0.05), R((0, 0, 1), sx*(0.3 + 0.2*math.sin(t*5))), S(0.12, 0.4, 0.25)), (0.3, 0.18, 0.1)))
            I.append(it(r, 'sph', M(Pm, T(sx*0.08, 1.1, 0.2), S(0.025)), (0.05, 0.05, 0.05)))
        I.append(it(r, 'cyl', M(Pm, T(0, 0.0, 0), S(0.06, 0.1, 0.06)), (0.95, 0.75, 0.1)))
def food(r, I, t, bn):
    X = XF
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 20)), (0.45, 0.6, 0.3)))
    I.append(it(r, 'box', M(T(X, 0.0, -4.0), S(30, 0.05, 5)), (0.25, 0.45, 0.7), spec=0.8))
    steps = [('bug', -1.8, 0.6), ('fish', 0.0, 1.2), ('bird', 1.8, 1.9)]
    grow = ss(st(10) + 0.2, T_PILES + 0.5, t)
    for k, (kind, x, h) in enumerate(steps):
        I.append(it(r, 'box', M(T(X + x, h/2, -0.5), S(1.1, h, 1.1)), (0.85, 0.82, 0.75)))
        sc_ = 1.3 if kind == 'bug' else (1.0 if kind == 'fish' else 1.05)
        creature(r, I, kind, M(T(X + x, h + (0.12 if kind == 'bug' else 0.3 if kind == 'fish' else 0.0), -0.5), S(sc_)), t)
        # poison dots inside: 2, 6, 18
        n = [2, 6, 18][k]
        shown = int(round(n*cl(grow*3 - k*0.8)))
        for j in range(shown):
            col = j % 3; row = j // 3
            I.append(it(r, 'sph', M(T(X + x - 0.3 + 0.3*col, h*0.15 + 0.22*row + 0.05, 0.1), S(0.1)), (0.95, 0.15, 0.1), emis=0.3))
    if False:
        for k in range(2):   # arrows: bug -> fish -> bird
            a = steps[k][1]; b = steps[k+1][1]
            I.append(it(r, 'cyl', seg((X + a + 0.4, steps[k][2] + 0.6, -0.5), (X + b - 0.45, steps[k+1][2] + 0.3, -0.5), 0.04), (1, 1, 1), emis=0.6))

def book(r, I, t, bn):
    X = XB
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.25, 0.2, 0.15)))
    I.append(it(r, 'box', M(T(X, 0.8, 0), S(3.2, 0.1, 1.8)), DKWOOD, spec=0.5))
    for x in (-1.4, 1.4):
        I.append(it(r, 'box', M(T(X + x, 0.4, 0), S(0.12, 0.8, 1.5)), DKWOOD))
    op = ease(ss(T_1962 - 0.3, T_1962 + 0.5, t))
    I.append(it(r, 'box', M(T(X + 0.5, 0.88, 0.1), S(1.0, 0.06, 1.3)), (0.95, 0.93, 0.85)))   # right pages
    cov = M(T(X, 0.9, 0.1), R((0, 0, 1), math.pi*op), T(0.5, 0, 0))
    I.append(it(r, 'box', M(cov, S(1.0, 0.05, 1.3)), (0.2, 0.5, 0.35)))   # green cover, swings open
    I.append(it(r, 'box', M(cov, T(0, 0.03, 0), S(0.6, 0.01, 0.3)), (0.95, 0.9, 0.6)))
    # alarm beacon
    on = t > T_ALARM - 0.1
    pulse = 0.5 + 0.5*math.sin(t*20) if on else 0.0
    I.append(it(r, 'cyl', M(T(X + 1.0, 0.85, -0.5), S(0.25, 0.1, 0.25)), (0.2, 0.2, 0.22)))
    I.append(it(r, 'sph', M(T(X + 1.0, 1.05, -0.5), S(0.22, 0.28, 0.22)), (0.95, 0.15 + 0.3*pulse, 0.1), emis=0.3 + 0.7*pulse))
    # a quiet bird on a branch (no birdsong = 'silent spring')
    I.append(it(r, 'cyl', seg((X - 2.5, 2.6, -2.0), (X - 0.4, 2.4, -2.0), 0.06), (0.35, 0.25, 0.15)))
    creature(r, I, 'bird', M(T(X - 1.2, 2.5, -2.0), S(0.5)), t*0.3)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'camp': camp(r, I, t, bn)
    elif l == 'shop': shop(r, I, t, bn)
    elif l == 'food': food(r, I, t, bn)
    elif l == 'book': book(r, I, t, bn)
    else: room(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
ADULT = M(T(1.2, 0, 0.4), R((0, 1, 0), -2.55))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    def fog(src, dirv, cnt, seed, rate=0.9):
        dirv = np.asarray(dirv, float)
        for j in range(cnt):
            sd = RNG[seed + j]; u = (t*rate + sd[0]) % 1.0
            spread = np.array([sd[1] - 0.5, sd[2] - 0.5, sd[3] - 0.5])*1.4*u
            p = np.asarray(src) + dirv*u*1.6 + spread*0.7
            c = 0.85 + 0.1*sd[4]
            out.append([*p, 0.04 + 0.16*u, c, c, c*0.9])
    def bugs(center, cnt, seed, t_drop=None, rad=1.6):
        for j in range(cnt):
            sd = RNG[seed + j]
            p = np.array(center) + np.array([rad*(sd[0] - 0.5)*2 + 0.2*math.sin(t*7 + sd[3]*9), 0.9*(sd[1] - 0.5)*2 + 0.15*math.sin(t*9 + sd[4]*9),
                                             rad*(sd[2] - 0.5) + 0.2*math.cos(t*8 + sd[5]*9)])
            if t_drop is not None:
                d = t - t_drop - sd[3]*0.5
                if d > 0: p[1] = max(0.03, p[1] - 4.9*d*d)
            out.append([*p, 0.035, 0.08, 0.07, 0.06])
    if l == 'room':
        if bn in ('hook', 'end'):
            fog(nozzle(ADULT), wp(ADULT, (0, 0, 1)) - wp(ADULT, (0, 0, 0)), 45, 0)
            bugs((-0.3, 1.6, -2.0), 30, 300, t_drop=(0.6 if bn == 'hook' else st(13) + 0.4), rad=1.4)
    if l == 'camp':
        if bn == 'camp':
            bugs((XC, 1.5, -0.5), 70, 500, rad=2.2)
        if bn == 'fix':
            Pm = M(T(XC + 0.2, 0, 1.0), R((0, 1, 0), math.pi + 0.3))
            fog(nozzle(Pm), wp(Pm, (0, 0, 1)) - wp(Pm, (0, 0, 0)), 90, 100)
            bugs((XC, 1.5, -0.8), 70, 500, t_drop=T_DDT - 0.2, rad=2.2)
    if l == 'book' and t > T_ALARM - 0.1:
        for j in range(16):   # alarm rays
            sd = RNG[900 + j]; ang = j/16*2*math.pi + t*2
            rr = 0.35 + ((t*2 + sd[0]) % 1.0)*0.6
            out.append([XB + 1.0 + rr*math.cos(ang), 1.05 + rr*math.sin(ang), -0.5, 0.04, 1.0, 0.3, 0.2])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(wall=np.array([0.9, 2.6, -3.0]), kid=np.array([-0.7, 1.5, -2.0]), swarm=np.array([XC + 0.3, 2.2, -0.5]),
                bird=np.array([XF + 1.8, 3.1, -0.5]), book=np.array([XB + 0.5, 1.0, 0.1]), poster=np.array([XS - 1.6, 4.4, -2.8]))

IMPACTS = sorted([(0.2, 1.0), (T_SAFE, 0.8), (T_WALLP, 0.9), (T_MAL, 0.8), (T_DDT, 1.0), (T_DROP, 0.7), (T_NOT, 0.9),
                  (T_GOOD, 0.9), (T_FINE, 0.6), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_RUB, 0.8), (T_NURS, 0.8), (T_PILES, 0.9),
                  (T_1962, 0.7), (T_ALARM, 0.8), (T_BAN, 1.0), (T_SAFE2, 0.6)])
GLITCH = [T_KIDS, T_WAIT, T_PILES, T_BAN]

C = {
 'hook': [((0.4, 2.2, 4.6), (-0.2, 1.4, -1.6), 56), ((0.3, 2.1, 4.0), (-0.3, 1.4, -1.6), 52)],
 'hook2': [((-0.2, 1.5, 1.2), (1.4, 1.3, -0.6), 50), ((-0.1, 1.5, 1.0), (1.4, 1.3, -0.6), 46)],
 'kids': [((0.6, 1.6, 1.2), (-0.7, 1.1, -2.2), 50), ((0.5, 1.5, 0.9), (-0.7, 1.1, -2.2), 46)],
 'kids2': [((0.3, 2.3, 1.8), (0.6, 2.2, -3.0), 54), ((0.2, 2.4, 1.4), (0.6, 2.3, -3.0), 50)],
 'camp': [((XC + 0.5, 2.6, 6.0), (XC, 1.3, -1.5), 56), ((XC + 0.4, 2.4, 5.4), (XC, 1.4, -1.5), 54)],
 'camp2': [((XC - 1.8, 1.7, 2.6), (XC - 0.6, 1.6, -0.8), 48), ((XC - 1.6, 1.7, 2.3), (XC - 0.6, 1.6, -0.8), 44)],
 'fix': [((XC + 2.6, 2.2, 4.6), (XC + 0.5, 1.2, -0.5), 54), ((XC + 2.4, 2.0, 4.2), (XC + 0.5, 1.2, -0.5), 52)],
 'fix2': [((XC - 0.6, 0.8, 3.4), (XC, 0.4, -0.8), 52), ((XC - 0.5, 0.7, 3.0), (XC, 0.3, -0.8), 48)],
 'notclose': [((XS + 1.6, 2.2, 3.4), (XS + 1.6, 1.7, -2.6), 52), ((XS + 1.6, 2.1, 3.0), (XS + 1.6, 1.7, -2.6), 50)],
 'notclose2': [((XS + 0.2, 1.6, 2.8), (XS + 1.6, 1.4, -2.6), 50), ((XS + 0.3, 1.5, 2.4), (XS + 1.6, 1.4, -2.6), 46)],
 'ad': [((XS - 0.4, 2.6, 4.4), (XS - 1.2, 2.4, -2.5), 56), ((XS - 0.5, 2.8, 3.8), (XS - 1.3, 2.8, -2.5), 52)],
 'ad2': [((XS - 1.6, 3.4, 2.4), (XS - 1.6, 3.3, -2.8), 50), ((XS - 1.6, 3.4, 2.0), (XS - 1.6, 3.4, -2.8), 46)],
 'wait': [((-0.2, 1.4, 0.4), (-0.7, 1.3, -2.0), 46), ((-0.25, 1.35, 0.1), (-0.7, 1.3, -2.0), 42)],
 'wait2': [((1.2, 2.0, 1.8), (0.0, 2.0, -3.0), 54), ((1.0, 2.0, 1.5), (0.0, 2.1, -3.0), 50)],
 'right': [((-0.7, 1.45, -0.6), (-0.7, 1.4, -2.0), 44), ((-0.7, 1.43, -0.75), (-0.7, 1.4, -2.0), 40)],
 'nope': [((0.8, 2.4, 3.6), (0.3, 1.6, -2.5), 56), ((0.7, 2.3, 3.2), (0.3, 1.6, -2.5), 54)],
 'nope2': [((0.8, 2.3, 0.2), (0.8, 2.3, -3.0), 48), ((0.75, 2.25, -0.1), (0.8, 2.2, -3.0), 44)],
 'bro': [((0.3, 2.0, 3.4), (0.0, 2.0, -3.0), 56), ((0.25, 2.0, 3.0), (0.0, 2.1, -3.0), 54)],
 'bro2': [((0.9, 1.3, 0.2), (-0.6, 1.2, -2.2), 48), ((0.8, 1.3, -0.1), (-0.6, 1.2, -2.2), 44)],
 'food': [((XF, 3.0, 9.6), (XF, 1.4, -0.5), 54), ((XF, 2.9, 8.8), (XF, 1.4, -0.5), 52)],
 'food2': [((XF + 0.6, 2.4, 5.0), (XF + 1.3, 1.9, -0.5), 54), ((XF + 0.7, 2.4, 4.5), (XF + 1.4, 1.9, -0.5), 50)],
 'book': [((XB + 0.4, 2.6, 3.0), (XB + 0.3, 0.9, -0.2), 54), ((XB + 0.35, 2.4, 2.6), (XB + 0.3, 0.9, -0.2), 50)],
 'book2': [((XB + 0.6, 1.7, 2.6), (XB + 0.6, 1.0, -0.4), 50), ((XB + 0.65, 1.6, 2.2), (XB + 0.7, 1.0, -0.4), 46)],
 'ban': [((XS + 0.4, 2.2, 4.2), (XS + 1.2, 1.7, -2.4), 54), ((XS + 0.5, 2.1, 3.8), (XS + 1.2, 1.7, -2.4), 52)],
 'ban2': [((XS + 1.6, 1.9, 2.6), (XS + 1.6, 1.8, -2.4), 52), ((XS + 1.6, 1.9, 2.4), (XS + 1.6, 1.8, -2.4), 50)],
 'end': [((0.4, 2.2, 4.6), (-0.2, 1.4, -1.6), 56), ((0.4, 2.2, 4.4), (-0.2, 1.4, -1.6), 56)],
 'end2': [((0.4, 2.2, 4.4), (-0.2, 1.4, -1.6), 56), ((0.4, 2.2, 4.6), (-0.2, 1.4, -1.6), 56)],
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
