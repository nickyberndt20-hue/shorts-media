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

SENT_NAMES = ['hook', 'xmark', 'fof', 'problem', 'loot', 'port', 'party', 'wait', 'right', 'nope', 'ny', 'trial', 'novel', 'verdict']
EXTRA = [('hook2', wt(0, 'treasure') - 0.06), ('xmark2', wt(1, 'spot') - 0.06), ('fof2', wt(2, 'gold') - 0.06),
         ('problem2', wt(3, 'most') - 0.06), ('loot2', wt(4, 'spices') - 0.06), ('loot3', wt(4, 'barrels') - 0.06),
         ('port2', wt(5, 'back') - 0.06), ('party2', wt(6, 'bro') - 0.06), ('wait2', wt(7, 'nobody') - 0.06),
         ('nope2', wt(9, 'captain') - 0.06), ('nope3', wt(9, '1699') - 0.06), ('ny2', wt(10, 'new') - 0.06),
         ('trial2', wt(11, 'evidence') - 0.06), ('novel2', wt(12, 'treasure') - 0.06), ('verdict2', wt(13, 'did') - 0.06)]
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

T_NEVER = wt(0, 'never'); T_TREAS = wt(0, 'treasure'); T_X = wt(1, 'x'); T_SPOT = wt(1, 'spot'); T_FACT = wt(2, 'fact')
T_GOLD2 = wt(2, 'gold'); T_PROB = wt(3, 'problem'); T_WASNT = wt(3, 'wasn'); T_CLOTH = wt(4, 'cloth'); T_SPICE = wt(4, 'spices')
T_BARREL = wt(4, 'barrels'); T_SPENT = wt(5, 'spent'); T_PORT = wt(5, 'port'); T_BRO = wt(6, 'bro'); T_WAIT = wt(7, 'wait')
T_RIGHT = wt(8, 'right'); T_NOPE = wt(9, 'nope'); T_KIDD = wt(9, 'captain'); T_1699 = wt(9, '1699'); T_TINY = wt(10, 'tiny')
T_NY = wt(10, 'new'); T_DUG = wt(11, 'dug'); T_EVID = wt(11, 'evidence'); T_NOVEL = wt(12, 'novel'); T_TI = wt(12, 'treasure')
T_FAKE = wt(13, 'fake'); T_FOOL = wt(13, 'did')
T_BALL = T_NOPE   # reveal: music breakdown drops into "Nope."

XP, XC, XB = -60.0, 60.0, 30.0
SKYBG = (0.55, 0.78, 0.95); PORTBG = (0.12, 0.08, 0.06); COURTBG = (0.1, 0.08, 0.07); BOOKBG = (0.08, 0.07, 0.1)
SEA = (0.08, 0.42, 0.62); SAND = (0.93, 0.8, 0.52); WOOD = (0.45, 0.27, 0.13); DKWOOD = (0.28, 0.16, 0.08)
GOLD = (1.0, 0.78, 0.18); SKIN = (0.88, 0.7, 0.58); REDX = (0.9, 0.12, 0.1); BLACK = (0.06, 0.06, 0.07)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('loot', 'port', 'party'): return 'port'
    if b == 'trial': return 'court'
    if b == 'novel': return 'book'
    return 'sea'
def BG_FOR(t):
    return {'sea': SKYBG, 'port': PORTBG, 'court': COURTBG, 'book': BOOKBG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    if l == 'port': return ((XP, 1.0, 0), 6.0)
    if l == 'court': return ((XC, 1.0, 0), 5.0)
    if l == 'book': return ((XB, 1.0, 0), 4.0)
    if base(n) == 'ny': return ((0, 0.5, -4), 14.0)
    if base(n) == 'fof': return ((3, 0.5, 2), 9.0)
    return ((0, 0.5, 0), 4.5)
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

CHEST = np.array([-0.3, 0.42, 0.4])
def chest(r, I, p, t, lid=1.0, gold=1.0, goldcol=GOLD, sink=0.0, yaw=0.3, s=1.0):
    Pm = M(T(p[0], p[1] - sink, p[2]), R((0, 1, 0), yaw), S(s))
    I.append(it(r, 'box', M(Pm, T(0, 0.25, 0), S(0.9, 0.5, 0.55)), WOOD, spec=0.3))
    for x in (-0.3, 0.3):
        I.append(it(r, 'box', M(Pm, T(x, 0.25, 0), S(0.08, 0.52, 0.57)), (0.55, 0.45, 0.2), spec=0.8))
    I.append(it(r, 'box', M(Pm, T(0, 0.33, 0.28), S(0.12, 0.14, 0.03)), GOLD, spec=0.9))
    ang = -1.9*lid
    Lm = M(Pm, T(0, 0.5, -0.275), R((1, 0, 0), ang), T(0, 0.08, 0.275))
    I.append(it(r, 'rb', M(Lm, S(0.46, 0.1, 0.29)), DKWOOD, spec=0.3))
    if gold > 0.01:
        I.append(it(r, 'rb', M(Pm, T(0, 0.5, 0), S(0.42*gold, 0.08*gold + 0.01, 0.25*gold)), goldcol, emis=0.35*gold if goldcol == GOLD else 0.0, spec=1.0))
        rng = np.random.default_rng(4)
        for k in range(9):
            q = rng.random(3)
            I.append(it(r, 'cyl', M(Pm, T(-0.3 + q[0]*0.6, 0.55, -0.15 + q[1]*0.3), R((1, 0, 0), 0.3 + q[2]), S(0.06*gold, 0.012, 0.06*gold)), goldcol, emis=0.2, spec=1.0))

def island(r, I, t, scale=1.0, pos=(0, 0, 0), palm=True):
    x0, y0, z0 = pos
    I.append(it(r, 'sph', M(T(x0, y0 - 0.6*scale, z0), S(3.2*scale, 1.0*scale, 2.8*scale)), SAND, spec=0.1))
    I.append(it(r, 'sph', M(T(x0, y0 - 0.7*scale, z0), S(3.6*scale, 0.8*scale, 3.2*scale)), (0.75, 0.7, 0.5), spec=0.1))
    if palm:
        sw = 0.05*math.sin(t*1.3)
        pts = [np.array([x0 + 1.3*scale, y0 + 0.3*scale, z0 - 0.9*scale])]
        for k in range(6):
            pts.append(pts[-1] + np.array([-0.12 + sw, 0.5, 0.05])*scale)
        for a_, b_ in zip(pts[:-1], pts[1:]):
            I.append(it(r, 'cyl', seg(a_, b_, 0.11*scale), (0.5, 0.36, 0.2)))
        top = pts[-1]
        for k in range(7):
            a = k*2*math.pi/7 + 0.2*math.sin(t*1.5 + k)
            I.append(it(r, 'rb', M(T(*top), R((0, 1, 0), a), R((0, 0, 1), -0.45), T(0.8*scale, 0, 0), S(0.85*scale, 0.04*scale, 0.22*scale)), (0.18, 0.55, 0.2)))
        for k in range(3):
            I.append(it(r, 'sph', M(T(*(top + np.array([0.15*math.cos(k*2.1), -0.15, 0.15*math.sin(k*2.1)])*scale)), S(0.12*scale)), (0.4, 0.28, 0.12)))

def xmark(r, I, t, glow=0.3, s=1.0):
    pulse = 1 + 0.08*math.sin(t*9)
    for a in (0.785, -0.785):
        I.append(it(r, 'box', M(T(0.9, 0.41, 0.5), R((0, 1, 0), a), S(1.1*s*pulse, 0.03, 0.18*s)), REDX, emis=glow))

def sea(r, I, t):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(400, 0.1, 400)), SEA, spec=0.9, shin=80.0))

def pirate(r, I, p, yaw, t, shirt=(0.75, 0.12, 0.12), jump=0.0, arms=0.0, mug=False, s=1.0):
    hop = jump*abs(math.sin(t*9))*0.35
    Pm = M(T(p[0], p[1] + hop, p[2]), R((0, 1, 0), yaw), S(s))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.75, 0)), 0.075*s), (0.2, 0.18, 0.25)))
        I.append(it(r, 'box', M(Pm, T(sx*0.1, 0.05, 0.05), S(0.14, 0.1, 0.24)), BLACK))
    I.append(it(r, 'rb', M(Pm, T(0, 1.08, 0), S(0.26, 0.36, 0.17)), shirt, spec=0.3))
    I.append(it(r, 'box', M(Pm, T(0, 0.82, 0), S(0.54, 0.08, 0.36)), BLACK))
    I.append(it(r, 'sph', M(Pm, T(0, 1.62, 0.02), S(0.16)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.52, 0.09), S(0.14, 0.1, 0.09)), (0.25, 0.15, 0.08)))   # beard
    I.append(it(r, 'box', M(Pm, T(0.07, 1.66, 0.15), S(0.08, 0.06, 0.02)), BLACK))             # eye patch
    I.append(it(r, 'cyl', M(Pm, T(0, 1.74, 0), S(0.3, 0.05, 0.26)), BLACK))
    I.append(it(r, 'cyl', M(Pm, T(0, 1.74, 0), S(0.17, 0.2, 0.17)), BLACK))
    I.append(it(r, 'box', M(Pm, T(0, 1.86, 0.15), S(0.1, 0.06, 0.02)), (0.95, 0.95, 0.95)))
    for sx in (-1, 1):
        lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
        hd = wp(Pm, (sx*0.42, 1.0 + 0.9*lift, 0.2))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.24, 1.38, 0)), hd, 0.055*s), shirt))
        I.append(it(r, 'sph', M(T(*hd), S(0.06*s)), SKIN))
        if mug and sx == 1:
            I.append(it(r, 'cyl', M(T(*hd), S(0.08*s, 0.16*s, 0.08*s)), (0.6, 0.4, 0.2)))

def ship(r, I, p, t, s=1.0):
    bob = 0.06*math.sin(t*2.2); roll = 0.05*math.sin(t*1.7)
    Pm = M(T(p[0], p[1] + bob, p[2]), R((0, 1, 0), -0.6), R((1, 0, 0), roll), S(s))
    I.append(it(r, 'rb', M(Pm, T(0, 0.35, 0), S(0.9, 0.45, 2.4)), DKWOOD, spec=0.3))
    I.append(it(r, 'box', M(Pm, T(0, 0.78, 0), S(1.5, 0.06, 4.2)), WOOD))
    I.append(it(r, 'box', M(Pm, T(0, 1.05, -1.8), S(1.5, 0.5, 0.8)), DKWOOD))
    for z, h in ((0.9, 3.4), (-0.5, 3.9)):
        I.append(it(r, 'cyl', M(Pm, T(0, 0.8, z), S(0.07, h, 0.07)), DKWOOD))
        for k, w in enumerate((1.7, 1.4)):
            I.append(it(r, 'rb', M(Pm, T(0, 1.9 + k*1.1, z + 0.12), S(w*0.5, 0.45, 0.07)), (0.95, 0.93, 0.85)))
    fl = M(Pm, T(0, 4.6, -0.5))
    I.append(it(r, 'box', M(fl, T(0, 0, -0.35 + 0.02*math.sin(t*8)), S(0.04, 0.4, 0.7)), BLACK))
    I.append(it(r, 'sph', M(fl, T(0.03, 0.05, -0.35), S(0.02, 0.09, 0.09)), (0.95, 0.95, 0.95)))

def port(r, I, t, bn):
    X = XP
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(16, 0.1, 12)), (0.35, 0.22, 0.12), spec=0.3))
    I.append(it(r, 'box', M(T(X, 2.5, -3.5), S(16, 5, 0.2)), (0.3, 0.2, 0.13)))
    for i in range(8):
        I.append(it(r, 'box', M(T(X - 7 + 2*i, 2.5, -3.35), S(0.12, 5, 0.1)), (0.22, 0.13, 0.07)))
    for k in range(4):   # lanterns
        fl = 0.85 + 0.15*math.sin(t*13 + k)
        I.append(it(r, 'sph', M(T(X - 4.5 + 3*k, 3.2, -3.2), S(0.16*fl)), (1.0, 0.75, 0.35), emis=1.0, noshadow=True))
    if bn == 'loot':
        u1 = ss(T_CLOTH - 0.05, T_CLOTH + 0.3, t); u2 = ss(T_SPICE - 0.05, T_SPICE + 0.3, t); u3 = ss(T_BARREL - 0.05, T_BARREL + 0.3, t)
        cols = [(0.75, 0.15, 0.35), (0.2, 0.35, 0.8), (0.9, 0.75, 0.2), (0.25, 0.6, 0.35)]
        for k in range(4):     # cloth rolls
            s_ = eob(cl(u1*1.3 - k*0.1))
            if s_ > 0.01: I.append(it(r, 'cyl', M(T(X - 1.75 + 0.42*(k % 2), 0, -0.2 + 0.4*(k // 2)), S(0.22*s_, 1.0*s_, 0.22*s_)), cols[k], spec=0.3))
        for k in range(3):     # spice sacks
            s_ = eob(cl(u2*1.3 - k*0.1))
            if s_ > 0.01:
                I.append(it(r, 'sph', M(T(X - 0.45 + 0.5*k, 0.35*s_, 0.2 + 0.2*(k % 2)), S(0.32*s_, 0.4*s_, 0.3*s_)), (0.75, 0.62, 0.42)))
                I.append(it(r, 'sph', M(T(X - 0.45 + 0.5*k, 0.72*s_, 0.2 + 0.2*(k % 2)), S(0.22*s_, 0.08*s_, 0.2*s_)), [(0.85, 0.35, 0.1), (0.9, 0.7, 0.1), (0.5, 0.25, 0.1)][k]))
        for k in range(3):     # wine barrels
            s_ = eob(cl(u3*1.3 - k*0.1))
            if s_ > 0.01:
                bx = X + 1.1 + 0.75*k; by = 0.0 if k < 2 else 0.95; bxx = X + 1.47 if k == 2 else bx
                I.append(it(r, 'cyl', M(T(bxx, by, -0.1), S(0.36*s_, 0.9*s_, 0.36*s_)), (0.5, 0.3, 0.15), spec=0.3))
                for yy in (0.15, 0.75):
                    I.append(it(r, 'cyl', M(T(bxx, by + yy*s_, -0.1), S(0.375*s_, 0.05*s_, 0.375*s_)), (0.25, 0.25, 0.28), spec=0.7))
    else:
        # tavern table, pirates spending
        I.append(it(r, 'box', M(T(X, 0.8, 0), S(3.2, 0.12, 1.2)), WOOD, spec=0.3))
        for x in (-1.4, 1.4):
            I.append(it(r, 'box', M(T(X + x, 0.4, 0), S(0.12, 0.8, 1.0)), DKWOOD))
        for k in range(4):
            I.append(it(r, 'cyl', M(T(X - 1.1 + 0.7*k, 0.86, 0.2 - 0.3*(k % 2)), S(0.1, 0.22, 0.1)), (0.6, 0.4, 0.2)))
        jump = 1.0 if bn == 'party' else 0.0
        arms = 1.0 if (bn == 'party' or t > T_SPENT) else 0.2
        if bn == 'party' and t > T_BRO: jump = 1.6
        pirate(r, I, (X - 1.6, 0, 1.0), 0.4, t, jump=jump, arms=arms, mug=True)
        pirate(r, I, (X + 1.6, 0, 1.0), -0.4, t + 0.4, shirt=(0.2, 0.3, 0.7), jump=jump, arms=arms, mug=True)
        pirate(r, I, (X, 0, -1.2), 0.0, t + 0.9, shirt=(0.9, 0.85, 0.75), jump=jump, arms=arms)
        # coin pouch on the table
        I.append(it(r, 'sph', M(T(X, 1.05, 0), S(0.25, 0.22, 0.25)), (0.5, 0.35, 0.2)))

def court(r, I, t):
    X = XC
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.13), spec=0.3))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.42, 0.3, 0.2)))
    for i in range(7):
        I.append(it(r, 'box', M(T(X - 6 + 2*i, 3, -2.85), S(0.25, 6, 0.15)), (0.32, 0.22, 0.14)))
    I.append(it(r, 'box', M(T(X, 1.0, -2.0), S(4.0, 2.0, 1.0)), DKWOOD, spec=0.3))   # judge's bench
    I.append(it(r, 'box', M(T(X, 2.05, -2.0), S(4.2, 0.1, 1.1)), WOOD))
    gv = ss(T_EVID - 0.25, T_EVID, t)*(1 - ss(T_EVID + 0.05, T_EVID + 0.4, t))
    gp = M(T(X + 1.2, 2.3, -1.9), R((0, 0, 1), 0.9*gv))
    I.append(it(r, 'cyl', M(gp, T(0.3, 0, 0), R((0, 0, 1), 1.5708), S(0.03, 0.5, 0.03)), DKWOOD))
    I.append(it(r, 'cyl', M(gp, T(0, 0, 0), R((1, 0, 0), 1.5708), T(0, -0.13, 0), S(0.09, 0.26, 0.09)), DKWOOD))
    I.append(it(r, 'box', M(T(X, 0.7, 0.4), S(2.6, 0.1, 1.2)), WOOD, spec=0.3))      # evidence table
    for x in (-1.1, 1.1):
        I.append(it(r, 'box', M(T(X + x, 0.35, 0.4), S(0.1, 0.7, 1.0)), DKWOOD))
    sand = 1 - ss(T_DUG - 0.1, T_DUG + 0.6, t)
    chest(r, I, (X, 0.75, 0.4), t, lid=ss(T_EVID, T_EVID + 0.4, t), yaw=0.0, s=1.1)
    if sand > 0.01:
        I.append(it(r, 'sph', M(T(X, 0.95, 0.4), S(0.7*sand, 0.35*sand, 0.45*sand)), SAND))

def book(r, I, t):
    X = XB
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(10, 0.1, 8)), (0.28, 0.17, 0.1), spec=0.3))
    op = ss(st(12) - 0.05, T_TI, t)
    I.append(it(r, 'box', M(T(X, 0.06, 0), S(2.8, 0.05, 1.9)), (0.45, 0.1, 0.1)))
    I.append(it(r, 'box', M(T(X - 0.7, 0.12, 0), S(1.35, 0.08, 1.8)), (0.95, 0.9, 0.75)))
    # right half pages + cover swing open from closed (lying on the left half)
    a = math.pi*(1 - op)
    Hm = M(T(X, 0.16, 0), R((0, 0, 1), a))
    I.append(it(r, 'box', M(Hm, T(0.7, 0, 0), S(1.35, 0.08, 1.8)), (0.95, 0.9, 0.75)))
    I.append(it(r, 'box', M(Hm, T(0.7, -0.05, 0), S(1.4, 0.04, 1.9)), (0.45, 0.1, 0.1)))
    if op > 0.6:
        u = ss(0.6, 1.0, op)
        # a treasure map drawn on the right page
        I.append(it(r, 'rb', M(T(X + 0.75, 0.2, 0), S(0.45*u, 0.01, 0.35*u)), SAND))
        for aa in (0.785, -0.785):
            I.append(it(r, 'box', M(T(X + 0.85, 0.22, 0.1), R((0, 1, 0), aa), S(0.35*u, 0.01, 0.07*u)), REDX, emis=0.5))
        for k in range(5):
            I.append(it(r, 'box', M(T(X - 0.7, 0.17, -0.6 + 0.3*k), S(1.0, 0.005, 0.05)), (0.3, 0.25, 0.2)))

def city(r, I, t):
    rng = np.random.default_rng(7)
    for k in range(26):
        q = rng.random(3)
        h = 1.5 + 6*q[0]
        x = -16 + k*1.3; z = -20 - 3*q[1]
        I.append(it(r, 'box', M(T(x, h/2, z), S(1.1, h, 1.1)), mix((0.45, 0.5, 0.6), (0.7, 0.72, 0.78), q[2]), mat=6, win=(0.12, 0.17, 2.0)))
    I.append(it(r, 'box', M(T(0, 0.1, -22), S(50, 0.3, 6)), (0.4, 0.45, 0.35)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'port': port(r, I, t, bn); return I
    if l == 'court': court(r, I, t); return I
    if l == 'book': book(r, I, t); return I
    sea(r, I, t)
    if bn == 'ny':
        island(r, I, t, scale=0.8, pos=(0, 0, -4))
        chest(r, I, CHEST + np.array([0, -0.1, -4]), t, lid=0.0, gold=0.0, s=0.9)
        city(r, I, t)
        return I
    island(r, I, t)
    if bn in ('hook', 'verdict', 'problem'):
        lid = 1.0
        gold = 1.0
        gcol = GOLD
        if bn == 'hook':
            gold = 1.0 - 0.85*ss(T_NEVER, T_NEVER + 0.5, t)
            lid = 1.0 - 0.0
        if bn == 'problem': gcol = mix(GOLD, (0.55, 0.5, 0.45), ss(T_WASNT - 0.1, T_WASNT + 0.3, t))
        if bn == 'verdict':
            gold = 1.0 - 0.85*ss(T_FOOL - 0.2, T_FOOL + 0.4, t)
        chest(r, I, CHEST, t, lid=lid, gold=gold, goldcol=gcol)
    if bn in ('xmark', 'wait', 'right', 'nope'):
        xmark(r, I, t, glow=0.6 if bn == 'xmark' else 0.3, s=1.0 + 0.3*(bn == 'xmark')*ss(T_X, T_X + 0.3, t))
    if bn == 'nope':
        sink = 0.75*ss(T_KIDD, T_1699 + 0.4, t)
        chest(r, I, CHEST + np.array([1.2, 0, 0.1]), t, lid=0.0, gold=0.0, sink=sink)
        dig = abs(math.sin(t*7))
        sp = np.array([0.6, 0.45 + 0.4*dig, 0.9])
        I.append(it(r, 'cyl', seg(sp, sp + np.array([0.3, 1.3, 0.2]), 0.035), WOOD))
        I.append(it(r, 'box', M(T(*sp), R((0, 0, 1), 0.2), S(0.28, 0.32, 0.04)), (0.6, 0.6, 0.65), spec=0.9))
        I.append(it(r, 'sph', M(T(1.0, 0.35, 0.6), S(0.5*ss(T_KIDD, T_1699 + 0.4, t) + 0.05, 0.25, 0.4)), SAND))
    if bn == 'fof':
        ship(r, I, (4.8 - 1.2*ease((t - st(2))/2.4), 0, -2.0), t, s=1.0)
        chest(r, I, CHEST, t, lid=ss(T_GOLD2 - 0.1, T_GOLD2 + 0.3, t), gold=ss(T_GOLD2 - 0.1, T_GOLD2 + 0.3, t))
        pirate(r, I, (0.9, 0.3, 0.9), -0.6, t, arms=ss(T_GOLD2, T_GOLD2 + 0.2, t), s=0.9)
    if bn in ('wait', 'right'):
        pirate(r, I, (-0.6, 0.35, 0.2), 0.6, t, arms=0.0 if bn == 'wait' else 1.0, s=0.9)
    if bn == 'xmark':
        ship(r, I, (7, 0, -4), t, s=0.9)
    return I

RNG = np.random.default_rng(9).random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    def burst(t0, center, cnt, speed=3.0, life=1.4, seed=0):
        if t < t0: return
        dt = t - t0
        if dt > life: return
        for j in range(cnt):
            sd = RNG[seed + j]
            v = np.array([(sd[0]-0.5)*speed, 3.5 + sd[1]*3.0, (sd[2]-0.5)*speed])
            p = np.array(center) + v*dt + np.array([0, -4.9*dt*dt, 0])
            if p[1] < 0.3: continue
            out.append([*p, 0.04 + 0.03*sd[3], 1.0, 0.8, 0.2])
    if bn == 'hook':
        burst(0.0, CHEST + np.array([0, 0.6, 0]), 160, seed=0)
        burst(T_TREAS - 0.1, CHEST + np.array([0, 0.6, 0]), 120, seed=300, speed=4)
    if bn == 'verdict':
        burst(st(13) - 0.1, CHEST + np.array([0, 0.6, 0]), 160, seed=0)
    if bn == 'fof':
        burst(T_GOLD2, CHEST + np.array([0, 0.6, 0]), 120, seed=600)
    if bn in ('port', 'party'):
        t0 = T_SPENT if bn == 'port' else st(6)
        for j in range(200):
            sd = RNG[900 + j]
            u = ((t - t0)*0.9 + sd[0]) % 1.0
            if t < t0: continue
            ang = sd[1]*6.28
            p = np.array([XP + math.cos(ang)*3.0*u, 1.1 + 4*u - 5*u*u + sd[2]*0.3, math.sin(ang)*2.0*u])
            out.append([*p, 0.04, 1.0, 0.8, 0.2])
    if bn == 'xmark':
        for j in range(60):
            sd = RNG[1500 + j]; u = (t*0.7 + sd[0]) % 1.0
            out.append([0.9 + (sd[1]-0.5)*1.4, 0.45 + u*1.2, 0.5 + (sd[2]-0.5)*1.4, 0.03*(1-u) + 0.01, 1.0, 0.4, 0.3])
    if bn == 'trial' and t > T_EVID:
        burst(T_EVID, (XC, 1.4, 0.4), 120, seed=1700, speed=2.5)
    if bn == 'novel' and t > T_TI:
        for j in range(120):
            sd = RNG[2000 + j]; u = ((t - T_TI)*0.6 + sd[0]) % 1.0
            out.append([XB + (sd[1]-0.5)*3, 0.3 + u*2.5, (sd[2]-0.5)*2, 0.02 + 0.02*sd[3], 1.0, 0.85, 0.4])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(chest=CHEST + np.array([0, 0.6, 0]), x=np.array([0.9, 0.45, 0.5]),
                cloth=np.array([XP - 1.55, 1.0, 0.0]), spice=np.array([XP + 0.05, 0.8, 0.3]), barrel=np.array([XP + 1.47, 1.9, -0.1]),
                islet=np.array([0, 0.5, -4]), city=np.array([0, 5.5, -21]), book=np.array([XB + 0.8, 0.2, 0]))

IMPACTS = sorted([(0.2, 1.0), (T_NEVER, 0.9), (T_X, 0.8), (T_FACT, 0.7), (T_GOLD2, 0.7), (T_WASNT, 0.9), (T_CLOTH, 0.6), (T_SPICE, 0.6),
                  (T_BARREL, 0.7), (T_SPENT, 0.8), (T_BRO, 0.8), (T_WAIT, 0.7), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_1699, 0.7),
                  (T_TINY, 0.6), (T_EVID, 1.0), (T_TI, 0.8), (T_FAKE, 1.0), (T_FOOL, 0.6)])
GLITCH = [T_PROB, T_WAIT, T_FAKE]

C = {
 'hook': [((1.6, 1.6, 3.0), (-0.3, 0.8, 0.3), 46), ((1.3, 1.45, 2.5), (-0.3, 0.8, 0.3), 42)],
 'hook2': [((-2.2, 1.3, 2.0), (-0.3, 0.8, 0.4), 44), ((-1.9, 1.2, 1.7), (-0.3, 0.8, 0.4), 40)],
 'xmark': [((0.9, 6.0, 3.5), (0.9, 0.4, 0.3), 46), ((0.9, 4.8, 2.6), (0.9, 0.4, 0.4), 42)],
 'xmark2': [((3.5, 2.2, 4.5), (0.6, 0.8, 0.0), 56), ((3.0, 2.0, 4.0), (0.6, 0.8, 0.0), 54)],
 'fof': [((-2.5, 2.4, 7.5), (2.5, 1.2, 1.0), 56), ((-2.2, 2.2, 6.8), (2.2, 1.2, 1.0), 54)],
 'fof2': [((1.4, 1.5, 3.0), (-0.1, 0.8, 0.4), 46), ((1.2, 1.4, 2.6), (-0.1, 0.8, 0.4), 42)],
 'problem': [((-1.5, 2.0, 2.6), (-0.3, 0.7, 0.4), 46), ((-1.3, 1.8, 2.2), (-0.3, 0.7, 0.4), 42)],
 'problem2': [((-1.0, 2.0, 2.0), (-0.3, 0.85, 0.4), 40), ((-0.9, 1.9, 1.8), (-0.3, 0.85, 0.4), 36)],
 'loot': [((XP - 1.2, 1.7, 3.2), (XP - 1.5, 0.7, 0.0), 46), ((XP - 1.1, 1.6, 2.8), (XP - 1.5, 0.7, 0.0), 42)],
 'loot2': [((XP + 0.2, 1.8, 3.4), (XP - 0.2, 0.6, 0.2), 48), ((XP + 0.1, 1.7, 3.0), (XP - 0.2, 0.6, 0.2), 44)],
 'loot3': [((XP + 0.3, 2.8, 7.4), (XP, 0.8, 0.0), 54), ((XP + 0.2, 2.6, 6.8), (XP, 0.8, 0.0), 52)],
 'port': [((XP + 0.0, 2.3, 6.2), (XP, 1.1, 0.0), 54), ((XP + 0.3, 2.1, 5.4), (XP, 1.1, 0.0), 50)],
 'port2': [((XP - 2.5, 1.6, 3.6), (XP - 0.5, 1.2, 0.3), 50), ((XP - 2.2, 1.5, 3.2), (XP - 0.5, 1.2, 0.3), 46)],
 'party': [((XP + 2.5, 1.4, 4.5), (XP, 1.3, 0.0), 54), ((XP + 2.2, 1.3, 4.0), (XP, 1.3, 0.0), 50)],
 'party2': [((XP, 0.7, 4.2), (XP, 1.6, 0.0), 58), ((XP, 0.6, 3.7), (XP, 1.6, 0.0), 54)],
 'wait': [((2.8, 2.6, 4.4), (0.2, 0.7, 0.3), 52), ((2.5, 2.4, 4.0), (0.2, 0.7, 0.3), 48)],
 'wait2': [((-2.4, 1.6, 2.6), (0.4, 0.8, 0.3), 50), ((-2.1, 1.5, 2.3), (0.4, 0.8, 0.3), 46)],
 'right': [((0.5, 1.6, 2.4), (-0.5, 1.4, 0.2), 44), ((0.4, 1.55, 2.0), (-0.5, 1.4, 0.2), 38)],
 'nope': [((3.4, 1.8, 3.6), (0.8, 0.6, 0.4), 50), ((3.1, 1.7, 3.2), (0.8, 0.6, 0.4), 46)],
 'nope2': [((-0.6, 1.4, 2.8), (0.9, 0.5, 0.5), 46), ((-0.4, 1.3, 2.5), (0.9, 0.5, 0.5), 42)],
 'nope3': [((0.9, 3.4, 2.6), (0.9, 0.3, 0.5), 46), ((0.9, 3.0, 2.2), (0.9, 0.3, 0.5), 42)],
 'ny': [((4.0, 3.5, 8.0), (0, 1.5, -10), 58), ((3.4, 3.2, 7.0), (0, 1.5, -10), 56)],
 'ny2': [((-3.0, 2.0, 2.0), (0, 2.5, -18), 54), ((-2.6, 1.9, 1.4), (0, 2.6, -18), 50)],
 'trial': [((XC + 2.6, 2.4, 5.0), (XC, 1.2, -0.5), 54), ((XC + 2.3, 2.2, 4.5), (XC, 1.2, -0.5), 50)],
 'trial2': [((XC - 0.8, 2.0, 2.8), (XC, 1.0, 0.3), 46), ((XC - 0.7, 1.9, 2.4), (XC, 1.0, 0.3), 42)],
 'novel': [((XB + 0.2, 3.6, 2.6), (XB, 0.1, 0.0), 50), ((XB + 0.2, 3.3, 2.3), (XB, 0.1, 0.0), 48)],
 'novel2': [((XB + 1.3, 1.8, 1.6), (XB + 0.7, 0.2, 0.0), 46), ((XB + 1.2, 1.6, 1.4), (XB + 0.7, 0.2, 0.0), 42)],
 'verdict': [((1.6, 1.6, 3.0), (-0.3, 0.8, 0.3), 46), ((1.4, 1.5, 2.7), (-0.3, 0.8, 0.3), 44)],
 'verdict2': [((1.4, 1.5, 2.7), (-0.3, 0.8, 0.3), 44), ((1.6, 1.6, 3.0), (-0.3, 0.8, 0.3), 46)],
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
