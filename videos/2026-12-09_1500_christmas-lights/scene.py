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

SENT_NAMES = ['hook', 'candles', 'risk', 'edison', 'bulbs', 'spun', 'notclose', 'wired', 'rich', 'wait', 'nope', 'decades', 'end']
EXTRA = [('hook2', wt(0, 'lit') - 0.06), ('candles2', wt(1, 'dry') - 0.06), ('candles3', wt(1, 'indoors') - 0.06),
         ('risk2', wt(2, 'huge') - 0.06), ('edison2', wt(3, 'one') - 0.06), ('edison3', wt(3, 'electricity') - 0.06),
         ('bulbs2', wt(4, 'red') - 0.06), ('spun2', wt(5, 'spun') - 0.06), ('notclose2', wt(6, 'not') - 0.06),
         ('wired2', wt(7, 'wired') - 0.06), ('rich2', wt(8, '300') - 0.06), ('wait2', wt(9, 'later') - 0.06),
         ('nope2', wt(10, '1903') - 0.06), ('nope3', wt(10, '12') - 0.06), ('decades2', wt(11, 'candles') - 0.06),
         ('end2', wt(12, 'fire') - 0.06)]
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

T_FIRE0 = wt(0, 'fire'); T_LIT = wt(0, 'lit'); T_DRY = wt(1, 'dry'); T_INDOORS = wt(1, 'indoors'); T_HUGE = wt(2, 'huge'); T_RISK = wt(2, 'risk')
T_1882 = wt(3, '1882'); T_ELEC = wt(3, 'electricity'); T_EIGHTY = wt(4, 'eighty'); T_RED = wt(4, 'red'); T_BLUE = wt(4, 'blue')
T_SPUN = wt(5, 'spun'); T_NOT = wt(6, 'not'); T_EVERY = wt(7, 'every'); T_WIRED = wt(7, 'wired'); T_RICH = wt(8, 'rich')
T_300 = wt(8, '300'); T_WAIT = wt(9, 'wait'); T_CHEAP = wt(9, 'cheap'); T_NOPE = wt(10, 'nope'); T_1903 = wt(10, '1903')
T_12 = wt(10, '12'); T_KEPT = wt(11, 'kept'); T_DECADES = wt(11, 'decades'); T_WOULD = wt(12, 'would'); T_TREE = wt(12, 'tree')
T_BALL = T_NOPE

ROOMBG = (0.07, 0.05, 0.05); DARKBG = (0.03, 0.03, 0.05); SHOPBG = (0.09, 0.07, 0.06)
PINE = (0.12, 0.38, 0.2); WAX = (0.97, 0.94, 0.85); GOLD = (1.0, 0.82, 0.3)
ZE, ZW, ZS = 40.0, 80.0, 120.0   # 1882 parlour, wiring close-up, shop/price
def zone(b):
    if b in ('edison', 'bulbs', 'spun'): return ZE
    if b == 'wired': return ZW
    if b in ('rich', 'wait', 'nope'): return ZS
    return 0.0
def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b in ('edison', 'bulbs', 'spun', 'wired'): return DARKBG
    if b in ('rich', 'wait', 'nope'): return SHOPBG
    return ROOMBG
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
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('tcone', tcone())
    ring = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*np.pi, 40, endpoint=False)]
    r.mesh('ring', g.tube(ring, 0.16, n=10, closed=True))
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
def tier_pt(ti, v, a, out=0.02):
    y0, h, rr = TIERS[ti]; rad = rr*(1 - v) + out
    return np.array([rad*math.cos(a), y0 + h*v, rad*math.sin(a)])
CANDLES = [tier_pt(k % 4, 0.12 + 0.1*(k % 3), k*2.39, 0.0) for k in range(22)]
_BR = np.random.default_rng(5).random((80, 2))
BULBS = [(tier_pt(k % 4, 0.08 + 0.8*_BR[k, 0], _BR[k, 1]*2*math.pi, 0.03), [(0.95, 0.15, 0.12), (0.95, 0.95, 0.95), (0.2, 0.35, 0.95)][k % 3]) for k in range(80)]

def tree(r, I, C0, t, spin=0.0, mode='candles', fire=0.0, lit=1.0):
    B = M(T(*C0), R((0, 1, 0), spin))
    I.append(it(r, 'cyl', M(B, T(0, 0.25, 0), S(0.08, 0.3, 0.08)), (0.35, 0.22, 0.12)))
    for (y0, h, rr) in TIERS:
        I.append(it(r, 'tcone', M(B, T(0, y0, 0), S(rr, h, rr)), PINE, spec=0.15))
    I.append(it(r, 'ico', M(B, T(0, 2.33, 0), R((0, 0, 1), t*1.5), S(0.12)), GOLD, emis=0.6))
    if mode == 'candles':
        for k, p in enumerate(CANDLES):
            I.append(it(r, 'cyl', M(B, T(*p), S(0.035, 0.15, 0.035)), WAX, spec=0.3))
            fl = 0.75 + 0.25*math.sin(t*19 + k*2.1)
            big = 1.0 + (fire*3.5 if k in (3, 7, 11) else 0.0)
            I.append(it(r, 'sph', M(B, T(*(p + [0, 0.2, 0])), S(0.035*big, 0.075*fl*big, 0.035*big)), (1.0, 0.7, 0.2), emis=1.0, noshadow=True))
    else:
        for k, (p, c) in enumerate(BULBS):
            on = cl(lit*80 - k)
            I.append(it(r, 'sph', M(B, T(*p), S(0.035, 0.05, 0.035)), mix((0.25, 0.25, 0.27), c, on), emis=0.95*on, noshadow=True))
    if fire > 0:
        for k in range(14):
            a = k*2.4; v = 0.2 + 0.05*(k % 4)
            p = tier_pt(1 + k % 2, v, 0.6 + 0.35*math.sin(a), 0.05) + np.array([0, 0.1*math.sin(t*20 + k), 0])
            s_ = fire*(0.07 + 0.04*math.sin(t*25 + k*1.3))
            I.append(it(r, 'sph', M(B, T(*p), S(s_, s_*1.8, s_)), (1.0, 0.45 + 0.3*(k % 2), 0.1), emis=1.0, noshadow=True))

def room(r, I, t, Z=0.0):
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.38, 0.24, 0.14), spec=0.3))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.6), S(20, 5, 0.2)), (0.42, 0.2, 0.18)))
    I.append(it(r, 'box', M(T(0, 0.15, Z - 1.48), S(20, 0.3, 0.05)), (0.85, 0.8, 0.7)))
    I.append(it(r, 'box', M(T(-1.6, 1.9, Z - 1.48), S(0.9, 1.1, 0.04)), (0.05, 0.06, 0.15), spec=0.9))
    I.append(it(r, 'box', M(T(-1.6, 1.9, Z - 1.47), S(0.05, 1.1, 0.05)), (0.9, 0.88, 0.8)))
    I.append(it(r, 'box', M(T(-1.6, 1.9, Z - 1.47), S(0.9, 0.05, 0.05)), (0.9, 0.88, 0.8)))
    # curtains (dry fabric next to the tree)
    for sx in (-2.15, -1.05):
        I.append(it(r, 'box', M(T(sx, 1.9, Z - 1.4), S(0.25, 1.9, 0.08)), (0.6, 0.12, 0.12)))

def parlour(r, I, t):
    Z = ZE
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.25, 0.16, 0.1), spec=0.4))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.8), S(20, 5, 0.2)), (0.2, 0.17, 0.22)))
    b = base(shot_of(t)[1])
    spin = 0.0
    if b == 'spun': spin = (t - st(5))*2*math.pi*0.1*ss(st(5), T_SPUN, t)*6 + 0.0
    # rotating pedestal box
    I.append(it(r, 'box', M(T(0, 0.2, Z), R((0, 1, 0), spin), S(0.9, 0.4, 0.9)), (0.45, 0.3, 0.18), spec=0.4))
    lit = 0.0
    if b == 'edison': lit = ss(T_ELEC - 0.1, T_ELEC + 0.6, t)
    elif b in ('bulbs', 'spun'): lit = 1.0
    if b == 'bulbs':
        lit = 1.0
    tree(r, I, (0, 0.4, Z), t, spin=spin, mode='bulbs', lit=lit)
    # two wires from the pedestal to a generator box
    I.append(it(r, 'cyl', seg((0.45, 0.1, Z), (1.8, 0.05, Z - 0.6), 0.02), (0.1, 0.1, 0.1)))
    I.append(it(r, 'box', M(T(2.0, 0.35, Z - 0.7), S(0.6, 0.7, 0.5)), (0.25, 0.27, 0.3), spec=0.7))
    I.append(it(r, 'cyl', M(T(2.0, 0.5, Z - 0.44), R((1, 0, 0), math.pi/2), R((0, 1, 0), t*8), S(0.18, 0.04, 0.18)), (0.7, 0.55, 0.25), spec=1.0))
    if b == 'edison' and abs(t - T_ELEC - 0.1) < 0.35:
        for k in range(5):
            a = k*1.3 + t*30
            I.append(it(r, 'cyl', seg((1.8, 0.45, Z - 0.6), (1.8 + 0.35*math.cos(a), 0.45 + 0.35*math.sin(a), Z - 0.4), 0.012), (0.7, 0.85, 1.0), emis=1.0))

def wiring(r, I, t):
    Z = ZW
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.3, 0.2, 0.12), spec=0.3))
    b = base(shot_of(t)[1])
    # row of bulbs, each with two little wires that get twisted on one by one
    for k in range(6):
        x = -1.25 + k*0.5
        done = ss(T_EVERY + k*0.28, T_EVERY + k*0.28 + 0.25, t)
        c = [(0.95, 0.15, 0.12), (0.95, 0.95, 0.95), (0.2, 0.35, 0.95)][k % 3]
        I.append(it(r, 'sph', M(T(x, 0.55, Z), S(0.11, 0.16, 0.11)), mix((0.35, 0.35, 0.38), c, done), emis=0.9*done, noshadow=True))
        I.append(it(r, 'cyl', M(T(x, 0.33, Z), S(0.06, 0.1, 0.06)), (0.75, 0.7, 0.55), spec=1.0))
        for sx in (-1, 1):
            tw = done*0.08
            I.append(it(r, 'cyl', seg((x + sx*0.03, 0.34, Z), (x + sx*(0.2 - tw*2) + 0.25*(1 - done)*sx, 0.06, Z + 0.15*sx*(1 - done)), 0.012), (0.75, 0.45, 0.2), spec=1.0))
    I.append(it(r, 'cyl', seg((-1.6, 0.06, Z), (1.6, 0.06, Z), 0.015), (0.75, 0.45, 0.2)))
    # pliers / hand moving along the row
    hx = -1.25 + cl((t - T_EVERY)/1.7)*2.5
    I.append(it(r, 'sph', M(T(hx, 0.25 + 0.05*math.sin(t*18), Z + 0.35), S(0.2, 0.13, 0.17)), (0.85, 0.62, 0.48)))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg((hx + sx*0.04, 0.3, Z + 0.5), (hx + sx*0.02*(1 + math.sin(t*18)), 0.15, Z + 0.1), 0.025), (0.8, 0.2, 0.2), spec=0.6))

def shop(r, I, t):
    Z = ZS
    b = base(shot_of(t)[1]); n = shot_of(t)[1]
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.36, 0.25, 0.16)))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.5), S(20, 5, 0.2)), (0.3, 0.38, 0.3)))
    I.append(it(r, 'box', M(T(0, 0.45, Z), S(2.6, 0.9, 1.0)), (0.45, 0.28, 0.16), spec=0.4))
    if b == 'rich':
        # stacks of dollar bills grow next to a little lit tree
        tree(r, I, (-0.7, 0.9, Z - 0.1), t, mode='bulbs', lit=1.0)
        u = ss(T_RICH, T_300 + 0.4, t) + 0.6*ss(T_300, T_300 + 0.5, t)
        for k in range(int(30*u)):
            col_ = k//10; h = k % 10
            I.append(it(r, 'box', M(T(0.35 + col_*0.32, 0.93 + h*0.05, Z + 0.15), R((0, 1, 0), 0.1*math.sin(k)), S(0.28, 0.04, 0.14)), (0.45, 0.65, 0.42), spec=0.2))
        # top hat for "rich"
        I.append(it(r, 'cyl', M(T(0.9, 0.91, Z - 0.3), S(0.3, 0.02, 0.3)), (0.06, 0.06, 0.07), spec=0.6))
        I.append(it(r, 'cyl', M(T(0.9, 0.92, Z - 0.3), S(0.18, 0.35, 0.18)), (0.06, 0.06, 0.07), spec=0.6))
    else:
        # a boxed light set with a price tag
        I.append(it(r, 'box', M(T(0, 1.15, Z), R((0, 1, 0), 0.25), S(1.0, 0.5, 0.6)), (0.85, 0.75, 0.55), spec=0.2))
        for k in range(8):
            c = [(0.95, 0.15, 0.12), (0.95, 0.95, 0.95), (0.2, 0.35, 0.95)][k % 3]
            I.append(it(r, 'sph', M(T(-0.35 + k*0.1, 1.42, Z + 0.1 - 0.025*k), S(0.04, 0.06, 0.04)), c, emis=0.8, noshadow=True))
        tag = eob(ss(T_NOPE - 0.05, T_NOPE + 0.3, t)) if b == 'nope' else 0.0
        if tag > 0:
            sw = 0.2*math.sin(t*4)
            I.append(it(r, 'cyl', seg((0.55, 1.4, Z + 0.25), (0.75, 1.0 + 0.0*sw, Z + 0.35), 0.008), (0.9, 0.9, 0.9)))
            I.append(it(r, 'box', M(T(0.8, 0.85, Z + 0.37), R((0, 0, 1), sw), S(0.32*tag, 0.22*tag, 0.01)), (0.95, 0.9, 0.7)))
        if n == 'nope3':
            u = ss(T_12 - 0.05, T_12 + 0.8, t)
            for k in range(int(36*u)):
                col_ = k//12; h = k % 12
                I.append(it(r, 'box', M(T(-1.0 + col_*0.32, 0.93 + h*0.05, Z + 0.25), R((0, 1, 0), 0.1*math.sin(k)), S(0.28, 0.04, 0.14)), (0.45, 0.65, 0.42), spec=0.2))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('edison', 'bulbs', 'spun'): parlour(r, I, t); return I
    if bn == 'wired': wiring(r, I, t); return I
    if bn in ('rich', 'wait', 'nope'): shop(r, I, t); return I
    room(r, I, t)
    fire = 0.0
    if bn == 'risk': fire = 0.35 + 0.65*ss(T_HUGE - 0.2, T_RISK + 0.2, t)
    if bn in ('hook', 'end'): fire = 0.35
    tree(r, I, (0, 0, 0), t, mode='candles', fire=fire)
    if bn == 'notclose' and t > T_NOT - 0.05:
        I.clear(); parlour(r, I, t)
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 1.3, ZE + 1.0), R((0, 0, 1), sgn*0.785), S(1.4*sc2, 0.16*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    elif bn == 'notclose':
        I.clear(); parlour(r, I, t)
    return I

PS = np.random.default_rng(7).random((2000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'candles', 'risk', 'decades', 'end'):
        # smoke rising from candles
        cnt = 160 if bn == 'risk' else 40
        for kk in range(cnt):
            sd = PS[kk]
            u = (t*0.5 + sd[0]) % 1.0
            p = CANDLES[kk % len(CANDLES)] + np.array([(sd[1] - 0.5)*0.3*u, 0.2 + u*1.4, (sd[2] - 0.5)*0.3*u])
            g_ = 0.35 + 0.2*sd[3]
            g_ = g_ + 0.25
            out.append([p[0], p[1], p[2], 0.008 + 0.018*u, g_, g_, g_])
        if bn == 'risk':
            for kk in range(120):
                sd = PS[500 + kk]
                u = (t*1.2 + sd[0]) % 1.0
                p = np.array([0.3 + (sd[1] - 0.5)*0.8, 0.9 + u*1.8, 0.4 + (sd[2] - 0.5)*0.6])
                out.append([p[0], p[1], p[2], 0.012, 1.0, 0.6 + 0.3*sd[3], 0.15])
    if bn in ('edison', 'bulbs', 'spun', 'notclose'):
        for kk in range(60):
            sd = PS[800 + kk]
            x = (sd[0] - 0.5)*3 + 0.1*math.sin(t*0.4 + sd[3]*6); y = 0.3 + sd[1]*2.4; z = ZE + (sd[2] - 0.5)*2
            out.append([x, y, z, 0.008, 0.95, 0.85, 0.6])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(candle=np.array(CANDLES[0]) + np.array([0, 0.2, 0]), tree=np.array([0.0, 1.4, 0.3]), etree=np.array([0, 1.8, ZE + 0.3]),
                gen=np.array([2.0, 0.75, ZE - 0.7]), bulb=np.array([-0.25, 0.6, ZW]), cash=np.array([0.5, 1.3, ZS + 0.15]),
                lset=np.array([0.0, 1.45, ZS]), tag=np.array([0.8, 0.85, ZS + 0.37]))

IMPACTS = sorted([(0.2, 1.0), (T_FIRE0, 0.8), (T_DRY, 0.6), (T_INDOORS, 0.7), (T_RISK, 1.0), (T_1882, 0.8), (T_ELEC, 1.0),
                  (T_RED, 0.6), (T_SPUN, 0.9), (T_NOT, 0.9), (T_WIRED, 0.6), (T_300, 1.0), (T_CHEAP, 0.6), (T_NOPE, 1.0),
                  (T_12, 1.0), (T_DECADES, 0.7), (T_TREE, 0.7)])
GLITCH = [T_NOT, T_WAIT, T_DECADES - 0.05]

C = {
 'hook': [((0.5, 1.9, 3.4), (0.1, 1.3, 0), 46), ((0.4, 1.8, 3.0), (0.1, 1.3, 0), 42)],
 'hook2': [((1.3, 1.7, 2.4), (0.2, 1.2, 0.2), 44), ((1.2, 1.65, 2.2), (0.2, 1.2, 0.2), 40)],
 'candles': [((-0.9, 1.3, 2.2), (0.0, 1.0, 0.2), 50), ((-0.8, 1.25, 2.0), (0.0, 1.0, 0.2), 46)],
 'candles2': [((1.4, 2.0, 2.6), (0.0, 1.2, 0), 46), ((1.2, 1.9, 2.3), (0.0, 1.2, 0), 44)],
 'candles3': [((-0.3, 1.8, 4.6), (-0.8, 1.4, -0.5), 50), ((-0.2, 1.7, 4.2), (-0.8, 1.4, -0.5), 48)],
 'risk': [((0.8, 1.5, 2.6), (0.2, 1.2, 0), 46), ((0.7, 1.45, 2.3), (0.2, 1.2, 0), 42)],
 'risk2': [((0.6, 1.5, 2.6), (0.3, 1.25, 0.2), 44), ((0.6, 1.5, 2.3), (0.3, 1.3, 0.2), 40)],
 'edison': [((0.0, 1.8, ZE + 5.0), (0, 1.3, ZE), 46), ((0.1, 1.7, ZE + 4.6), (0, 1.3, ZE), 44)],
 'edison2': [((2.6, 1.0, ZE + 1.6), (1.9, 0.5, ZE - 0.6), 42), ((2.5, 0.95, ZE + 1.4), (1.9, 0.5, ZE - 0.6), 38)],
 'edison3': [((0.4, 1.7, ZE + 3.6), (0, 1.4, ZE), 46), ((0.3, 1.6, ZE + 3.2), (0, 1.4, ZE), 42)],
 'bulbs': [((1.3, 1.8, ZE + 3.0), (0.1, 1.3, ZE), 52), ((1.2, 1.75, ZE + 2.7), (0.1, 1.3, ZE), 48)],
 'bulbs2': [((-1.2, 2.2, ZE + 2.6), (0, 1.5, ZE), 44), ((-1.0, 2.1, ZE + 2.3), (0, 1.5, ZE), 40)],
 'spun': [((0.0, 1.3, ZE + 4.4), (0, 1.3, ZE), 46), ((0.0, 1.2, ZE + 4.0), (0, 1.3, ZE), 44)],
 'spun2': [((1.6, 0.7, ZE + 3.0), (0, 1.0, ZE), 46), ((1.4, 0.6, ZE + 2.7), (0, 1.0, ZE), 42)],
 'notclose': [((0, 2.0, ZE + 5.0), (0, 1.3, ZE), 50), ((0, 1.9, ZE + 4.6), (0, 1.3, ZE), 48)],
 'notclose2': [((0.6, 1.7, ZE + 4.4), (0, 1.3, ZE + 0.5), 50), ((0.5, 1.6, ZE + 4.0), (0, 1.3, ZE + 0.5), 48)],
 'wired': [((0.0, 1.2, ZW + 2.4), (0, 0.35, ZW), 46), ((0.2, 1.1, ZW + 2.2), (0, 0.35, ZW), 42)],
 'wired2': [((-0.3, 0.8, ZW + 1.8), (-0.2, 0.35, ZW), 42), ((-0.1, 0.75, ZW + 1.6), (0.1, 0.35, ZW), 38)],
 'rich': [((0.2, 1.6, ZS + 3.0), (0, 1.1, ZS), 46), ((0.3, 1.5, ZS + 2.7), (0.1, 1.1, ZS), 44)],
 'rich2': [((1.3, 1.4, ZS + 1.8), (0.6, 1.1, ZS + 0.1), 42), ((1.2, 1.35, ZS + 1.6), (0.6, 1.1, ZS + 0.1), 38)],
 'wait': [((0.0, 1.8, ZS + 3.2), (0, 1.2, ZS), 46), ((0.2, 1.7, ZS + 2.9), (0, 1.2, ZS), 44)],
 'wait2': [((-0.9, 1.6, ZS + 1.8), (0, 1.2, ZS), 42), ((-0.8, 1.55, ZS + 1.6), (0, 1.2, ZS), 38)],
 'nope': [((0.6, 1.5, ZS + 2.6), (0.3, 1.1, ZS), 44), ((0.5, 1.45, ZS + 2.4), (0.3, 1.1, ZS), 42)],
 'nope2': [((1.5, 1.3, ZS + 2.0), (0.6, 1.0, ZS + 0.3), 42), ((1.4, 1.25, ZS + 1.8), (0.6, 1.0, ZS + 0.3), 38)],
 'nope3': [((0.0, 1.8, ZS + 3.0), (-0.3, 1.0, ZS), 46), ((0.0, 1.9, ZS + 3.3), (-0.3, 1.0, ZS), 48)],
 'decades': [((-1.0, 1.6, 3.6), (0, 1.2, 0), 48), ((-0.8, 1.6, 3.2), (0, 1.2, 0), 44)],
 'decades2': [((1.4, 1.5, 2.6), (0.1, 1.1, 0.1), 50), ((1.3, 1.45, 2.4), (0.1, 1.1, 0.1), 46)],
 'end': [((1.2, 1.65, 2.2), (0.2, 1.2, 0.2), 40), ((0.6, 1.8, 2.8), (0.1, 1.3, 0), 42)],
 'end2': [((0.4, 1.8, 3.0), (0.1, 1.3, 0), 42), ((0.5, 1.9, 3.4), (0.1, 1.3, 0), 46)],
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
