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

SENT_NAMES = ['hook', 'tease', 'road', 'bridge', 'freeze', 'sign', 'notclose', 'cantsee', 'hid', 'wait', 'exactly', 'spray', 'end']
EXTRA = [('hook2', wt(0, 'before') - 0.06), ('road2', wt(2, 'warm') - 0.06), ('bridge2', wt(3, 'above') - 0.06),
         ('freeze2', wt(4, 'black') - 0.06), ('sign2', wt(5, 'warning') - 0.06), ('notclose2', wt(6, 'the') - 0.06),
         ('hid2', wt(8, 'inside') - 0.06), ('wait2', wt(9, 'sprays') - 0.06), ('exactly2', wt(10, 'ice') - 0.06),
         ('spray2', wt(11, 'liquid') - 0.06), ('end2', wt(12, 'sprays') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] == '2' else n

T_ICE0 = wt(0, 'ice'); T_ROAD0 = wt(0, 'road'); T_SNEAK = wt(1, 'sneakier'); T_WARM = wt(2, 'warm')
T_COLD = wt(3, 'cold'); T_BELOW = wt(3, 'below'); T_FREEZES = wt(4, 'freezes'); T_BLACK = wt(4, 'black'); T_SEE = wt(4, 'see')
T_OLD = wt(5, 'old'); T_SIGN = wt(5, 'sign'); T_SOLVED = wt(6, 'solved'); T_IMPRESSED = wt(6, 'impressed')
T_STILL = wt(7, 'still'); T_SEE7 = wt(7, 'see'); T_HID = wt(8, 'hid'); T_SPRAYERS = wt(8, 'sprayers'); T_INSIDE = wt(8, 'inside')
T_WAIT = wt(9, 'wait'); T_ITSELF = wt(9, 'itself'); T_EXACTLY = wt(10, 'exactly'); T_SENSORS = wt(10, 'sensors'); T_COMING = wt(10, 'coming')
T_SPRAYS = wt(11, 'sprays'); T_LIQUID = wt(11, 'liquid'); T_ROAD11 = wt(11, 'road'); T_TRUST = wt(12, 'trust'); T_ITSELF12 = wt(12, 'itself')
T_BALL = st(8) + 0.1            # breakdown drops into the reveal ("So engineers hid sprayers ...")

# ---------------- geometry ----------------
CONC = (0.62, 0.62, 0.64); ASPH = (0.22, 0.23, 0.25); SNOW = (0.93, 0.95, 0.98); RIVER = (0.12, 0.28, 0.42)
ICE = (0.72, 0.9, 1.0); CAR = (0.85, 0.14, 0.12); YEL = (1.0, 0.8, 0.15); DARK = (0.1, 0.1, 0.12)
NOZ_X = [-4.5, -2.5, -0.5, 1.5, 3.5]
SIGN_P = np.array([-8.2, 0.0, 3.0])
SENSOR_P = np.array([-1.0, 0.0, 0.6])

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 20)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def car_state(t):
    """x, z, yaw of the car, visible flag"""
    k, n, a, b = shot_of(t); bn = base(n)
    if bn == 'hook':
        u = (t - 0.0)/max(0.1, en(0))
        x = -2.0 + 3.2*u; yaw = 0.5 + 5.2*u + 0.15*math.sin(t*9); return x, 0.2*math.sin(u*3), yaw, True
    if bn == 'tease': return 0, 0, 0, False
    if bn == 'road':
        u = t - st(2); return -24 + 5.0*u, -0.9, 0.0, True
    if bn == 'notclose':
        u = cl((t - st(6))/(en(6) - st(6)))
        x = -7.5 + 9.0*ease(min(1, u*1.25)); yaw = 0.0 if x < -5.5 else 6.5*ss(-5.5, 1.5, x)
        z = -0.9 + 2.2*ss(-3.0, 1.5, x)
        return x, z, yaw, True
    if bn == 'cantsee':
        u = t - st(7); return -5.5 + 3.0*u, -0.9, 0.0, True
    if bn == 'end':
        u = t - st(12); return -4.0 + 3.2*u, -0.9, 0.0, True
    return 0, 0, 0, False

def ice_amount(t):
    """(alpha of the ice sheet, sparkle) on the bridge"""
    k, n, a, b = shot_of(t); bn = base(n)
    if bn in ('hook', 'tease'): return 0.55, 1.0
    if bn == 'road': return 0.0, 0.0
    if bn == 'bridge': return 0.4*ss(T_COLD, en(3), t), 0.3
    if n == 'freeze': return 0.6*ss(st(4), T_FREEZES + 0.3, t), 1.0
    if n == 'freeze2': return 0.6 - 0.5*ss(T_BLACK, T_SEE, t), 1.0 - 0.8*ss(T_BLACK, T_SEE, t)
    if bn in ('sign', 'notclose', 'cantsee'): return 0.14, 0.25
    if bn in ('hid', 'wait'): return 0.1, 0.2
    if bn == 'exactly': return 0.0, 0.0
    return 0.0, 0.0

def wet(t):
    bn = base(shot_of(t)[1])
    if bn == 'spray': return ss(T_SPRAYS, T_LIQUID + 0.4, t)
    if bn == 'end': return 1.0
    return 0.0

def nozzle_up(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn == 'tease': return 0.6*ss(T_SNEAK - 0.1, T_SNEAK + 0.2, t)
    if bn == 'hid': return ss(T_SPRAYERS - 0.1, T_SPRAYERS + 0.3, t) if n == 'hid' else 1.0
    if bn in ('wait', 'exactly', 'spray', 'end'): return 1.0
    return 0.0

def sign_scale(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn == 'sign':
        u = t - T_SIGN + 0.25
        if u < 0: return 0.0
        return min(1.0, u/0.18) + 0.25*math.sin(min(1, u/0.5)*math.pi)*(1 - min(1, u/0.5))
    if bn in ('notclose', 'cantsee'): return 1.0
    return 0.0

def car_items(r, I, x, z, yaw):
    CM = M(T(x, 0, z), R((0, 1, 0), yaw))
    def P(m, col, **kw): I.append(it(r, kw.pop('mesh', 'box'), M(CM, m), col, **kw))
    P(M(T(0, 0.48, 0), S(2.1, 0.5, 1.02)), CAR, spec=0.8, shin=70)
    P(M(T(-0.15, 0.9, 0), S(1.15, 0.42, 0.9)), (0.25, 0.3, 0.38), spec=1.0, shin=90)
    for wx in (-0.68, 0.68):
        for wz in (-0.5, 0.5):
            P(M(T(wx, 0.3, wz), R((1, 0, 0), math.pi/2), T(0, -0.12, 0), S(0.3, 0.24, 0.3)), DARK, mesh='cyl')
    for hz in (-0.32, 0.32):
        P(M(T(1.06, 0.55, hz), S(0.06, 0.1, 0.16)), (1.0, 0.97, 0.8), mesh='sph', emis=1.0)
        P(M(T(-1.06, 0.55, hz), S(0.04, 0.08, 0.14)), (1.0, 0.1, 0.1), mesh='sph', emis=0.9)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n)
    I = [it(r, 'sph', M(T(*e), S(600)), (1, 1, 1), mat=4, noshadow=True)]
    # land on both sides, valley + river between
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(sx*106.0, -6.0, 0), S(200, 12, 400)), SNOW, spec=0.05))
        I.append(it(r, 'box', M(T(sx*56.0, 0.01, 0), S(100, 0.03, 4.2)), ASPH, spec=0.1))
        for q in range(14):
            I.append(it(r, 'box', M(T(sx*(8 + q*6.5), 0.03, 0), S(2.5, 0.02, 0.12)), (0.95, 0.95, 0.9)))
    I.append(it(r, 'box', M(T(0, -5.6, 0), S(12.4, 1.0, 400)), RIVER, spec=0.9, shin=80))
    # bridge
    I.append(it(r, 'box', M(T(0, -0.27, 0), S(12.0, 0.5, 4.4)), CONC, spec=0.1))
    I.append(it(r, 'box', M(T(0, -0.85, 0), S(11.6, 0.7, 3.0)), (0.55, 0.55, 0.57), spec=0.1))
    w_ = wet(t)
    I.append(it(r, 'box', M(T(0, 0.0, 0), S(12.0, 0.02, 4.0)), tuple(lerp(ASPH, (0.12, 0.14, 0.18), w_)), spec=0.15 + 0.8*w_, shin=40 + 60*w_))
    for q in range(5):
        I.append(it(r, 'box', M(T(-5 + q*2.5, 0.02, 0), S(1.2, 0.02, 0.12)), (0.95, 0.95, 0.9)))
    for sz in (-1, 1):
        I.append(it(r, 'box', M(T(0, 0.3, sz*2.12), S(12.0, 0.6, 0.28)), CONC, spec=0.1))
    for px in (-3.2, 3.2):
        for pz in (-1.1, 1.1):
            I.append(it(r, 'cyl', M(T(px, -5.2, pz), S(0.4, 4.4, 0.4)), (0.58, 0.58, 0.6)))
    # nozzles on the near barrier (z = +2.12) and far barrier
    nu = nozzle_up(t)
    if nu > 0.01:
        glow = 0.6 if bn in ('hid', 'tease', 'wait') else 0.15
        for nx in NOZ_X:
            for sz in (-1, 1):
                I.append(it(r, 'cyl', M(T(nx, 0.45 + 0.05, sz*2.0), S(0.07, 0.12 + 0.2*nu, 0.07)), (0.75, 0.78, 0.82), spec=0.9, shin=80))
                I.append(it(r, 'sph', M(T(nx, 0.5 + 0.12 + 0.2*nu, sz*2.0), S(0.065*nu)), YEL, emis=glow, spec=0.8))
    # road sensor puck
    if bn in ('exactly', 'spray', 'wait', 'hid'):
        bl = 0.5 + 0.5*math.sin(t*14)
        col = (0.2, 1.0, 0.4) if bn == 'spray' else (1.0, 0.25, 0.2)
        I.append(it(r, 'cyl', M(T(*SENSOR_P), S(0.22, 0.04, 0.22)), (0.3, 0.3, 0.33), spec=0.8))
        I.append(it(r, 'sph', M(T(*(SENSOR_P + [0, 0.05, 0])), S(0.08, 0.04, 0.08)), col, emis=0.4 + 0.6*bl))
    # ice sheet
    ia, sp = ice_amount(t)
    if ia > 0.005:
        I.append(it(r, 'box', M(T(0, 0.04, 0), S(11.9, 0.03, 3.96)), ICE, alpha=ia, spec=1.2, shin=140, order=1))
    # warning sign
    sg_ = sign_scale(t)
    if sg_ > 0.01:
        I.append(it(r, 'cyl', M(T(*SIGN_P), S(0.06, 1.9*sg_, 0.06)), (0.7, 0.7, 0.72), spec=0.6))
        I.append(it(r, 'box', M(T(*(SIGN_P + [0, 2.0*sg_, 0.05])), R((0, 0, 1), math.pi/4), S(0.85*sg_, 0.85*sg_, 0.05)), YEL, spec=0.3, emis=0.15))
        I.append(it(r, 'box', M(T(*(SIGN_P + [0, 2.0*sg_, 0.08])), R((0, 0, 1), math.pi/4), S(0.7*sg_, 0.7*sg_, 0.02)), (0.1, 0.1, 0.1)))
        I.append(it(r, 'box', M(T(*(SIGN_P + [0, 2.0*sg_, 0.1])), R((0, 0, 1), math.pi/4), S(0.62*sg_, 0.62*sg_, 0.02)), YEL, emis=0.15))
        I.append(it(r, 'box', M(T(*(SIGN_P + [0, 2.08*sg_, 0.12])), S(0.08*sg_, 0.3*sg_, 0.02)), DARK))
        I.append(it(r, 'box', M(T(*(SIGN_P + [0, 1.83*sg_, 0.12])), S(0.08*sg_, 0.08*sg_, 0.02)), DARK))
    # car
    x, z, yaw, vis = car_state(t)
    if vis: car_items(r, I, x, z, yaw)
    # pine trees on the land
    for (tx, tz) in TREES:
        I.append(it(r, 'cyl', M(T(tx, 0, tz), S(0.18, 1.0, 0.18)), (0.35, 0.24, 0.16)))
        I.append(it(r, 'sph', M(T(tx, 1.9, tz), S(0.9, 1.5, 0.9)), (0.16, 0.36, 0.22), spec=0.05))
        I.append(it(r, 'sph', M(T(tx, 2.9, tz), S(0.6, 0.5, 0.6)), SNOW, spec=0.1))
    return I
TREES = [(-10, -5), (-14, -7), (-18, -4.5), (-23, -8), (-12, 6.5), (-17, 8), (10, -5), (14, -7.5), (19, -5), (12, 6), (17, 8.5), (24, -6)]

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((12000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def snow(t, n0=0, cnt=900, c=(0, 0, 0), ext=(30, 10, 20)):
    sd = PS[n0:n0 + cnt]
    y = 10 - ((t*1.2 + sd[:, 1]*12) % 12) - 1.5
    x = c[0] + (sd[:, 0] - 0.5)*ext[0] + 0.3*np.sin(t*1.3 + sd[:, 3]*6)
    z = c[2] + (sd[:, 2] - 0.5)*ext[2]
    return pk(np.stack([x, y, z], 1), np.full(cnt, 0.035), np.tile((1, 1, 1), (cnt, 1)))
def burst(t, t0, src, n0, cnt, spd=3.0, col=(0.9, 0.95, 1.0), size=0.03, life=1.0, grav=6.0, up=0.5):
    age = t - t0
    if age < 0 or age > life: return None
    sd = PS[n0:n0 + cnt]
    v = (sd[:, 0:3] - np.array([0.5, 0.0, 0.5]))*spd; v[:, 1] *= up
    p = np.asarray(src) + v*age + np.stack([np.zeros(cnt), -0.5*grav*age*age*np.ones(cnt), np.zeros(cnt)], 1)
    p[:, 1] = np.maximum(p[:, 1], 0.03)
    return pk(p, (size*(0.5 + sd[:, 3]))*(1 - 0.5*age/life) + 0.004, np.tile(col, (cnt, 1)))
def heat(t, x0, x1, n0, cnt, col, up=True, y0=0.0, spd=1.2, rng_y=2.0):
    sd = PS[n0:n0 + cnt]
    ph = (t*spd/rng_y + sd[:, 1]) % 1.0
    y = y0 + (ph*rng_y if up else -ph*rng_y)
    x = x0 + sd[:, 0]*(x1 - x0); z = (sd[:, 2] - 0.5)*4.0
    size = 0.05*np.sin(ph*math.pi) + 0.005
    return pk(np.stack([x, y, z], 1), size, np.tile(col, (cnt, 1)))
def spray(t, amt, n0=7000, per=160):
    out = []
    for i, nx in enumerate(NOZ_X):
        for j, sz in enumerate((-1, 1)):
            sd = PS[n0 + (i*2 + j)*per: n0 + (i*2 + j + 1)*per]
            ph = (t*1.6 + sd[:, 0]) % 1.0
            ang = (sd[:, 1] - 0.5)*1.4
            vz = -sz*3.2*(0.6 + 0.4*sd[:, 2]); vx = vz*np.tan(ang)*-sz; vy = 1.6
            tt = ph*0.9
            p = np.stack([nx + vx*tt, 0.62 + vy*tt - 4.0*tt*tt, sz*2.0 + vz*tt], 1)
            p[:, 1] = np.maximum(p[:, 1], 0.03)
            out.append(pk(p, np.full(per, 0.03*amt), np.tile((0.35, 0.75, 1.0), (per, 1))))
    return np.vstack(out)
def sparkle(t, amt, n0=9500, cnt=260):
    if amt <= 0.02: return None
    sd = PS[n0:n0 + cnt]
    tw = np.maximum(0, np.sin(t*7 + sd[:, 3]*40))**8
    p = np.stack([(sd[:, 0] - 0.5)*11.5, np.full(cnt, 0.07), (sd[:, 2] - 0.5)*3.8], 1)
    return pk(p, 0.05*tw*amt + 0.001, np.tile((1, 1, 1), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t); out = []; bn = base(n)
    e, tg, f, _ = camera(t)
    out.append(snow(t, c=tg))
    ia, sp = ice_amount(t)
    s_ = sparkle(t, sp)
    if s_ is not None: out.append(s_)
    if bn == 'road':
        out.append(heat(t, -22, -6.5, 1000, 500, (1.0, 0.55, 0.15), up=True, y0=-0.3, rng_y=1.6))
    if bn == 'bridge':
        out.append(heat(t, -5.5, 5.5, 1600, 350, (0.4, 0.7, 1.0), up=True, y0=0.1, rng_y=2.0))
        out.append(heat(t, -5.5, 5.5, 2000, 350, (0.4, 0.7, 1.0), up=False, y0=-1.2, rng_y=2.0))
    x, z, yaw, vis = car_state(t)
    if bn == 'hook':
        for j in range(4):
            bb = burst(t, -0.3 + j*0.55, (x, 0.05, z), 3000 + j*250, 250, spd=4.0)
            if bb is not None: out.append(bb)
    if n == 'notclose2':
        bb = burst(t, T_IMPRESSED - 0.2, (x, 0.3, z + 0.6), 4000, 220, spd=4.0, up=0.9, size=0.02)
        if bb is not None: out.append(bb)
    if bn == 'spray':
        out.append(spray(t, ss(T_SPRAYS - 0.1, T_SPRAYS + 0.2, t)))
    if bn == 'end':
        out.append(spray(t, 0.35))
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []; bn = base(n)
    if bn == 'road':
        for xx in (-16, -12.5, -9):
            al = 0.95*ss(T_WARM - 0.1, T_WARM + 0.15, t) if n == 'road2' else 0.6
            A.append((np.array([xx, -1.8, 2.3]), np.array([xx, 0.2, 2.3]), (255, 140, 40), al))
    if bn == 'bridge':
        for xx in (-3.5, 0.0, 3.5):
            A.append((np.array([xx, 0.3, 2.5]), np.array([xx, 1.9, 2.5]), (90, 160, 255), 0.9*ss(T_COLD - 0.1, T_COLD + 0.15, t)))
            if n == 'bridge2':
                A.append((np.array([xx, -1.2, 2.5]), np.array([xx, -2.9, 2.5]), (90, 160, 255), 0.9*ss(T_BELOW - 0.1, T_BELOW + 0.15, t)))
    if bn == 'spray':
        for xx in (-2.5, 1.5):
            A.append((np.array([xx, 1.4, 1.9]), np.array([xx, 0.4, 0.4]), (90, 200, 255), 0.9))
    return A

def anchors(t):
    x, z, yaw, vis = car_state(t); sg_ = max(0.3, sign_scale(t))
    return dict(sign=SIGN_P + np.array([0, 2.0*sg_, 0.1]), nozzle=np.array([1.5, 0.7 + 0.2*nozzle_up(t), 2.0]),
                sensor=SENSOR_P + np.array([0, 0.05, 0]), deck=np.array([1.5, 0.05, 0.6]), car=np.array([x, 1.0, z]),
                road=np.array([-13.0, 0.05, 0.8]), under=np.array([0.0, -1.2, 2.2]), top=np.array([0.0, 0.1, 2.0]))

IMPACTS = sorted([(0.12, 0.9), (T_ICE0, 0.7), (T_ROAD0, 0.5), (T_SNEAK, 0.6), (T_WARM, 0.5), (T_COLD, 0.6), (T_BELOW, 0.6),
                  (T_FREEZES, 0.9), (T_SEE, 0.6), (T_SIGN, 0.7), (T_SOLVED, 0.5), (T_IMPRESSED, 1.0), (T_SEE7, 0.6), (T_SPRAYERS, 0.8),
                  (T_WAIT, 0.8), (T_ITSELF, 0.6), (T_SENSORS, 0.6), (T_COMING, 0.6), (T_SPRAYS, 0.8), (T_LIQUID, 0.5), (T_TRUST, 0.5), (T_ITSELF12, 0.8)])
GLITCH = [T_FREEZES, T_IMPRESSED, T_WAIT, T_ITSELF12]

# world-space camera keys: (eye, target, fov)
C = {
 'hook': [((4.6, 3.4, 7.2), (-0.2, 0.3, 0.0), 44), ((3.8, 2.9, 6.2), (0.4, 0.3, 0.0), 42)],
 'hook2': [((-13.0, 4.5, 11.0), (-1.5, -0.5, 0.0), 48), ((-15.0, 5.5, 13.0), (-1.5, -0.5, 0.0), 46)],
 'tease': [((2.0, 1.1, 4.4), (1.5, 0.5, 2.0), 38), ((1.8, 1.0, 3.9), (1.5, 0.55, 2.0), 34)],
 'road': [((-10.0, 1.8, 6.0), (-15.0, 0.0, 0.0), 46), ((-10.5, 1.6, 5.4), (-14.0, 0.0, 0.0), 44)],
 'road2': [((-11.0, 0.6, 6.5), (-12.5, -0.4, 0.0), 46), ((-11.5, 0.5, 6.0), (-12.5, -0.3, 0.0), 44)],
 'bridge': [((5.0, 1.8, 11.0), (0.0, 0.0, 0.0), 46), ((4.2, 1.4, 10.0), (0.0, -0.2, 0.0), 44)],
 'bridge2': [((4.0, -1.6, 10.0), (0.0, -0.8, 0.0), 48), ((3.4, -1.8, 9.0), (0.0, -0.8, 0.0), 46)],
 'freeze': [((3.0, 3.6, 4.2), (0.0, 0.0, -0.3), 44), ((2.4, 3.0, 3.4), (0.0, 0.0, -0.3), 42)],
 'freeze2': [((-2.0, 0.45, 1.6), (3.0, 0.0, 0.0), 44), ((-1.6, 0.4, 1.5), (3.0, 0.0, 0.0), 40)],
 'sign': [((-4.8, 1.7, 8.6), (-8.2, 1.5, 3.0), 44), ((-5.4, 1.8, 7.6), (-8.2, 1.7, 3.0), 40)],
 'sign2': [((-6.8, 2.1, 5.6), (-8.2, 2.0, 3.0), 40), ((-7.0, 2.1, 5.2), (-8.2, 2.0, 3.0), 36)],
 'notclose': [((-4.0, 5.0, 8.5), (-3.5, 0.2, 0.0), 46), ((-1.5, 4.5, 7.5), (-1.0, 0.2, 0.0), 44)],
 'notclose2': [((6.0, 4.2, 8.5), (0.8, 0.3, 0.6), 44), ((5.4, 3.8, 7.6), (0.8, 0.3, 0.8), 42)],
 'cantsee': [((-10.0, 1.3, -0.9), (4.0, -0.2, -0.9), 44), ((-8.5, 1.2, -0.9), (4.0, -0.2, -0.9), 40)],
 'hid': [((3.0, 1.8, 6.5), (0.5, 0.4, 2.0), 44), ((-1.5, 1.8, 6.5), (0.0, 0.4, 2.0), 42)],
 'hid2': [((2.4, 1.2, 4.2), (1.5, 0.6, 2.0), 38), ((2.2, 1.15, 3.8), (1.5, 0.65, 2.0), 34)],
 'wait': [((1.9, 1.0, 3.4), (1.5, 0.75, 2.0), 34), ((1.8, 1.0, 3.1), (1.5, 0.75, 2.0), 30)],
 'wait2': [((-1.0, 2.0, 5.0), (1.0, 0.5, 2.0), 44), ((-0.6, 1.9, 4.6), (1.0, 0.5, 2.0), 42)],
 'exactly': [((-0.2, 1.7, 1.7), (-1.0, 0.0, 0.5), 40), ((-0.4, 1.4, 1.5), (-1.0, 0.0, 0.5), 36)],
 'exactly2': [((5.0, 3.5, 9.0), (0.0, 0.5, 0.0), 46), ((4.4, 3.0, 8.0), (0.0, 0.3, 0.0), 44)],
 'spray': [((5.5, 2.8, 6.5), (0.0, 0.2, 0.0), 46), ((4.5, 2.3, 5.5), (0.0, 0.2, 0.0), 44)],
 'spray2': [((1.8, 1.6, 1.4), (-1.5, 0.2, 0.0), 44), ((1.5, 1.4, 1.3), (-1.5, 0.2, 0.0), 40)],
 'end': [((3.0, 2.0, 6.0), (-1.5, 0.4, 0.0), 44), ((2.8, 1.9, 5.4), (0.0, 0.4, 0.0), 42)],
 'end2': [((3.2, 2.2, 5.6), (0.5, 0.4, 0.0), 44), ((2.5, 1.8, 4.6), (0.6, 0.4, 0.0), 42)],
}
def SHADOW_FOR(n, t):
    bn = base(n)
    if bn == 'road': return ((-13.0, 0.0, 0.0), 9.0)
    if bn in ('sign',): return ((-8.0, 0.0, 2.0), 6.0)
    return ((0.0, 0.0, 0.0), 8.0)
def BG_FOR(t): return (0.74, 0.8, 0.88)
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
    if n in ('hook', 'notclose2'): sh = max(sh, 0.07)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(e - tg))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
