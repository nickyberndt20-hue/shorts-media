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

SENT_NAMES = ['hook', 'vic', 'dull', 'lab', 'every', 'notclose', 'dust', 'damp', 'four', 'wait', 'nope', 'banned', 'end']
EXTRA = [('hook2', wt(0, 'poison') - 0.06), ('vic2', wt(1, 'enough') - 0.06), ('dull2', wt(2, 'faded') - 0.06),
         ('lab2', wt(3, 'arsenic') - 0.06), ('every2', wt(4, 'fake') - 0.06), ('every3', wt(4, 'green') - 0.06),
         ('dust2', wt(6, 'breathed') - 0.06), ('damp2', wt(7, 'gas') - 0.06), ('four2', wt(8, 'papered') - 0.06),
         ('wait2', wt(9, 'designers') - 0.06), ('nope2', wt(10, 'witch') - 0.06), ('banned2', wt(11, 'fashion') - 0.06),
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

T_POISON = wt(0, 'poison'); T_VIC = wt(1, 'victorians'); T_ENOUGH = wt(1, 'enough'); T_DULL = wt(2, 'dull'); T_FADED = wt(2, 'faded')
T_CHEM = wt(3, 'chemist'); T_BRIGHT = wt(3, 'bright'); T_ARSENIC = wt(3, 'arsenic'); T_WALLS = wt(4, 'walls'); T_DRESSES = wt(4, 'dresses')
T_FLOWERS = wt(4, 'flowers'); T_EVERY = wt(4, 'everywhere'); T_NOT = wt(5, 'not'); T_FLAKED = wt(6, 'flaked'); T_BREATH = wt(6, 'breathed')
T_DAMP = wt(7, 'damp'); T_GAS = wt(7, 'gas'); T_FOUR = wt(8, 'four'); T_PAPERED = wt(8, 'papered'); T_WAIT = wt(9, 'wait')
T_NOPE = wt(10, 'nope'); T_WITCH = wt(10, 'witch'); T_NEVER = wt(11, 'never'); T_FASHION = wt(11, 'fashion'); T_SLEEP = wt(12, 'sleep')
T_BALL = T_ARSENIC

XL = -60.0
ROOMBG = (0.06, 0.07, 0.06); LABBG = (0.05, 0.05, 0.08)
TOX = (0.18, 0.82, 0.3); DULL = (0.42, 0.46, 0.33); GREY = (0.5, 0.5, 0.45); CREAM = (0.92, 0.85, 0.7)
WOOD = (0.42, 0.26, 0.14); SKIN = (0.88, 0.7, 0.58); HAIRC = (0.3, 0.18, 0.1); NAVY = (0.2, 0.22, 0.35)

def BG_FOR(t): return LABBG if base(shot_of(t)[1]) == 'lab' else ROOMBG
def SHADOW_FOR(n, t):
    if base(n) == 'lab': return ((XL, 1.0, 0), 4.0)
    return ((0, 1.5, -0.5), 6.0)

def wall_col(t):
    b = base(shot_of(t)[1])
    if b in ('dull',): return mix(DULL, GREY, ss(T_FADED - 0.2, en(2), t))
    if b == 'vic': return TOX
    if b == 'every': return mix(DULL, TOX, ss(T_WALLS - 0.1, T_WALLS + 0.25, t))
    if b == 'banned': return mix(TOX, CREAM, ss(T_FASHION - 0.1, T_FASHION + 0.4, t))
    if b == 'four': return mix(TOX, (0.1, 0.3, 0.12), 0.5)
    return TOX
def dress_col(t):
    b = base(shot_of(t)[1])
    if b == 'dull': return (0.45, 0.35, 0.45)
    if b == 'every': return mix((0.45, 0.35, 0.45), TOX, ss(T_DRESSES - 0.1, T_DRESSES + 0.25, t))
    if b == 'banned': return mix(TOX, (0.55, 0.3, 0.45), ss(T_FASHION, T_FASHION + 0.5, t))
    return TOX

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

def lady(r, I, p, yaw, t, col, twirl=0.0, cough=0.0):
    Pm = M(T(*p), R((0, 1, 0), yaw + twirl), R((1, 0, 0), 0.25*cough*abs(math.sin(t*9))))
    for k, (y, rad) in enumerate(((0.12, 0.55), (0.4, 0.46), (0.68, 0.36), (0.9, 0.26))):
        I.append(it(r, 'cyl', M(Pm, T(0, y - 0.14, 0), S(rad, 0.3, rad*0.9)), col, spec=0.35))
    I.append(it(r, 'rb', M(Pm, T(0, 1.2, 0), S(0.2, 0.28, 0.14)), col, spec=0.35))
    I.append(it(r, 'sph', M(Pm, T(0, 1.62, 0.02), S(0.14)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.68, -0.04), S(0.15, 0.12, 0.15)), HAIRC))
    I.append(it(r, 'sph', M(Pm, T(0, 1.75, -0.16), S(0.09)), HAIRC))
    for sx in (-1, 1):
        sh_ = wp(Pm, (sx*0.22, 1.38, 0)); hd = wp(Pm, (sx*0.3, 1.0, 0.2)) if cough == 0 else wp(Pm, (sx*0.06, 1.55, 0.18))
        I.append(it(r, 'cyl', seg(sh_, hd, 0.05), col))
        I.append(it(r, 'sph', M(T(*hd), S(0.05)), SKIN))

def man(r, I, p, yaw, t, wave=0.0):
    Pm = M(T(*p), R((0, 1, 0), yaw))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.8, 0)), 0.07), (0.15, 0.15, 0.17)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.1, 0), S(0.25, 0.38, 0.16)), (0.25, 0.2, 0.3), spec=0.3))
    I.append(it(r, 'sph', M(Pm, T(0, 1.65, 0.02), S(0.15)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.55, 0.1), S(0.13, 0.1, 0.08)), (0.45, 0.3, 0.18)))  # beard
    I.append(it(r, 'cyl', M(Pm, T(0, 1.75, 0), S(0.16, 0.32, 0.16)), (0.08, 0.08, 0.09)))
    I.append(it(r, 'cyl', M(Pm, T(0, 1.75, 0), S(0.26, 0.02, 0.26)), (0.08, 0.08, 0.09)))
    I.append(it(r, 'cyl', seg(wp(Pm, (-0.25, 1.4, 0)), wp(Pm, (-0.32, 0.95, 0.1)), 0.05), (0.25, 0.2, 0.3)))
    hd = wp(Pm, (0.45 + 0.15*math.sin(t*14)*wave, 1.6 + 0.1*wave, 0.25))
    I.append(it(r, 'cyl', seg(wp(Pm, (0.25, 1.4, 0)), hd, 0.05), (0.25, 0.2, 0.3)))
    I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))

def room(r, I, t, candles=4, lights=1.0, gas=0.0, mold=0.0, flowers_u=1.0, flower_col=TOX):
    wc = wall_col(t); dark = tuple(np.array(wc)*0.55)
    glow = 0.12 + 0.08*math.sin(t*5) if wc == TOX else 0.0
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(9, 0.1, 8)), WOOD, spec=0.3))
    I.append(it(r, 'box', M(T(0, 1.8, -3), S(9, 3.6, 0.1)), wc, emis=glow, spec=0.2))
    I.append(it(r, 'box', M(T(-4, 1.8, 0), S(0.1, 3.6, 8)), wc, emis=glow, spec=0.2))
    for i in range(9):
        for j in range(5):
            if 2 <= i <= 4 and 1 <= j <= 3: continue   # window gap
            I.append(it(r, 'box', M(T(-3.6 + i*0.9, 0.5 + j*0.7, -2.94), R((0, 0, 1), 0.785), S(0.22, 0.22, 0.02)), dark, emis=glow*0.5))
    for i in range(8):
        for j in range(5):
            I.append(it(r, 'box', M(T(-3.94, 0.5 + j*0.7, -2.6 + i*0.9), R((1, 0, 0), 0.785), S(0.02, 0.22, 0.22)), dark, emis=glow*0.5))
    # window
    I.append(it(r, 'box', M(T(-1.35, 1.9, -2.96), S(1.6, 1.6, 0.03)), (0.55, 0.65, 0.8), emis=0.5*lights))
    for x in (-2.15, -1.35, -0.55):
        I.append(it(r, 'box', M(T(x, 1.9, -2.93), S(0.06, 1.7, 0.04)), (0.95, 0.95, 0.92)))
    I.append(it(r, 'box', M(T(-1.35, 1.9, -2.93), S(1.7, 0.06, 0.04)), (0.95, 0.95, 0.92)))
    # skirting + fireplace
    I.append(it(r, 'box', M(T(0, 0.1, -2.93), S(9, 0.2, 0.04)), (0.9, 0.88, 0.82)))
    I.append(it(r, 'box', M(T(-3.8, 0.6, 0.6), S(0.4, 1.2, 1.6)), (0.85, 0.82, 0.78)))
    I.append(it(r, 'box', M(T(-3.6, 0.4, 0.6), S(0.1, 0.7, 0.9)), (0.05, 0.04, 0.04)))
    # bed
    I.append(it(r, 'box', M(T(2.0, 0.35, -2.0), S(1.6, 0.4, 2.0)), (0.95, 0.93, 0.88)))
    I.append(it(r, 'box', M(T(2.0, 0.9, -2.9), S(1.7, 1.4, 0.12)), WOOD))
    for k in range(2):
        I.append(it(r, 'rb', M(T(1.65 + 0.7*k, 0.62, -2.6), S(0.3, 0.1, 0.18)), (1, 1, 1)))
    # side table + flowers + candles
    I.append(it(r, 'cyl', M(T(0.6, 0, -2.3), S(0.35, 0.75, 0.35)), WOOD))
    I.append(it(r, 'cyl', M(T(0.6, 0.75, -2.3), S(0.12, 0.25, 0.12)), (0.9, 0.9, 1.0), spec=1.0))
    for k in range(5):
        a = k*1.25; u = flowers_u
        tip = (0.6 + 0.22*math.cos(a), 1.3, -2.3 + 0.22*math.sin(a))
        I.append(it(r, 'cyl', seg((0.6, 0.95, -2.3), tip, 0.015), (0.2, 0.45, 0.2)))
        I.append(it(r, 'sph', M(T(*tip), S(0.09*eob(u) + 0.03)), flower_col, emis=0.1))
    for k in range(4):
        cp = (-2.8 + k*0.5, 1.25, 0.6 + (k % 2)*0.25)
        I.append(it(r, 'cyl', M(T(cp[0], 1.2, cp[2]), S(0.05, 0.25, 0.05)), (0.95, 0.93, 0.85)))
        if k < candles:
            fl = 0.85 + 0.15*math.sin(t*21 + k)
            I.append(it(r, 'sph', M(T(cp[0], 1.52, cp[2]), S(0.04, 0.08*fl, 0.04)), (1.0, 0.7, 0.25), emis=1.0, noshadow=True))
    if mold > 0:
        rng = np.random.default_rng(3)
        for k in range(14):
            x = -3.5 + rng.random()*7; y = 0.3 + rng.random()*2.8
            s_ = 0.25*eob(cl(mold*1.4 - k*0.05))
            if s_ > 0.01: I.append(it(r, 'sph', M(T(x, y, -2.92), S(s_, s_*0.8, 0.02)), (0.15, 0.18, 0.12)))
    if gas > 0:
        for k in range(9):
            ph = (t*0.3 + k/9) % 1.0
            p = (-3.0 + k*0.75, 0.4 + ph*3.0, -2.3 + 0.4*math.sin(k + t))
            I.append(it(r, 'sph', M(T(*p), S(0.5 + 0.5*ph)), (0.5, 0.95, 0.4), alpha=0.22*gas*(1 - ph), emis=0.3))

def lab(r, I, t):
    X = XL
    I.append(it(r, 'box', M(T(X, 0.8, 0), S(5, 0.1, 2)), WOOD, spec=0.3))
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.25, 0.2, 0.18)))
    I.append(it(r, 'box', M(T(X, 2.5, -1.5), S(10, 5, 0.1)), (0.3, 0.27, 0.25)))
    u = ss(T_ARSENIC - 0.1, T_ARSENIC + 0.3, t)
    liq = mix((0.4, 0.55, 0.85), TOX, u)
    I.append(it(r, 'sph', M(T(X, 1.25, 0), S(0.42)), (0.85, 0.92, 0.95), alpha=0.35, order=1))
    I.append(it(r, 'sph', M(T(X, 1.15, 0), S(0.34, 0.25, 0.34)), liq, emis=0.2 + 0.6*u))
    I.append(it(r, 'cyl', M(T(X, 1.55, 0), S(0.1, 0.5, 0.1)), (0.85, 0.92, 0.95), alpha=0.35, order=1))
    I.append(it(r, 'cyl', M(T(X, 0.85, 0), S(0.2, 0.06, 0.2)), (0.2, 0.2, 0.2)))
    fl = 0.8 + 0.2*math.sin(t*25)
    I.append(it(r, 'sph', M(T(X, 0.9, 0), S(0.06, 0.12*fl, 0.06)), (0.4, 0.6, 1.0), emis=1.0, noshadow=True))
    # jar of powder
    I.append(it(r, 'cyl', M(T(X + 1.1, 0.85, 0.2), S(0.25, 0.45, 0.25)), (0.9, 0.9, 0.95), alpha=0.4, order=1))
    I.append(it(r, 'cyl', M(T(X + 1.1, 0.85, 0.2), S(0.22, 0.3, 0.22)), (0.95, 0.95, 0.95)))
    for k in range(5):
        I.append(it(r, 'cyl', M(T(X - 1.6 + k*0.25, 0.85, -0.5), S(0.07, 0.4 + 0.1*(k % 2), 0.07)), [(0.8, 0.3, 0.2), (0.3, 0.5, 0.8), (0.8, 0.7, 0.2)][k % 3], alpha=0.7))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'lab': lab(r, I, t); return I
    kw = {}
    if bn == 'every': kw['flowers_u'] = ss(T_FLOWERS - 0.1, T_FLOWERS + 0.3, t); kw['flower_col'] = mix((0.85, 0.3, 0.4), TOX, ss(T_FLOWERS - 0.1, T_FLOWERS + 0.2, t))
    if bn == 'dull': kw['flower_col'] = (0.85, 0.3, 0.4)
    if bn == 'banned': kw['flower_col'] = mix(TOX, (0.85, 0.3, 0.4), ss(T_FASHION, T_FASHION + 0.4, t))
    if bn == 'damp': kw['mold'] = ss(st(7), T_GAS, t); kw['gas'] = ss(T_GAS - 0.4, T_GAS + 0.2, t)
    if bn == 'four':
        kw['candles'] = 4 - sum(1 for q in range(4) if t > T_FOUR + 0.2 + q*0.35); kw['lights'] = 0.4
    room(r, I, t, **kw)
    if bn in ('hook', 'vic', 'every', 'dust', 'end', 'dull', 'notclose', 'banned'):
        tw = 0.0
        if bn == 'vic': tw = 2*math.pi*ease(ss(st(1), en(1), t))
        cough = 1.0 if (bn == 'dust' and t > T_BREATH - 0.2) or bn == 'hook' and t > T_POISON else 0.0
        lady(r, I, (0.6, 0, -0.6), 0.5, t, dress_col(t), twirl=tw, cough=cough)
    if bn in ('nope', 'wait'):
        man(r, I, (0.4, 0, -0.8), 0.3, t, wave=1.0 if bn == 'nope' else 0.0)
    return I

RNG = np.random.default_rng(9).random((3000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'dust', 'end', 'notclose', 'nope'):
        amt = 1.0 if bn in ('hook', 'dust', 'end') else 0.5
        for j in range(int(420*amt)):
            sd = RNG[j]
            u = (t*0.25 + sd[0]) % 1.0
            # flakes peel off the back wall and drift toward the room
            p0 = np.array([-3.6 + sd[1]*7.2, 0.4 + sd[2]*3.0, -2.9])
            p = p0 + np.array([0.3*math.sin(t + sd[3]*9), -0.4*u, 3.2*u])
            if bn == 'dust' and t > T_BREATH - 0.3:
                head = np.array([0.6, 1.6, -0.4]); w = ss(0.3, 1.0, u)
                p = p*(1 - w) + head*w
            out.append([*p, 0.012 + 0.02*sd[4], 0.35, 0.95, 0.4])
    if bn == 'lab' and t > T_ARSENIC - 0.1:
        for j in range(300):
            sd = RNG[800 + j]
            u = cl((t - T_ARSENIC)*1.3 + sd[0]*0.15)
            d = np.array([sd[1] - 0.5, sd[2]*0.8 + 0.2, sd[3] - 0.5]); d /= np.linalg.norm(d)
            p = np.array([XL, 1.3, 0]) + d*u*3.0*(0.5 + sd[4])
            out.append([*p, 0.03, 0.3, 1.0, 0.4])
    if bn == 'lab':
        for j in range(40):
            sd = RNG[1200 + j]; u = (t*0.8 + sd[0]) % 1.0
            out.append([XL + (sd[1] - 0.5)*0.4, 1.2 + u*0.9, (sd[2] - 0.5)*0.4, 0.03*(1 - u) + 0.005, 0.9, 0.95, 1.0])
    if bn == 'damp':
        for j in range(60):
            sd = RNG[1400 + j]; u = (t*0.9 + sd[0]) % 1.0
            out.append([-3.5 + sd[1]*7, 3.5 - u*3.4, -2.85, 0.03, 0.6, 0.75, 0.95])
    if bn == 'nope' and t > T_WITCH - 0.1:
        for j in range(160):
            sd = RNG[1600 + j]
            a = sd[0]*6.28 + t*3; rr = 0.6 + 0.5*sd[1]
            out.append([0.4 + rr*math.cos(a), 1.0 + sd[2]*1.4 + 0.3*math.sin(t*4 + j), -0.8 + rr*math.sin(a), 0.025, 0.6, 0.3, 0.9])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(wall=np.array([-3.0, 2.0, -2.9]), dress=np.array([0.6, 0.6, -0.6]), flowers=np.array([0.6, 1.3, -2.3]),
                flask=np.array([XL, 1.3, 0]), man=np.array([0.4, 1.9, -0.8]), bed=np.array([2.0, 0.6, -2.2]))

IMPACTS = sorted([(0.2, 1.0), (T_POISON, 0.9), (T_ENOUGH, 0.6), (T_DULL, 0.6), (T_CHEM, 0.6), (T_ARSENIC, 1.0), (T_WALLS, 0.8),
                  (T_DRESSES, 0.7), (T_FLOWERS, 0.7), (T_NOT, 1.0), (T_FLAKED, 0.7), (T_GAS, 0.9), (T_FOUR, 0.6),
                  (T_NOPE, 0.9), (T_WITCH, 0.8), (T_NEVER, 0.9), (T_FASHION, 0.8), (T_SLEEP, 0.6)])
GLITCH = [T_NOT, T_WAIT, T_NEVER]

C = {
 'hook': [((2.6, 1.6, 3.6), (-0.6, 1.5, -2.4), 54), ((2.2, 1.6, 3.0), (-0.6, 1.5, -2.4), 50)],
 'hook2': [((-0.8, 1.9, -0.6), (-2.6, 1.6, -2.9), 48), ((-1.0, 1.9, -0.9), (-2.6, 1.6, -2.9), 44)],
 'vic': [((1.8, 1.4, 2.6), (0.5, 1.1, -0.8), 46), ((1.5, 1.3, 2.2), (0.5, 1.1, -0.8), 42)],
 'vic2': [((-1.6, 1.8, 2.4), (0.4, 1.3, -1.2), 50), ((-1.4, 1.7, 2.1), (0.4, 1.3, -1.2), 46)],
 'dull': [((2.8, 1.9, 3.8), (-0.6, 1.4, -2.4), 54), ((2.5, 1.8, 3.4), (-0.6, 1.4, -2.4), 52)],
 'dull2': [((-0.5, 1.5, 0.6), (-2.2, 1.4, -2.9), 48), ((-0.7, 1.5, 0.3), (-2.2, 1.4, -2.9), 44)],
 'lab': [((XL + 1.8, 1.6, 2.6), (XL, 1.1, 0), 46), ((XL + 1.4, 1.5, 2.1), (XL, 1.15, 0), 42)],
 'lab2': [((XL - 0.6, 1.7, 2.4), (XL, 1.3, 0), 48), ((XL - 0.8, 2.0, 3.0), (XL, 1.4, 0), 54)],
 'every': [((3.2, 2.2, 4.4), (-0.8, 1.3, -2.0), 56), ((2.8, 2.0, 4.0), (-0.8, 1.3, -2.0), 54)],
 'every2': [((1.4, 1.5, -0.6), (0.6, 1.2, -2.3), 46), ((1.3, 1.45, -0.8), (0.6, 1.2, -2.3), 40)],
 'every3': [((3.4, 2.8, 4.8), (-1.0, 1.2, -2.0), 58), ((3.0, 2.6, 4.4), (-1.0, 1.2, -2.0), 56)],
 'notclose': [((0.4, 0.4, 3.0), (-0.4, 1.8, -2.4), 54), ((0.3, 0.5, 2.6), (-0.4, 1.8, -2.4), 50)],
 'dust': [((-0.6, 1.8, 1.2), (-2.0, 1.8, -2.9), 48), ((-0.2, 1.7, 1.0), (-1.2, 1.7, -2.4), 46)],
 'dust2': [((1.4, 1.7, 0.9), (0.6, 1.55, -0.5), 42), ((1.3, 1.65, 0.7), (0.6, 1.55, -0.5), 36)],
 'damp': [((1.8, 1.8, 2.6), (-0.8, 1.6, -2.9), 52), ((1.5, 1.8, 2.2), (-0.8, 1.6, -2.9), 48)],
 'damp2': [((0.2, 0.8, 1.8), (-1.0, 2.0, -2.4), 54), ((0.1, 0.7, 1.5), (-1.0, 2.2, -2.4), 52)],
 'four': [((-0.8, 1.6, 3.0), (-2.6, 1.3, 0.8), 46), ((-0.9, 1.5, 2.6), (-2.6, 1.3, 0.8), 42)],
 'four2': [((3.6, 2.4, 3.2), (0.0, 1.2, -2.0), 56), ((3.3, 2.2, 2.9), (0.0, 1.2, -2.0), 54)],
 'wait': [((3.0, 2.0, 4.0), (0.0, 1.4, -1.5), 54), ((2.7, 1.9, 3.6), (0.0, 1.4, -1.5), 52)],
 'wait2': [((1.6, 1.7, 1.6), (0.4, 1.5, -0.8), 46), ((1.5, 1.7, 1.4), (0.4, 1.5, -0.8), 42)],
 'nope': [((1.9, 1.5, 1.8), (0.4, 1.5, -0.8), 48), ((1.7, 1.5, 1.5), (0.4, 1.5, -0.8), 44)],
 'nope2': [((-1.0, 1.0, 2.0), (0.4, 1.6, -0.8), 50), ((-0.8, 1.0, 1.7), (0.4, 1.6, -0.8), 46)],
 'banned': [((3.4, 2.4, 4.6), (-0.8, 1.4, -2.2), 58), ((3.0, 2.2, 4.2), (-0.8, 1.4, -2.2), 56)],
 'banned2': [((2.0, 1.6, 2.8), (-0.6, 1.4, -2.2), 52), ((1.7, 1.5, 2.4), (-0.6, 1.4, -2.2), 48)],
 'end': [((2.9, 1.7, 4.0), (-0.6, 1.5, -2.4), 56), ((2.6, 1.6, 3.6), (-0.6, 1.5, -2.4), 54)],
 'end2': [((2.6, 1.6, 3.6), (-0.6, 1.5, -2.4), 54), ((2.6, 1.6, 3.6), (-0.6, 1.5, -2.4), 54)],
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
FOG = (40.0, 200.0)
