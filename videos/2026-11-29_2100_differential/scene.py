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

NAMES = ['hook', 'turn', 'axle', 'fix', 'gears', 'notclose', 'same', 'ice', 'spins', 'wild',
         'brake', 'wait', 'exactly', 'free', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_OUTER = wt(1, 'outer'); T_INNER = wt(1, 'inner')
T_SOLID = wt(2, 'solid'); T_SCRUB = wt(2, 'scrub'); T_HOP = wt(2, 'hop')
T_FIX = wt(3, 'fix'); T_DIFF = wt(3, 'differential'); T_BOX = wt(3, 'box')
T_INSIDE = wt(4, 'inside'); T_FASTER = wt(4, 'faster'); T_SLOWS = wt(4, 'slows')
T_SMOOTH = wt(5, 'smooth'); T_NOT = wt(5, 'not')
T_SAME = wt(6, 'same'); T_ICE = wt(7, 'ice'); T_TINY = wt(7, 'tiny')
T_OTHER = wt(8, 'other'); T_TINY2 = wt(8, 'tiny'); T_SPINS = wt(8, 'spins')
T_WILD = wt(9, 'wild'); T_BRAKES = wt(10, 'brakes'); T_WAIT = wt(11, 'wait'); T_GO = wt(11, 'go')
T_EXACT = wt(12, 'exactly'); T_PUSH = wt(12, 'push')
T_REAL = wt(13, 'real'); T_FREE = wt(13, 'free'); T_SNOW = wt(14, 'snow'); T_KNOW = wt(14, 'know')
T_BALL = T_BRAKES   # audio.py: reveal drop
WILD_I = 9

# ---------------- car geometry (origin = rear axle centre on the ground, forward = -z) ----------------
WR = 0.33; WW = 0.24; TR = 0.80; WB = 2.7
RC = 6.0                       # turning circle radius (rear axle centre)
WHEELS = dict(RL=(-TR, 0.0), RR=(TR, 0.0), FL=(-TR, -WB), FR=(TR, -WB))
ICE_C = (-TR, -0.1); ICE_S = (1.9, 2.8)
TURNING = ('turn', 'axle', 'notclose')
XRAY = ('axle', 'fix', 'gears', 'same', 'ice', 'spins', 'wild', 'brake', 'wait', 'exactly')

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(24, 36)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36)); r.mesh('rb', g.superellipsoid(0.25, 0.25, 20, 40))

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def bx(r, x0, x1, y0, y1, z0, z1, col, **kw):
    return it(r, 'box', M(T((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), S(x1-x0, y1-y0, z1-z0)), col, **kw)
DISC_X = M(R((0, 0, 1), math.pi/2), S(1, 1, 1))   # cylinder axis y -> axis x
def disc_x(rad, th):  # centred disc, axis along x
    return M(R((0, 0, 1), math.pi/2), S(rad, th, rad), T(0, -0.5, 0))
def disc_y(rad, th):
    return M(S(rad, th, rad), T(0, -0.5, 0))

# ---------------- car motion per shot ----------------
V_TURN = 2.6; OM = V_TURN/RC
def pose(t):
    """returns (world pos of rear axle centre, yaw)"""
    k, n, a, b = shot_of(t)
    if n in TURNING:
        ph = -0.35 + OM*(t - a)
        return np.array([-RC + RC*math.cos(ph), 0.0, -RC*math.sin(ph)]), ph
    if n == 'free':
        u = max(0.0, t - T_REAL + 0.1)
        return np.array([0.0, 0.0, -0.9*u*u]), 0.0
    if n == 'end':
        u = t - a
        return np.array([0.0, 0.0, -1.6 - 1.8*u - 0.25*u*u]), 0.0
    return np.zeros(3), 0.0
def car_m(t):
    p, y = pose(t); return M(T(*p), R((0, 1, 0), y))

def wheel_angles(t):
    """rotation angles (rad) for RL, RR, FL, FR"""
    k, n, a, b = shot_of(t); u = t - a
    if n in TURNING:
        wi = OM*(RC - TR)/WR; wo = OM*(RC + TR)/WR
        if n == 'axle': wi = wo = OM*RC/WR
        return dict(RL=wi*u, RR=wo*u, FL=wi*u*1.05, FR=wo*u*1.05)
    if n == 'hook':
        return dict(RL=30*u, RR=0.0, FL=0.0, FR=0.0)
    if n in ('fix', 'same'):
        return dict(RL=4*u, RR=4*u, FL=0, FR=0)
    if n == 'gears':
        f = ss(T_FASTER - 0.2, T_FASTER + 0.3, t)
        wl = 4 + 5*f; wr = 4 - 3*ss(T_SLOWS - 0.2, T_SLOWS + 0.3, t)
        # integrate approx (piecewise smooth enough for visuals)
        return dict(RL=wl*u, RR=wr*u, FL=0, FR=0)
    if n == 'ice':
        return dict(RL=4*u + 10*max(0, t - T_TINY)**2, RR=4*u, FL=0, FR=0)
    if n in ('spins', 'wild'):
        return dict(RL=26*u, RR=0.0, FL=0, FR=0)
    if n == 'brake':
        tb = T_BRAKES + 0.15
        if t < tb: ang = 26*u
        else: ang = 26*(tb - a) + 26*(t - tb) - 11*(t - tb)**2 if t - tb < 1.18 else 26*(tb - a) + 26*1.18 - 11*1.18**2
        return dict(RL=ang, RR=0.0, FL=0, FR=0)
    if n in ('wait', 'exactly'):
        return dict(RL=0.0, RR=0.0, FL=0, FR=0)
    if n == 'free':
        p = 0.9*max(0.0, t - T_REAL + 0.1)**2/WR
        return dict(RL=p, RR=p, FL=p, FR=p)
    if n == 'end':
        p = (1.8*u + 0.25*u*u)/WR
        return dict(RL=p, RR=p, FL=p, FR=p)
    return dict(RL=0, RR=0, FL=0, FR=0)

def brake_glow(t):
    n = shot_of(t)[1]
    if n == 'brake': return ss(T_BRAKES, T_BRAKES + 0.5, t)
    if n in ('wait', 'exactly'): return 1.0
    if n == 'free': return 1 - ss(T_FREE, T_FREE + 0.6, t)
    return 0.0
def clamp_c(t):
    n = shot_of(t)[1]
    if n == 'brake': return ss(T_BRAKES - 0.05, T_BRAKES + 0.15, t)
    if n in ('wait', 'exactly'): return 1.0
    if n == 'free': return 1 - ss(T_FREE, T_FREE + 0.4, t)
    return 0.0
def hop(t):
    if shot_of(t)[1] == 'axle': return 0.07*abs(math.sin(t*19))*ss(T_HOP - 0.3, T_HOP, t)
    return 0.0
def diff_vis(t):
    n = shot_of(t)[1]
    if n in ('hook', 'turn', 'axle', 'notclose', 'free', 'end'): return 0.0
    if n == 'fix': return eob((t - T_DIFF + 0.05)/0.45)
    return 1.0
def ice_vis(t):
    n = shot_of(t)[1]
    if n in ('hook', 'spins', 'wild', 'brake', 'wait', 'exactly', 'free', 'end'): return 1.0
    if n == 'ice': return eob((t - T_ICE + 0.05)/0.4)
    return 0.0

BODY = (0.80, 0.13, 0.11); TIRE = (0.09, 0.09, 0.10); RIM = (0.78, 0.80, 0.84)
GEAR_RING = (1.0, 0.62, 0.15); GEAR_SIDE = (0.35, 0.70, 1.0); GEAR_SPID = (0.40, 0.92, 0.45); STEEL = (0.62, 0.64, 0.68)

def gear(r, Mbase, rad, th, col, nteeth, axis='x', **kw):
    I = []
    if axis == 'x':
        I.append(it(r, 'cyl', M(Mbase, disc_x(rad, th)), col, spec=0.5, shin=60, **kw))
        for i in range(nteeth):
            a = 2*math.pi*i/nteeth
            I.append(it(r, 'box', M(Mbase, R((1, 0, 0), a), T(0, rad + 0.012, 0), S(th*0.9, 0.03, rad*0.22)), col, spec=0.5, **kw))
    else:
        I.append(it(r, 'cyl', M(Mbase, disc_y(rad, th)), col, spec=0.5, shin=60, **kw))
        for i in range(nteeth):
            a = 2*math.pi*i/nteeth
            I.append(it(r, 'box', M(Mbase, R((0, 1, 0), a), T(rad + 0.012, 0, 0), S(0.03, th*0.9, rad*0.22)), col, spec=0.5, **kw))
    return I

def car_items(r, t):
    I = []; Cm = car_m(t); n = shot_of(t)[1]
    xr = n in XRAY
    wa = wheel_angles(t)
    # body
    ba = 0.0 if xr else 1.0
    kw = dict(alpha=ba, order=3, center=tuple((Cm @ np.array([0, 0.8, -1.3, 1]))[:3]), noshadow=True) if xr else {}
    if ba > 0: I.append(it(r, 'rb', M(Cm, T(0, 0.68, -1.35), S(0.92, 0.32, 2.12)), BODY, spec=0.5, shin=70, **kw))
    if ba > 0: I.append(it(r, 'rb', M(Cm, T(0, 1.13, -1.05), S(0.78, 0.26, 1.05)), (0.20, 0.25, 0.32) if not xr else BODY, spec=0.8, shin=90, **kw))
    for sx in (-1, 1):   # tail lights
        if ba > 0: I.append(it(r, 'box', M(Cm, T(sx*0.70, 0.78, 0.765), S(0.24, 0.12, 0.05)), (1.0, 0.2, 0.15), emis=0.6, **kw))
    if xr:   # x-ray chassis frame
        for sx in (-1, 1):
            I.append(it(r, 'box', M(Cm, T(sx*0.5, WR + 0.12, -1.3), S(0.06, 0.08, 4.0)), (0.45, 0.47, 0.52), spec=0.4))
        I.append(it(r, 'box', M(Cm, T(0, WR + 0.12, -WB), S(1.06, 0.07, 0.07)), (0.45, 0.47, 0.52), spec=0.4))
        I.append(it(r, 'box', M(Cm, T(0, WR + 0.12, 0.55), S(1.06, 0.07, 0.07)), (0.45, 0.47, 0.52), spec=0.4))
    # wheels
    for key, (wx, wz) in WHEELS.items():
        sgn = -1 if wx < 0 else 1
        hy = hop(t) if key == 'RL' else 0.0
        Wm = M(Cm, T(wx, WR + hy, wz), R((1, 0, 0), -wa[key]))
        I.append(it(r, 'cyl', M(Wm, disc_x(WR, WW)), TIRE, spec=0.15, shin=20))
        I.append(it(r, 'cyl', M(Wm, T(sgn*(WW/2 + 0.004), 0, 0), disc_x(0.21, 0.02)), RIM, spec=0.7, shin=80))
        for i in range(3):   # spokes -> rotation readable
            I.append(it(r, 'box', M(Wm, T(sgn*(WW/2 + 0.02), 0, 0), R((1, 0, 0), i*math.pi/3), S(0.03, 0.40, 0.06)), (0.25, 0.26, 0.28), spec=0.6))
        I.append(it(r, 'box', M(Wm, T(sgn*(WW/2 + 0.025), 0.17, 0), S(0.03, 0.06, 0.06)), (1.0, 0.82, 0.2), emis=0.4))
        if key[0] == 'R':  # brake disc (+ caliper on all rear wheels)
            glow = brake_glow(t) if key == 'RL' else 0.0
            dc = tuple(np.array(STEEL)*(1 - glow) + np.array([1.0, 0.35, 0.1])*glow)
            I.append(it(r, 'cyl', M(Wm, T(-sgn*(WW/2 + 0.04), 0, 0), disc_x(0.24, 0.03)), dc, spec=0.6, emis=0.7*glow))
            cc = clamp_c(t) if key == 'RL' else 0.0
            cg = 0.035 - 0.022*cc
            for side in (-1, 1):
                I.append(it(r, 'box', M(Cm, T(wx - sgn*(WW/2 + 0.04) + side*cg, WR + hy + 0.17, wz - 0.04), S(0.03, 0.14, 0.18)),
                            (1.0, 0.2, 0.2) if key == 'RL' and n in ('brake', 'wait', 'exactly') else (0.75, 0.75, 0.78), spec=0.4))
    # rear axle shafts + differential
    dv = diff_vis(t)
    y0 = WR
    if n == 'axle' or (n == 'fix' and t < T_DIFF - 0.05):
        solid = (1.0, 0.25, 0.2) if n == 'axle' else STEEL
        I.append(it(r, 'cyl', M(Cm, T(0, y0, 0), disc_x(0.045, 2*TR - WW)), solid, spec=0.6, emis=0.25 if n == 'axle' else 0.0))
    else:
        aL, aR = wa['RL'], wa['RR']
        for sx, aa in ((-1, aL), (1, aR)):
            I.append(it(r, 'cyl', M(Cm, T(sx*(TR - WW/2 + 0.12*dv)/2 + sx*0.06*dv, y0, 0), R((1, 0, 0), -aa), disc_x(0.04, TR - WW/2 - 0.12*dv)), STEEL, spec=0.6))
        if dv > 0.01:
            D = M(Cm, T(0, y0, 0), S(dv))
            car_ang = (aL + aR)/2; sp = (aL - aR)*(0.09/0.06)/2
            Cr = M(D, R((1, 0, 0), -car_ang))
            # ring gear + pinion from driveshaft
            I += gear(r, M(Cr, T(-0.13, 0, 0)), 0.2, 0.035, GEAR_RING, 22, 'x')
            pin_ang = car_ang*(0.2/0.07)
            I += gear(r, M(D, T(-0.06, 0, -0.24), R((1, 0, 0), math.pi/2), R((0, 1, 0), pin_ang)), 0.065, 0.05, GEAR_RING, 9, 'y')
            I.append(it(r, 'cyl', M(D, T(-0.06, 0, -0.28), R((1, 0, 0), math.pi/2), disc_y(0.03, 1.4), T(0, -0.5, 0)), STEEL, spec=0.5))
            # side gears (one per wheel)
            for sx, aa in ((-1, aL), (1, aR)):
                I += gear(r, M(D, T(sx*0.09, 0, 0), R((1, 0, 0), -aa)), 0.085, 0.03, GEAR_SIDE, 14, 'x')
            # spider gears on the carrier
            for sy in (-1, 1):
                I += gear(r, M(Cr, T(0, sy*0.085, 0), R((0, 1, 0), sy*sp)), 0.055, 0.03, GEAR_SPID, 10, 'y')
            I.append(it(r, 'cyl', M(Cr, disc_y(0.012, 0.2)), STEEL, spec=0.5))
            # housing (glass)
            I.append(it(r, 'sph', M(D, T(-0.03, 0, 0), S(0.27, 0.25, 0.27)), (0.75, 0.85, 1.0), alpha=0.16 if xr else 1.0, spec=0.8, shin=90,
                        order=2, center=tuple((Cm @ np.array([0, y0, 0, 1]))[:3]), fres=0.35))
    return I

def track_items(r, t):
    k, n, a, b = shot_of(t)
    if n not in ('turn', 'notclose'): return []
    I = []; ph1 = -0.35 + OM*(t - a); ph0 = -0.35
    for rad, col, t_on in ((RC - TR, (0.35, 0.75, 1.0), T_INNER if n == 'turn' else a), (RC + TR, (1.0, 0.78, 0.2), T_OUTER if n == 'turn' else a)):
        if t < t_on - 0.3 and n == 'turn': continue
        ns = 40
        for i in range(ns):
            p0 = ph0 + (ph1 - ph0)*i/ns; p1 = ph0 + (ph1 - ph0)*(i+1)/ns; pm = (p0+p1)/2
            L = rad*(p1 - p0)*1.05
            c = (-RC + rad*math.cos(pm), 0.015, -rad*math.sin(pm))
            I.append(it(r, 'box', M(T(*c), R((0, 1, 0), pm), S(0.16, 0.02, max(L, 0.01))), col, emis=0.5, noshadow=True))
    return I

RNG = np.random.default_rng(5)
SNOW = [(RNG.uniform(-40, 40), RNG.uniform(-60, 30), RNG.uniform(0.6, 2.5)) for _ in range(40)]

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(400)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(bx(r, -400, 400, -1.0, 0.0, -400, 400, (0.30, 0.31, 0.33), mat=5, spec=0.05))
    if n not in TURNING:
        for sx in (-1, 1):   # road edge lines + snow banks
            I.append(bx(r, sx*3.4 - 0.08, sx*3.4 + 0.08, 0.0, 0.012, -200, 60, (0.92, 0.92, 0.9), spec=0.1))
            I.append(it(r, 'rb', M(T(sx*5.6, 0.0, -40), S(1.6, 0.55, 110)), (0.94, 0.96, 1.0), spec=0.3))
        for i in range(-30, 6):
            I.append(bx(r, -0.07, 0.07, 0.0, 0.012, i*4.0 - 1.2, i*4.0 + 1.2, (0.95, 0.85, 0.3), spec=0.1))
    else:
        for (x, z, s_) in SNOW:
            if math.hypot(x + RC, z) < RC + 4: continue
            I.append(it(r, 'rb', M(T(x, 0, z), S(s_, s_*0.35, s_*1.3)), (0.94, 0.96, 1.0), spec=0.3))
    iv = ice_vis(t)
    if iv > 0.01:
        sx_, sz_ = ICE_S[0]*iv, ICE_S[1]*iv
        I.append(bx(r, ICE_C[0] - sx_/2, ICE_C[0] + sx_/2, 0.0, 0.02, ICE_C[1] - sz_/2, ICE_C[1] + sz_/2, (0.70, 0.88, 1.0), spec=1.2, shin=120, emis=0.15, noshadow=True))
    I += track_items(r, t)
    I += car_items(r, t)
    return I

PS = RNG.random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t); out = []
    Cm = car_m(t)
    def wpt(x, y, z): return (Cm @ np.array([x, y, z, 1.0]))[:3]
    spray = n in ('hook', 'spins', 'wild') or (n == 'ice' and t > T_TINY) or (n == 'brake' and t < T_BRAKES + 0.8)
    if spray:
        amt = 1.0 if n != 'brake' else 1 - ss(T_BRAKES, T_BRAKES + 0.8, t)
        for kk in range(int(220*amt)):
            sd = PS[kk]
            life = (t*1.6 + sd[0]) % 1.0
            p = wpt(-TR + (sd[1] - 0.5)*0.3, 0.05 + life*0.9*sd[2] + 0.3*life, 0.25 + life*(1.5 + 2*sd[3]))
            out.append([*p, 0.016*(1 - life*0.6), 0.88, 0.95, 1.0])
    if n == 'axle' and t > T_SCRUB - 0.2:
        for kk in range(90):
            sd = PS[kk + 500]
            life = (t*0.9 + sd[0]) % 1.0
            p = wpt(-TR - 0.1 + (sd[1] - 0.5)*0.5, 0.05 + life*1.0, 0.3 + life*(1.0 + sd[2]))
            out.append([*p, 0.008 + 0.022*life, 0.62, 0.62, 0.64])
    if n == 'free' and t > T_REAL:
        for kk in range(60):
            sd = PS[kk + 1200]
            life = (t*1.3 + sd[0]) % 1.0
            p = wpt(TR + (sd[1] - 0.5)*0.3, 0.05 + life*0.4, 0.3 + life*1.2)
            out.append([*p, 0.03*(1 - life), 0.75, 0.72, 0.68])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    Cm = car_m(t)
    def wpt(x, y, z): return (Cm @ np.array([x, y, z, 1.0]))[:3]
    def push(x, L, col, al):   # forward push arrow drawn beside a rear wheel at hub height
        sx = -1 if x < 0 else 1
        p0 = wpt(x, 2*WR + 0.1, 0.35); p1 = wpt(x, 2*WR + 0.1, 0.35 - L)
        A.append((p0, p1, col, al))
    G_, Y_, R_ = (80, 220, 110), (255, 210, 63), (255, 80, 70)
    if n == 'same':
        g_ = ease((t - T_SAME + 0.1)/0.35)
        push(-TR, 1.3*g_, Y_, g_); push(TR, 1.3*g_, Y_, g_)
    if n == 'ice':
        s_ = 1.3 - 1.05*ss(T_TINY - 0.1, T_TINY + 0.3, t)
        push(-TR, s_, R_ if t > T_TINY else Y_, 1); push(TR, 1.3, Y_, 1)
    if n == 'spins':
        s_ = 1.3 - 1.05*ss(T_TINY2 - 0.2, T_TINY2 + 0.3, t)
        push(-TR, 0.25, R_, 1); push(TR, s_, R_ if t > T_TINY2 else Y_, 1)
    if n == 'exactly':
        g_ = ease((t - T_PUSH + 0.1)/0.35)
        p0 = wpt(-TR, 2*WR + 0.1, -0.75); p1 = wpt(-TR, 2*WR + 0.1, -0.75 + 0.9*ease((t - T_EXACT)/0.35))
        A.append((p0, p1, R_, 1))
        push(TR, 0.25 + 1.4*g_, G_, 1)
    if n == 'free':
        g_ = ease((t - T_REAL + 0.1)/0.35)
        push(TR, 1.8*g_, G_, g_)
    return A

def anchors(t):
    Cm = car_m(t)
    def wpt(x, y, z): return (Cm @ np.array([x, y, z, 1.0]))[:3]
    ph1 = -0.35 + OM*(t - shot_of(t)[2]); pm = (-0.35 + ph1)/2
    return dict(wheelL=wpt(-TR - WW/2, WR, 0), wheelR=wpt(TR + WW/2, WR, 0), axle=wpt(-0.35, WR, 0),
                diff=wpt(0, WR + 0.22, 0), spider=wpt(0, WR + 0.085, 0), ring=wpt(-0.13, WR + 0.2, 0),
                ice=np.array([ICE_C[0] - 0.5, 0.02, ICE_C[1] - 0.7]), caliper=wpt(-TR + WW/2 + 0.04, WR + 0.25, -0.04),
                inner=np.array([-RC + (RC - TR)*math.cos(pm), 0.02, -(RC - TR)*math.sin(pm)]),
                outer=np.array([-RC + (RC + TR)*math.cos(pm), 0.02, -(RC + TR)*math.sin(pm)]),
                car=wpt(0, 1.2, -1.3))

IMPACTS = sorted([(0.25, 1.0), (T_SCRUB, 0.8), (T_DIFF, 0.9), (T_NOT, 0.8), (T_ICE, 0.7), (T_SPINS, 0.8),
                  (T_BRAKES + 0.15, 1.0), (T_WAIT, 0.8), (T_EXACT, 0.9), (T_FREE, 0.8), (T_KNOW, 0.5)])
GLITCH = [T_NOT, T_WAIT]

# camera: (eye, target, fov); entries in FOLLOW are in car-local coordinates
C = {
 'hook': [((-3.2, 1.3, 3.6), (-0.6, 0.45, -0.3), 40), ((-2.6, 1.0, 2.8), (-0.7, 0.4, -0.2), 38)],
 'turn': [((-2.2, 14.0, 8.0), (-1.4, 0, -0.2), 40), ((-2.6, 13.0, 7.0), (-1.6, 0, -0.6), 40)],
 'axle': [((-1.2, 4.6, 4.6), (-0.2, 0.3, -0.4), 40), ((-1.0, 4.2, 4.0), (-0.3, 0.3, -0.4), 40)],
 'fix': [((0.9, 2.2, 2.6), (0, 0.33, 0), 40), ((0.5, 1.4, 1.5), (0, 0.33, 0), 38)],
 'gears': [((0.55, 0.95, 0.85), (0, 0.33, 0), 40), ((0.42, 0.80, 0.70), (0, 0.33, -0.02), 40)],
 'notclose': [((-1.0, 7.5, 7.5), (-0.6, 0, -0.6), 40), ((-3.0, 5.0, 5.0), (-1.2, 0, -2.4), 40)],
 'same': [((0.0, 5.2, 4.4), (0, 0.3, -0.5), 40), ((0.0, 4.9, 4.1), (0, 0.3, -0.5), 40)],
 'ice': [((-0.5, 5.0, 4.2), (-0.1, 0.3, -0.5), 40), ((-0.4, 4.7, 3.9), (-0.1, 0.3, -0.5), 40)],
 'spins': [((0.5, 5.0, 4.2), (0.1, 0.3, -0.5), 40), ((0.2, 4.7, 3.9), (0.0, 0.3, -0.5), 40)],
 'wild': [((-1.9, 0.5, 1.7), (-0.8, 0.35, 0.0), 38), ((-1.6, 0.45, 1.3), (-0.8, 0.35, 0.0), 34)],
 'brake': [((0.45, 1.05, 1.15), (-0.75, 0.40, -0.05), 40), ((0.30, 0.95, 0.95), (-0.75, 0.40, -0.05), 38)],
 'wait': [((-1.5, 1.4, 2.6), (-0.4, 0.35, -0.2), 40), ((-1.2, 1.2, 2.2), (-0.4, 0.35, -0.2), 40)],
 'exactly': [((0.0, 5.0, 4.2), (0.0, 0.3, -0.6), 40), ((0.0, 4.7, 3.9), (0.0, 0.3, -0.6), 40)],
 'free': [((3.0, 1.6, 3.8), (0.0, 0.5, -1.2), 40), ((3.2, 2.0, 4.2), (0.0, 0.5, -3.0), 42)],
 'end': [((1.8, 2.0, 6.0), (0, 0.6, -3.0), 40), ((1.2, 2.6, 7.0), (0, 0.6, -6.0), 40)],
}
FOLLOW = ('axle',)
SHADOW = {n: ((0, 0, -1.3), 5) for n in NAMES}
SHADOW['turn'] = ((-RC, 0, 0), 12); SHADOW['notclose'] = ((-3, 0, -2), 9); SHADOW['end'] = ((0, 0, -5), 7)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n in FOLLOW:
        Cm = car_m(t); e = (Cm @ np.array([*e, 1.0]))[:3]; tg = (Cm @ np.array([*tg, 1.0]))[:3]
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.18*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
