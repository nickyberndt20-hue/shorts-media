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

SENT_NAMES = ['hook', 'tease', 'dec', 'hips', 'rail', 'secs', 'half', 'wait', 'yes', 'best', 'gust', 'moon', 'end']
EXTRA = [('hook2', wt(0, 'shorter') - 0.06), ('tease2', wt(1, 'even') - 0.06), ('dec2', wt(2, 'orville') - 0.06),
         ('dec3', wt(2, 'flat') - 0.06), ('hips2', wt(3, 'wiggling') - 0.06), ('rail2', wt(4, 'lifts') - 0.06),
         ('secs2', wt(5, '120') - 0.06), ('half2', wt(6, 'jumbo') - 0.06), ('wait2', wt(7, 'that') - 0.06),
         ('yes2', wt(8, 'pilot') - 0.06), ('best2', wt(9, '852') - 0.06), ('gust2', wt(10, 'it') - 0.06),
         ('moon2', wt(11, 'walked') - 0.06), ('end2', wt(12, 'climbed') - 0.06)]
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

T_SHORTER = wt(0, 'shorter'); T_JUMBO0 = wt(0, 'jumbo'); T_NEXT = wt(1, 'next'); T_CRAZY = wt(1, 'crazier')
T_1903 = wt(2, '1903'); T_ORV = wt(2, 'orville'); T_FLAT = wt(2, 'flat'); T_HIPS = wt(3, 'hips'); T_WIGGLE = wt(3, 'wiggling')
T_SLIDES = wt(4, 'slides'); T_LIFTS = wt(4, 'lifts'); T_12 = wt(5, '12'); T_120 = wt(5, '120'); T_HALF = wt(6, 'half')
T_JUMBO = wt(6, 'jumbo'); T_WAIT = wt(7, 'wait'); T_FLYING = wt(7, 'flying'); T_YES = wt(8, 'yes'); T_ENGINE = wt(8, 'engine')
T_PILOT = wt(8, 'pilot'); T_852 = wt(9, '852'); T_GUST = wt(10, 'gust'); T_NEVER = wt(10, 'never'); T_66 = wt(11, '66')
T_MOON = wt(11, 'moon'); T_CLIMB = wt(12, 'climbed')
T_BALL = T_LIFTS

XS = 3000.0     # space scene
SKY = (0.66, 0.8, 0.95); SPACE = (0.01, 0.01, 0.03)
SAND = (0.9, 0.8, 0.6); SEA = (0.2, 0.45, 0.6)
CLOTH = (0.95, 0.92, 0.82); WOOD = (0.55, 0.38, 0.22); SKIN = (0.85, 0.62, 0.45); SUIT = (0.18, 0.18, 0.2)
JET = (0.92, 0.93, 0.95); JETZ = 30.0
LAND = 36.6; BEST = 259.7; RAIL0 = -12.0

def space_shot(b): return b in ('tease', 'moon')
def BG_FOR(t): return SPACE if space_shot(base(shot_of(t)[1])) else SKY
def SHADOW_FOR(n, t):
    b = base(n)
    if space_shot(b): return ((XS, 0, 0), 30.0)
    if b in ('half', 'best', 'hook'): return ((30, 2, 12), 60.0)
    p = flyer_state(t)[0]
    return ((p[0], 1.5, 0), 12.0)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(16, 24))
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

# ---- where the Flyer is ----
def flyer_state(t):
    """pos, pitch, roll"""
    b = base(shot_of(t)[1])
    if b in ('hook', 'end'):
        x = 8 + 2.2*(t if b == 'hook' else (t - st(12))) ; return np.array([x, 3.0 + 0.25*math.sin(t*3), 0]), 0.06*math.sin(t*2.5), 0.05*math.sin(t*3.3)
    if b in ('dec', 'hips'): return np.array([RAIL0 + 2.0, 0.45, 0]), 0.0, 0.0
    if b == 'rail':
        u = ss(T_SLIDES, en(4) + 0.3, t)
        x = RAIL0 + 2.0 + u*13.0
        y = 0.45 + 2.5*ss(T_LIFTS - 0.1, en(4) + 0.6, t)
        return np.array([x, y, 0]), 0.12*ss(T_LIFTS - 0.1, T_LIFTS + 0.4, t), 0.0
    if b == 'secs':
        u = ss(st(5) - 0.1, en(5) + 0.1, t)
        x = 3.0 + u*(LAND - 3.0)
        y = 0.45 + (2.9 + 0.6*math.sin(u*9))*math.sin(min(1, u*1.05)*math.pi)
        return np.array([x, max(0.45, y), 0]), 0.15*math.sin(u*9), 0.06*math.sin(u*13)
    if b in ('half', 'wait', 'yes'): return np.array([LAND, 0.45, 0]), 0.0, 0.0
    if b == 'best':
        u = ss(st(9), en(9) + 0.2, t)
        x = u*BEST; y = 0.45 + 4.0*math.sin(u*math.pi)
        return np.array([x, y, -8.0]), 0.0, 0.08*math.sin(t*4)
    if b == 'gust':
        u = ss(T_GUST - 0.05, T_GUST + 0.9, t)
        return np.array([BEST + 3*u, 0.45 + 3.2*math.sin(u*math.pi), -8.0 + 2*u]), 0.4*u, math.pi*1.0*ease(u)
    return np.array([LAND, 0.45, 0]), 0.0, 0.0

def pilot(r, I, Pm, t, hip=0.0):
    # lies flat on the lower wing, head forward (+x)
    I.append(it(r, 'rb', M(Pm, T(0.15 + 0.0, 0.18, -0.3 + hip), S(0.42, 0.16, 0.2)), SUIT, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0.72, 0.26, -0.3 + hip*0.5), S(0.14)), SKIN))
    I.append(it(r, 'cyl', M(Pm, T(0.72, 0.38, -0.3 + hip*0.5), S(0.15, 0.05, 0.15)), SUIT))
    for sz in (-0.09, 0.09):
        I.append(it(r, 'cyl', seg(wp(Pm, (-0.25, 0.16, -0.3 + hip + sz)), wp(Pm, (-0.95, 0.12, -0.3 + hip*0.4 + sz*1.4)), 0.06), SUIT))
    # hip cradle
    I.append(it(r, 'box', M(Pm, T(-0.1, 0.06, -0.3 + hip), S(0.4, 0.08, 0.36)), (0.6, 0.45, 0.3)))
    for sz in (-0.1, 0.1):
        I.append(it(r, 'cyl', seg(wp(Pm, (0.55, 0.2, -0.3 + sz)), wp(Pm, (1.0, 0.25, -0.3 + sz*1.5)), 0.03), SUIT))

def flyer(r, I, t, pos=None, pitch=None, roll=None, warp=0.0, hip=0.0, sc_=1.0):
    if pos is None: pos, pitch, roll = flyer_state(t)
    Pm = M(T(*pos), R((1, 0, 0), roll), R((0, 0, 1), pitch), S(sc_))
    span = 12.3
    for y in (0.45, 2.25):
        # each wing: 3 segments, tips warp
        for k, (z0, z1) in enumerate(((-6.15, -2.2), (-2.2, 2.2), (2.2, 6.15))):
            w = warp*(-1 if k == 0 else 1 if k == 2 else 0)
            zc = (z0 + z1)/2
            I.append(it(r, 'box', M(Pm, T(0, y, zc), R((0, 0, 1), w), S(1.98, 0.06, z1 - z0)), CLOTH, spec=0.15))
            I.append(it(r, 'cyl', M(Pm, T(0.98, y, zc), R((1, 0, 0), math.pi/2), T(0, -(z1 - z0)/2, 0), S(0.04, z1 - z0, 0.04)), WOOD))
    for z in np.linspace(-6.0, 6.0, 9):
        for x in (-0.85, 0.85):
            I.append(it(r, 'cyl', M(Pm, T(x, 0.45, z), S(0.03, 1.8, 0.03)), WOOD))
    # front elevator (canard) on booms
    for sz in (-0.7, 0.7):
        I.append(it(r, 'cyl', seg(wp(Pm, (0.9, 0.45, sz)), wp(Pm, (3.2, 1.2, sz*0.6)), 0.03), WOOD))
        I.append(it(r, 'cyl', seg(wp(Pm, (-0.9, 0.45, sz)), wp(Pm, (-3.0, 1.2, sz*0.5)), 0.03), WOOD))
    for y in (1.0, 1.55):
        I.append(it(r, 'box', M(Pm, T(3.3, y, 0), R((0, 0, 1), 0.12*math.sin(t*3)), S(0.75, 0.04, 3.6)), CLOTH))
    # twin rudders at the back
    for sz in (-0.3, 0.3):
        I.append(it(r, 'box', M(Pm, T(-3.1, 1.3, sz), S(0.5, 1.6, 0.04)), CLOTH))
    # engine + chains + propellers
    I.append(it(r, 'box', M(Pm, T(-0.1, 0.75, 0.55), S(0.6, 0.45, 0.45)), (0.25, 0.25, 0.27), spec=0.8, shin=60))
    for sz in (-1.6, 1.6):
        a = t*40*(1 if sz > 0 else -1)
        I.append(it(r, 'box', M(Pm, T(-1.15, 1.35, sz), R((1, 0, 0), a), S(0.08, 2.45, 0.18)), (0.6, 0.42, 0.25), spec=0.4))
        I.append(it(r, 'cyl', seg(wp(Pm, (-0.2, 0.95, 0.55)), wp(Pm, (-1.1, 1.35, sz)), 0.015), (0.2, 0.2, 0.2)))
    # skids
    for sz in (-0.4, 0.4):
        I.append(it(r, 'box', M(Pm, T(0.3, 0.05, sz), S(3.6, 0.08, 0.06)), WOOD))
        I.append(it(r, 'cyl', seg(wp(Pm, (0.3, 0.05, sz)), wp(Pm, (0.3, 0.45, sz)), 0.03), WOOD))
    pilot(r, I, M(Pm, T(0, 0.45, 0)), t, hip)

def jet(r, I, t, x0=0.0, z=JETZ):
    L = 70.7; Rf = 3.2; y = 5.2
    I.append(it(r, 'cyl', M(T(x0 + 4, y, z), R((0, 0, 1), -math.pi/2), S(Rf, L - 12, Rf)), JET, spec=0.5, shin=60))
    I.append(it(r, 'sph', M(T(x0 + L - 8, y, z), S(8, Rf, Rf)), JET, spec=0.5, shin=60))
    I.append(it(r, 'sph', M(T(x0 + L - 14, y + 1.9, z), S(12, 2.2, 2.6)), JET, spec=0.5, shin=60))  # hump
    I.append(it(r, 'sph', M(T(x0 + 4, y + 0.6, z), S(4.5, 2.5, 2.4)), JET, spec=0.5))
    for k in range(18):  # windows
        I.append(it(r, 'box', M(T(x0 + 12 + k*2.6, y + 1.0, z + Rf - 0.05), S(0.7, 0.6, 0.1)), (0.15, 0.2, 0.3)))
    for sg in (-1, 1):
        # swept wings
        I.append(it(r, 'box', M(T(x0 + 34, y - 1.4, z + sg*16), R((0, 1, 0), sg*0.6), S(10, 0.6, 30)), JET, spec=0.4))
        for e in (10, 20):
            I.append(it(r, 'cyl', M(T(x0 + 38 - e*0.62, y - 3.2, z + sg*e), R((0, 0, 1), -math.pi/2), T(0, -2.5, 0), S(1.3, 5, 1.3)), (0.75, 0.76, 0.8), spec=0.6))
        I.append(it(r, 'box', M(T(x0 + 3, y + 0.5, z + sg*5), R((0, 1, 0), sg*0.6), S(5, 0.4, 9)), JET))
    I.append(it(r, 'box', M(T(x0 + 3, y + 6, z), R((0, 0, 1), -0.5), S(8, 11, 0.5)), (0.2, 0.3, 0.55), spec=0.4))
    for k in range(3):  # landing gear
        I.append(it(r, 'cyl', M(T(x0 + 20 + k*18, 0, z), S(0.25, y - 2.5, 0.25)), (0.4, 0.4, 0.42)))
        I.append(it(r, 'cyl', M(T(x0 + 20 + k*18, 0.6, z - 0.6), R((1, 0, 0), math.pi/2), S(0.6, 1.2, 0.6)), (0.1, 0.1, 0.1)))

def beach(r, I, t, line=0.0, best=0.0):
    I.append(it(r, 'box', M(T(100, -0.05, 0), S(900, 0.1, 400)), SAND, spec=0.05))
    I.append(it(r, 'box', M(T(100, -0.02, -170), S(900, 0.1, 200)), SEA, spec=0.8, shin=80))
    for k, (x, z, s_) in enumerate(((-40, -40, 14), (10, -60, 20), (80, -55, 16), (150, -50, 22), (-60, 30, 18), (300, -60, 24))):
        I.append(it(r, 'sph', M(T(x, -s_*0.75, z), S(s_*1.6, s_, s_)), (0.88, 0.78, 0.58), spec=0.02))
    # wooden rail
    I.append(it(r, 'box', M(T(RAIL0 + 9, 0.08, 0), S(18, 0.16, 0.2)), WOOD))
    # camp shed
    I.append(it(r, 'box', M(T(-25, 1.4, -14), S(5, 2.8, 4)), (0.6, 0.48, 0.35)))
    I.append(it(r, 'box', M(T(-25, 3.0, -14), R((1, 0, 0), 0.0), S(5.4, 0.3, 4.4)), (0.35, 0.25, 0.18)))
    I.append(it(r, 'sph', M(T(150, 160, -420), S(20)), (1.0, 0.96, 0.85), emis=1.0, noshadow=True))
    if line > 0:
        L = LAND*line
        I.append(it(r, 'box', M(T(L/2, 0.03, 1.6), S(L, 0.05, 0.5)), (1.0, 0.82, 0.2), emis=0.4))
        for x in (0, L):
            I.append(it(r, 'cyl', M(T(x, 0, 1.6), S(0.12, 2.4, 0.12)), (0.95, 0.95, 0.95)))
            I.append(it(r, 'box', M(T(x + 0.6, 2.1, 1.6), S(1.1, 0.6, 0.05)), (0.9, 0.15, 0.1)))
    if best > 0:
        L = BEST*best
        I.append(it(r, 'box', M(T(L/2, 0.04, -6.0), S(L, 0.05, 1.0)), (0.3, 0.9, 0.4), emis=0.4))

def space(r, I, t):
    X = XS
    E = np.array([X - 160, 70, -300])
    I.append(it(r, 'sph', M(T(*E), S(40)), (0.2, 0.45, 0.85), spec=0.5))
    for k in range(5):
        d = np.array([math.cos(k*1.3)*0.6, math.sin(k*2.1)*0.6, 0.75]); d /= np.linalg.norm(d)
        I.append(it(r, 'sph', M(T(*(E + d*33)), S(12, 9, 12)), (0.3, 0.6, 0.3)))
    I.append(it(r, 'sph', M(T(X, -40, 0), S(42)), (0.72, 0.72, 0.74), spec=0.1))
    for k, (dx, dz, s_) in enumerate(((5, 8, 4), (-8, 3, 3), (2, -9, 5), (-3, 14, 2.5))):
        I.append(it(r, 'sph', M(T(X + dx, 1.4, dz), S(s_, 0.5, s_)), (0.55, 0.55, 0.57)))
    # lander + flag
    up = eob(ss(T_MOON - 0.2, T_MOON + 0.3, t)) if base(shot_of(t)[1]) == 'moon' else 1.0
    I.append(it(r, 'box', M(T(X, 3.0, 0), S(2.4, 1.4, 2.4)), (0.85, 0.7, 0.3), spec=1.0, shin=80))
    for sx in (-1, 1):
        for sz in (-1, 1):
            I.append(it(r, 'cyl', seg((X + sx*1.0, 3.0, sz*1.0), (X + sx*2.0, 1.9, sz*2.0), 0.08), (0.7, 0.7, 0.72)))
    I.append(it(r, 'cyl', M(T(X + 4, 1.9, 2), S(0.06, 3.0*up + 0.01, 0.06)), (0.9, 0.9, 0.9)))
    I.append(it(r, 'box', M(T(X + 4.8, 1.9 + 2.6*up, 2), S(1.6*up + 0.01, 1.0*up + 0.01, 0.04)), (0.95, 0.95, 0.95)))
    I.append(it(r, 'sph', M(T(X + 400, 200, -900), S(40)), (1.0, 0.95, 0.8), emis=1.0, noshadow=True))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if space_shot(bn): space(r, I, t); return I
    line = 0.0
    if bn == 'secs': line = ss(T_120 - 0.1, T_120 + 0.3, t)
    if bn in ('half', 'wait', 'yes'): line = 1.0
    best = ss(st(9), en(9) + 0.2, t) if bn == 'best' else (1.0 if bn == 'gust' else 0.0)
    beach(r, I, t, line, best)
    if bn in ('hook', 'half', 'end'): jet(r, I, t)
    if bn == 'best': jet(r, I, t, x0=0.0, z=30.0)
    warp = 0.0; hip = 0.0
    if bn == 'hips': hip = 0.18*math.sin((t - T_WIGGLE)*10)*ss(T_HIPS - 0.6, T_HIPS, t); warp = hip*0.5
    if bn == 'yes' and t > T_PILOT: hip = 0.15*math.sin(t*9); warp = hip*0.5
    if bn == 'dec' and n != 'dec3':
        # pilot climbs on: flyer empty until "flat"
        pass
    flyer(r, I, t, warp=warp, hip=hip)
    return I

RNG = np.random.default_rng(5).random((3000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if space_shot(bn):
        for j in range(500):
            sd = RNG[j]
            th = sd[0]*2*math.pi; ph = (sd[1] - 0.5)*2.6
            p = np.array([XS + 600*math.cos(th)*math.cos(ph), 600*math.sin(ph), 600*math.sin(th)*math.cos(ph)])
            out.append([*p, 1.2 + 1.5*sd[2], 1.0, 1.0, 0.95])
        return np.array(out, 'f4')
    # blowing sand near the camera target
    c = flyer_state(t)[0]
    for j in range(260):
        sd = RNG[600 + j]
        u = (t*0.9 + sd[0]) % 1.0
        p = np.array([c[0] + 14 - u*28, 0.1 + sd[1]*1.5, (sd[2] - 0.5)*14])
        out.append([*p, 0.025, 0.92, 0.82, 0.62])
    if bn == 'gust' and t > T_GUST - 0.1:
        for j in range(240):
            sd = RNG[1000 + j]
            u = cl((t - T_GUST)*1.1 + sd[0]*0.2)
            p = c + np.array([(sd[1] - 0.5)*6 + u*8, 0.2 + u*3*sd[2], (sd[3] - 0.5)*6])
            out.append([*p, 0.06 + 0.08*sd[4], 0.9, 0.8, 0.6])
    if bn in ('rail', 'secs') and t > T_LIFTS - 0.3:
        for j in range(120):
            sd = RNG[1400 + j]
            u = (t*1.6 + sd[0]) % 1.0
            p = c + np.array([-1.5 - u*4, 1.3 + (sd[1] - 0.5)*0.8, (sd[2] - 0.5)*3.4 + (1.6 if j % 2 else -1.6)])
            out.append([*p, 0.03, 0.85, 0.85, 0.85])
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    p = flyer_state(t)[0]
    return dict(pilot=p + np.array([0.2, 0.7, -0.3]), jet=np.array([35.0, 9.0, JETZ]), flyer=p + np.array([0, 1.4, 0]),
                land=np.array([LAND, 2.4, 1.6]), engine=p + np.array([-0.1, 1.2, 0.55]))

IMPACTS = sorted([(0.2, 1.0), (T_SHORTER, 0.8), (T_JUMBO0, 0.9), (T_NEXT, 1.0), (T_1903, 0.8), (T_FLAT, 0.7), (T_WIGGLE, 0.7),
                  (T_LIFTS, 1.0), (T_12, 0.8), (T_120, 0.9), (T_HALF, 1.0), (T_ENGINE, 0.6), (T_852, 1.0), (T_GUST, 1.0),
                  (T_NEVER, 0.7), (T_MOON, 1.0), (T_CLIMB, 0.6)])
GLITCH = [T_NEXT, T_WAIT, T_GUST]

PS_ = lambda t: flyer_state(t)[0]
C = {
 'hook': [((1, 2.2, -12), (14, 5.5, 12), 60), ((3, 2.4, -11), (15, 5.5, 12), 56)],
 'hook2': [((30, 48, -42), (32, 2, 14), 56), ((30, 44, -38), (32, 2, 14), 54)],
 'tease': [((XS + 14, 8, 20), (XS, 3, 0), 50), ((XS + 10, 6, 15), (XS + 1, 3, 0), 46)],
 'tease2': [((XS - 120, 30, 120), (XS - 20, 0, -20), 50), ((XS - 100, 25, 100), (XS - 20, 0, -20), 50)],
 'dec': [((-55, 9, 40), (-10, 2, 0), 48), ((-48, 7, 34), (-10, 2, 0), 46)],
 'dec2': [((-4, 3.2, 7), (-10, 1, 0), 48), ((-5, 3.0, 6), (-10, 1, 0), 44)],
 'dec3': [((-7.6, 2.4, 2.6), (-9.8, 0.9, -0.3), 46), ((-7.9, 2.2, 2.2), (-9.8, 0.9, -0.3), 40)],
 'hips': [((-8.4, 1.7, 1.6), (-10, 0.75, -0.3), 50), ((-8.6, 1.6, 1.4), (-10, 0.75, -0.3), 46)],
 'hips2': [((-6, 2.2, 9), (-10, 1.4, 0), 50), ((-5.5, 2.0, 8.5), (-10, 1.4, 0), 50)],
 'rail': [((-2, 1.0, 9), (-9, 1.0, 0), 48), ((0, 1.2, 10), (-6, 1.2, 0), 50)],
 'rail2': [((8, 2.0, 12), (1, 2.5, 0), 50), ((10, 3.0, 13), (3, 3.0, 0), 52)],
 'secs': 'follow',
 'secs2': 'follow',
 'half': [((-30, 50, 80), (35, 2, 14), 48), ((-24, 56, 76), (35, 2, 14), 48)],
 'half2': [((35, 90, 20), (35, 0, 14), 54), ((35, 95, 18), (35, 0, 14), 54)],
 'wait': [((LAND + 6, 2.0, 6), (LAND, 1.2, 0), 50), ((LAND + 5, 1.8, 5), (LAND, 1.2, 0), 46)],
 'wait2': [((LAND + 3, 1.2, 3.5), (LAND, 1.0, 0), 46), ((LAND + 2.6, 1.1, 3.0), (LAND, 1.0, 0), 42)],
 'yes': [((LAND - 4, 2.0, 3.0), (LAND - 1, 1.4, 0.8), 48), ((LAND - 3.5, 1.8, 2.6), (LAND - 1, 1.4, 0.8), 44)],
 'yes2': [((LAND + 1.6, 1.6, 1.7), (LAND, 0.75, -0.3), 50), ((LAND + 1.4, 1.5, 1.5), (LAND, 0.75, -0.3), 46)],
 'best': [((-20, 40, 60), (60, 2, -8), 52), ((40, 60, 90), (120, 2, -8), 54)],
 'best2': [((130, 140, 150), (130, 0, -8), 54), ((130, 160, 160), (130, 0, -8), 54)],
 'gust': [((BEST - 4, 3, 12), (BEST + 1, 1.5, -8), 52), ((BEST - 3, 3, 11), (BEST + 2, 2, -7), 50)],
 'gust2': [((BEST + 10, 4, 4), (BEST + 3, 1, -6), 50), ((BEST + 9, 3.5, 3), (BEST + 3, 1, -6), 46)],
 'moon': [((XS + 30, 10, 40), (XS, 2, 0), 50), ((XS + 16, 6, 20), (XS + 2, 3, 1), 46)],
 'moon2': [((XS + 9, 3.5, 9), (XS + 3, 3, 1), 44), ((XS + 8, 3.2, 8), (XS + 3.5, 3.2, 1.5), 40)],
 'end': [((6, 3.0, -14), (16, 5.5, 12), 56), ((1, 2.2, -12), (14, 5.5, 12), 60)],
 'end2': [((1, 2.2, -12), (14, 5.5, 12), 60), ((1, 2.2, -12), (14, 5.5, 12), 60)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    if C[n] == 'follow':
        p = flyer_state(t)[0]
        if n == 'secs2': e = p + np.array([-8, 5, 16]); tg = p + np.array([-2, 1.0, 0]); f = 56.0
        else: e = p + np.array([-7, 1.5, 10]); tg = p + np.array([1, 1.0, 0]); f = 52.0
    else:
        (e0, t0_, f0), (e1, t1_, f1) = C[n]
        u = ease((t - a)/max(0.1, b - a))
        e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    sc_ = 1.0 if np.linalg.norm(np.asarray(e) - np.asarray(tg)) < 20 else 6.0
    e = np.asarray(e, float) + np.array([math.sin(t*0.7)*0.01 + sh*sc_*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*sc_*math.sin(t*57), 0])
    return e, tg, f, n
FOG = (120.0, 1400.0)
