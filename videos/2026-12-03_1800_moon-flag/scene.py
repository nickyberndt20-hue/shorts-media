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

SENT_NAMES = ['hook', 'fake', 'tease', 'noair', 'wait', 'catch', 'rod', 'jam', 'twist', 'earth', 'moon', 'wiggle', 'end']
EXTRA = [('hook2', wt(0, 'waving') - 0.06), ('fake2', wt(1, 'proves') - 0.06), ('tease2', wt(2, 'even') - 0.06),
         ('noair2', wt(3, 'so') - 0.06), ('wait2', wt(4, 'weird') - 0.06), ('rod2', wt(6, 'holds') - 0.06),
         ('jam2', wt(7, 'flag') - 0.06), ('twist2', wt(8, 'in') - 0.06), ('earth2', wt(9, 'swing') - 0.06),
         ('moon2', wt(10, 'no') - 0.06), ('wiggle2', wt(11, 'then') - 0.06), ('end2', wt(12, 'a') - 0.06)]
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

T_WAVING = wt(0, 'waving'); T_MOON0 = wt(0, 'moon'); T_PROVES = wt(1, 'proves'); T_FAKED = wt(1, 'faked')
T_WEIRDER = wt(2, 'weirder'); T_AIR3 = wt(3, 'air'); T_WIND = wt(3, 'wind'); T_WAIT = wt(4, 'wait'); T_WEIRD = wt(4, 'weird')
T_CATCH = wt(5, 'catch'); T_HIDDEN = wt(6, 'hidden'); T_ROD = wt(6, 'rod'); T_SIDE = wt(6, 'sideways')
T_JAMMED = wt(7, 'jammed'); T_WRINKLY = wt(7, 'wrinkly'); T_TWISTED = wt(8, 'twisted'); T_SWUNG = wt(8, 'swung')
T_EARTH = wt(9, 'earth'); T_SLOWS = wt(9, 'slows'); T_FAST = wt(9, 'fast'); T_NOAIR = wt(10, 'no'); T_SLOW10 = wt(10, 'slow')
T_WIGGLES = wt(11, 'wiggles'); T_LONGER = wt(11, 'longer'); T_FREEZES = wt(11, 'freezes')
T_NOWIND = wt(12, 'no'); T_JUST = wt(12, 'just'); T_CONFUSED = wt(12, 'confused')
T_BALL = st(6) + 0.1            # breakdown drops into the reveal ("A hidden rod ...")

# ---------------- geometry ----------------
PH = 2.55; RY = 2.45; FW = 1.42; FH = 0.92; NX = 22; NY = 13
REGO = (0.56, 0.55, 0.53); WHITE = (0.93, 0.93, 0.95); REDF = (0.78, 0.12, 0.14); BLUF = (0.12, 0.18, 0.45)
GOLD = (0.95, 0.72, 0.25); YEL = (1.0, 0.8, 0.2); DARK = (0.12, 0.12, 0.14)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 20)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def world(n): return 'earth' if base(n) == 'earth' else 'moon'

def swing_free(tau, A=0.5, w=5.0, damp=0.12):
    if tau < 0: return 0.0, 0.0
    e = math.exp(-damp*tau); th = A*e*math.sin(w*tau)
    dth = A*e*(w*math.cos(w*tau) - damp*math.sin(w*tau))
    return th, dth

def flag_state(t):
    """theta: yaw of rod+cloth around the pole, dth: its speed, amp: ripple, wr: wrinkles, rod: rod length 0..1,
    jam: rod stuck short, xr: x-ray amount, ph: ripple phase"""
    k, n, a, b = shot_of(t); bn = base(n)
    s = dict(theta=0.0, dth=0.0, amp=0.0, wr=1.0, rod=1.0, jam=0.0, xr=0.0, ph=t*9.0, astro=False)
    if bn in ('hook', 'fake', 'tease'):
        s['theta'] = 0.42*math.sin(5.5*t + 0.6); s['dth'] = 0.42*5.5*math.cos(5.5*t + 0.6); s['amp'] = 0.13
        if bn == 'tease': s['theta'] *= 0.7; s['dth'] *= 0.7
    elif bn == 'noair':
        f = 1 - ease((t - st(3) + 0.08)/0.35)
        s['theta'] = 0.3*f*math.sin(5.5*t); s['amp'] = 0.08*f
    elif bn == 'wait':
        u = t - st(4)
        s['theta'] = 0.4*math.sin(6.5*u)*ss(0, 0.15, u); s['dth'] = 0.4*6.5*math.cos(6.5*u); s['amp'] = 0.14
    elif n == 'catch':
        tf = min(t, T_CATCH)                       # freeze frame on "catch"
        u = tf - st(4)
        s['theta'] = 0.4*math.sin(6.5*u); s['amp'] = 0.14; s['ph'] = tf*9.0
    elif bn == 'rod':
        s['wr'] = 0.0; s['xr'] = 1.0 if n == 'rod2' else ss(st(6) - 0.1, T_HIDDEN + 0.1, t)
        s['rod'] = ease((t - T_ROD + 0.05)/0.55)
    elif bn == 'jam':
        j = ss(T_JAMMED - 0.05, T_JAMMED + 0.18, t)
        s['jam'] = j; s['rod'] = 1 - 0.24*j + 0.03*math.sin((t - T_JAMMED)*40)*math.exp(-max(0, t - T_JAMMED)*8)*(t > T_JAMMED)
        s['wr'] = j if n == 'jam' else 1.0
        s['xr'] = 1.0 if n == 'jam' else 1 - ss(T_WRINKLY, T_WRINKLY + 0.4, t)
    elif bn == 'twist':
        s['astro'] = True; s['jam'] = 1.0; s['rod'] = 0.76
        u = t - st(8)
        if n == 'twist':
            ph = 0.35*math.sin(11*u)*ss(0, 0.1, u); s['theta'] = ph; s['dth'] = 0.35*11*math.cos(11*u); s['twist'] = ph
        else:
            th, dth = swing_free(t - a, A=0.6, w=5.0, damp=0.1)
            s['theta'] = th; s['dth'] = dth; s['amp'] = 0.05
    elif bn == 'earth':
        s['jam'] = 1.0; s['rod'] = 0.76
        th, dth = swing_free(t - st(9) + 0.05, A=0.55, w=5.0, damp=3.2); s['theta'] = th; s['dth'] = dth
    elif bn in ('moon', 'wiggle'):
        s['jam'] = 1.0; s['rod'] = 0.76
        th, dth = swing_free(t - st(10) + 0.05, A=0.55, w=5.0, damp=0.1)
        if n == 'wiggle2':
            f = 1 - ss(T_FREEZES - 0.05, T_FREEZES + 0.3, t); th *= f; dth *= f
        s['theta'] = th; s['dth'] = dth; s['amp'] = 0.04
    elif bn == 'end':
        s['jam'] = 1.0; s['rod'] = 0.76
        if n == 'end2':
            u = t - T_CONFUSED + 0.1
            if u > 0: s['theta'] = 0.42*math.sin(5.5*u)*ss(0, 0.2, u); s['dth'] = 0.42*5.5*math.cos(5.5*u); s['amp'] = 0.13*ss(0, 0.3, u)
    return s

def cloth_point(u, v, s):
    """local position (before yaw) of cloth point u (0 at pole .. 1 free end), v (0 bottom .. 1 top).
    The rod sets how far the top edge is held out; a short rod bunches the cloth into folds."""
    rodf = max(0.08, s['rod'])
    x = 0.03 + u*FW*rodf
    y = RY - (1 - v)*FH*(1 - 0.05*(1 - rodf))
    z = s['amp']*u*math.sin(2*math.pi*1.3*u - s['ph'] + 0.8*v)
    fold = s['wr']*0.035 + 0.16*(1 - rodf)
    z += fold*math.sin(u*30 + 1.0)*(0.5 + 0.5*u)*(0.55 + 0.45*v)
    z += -0.05*s['dth']*u*u                          # cloth lags behind the swing
    return np.array([x, y, z])

def yaw(p, th):
    c, s_ = math.cos(th), math.sin(th)
    return np.array([p[0]*c + p[2]*s_, p[1], -p[0]*s_ + p[2]*c])

def cloth_col(i, j):
    u = (i + 0.5)/NX; row = NY - 1 - j          # row 0 = top stripe
    if u < 0.4 and row < 7: return BLUF
    return REDF if row % 2 == 0 else WHITE

def flag_items(r, I, t, s, base_pos=(0, 0, 0)):
    th = s['theta'] + s.get('twist', 0.0)*0.0
    bp_ = np.array(base_pos, float)
    tw = s.get('twist', 0.0)
    I.append(it(r, 'cyl', M(T(*bp_), R((0, 1, 0), tw), S(0.028, PH, 0.028)), (0.85, 0.85, 0.88), spec=0.7, shin=60))
    I.append(it(r, 'sph', M(T(*(bp_ + [0, PH, 0])), S(0.045)), GOLD, spec=0.8))
    # rod
    rl = max(0.02, s['rod']*FW)
    glow = s['xr']
    rr = 0.016 + 0.012*glow
    p0 = yaw(np.array([0.0, RY, 0.0]), th) + bp_
    I.append(it(r, 'cyl', M(T(*p0), R((0, 1, 0), th), R((0, 0, 1), -math.pi/2), S(rr, rl, rr)),
                tuple(lerp((0.85, 0.85, 0.88), YEL, glow)), spec=0.7, emis=0.6*glow))
    a_c = 1.0 - 0.55*s['xr']
    dx = FW/NX; dy = FH/NY
    for i in range(NX):
        for j in range(NY):
            u = (i + 0.5)/NX; v = (j + 0.5)/NY
            p = cloth_point(u, v, s)
            pr = cloth_point(min(1, u + 0.02), v, s); pu = cloth_point(u, min(1, v + 0.03), s)
            tx = pr - p; ty = pu - p
            ang = math.atan2(-tx[2], tx[0] + 1e-6)
            tilt = math.atan2(ty[0], ty[1] + 1e-6)
            sx = max(dx*0.3, float(np.linalg.norm(tx))/(0.02*FW)*dx*1.08)
            wp = yaw(p, th) + bp_
            kw = dict(spec=0.12)
            if a_c < 0.99: kw.update(alpha=a_c, order=2)
            I.append(it(r, 'box', M(T(*wp), R((0, 1, 0), th + ang), R((0, 0, 1), -tilt), S(min(sx, dx*2.0), dy*1.06, 0.012)), cloth_col(i, j), **kw))

def astronaut(r, I, t, pos=(-0.42, 0, 0.3), facing=0.9):
    k, n, a, b = shot_of(t)
    P = np.array(pos, float)
    bob = 0.03*math.sin(t*11)
    def L_(p): return yaw(np.array(p), facing) + P
    W_ = (0.95, 0.95, 0.96)
    for sx in (-0.12, 0.12):
        I.append(it(r, 'cyl', M(T(*L_((sx, 0.0, 0))), S(0.09, 0.8, 0.09)), W_, spec=0.2))
        I.append(it(r, 'box', M(T(*L_((sx, 0.05, 0.03))), R((0, 1, 0), facing), S(0.2, 0.12, 0.3)), (0.55, 0.55, 0.58)))
    I.append(it(r, 'sph', M(T(*L_((0, 1.15 + bob, 0))), R((0, 1, 0), facing), S(0.3, 0.42, 0.24)), W_, spec=0.25))
    I.append(it(r, 'box', M(T(*L_((0, 1.2 + bob, -0.27))), R((0, 1, 0), facing), S(0.46, 0.55, 0.22)), (0.85, 0.85, 0.86), spec=0.2))
    I.append(it(r, 'sph', M(T(*L_((0, 1.68 + bob, 0))), S(0.2)), W_, spec=0.4))
    I.append(it(r, 'sph', M(T(*L_((0, 1.68 + bob, 0.07))), R((0, 1, 0), facing), S(0.15, 0.13, 0.15)), GOLD, spec=1.0, shin=90))
    # arms reaching to the pole (pole at world origin)
    for sx, hy in ((-0.25, 1.05), (0.25, 1.25)):
        sh = L_((sx, 1.35 + bob, 0.02)); hd = np.array([0.0, hy, 0.0]) + np.array([0.0, 0, 0.05])
        v = hd - sh; L2 = float(np.linalg.norm(v)); mid = (sh + hd)/2
        yax = v/L2; ang = math.acos(cl(yax[1], -1, 1)); ax = np.cross([0, 1, 0], yax)
        rot = R(ax, ang) if np.linalg.norm(ax) > 1e-4 else np.eye(4)
        I.append(it(r, 'cyl', M(T(*sh), rot, S(0.07, L2, 0.07)), W_, spec=0.2))
        I.append(it(r, 'sph', M(T(*hd), S(0.08)), (0.8, 0.8, 0.82)))

def lander(r, I):
    P = np.array([-3.6, 0, -4.2])
    I.append(it(r, 'box', M(T(*(P + [0, 1.35, 0])), R((0, 1, 0), 0.5), S(2.2, 1.1, 2.2)), GOLD, spec=0.9, shin=30))
    I.append(it(r, 'box', M(T(*(P + [0, 2.35, 0])), R((0, 1, 0), 0.9), S(1.5, 0.9, 1.5)), (0.72, 0.72, 0.74), spec=0.4))
    I.append(it(r, 'cyl', M(T(*(P + [0, 2.8, 0])), S(0.35, 0.3, 0.35)), (0.3, 0.3, 0.32)))
    for k in range(4):
        a = 0.5 + math.pi/4 + k*math.pi/2
        d = np.array([math.cos(a), 0, math.sin(a)])
        top = P + [0, 1.3, 0] + d*1.0; foot = P + d*1.9 + [0, 0.05, 0]
        v = top - foot; L2 = float(np.linalg.norm(v)); yax = v/L2
        ax = np.cross([0, 1, 0], yax); ang = math.acos(cl(yax[1], -1, 1))
        I.append(it(r, 'cyl', M(T(*foot), R(ax, ang), S(0.05, L2, 0.05)), (0.7, 0.7, 0.72), spec=0.6))
        I.append(it(r, 'cyl', M(T(*foot), S(0.28, 0.06, 0.28)), (0.75, 0.75, 0.77), spec=0.5))

CRATERS = [(-6, -9, 2.0), (5, -12, 3.0), (8, -4, 1.4), (-9, -2, 1.6), (2, -20, 4.0), (-14, -18, 3.5), (3.5, 2.5, 0.8), (-2.5, 3.0, 0.6), (12, -25, 5)]
TREES = [(-6, -10), (-3, -14), (4, -11), (7, -16), (-9, -18), (10, -8), (1, -20), (-12, -7)]

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n)
    s = flag_state(t)
    if world(n) == 'earth':
        I = [it(r, 'sph', M(T(*e), S(600)), (1, 1, 1), mat=4, noshadow=True)]
        I.append(it(r, 'box', M(T(0, -0.5, 0), S(900, 1.0, 900)), (0.42, 0.62, 0.32), spec=0.03, mat=5))
        for (x, z) in TREES:
            I.append(it(r, 'cyl', M(T(x, 0, z), S(0.15, 1.4, 0.15)), (0.4, 0.28, 0.18)))
            I.append(it(r, 'sph', M(T(x, 2.0, z), S(0.9, 1.1, 0.9)), (0.25, 0.5, 0.22), spec=0.05))
        flag_items(r, I, t, s)
        return I
    I = [it(r, 'box', M(T(0, -0.5, 0), S(900, 1.0, 900)), REGO, spec=0.03, mat=5)]
    for (x, z, rad) in CRATERS:
        I.append(it(r, 'sph', M(T(x, 0.0, z), S(rad, 0.10*rad, rad)), (0.62, 0.61, 0.58), spec=0.02, mat=5))
        I.append(it(r, 'sph', M(T(x, 0.02, z), S(rad*0.8, 0.09*rad, rad*0.8)), (0.38, 0.37, 0.36), spec=0.02, mat=5))
    # Earth in the black sky
    EP = np.array([-28.0, 32.0, -110.0])
    I.append(it(r, 'sph', M(T(*EP), S(6.0)), (0.25, 0.5, 0.95), emis=0.75, noshadow=True))
    for (dx_, dy_, dz_, rr) in ((1.5, 1.8, 4.6, 2.6), (-2.6, -1.4, 4.4, 2.2), (2.8, -2.6, 4.2, 1.6)):
        I.append(it(r, 'sph', M(T(*(EP + [dx_, dy_, dz_ - 4.0])), S(rr, rr, 1.8)), (0.35, 0.65, 0.3), emis=0.7, noshadow=True))
    I.append(it(r, 'sph', M(T(*(EP + [-1.0, 3.5, 0.6])), S(3.2, 1.0, 4.0)), (0.95, 0.95, 0.97), emis=0.8, noshadow=True))
    lander(r, I)
    flag_items(r, I, t, s)
    if s['astro']: astronaut(r, I, t)
    # footprints
    for q in range(10):
        x = -0.6 - q*0.32; z = 0.5 + 0.18*((q % 2)*2 - 1) - q*0.35
        I.append(it(r, 'box', M(T(x, 0.004, z), R((0, 1, 0), 0.8), S(0.12, 0.01, 0.28)), (0.36, 0.35, 0.34), noshadow=True))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((9000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def burst(t, t0, src, n0, cnt, spd=3.0, col=(0.6, 0.59, 0.56), size=0.018, life=1.2, grav=1.62):
    age = t - t0
    if age < 0 or age > life: return None
    sd = PS[n0:n0 + cnt]
    v = (sd[:, 0:3] - np.array([0.5, 0.0, 0.5]))*spd
    p = np.asarray(src) + v*age + np.stack([np.zeros(cnt), -0.5*grav*age*age*np.ones(cnt), np.zeros(cnt)], 1)
    p[:, 1] = np.maximum(p[:, 1], 0.01)
    return pk(p, (size*(0.5 + sd[:, 3]))*(1 - 0.5*age/life) + 0.003, np.tile(col, (cnt, 1)))
def wind(t, f, n0=2000, cnt=260):
    if f <= 0.01: return None
    sd = PS[n0:n0 + cnt]
    x = -4 + ((t*6.0 + sd[:, 0]*8.0) % 8.0)
    y = 0.6 + sd[:, 1]*2.6; z = (sd[:, 2] - 0.5)*3
    out = []
    for j in range(4):
        p = np.stack([x - j*0.09, y + 0.05*np.sin(x*2 + j), z], 1)
        out.append(pk(p, np.full(cnt, 0.012*f), np.tile((0.85, 0.9, 1.0), (cnt, 1))))
    return np.vstack(out)
def air(t, n0=5000, cnt=500):
    sd = PS[n0:n0 + cnt]
    p = np.stack([(sd[:, 0] - 0.5)*5 + 0.2*np.sin(t*0.7 + sd[:, 3]*6), 0.3 + sd[:, 1]*3.0 + 0.1*np.sin(t*0.9 + sd[:, 4]*6), (sd[:, 2] - 0.5)*4], 1)
    return pk(p, np.full(cnt, 0.01), np.tile((0.95, 0.97, 1.0), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t); out = []; bn = base(n)
    if n == 'noair':
        w = wind(t, 1 - ss(T_AIR3 - 0.1, T_AIR3 + 0.25, t))
        if w is not None: out.append(w)
    if bn == 'earth': out.append(air(t))
    if n == 'twist':
        for j in range(3):
            bb = burst(t, st(8) + j*0.35, (0, 0.02, 0), 3000 + j*300, 300, spd=2.2)
            if bb is not None: out.append(bb)
    if n == 'hook':
        bb = burst(t, -0.2, (0.3, 0.02, 0.4), 6000, 300, spd=2.0)
        if bb is not None: out.append(bb)
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    s = flag_state(t)
    if n == 'rod2':
        p0 = np.array([0.15, RY + 0.18, 0.05]); A.append((p0, p0 + np.array([1.25, 0, 0]), (255, 196, 60), 0.95))
    if n == 'twist':
        for sg in (-1, 1):
            c = np.array([0, 0.5, 0]); ph = t*8*sg
            p0 = c + np.array([0.35*math.cos(ph), 0, 0.35*math.sin(ph)]); p1 = c + np.array([0.35*math.cos(ph + 1.2*sg), 0, 0.35*math.sin(ph + 1.2*sg)])
            A.append((p0, p1, (80, 200, 110), 0.95))
    if n == 'jam':
        tip = yaw(np.array([s['rod']*FW + 0.05, RY + 0.1, 0]), s['theta'])
        A.append((tip + np.array([0.5, 0, 0]), tip + np.array([0.08, 0, 0]), (235, 80, 70), 0.9*ss(T_JAMMED, T_JAMMED + 0.1, t)))
    return A

def anchors(t):
    s = flag_state(t); th = s['theta']
    return dict(rod=yaw(np.array([0.55*s['rod']*FW, RY, 0.0]), th),
                rodend=yaw(np.array([s['rod']*FW, RY, 0.0]), th),
                pole=np.array([0.0, 1.0, 0.0]),
                cloth=yaw(cloth_point(0.6, 0.4, s), th))

IMPACTS = sorted([(0.15, 0.9), (T_WAVING, 0.6), (T_FAKED, 0.9), (T_WEIRDER, 0.6), (T_AIR3, 0.6), (T_WIND, 0.7), (T_WAIT, 0.8),
                  (T_CATCH, 0.9), (T_ROD, 0.7), (T_JAMMED, 0.9), (T_WRINKLY, 0.5), (T_TWISTED, 0.6), (T_SWUNG, 0.8),
                  (T_FAST, 0.6), (T_NOAIR, 0.7), (T_FREEZES, 0.9), (T_NOWIND, 0.6), (T_CONFUSED, 0.8)])
GLITCH = [T_FAKED, T_WAIT, T_JAMMED, T_FREEZES]

# world-space camera keys: (eye, target, fov)
C = {
 'hook': [((1.9, 1.5, 3.0), (0.7, 2.0, 0.0), 40), ((1.6, 1.6, 2.6), (0.7, 2.0, 0.0), 38)],
 'hook2': [((-1.6, 1.3, 3.6), (0.4, 1.8, -0.5), 46), ((-1.4, 1.35, 3.2), (0.4, 1.8, -0.5), 44)],
 'fake': [((3.5, 1.6, 4.2), (0.2, 1.7, -1.0), 46), ((3.1, 1.6, 3.8), (0.2, 1.7, -1.0), 44)],
 'fake2': [((1.0, 2.1, 2.0), (0.7, 2.0, 0.0), 38), ((0.9, 2.1, 1.7), (0.7, 2.0, 0.0), 34)],
 'tease': [((2.6, 1.4, 4.0), (0.5, 1.9, 0.0), 42), ((2.2, 1.4, 3.6), (0.5, 1.9, 0.0), 40)],
 'tease2': [((1.5, 2.2, 2.0), (-3.0, 5.5, -12.0), 44), ((1.5, 2.2, 1.9), (-6.0, 9.0, -22.0), 40)],
 'noair': [((-1.0, 1.7, 4.0), (0.5, 1.8, 0.0), 44), ((-0.8, 1.7, 3.6), (0.5, 1.8, 0.0), 42)],
 'noair2': [((1.3, 1.9, 2.6), (0.7, 2.0, 0.0), 40), ((1.2, 1.9, 2.3), (0.7, 2.0, 0.0), 36)],
 'wait': [((0.9, 1.9, 1.9), (0.7, 2.05, 0.0), 40), ((0.8, 1.95, 1.6), (0.7, 2.05, 0.0), 34)],
 'wait2': [((2.4, 1.2, 2.4), (0.6, 2.0, 0.0), 42), ((2.1, 1.25, 2.1), (0.6, 2.0, 0.0), 38)],
 'catch': [((0.6, 2.0, 2.2), (0.7, 2.05, 0.0), 40), ((0.6, 2.0, 2.0), (0.7, 2.05, 0.0), 36)],
 'rod': [((0.8, 1.9, 3.2), (0.6, 1.95, 0.0), 42), ((0.75, 1.95, 2.9), (0.65, 2.0, 0.0), 40)],
 'rod2': [((1.6, 2.6, 2.2), (0.7, 2.3, 0.0), 40), ((1.4, 2.6, 1.9), (0.7, 2.3, 0.0), 38)],
 'jam': [((1.5, 2.4, 1.7), (0.75, 2.3, 0.0), 40), ((1.4, 2.4, 1.5), (0.75, 2.3, 0.0), 36)],
 'jam2': [((0.7, 1.9, 2.4), (0.7, 2.0, 0.0), 42), ((0.7, 1.95, 2.1), (0.7, 2.0, 0.0), 38)],
 'twist': [((0.4, 1.2, 3.2), (0.0, 1.2, 0.0), 44), ((0.5, 1.1, 2.8), (0.0, 1.1, 0.0), 42)],
 'twist2': [((2.6, 1.8, 3.4), (0.5, 1.6, 0.0), 44), ((2.3, 1.8, 3.1), (0.5, 1.7, 0.0), 42)],
 'earth': [((1.2, 1.6, 3.4), (0.6, 1.9, 0.0), 42), ((1.0, 1.6, 3.1), (0.6, 1.95, 0.0), 40)],
 'earth2': [((-1.2, 1.5, 3.2), (0.6, 1.95, 0.0), 42), ((-1.0, 1.5, 2.9), (0.6, 1.95, 0.0), 40)],
 'moon': [((1.4, 1.5, 3.2), (0.6, 1.9, 0.0), 42), ((1.2, 1.5, 2.9), (0.6, 1.95, 0.0), 40)],
 'moon2': [((-1.4, 1.6, 3.4), (0.5, 1.9, -0.3), 44), ((-1.2, 1.6, 3.1), (0.5, 1.9, -0.3), 42)],
 'wiggle': [((1.9, 1.9, 3.0), (0.6, 1.9, 0.0), 40), ((1.7, 1.8, 2.8), (0.6, 1.9, 0.0), 38)],
 'wiggle2': [((0.9, 1.8, 2.6), (0.7, 2.0, 0.0), 40), ((0.85, 1.85, 2.2), (0.7, 2.0, 0.0), 34)],
 'end': [((3.2, 1.4, 4.4), (0.0, 1.6, -1.2), 46), ((2.8, 1.45, 3.9), (0.1, 1.7, -1.0), 44)],
 'end2': [((2.2, 1.45, 3.4), (0.7, 2.0, 0.0), 42), ((1.9, 1.5, 3.0), (0.7, 2.0, 0.0), 40)],
}
ZOOM = {'fake2': 2.6, 'twist': 1.9, 'jam': 2.3, 'rod2': 1.7, 'wait': 1.7, 'catch': 1.7}
def SHADOW_FOR(n, t): return ((0.0, 1.0, 0.0), 4.0)
def BG_FOR(t): return (0.86, 0.91, 0.97) if world(shot_of(t)[1]) == 'earth' else (0.01, 0.01, 0.015)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n != 'tease2':
        e = tg + (e - tg)*ZOOM.get(n, 2.0)
        dy = -0.45 if base(n) == 'twist' else (-0.1 if n == 'jam' else -0.55)
        tg = tg + np.array([0, dy, 0]); e = e + np.array([0, dy*0.4, 0])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if n == 'hook': sh = max(sh, 0.06)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(e - tg))
    if n == 'tease2': scale = 0.06*3.5
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
