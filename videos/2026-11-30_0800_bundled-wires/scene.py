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

NAMES = ['hook', 'voltage', 'corona', 'rain', 'fix', 'notclose', 'heavy', 'wild',
         'split', 'wait', 'nope', 'wind', 'spacer', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_CRACK = wt(0, 'crackle'); T_LEAK = wt(0, 'leaking')
T_VOLT = wt(1, 'voltage'); T_AIR = wt(1, 'air'); T_BREAK = wt(1, 'break')
T_CORONA = wt(2, 'corona'); T_HISS = wt(2, 'hisses'); T_BUZZ = wt(2, 'buzzes'); T_WASTE = wt(2, 'wastes')
T_RAIN = wt(3, 'rain'); T_DROP = wt(3, 'droplets'); T_WORSE = wt(3, 'worse')
T_FIX = wt(4, 'fix'); T_THICK = wt(4, 'thicker'); T_WEAK = wt(4, 'weaker')
T_NOT = wt(5, 'not')
T_HEAVY = wt(6, 'heavy'); T_BIGGER = wt(6, 'bigger')
T_WILD = wt(7, 'wild')
T_SPLIT = wt(8, 'split'); T_TWO = wt(8, 'two'); T_THREE = wt(8, 'three'); T_FOUR = wt(8, 'four')
T_WAIT = wt(9, 'wait'); T_MORE = wt(9, 'more')
T_NOPE = wt(10, 'nope'); T_PACKED = wt(10, 'packed'); T_SHARE = wt(10, 'share'); T_DROPS = wt(10, 'drops')
T_WIND = wt(11, 'wind'); T_SWING = wt(11, 'swing'); T_SLAM = wt(11, 'slam')
T_SPACER = wt(12, 'spacer'); T_CLAMPS = wt(12, 'clamps')
T_SPOT = wt(13, 'spot'); T_FRAMES = wt(13, 'frames')
T_BALL = T_SPLIT   # audio.py: reveal drop
WILD_I = 7

# ---------------- line geometry: span along x, towers at x = +-LH ----------------
LH = 20.0; HA = 12.0
def sag(t):
    n = shot_of(t)[1]
    if n == 'notclose': return 2.5 + 1.3*ss(T_NOT - 0.1, T_NOT + 0.5, t)
    if n == 'heavy': return 3.8
    return 2.5
def cy(x, t): return HA - sag(t)*(1 - (x/LH)**2)
SPLIT_SET = ('split', 'wait', 'nope', 'wind', 'spacer', 'end')

def n_sub(t):
    k, n, a, b = shot_of(t)
    if n in SPLIT_SET[1:]: return 4
    if n == 'split':
        return 1 + (t >= T_TWO - 0.05) + (t >= T_THREE - 0.05) + (t >= T_FOUR - 0.05)
    return 1
SP = 0.30
CONF = {1: [(0, 0)], 2: [(0, -SP), (0, SP)], 3: [(SP*0.95, 0), (-SP*0.6, -SP*0.9), (-SP*0.6, SP*0.9)],
        4: [(SP*0.75, -SP*0.75), (SP*0.75, SP*0.75), (-SP*0.75, SP*0.75), (-SP*0.75, -SP*0.75)]}
SWITCH = {2: T_TWO - 0.05, 3: T_THREE - 0.05, 4: T_FOUR - 0.05}
def sub_offsets(t):
    """(dy, dz) per sub-conductor at mid-span (before wind)"""
    n = n_sub(t)
    if shot_of(t)[1] == 'split' and n > 1:
        u = eob((t - SWITCH[n])/0.35)
        prev = CONF[n-1]
        out = []
        for i, c in enumerate(CONF[n]):
            p = prev[i] if i < len(prev) else (0, 0)
            out.append(tuple(lerp(p, c, u)))
        return out
    return CONF[n]

def wire_r(t):
    k, n, a, b = shot_of(t)
    if n in SPLIT_SET: return 0.055
    if n == 'fix': return 0.055 + 0.09*eob((t - T_THICK)/0.5)
    if n in ('notclose', 'heavy', 'wild'): return 0.145
    return 0.055

N_SP = [-14.0, -7.0, 0.0, 7.0, 14.0]
SP_T = [T_SPACER - 0.25 + 0.18*i for i in range(5)]
SP_ORDER = [2, 1, 3, 0, 4]   # mid-span spacer first
def spacer_vis(t, j):
    n = shot_of(t)[1]
    if n == 'end': return 1.0
    if n != 'spacer': return 0.0
    return eob((t - SP_T[SP_ORDER.index(j)])/0.3)
def wind_amp(t):
    n = shot_of(t)[1]
    if n == 'wind': return ss(T_WIND - 0.3, T_WIND + 0.4, t)
    if n == 'spacer': return 1 - ss(T_SPACER, T_CLAMPS + 0.4, t)
    return 0.0
W_FREQ = 2*math.pi*1.1
PH = [0.0, 1.9, 3.6, 5.1]
def squeeze(t, i):
    """0..1: how far sub i is pushed towards the bundle centre at mid-span"""
    return wind_amp(t)*0.88*max(0.0, math.sin(W_FREQ*t + PH[i]*0.25))**3
def sway(t): return wind_amp(t)*0.35*math.sin(W_FREQ*0.5*t)

def sub_point(x, t, i, offs):
    env = math.sin(math.pi*(x + LH)/(2*LH))
    dy, dz = offs[i]
    sq = squeeze(t, i)*env
    # spacers hold the spacing locally
    hold = 0.0
    for j, xs in enumerate(N_SP):
        v = spacer_vis(t, j)
        if v > 0: hold = max(hold, v*math.exp(-((x - xs)/2.5)**2))
    sq *= (1 - hold)
    sw = sway(t)*env
    return np.array([x, cy(x, t) + dy*(1 - sq), dz*(1 - sq) + sw])

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(20)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36)); r.mesh('rb', g.superellipsoid(0.25, 0.25, 20, 40))
    circ = [(0, math.cos(a), math.sin(a)) for a in np.linspace(0, 2*math.pi, 48, endpoint=False)]
    r.mesh('ring', g.tube(circ, 0.11, n=8, closed=True))

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d
def bx(r, x0, x1, y0, y1, z0, z1, col, **kw):
    return it(r, 'box', M(T((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), S(x1-x0, y1-y0, z1-z0)), col, **kw)
def seg(r, p0, p1, rad, col, **kw):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); d = p1 - p0; L = float(np.linalg.norm(d))
    if L < 1e-6: return None
    u = d/L; y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, float(np.dot(y, u)))
    Rm = R(tuple(ax/s_), ang) if s_ > 1e-6 else (np.eye(4) if u[1] > 0 else R((1, 0, 0), math.pi))
    return it(r, 'cyl', M(T(*p0), Rm, S(rad, L, rad)), col, **kw)
def segbox(r, p0, p1, w, col, **kw):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); d = p1 - p0; L = float(np.linalg.norm(d))
    u = d/L; y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, float(np.dot(y, u)))
    Rm = R(tuple(ax/s_), ang) if s_ > 1e-6 else np.eye(4)
    return it(r, 'box', M(T(*((p0 + p1)/2)), Rm, S(w, L, w)), col, **kw)

STEEL = (0.60, 0.62, 0.66); WIRE = (0.50, 0.52, 0.56); ALU = (0.82, 0.84, 0.88)
SPCOL = (1.0, 0.62, 0.15); GLASS = (0.55, 0.75, 0.70)

def tower_scale(t):
    n = shot_of(t)[1]
    if n == 'heavy': return 1.0 + 0.55*eob((t - T_BIGGER + 0.05)/0.5)
    return 1.0

def tower(r, xc, sc_=1.0, near=True):
    """lattice tower at x=xc; crossarm reaches over z=0 where the insulator hangs"""
    I = []; Ht = 15.0; zc = -3.2
    wb = 2.4*sc_; wt_ = 0.7*sc_; lw = 0.16*sc_
    def leg(sx, sz, y): f = y/Ht; w = wb*(1-f) + wt_*f; return np.array([xc + sx*w/2, y, zc + sz*w/2])
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for c in corners: I.append(segbox(r, leg(*c, 0), leg(*c, Ht), lw, STEEL, spec=0.4))
    if near:
        lv = np.linspace(0, Ht, 7)
        for k in range(6):
            for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)):
                ca, cb = corners[a_], corners[b_]
                I.append(segbox(r, leg(*ca, lv[k]), leg(*cb, lv[k+1]), lw*0.45, STEEL, spec=0.3))
                I.append(segbox(r, leg(*ca, lv[k+1]), leg(*cb, lv[k+1]), lw*0.5, STEEL, spec=0.3))
    # crossarm
    ya = HA + 1.9
    I.append(bx(r, xc - 0.25*sc_, xc + 0.25*sc_, ya - 0.2*sc_, ya + 0.2*sc_, zc - 2.5, 1.0, STEEL, spec=0.4))
    I.append(segbox(r, (xc, ya, 0.8), (xc, Ht, zc), lw*0.6, STEEL))
    # insulator string
    I.append(seg(r, (xc, HA, 0), (xc, ya, 0), 0.05, (0.4, 0.4, 0.42)))
    for k in range(7):
        I.append(it(r, 'cyl', M(T(xc, HA + 0.25 + k*0.22, 0), S(0.22, 0.05, 0.22), T(0, -0.5, 0)), GLASS, spec=1.0, shin=90))
    return I

def wire_items(r, t, xs=None):
    I = []; n = n_sub(t); offs = sub_offsets(t); rw = wire_r(t)
    xs = np.linspace(-LH, LH, 41) if xs is None else xs
    for i in range(n):
        pts = [sub_point(x, t, i, offs) for x in xs]
        for p0, p1 in zip(pts[:-1], pts[1:]):
            I.append(seg(r, p0, p1, rw, WIRE, spec=0.8, shin=70))
    # yoke at the insulators
    if n > 1:
        for xe in (-LH, LH):
            for i in range(n):
                I.append(segbox(r, (xe, HA, 0), sub_point(xe, t, i, offs), 0.05, STEEL))
    # spacer dampers
    for j, x in enumerate(N_SP):
        v = spacer_vis(t, j)
        if v <= 0.01 or n < 4: continue
        hub = np.array([x, cy(x, t), sway(t)*math.sin(math.pi*(x + LH)/(2*LH))])
        ps = [sub_point(x, t, i, offs) for i in range(4)]
        I.append(it(r, 'sph', M(T(*hub), S(0.11*v)), SPCOL, spec=0.6, emis=0.2))
        for p in ps:
            q = hub + (p - hub)*v
            I.append(segbox(r, hub, q, 0.06, SPCOL, spec=0.5, emis=0.15))
            I.append(it(r, 'sph', M(T(*q), S(0.085*v)), (0.25, 0.25, 0.28), spec=0.4))
        for a_ in range(4):
            I.append(segbox(r, hub + (ps[a_] - hub)*0.55*v, hub + (ps[(a_+1) % 4] - hub)*0.55*v, 0.04, SPCOL, spec=0.5))
    return I

# ---------------- electric field rings ----------------
RED = (1.0, 0.25, 0.2); YEL = (1.0, 0.80, 0.2); GRN = (0.3, 0.95, 0.45)
RING_X = [0.0, 0.8]
def field_state(t):
    """returns list of (centre_offset (dy,dz), base_radius, color, strength) or []"""
    k, n, a, b = shot_of(t)
    if n == 'voltage': return [((0, 0), 0.055, RED, ss(T_VOLT - 0.1, T_VOLT + 0.4, t))]
    if n == 'corona': return [((0, 0), 0.055, RED, 1.0)]
    if n == 'fix':
        u = ss(T_THICK, T_WEAK + 0.3, t)
        return [((0, 0), wire_r(t), tuple(lerp(RED, YEL, u)), 1.0 - 0.35*u)]
    if n == 'wait':
        return [(o, 0.055, RED, ss(T_MORE - 0.1, T_MORE + 0.3, t)) for o in CONF[4]]
    if n == 'nope':
        u = ss(T_SHARE - 0.1, T_DROPS + 0.3, t)
        return [(o, 0.055, tuple(lerp(RED, GRN, u)), 1.0 - 0.45*u) for o in CONF[4]]
    return []
def ring_items(r, t):
    I = []
    for (dy, dz), r0, col, s_ in field_state(t):
        if s_ <= 0.01: continue
        many = len(field_state(t)) > 1
        for x in RING_X:
            c = np.array([x, cy(x, t) + dy, dz])
            for k in range(2):
                ph = (t*1.4 + k/2 + x*0.13) % 1.0
                rad = r0 + 0.03 + ph*(0.16 if many else 0.3)*s_
                al = (1 - ph)*0.85*s_
                I.append(it(r, 'ring', M(T(*c), S(0.5, rad, rad)), col, alpha=al, emis=0.9, order=3, center=tuple(c), noshadow=True))
    return I

RNG = np.random.default_rng(7)
FAR_T = [-LH - 40*k for k in range(1, 4)] + [LH + 40*k for k in range(1, 4)]
TREES = [(RNG.uniform(-120, 120), RNG.uniform(-90, -12), RNG.uniform(1.5, 3.5)) for _ in range(70)] + \
        [(RNG.uniform(-120, 120), RNG.uniform(12, 60), RNG.uniform(1.5, 3.5)) for _ in range(30)]

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(bx(r, -500, 500, -1.0, 0.0, -500, 500, (0.36, 0.50, 0.28), spec=0.05))
    for (x, z, s_) in TREES:
        if math.hypot(x - e[0], z - e[2]) < s_*2 + 4: continue
        I.append(it(r, 'ell', M(T(x, s_*0.9, z), S(s_*0.8, s_*1.1, s_*0.8)), (0.20, 0.38, 0.20), spec=0.05))
    ts = tower_scale(t)
    for xc in (-LH, LH): I += tower(r, xc, ts, True)
    if n in ('heavy', 'end', 'wild', 'notclose'):
        for xc in FAR_T: I += tower(r, xc, ts if n == 'heavy' else 1.0, False)
        # far spans (simple sagging wires)
        for xc in FAR_T:
            x0 = xc - 40 if xc > 0 else xc; x0 = xc if xc < 0 else xc - 40
            xs = np.linspace(x0, x0 + 40, 13)
            for o in (CONF[4] if n == 'end' else CONF[1]):
                pts = [np.array([x, HA - 2.5*(1 - ((x - x0 - 20)/20)**2) + o[0], o[1]]) for x in xs]
                for p0, p1 in zip(pts[:-1], pts[1:]):
                    I.append(seg(r, p0, p1, 0.05 if n == 'end' else 0.12, WIRE, spec=0.6))
    I += wire_items(r, t)
    I += ring_items(r, t)
    # water droplets
    if n == 'rain':
        dv = ss(T_DROP - 0.2, T_DROP + 0.3, t)
        for k_ in range(26):
            x = -3.0 + k_*0.25
            if dv > 0.01:
                I.append(it(r, 'sph', M(T(x, cy(x, t) - 0.07, 0), S(0.035*dv, 0.05*dv, 0.035*dv)), (0.75, 0.88, 1.0), spec=1.5, shin=150, emis=0.2))
    return I

PS = RNG.random((4000, 6))
def corona_amt(t):
    k, n, a, b = shot_of(t)
    if n == 'hook': return 0.8
    if n == 'voltage': return ss(T_BREAK - 0.3, T_BREAK + 0.3, t)*0.6
    if n == 'corona': return 1.0
    if n == 'rain': return 1.0 + 0.8*ss(T_WORSE - 0.6, T_WORSE, t)
    if n == 'fix': return 1.0 - ss(T_THICK, T_WEAK + 0.5, t)*0.85
    if n == 'wait': return 0.6*ss(T_MORE, T_MORE + 0.4, t)
    if n == 'nope': return 0.6*(1 - ss(T_SHARE - 0.2, T_DROPS + 0.3, t))
    return 0.0
def glows(t):
    k, n, a, b = shot_of(t); out = []
    amt = corona_amt(t)
    if amt > 0.01:
        offs = sub_offsets(t) if n in SPLIT_SET else [(0, 0)]
        rw = wire_r(t)
        cnt = int(200*amt)
        for kk in range(cnt):
            sd = PS[kk]
            fl = math.sin(t*37 + sd[4]*50)
            if fl < 0.1: continue
            i = kk % len(offs)
            x = -4.0 + sd[0]*8.0
            ang = sd[1]*2*math.pi; rr = rw + 0.01 + sd[2]*0.07
            if n == 'rain' and t > T_DROP and sd[3] < 0.5:
                x = -3.0 + int(sd[0]*26)*0.25; ang = -math.pi/2 + (sd[1] - 0.5)*1.2; rr = 0.12 + sd[2]*0.06
            p = np.array([x, cy(x, t) + offs[i][0] + rr*math.sin(ang), offs[i][1] + rr*math.cos(ang)])
            out.append((p, 0.6 + 0.8*sd[5]))
    return out

def particles(t):
    k, n, a, b = shot_of(t); out = []
    if n == 'rain':
        rv = ss(T_RAIN - 0.3, T_RAIN + 0.2, t)
        for kk in range(int(500*rv)):
            sd = PS[kk + 1000]
            life = (t*0.9 + sd[0]) % 1.0
            x = -6 + sd[1]*12; z = -4 + sd[2]*7
            y = 16 - life*14
            for q in range(3):
                out.append([x, y + q*0.06, z, 0.012, 0.70, 0.80, 0.95])
    if n == 'wind' and t > T_SLAM - 0.3:
        # clash sparks at mid-span when sub-conductors meet
        for kk in range(160):
            sd = PS[kk + 2500]
            life = (t*2.2 + sd[0]) % 1.0
            sq = max(squeeze(t, i) for i in range(4))
            if sq < 0.6: break
            p = np.array([(sd[1] - 0.5)*1.2, cy(0, t) + (sd[2] - 0.5)*0.2 - life*0.8, (sd[3] - 0.5)*0.2 + sway(t) + (sd[4] - 0.5)*life*1.2])
            out.append([*p, 0.02*(1 - life), 1.0, 0.85, 0.35])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'heavy':
        g_ = ease((t - T_HEAVY)/0.35)
        for x in (-6, 0, 6):
            p0 = np.array([x, cy(x, t) + 0.3, 0]); A.append((p0 + np.array([0, 1.4, 0]), p0 - np.array([0, -0.3 + 2.0*g_, 0]) + np.array([0, -0.3, 0]), (255, 80, 70), g_))
    if n == 'wind':
        g_ = ease((t - T_WIND + 0.1)/0.35)
        for y in (-0.8, 0.8):
            A.append((np.array([0.5, cy(0, t) + y, 2.6]), np.array([0.5, cy(0, t) + y, 2.6 - 1.6*g_]), (90, 170, 255), g_))
    return A

def anchors(t):
    offs = sub_offsets(t) if n_sub(t) > 1 else [(0, 0)]
    return dict(wire=np.array([0.0, cy(0.0, t), 0]), wire1=np.array([1.0, cy(1.0, t) + 0.05, 0]),
                drop=np.array([-0.5, cy(-0.5, t) - 0.12, 0]), towerR=np.array([LH, 9.0, -3.2]),
                bundle=np.array([0.0, cy(0.0, t), 0]), sub0=sub_point(0.0, t, 0, CONF[4]) if n_sub(t) == 4 else np.array([0.0, cy(0, t), 0]),
                spacer=np.array([0.0, cy(0.0, t) + 0.1, sway(t)]), spacer2=np.array([7.0, cy(7.0, t), 0]))

IMPACTS = sorted([(0.25, 1.0), (T_BREAK, 0.8), (T_CORONA, 0.8), (T_WORSE, 0.7), (T_THICK, 0.9), (T_NOT, 0.8),
                  (T_BIGGER, 0.8), (T_TWO, 0.7), (T_THREE, 0.7), (T_FOUR, 1.0), (T_WAIT, 0.8), (T_NOPE, 0.9),
                  (T_SLAM, 0.9), (T_SPACER, 0.9), (T_FRAMES, 0.5)])
GLITCH = [T_NOT, T_WAIT]

# camera: (eye, target, fov)
def W_(x, dy=0.0): return x, None, dy
C = {
 'hook': [((-1.6, 8.3, 3.0), (0.6, 9.55, 0.0), 40), ((-1.2, 8.6, 2.3), (0.6, 9.55, 0.0), 36)],
 'voltage': [((2.4, 9.1, 1.9), (0.3, 9.5, 0.0), 40), ((2.1, 9.2, 1.6), (0.3, 9.5, 0.0), 38)],
 'corona': [((-1.9, 9.0, 1.7), (0.3, 9.5, 0.0), 40), ((-1.6, 9.1, 1.4), (0.3, 9.5, 0.0), 38)],
 'rain': [((1.0, 9.1, 2.3), (-0.5, 9.45, 0.0), 40), ((0.8, 9.2, 1.8), (-0.5, 9.45, 0.0), 38)],
 'fix': [((2.6, 9.2, 2.2), (0.3, 9.5, 0.0), 40), ((2.3, 9.3, 1.9), (0.3, 9.5, 0.0), 40)],
 'notclose': [((4.0, 6.0, 30.0), (11.0, 9.0, 0.0), 42), ((3.0, 5.5, 28.0), (11.0, 8.5, 0.0), 42)],
 'heavy': [((34.0, 11.0, 26.0), (19.0, 9.5, -2.0), 44), ((36.0, 12.0, 29.0), (19.0, 10.5, -2.0), 46)],
 'wild': [((2.5, 9.0, 2.0), (0.0, 9.5, 0.0), 38), ((1.6, 9.6, 1.5), (0.0, 9.5, 0.0), 34)],
 'split': [((2.4, 9.3, 1.6), (0.0, 9.5, 0.0), 40), ((2.2, 9.4, 1.3), (0.0, 9.5, 0.0), 40)],
 'wait': [((1.6, 9.7, 1.9), (-0.2, 9.5, 0.0), 40), ((1.3, 9.7, 1.6), (-0.2, 9.5, 0.0), 40)],
 'nope': [((2.2, 9.5, 1.2), (0.0, 9.5, 0.0), 40), ((2.0, 9.5, 1.0), (0.0, 9.5, 0.0), 42)],
 'wind': [((4.0, 8.2, 4.5), (0.0, 9.5, 0.0), 40), ((3.6, 8.4, 4.0), (0.0, 9.5, 0.0), 40)],
 'spacer': [((2.6, 8.8, 3.4), (-0.6, 9.5, 0.0), 40), ((6.0, 8.4, 5.8), (1.0, 9.6, 0.0), 42)],
 'end': [((10.0, 5.0, 14.0), (3.0, 9.5, 0.0), 44), ((18.0, 4.0, 26.0), (5.0, 9.0, 0.0), 48)],
}
SHADOW = {n: ((0, 9.5, 0), 4) for n in NAMES}
for n_ in ('notclose', 'heavy', 'end', 'spacer', 'wind'): SHADOW[n_] = ((0, 6, -2), 26)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n == 'wild':   # orbit around the wire
        ang = 1.2*u
        e = np.array([2.5*math.cos(ang), 9.5 + 0.6*u, 2.2*math.sin(ang) + 0.4])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.18*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
