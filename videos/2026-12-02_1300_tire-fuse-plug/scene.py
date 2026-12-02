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
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

# one shot per sentence + extra mid-sentence cuts
SENT_NAMES = ['hook', 'tease', 'land', 'heat', 'push', 'boom', 'plugs', 'wait', 'melt', 'hiss', 'flat', 'nitro', 'end']
EXTRA = [('hook2', wt(0, 'seconds') - 0.05), ('land2', wt(2, 'stop') - 0.06), ('heat2', wt(3, 'into') - 0.06),
         ('push2', wt(4, 'pushes') - 0.06), ('boom2', wt(5, 'then') - 0.06), ('plugs2', wt(6, 'plugs') - 0.06),
         ('melt2', wt(8, 'melt') - 0.06), ('hiss2', wt(9, 'no') - 0.06), ('nitro2', wt(11, 'which') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_TIRE = wt(0, 'tire'); T_SECONDS = wt(0, 'seconds'); T_EXPL = wt(0, 'exploding')
T_FIX = wt(1, 'fix'); T_USELESS = wt(1, 'useless')
T_LANDING = wt(2, 'landing'); T_STOP = wt(2, 'stop'); T_FAST = wt(2, 'fast')
T_BRAKES = wt(3, 'brakes'); T_SPEED = wt(3, 'speed'); T_HEAT = wt(3, 'heat')
T_HOT = wt(4, 'hot'); T_PUSHES = wt(4, 'pushes'); T_HARDER2 = wt(4, 'harder', occ=1)
T_SHAKEN = wt(5, 'shaken'); T_SODA = wt(5, 'soda'); T_THEN = wt(5, 'then'); T_BOOM = wt(5, 'boom')
T_TINY = wt(6, 'tiny'); T_PLUGS = wt(6, 'plugs'); T_WHEEL6 = wt(6, 'wheel')
T_WAIT = wt(7, 'wait'); T_HOLES = wt(7, 'holes'); T_PURPOSE = wt(7, 'purpose')
T_YEP = wt(8, 'yep'); T_MELT = wt(8, 'melt'); T_HOT8 = wt(8, 'hot')
T_AIR = wt(9, 'air'); T_HISSES = wt(9, 'hisses'); T_NO = wt(9, 'no'); T_BOOM9 = wt(9, 'boom')
T_FLAT = wt(10, 'flat'); T_BEATS = wt(10, 'beats'); T_FLYING = wt(10, 'flying')
T_NITRO = wt(11, 'nitrogen'); T_WONT = wt(11, 'won'); T_FIRE = wt(11, 'fire')
T_WITHOUT = wt(12, 'without'); T_PICTURE = wt(12, 'picture')
T_BALL = st(6) + 0.1           # audio.py: breakdown drops into the reveal

# ---------------- layout ----------------
WC = np.array([0.0, 1.1, 0.0])          # hero wheel centre (axis along z, face toward +z)
TS = 0.775                               # tire torus scale (outer radius ~1.1)
FACE_Z = 0.20
PLUG_R = 0.33
PLUG_A = [math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3]
def plug_pos(j, dz=0.0):
    a = PLUG_A[j]; return WC + np.array([PLUG_R*math.cos(a), PLUG_R*math.sin(a), FACE_Z + 0.03 + dz])

def heat(t):
    k, n, a, b = shot_of(t)
    if n in ('hook', 'hook2', 'tease', 'push', 'push2', 'boom', 'boom2'): return 1.0
    if n == 'land': return 0.0
    if n == 'land2': return 0.15*ss(a, b, t)
    if n == 'heat': return 0.15 + 0.55*ss(T_BRAKES, b, t)
    if n == 'heat2': return 0.7 + 0.3*ss(a, T_HEAT + 0.2, t)
    if n in ('plugs', 'plugs2', 'wait'): return 0.25
    if n == 'melt': return 0.4 + 0.6*ss(a, b, t)
    if n == 'melt2': return 1.0
    if n in ('hiss', 'hiss2'): return 0.9 - 0.3*ss(a, b, t)
    if n == 'flat': return 0.5
    if n in ('nitro', 'nitro2'): return 0.7
    if n == 'end': return 0.6 + 0.4*ss(a, b, t)
    return 0.0
def bulge(t):
    """0 = normal, 1 = dangerously swollen"""
    k, n, a, b = shot_of(t)
    if n in ('hook', 'hook2'): return 0.75 + 0.25*math.sin(t*9)
    if n == 'tease': return 0.7
    if n == 'push': return 0.2 + 0.5*ss(a, b, t)
    if n == 'push2': return 0.7 + 0.3*ss(a, b, t) + 0.05*math.sin(t*20)
    if n == 'boom': return 1.0 + 0.08*math.sin(t*38)
    if n == 'boom2': return 1.05 + 0.1*math.sin(t*45)
    if n == 'melt2': return 0.55
    if n == 'hiss': return 0.55
    if n == 'end': return 0.3 + 0.6*ss(a, b, t) + 0.08*math.sin(t*14)*ss(a, b, t)
    return 0.15
def flatness(t):
    k, n, a, b = shot_of(t)
    if n == 'hiss': return 0.6*ss(T_HISSES - 0.1, b, t)
    if n == 'hiss2': return 0.6 + 0.4*ss(a, b, t)
    if n == 'flat': return 1.0
    return 0.0
def exploded(t):
    k, n, a, b = shot_of(t)
    return n == 'boom2' and t > T_BOOM
def plug_state(t, j):
    """(scale, pull_out, glow); scale 0 = no plug (hole)"""
    k, n, a, b = shot_of(t)
    if n == 'plugs': return (0.0, 0.0, 0.0)
    if n == 'plugs2':
        s_ = ss(T_PLUGS - 0.05 + j*0.12, T_PLUGS + 0.1 + j*0.12, t); return (s_, 0.0, 0.6*s_)
    if n == 'wait':
        po = ss(T_HOLES - 0.15, T_HOLES + 0.15, t)*(1 - ss(T_PURPOSE, b, t))
        return (1.0, po, 0.2)
    if n == 'melt': return (1.0, 0.0, ss(a, b, t)*0.6)
    if n == 'melt2': return (1.0 - ss(T_MELT - 0.05, T_MELT + 0.5 + j*0.08, t), 0.0, 1.0)
    if n in ('hiss', 'hiss2', 'flat'): return (0.0, 0.0, 0.0)
    if n == 'tease': return (1.0, 0.0, 0.5 + 0.5*math.sin(t*14))
    return (1.0, 0.0, 0.0)
def ground_speed(t):
    k, n, a, b = shot_of(t)
    if n == 'land': return 60.0
    if n == 'land2': return 60.0 - 45.0*ss(a, b, t)
    if n == 'heat': return 15.0 - 15.0*ss(a, b, t)
    return 0.0
_RXG = None
def road_x(t):
    global _RXG
    if _RXG is None:
        xs = np.arange(0, DUR + 0.01, 0.002); v = np.array([ground_speed(x) for x in xs])
        _RXG = (xs, np.concatenate([[0], np.cumsum((v[1:] + v[:-1])/2*0.002)]))
    return float(np.interp(t, *_RXG))
_RX_END = None
def wheel_phi(t):
    global _RX_END
    if _RX_END is None: _RX_END = road_x(DUR)
    return -(road_x(t) - _RX_END)/1.1
def tire_alpha(t):
    k, n, a, b = shot_of(t)
    if n == 'nitro': return 1.0 - 0.65*ss(a, T_NITRO, t)
    if n == 'nitro2': return 0.35
    return 1.0
def show_jet(t): return shot_of(t)[1] in ('land', 'land2', 'flat', 'boom2', 'heat')

def wc(t): return WC + np.array([0.0, -0.24*flatness(t), 0.0])
def tire_scale(t):
    b = bulge(t); f = flatness(t)
    return (TS*(1 + 0.10*b + 0.08*f), TS*(1 + 0.10*b - 0.22*f), TS*(1 + 0.38*b + 0.25*f))
# ---------------- helpers ----------------
def seg_model(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d)
    if L < 1e-6: return None
    y = d/L; ref = np.array([1.0, 0, 0]) if abs(y[0]) < 0.9 else np.array([0, 0, 1.0])
    x = np.cross(y, ref); x /= np.linalg.norm(x); z = np.cross(x, y)
    m = np.eye(4); m[:3, 0] = x*r; m[:3, 1] = y*L; m[:3, 2] = z*r; m[:3, 3] = p0
    return m
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d
def rod(r, I, p0, p1, rad, col, **kw):
    m = seg_model(p0, p1, rad)
    if m is not None: I.append(it(r, 'cyl', m, col, **kw))
def chain(r, I, pts, rad, col, **kw):
    for i in range(len(pts) - 1): rod(r, I, pts[i], pts[i+1], rad, col, **kw)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(40)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    r.mesh('tire', g.tube([(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 72, endpoint=False)], 0.42, 28, closed=True))
    r.mesh('ring', g.tube([(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 72, endpoint=False)], 0.06, 10, closed=True))

ASPH = (0.30, 0.31, 0.33); GRASS = (0.45, 0.6, 0.42); WHITE = (0.93, 0.94, 0.96); RUB = (0.12, 0.12, 0.13)
METAL = (0.70, 0.72, 0.76); DARK = (0.18, 0.19, 0.21); BRASS = (0.92, 0.70, 0.25); HOTC = (1.0, 0.36, 0.10)
def zcyl(c, rad, z0, z1):
    """cylinder with axis along z from z0 to z1 at centre c (x, y)"""
    return M(T(c[0], c[1], z0), R((1, 0, 0), math.pi/2), S(rad, z1 - z0, rad))
def xcyl(c, rad, length):
    return M(T(c[0] - length/2, c[1], c[2]), R((0, 0, 1), -math.pi/2), S(rad, length, rad))

def wheel_items(r, I, t, c, hero=True):
    h = heat(t); phi = wheel_phi(t)
    sx, sy, sz = tire_scale(t)
    tc = tuple(lerp(RUB, (0.42, 0.13, 0.07), 0.8*h))
    al = tire_alpha(t) if hero else 1.0
    kw = dict(alpha=al, order=2) if al < 0.999 else {}
    if not exploded(t) or not hero:
        I.append(it(r, 'tire', M(T(*c), S(sx, sy, sz)), tc, spec=0.25, shin=20, emis=0.12*h, **kw))
        # tread ribs
        for dz in (-0.12, 0.0, 0.12):
            I.append(it(r, 'ring', M(T(c[0], c[1], c[2] + dz*sz/TS), S(sx*1.395, sy*1.395, 0.5)), tuple(np.array(tc)*1.6), spec=0.1, **kw))
    mc = tuple(lerp(METAL, HOTC, 0.75*h))
    I.append(it(r, 'cyl', zcyl(c, 0.47, c[2] - 0.25, c[2] + FACE_Z), mc, spec=0.6, shin=60, emis=0.55*h**1.5))
    I.append(it(r, 'ring', M(T(c[0], c[1], c[2] + FACE_Z), S(0.47, 0.47, 0.6)), tuple(lerp((0.85, 0.86, 0.9), HOTC, 0.6*h)), spec=0.8, emis=0.4*h))
    I.append(it(r, 'cyl', zcyl(c, 0.13, c[2] + FACE_Z, c[2] + FACE_Z + 0.08), (0.5, 0.52, 0.56), spec=0.8))
    for j in range(6):
        a = phi + j*math.pi/3
        I.append(it(r, 'box', M(T(c[0] + 0.24*math.cos(a), c[1] + 0.24*math.sin(a), c[2] + FACE_Z + 0.012), R((0, 0, 1), a), S(0.18, 0.05, 0.02)),
                    (0.4, 0.42, 0.46), spec=0.6))
    if not hero: return
    for j in range(3):
        sc_, po, gl = plug_state(t, j)
        a = PLUG_A[j] + phi; p = c + np.array([PLUG_R*math.cos(a), PLUG_R*math.sin(a), FACE_Z])
        I.append(it(r, 'cyl', zcyl(p, 0.062, p[2] - 0.01, p[2] + 0.004), (0.03, 0.03, 0.03), spec=0.0))   # the hole
        if sc_ > 0.02:
            pz = p[2] + po*0.35
            I.append(it(r, 'cyl', zcyl(p, 0.06*sc_**0.5, pz - 0.02, pz + 0.035*sc_ + 0.005), tuple(lerp(BRASS, (1.0, 0.55, 0.15), gl)),
                        spec=0.9, shin=90, emis=0.25 + 0.6*gl))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    c = wc(t)
    I = [it(r, 'sph', M(T(*e), S(600)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.5, -5), S(800, 1.0, 70)), ASPH, spec=0.05))
    I.append(it(r, 'box', M(T(0, -0.52, 0), S(800, 1.0, 600)), GRASS, spec=0.05))
    rx = road_x(t)
    for i in range(24):
        x = ((i*9.0 - rx) % 216.0) - 108.0
        I.append(it(r, 'box', M(T(x, 0.005, 3.2), S(4.5, 0.02, 0.35)), WHITE, spec=0.1))
        I.append(it(r, 'box', M(T(x + 3, 0.005, 9.5), S(1.2, 0.02, 0.2)), (0.85, 0.8, 0.5), spec=0.1))
    # landing gear: hero wheel + twin behind, strut up to the jet
    wheel_items(r, I, t, c, True)
    wheel_items(r, I, t, c + np.array([0, 0, -1.15]), False)
    rod(r, I, c + np.array([0, 0, -1.4]), c + np.array([0, 0, 0.1]), 0.09, METAL, spec=0.7)
    rod(r, I, c + np.array([0, 0, -0.58]), np.array([0.0, 4.0, -0.9]), 0.16, (0.8, 0.82, 0.86), spec=0.7)
    rod(r, I, c + np.array([0, 0.3, -0.58]), np.array([-1.4, 3.6, -1.2]), 0.07, DARK)
    if exploded(t):
        u = t - T_BOOM; rng = np.random.default_rng(5)
        for i in range(18):
            an = 2*math.pi*i/18; q = rng.random(4)
            p0 = c + TS*np.array([math.cos(an), math.sin(an), 0])
            v = np.array([math.cos(an)*(5 + 3*q[0]), math.sin(an)*(5 + 3*q[0]) + 4, (q[1] - 0.2)*5])
            p = p0 + v*u + np.array([0, -9*u*u, 0]); p[1] = max(0.15, p[1])
            I.append(it(r, 'box', M(T(*p), R(tuple(q[:3] - 0.5 + 1e-3), u*(6 + 4*q[3])), S(0.42, 0.3, 0.55)), (0.16, 0.13, 0.12), spec=0.2))
    # the jet
    if show_jet(t):
        I.append(it(r, 'cyl', xcyl((1.0, 5.6, -2.6), 2.2, 34), WHITE, spec=0.5))
        I.append(it(r, 'sph', M(T(-16.0, 5.5, -2.6), S(4.0, 2.15, 2.15)), WHITE, spec=0.5))
        I.append(it(r, 'sph', M(T(18.0, 6.4, -2.6), S(6.0, 1.6, 1.6)), WHITE, spec=0.5))
        I.append(it(r, 'box', M(T(-17.2, 6.4, -1.0), S(1.4, 0.5, 1.6)), (0.15, 0.2, 0.3), spec=0.9))
        I.append(it(r, 'box', M(T(1.0, 6.3, -0.42), S(28, 0.28, 0.06)), (0.15, 0.2, 0.3), spec=0.9))
        I.append(it(r, 'box', M(T(1.0, 4.4, -0.45), S(34, 0.5, 0.08)), (0.2, 0.4, 0.8), spec=0.4))
        I.append(it(r, 'box', M(T(17.5, 10.0, -2.6), S(4.0, 6.0, 0.35)), (0.2, 0.4, 0.8), spec=0.4))
        for sz_ in (-1, 1):
            I.append(it(r, 'box', M(T(2.5, 4.4, -2.6 + sz_*8.5), S(7.0, 0.4, 13.0)), (0.85, 0.86, 0.9), spec=0.4))
            I.append(it(r, 'cyl', xcyl((-1.5, 3.2, -2.6 + sz_*6.0), 1.0, 4.5), (0.8, 0.82, 0.86), spec=0.6))
            I.append(it(r, 'cyl', xcyl((-3.76, 3.2, -2.6 + sz_*6.0), 0.85, 0.05), DARK))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((9000, 7))

def sparks(t, src, rate, n0, cnt, vel_up, col=(1.0, 0.7, 0.2), size=0.05, spread=5.0, grav=6.0):
    sd = PS[n0:n0 + cnt]; life = 0.35 + 0.3*sd[:, 0]
    age = ((t*rate/cnt + sd[:, 1]) % 1.0)*life
    v = np.stack([(sd[:, 2] - 0.5)*spread, vel_up + sd[:, 3]*3, (sd[:, 4] - 0.5)*spread + 1.0], 1)
    p = np.asarray(src) + v*age[:, None] + np.stack([np.zeros(cnt), -grav*age*age, np.zeros(cnt)], 1)
    fade = 1 - age/life
    c = np.tile(col, (cnt, 1))*(0.7 + 0.3*fade[:, None])
    return np.hstack([p, (size*fade + 0.01)[:, None], c])
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])

def particles(t):
    k, n, a, b = shot_of(t); out = []
    c = wc(t); h = heat(t); sx, sy, sz = tire_scale(t)
    # heat shimmer rising off a hot wheel
    if h > 0.35 and not exploded(t):
        cnt = 220; sd = PS[3000:3000 + cnt]; life = 0.9 + 0.5*sd[:, 0]
        age = ((t*0.8 + sd[:, 1]) % 1.0)*life
        an = math.pi*(0.15 + 0.7*sd[:, 2])
        base = np.stack([c[0] + 1.3*sx*np.cos(an), c[1] + 1.3*sy*np.sin(an), c[2] + (sd[:, 3] - 0.5)*0.7*sz/TS], 1)
        p = base + np.stack([0.15*np.sin(age*7 + sd[:, 4]*6), age*1.3, np.zeros(cnt)], 1)
        fade = (1 - age/life)*min(1, (h - 0.35)/0.4)
        out.append(pk(p, 0.035*fade + 0.004, np.tile((1.0, 0.55, 0.2), (cnt, 1))))
    # touchdown smoke
    if n in ('land', 'land2'):
        cnt = 260; sd = PS[3400:3400 + cnt]; life = 1.0 + sd[:, 0]
        age = ((t*1.2 + sd[:, 1]) % 1.0)*life
        p = np.stack([c[0] + 0.6 + age*(3 + 4*sd[:, 2]), 0.1 + age*(0.8 + sd[:, 3]), c[2] + (sd[:, 4] - 0.5)*1.5 + 0.3], 1)
        g_ = 1.0 if n == 'land' else 1 - ss(a, b, t)
        out.append(pk(p, (0.12 + 0.35*age)*g_*(1 - age/life) + 0.003, np.tile((0.85, 0.85, 0.86), (cnt, 1))))
    # explosion
    if exploded(t):
        u = t - T_BOOM
        sp = sparks(t, c, 500, 4000, 300, 3.0, col=(1.0, 0.6, 0.15), size=0.09, spread=14)
        sp[:, 3] *= max(0.0, 1 - u/1.0); out.append(sp)
        cnt = 200; sd = PS[4400:4400 + cnt]
        dirs = sd[:, :3] - 0.5; dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        p = c + dirs*(1.0 + 4*u*(0.5 + sd[:, 3:4])) + np.array([0, u*1.5, 0])
        out.append(pk(p, (0.25 + 0.5*u)*np.ones(cnt)*max(0.0, 1 - u/1.6), np.tile((0.45, 0.43, 0.42), (cnt, 1))))
    # molten plug drips
    if n == 'melt2' and t > T_MELT - 0.05:
        for j in range(3):
            a_ = PLUG_A[j]; p0 = c + np.array([PLUG_R*math.cos(a_), PLUG_R*math.sin(a_), FACE_Z + 0.04])
            sp = sparks(t, p0, 60, 5000 + j*40, 40, -0.5, col=(1.0, 0.65, 0.2), size=0.018, spread=0.4, grav=4.0)
            out.append(sp)
    # air hissing out of the holes
    if n in ('melt2', 'hiss', 'hiss2', 'flat'):
        if n == 'melt2': pw = ss(T_MELT + 0.3, T_MELT + 0.7, t)
        elif n == 'hiss': pw = 1.0
        elif n == 'hiss2': pw = 1.0 - 0.6*ss(a, b, t)
        else: pw = 0.25
        if pw > 0.02:
            for j in range(3):
                a_ = PLUG_A[j]; p0 = c + np.array([PLUG_R*math.cos(a_), PLUG_R*math.sin(a_), FACE_Z + 0.02])
                cnt = 90; sd = PS[5300 + j*100:5300 + j*100 + cnt]; life = 0.5 + 0.3*sd[:, 0]
                age = ((t*2.2 + sd[:, 1]) % 1.0)*life
                dr = np.stack([math.cos(a_)*0.6 + (sd[:, 2] - 0.5)*0.8, math.sin(a_)*0.6 + (sd[:, 3] - 0.5)*0.8, np.ones(cnt)*1.4], 1)
                p = p0 + dr*age[:, None]*1.8
                out.append(pk(p, (0.02 + 0.12*age)*pw*(1 - age/life) + 0.003, np.tile((0.95, 0.97, 1.0), (cnt, 1))))
    # nitrogen inside the (see-through) tire
    if n in ('nitro', 'nitro2'):
        cnt = 260; sd = PS[6000:6000 + cnt]
        th = sd[:, 0]*2*math.pi + t*(sd[:, 1] - 0.5)*1.2
        ph = sd[:, 2]*2*math.pi + t*2.0*(sd[:, 3] - 0.5); rr = 0.42*0.7*np.sqrt(sd[:, 4])
        R_ = 1 + rr*np.cos(ph)
        p = np.stack([c[0] + sx*R_*np.cos(th), c[1] + sy*R_*np.sin(th), c[2] + sz*rr*np.sin(ph)], 1)
        g_ = ss(T_NITRO - 0.3, T_NITRO + 0.2, t) if n == 'nitro' else 1.0
        out.append(pk(p, 0.03*g_*np.ones(cnt), np.tile((0.35, 0.65, 1.0), (cnt, 1))))
    # a little fire that can't take hold
    if n == 'nitro2':
        fp = ss(a, a + 0.25, t)*(1 - ss(T_FIRE - 0.1, b, t)*0.95)
        sp = sparks(t, c + np.array([0.85, 0.25, 0.6]), 240, 7000, 160, 1.5, col=(1.0, 0.45, 0.1), size=0.3, spread=0.8, grav=-1.0)
        sp[:, 3] *= fp; out.append(sp)
    if not out: return np.zeros((0, 7), 'f4')
    P = np.vstack(out).astype('f4')
    if n not in ('land', 'flat', 'boom2'): P[:, 3] *= 0.38
    return P

def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    c = wc(t); sx, sy, sz = tire_scale(t)
    if n in ('push', 'push2'):
        g_ = ss(a, a + 0.3, t) if n == 'push' else 1.0
        L_ = 0.25 + 0.25*bulge(t)
        for j in range(8):
            an = j*math.pi/4 + math.pi/8
            d = np.array([math.cos(an), math.sin(an), 0])
            p0 = c + d*np.array([sx, sy, 0])*0.95 + np.array([0, 0, 0.36*sz/TS])
            A.append((p0, p0 + d*L_*g_, (255, 90, 70), g_))
    return A

def anchors(t):
    c = wc(t); sx, sy, sz = tire_scale(t); phi = wheel_phi(t)
    a = PLUG_A[0] + phi
    pp = c + np.array([PLUG_R*math.cos(a), PLUG_R*math.sin(a), FACE_Z + 0.03])
    return dict(tiretop=c + np.array([sx*math.cos(1.2), sy*math.sin(1.2), 0.3*sz/TS]), tire=c + np.array([sx*math.cos(2.3), sy*math.sin(2.3), 0.3*sz/TS]),
                plug=pp, hole=pp,
                hub=c + np.array([0.0, -0.25, FACE_Z]),
                inside=c + np.array([sx*math.cos(2.0), sy*math.sin(2.0), 0.0]))

IMPACTS = sorted([(0.2, 0.9), (T_SECONDS, 0.7), (T_EXPL, 0.8), (T_USELESS, 0.7), (T_STOP, 0.8), (T_FAST, 0.6), (T_HEAT, 0.9),
                  (T_PUSHES, 0.7), (T_HARDER2, 0.8), (T_SODA, 0.6), (T_BOOM, 1.0), (T_PLUGS, 0.8), (T_WHEEL6, 0.6), (T_WAIT, 0.7),
                  (T_HOLES, 0.9), (T_YEP, 0.7), (T_MELT, 0.8), (T_NO, 0.9), (T_FLAT, 0.7), (T_FLYING, 0.6), (T_NITRO, 0.8),
                  (T_FIRE, 0.7), (T_WITHOUT, 0.6), (T_PICTURE, 0.8)])
GLITCH = [T_USELESS, T_WAIT, T_NITRO]

C = {
 'hook': [((2.3, 0.75, 3.3), (0.0, 1.1, 0.0), 42), ((1.9, 0.8, 2.8), (0.0, 1.1, 0.0), 37)],
 'hook2': [((-1.7, 1.9, 2.7), (0.0, 1.0, 0.1), 40), ((-1.4, 1.75, 2.3), (0.0, 1.05, 0.1), 35)],
 'tease': [((0.55, 1.25, 1.75), (0.0, 1.2, 0.25), 42), ((0.4, 1.25, 1.35), (0.0, 1.25, 0.25), 36)],
 'land': [((16.0, 4.5, 28.0), (2.0, 3.5, -3.0), 46), ((12.0, 3.8, 23.0), (1.0, 3.2, -3.0), 44)],
 'land2': [((3.6, 0.6, 4.6), (0.0, 1.0, 0.0), 46), ((3.0, 0.7, 3.8), (0.0, 1.0, 0.0), 42)],
 'heat': [((1.9, 1.45, 2.7), (0.0, 1.1, 0.15), 44), ((1.5, 1.35, 2.25), (0.0, 1.1, 0.15), 40)],
 'heat2': [((-1.3, 0.85, 1.9), (0.0, 1.1, 0.2), 42), ((-1.0, 0.9, 1.55), (0.0, 1.1, 0.2), 38)],
 'push': [((0.0, 1.3, 3.9), (0.0, 1.1, 0.0), 46), ((0.0, 1.3, 3.4), (0.0, 1.1, 0.0), 44)],
 'push2': [((2.7, 2.3, 2.8), (0.0, 1.1, 0.0), 46), ((2.3, 2.1, 2.4), (0.0, 1.1, 0.0), 42)],
 'boom': [((2.9, 1.4, 3.9), (0.0, 1.1, 0.0), 42), ((2.6, 1.35, 3.4), (0.0, 1.1, 0.0), 38)],
 'boom2': [((4.8, 2.6, 7.0), (0.0, 1.3, 0.0), 46), ((5.8, 3.2, 8.6), (0.0, 1.5, 0.0), 52)],
 'plugs': [((0.95, 1.45, 2.3), (0.0, 1.15, 0.25), 42), ((0.65, 1.35, 1.85), (0.0, 1.15, 0.25), 38)],
 'plugs2': [((-0.85, 1.05, 1.55), (0.0, 1.12, 0.25), 40), ((-0.65, 1.1, 1.25), (0.0, 1.12, 0.25), 36)],
 'wait': [((0.32, 1.65, 1.15), (0.0, 1.38, 0.25), 38), ((0.26, 1.6, 0.95), (0.0, 1.4, 0.25), 32)],
 'melt': [((1.25, 1.5, 2.05), (0.0, 1.15, 0.25), 42), ((1.0, 1.42, 1.75), (0.0, 1.15, 0.25), 38)],
 'melt2': [((0.5, 1.8, 1.55), (0.0, 1.38, 0.25), 38), ((0.42, 1.74, 1.35), (0.0, 1.4, 0.25), 34)],
 'hiss': [((2.5, 1.2, 2.9), (0.0, 1.0, 0.3), 44), ((2.1, 1.1, 2.5), (0.0, 0.95, 0.3), 42)],
 'hiss2': [((-2.1, 0.9, 2.9), (0.0, 0.9, 0.2), 44), ((-1.8, 0.85, 2.5), (0.0, 0.85, 0.2), 42)],
 'flat': [((9.5, 2.6, 14.5), (1.0, 2.6, -2.0), 46), ((8.3, 2.3, 12.3), (1.0, 2.4, -2.0), 44)],
 'nitro': [((1.7, 1.65, 2.7), (0.0, 1.1, 0.0), 44), ((1.35, 1.5, 2.25), (0.0, 1.1, 0.0), 40)],
 'nitro2': [((-1.9, 1.35, 2.5), (0.0, 1.15, 0.0), 44), ((-1.55, 1.25, 2.1), (0.0, 1.15, 0.0), 40)],
 'end': [((2.6, 0.75, 3.7), (0.0, 1.1, 0.0), 44), ((2.3, 0.75, 3.3), (0.0, 1.1, 0.0), 42)],
}
def SHADOW_FOR(n, t):
    if n in ('land', 'flat', 'boom2'): return ((2.0, 2.5, -2.0), 22.0)
    return (tuple(WC), 3.5)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if n in ('hook', 'hook2', 'boom', 'push2', 'land2'): sh = max(sh, 0.06)
    if n == 'boom2' and t > T_BOOM: sh = max(sh, 0.25*math.exp(-(t - T_BOOM)*3))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
