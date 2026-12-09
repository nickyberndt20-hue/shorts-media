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

SENT_NAMES = ['hook', 'movie', 'found', 'next', 'inside', 'honour', 'wait', 'local', 'cattle', 'crews', 'drunk', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'fact') - 0.06), ('movie2', wt(1, 'chains') - 0.06), ('found2', wt(2, 'diggers') - 0.06),
         ('found3', wt(2, 'graves') - 0.06), ('next2', wt(3, 'pyramid') - 0.06), ('inside2', wt(4, 'beer') - 0.06),
         ('honour2', wt(5, 'honour') - 0.06), ('wait2', wt(6, 'dragged') - 0.06), ('local2', wt(7, 'three') - 0.06),
         ('cattle2', wt(8, '21') - 0.06), ('crews2', wt(9, 'funny') - 0.06), ('drunk2', wt(10, 'menkaure') - 0.06),
         ('end2', wt(12, 'still') - 0.06)]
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

T_SLAVES = wt(0, 'slaves'); T_FACT = wt(0, 'fact'); T_MOVIE = wt(1, 'movie'); T_CHAINS = wt(1, 'chains')
T_1990 = wt(2, '1990'); T_DIG = wt(2, 'diggers'); T_GRAVES = wt(2, 'graves'); T_NEXT = wt(3, 'next'); T_PYR = wt(3, 'pyramid')
T_BREAD = wt(4, 'bread'); T_BEER = wt(4, 'beer'); T_NEVER = wt(5, 'never'); T_HONOUR = wt(5, 'honour')
T_WAIT = wt(6, 'wait'); T_DRAG = wt(6, 'dragged'); T_LOCAL = wt(7, 'local'); T_THREE = wt(7, 'three')
T_21 = wt(8, '21'); T_CATTLE = wt(8, 'cattle'); T_CREWS = wt(9, 'crews'); T_FUNNY = wt(9, 'funny')
T_DRUNK = wt(10, 'drunkards'); T_MENK = wt(10, 'menkaure'); T_FAKE = wt(11, 'fake'); T_SEND = wt(12, 'send')
T_BALL = T_LOCAL

SKY = (0.93, 0.72, 0.45); DARK = (0.05, 0.04, 0.05); TOMBBG = (0.09, 0.06, 0.04)
SAND = (0.86, 0.68, 0.42); STONE = (0.93, 0.84, 0.64); MUD = (0.55, 0.4, 0.27)
SKIN = (0.55, 0.36, 0.22); KILT = (0.95, 0.93, 0.86); HAIR = (0.08, 0.06, 0.05)
XMOV, XTOMB, XCAT = -80.0, 80.0, -40.0
GZ = 30.0   # graves area
PYR = (0.0, 0.0, -16.0)

def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b == 'movie': return DARK
    if b == 'inside': return TOMBBG
    return SKY
def SHADOW_FOR(n, t):
    b = base(n)
    if b == 'movie': return ((XMOV, 1.0, 0), 4.0)
    if b == 'inside': return ((XTOMB, 1.0, 0), 4.0)
    if b in ('found', 'next', 'honour'): return ((0, 1.0, GZ), 6.0)
    if b == 'cattle': return ((XCAT, 1.0, 0), 6.0)
    return ((0, 1.0, 0), 6.0)

def tcone(n=40, rot=0.0):
    a = np.linspace(0, 2*np.pi, n+1) + rot; V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]
        am = (a0 + a1)/2
        for ang, y in [(a0, 0), (a1, 0), (a1, 1), (a0, 0), (a1, 1), (a0, 1)]:
            r = 1 - y
            na = am if n < 8 else ang
            nn = np.array([math.cos(na), 0.75 if n < 8 else 0.8, math.sin(na)]); nn /= np.linalg.norm(nn)
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('pyr', tcone(4, math.pi/4))
    ring = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*np.pi, 32, endpoint=False)]
    r.mesh('ring', g.tube(ring, 0.22, n=10, closed=True))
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

def worker(r, I, p, yaw, t, ph=0.0, walk=1.0, pull=True, sway=0.0, jar=False, sc_=1.0):
    Pm = M(T(*p), R((0, 1, 0), yaw), S(sc_), R((0, 0, 1), sway), R((1, 0, 0), 0.25 if pull else 0.0))
    sw = math.sin(t*7 + ph)*0.45*walk
    for sx, s2 in ((-1, sw), (1, -sw)):
        hip = wp(Pm, (sx*0.1, 0.75, 0)); foot = wp(Pm, (sx*0.1, 0.02, 0.0 + 0.35*s2))
        I.append(it(r, 'cyl', seg(foot, hip, 0.06*sc_), SKIN))
    I.append(it(r, 'cyl', M(Pm, T(0, 0.55, 0), S(0.2, 0.32, 0.17)), KILT, spec=0.2))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.22, 0.3, 0.15)), SKIN, spec=0.3))
    H = M(Pm, T(0, 1.5, 0.02))
    I.append(it(r, 'sph', M(H, S(0.16)), SKIN, spec=0.3))
    I.append(it(r, 'sph', M(H, T(0, 0.06, -0.02), S(0.165, 0.12, 0.16)), HAIR))
    shL = wp(Pm, (-0.24, 1.28, 0)); shR = wp(Pm, (0.24, 1.28, 0))
    if jar:
        hL = wp(Pm, (-0.3, 0.8, 0.1)); hR = wp(Pm, (0.25, 1.75 + 0.05*math.sin(t*6 + ph), 0.15))
        I.append(it(r, 'rb', M(T(*hR), T(0, 0.12, 0), R((0, 0, 1), 0.3*math.sin(t*5 + ph)), S(0.1, 0.16, 0.1)), (0.7, 0.42, 0.25), spec=0.4))
    elif pull:
        hL = wp(Pm, (-0.12, 1.05, 0.45)); hR = wp(Pm, (0.12, 1.1, 0.45))
    else:
        hL = wp(Pm, (-0.3, 0.75, 0.1*sw)); hR = wp(Pm, (0.3, 0.75, -0.1*sw))
    for s0, h in ((shL, hL), (shR, hR)):
        I.append(it(r, 'cyl', seg(s0, h, 0.05*sc_), SKIN))
        I.append(it(r, 'sph', M(T(*h), S(0.06*sc_)), SKIN))

def pyramid(r, I, c=PYR, s=9.0, glow=0.0):
    I.append(it(r, 'pyr', M(T(*c), S(s, s*0.95, s)), mix(STONE, (1.0, 0.9, 0.55), glow), spec=0.2, emis=0.05 + 0.4*glow))
    # cap
    I.append(it(r, 'pyr', M(T(c[0], c[1] + s*0.95*0.88, c[2]), S(s*0.12, s*0.95*0.12, s*0.12)), (1.0, 0.82, 0.35), spec=1.0, shin=90, emis=0.2))

def desert(r, I, t, z0=0.0):
    I.append(it(r, 'box', M(T(0, -0.05, z0), S(400, 0.1, 400)), SAND, spec=0.1))
    pyramid(r, I, (PYR[0], 0, z0 + PYR[2]))
    pyramid(r, I, (-22, 0, z0 - 40), 7.0)
    pyramid(r, I, (26, 0, z0 - 55), 6.0)
    I.append(it(r, 'sph', M(T(30, 40, z0 - 150), S(8)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))

def sledge_pos(t):
    return np.array([0.0, 0.0, 1.2 - 0.25*t])

def sledge(r, I, t, jolt=0.0):
    P = sledge_pos(t) + np.array([0, 0, -0.25*jolt])
    I.append(it(r, 'box', M(T(*(P + [0, 0.68, 0])), R((1, 0, 0), 0.03*jolt), S(1.3, 1.1, 1.6)), STONE, spec=0.2))
    for sx in (-0.5, 0.5):
        I.append(it(r, 'box', M(T(*(P + [sx, 0.07, 0])), S(0.14, 0.14, 2.0)), (0.45, 0.3, 0.18)))
    for sx in (-0.4, 0.4):
        I.append(it(r, 'cyl', seg(P + [sx, 0.15, -0.95], P + [sx*1.6, 1.0, -4.6], 0.035), (0.6, 0.48, 0.3)))
    # wet sand in front
    I.append(it(r, 'box', M(T(*(P + [0, 0.005, -1.5])), S(1.4, 0.01, 1.0)), (0.62, 0.47, 0.3)))
    for k in range(6):
        row = k//2; sx = -1 if k % 2 else 1
        q = P + np.array([sx*(0.55 + 0.1*row), 0, -1.9 - row*1.0])
        worker(r, I, q, math.pi, t, ph=k*1.1, walk=0.8)

def chains(r, I, c, t, n=7, sc_=1.0, swing=1.0):
    for k in range(n):
        a = 0.25*swing*math.sin(t*3.2 - k*0.35)
        p = np.array(c) + np.array([math.sin(a)*k*0.28*sc_, -k*0.28*sc_, 0])
        rot = R((0, 1, 0), math.pi/2) if k % 2 else np.eye(4, dtype='f4')
        I.append(it(r, 'ring', M(T(*p), rot, R((0, 0, 1), a), S(0.16*sc_, 0.2*sc_, 0.16*sc_)), (0.45, 0.45, 0.48), spec=1.0, shin=80))

def movie_set(r, I, t):
    X = XMOV
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.15, 0.12, 0.1)))
    chains(r, I, (X - 0.6, 2.6, 0.2), t, n=8)
    chains(r, I, (X + 0.7, 2.7, -0.1), t + 0.7, n=8)
    # clapper board
    u = ss(T_MOVIE - 0.2, T_MOVIE + 0.05, t); arm = 0.55*(1 - u) if t < T_MOVIE + 0.3 else 0.0
    C0 = np.array([X, 1.0, 0.8])
    I.append(it(r, 'box', M(T(*C0), S(1.1, 0.75, 0.05)), (0.08, 0.08, 0.09), spec=0.6))
    I.append(it(r, 'box', M(T(*(C0 + [0, -0.05, 0.03])), S(0.9, 0.02, 0.01)), (0.9, 0.9, 0.9)))
    I.append(it(r, 'box', M(T(*(C0 + [-0.55, 0.4, 0])), R((0, 0, 1), arm), T(0.55, 0.05, 0), S(1.1, 0.12, 0.06)), (0.9, 0.9, 0.9)))
    for k in range(5):
        I.append(it(r, 'box', M(T(*(C0 + [-0.55, 0.4, 0.035])), R((0, 0, 1), arm), T(0.12 + k*0.22, 0.05, 0), R((0, 0, 1), 0.5), S(0.08, 0.13, 0.01)), (0.05, 0.05, 0.05)))
    # whip: curved tube of spheres
    for k in range(18):
        v = k/17; a = 2.2*v + 0.6*math.sin(t*6 - v*4)
        p = np.array([X + 1.4 - 1.2*math.sin(a)*v, 0.6 + 1.6*v, -0.4 + 0.5*math.cos(a)*v])
        I.append(it(r, 'sph', M(T(*p), S(0.045*(1.3 - v))), (0.35, 0.2, 0.1)))
    I.append(it(r, 'cyl', M(T(X - 2.0, 2.8, 1.5), R((0, 0, 1), -0.9), S(0.3, 0.5, 0.3)), (0.12, 0.12, 0.13)))
    I.append(it(r, 'cyl', M(T(X - 1.62, 2.52, 1.5), R((0, 0, 1), -0.9), S(0.25, 0.02, 0.25)), (1.0, 0.95, 0.8), emis=1.0))

TOMBS = [(-2.2, 0.0, 0.8), (-0.7, 0.0, 0.2), (0.9, 0.0, 0.7), (2.3, 0.0, 0.1), (-1.5, 0.0, -1.2), (1.6, 0.0, -1.3)]
def graves(r, I, t, rise=1.0, glow=0.0):
    I.append(it(r, 'box', M(T(0, -0.05, GZ), S(400, 0.1, 400)), SAND, spec=0.1))
    pyramid(r, I, (0, 0, GZ - 14), 9.0, glow=0.0)
    pyramid(r, I, (-20, 0, GZ - 36), 7.0)
    I.append(it(r, 'sph', M(T(30, 40, GZ - 150), S(8)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))
    for k, (x, _, z) in enumerate(TOMBS):
        u = ss(T_DIG + k*0.12 - 0.3, T_DIG + k*0.12 + 0.4, t) if rise < 1 else 1.0
        y = -0.9*(1 - u)
        P = np.array([x, y, GZ + z])
        if k % 2 == 0:
            I.append(it(r, 'sph', M(T(*P), S(0.6, 0.7, 0.6)), MUD, spec=0.1))
        else:
            I.append(it(r, 'box', M(T(*(P + [0, 0.35, 0])), S(0.9, 0.7, 0.7)), MUD, spec=0.1))
            I.append(it(r, 'box', M(T(*(P + [0, 0.35, 0.36])), S(0.25, 0.4, 0.02)), (0.15, 0.1, 0.07)))
    if glow > 0:
        x, _, z = TOMBS[1]
        I.append(it(r, 'ico', M(T(x, 1.6 + 0.1*math.sin(t*4), GZ + z), R((0, 1, 0), t*2), S(0.35*eob(glow) + 0.01)), (1.0, 0.82, 0.3), emis=0.9))
        I.append(it(r, 'ring', M(T(x, 1.6, GZ + z), S(0.6*eob(glow) + 0.01)), (1.0, 0.85, 0.35), emis=0.8))

def tomb_inside(r, I, t):
    X = XTOMB
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(10, 0.1, 10)), (0.4, 0.3, 0.2)))
    I.append(it(r, 'box', M(T(X, 1.5, -1.4), S(6, 3, 0.2)), (0.5, 0.37, 0.25)))
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(X + sx*2.0, 1.5, 0), S(0.2, 3, 4)), (0.46, 0.34, 0.23)))
    # torch
    I.append(it(r, 'cyl', M(T(X - 1.6, 1.4, -1.25), S(0.05, 0.5, 0.05)), (0.3, 0.2, 0.1)))
    fl = 0.8 + 0.2*math.sin(t*23)
    I.append(it(r, 'sph', M(T(X - 1.6, 2.0, -1.25), S(0.1, 0.18*fl, 0.1)), (1.0, 0.6, 0.15), emis=1.0))
    ub = eob(ss(T_BREAD - 0.15, T_BREAD + 0.25, t)); uj = eob(ss(T_BEER - 0.15, T_BEER + 0.25, t))
    for k in range(4):
        I.append(it(r, 'rb', M(T(X - 0.9 + k*0.3, 0.12, 0.3 + 0.15*(k % 2)), R((0, 1, 0), k), S(0.16*ub + 0.001, 0.1*ub + 0.001, 0.12*ub + 0.001)), (0.78, 0.52, 0.25), spec=0.3))
    for k in range(3):
        p = np.array([X + 0.3 + k*0.45, 0, -0.1 + 0.25*(k % 2)])
        s_ = uj
        I.append(it(r, 'rb', M(T(*(p + [0, 0.35*s_, 0])), S(0.2*s_ + 0.001, 0.35*s_ + 0.001, 0.2*s_ + 0.001)), (0.72, 0.44, 0.27), spec=0.4))
        I.append(it(r, 'cyl', M(T(*(p + [0, 0.68*s_, 0])), S(0.09*s_ + 0.001, 0.1*s_ + 0.001, 0.09*s_ + 0.001)), (0.65, 0.4, 0.25)))

CATTLE_N = 8
def cow(r, I, p, t, ph):
    bob = 0.03*math.sin(t*8 + ph)
    B = M(T(p[0], p[1] + bob, p[2]))
    I.append(it(r, 'rb', M(B, T(0, 0.95, 0), S(0.38, 0.32, 0.7)), (0.5, 0.32, 0.18), spec=0.2))
    I.append(it(r, 'rb', M(B, T(0, 1.15, 0.78), S(0.2, 0.2, 0.28)), (0.45, 0.28, 0.15)))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg((B @ np.array([sx*0.12, 1.3, 0.75, 1]))[:3], (B @ np.array([sx*0.35, 1.5, 0.7, 1]))[:3], 0.03), (0.92, 0.88, 0.8)))
    for k, (sx, sz) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        sw = 0.25*math.sin(t*8 + ph + k*math.pi/2)
        top = np.array([p[0] + sx*0.22, p[1] + 0.75, p[2] + sz*0.45]); bot = top + np.array([0, -0.75, sw])
        I.append(it(r, 'cyl', seg(bot, top, 0.06), (0.42, 0.26, 0.14)))
def cattle_scene(r, I, t):
    X = XCAT
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(400, 0.1, 400)), SAND, spec=0.1))
    pyramid(r, I, (X + 6, 0, -22), 9.0)
    I.append(it(r, 'sph', M(T(X + 30, 40, -150), S(8)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))
    n = CATTLE_N if t < T_21 - 0.1 else 21
    for k in range(n):
        row = k % 3; col = k//3
        z = 3.0 - col*1.9 + (t - st(8))*1.2
        cow(r, I, (X - 1.6 + row*1.6 + 0.2*(col % 2), 0, z - 4), t, k*0.9)
    worker(r, I, (X + 2.6, 0, 1.6 + (t - st(8))*1.2 - 4), 0.0, t, ph=0.3, pull=False)

def crew(r, I, t, drunk=False):
    desert(r, I, t)
    P = np.array([0.0, 0.0, 1.0])
    I.append(it(r, 'box', M(T(*(P + [0, 0.68, -0.6 - 0.2*t])), S(1.3, 1.1, 1.6)), STONE, spec=0.2))
    for k in range(8):
        row = k//2; sx = -1 if k % 2 else 1
        q = P + np.array([sx*(0.6 + 0.08*row), 0, -2.4 - row*0.9 - 0.2*t])
        sway = 0.18*math.sin(t*3 + k) if drunk else 0.0
        worker(r, I, q, math.pi, t, ph=k*0.8, walk=0.8, pull=not drunk, sway=sway, jar=drunk and k % 2 == 0)
    # banner on a pole carried in front
    B0 = P + np.array([1.6, 0, -3.0 - 0.2*t])
    I.append(it(r, 'cyl', M(T(*B0), S(0.04, 2.9, 0.04)), (0.4, 0.28, 0.15)))
    wob = 0.15*math.sin(t*5) + (0.25*math.sin(t*9) if base(shot_of(t)[1]) in ('crews', 'drunk') and t > T_FUNNY else 0)
    I.append(it(r, 'box', M(T(*(B0 + [-0.55, 2.55, 0])), R((0, 1, 0), wob), S(1.1, 0.6, 0.03)), (0.8, 0.2, 0.15), spec=0.3))
    I.append(it(r, 'ico', M(T(*(B0 + [-0.55, 2.55, 0.03])), S(0.16)), (1.0, 0.85, 0.3), emis=0.5))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'movie': movie_set(r, I, t); return I
    if bn == 'inside': tomb_inside(r, I, t); return I
    if bn in ('found', 'next'):
        graves(r, I, t, rise=0.0 if bn == 'found' else 1.0)
        if bn == 'found':
            worker(r, I, (-3.2, 0, GZ + 1.6), 0.9, t, ph=0.0, walk=0.3, pull=False)
            I.append(it(r, 'cyl', seg((-3.0, 0.9, GZ + 1.8), (-2.4 + 0.15*math.sin(t*8), 0.1, GZ + 1.2), 0.03), (0.4, 0.28, 0.15)))
        return I
    if bn == 'honour':
        graves(r, I, t, glow=ss(T_HONOUR - 0.15, T_HONOUR + 0.25, t))
        if n == 'honour':
            chains(r, I, (-0.7, 2.6, GZ + 1.6), t, n=7, sc_=0.8)
            u = eob(ss(T_NEVER - 0.1, T_NEVER + 0.2, t))
            for sg in (-1, 1):
                I.append(it(r, 'box', M(T(-0.7, 1.75, GZ + 1.9), R((0, 0, 1), sg*0.785), S(1.4*u + 0.01, 0.16, 0.08)), (0.9, 0.12, 0.1), emis=0.35))
        return I
    if bn == 'cattle': cattle_scene(r, I, t); return I
    if bn == 'crews': crew(r, I, t); return I
    if bn == 'drunk': crew(r, I, t, drunk=True); return I
    desert(r, I, t)
    jolt = 0.0
    if bn == 'wait' and t > T_DRAG: jolt = math.exp(-(t - T_DRAG)*5)*math.sin((t - T_DRAG)*30)
    sledge(r, I, t, jolt=jolt)
    if bn == 'local':
        # shift change: one crew walks out, a fresh crew walks in
        for k in range(6):
            u = t - st(7)
            worker(r, I, (3.0 + u*1.6 + (k % 2)*0.6, 0, -1.0 - k*0.7), -math.pi/2, t, ph=k, pull=False)
            worker(r, I, (-6.5 + u*1.6 + (k % 2)*0.6, 0, -1.4 - k*0.7), math.pi/2, t, ph=k + 0.5, pull=False)
        if n == 'local2':
            u = eob(ss(T_THREE - 0.1, T_THREE + 0.3, t))
            for k in range(3):
                I.append(it(r, 'ico', M(T(-1.2 + k*1.2, 3.6, -1.5), R((0, 1, 0), t*2 + k), S(0.35*u + 0.01)), (1.0, 0.8, 0.25), emis=0.8))
    if bn == 'verdict':
        u = eob(ss(T_FAKE - 0.1, T_FAKE + 0.25, t))
        chains(r, I, (0.3, 3.6 - 3.0*ss(T_FAKE + 0.1, T_FAKE + 0.6, t), 1.0), t, n=6, sc_=0.8, swing=3.0)
        for sg in (-1, 1):
            I.append(it(r, 'box', M(T(0.3, 2.5, 1.4), R((0, 0, 1), sg*0.785), S(1.8*u + 0.01, 0.2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    return I

PS = np.random.default_rng(7).random((2000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'wait', 'local', 'end', 'verdict', 'crews', 'drunk'):
        P = sledge_pos(t)
        for kk in range(120):
            sd = PS[kk]
            u = (t*0.8 + sd[0]) % 1.0
            p = P + np.array([(sd[1] - 0.5)*2.5, 0.05 + u*0.8, -1 + (sd[2] - 0.5)*5 + u*0.5])
            out.append([p[0], p[1], p[2], 0.02 + 0.02*sd[3], 0.9, 0.76, 0.52])
    if bn == 'found' and t > T_DIG - 0.3:
        for kk in range(220):
            sd = PS[300 + kk]
            u = ((t - T_DIG)*0.9 + sd[0]) % 1.0
            x, _, z = TOMBS[kk % len(TOMBS)]
            p = np.array([x + (sd[1] - 0.5)*1.2*u, 0.1 + 1.6*u - 2*u*u, GZ + z + (sd[2] - 0.5)*1.2*u])
            out.append([p[0], p[1], p[2], 0.025, 0.85, 0.68, 0.42])
    if bn == 'cattle':
        for kk in range(160):
            sd = PS[600 + kk]
            u = (t*0.7 + sd[0]) % 1.0
            p = np.array([XCAT + (sd[1] - 0.5)*5, 0.05 + u*0.6, (sd[2] - 0.5)*8])
            out.append([p[0], p[1], p[2], 0.03, 0.88, 0.72, 0.48])
    if bn == 'inside':
        for kk in range(60):
            sd = PS[900 + kk]
            x = XTOMB + (sd[0] - 0.5)*3 + 0.1*math.sin(t*0.4 + sd[3]*6); y = 0.3 + sd[1]*2.2; z = (sd[2] - 0.5)*2
            out.append([x, y, z, 0.01, 1.0, 0.8, 0.5])
    if bn == 'movie':
        for kk in range(80):
            sd = PS[1100 + kk]
            x = XMOV + (sd[0] - 0.5)*4; y = 0.2 + sd[1]*3; z = (sd[2] - 0.5)*2 + 0.05*math.sin(t + sd[3]*5)
            out.append([x, y, z, 0.012, 0.95, 0.9, 0.8])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    P = sledge_pos(t)
    return dict(block=P + np.array([0, 1.25, 0]), tomb=np.array([-0.7, 0.75, GZ + 0.2]), pyr=np.array([0, 8.5, GZ - 14]),
                bread=np.array([XTOMB - 0.6, 0.2, 0.4]), jar=np.array([XTOMB + 0.75, 0.75, 0.15]),
                banner=np.array([1.05, 2.9, -2.0 - 0.2*t]))

IMPACTS = sorted([(0.2, 1.0), (T_SLAVES, 0.8), (T_FACT, 0.9), (T_MOVIE, 1.0), (T_CHAINS, 0.7), (T_1990, 0.8), (T_GRAVES, 0.7),
                  (T_PYR, 0.8), (T_BREAD, 0.6), (T_BEER, 0.6), (T_HONOUR, 0.9), (T_DRAG, 1.0), (T_LOCAL, 1.0), (T_21, 0.9),
                  (T_FUNNY, 0.6), (T_DRUNK, 0.8), (T_FAKE, 1.0), (T_SEND, 0.6)])
GLITCH = [T_NEVER, T_WAIT, T_MENK]

C = {
 'hook': [((1.8, 0.5, 3.6), (0, 1.6, -2.0), 52), ((1.4, 0.6, 3.0), (0, 1.8, -2.0), 48)],
 'hook2': [((-3.0, 1.2, 6.0), (0, 4.0, -12), 50), ((-2.4, 1.4, 5.4), (0, 4.5, -12), 46)],
 'movie': [((XMOV + 0.3, 1.6, 4.6), (XMOV, 1.6, 0), 48), ((XMOV + 0.2, 1.5, 4.0), (XMOV, 1.5, 0), 44)],
 'movie2': [((XMOV + 1.2, 2.2, 2.6), (XMOV, 1.9, 0), 44), ((XMOV + 0.9, 2.1, 2.3), (XMOV, 1.9, 0), 40)],
 'found': [((4, 5, GZ + 9), (0, 1, GZ - 2), 50), ((3.5, 4.5, GZ + 8), (0, 1, GZ - 2), 48)],
 'found2': [((-5.0, 1.6, GZ + 4.5), (-1.0, 0.4, GZ), 46), ((-4.4, 1.4, GZ + 4.0), (-1.0, 0.4, GZ), 42)],
 'found3': [((1.5, 1.2, GZ + 4.5), (0, 0.5, GZ), 44), ((1.0, 1.1, GZ + 3.8), (0, 0.5, GZ), 40)],
 'next': [((0.5, 1.0, GZ + 5), (0, 1.2, GZ), 46), ((0.5, 2.5, GZ + 9), (0, 3.0, GZ - 6), 50)],
 'next2': [((0.5, 3.0, GZ + 10), (0, 4.0, GZ - 8), 52), ((0.3, 3.5, GZ + 11), (0, 4.5, GZ - 9), 54)],
 'inside': [((XTOMB + 0.0, 1.3, 3.2), (XTOMB - 0.2, 0.3, 0), 46), ((XTOMB - 0.3, 1.1, 2.6), (XTOMB - 0.5, 0.2, 0.2), 42)],
 'inside2': [((XTOMB + 1.4, 1.2, 2.2), (XTOMB + 0.7, 0.45, 0), 42), ((XTOMB + 1.2, 1.1, 1.9), (XTOMB + 0.7, 0.45, 0), 38)],
 'honour': [((-0.2, 1.6, GZ + 5.5), (-0.7, 1.4, GZ), 46), ((-0.3, 1.5, GZ + 4.8), (-0.7, 1.4, GZ), 44)],
 'honour2': [((1.2, 1.2, GZ + 4.0), (-0.7, 1.3, GZ), 44), ((1.0, 1.0, GZ + 3.4), (-0.7, 1.4, GZ), 40)],
 'wait': [((0.2, 0.4, 3.6), (0, 0.9, -1.0), 50), ((0.1, 0.4, 3.2), (0, 0.9, -1.0), 46)],
 'wait2': [((2.4, 1.0, 1.0), (0, 0.8, -1.5), 46), ((2.2, 0.9, 0.8), (0, 0.8, -1.5), 42)],
 'local': [((0.5, 3.5, 7.0), (0, 0.8, -1.5), 52), ((0.3, 3.2, 6.5), (0, 0.8, -1.5), 50)],
 'local2': [((0.0, 2.0, 6.0), (0, 2.6, -1.5), 54), ((0.0, 2.0, 5.6), (0, 2.8, -1.5), 52)],
 'cattle': [((XCAT + 2.5, 1.6, 4.5), (XCAT, 0.9, -2), 50), ((XCAT + 2.2, 1.5, 4.2), (XCAT, 0.9, -1.5), 48)],
 'cattle2': [((XCAT - 0.5, 5.0, 7.5), (XCAT, 0.6, -3), 54), ((XCAT - 0.4, 4.6, 7.0), (XCAT, 0.6, -3), 52)],
 'crews': [((2.5, 1.4, 1.6), (0, 1.2, -3.5), 50), ((2.2, 1.4, 1.2), (0, 1.2, -3.5), 46)],
 'crews2': [((1.8, 2.4, -0.5), (0.6, 2.4, -3.8), 44), ((1.6, 2.3, -0.7), (0.6, 2.3, -3.9), 40)],
 'drunk': [((-1.8, 1.6, 0.8), (0, 1.3, -3.8), 46), ((-1.6, 1.5, 0.5), (0, 1.3, -3.8), 42)],
 'drunk2': [((0.8, 1.9, -1.0), (0.5, 1.6, -3.0), 40), ((0.7, 1.8, -1.2), (0.5, 1.6, -3.0), 36)],
 'verdict': [((-1.0, 1.2, 7.5), (0.5, 3.5, -8), 54), ((-0.8, 1.0, 6.8), (0.5, 3.8, -8), 50)],
 'end': [((-2.4, 1.4, 5.4), (0, 4.5, -12), 46), ((1.8, 0.5, 3.8), (0, 1.6, -2.0), 52)],
 'end2': [((1.6, 0.5, 3.8), (0, 1.6, -2.0), 52), ((1.8, 0.5, 3.6), (0, 1.6, -2.0), 52)],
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
