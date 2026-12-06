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

SENT_NAMES = ['hook', 'safe', 'watch', 'fix', 'lick', 'teeth', 'notclose', 'swallow', 'wait', 'nope', 'sued', 'rules', 'end']
EXTRA = [('hook2', wt(0, 'literally') - 0.06), ('safe2', wt(1, 'totally') - 0.06), ('watch2', wt(2, 'glow') - 0.06),
         ('fix2', wt(3, 'radium') - 0.06), ('lick2', wt(4, 'licked') - 0.06), ('teeth2', wt(5, 'just') - 0.06),
         ('swallow2', wt(7, 'swallowed') - 0.06), ('wait2', wt(8, 'harmless') - 0.06), ('nope2', wt(9, 'built') - 0.06),
         ('sued2', wt(10, '1928') - 0.06), ('sued3', wt(10, 'company') - 0.06), ('rules2', wt(11, 'safety') - 0.06),
         ('notclose2', wt(6, 'not') - 0.06), ('hook3', wt(0, 'glowed') - 0.06), ('fix3', wt(3, 'women') - 0.06),
         ('rules3', wt(11, 'bring') - 0.06)]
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

T_LIT = wt(0, 'literally'); T_SAFE = wt(1, 'safe'); T_NIGHT = wt(2, 'night'); T_GLOWW = wt(2, 'glow'); T_RAD = wt(3, 'radium')
T_LICK = wt(4, 'licked'); T_TEETH = wt(5, 'teeth'); T_FUN = wt(5, 'fun'); T_NOT = wt(6, 'not'); T_SWAL = wt(7, 'swallowed')
T_WAIT = wt(8, 'wait'); T_HARM = wt(8, 'harmless'); T_NOPE = wt(9, 'nope'); T_BONES = wt(9, 'bones'); T_SUED = wt(10, 'sued')
T_1928 = wt(10, '1928'); T_PAID = wt(10, 'paid'); T_SAFETY = wt(11, 'safety'); T_RULES = wt(11, 'rules'); T_WOULD = wt(12, 'would')
T_BALL = T_NOPE

GLOW = (0.45, 1.0, 0.45); WOOD = (0.48, 0.30, 0.17); DARKW = (0.30, 0.19, 0.11); SKIN = (0.93, 0.78, 0.65)
DRESS = (0.30, 0.42, 0.62)
BG_DAY = (0.80, 0.76, 0.66); BG_DARK = (0.015, 0.03, 0.02)
DARK_SHOTS = ('hook', 'hook2', 'hook3', 'end', 'nope', 'nope2', 'watch2')
def dark(t):
    n = shot_of(t)[1]
    return n in DARK_SHOTS
def BG_FOR(t): return BG_DARK if dark(t) else BG_DAY
def SHADOW_FOR(n, t):
    if base(n) in ('nope',): return ((0, 1, 60), 4)
    if base(n) == 'watch' : return ((0, 1, 40), 4)
    if base(n) == 'sued': return ((0, 0.8, -40), 5)
    return ((0, 0.8, 0), 3.5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('ell', g.superellipsoid(1, 1, 16, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

def mix(a, b, u): return tuple(np.array(a)*(1-u) + np.array(b)*u)

# ---------- worker glow (skin / clothes glow green) ----------
def glow_amt(t):
    n = shot_of(t)[1]; bn = base(n)
    if bn in ('hook', 'end'): return 1.0
    if bn == 'teeth': return 0.35
    if bn in ('swallow', 'wait'): return 0.3
    if bn == 'rules': return 0.0
    return 0.12

def worker(r, I, p, t, gl, sc_=1.0, mouth_glow=0.0, col=DRESS, head_tilt=0.0):
    Pm = M(T(*p), S(sc_))
    body = mix(col, GLOW, gl*0.6)
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.24, 0.55, 0.17)), body, spec=0.2, emis=gl*0.9))
    face = mix(SKIN, (0.7, 1.0, 0.7), gl*0.7)
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), R((1, 0, 0), head_tilt), S(0.19)), face, spec=0.2, emis=gl*0.8))
    # hair bun
    I.append(it(r, 'sph', M(Pm, T(0, 1.42, -0.1), S(0.17, 0.13, 0.15)), mix((0.35, 0.22, 0.12), GLOW, gl*0.8), spec=0.3, emis=gl*0.9))
    # eyes
    for sx in (-0.065, 0.065):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.36, 0.17), S(0.025)), (0.08, 0.08, 0.08)))
    # mouth / teeth
    mg = max(mouth_glow, gl*0.6)
    I.append(it(r, 'box', M(Pm, T(0, 1.24, 0.18), S(0.09, 0.03, 0.02)), mix((0.95, 0.95, 0.92), GLOW, min(1, mg)), emis=mg*1.4))
    # arms (simple): right arm towards hand point
    return Pm

def bench(r, I, t):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 30)), (0.55, 0.45, 0.34), spec=0.1))
    I.append(it(r, 'box', M(T(0, 3, -3.0), S(24, 6, 0.2)), (0.86, 0.82, 0.72), spec=0.05))
    # windows on back wall (day)
    for kx in (-2.4, 0, 2.4):
        I.append(it(r, 'box', M(T(kx, 2.3, -2.88), S(1.4, 1.2, 0.05)), (0.75, 0.88, 1.0), emis=0.25))
    I.append(it(r, 'box', M(T(0, 0.75, 0.1), S(3.6, 0.06, 0.9)), WOOD, spec=0.3))
    for sx in (-1.7, 1.7):
        for sz in (-0.3, 0.5):
            I.append(it(r, 'box', M(T(sx, 0.37, sz), S(0.06, 0.74, 0.06)), DARKW))

DIALS = [(-1.2 + k*0.32, 0.79, 0.35 + (k % 2)*0.12) for k in range(8)]
def dial(r, I, p, glow, sc_=1.0, face_up=True):
    Rm = np.eye(4, dtype='f4') if face_up else R((1, 0, 0), math.pi/2)
    B = M(T(*p), Rm, S(sc_))
    I.append(it(r, 'cyl', M(B, S(0.11, 0.015, 0.11)), (0.85, 0.75, 0.4), spec=0.9, shin=80))
    I.append(it(r, 'cyl', M(B, T(0, 0.012, 0), S(0.095, 0.006, 0.095)), (0.92, 0.9, 0.82), spec=0.3))
    for h in range(12):
        a = h/12*2*math.pi
        I.append(it(r, 'box', M(B, T(0.075*math.sin(a), 0.02, 0.075*math.cos(a)), R((0, 1, 0), a), S(0.012, 0.006, 0.026)),
                    mix((0.3, 0.35, 0.3), GLOW, glow), emis=glow*1.6))
    I.append(it(r, 'box', M(B, T(0, 0.022, 0.025), S(0.008, 0.006, 0.055)), mix((0.15, 0.15, 0.15), GLOW, glow*0.8), emis=glow))
    I.append(it(r, 'box', M(B, T(0.02, 0.024, 0), R((0, 1, 0), 1.2), S(0.008, 0.006, 0.04)), mix((0.15, 0.15, 0.15), GLOW, glow*0.8), emis=glow))

POT = np.array([0.42, 0.78, 0.25])
LIPS = np.array([0.0, 1.24, -0.32])
def brush_tip(t):
    """brush tip: pot -> lips -> dial cycle"""
    n = shot_of(t)[1]; bn = base(n)
    dialp = np.array(DIALS[4]) + [0, 0.03, 0]
    if bn == 'lick' or bn == 'swallow':
        ph = (t*1.6) % 1.0
        pts = [POT + [0, 0.05, 0], LIPS + [0, 0, 0.02], dialp]
        k = int(ph*3); u = ease((ph*3) % 1)
        return lerp(pts[k], pts[(k+1) % 3], u)
    if bn == 'fix':
        ph = (t*1.2) % 1.0
        return lerp(POT + [0, 0.05, 0], dialp, 0.5 - 0.5*math.cos(ph*2*math.pi))
    if bn == 'rules': return dialp + [0, 0.02, 0]
    return dialp + [0.02*math.sin(t*9), 0.01, 0]

def painter_scene(r, t, I, gl, mouth=0.0):
    bench(r, I, t)
    worker(r, I, (0, 0.0, -0.55), t, gl, sc_=0.95, mouth_glow=mouth)
    # paint pot (glowing)
    I.append(it(r, 'cyl', M(T(*POT), T(0, -0.02, 0), S(0.07, 0.09, 0.07)), (0.85, 0.85, 0.88), spec=0.8))
    I.append(it(r, 'cyl', M(T(*POT), T(0, 0.065, 0), S(0.06, 0.01, 0.06)), GLOW, emis=1.6))
    for k, p in enumerate(DIALS):
        dial(r, I, p, 0.25 + 0.75*(k <= 4) if base(shot_of(t)[1]) != 'rules' else 0.2)
    tip = brush_tip(t)
    hand = tip + np.array([0.12, -0.1, 0.06])
    shoulder = np.array([0.2, 1.05, -0.55])
    I.append(it(r, 'cyl', seg(shoulder, hand, 0.045), mix(DRESS, GLOW, gl*0.6), emis=gl*0.8))
    I.append(it(r, 'sph', M(T(*hand), S(0.05)), mix(SKIN, GLOW, gl*0.6), emis=gl*0.6))
    I.append(it(r, 'cyl', seg(hand, tip, 0.012), (0.85, 0.7, 0.4), spec=0.4))
    I.append(it(r, 'sph', M(T(*tip), S(0.022)), GLOW, emis=1.5))
    # left arm resting on bench
    I.append(it(r, 'cyl', seg((-0.2, 1.05, -0.55), (-0.25, 0.8, -0.05), 0.045), mix(DRESS, GLOW, gl*0.6), emis=gl*0.8))

def row_scene(r, t, I, gl):
    """hook / end: a row of painters glowing in a dark room"""
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 30)), (0.1, 0.1, 0.1)))
    I.append(it(r, 'box', M(T(0, 0.75, 0.1), S(6.0, 0.06, 0.9)), (0.12, 0.09, 0.07), spec=0.3))
    for k, x in enumerate((-2.0, -1.0, 0.0, 1.0, 2.0)):
        pulse = gl*(0.75 + 0.25*math.sin(t*5 + k))
        worker(r, I, (x, 0.0, -0.55), t, pulse, sc_=0.95)
        for j in range(2):
            dial(r, I, (x - 0.15 + j*0.3, 0.79, 0.35), 1.0)
    I.append(it(r, 'cyl', M(T(0.42, 0.76, 0.25), S(0.07, 0.09, 0.07)), (0.2, 0.2, 0.2)))
    I.append(it(r, 'cyl', M(T(0.42, 0.85, 0.25), S(0.06, 0.01, 0.06)), GLOW, emis=1.6))

def watch_scene(r, t, I):
    """big watch face: day -> night glow"""
    Z = 40.0
    n = shot_of(t)[1]
    night = 1.0 if n == 'watch2' else 0.0
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(20, 0.1, 20)), (0.35, 0.3, 0.25) if not night else (0.03, 0.04, 0.03)))
    spin = (t - shot_of(t)[2])*0.8
    B = M(T(0, 1.0, Z), R((1, 0, 0), math.pi/2), R((0, 1, 0), 0.15*math.sin(t*2)), S(0.7))
    I.append(it(r, 'cyl', M(B, S(0.9, 0.12, 0.9)), (0.85, 0.72, 0.38), spec=0.9, shin=90))
    I.append(it(r, 'cyl', M(B, T(0, 0.12, 0), S(0.8, 0.03, 0.8)), (0.92, 0.9, 0.84) if not night else (0.06, 0.07, 0.06), spec=0.3))
    for h in range(12):
        a = h/12*2*math.pi
        I.append(it(r, 'box', M(B, T(0.65*math.sin(a), 0.15, 0.65*math.cos(a)), R((0, 1, 0), a), S(0.06, 0.03, 0.16)),
                    GLOW if night else (0.2, 0.2, 0.2), emis=1.8*night))
    for (L_, w_, sp) in ((0.55, 0.05, 6.0), (0.38, 0.07, 0.5)):
        I.append(it(r, 'box', M(B, T(0, 0.17, 0), R((0, 1, 0), -spin*sp), T(0, 0, L_/2), S(w_, 0.02, L_)), GLOW if night else (0.12, 0.12, 0.12), emis=1.5*night))
    # strap
    for sy in (1, -1):
        I.append(it(r, 'box', M(T(0, 1.0 + sy*0.95, Z - 0.05), S(0.5, 0.6, 0.08)), (0.35, 0.2, 0.1) if not night else (0.05, 0.04, 0.03), spec=0.3))
    # moon in the night shot
    if night:
        I.append(it(r, 'sph', M(T(1.6, 2.6, Z - 2), S(0.3)), (0.95, 0.95, 0.85), emis=1.0))

def bones_scene(r, t, I):
    """translucent body with glowing bones (radium builds up in bone)"""
    Z = 60.0
    k, n, a, b = shot_of(t)
    acc = ss(T_BONES - 0.4, T_BONES + 0.5, t) if n == 'nope2' else 0.15 + 0.2*ss(a, b, t)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(20, 0.1, 20)), (0.04, 0.05, 0.04)))
    bone = mix((0.85, 0.85, 0.8), GLOW, acc)
    em = 0.2 + 1.4*acc
    # skull + jaw
    I.append(it(r, 'sph', M(T(0, 1.42, Z), S(0.15, 0.16, 0.15)), bone, emis=em))
    I.append(it(r, 'box', M(T(0, 1.27, Z + 0.06), S(0.16, 0.05, 0.1)), bone, emis=em))
    # spine
    for j in range(9):
        I.append(it(r, 'sph', M(T(0, 1.15 - j*0.08, Z - 0.03), S(0.04, 0.03, 0.04)), bone, emis=em))
    # ribs
    for j in range(5):
        y = 1.05 - j*0.07
        for sx in (-1, 1):
            I.append(it(r, 'cyl', seg((0, y, Z - 0.03), (sx*0.15, y - 0.06, Z + 0.06), 0.012), bone, emis=em))
    # arms
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg((sx*0.2, 1.12, Z), (sx*0.27, 0.78, Z + 0.05), 0.025), bone, emis=em))
        I.append(it(r, 'cyl', seg((sx*0.27, 0.78, Z + 0.05), (sx*0.25, 0.5, Z + 0.15), 0.02), bone, emis=em))
        I.append(it(r, 'cyl', seg((sx*0.09, 0.42, Z), (sx*0.11, 0.0, Z), 0.03), bone, emis=em))
    I.append(it(r, 'ell', M(T(0, 0.45, Z - 0.02), S(0.17, 0.08, 0.07)), bone, emis=em))
    # translucent body
    I.append(it(r, 'rb', M(T(0, 0.65, Z), S(0.28, 0.62, 0.18)), (0.6, 0.75, 0.9), alpha=0.18, order=1, center=(0, 0.7, Z)))
    I.append(it(r, 'sph', M(T(0, 1.38, Z), S(0.22)), (0.6, 0.75, 0.9), alpha=0.18, order=1, center=(0, 1.38, Z)))

def court_scene(r, t, I):
    Z = -40.0
    k, n, a, b = shot_of(t)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.45, 0.32, 0.2), spec=0.2))
    I.append(it(r, 'box', M(T(0, 3, Z - 3), S(24, 6, 0.2)), (0.72, 0.62, 0.48)))
    # judge bench
    I.append(it(r, 'box', M(T(0, 0.6, Z - 1.6), S(3.0, 1.2, 0.8)), DARKW, spec=0.3))
    # five workers
    for j in range(5):
        x = -1.2 + j*0.6
        hop = 0.06*max(0, math.sin((t - a)*7 + j)) if n == 'sued' else 0
        worker(r, I, (x, hop, Z + 0.4), t, 0.15, sc_=0.8, col=[(0.3, 0.42, 0.62), (0.6, 0.35, 0.45), (0.35, 0.55, 0.4), (0.55, 0.5, 0.3), (0.45, 0.4, 0.6)][j])
    # gavel slam on 1928
    slam = T_1928 if n in ('sued2',) else (T_SUED + 0.15)
    u = (t - slam)
    ang = 1.1 if u < -0.25 else (1.1*(1 - eob((u + 0.25)/0.25)) if u < 0 else 0.0)
    if n == 'sued3': ang = 0.6*abs(math.sin((t - a)*4))
    P = np.array([0.6, 1.25, Z - 1.4])
    Bm = M(T(*P), R((0, 0, 1), -ang))
    I.append(it(r, 'cyl', M(Bm, R((0, 0, 1), math.pi/2), S(0.04, 0.5, 0.04)), (0.4, 0.25, 0.12), spec=0.4))
    I.append(it(r, 'cyl', M(Bm, T(-0.5, 0, 0), S(0.09, 0.15, 0.09), T(0, -0.5, 0)), (0.35, 0.2, 0.1), spec=0.5))
    I.append(it(r, 'cyl', M(T(0.1, 1.21, Z - 1.4), S(0.15, 0.03, 0.15)), (0.3, 0.18, 0.1)))
    # money bags on "company paid"
    if n == 'sued3':
        for j in range(5):
            x = -1.2 + j*0.6
            dr = eob((t - T_PAID + 0.1 - j*0.05)/0.35)
            y = 1.0 + 2.5*(1 - dr) if t > T_PAID - 0.4 else 4.0
            I.append(it(r, 'sph', M(T(x + 0.25, y, Z + 0.6), S(0.13, 0.15, 0.13)), (0.85, 0.75, 0.45), spec=0.4))

def rules_scene(r, t, I):
    bench(r, I, t)
    worker(r, I, (0, 0.0, -0.55), t, 0.0, sc_=0.95)
    for k, p in enumerate(DIALS):
        dial(r, I, p, 0.2)
    # glass shield + gloves + mask -> safety
    I.append(it(r, 'box', M(T(0, 1.1, -0.1), S(1.6, 0.7, 0.03)), (0.7, 0.85, 1.0), alpha=0.35, order=1, center=(0, 1.1, -0.1), spec=1.0))
    I.append(it(r, 'box', M(T(0, 1.22, -0.36), S(0.14, 0.08, 0.04)), (0.95, 0.95, 0.95)))
    for sx in (-0.25, 0.25):
        I.append(it(r, 'sph', M(T(sx, 0.82, -0.2), S(0.05, 0.04, 0.07)), (0.95, 0.75, 0.2), spec=0.5))
    # big check mark pops in on "rules"
    if t > T_SAFETY - 0.05:
        u = eob((t - T_SAFETY + 0.05)/0.3); s2 = 0.3 + 0.7*u
        I.append(it(r, 'box', M(T(0.55, 1.8, 0.3), R((0, 0, 1), 0.8), S(0.12*s2, 0.5*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))
        I.append(it(r, 'box', M(T(0.3, 1.67, 0.3), R((0, 0, 1), -0.75), S(0.12*s2, 0.28*s2, 0.08)), (0.3, 0.85, 0.4), emis=0.4))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('hook', 'end'): row_scene(r, t, I, 1.0); return I
    if bn == 'watch': watch_scene(r, t, I); return I
    if bn == 'nope': bones_scene(r, t, I); return I
    if bn == 'sued': court_scene(r, t, I); return I
    if bn == 'rules': rules_scene(r, t, I); return I
    mouth = 0.0
    if bn == 'teeth': mouth = 0.6 + 0.6*ss(T_TEETH - 0.1, T_TEETH + 0.3, t)
    if bn in ('lick', 'swallow'):
        d = np.linalg.norm(brush_tip(t) - LIPS); mouth = max(0.0, 1 - d/0.25)*1.2
    painter_scene(r, t, I, glow_amt(t), mouth)
    if bn == 'safe':
        # boss in a suit with thumbs-up, standing at the side
        worker(r, I, (1.2, 0, 0.0), t, 0.0, sc_=1.1, col=(0.18, 0.18, 0.22))
    if bn == 'wait':
        worker(r, I, (1.2, 0, 0.0), t, 0.0, sc_=1.1, col=(0.18, 0.18, 0.22))
    if bn == 'notclose':
        # huge red cross
        if t > T_NOT - 0.05:
            u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
            for sgn in (-1, 1):
                I.append(it(r, 'box', M(T(0, 1.1, 0.4), R((0, 0, 1), sgn*0.785), S(1.5*sc2, 0.18*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((600, 4))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hook', 'end'):
        for kk in range(260):
            sd = PS[kk]
            x = (sd[0] - 0.5)*5.0; y = 0.3 + ((t*0.25 + sd[1]*2.2) % 2.2); z = -0.9 + sd[2]*1.6
            out.append([x, y, z, 0.012 + 0.01*sd[3], 0.5, 1.0, 0.5])
    elif bn in ('lick', 'swallow', 'teeth', 'fix'):
        tip = brush_tip(t)
        for kk in range(40):
            sd = PS[kk]
            p = tip + (sd[:3] - 0.5)*0.12
            out.append([p[0], p[1], p[2], 0.008, 0.5, 1.0, 0.5])
        if bn == 'swallow':
            # specks travel from mouth down into the body
            for kk in range(80):
                sd = PS[100 + kk]
                u = ((t*0.9 + sd[0]) % 1.0)
                p = np.array([0.0 + (sd[1] - 0.5)*0.15, 1.22 - u*0.9, -0.42 + (sd[2] - 0.5)*0.1])
                out.append([p[0], p[1], p[2], 0.014, 0.5, 1.0, 0.5])
    elif bn == 'nope':
        Z = 60.0
        for kk in range(150):
            sd = PS[200 + kk]
            u = ((t*0.7 + sd[0]) % 1.0)
            tgt = np.array([(sd[1] - 0.5)*0.4, 0.1 + sd[2]*1.4, Z])
            src = tgt + np.array([(sd[3] - 0.5)*3, 1.5, 1.0])
            p = lerp(src, tgt, ease(u))
            out.append([p[0], p[1], p[2], 0.015, 0.5, 1.0, 0.5])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(brush=brush_tip(t), pot=POT + [0, 0.07, 0], lips=np.array([0.0, 1.24, -0.37]), dial=np.array(DIALS[2]) + [0, 0.03, 0],
                boss=np.array([1.2, 1.6, 0.0]), skull=np.array([0, 1.27, 60.08]), teeth=np.array([0, 1.18, -0.36]),
                gavel=np.array([0.1, 1.25, -41.4]))

IMPACTS = sorted([(0.2, 1.0), (T_LIT, 0.9), (T_SAFE, 0.6), (T_GLOWW, 0.7), (T_RAD, 0.8), (T_LICK, 0.7), (T_TEETH, 0.6), (T_NOT, 0.9),
                  (T_SWAL, 0.7), (T_NOPE, 1.0), (T_BONES, 0.7), (T_SUED + 0.15, 0.9), (T_1928, 1.0), (T_PAID, 0.6), (T_SAFETY, 0.8)])
GLITCH = [T_NOT, T_WAIT, T_BONES - 0.05]

C = {
 'hook': [((0.0, 1.45, 2.7), (0, 1.05, -0.4), 44), ((0.0, 1.35, 2.2), (0, 1.1, -0.4), 40)],
 'hook3': [((-2.6, 1.2, 1.2), (-1.0, 1.1, -0.5), 42), ((-2.2, 1.2, 1.0), (-1.0, 1.15, -0.5), 40)],
 'hook2': [((1.2, 1.3, 1.4), (0.0, 1.15, -0.5), 40), ((0.9, 1.3, 1.1), (0.0, 1.2, -0.5), 36)],
 'safe': [((1.9, 1.6, 2.8), (0.6, 1.1, -0.2), 46), ((1.6, 1.5, 2.4), (0.8, 1.2, -0.1), 44)],
 'safe2': [((0.6, 1.5, 1.7), (1.3, 1.35, 0.0), 40), ((0.7, 1.5, 1.5), (1.35, 1.4, 0.05), 38)],
 'watch': [((0, 1.0, 44.2), (0, 1.0, 40), 44), ((0.3, 1.1, 43.6), (0, 1.0, 40), 42)],
 'watch2': [((0.2, 1.1, 43.2), (0, 1.0, 40), 44), ((0, 1.0, 43.6), (0, 1.0, 40), 46)],
 'fix': [((-1.6, 1.8, 2.6), (0, 0.9, -0.1), 46), ((-1.2, 1.6, 2.2), (0, 0.9, -0.1), 44)],
 'fix3': [((0.0, 1.5, 1.5), (0, 1.15, -0.5), 40), ((0.2, 1.45, 1.3), (0, 1.15, -0.5), 38)],
 'fix2': [((0.9, 1.2, 1.1), (0.3, 0.82, 0.25), 40), ((0.7, 1.1, 0.95), (0.35, 0.82, 0.25), 38)],
 'lick': [((1.5, 1.4, 1.8), (0.1, 1.05, -0.3), 44), ((1.2, 1.35, 1.5), (0.05, 1.1, -0.35), 42)],
 'lick2': [((0.55, 1.3, 0.55), (0.0, 1.2, -0.4), 40), ((0.45, 1.28, 0.45), (0.0, 1.22, -0.4), 36)],
 'teeth': [((0.0, 1.3, 0.75), (0, 1.25, -0.45), 42), ((0.0, 1.27, 0.55), (0, 1.25, -0.45), 38)],
 'teeth2': [((-0.8, 1.4, 1.3), (0, 1.2, -0.45), 42), ((-0.6, 1.35, 1.1), (0, 1.2, -0.45), 40)],
 'notclose': [((0, 2.2, 3.4), (0, 0.9, -0.2), 46), ((0, 1.9, 2.9), (0, 0.9, -0.2), 44)],
 'notclose2': [((1.6, 1.0, 2.4), (0, 1.0, 0), 44), ((1.3, 1.0, 2.1), (0, 1.0, 0), 42)],
 'swallow': [((-1.3, 1.5, 1.6), (0, 1.0, -0.4), 44), ((-1.1, 1.4, 1.4), (0, 1.0, -0.4), 42)],
 'swallow2': [((0.9, 1.1, 1.2), (0, 0.85, -0.5), 42), ((0.7, 1.0, 1.0), (0, 0.8, -0.5), 40)],
 'wait': [((-0.4, 1.7, 2.6), (0.6, 1.2, -0.2), 46), ((-0.2, 1.6, 2.3), (0.7, 1.25, -0.2), 44)],
 'wait2': [((0.5, 1.5, 1.9), (1.2, 1.4, 0.0), 40), ((0.6, 1.5, 1.7), (1.2, 1.45, 0.0), 38)],
 'nope': [((0, 1.0, 63.4), (0, 0.8, 60), 44), ((0.4, 1.0, 63.0), (0, 0.8, 60), 42)],
 'nope2': [((0.3, 1.3, 61.6), (0, 1.2, 60), 42), ((0.1, 1.3, 61.3), (0, 1.25, 60), 40)],
 'sued': [((0, 1.8, -36.2), (0, 0.9, -40.5), 46), ((0.3, 1.7, -36.6), (0, 0.9, -40.5), 44)],
 'sued4': [((-1.6, 1.3, -37.6), (-0.3, 1.0, -39.8), 42), ((-1.3, 1.3, -37.9), (-0.3, 1.0, -39.8), 40)],
 'sued2': [((1.6, 1.6, -38.6), (0.2, 1.2, -41.3), 42), ((1.3, 1.5, -38.9), (0.2, 1.2, -41.3), 40)],
 'sued3': [((0, 1.5, -37.0), (0, 1.0, -39.8), 46), ((0, 1.6, -36.6), (0, 1.0, -39.8), 46)],
 'rules': [((1.5, 1.6, 2.6), (0.1, 1.0, -0.2), 46), ((1.2, 1.5, 2.3), (0.2, 1.0, -0.2), 44)],
 'rules3': [((0.0, 1.3, 1.4), (0, 1.15, -0.3), 40), ((0.2, 1.3, 1.2), (0, 1.15, -0.3), 38)],
 'rules2': [((-0.6, 1.5, 2.4), (0.5, 1.2, 0), 46), ((-0.4, 1.5, 2.2), (0.6, 1.2, 0), 44)],
 'end': [((1.2, 1.3, 1.4), (0.0, 1.15, -0.5), 40), ((0.0, 1.45, 2.7), (0, 1.05, -0.4), 44)],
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
