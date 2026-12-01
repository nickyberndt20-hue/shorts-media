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

NAMES = ['hook', 'smooth', 'grip', 'rain', 'ski', 'grooves', 'rivers', 'notclose', 'wear',
         'surf', 'secret', 'wait', 'nope', 'replace', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def SH(n): return SHOT_T[NAMES.index(n)], SHOT_T[NAMES.index(n)+1]

T_SURF0 = wt(0, 'surfing'); T_STEER = wt(0, 'steering'); T_NOTHING = wt(0, 'nothing')
T_SMOOTH = wt(1, 'smooth'); T_GRIPS = wt(1, 'grips'); T_CRAZY = wt(1, 'crazy')
T_RUBBER = wt(2, 'rubber'); T_TOUCH = wt(2, 'touches'); T_GRIP2 = wt(2, 'grip')
T_RAINS = wt(3, 'rains'); T_WATER3 = wt(3, 'water'); T_NOWHERE = wt(3, 'nowhere')
T_RIDES = wt(4, 'rides'); T_TOP = wt(4, 'top'); T_SKI = wt(4, 'ski')
T_CUT = wt(5, 'cut'); T_DEEP = wt(5, 'deep'); T_GROOVES5 = wt(5, 'grooves')
T_ESCAPES = wt(6, 'escapes'); T_RIVERS = wt(6, 'rivers')
T_NOT = wt(7, 'not')
T_WEARS = wt(8, 'wears'); T_LITTLE = wt(8, 'little')
T_SHALLOW = wt(9, 'shallow'); T_SURFS = wt(9, 'surfs')
T_HID = wt(10, 'hid'); T_SECRET = wt(10, 'secret')
T_WAIT = wt(11, 'wait'); T_BUMPS = wt(11, 'bumps'); T_MISTAKE = wt(11, 'mistake')
T_NOPE = wt(12, 'nope'); T_WARNING = wt(12, 'warning'); T_WEARBARS = wt(12, 'wear')
T_WEARS13 = wt(13, 'wears'); T_THEM = wt(13, 'them'); T_NEW = wt(13, 'new')
T_CHECK = wt(14, 'check'); T_FIND = wt(14, 'find'); T_BUMPS14 = wt(14, 'bumps')
T_BALL = T_GROOVES5        # audio.py: breakdown drops into the reveal
WILD_I = 5

# ---------------- tire geometry ----------------
RT = 0.5            # tire radius
DG = 0.11           # groove depth (exaggerated)
BARH = 0.30         # wear bar height as fraction of groove depth
HW = 0.35           # half width
RIBS = [(-0.35, -0.22), (-0.16, -0.03), (0.03, 0.16), (0.22, 0.35)]
GROOVES = [(-0.22, -0.16), (-0.03, 0.03), (0.16, 0.22)]
NBAR = 8
WX, WZ = 1.5, 1.0   # wheel positions (x = +-WX, z = +-WZ)
FR = (WX, WZ)       # the hero tire (front right, near the camera)

# ---------------- speed / distance ----------------
def vel(t):
    a, b = SH('secret')
    if t < a + 0.2: return 8.0
    return 8.0*(1 - ss(a + 0.2, a + 1.4, t))
_TG = np.arange(0, DUR + 1, 1/240.0)
_DG = np.concatenate([[0], np.cumsum([vel(x) for x in _TG[:-1]])/240.0])
def dist(t): return float(np.interp(t, _TG, _DG))

# ---------------- state per time ----------------
def groove(t):
    n = shot_of(t)[1]
    if n in ('smooth', 'grip', 'rain', 'ski'): return 0.0
    if n == 'grooves': return ease((t - T_CUT)/(T_GROOVES5 + 0.3 - T_CUT))
    return 1.0
def wear(t):
    n = shot_of(t)[1]
    if n == 'hook': return 0.78
    if n == 'wear': return 0.78*ease((t - T_WEARS + 0.1)/(T_LITTLE + 0.3 - T_WEARS))
    if n == 'surf': return 0.78
    if n in ('secret', 'wait', 'nope'): return 0.35
    if n == 'replace':
        if t < T_NEW - 0.05: return 0.35 + 0.65*ease((t - T_WEARS13)/(T_THEM + 0.3 - T_WEARS13))
        return 1.0 - eob((t - T_NEW + 0.05)/0.35)
    return 0.0
def newpop(t):
    if shot_of(t)[1] == 'replace' and t > T_NEW - 0.05:
        u = t - T_NEW + 0.05; return 0.10*math.sin(min(u, 0.4)/0.4*math.pi)
    return 0.0
def water(t):
    n = shot_of(t)[1]
    if n in ('smooth', 'grip'): return 0.0
    if n == 'rain': return ss(T_RAINS - 0.2, T_WATER3 + 0.4, t)
    if n == 'secret': a, b = SH('secret'); return 1 - ss(a, a + 1.2, t)
    if n in ('wait', 'nope', 'replace', 'end'): return 0.0
    return 1.0
def rain(t):
    n = shot_of(t)[1]
    if n in ('smooth', 'grip'): return 0.0
    if n == 'rain': return ss(T_RAINS - 0.4, T_RAINS + 0.1, t)
    if n == 'secret': a, b = SH('secret'); return 1 - ss(a, a + 0.8, t)
    if n in ('wait', 'nope', 'replace', 'end'): return 0.0
    return 1.0
def wedge(t):
    """water piled up in front of the tire"""
    n = shot_of(t)[1]
    if n == 'hook': return 1.0
    if n == 'rain': return ease((t - T_WATER3)/(T_NOWHERE + 0.5 - T_WATER3))
    if n == 'ski': return 1.0
    if n == 'grooves': return 1.0 - ss(T_GROOVES5, T_GROOVES5 + 0.5, t)
    if n == 'surf': return ss(T_SHALLOW - 0.2, T_SURFS, t)
    return 0.0
def lift(t):
    n = shot_of(t)[1]
    if n == 'hook': return 1.0
    if n == 'ski': return eob((t - T_RIDES + 0.05)/0.4)
    if n == 'grooves': return 1.0 - ease((t - T_GROOVES5)/0.4)
    if n == 'surf': return eob((t - T_SURFS + 0.05)/0.4)
    return 0.0
def yaw(t):
    n = shot_of(t)[1]
    if n == 'hook': return 0.22*math.sin(t*3.1) + 0.08*math.sin(t*7.3)
    if n == 'ski': return ss(T_SKI - 0.1, T_SKI + 0.4, t)*(0.28*math.sin((t - T_SKI)*5.0))
    if n == 'surf': return ss(T_SURFS, T_SURFS + 0.4, t)*(0.26*math.sin((t - T_SURFS)*5.5))
    return 0.0
def steer(t):
    n = shot_of(t)[1]
    if n == 'hook': return 0.5*math.sin(t*6.0)*ss(T_STEER - 0.3, T_STEER, t)
    return 0.0
def patch(t):
    n = shot_of(t)[1]
    if n == 'grip': return ss(T_RUBBER - 0.1, T_RUBBER + 0.3, t)*(0.8 + 0.2*math.sin(t*12))
    return 0.0
def groove_glow(t):
    n = shot_of(t)[1]
    if n == 'grooves': return ss(T_CUT, T_DEEP, t)*(1 - ss(T_GROOVES5 + 0.8, en(5), t)*0.5)
    if n == 'rivers': return 0.4
    if n == 'surf': return 0.0
    return 0.0
def bar_col(t):
    """(color, glow) of the wear bars"""
    n = shot_of(t)[1]
    Yc, Gc, Rc = (1.0, 0.80, 0.15), (0.25, 0.95, 0.45), (1.0, 0.25, 0.2)
    if n == 'secret': return Yc, 0.6*ss(T_SECRET - 0.1, T_SECRET + 0.3, t)*(0.7 + 0.3*math.sin(t*10))
    if n == 'wait':
        if t > T_MISTAKE - 0.05: return Rc, 0.85
        return Yc, 0.3 + 0.6*ss(T_BUMPS - 0.1, T_BUMPS + 0.2, t)
    if n == 'nope': return Gc, 0.9
    if n == 'replace':
        if t < T_NEW - 0.05: return Rc, 0.4 + 0.5*ss(T_THEM - 0.3, T_THEM, t)
        return Gc, 0.6*(1 - ss(T_NEW + 0.3, T_NEW + 1.0, t))
    if n == 'end': return Yc, 0.7*ss(T_BUMPS14 - 0.2, T_BUMPS14 + 0.1, t)*(0.75 + 0.25*math.sin(t*10))
    return (0.09, 0.09, 0.1), 0.0

def car_m(t): return R((0, 1, 0), yaw(t))
def CW(t, p):
    v = car_m(t) @ np.array([*p, 1.0]); return v[:3]
def rib_r(t): return RT - DG*(1 - BARH)*wear(t)
def core_r(t): return RT - DG*groove(t)
def hub_y(t): return rib_r(t) + 0.13*lift(t)
def spin(t):
    s = -dist(t)/RT
    n = shot_of(t)[1]
    if n in ('wait', 'nope', 'replace', 'end'):
        s = -dist(SH('wait')[0])/RT   # parked; pick angle so a bar faces up-front
        s = math.floor(s/(2*math.pi/NBAR))*(2*math.pi/NBAR) + math.radians(40)
    return s
def wheel_m(t, wx, wz, steer_=0.0):
    sc = 1 + newpop(t) if (wx, wz) == FR else 1.0
    return car_m(t) @ M(T(wx, hub_y(t), wz), R((0, 1, 0), steer_), R((0, 0, 1), spin(t)), S(sc))

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(48)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d

RUB = (0.085, 0.085, 0.095); RIM = (0.78, 0.80, 0.84); BODY = (0.15, 0.45, 0.85); WATER = (0.30, 0.52, 0.85)
ROAD = (0.30, 0.31, 0.33); GLASS = (0.75, 0.88, 0.98)

def zcyl(Mw, z0, z1, r_, col, **kw):
    return (Mw @ M(T(0, 0, z0), R((1, 0, 0), math.pi/2), S(r_, z1 - z0, r_)), col, kw)

def tire_items(r, t, Mw, hero):
    I = []
    rr, rc = rib_r(t), core_r(t)
    gg = groove_glow(t) if hero else 0.0
    core_col = tuple(lerp(RUB, (1.0, 0.80, 0.15), gg))
    m, c, kw = zcyl(Mw, -HW + 0.005, HW - 0.005, rc, core_col); I.append(it(r, 'cyl', m, c, spec=0.25, emis=0.6*gg))
    for (z0, z1) in RIBS:
        m, c, kw = zcyl(Mw, z0, z1, rr, RUB); I.append(it(r, 'cyl', m, c, spec=0.25))
    # tread blocks: small notches across the ribs (spin cue)
    if groove(t) > 0.5:
        for k in range(24):
            a = 2*math.pi*k/24
            for (z0, z1) in RIBS:
                I.append(it(r, 'box', Mw @ M(R((0, 0, 1), a), T(rr - 0.012, 0, (z0 + z1)/2), S(0.03, 0.018, z1 - z0 + 0.002)), (0.05, 0.05, 0.055)))
    # wear bars
    if groove(t) > 0.3:
        bc, bg = bar_col(t) if hero else ((0.09, 0.09, 0.1), 0.0)
        col = tuple(lerp(RUB, bc, min(1, bg*1.2)))
        hb = DG*BARH
        for (z0, z1) in GROOVES:
            for k in range(NBAR):
                a = 2*math.pi*k/NBAR
                I.append(it(r, 'box', Mw @ M(R((0, 0, 1), a), T(rc + hb/2, 0, (z0 + z1)/2), S(hb + 0.004, 0.07, z1 - z0 + 0.004)), col, spec=0.4, emis=0.75*bg))
    # rim on the outer face (+z side in wheel frame for right wheels)
    sgn = 1
    m, c, kw = zcyl(Mw, HW - 0.01, HW + 0.012, 0.32, RIM); I.append(it(r, 'cyl', m, c, spec=0.9, shin=80))
    m, c, kw = zcyl(Mw, HW + 0.012, HW + 0.03, 0.08, (0.55, 0.56, 0.6)); I.append(it(r, 'cyl', m, c, spec=0.9))
    for k in range(5):
        a = 2*math.pi*k/5
        I.append(it(r, 'box', Mw @ M(R((0, 0, 1), a), T(0.17, 0, HW + 0.02), S(0.26, 0.06, 0.02)), (0.6, 0.62, 0.66), spec=0.9))
    return I

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)] if 'ell' in r.cache else []
    I.append(it(r, 'sph', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True))
    wv = water(t)
    road = tuple(lerp(ROAD, (0.20, 0.22, 0.25), wv))
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(400, 1.0, 400)), road, mat=5, spec=0.15 + 0.8*wv, shin=90))
    d = dist(t)
    # scrolling lane dashes + road marks
    for kk in range(-6, 14):
        xs = kk*6.0 - (d % 6.0) - 20
        I.append(it(r, 'box', M(T(xs, 0.004, 2.4), S(2.6, 0.01, 0.16)), (0.95, 0.95, 0.9), spec=0.3))
        I.append(it(r, 'box', M(T(xs, 0.004, -2.4), S(2.6, 0.01, 0.16)), (0.95, 0.95, 0.9), spec=0.3))
    for kk in range(40):
        xs = (kk*1.37 - d) % 24 - 10
        zs = -3 + (kk*2.71 % 6.5)
        I.append(it(r, 'box', M(T(xs, 0.003, zs), R((0, 1, 0), kk*0.7), S(0.35, 0.006, 0.12)), (0.2, 0.2, 0.22)))
    # water sheet
    if wv > 0.01:
        I.append(it(r, 'box', M(T(0, 0.015*wv, 0), S(200, 0.03*wv, 8)), WATER, alpha=0.26*wv, spec=1.2, shin=120, fres=0.4, order=1, noshadow=True))
    # car
    Mc = car_m(t); ly = 0.13*lift(t) + (rib_r(t) - RT)
    def bx(x0, x1, y0, y1, z0, z1, col, **kw):
        return it(r, 'box', Mc @ M(T((x0+x1)/2, (y0+y1)/2 + ly, (z0+z1)/2), S(x1-x0, y1-y0, z1-z0)), col, **kw)
    I.append(bx(-2.4, 2.4, 0.42, 0.95, -0.85, 0.85, BODY, spec=0.7, shin=70))
    I.append(bx(-2.4, 2.4, 0.95, 1.12, -0.85, 0.85, BODY, spec=0.7, shin=70))
    I.append(bx(-1.3, 0.9, 1.12, 1.72, -0.78, 0.78, BODY, spec=0.7, shin=70))
    I.append(bx(-1.25, 0.85, 1.16, 1.68, -0.80, 0.80, GLASS, alpha=0.55, spec=1.0, order=2))
    for wx in (-WX, WX):   # fenders over the wheels
        I.append(bx(wx - 0.62, wx + 0.62, 1.04, 1.12, 0.6, 1.38, BODY, spec=0.7))
        I.append(bx(wx - 0.62, wx + 0.62, 1.04, 1.12, -1.38, -0.6, BODY, spec=0.7))
    for zl in (-0.55, 0.55):
        I.append(bx(2.38, 2.43, 0.75, 0.9, zl - 0.22, zl + 0.22, (1, 1, 0.85), emis=0.8))
        I.append(bx(-2.43, -2.38, 0.75, 0.9, zl - 0.22, zl + 0.22, (0.9, 0.1, 0.1), emis=0.6))
    # wheels
    for wx in (-WX, WX):
        for wz in (-WZ, WZ):
            sr = steer(t) if wx > 0 else 0.0
            Mw = wheel_m(t, wx, wz, sr)
            if wz < 0: Mw = Mw @ R((0, 1, 0), math.pi)
            I += tire_items(r, t, Mw, (wx, wz) == FR)
    # contact patch glow
    pg = patch(t)
    if pg > 0.01:
        I.append(it(r, 'box', M(T(WX, 0.006, WZ), S(0.34, 0.012, 0.72)), (0.25, 1.0, 0.45), emis=0.9*pg, alpha=0.9*pg, order=3, noshadow=True))
    # water wedge + water under lifted tires
    wd = wedge(t); lf = lift(t)
    for wx in (-WX, WX):
        for wz in (-WZ, WZ):
            if wd > 0.01:
                p = CW(t, (wx + 0.42, 0.0, wz))
                I.append(it(r, 'box', M(T(*p), R((0, 1, 0), yaw(t)), R((0, 0, 1), 0.5), S(0.42*wd, 0.22*wd, 0.82)), WATER, alpha=0.6, spec=1.3, shin=120, fres=0.5, order=2, noshadow=True))
            if lf > 0.02:
                p = CW(t, (wx, 0.0, wz))
                h = 0.13*lf + 0.035
                I.append(it(r, 'box', M(T(p[0], h/2, p[2]), R((0, 1, 0), yaw(t)), S(0.7, h, 0.74)), WATER, alpha=0.7, spec=1.3, shin=120, fres=0.5, order=2, noshadow=True))
    return I

def glows(t): return []
RNG = np.random.default_rng(7)
PS = RNG.random((6000, 7))
def particles(t):
    k, n, a, b = shot_of(t); out = []
    rn = rain(t)
    if rn > 0.01:
        cnt = int(1400*rn)
        sd = PS[:cnt]
        x = (sd[:, 0]*16 - (dist(t)*0.6 % 16)) % 16 - 7
        y = 5.0 - ((t*11 + sd[:, 1]*5.0) % 5.0)
        z = sd[:, 2]*8 - 3
        eye = camera(t)[0]
        far = (x - eye[0])**2 + (y - eye[1])**2 + (z - eye[2])**2 > 2.5**2
        x, y, z = x[far], y[far], z[far]; cnt = len(x)
        for j in range(3):
            arr = np.stack([x + j*0.04, y + j*0.06, z, np.full(cnt, 0.009), np.full(cnt, 0.80), np.full(cnt, 0.88), np.full(cnt, 1.0)], 1)
            out.append(arr)
    wv = water(t); lf = lift(t); v = vel(t)
    # spray from tires on wet road
    if wv > 0.3 and v > 1:
        strong = 0.35 + 0.65*max(lf, wedge(t))
        for (wx, wz) in [(WX, WZ), (-WX, WZ), (WX, -WZ), (-WX, -WZ)]:
            base = CW(t, (wx - 0.3, 0.05, wz))
            cnt = int(220*strong)
            sd = PS[1500:1500 + cnt]
            life = (t*1.7 + sd[:, 0]) % 1.0*0.7
            vx = -3.0 - 4*sd[:, 1]; vy = 1.0 + 3.0*sd[:, 2]*strong; vz = (sd[:, 3] - 0.5)*2.5 + np.sign(wz)*1.2*strong
            px = base[0] + vx*life; py = base[1] + vy*life - 4.9*life*life; pz = base[2] + vz*life
            m = py > 0.0
            arr = np.stack([px, py, pz, 0.025*(1 - life), np.full(cnt, 0.85), np.full(cnt, 0.93), np.full(cnt, 1.0)], 1)[m]
            out.append(arr)
    # rivers through the grooves (hero tire)
    if n in ('rivers', 'notclose', 'wear') or (n == 'grooves' and t > T_GROOVES5):
        for (z0, z1) in GROOVES:
            gz = (z0 + z1)/2
            cnt = 260
            sd = PS[3000:3000 + cnt]
            life = (t*2.2 + sd[:, 0]) % 1.0*0.55
            px = WX - 0.25 - (5.0 + 2*sd[:, 1])*life; py = 0.03 + (1.4 + 1.6*sd[:, 2])*life - 4.9*life*life
            pz = WZ + gz + (sd[:, 3] - 0.5)*0.05 + (sd[:, 4] - 0.5)*0.8*life
            m = py > 0
            arr = np.stack([px, py, pz, 0.028*(1 - 0.6*life/0.55), np.full(cnt, 0.55), np.full(cnt, 0.80), np.full(cnt, 1.0)], 1)[m]
            out.append(arr)
    # rubber dust while wearing down
    if n == 'wear' and t > T_WEARS - 0.1:
        cnt = 300; sd = PS[4000:4000 + cnt]
        life = (t*1.5 + sd[:, 0]) % 1.0*0.6
        px = WX - 0.1 - (3 + 3*sd[:, 1])*life; py = 0.05 + (2 + 2*sd[:, 2])*life - 4.9*life*life; pz = WZ + (sd[:, 3] - 0.5)*0.7
        m = py > 0
        out.append(np.stack([px, py, pz, np.full(cnt, 0.03), np.full(cnt, 0.2), np.full(cnt, 0.2), np.full(cnt, 0.22)], 1)[m])
    # sparkles for the new tire
    if n == 'replace' and t > T_NEW - 0.05:
        u = t - T_NEW + 0.05
        c0 = np.array([WX, RT, WZ + 0.4])
        cnt = 240; sd = PS[5000:5000 + cnt]
        life = u*(0.6 + 0.6*sd[:, 0])
        vv = np.stack([(sd[:, 1] - 0.5)*4, 1 + 2.5*sd[:, 2], 0.5 + 1.5*sd[:, 3]], 1)
        p = c0 + vv*life[:, None] + np.stack([np.zeros(cnt), -3*life*life, np.zeros(cnt)], 1)
        cols = np.array([(0.3, 1.0, 0.5), (1.0, 0.85, 0.2), (0.4, 0.7, 1.0)])[(sd[:, 4]*3).astype(int)]
        m = life < 1.4
        out.append(np.hstack([p, np.full((cnt, 1), 0.035), cols])[m])
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'hook':
        g_ = ease((t - T_STEER)/0.3)
        p0 = CW(t, (2.6, 0.9, 0)); A.append((p0, p0 + np.array([1.6*g_, 0, 0]), (255, 80, 70), g_))
    if n == 'rivers':
        g_ = ease((t - T_ESCAPES + 0.1)/0.3)
        for (z0, z1) in GROOVES[::2]:
            p0 = np.array([WX - 0.35, 0.12, WZ + (z0 + z1)/2]); A.append((p0, p0 + np.array([-1.3*g_, 0.15*g_, 0]), (90, 170, 255), g_))
    return A

def bar_world(t, groove_i=1):
    """world position of the wear bar on the hero tire that is most visible (top-front)"""
    Mw = wheel_m(t, *FR)
    z0, z1 = GROOVES[groove_i]
    best = None
    for k in range(NBAR):
        a = 2*math.pi*k/NBAR
        p = (Mw @ M(R((0, 0, 1), a)) @ np.array([core_r(t) + DG*BARH, 0, (z0 + z1)/2, 1.0]))[:3]
        score = p[0]*0.6 + p[1]
        if best is None or score > best[0]: best = (score, p)
    return best[1]

def anchors(t):
    hy = hub_y(t)
    return dict(tread=CW(t, (WX + rib_r(t)*0.75, hy + rib_r(t)*0.6, WZ + 0.2)),
                front=CW(t, (WX + rib_r(t), hy, WZ + 0.1)),
                patch=np.array([WX, 0.0, WZ + 0.3]),
                gap=CW(t, (WX, 0.06, WZ + 0.36)),
                wedge=CW(t, (WX + 0.55, 0.1, WZ + 0.3)),
                groove=CW(t, (WX + core_r(t)*0.8, hy + core_r(t)*0.55, WZ + (GROOVES[2][0] + GROOVES[2][1])/2)),
                rivers=np.array([WX - 1.0, 0.25, WZ + 0.2]),
                bar=bar_world(t),
                wheel=CW(t, (WX, hy, WZ + HW + 0.03)),
                car=CW(t, (0.0, 1.8, 0.0)))

IMPACTS = sorted([(0.25, 0.9), (T_STEER, 0.6), (T_SMOOTH, 0.6), (T_CRAZY, 0.8), (T_RUBBER, 0.7), (T_GRIP2, 0.6), (T_RAINS, 0.8),
                  (T_NOWHERE, 0.6), (T_RIDES, 0.9), (T_SKI, 0.9), (T_CUT, 0.8), (T_GROOVES5, 1.0), (T_RIVERS, 0.6), (T_NOT, 1.0),
                  (T_WEARS, 0.6), (T_SURFS, 0.9), (T_SECRET, 0.7), (T_WAIT, 0.7), (T_BUMPS, 0.8), (T_MISTAKE, 0.6), (T_NOPE, 0.9),
                  (T_WEARBARS, 0.8), (T_THEM, 0.7), (T_NEW, 0.9), (T_BUMPS14, 0.6)])
GLITCH = [T_NOT, T_WAIT]

C = {
 'hook': [((7.0, 3.4, 10.5), (-0.3, 0.6, 0.0), 44), ((6.2, 2.8, 9.2), (0.0, 0.55, 0.2), 42)],
 'smooth': [((3.6, 1.1, 5.2), (1.5, 0.42, 1.0), 34), ((3.3, 0.9, 4.6), (1.5, 0.4, 1.0), 32)],
 'grip': [((5.4, 0.5, 3.6), (1.5, 0.2, 1.0), 30), ((5.0, 0.4, 3.3), (1.5, 0.18, 1.0), 28)],
 'rain': [((6.0, 1.8, 5.8), (1.3, 0.4, 0.9), 40), ((5.4, 1.4, 5.2), (1.5, 0.35, 0.9), 38)],
 'ski': [((2.3, 0.35, 6.4), (1.5, 0.35, 1.0), 30), ((2.6, 0.45, 6.2), (1.3, 0.4, 1.0), 32)],
 'grooves': [((5.6, 1.5, 2.4), (1.5, 0.42, 1.05), 30), ((5.1, 1.35, 2.2), (1.5, 0.42, 1.05), 28)],
 'rivers': [((-2.6, 1.4, 4.8), (0.8, 0.25, 1.0), 40), ((-2.2, 1.2, 4.4), (0.9, 0.25, 1.0), 38)],
 'notclose': [((5.3, 1.5, 2.8), (1.5, 0.42, 1.05), 30), ((4.9, 1.35, 2.6), (1.5, 0.42, 1.05), 28)],
 'wear': [((4.9, 1.5, 2.2), (1.5, 0.42, 1.05), 28), ((4.5, 1.3, 2.0), (1.5, 0.4, 1.05), 26)],
 'surf': [((6.8, 2.6, 7.4), (0.3, 0.5, 0.3), 42), ((5.8, 2.0, 6.4), (0.5, 0.45, 0.4), 40)],
 'secret': [((0, 0, 0), (1.5, 0.45, 1.0), 32), ((0, 0, 0), (1.5, 0.45, 1.0), 32)],
 'wait': [((4.0, 1.9, 2.0), (1.65, 0.62, 1.05), 26), ((3.7, 1.75, 1.9), (1.65, 0.62, 1.05), 24)],
 'nope': [((3.9, 1.85, 2.4), (1.65, 0.6, 1.05), 26), ((3.7, 1.75, 2.2), (1.65, 0.6, 1.05), 24)],
 'replace': [((4.1, 1.8, 2.6), (1.6, 0.55, 1.05), 28), ((3.9, 1.7, 2.5), (1.6, 0.55, 1.05), 28)],
 'end': [((4.1, 1.8, 2.6), (1.6, 0.55, 1.05), 28), ((6.8, 2.8, 8.4), (0.3, 0.6, 0.3), 42)],
}
SHADOW = {n: ((0.5, 0, 0.3), 6) for n in NAMES}
for n in ('smooth', 'grip', 'grooves', 'notclose', 'wear', 'wait', 'nope', 'replace', 'secret', 'ski'):
    SHADOW[n] = ((1.5, 0.3, 1.0), 3)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    if n == 'end': u = ease((t - T_CHECK)/max(0.5, (b - T_CHECK - 0.4)))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n == 'secret':   # orbit around the hero tire
        ang = 1.25 - 1.0*u
        e = np.array([1.5 + 4.0*math.sin(ang), 1.0 + 0.6*u, 1.0 + 4.0*math.cos(ang)])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
