import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M

TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']; DUR = TM['total']
def wt(sent, word, which='t0', occ=0):
    k = 0
    for w in WORDS:
        if w['s'] == sent and w['w'].strip('.,?!:').lower().startswith(word.lower()):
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

NAMES = ['hook', 'crash', 'body', 'tank', 'notclose', 'harder', 'wild', 'soft', 'fold',
         'wait', 'nope', 'both', 'lose', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_CRUSHED = wt(0, 'crushed'); T_DRIVER = wt(0, 'driver'); T_WALKED = wt(0, 'walked')
T_STOPS = wt(1, 'stops'); T_BLINK = wt(1, 'blink')
T_BODY = wt(2, 'body'); T_FLY = wt(2, 'flying'); T_EGG2 = wt(2, 'egg')
T_OLD = wt(3, 'old'); T_HARD3 = wt(3, 'hard'); T_TANK3 = wt(3, 'tank')
T_NOT = wt(4, 'not')
T_FASTER = wt(5, 'faster'); T_HIT = wt(5, 'hit'); T_HARDER = wt(5, 'harder')
T_WILD = wt(6, 'wild')
T_FRONT = wt(7, 'front'); T_SOFT = wt(7, 'soft'); T_PURPOSE = wt(7, 'purpose'); T_CRUMPLE = wt(7, 'crumple')
T_FOLDS = wt(8, 'folds'); T_SLOWLY = wt(8, 'slowly'); T_EGG8 = wt(8, 'egg'); T_HANDS = wt(8, 'hands')
T_WAIT = wt(9, 'wait'); T_SQUISH = wt(9, 'squishes')
T_NOPE = wt(10, 'nope'); T_MIDDLE = wt(10, 'middle'); T_CAGE = wt(10, 'cage')
T_SOFT11 = wt(11, 'soft'); T_GENTLY = wt(11, 'gently'); T_CAGE11 = wt(11, 'cage'); T_SAFE = wt(11, 'safe')
T_LOSES = wt(12, 'loses'); T_WIN = wt(12, 'win')
T_TANK13 = wt(13, 'tank')
T_BALL = T_FRONT        # audio.py: breakdown drops into the reveal
WILD_I = 6

# ---------------- car geometry (local frame, ground y=0, front = +x) ----------------
WX = 4.0                       # wall face (world x)
FX0, FX1 = 1.0, 3.6            # crumple-zone span (local x)
LF = FX1 - FX0; NSEG = 5; CRUSH = 0.62
HZ = 1.0
def crash(t):
    """(mode, t_imp, crush_duration) for the shot, or None"""
    n = shot_of(t)[1]
    if n == 'hook': return ('soft', 0.3, 0.45)
    if n == 'crash': return ('rigid', T_STOPS + 0.05, 0.0)
    if n == 'notclose': return ('rigid', T_NOT, 0.0)
    if n == 'fold': return ('soft', st(8) + 0.25, T_HANDS - st(8) - 0.2)
    if n == 'both': return ('soft', st(11) + 0.2, T_GENTLY - st(11) + 0.1)
    return None
def crush(t):
    n = shot_of(t)[1]
    c = crash(t)
    if c:
        mode, ti, d = c
        if mode == 'rigid': return 0.0
        return ease((t - ti)/d)**0.8 if t > ti else 0.0
    if n in ('wait', 'nope', 'lose', 'end'): return 1.0
    return 0.0
def tank(t):
    n = shot_of(t)[1]
    if n == 'tank': return eob((t - T_HARD3 + 0.1)/0.5)
    if n in ('notclose', 'harder'): return 1.0
    return 0.0
def car_x(t):
    n = shot_of(t)[1]
    c = crash(t)
    base = WX - FX1
    if c:
        mode, ti, d = c
        v = 9.0 if mode == 'rigid' or n == 'hook' else 4.5
        if t < ti: return base - v*(ti - t)
        if mode == 'rigid':
            u = t - ti; return base - 0.35*math.sin(min(u, 0.5)/0.5*math.pi)*math.exp(-u*3)
        return base + LF*CRUSH*crush(t)
    if n in ('body', 'harder'): return base
    if n in ('wait', 'nope', 'lose', 'end'): return base + LF*CRUSH
    return base - 3.0
def jolt(t):
    """recent impact strength 0..1 (for dummy + sparks)"""
    c = crash(t)
    if not c: return 0.0
    mode, ti, d = c
    if t < ti: return 0.0
    return math.exp(-(t - ti)*(9 if mode == 'rigid' else 2.0))

def lean(t):
    """dummy forward lean (rad)"""
    n = shot_of(t)[1]; c = crash(t)
    if n == 'body': return 1.05*ease((t - T_BODY + 0.1)/0.9)
    if n == 'harder':
        u = t - T_HIT + 0.05
        return 1.15*(ease(u/0.12) if u < 0.4 else math.exp(-(u - 0.4)*2.5)) if u > 0 else 0.05
    if n == 'crash':
        ti = c[1]; u = t - ti
        return 0.9*ease(u/0.18) if u > 0 else 0.0
    if n == 'notclose':
        ti = c[1]; u = t - ti
        return 1.0*ease(u/0.12)*math.exp(-max(0, u - 0.3)*2) if u > 0 else 0.0
    if c and c[0] == 'soft':
        ti, d = c[1], c[2]; u = (t - ti)/d
        return 0.38*math.sin(math.pi*cl(u)) if u > 0 else 0.0
    if n == 'lose':
        return -0.15*ss(T_WIN - 0.1, T_WIN + 0.2, t)
    return 0.0
def squish(t):
    n = shot_of(t)[1]
    if n == 'wait': return ss(T_SQUISH - 0.1, T_SQUISH + 0.35, t)
    if n == 'nope': return 1.0 - eob((t - T_NOPE)/0.35)
    return 0.0
def cage(t):
    n = shot_of(t)[1]
    if n == 'nope': return ss(T_CAGE - 0.4, T_CAGE + 0.1, t)
    if n == 'both': return 0.6 + 0.4*ss(T_CAGE11 - 0.2, T_CAGE11 + 0.1, t)
    if n in ('lose',): return 0.5
    return 0.0
def zone_glow(t):
    n = shot_of(t)[1]
    if n == 'soft': return ss(T_SOFT - 0.15, T_SOFT + 0.2, t)*(0.75 + 0.25*math.sin(t*12))
    if n == 'fold': return 0.6
    if n == 'both': return 0.6*ss(T_SOFT11 - 0.2, T_SOFT11 + 0.1, t)
    return 0.0

def car_m(t): return T(car_x(t), 0, 0)
def W(t, p):
    v = car_m(t) @ np.array([*p, 1.0]); return v[:3]
def seg_x(t, i):
    """crushed segment centre + length (local)"""
    c = crush(t); Lc = LF*(1 - CRUSH*c)/NSEG
    return FX0 + Lc*(i + 0.5), Lc

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36))

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d

RED = (0.82, 0.16, 0.14); TANKC = (0.32, 0.35, 0.33); GLASS = (0.75, 0.88, 0.98); CAGEC = (0.25, 0.95, 0.45)
DUMMY = (0.98, 0.80, 0.15); CONC = (0.72, 0.71, 0.68); ROAD = (0.30, 0.31, 0.33); ZONE = (1.0, 0.80, 0.15)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    # road + stripes + wall
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(400, 1.0, 400)), ROAD, mat=5))
    for xs in np.arange(-60, 4, 3.0):
        I.append(it(r, 'box', M(T(xs, 0.005, 2.6), S(1.6, 0.01, 0.18)), (0.95, 0.95, 0.9)))
    I.append(it(r, 'box', M(T(WX + 0.8, 1.9, 0), S(1.6, 3.8, 7.0)), CONC, spec=0.2))
    for kk in range(7):
        I.append(it(r, 'box', M(T(WX - 0.01, 3.55, -3.0 + kk), S(0.04, 0.35, 0.5)), (0.1, 0.1, 0.1) if kk % 2 else (1.0, 0.8, 0.1)))
    Mc = car_m(t); tk = tank(t); sq = squish(t); cg = cage(t); zg = zone_glow(t); c = crush(t)
    body = tuple(lerp(RED, TANKC, tk))
    def bx(x0, x1, y0, y1, z0, z1, col, rot=None, **kw):
        m = Mc @ M(T((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
        if rot is not None: m = m @ rot
        return it(r, 'box', m @ S(x1-x0, y1-y0, z1-z0), col, **kw)
    # cabin squish factor (wait shot): roof drops
    cy1 = 2.25 - 0.55*sq; czs = 1.0 + 0.12*sq
    # floor, trunk, dashboard, far wall
    I.append(bx(-4.2, FX0, 0.35, 0.6, -HZ, HZ, body, spec=0.5))
    I.append(bx(-4.2, -2.3, 0.6, 1.3, -HZ, HZ, body, spec=0.5))
    I.append(bx(0.6, FX0, 0.6, 1.3, -HZ*0.95, HZ*0.95, (0.15, 0.15, 0.17)))
    I.append(bx(-2.3, FX0, 0.6, 1.3, -HZ, -HZ + 0.08, body, spec=0.5))
    # seat
    I.append(bx(-1.55, -0.75, 0.6, 0.85, -0.5, 0.5, (0.12, 0.12, 0.14)))
    I.append(bx(-1.6, -1.4, 0.85, 1.75, -0.5, 0.5, (0.12, 0.12, 0.14), rot=R((0, 0, 1), 0.12)))
    # steering wheel (disc)
    I.append(it(r, 'cyl', Mc @ M(T(0.25, 1.45, 0.0), R((0, 0, 1), 1.1), S(0.32, 0.05, 0.32)), (0.1, 0.1, 0.12)))
    # wheels
    for xw in (-3.1,):
        for zw in (-HZ, HZ - 0.3):
            I.append(it(r, 'cyl', Mc @ M(T(xw, 0.45, zw), R((1, 0, 0), math.pi/2), S(0.45, 0.3, 0.45)), (0.08, 0.08, 0.09)))
    # crumple zone: accordion segments
    for i in range(NSEG):
        xc, Lc = seg_x(t, i)
        sgn = 1 if i % 2 == 0 else -1
        rot = R((0, 0, 1), sgn*0.42*c)
        yo = sgn*0.12*c
        col = tuple(lerp(body, ZONE, zg*0.85))
        emis = 0.5*zg
        I.append(bx(xc - Lc/2 - 0.01, xc + Lc/2 + 0.01, 0.4 + yo, 1.25 - 0.25*(i/NSEG) + yo, -HZ*(1 + 0.08*c), HZ*(1 + 0.08*c), col, rot=rot, spec=0.6, emis=emis))
    # front wheel rides in the zone
    xfw, _ = seg_x(t, 2)
    for zw in (-HZ, HZ - 0.3):
        I.append(it(r, 'cyl', Mc @ M(T(xfw, 0.45, zw), R((1, 0, 0), math.pi/2), S(0.45, 0.3, 0.45)), (0.08, 0.08, 0.09)))
    # bumper
    xb = FX0 + LF*(1 - CRUSH*c)
    I.append(bx(xb - 0.12, xb + 0.02, 0.4, 0.75, -HZ, HZ, (0.15, 0.15, 0.16)))
    # headlights
    if c < 0.3:
        for zl in (-0.65, 0.65): I.append(bx(xb - 0.05, xb + 0.03, 0.85, 1.0, zl - 0.2, zl + 0.2, (1, 1, 0.85), emis=0.8))
    # tank armour plates
    if tk > 0.01:
        th = 0.18*tk
        I.append(bx(-4.3, FX1 + 0.1, 0.3, 1.35 + 0.1*tk, HZ, HZ + th, TANKC, spec=0.3))
        I.append(bx(-2.35, FX0 + 0.05, cy1 - 0.02, cy1 + 0.25*tk, -HZ - 0.05, HZ + 0.05, TANKC, spec=0.3))
        for xr in np.arange(-4.0, 3.5, 0.6):
            I.append(it(r, 'sph', Mc @ M(T(xr, 1.2, HZ + th), S(0.06*tk)), (0.55, 0.57, 0.55), spec=1.0))
    # cabin: pillars + roof rails (= the steel cage)
    pc = tuple(lerp(body, CAGEC, cg)); pe = 0.6*cg; pw = 0.10 + 0.06*cg
    for xp in (-2.3, -0.9, FX0 - 0.05):
        for zp in (-HZ, HZ):
            xt = xp + (0.5 if xp > 0 else 0.0)*0     # vertical pillars
            I.append(bx(xp - pw/2, xp + pw/2, 1.25, cy1, zp*czs - pw/2, zp*czs + pw/2, pc, spec=0.6, emis=pe))
    for zp in (-HZ, HZ):
        I.append(bx(-2.3, FX0, cy1 - pw, cy1, zp*czs - pw/2, zp*czs + pw/2, pc, spec=0.6, emis=pe))
        I.append(bx(-2.3, FX0, 1.25, 1.25 + pw, zp*czs - pw/2, zp*czs + pw/2, pc, spec=0.6, emis=pe))
        I.append(bx(-2.3, FX0, 0.35, 0.35 + pw, zp - pw/2, zp + pw/2, pc, spec=0.6, emis=pe))
    for xp in (-2.3, FX0 - 0.05):
        I.append(bx(xp - pw/2, xp + pw/2, cy1 - pw, cy1, -HZ, HZ, pc, spec=0.6, emis=pe))
    # roof panel (thin, see-through enough when squished turns red)
    rc = tuple(lerp(body, (1.0, 0.25, 0.2), sq))
    I.append(bx(-2.3, FX0, cy1 - 0.04, cy1, -HZ*czs, HZ*czs, rc, spec=0.5, alpha=0.9, order=2))
    # dummy (hips at seat), leans forward around hip
    ln = lean(t)
    hip = Mc @ M(T(-1.15, 0.9, 0.0), R((0, 0, 1), -ln + 0.12))
    dcol = tuple(lerp(DUMMY, (1.0, 0.25, 0.2), ss(T_HIT, T_HIT + 0.1, t) * (1 - ss(T_HIT + 0.6, T_HIT + 1.0, t)) if n == 'harder' else 0))
    I.append(it(r, 'cyl', hip @ M(T(0, -0.05, 0), S(0.2, 0.72, 0.22)), dcol, spec=0.5))
    I.append(it(r, 'sph', hip @ M(T(0, 0.92, 0), S(0.2)), dcol, spec=0.6))
    I.append(it(r, 'box', hip @ M(T(0.17, 0.95, 0), S(0.05, 0.06, 0.3)), (0.1, 0.1, 0.1)))
    # legs
    I.append(bx(-1.15, 0.45, 0.72, 0.9, -0.3, -0.08, dcol)); I.append(bx(-1.15, 0.45, 0.72, 0.9, 0.08, 0.3, dcol))
    # seatbelt glimpse
    I.append(it(r, 'box', hip @ M(T(0.2, 0.4, 0), R((0, 0, 1), 0.6), S(0.04, 0.8, 0.46)), (0.2, 0.2, 0.25)))
    # windows: near side glass + windscreen
    I.append(bx(-2.3, FX0, 0.6, cy1, HZ*czs - 0.02, HZ*czs, GLASS, alpha=0.14, order=4, fres=0.3, noshadow=True))
    I.append(bx(-2.3, FX0, 0.6, cy1, -HZ*czs, -HZ*czs + 0.02, GLASS, alpha=0.25, order=3, noshadow=True))
    I.append(bx(FX0 - 0.06, FX0, 1.25, cy1, -HZ, HZ, GLASS, alpha=0.18, order=4, noshadow=True))
    return I

def glows(t): return []
RNG = np.random.default_rng(7)
PS = RNG.random((3000, 7))
def particles(t):
    k, n, a, b = shot_of(t); out = []
    c = crash(t)
    if c and t > c[1]:
        u = t - c[1]
        if u < 1.2:
            p0 = np.array([WX - 0.05, 0.9, 0.0])
            for kk in range(260):
                sd = PS[kk]; life = u*(0.7 + 0.6*sd[0])
                if life > 0.9: continue
                v = np.array([-2.0 - 5*sd[1], 1.0 + 4*sd[2], (sd[3] - 0.5)*9])
                p = p0 + v*life + np.array([0, -4.9*life*life, 0])
                if p[1] < 0.02: continue
                col = (1.0, 0.75 + 0.25*sd[4], 0.3) if sd[5] < 0.6 else (0.85, 0.95, 1.0)
                out.append([*p, 0.04*(1 - life), *col])
    if n == 'lose' and t > T_WIN - 0.05:
        u = t - T_WIN + 0.05
        hp = W(t, (-1.15, 2.0, 0.0))
        for kk in range(220):
            sd = PS[kk + 500]; life = u*(0.6 + 0.6*sd[0])
            if life > 1.6: continue
            v = np.array([(sd[1] - 0.5)*7, 1.5 + 2.5*sd[2], (sd[3] - 0.5)*7])
            p = hp + v*life + np.array([0, -4.0*life*life, 0])
            col = [(0.3, 1.0, 0.5), (1.0, 0.85, 0.2), (0.4, 0.7, 1.0)][int(sd[4]*3)]
            out.append([*p, 0.06, *col])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'body':
        g_ = ease((t - T_FLY + 0.1)/0.35)
        p0 = W(t, (-1.4, 2.6, 1.1)); A.append((p0, p0 + np.array([1.8*g_, 0, 0]), (255, 80, 70), g_))
    if n == 'harder':
        g_ = ease((t - T_HIT + 0.1)/0.25)
        p0 = W(t, (-1.6, 2.7, 1.1)); A.append((p0, p0 + np.array([2.2*g_, 0, 0]), (255, 60, 60), g_))
    if n == 'tank':
        g_ = ease((t - T_OLD)/0.35)
    return A

def anchors(t):
    xz, _ = seg_x(t, 2)
    return dict(zone=W(t, (xz, 1.1, HZ)), head=W(t, (-1.15 + 0.92*math.sin(lean(t) - 0.12), 0.9 + 0.92*math.cos(lean(t) - 0.12), 0.0)),
                cage=W(t, (-0.9, cage_top(t), HZ)), wall=np.array([WX, 2.6, 2.0]), roof=W(t, (-0.6, cage_top(t), 0.0)),
                armor=W(t, (-1.5, 1.0, HZ + 0.18)))
def cage_top(t): return 2.25 - 0.55*squish(t)

IMPACTS = sorted([(0.3, 1.0), (T_DRIVER, 0.5), (T_STOPS + 0.05, 1.0), (T_FLY, 0.6), (T_TANK3, 0.8), (T_NOT, 1.0),
                  (T_HIT, 1.0), (T_WILD, 0.6), (T_SOFT, 0.9), (T_CRUMPLE, 0.8), (st(8) + 0.25, 0.5), (T_WAIT, 0.7),
                  (T_SQUISH, 0.9), (T_NOPE, 0.9), (T_CAGE, 0.9), (st(11) + 0.2, 0.6), (T_LOSES, 0.6), (T_WIN, 0.9), (T_TANK13, 0.5)])
GLITCH = [T_NOT, T_WAIT]

C = {
 'hook': [((2.5, 4.2, 15.0), (1.0, 1.1, 0.0), 42), ((2.8, 3.6, 12.5), (1.4, 1.2, 0.0), 40)],
 'crash': [((1.5, 4.2, 16.0), (-0.5, 1.1, 0.0), 44), ((2.5, 4.0, 15.0), (0.3, 1.1, 0.0), 42)],
 'body': [((0.6, 3.0, 9.5), (-0.3, 1.5, 0.0), 44), ((0.8, 2.8, 8.5), (-0.1, 1.5, 0.0), 42)],
 'tank': [((3.5, 4.8, 15.5), (-2.9, 1.1, 0.0), 44), ((5.0, 4.2, 14.0), (-2.6, 1.1, 0.0), 42)],
 'notclose': [((2.0, 4.2, 15.5), (0.3, 1.1, 0.0), 44), ((2.5, 3.8, 13.5), (0.6, 1.1, 0.0), 42)],
 'harder': [((0.8, 3.6, 12.0), (-0.3, 1.5, 0.0), 42), ((0.8, 3.3, 10.5), (-0.2, 1.5, 0.0), 40)],
 'wild': [((0, 5, 14), (-2.9, 1.0, 0.0), 46), ((0, 5, 14), (-2.9, 1.0, 0.0), 46)],
 'soft': [((6.5, 4.2, 11.0), (-0.6, 1.0, 0.0), 42), ((5.0, 3.6, 9.5), (-0.4, 0.9, 0.0), 40)],
 'fold': [((2.5, 4.2, 15.0), (1.0, 1.0, 0.0), 44), ((2.8, 3.8, 13.0), (1.6, 1.0, 0.0), 42)],
 'wait': [((3.0, 4.8, 11.5), (1.3, 1.4, 0.0), 44), ((2.8, 4.4, 10.0), (1.3, 1.4, 0.0), 42)],
 'nope': [((-1.0, 4.8, 11.5), (1.3, 1.4, 0.0), 44), ((1.0, 5.0, 11.0), (1.3, 1.4, 0.0), 42)],
 'both': [((3.0, 5.2, 16.0), (0.6, 1.1, 0.0), 44), ((3.2, 4.8, 14.5), (1.2, 1.1, 0.0), 44)],
 'lose': [((3.0, 4.2, 12.5), (1.3, 1.5, 0.0), 42), ((2.8, 3.8, 11.0), (1.3, 1.6, 0.0), 40)],
 'end': [((3.0, 4.2, 13.0), (1.5, 1.2, 0.0), 44), ((3.5, 8.0, 26.0), (1.0, 1.5, 0.0), 46)],
}
SHADOW = {n: ((0, 0, 0), 10) for n in NAMES}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n == 'wild':   # orbit around the car
        ang = 0.9 - 1.6*u
        e = np.array([-2.9 + 15.0*math.sin(ang), 5.0, 15.0*math.cos(ang)])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
