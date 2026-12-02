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
SENT_NAMES = ['hook', 'toy', 'onerope', 'several', 'notclose', 'speeds', 'wheel', 'wait', 'fling', 'lock', 'wedges', 'stops', 'end']
EXTRA = [('several2', wt(3, 'each') - 0.06), ('wheel2', wt(6, 'its') - 0.06), ('lock2', wt(9, 'its') - 0.06),
         ('stops2', wt(11, 'the') - 0.06), ('hook2', wt(0, 'just') - 0.04)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_CABLE = wt(0, 'cable'); T_SNAPPED = wt(0, 'snapped')
T_SAVES = wt(1, 'saves'); T_TOY = wt(1, 'toy')
T_ONE = wt(2, 'one'); T_ROPE2 = wt(2, 'rope'); T_SNAP2 = T_ROPE2 + 0.3
T_SEVERAL = wt(3, 'several'); T_EACH = wt(3, 'each'); T_ALONE = wt(3, 'alone')
T_NOT = wt(4, 'not')
T_SPEEDS = wt(5, 'speeds'); T_DOWN = wt(5, 'downward')
T_ADDED = wt(6, 'added'); T_WHEEL = wt(6, 'wheel'); T_OWN = wt(6, 'own')
T_WAIT = wt(7, 'wait'); T_SPIN = wt(7, 'spinning'); T_STOPS7 = wt(7, 'stops')
T_YEP = wt(8, 'yep'); T_FAST = wt(8, 'fast'); T_WEIGHTS = wt(8, 'weights'); T_FLING = wt(8, 'fling'); T_OUT = wt(8, 'outward')
T_LOCK = wt(9, 'lock'); T_JERKS = wt(9, 'jerks')
T_YANKS = wt(10, 'yanks'); T_WEDGES = wt(10, 'wedges'); T_RAILS = wt(10, 'rails')
T_GRAVITY = wt(11, 'gravity'); T_AMUSED = wt(11, 'amused'); T_CAR = wt(11, 'car'); T_STOPS = wt(11, 'stops')
T_FINE = wt(12, 'fine'); T_IF = wt(12, 'if')
T_BALL = T_ADDED          # audio.py: breakdown drops into the reveal
WILD_I = 6

# ---------------- layout ----------------
HS = 42.0                       # shaft height
CW, CHh, CD = 3.0, 3.0, 2.6     # car size
RAILX = 1.75
DRUM = np.array([0.0, 41.2, 0.9]); DRUM_R = 0.9
GOV = np.array([2.55, 40.6, 0.9]); GOV_R = 0.5
GOV_LX = GOV[0] - GOV_R; GOV_RX = GOV[0] + GOV_R
TENS_Y = 1.0
MULTI = [-0.5, -0.3, -0.1, 0.1, 0.3, 0.5]

Y0 = dict(hook=24.0, hook2=None, toy=30.0, onerope=22.0, several=22.0, several2=None, notclose=22.0, speeds=28.0,
          wheel=24.0, wheel2=None, wait=26.0, fling=26.0, lock=26.0, lock2=None, wedges=20.0, stops=18.0, stops2=None, end=24.0)
def base_shot(n):
    """continuation shots share the car motion of their parent shot"""
    return {'hook2': 'hook', 'several2': 'several', 'wheel2': 'wheel', 'lock2': 'lock', 'stops2': 'stops'}.get(n, n)
def shot_start(n):
    return SHOT_T[NAMES.index(n)]

def vel(t, n):
    a = shot_start(n)
    u = t - a
    if n == 'hook': return -(4.0 + 5.0*u)
    if n == 'onerope': return -12.0*max(0.0, t - T_SNAP2)
    if n == 'speeds': return -(3.0 + 7.0*u)
    if n == 'wheel': return -3.0
    if n == 'wait': return -6.0
    if n == 'fling': return -(6.0 + 2.0*u)
    if n == 'lock': return -8.0
    if n == 'wedges': return -8.0 + 3.5*ss(T_WEDGES + 0.1, en(10) + 0.1, t)
    if n == 'stops': return -4.5*(1 - ss(st(11) - 0.1, T_CAR + 0.1, t))
    return 0.0
def yoff(t, n):
    if n == 'notclose': return -0.45*ss(T_NOT, T_NOT + 0.12, t) - 0.25*ss(T_NOT + 0.35, T_NOT + 0.45, t)
    if n == 'several': return -0.08*math.sin(max(0.0, t - T_ALONE)*14)*math.exp(-max(0.0, t - T_ALONE)*5)*(t > T_ALONE)
    if n == 'stops': return 0.06*math.sin(max(0.0, t - T_CAR)*16)*math.exp(-max(0.0, t - T_CAR)*6)*(t > T_CAR)
    return 0.0
def car_y(t):
    k, n, a, b = shot_of(t); bn = base_shot(n); a0 = shot_start(bn)
    if t <= a0: return Y0[bn]
    xs = np.linspace(a0, t, 48); vs = [vel(x, bn) for x in xs]
    return Y0[bn] + float(np.trapezoid(vs, xs)) + yoff(t, bn)
def car_speed(t):
    k, n, a, b = shot_of(t); return vel(t, base_shot(n))

def gov_travel(t):
    """distance the governor rope has moved (follows the car until the governor locks)"""
    k, n, a, b = shot_of(t); bn = base_shot(n)
    y = car_y(t) - Y0[bn]
    if n == 'lock' and t > T_LOCK: y = car_y(T_LOCK) - Y0[bn]
    if n in ('lock2', 'wedges', 'stops', 'stops2'): y = 0.0
    if n in ('toy',): y = -2.0*(t - a)
    return y
def gov_phi(t): return gov_travel(t)/GOV_R
def fling(t):
    k, n, a, b = shot_of(t)
    if n == 'wait': return 0.3
    if n == 'fling': return 0.3 + 0.7*ss(T_FAST - 0.1, T_OUT + 0.2, t)
    if n == 'lock': return 1.0
    return 0.12
def lever(t):
    k, n, a, b = shot_of(t)
    if n == 'lock2': return 0.65*ss(T_JERKS - 0.25, T_JERKS + 0.12, t)
    if n in ('wedges', 'stops', 'stops2'): return 0.65
    return 0.0
def wedge_u(t):
    k, n, a, b = shot_of(t)
    if n == 'lock2': return 0.15*ss(T_JERKS - 0.1, T_JERKS + 0.2, t)
    if n == 'wedges': return 0.15 + 0.85*ss(T_WEDGES - 0.1, T_RAILS, t)
    if n in ('stops', 'stops2'): return 1.0
    return 0.0
def show_gov(t): return shot_of(t)[1] != 'onerope'
def build_rope(t):
    """visible fraction of the governor rope (it builds in during 'wheel')"""
    k, n, a, b = shot_of(t)
    if n == 'wheel': return ss(T_ADDED - 0.1, T_OWN + 0.2, t)
    return 1.0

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

GRASS = (0.45, 0.6, 0.42); CONC = (0.78, 0.77, 0.74); STEEL = (0.72, 0.74, 0.78); DARK = (0.22, 0.23, 0.26)
CARC = (0.86, 0.87, 0.9); DOOR = (0.66, 0.69, 0.74); ROPE = (0.32, 0.33, 0.36); RED = (0.88, 0.22, 0.18)
YEL = (1.0, 0.78, 0.15); GOVC = (0.2, 0.55, 0.95); RAILC = (0.5, 0.52, 0.56)

def whip_pts(base, L, down, t, amp, seed, n=14):
    """rope piece hanging from base (down=True) or standing up from base (down=False), whipping"""
    pts = []
    for i in range(n + 1):
        s = i/n
        y = base[1] - s*L if down else base[1] + s*L*(0.85 + 0.15*math.sin(t*9 + seed))
        w = amp*s**1.6
        x = base[0] + w*math.sin(t*13 + s*5 + seed)
        z = base[2] + w*0.7*math.cos(t*11 + s*4 + seed)
        pts.append((x, y, z))
    return pts

def hoist_ropes(t):
    """list of (x, kind, alpha, rad); kind: 'ok' | 'snapped'"""
    k, n, a, b = shot_of(t)
    if n in ('hook', 'hook2'): return [(0.0, 'snapped', 1.0, 0.09)]
    if n == 'onerope': return [(0.0, 'ok' if t < T_SNAP2 else 'snapped', 1.0, 0.09)]
    if n in ('several', 'several2'):
        out = []
        for i, x in enumerate(MULTI):
            if i == 2: out.append((x, 'ok', 1.0, 0.05)); continue
            order = [2, 0, 5, 3, 1, 4].index(i)
            ap = ss(T_SEVERAL - 0.15 + order*0.08, T_SEVERAL + order*0.08, t)
            if n == 'several2': ap = 1.0 - ss(T_ALONE - 0.1, T_ALONE + 0.25, t)
            if ap > 0.02: out.append((x, 'ok', ap, 0.05))
        return out
    if n == 'end': return [(x, 'snapped' if (i == 0 and t > T_IF) else 'ok', 1.0, 0.05) for i, x in enumerate(MULTI)]
    return [(x, 'ok', 1.0, 0.05) for x in MULTI]

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    cy = car_y(t); top = cy + CHh
    I = [it(r, 'sph', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(400, 1.0, 400)), GRASS, spec=0.05))
    # shaft: back wall, side posts, floor beams (show the speed)
    I.append(it(r, 'box', M(T(0.55, HS/2, -1.75), S(6.0, HS + 1, 0.3)), CONC, spec=0.08))
    for x in (-2.35, 3.45):
        for z in (-1.6, 1.6):
            I.append(it(r, 'box', M(T(x, HS/2, z), S(0.25, HS + 1, 0.25)), (0.6, 0.6, 0.62), spec=0.2))
    for fy in np.arange(1.5, HS, 3.5):
        I.append(it(r, 'box', M(T(0.55, fy, -1.55), S(6.0, 0.22, 0.12)), (0.45, 0.46, 0.5), spec=0.2))
        I.append(it(r, 'box', M(T(-2.35, fy, 0), S(0.18, 0.18, 3.2)), (0.45, 0.46, 0.5), spec=0.2))
        I.append(it(r, 'box', M(T(3.45, fy, 0), S(0.18, 0.18, 3.2)), (0.45, 0.46, 0.5), spec=0.2))
        I.append(it(r, 'box', M(T(0.55, fy + 0.6, -1.58), S(0.5, 0.25, 0.05)), (1.0, 0.8, 0.3), emis=0.4))  # floor number plate
    # guide rails (T-rail blades)
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(sx*RAILX, HS/2, 0), S(0.36, HS, 0.12)), RAILC, spec=0.8, shin=80))
        I.append(it(r, 'box', M(T(sx*(RAILX + 0.2), HS/2, 0), S(0.06, HS, 0.4)), RAILC, spec=0.8, shin=80))
    # pit buffers + roof machine
    for sx in (-0.8, 0.8):
        I.append(it(r, 'cyl', M(T(sx, 0, 0), S(0.25, 0.9, 0.25)), (0.9, 0.75, 0.1), spec=0.4))
    I.append(it(r, 'box', M(T(0.55, HS + 0.6, 0), S(6.2, 0.3, 3.6)), (0.5, 0.5, 0.52)))
    I.append(it(r, 'cyl', M(T(-0.8, DRUM[1], DRUM[2]), R((0, 0, 1), -math.pi/2), S(DRUM_R, 1.6, DRUM_R)), DARK, spec=0.6))
    I.append(it(r, 'box', M(T(-1.6, DRUM[1], DRUM[2]), S(0.8, 1.4, 1.2)), (0.25, 0.4, 0.3), spec=0.3))
    # ---- car ----
    I.append(it(r, 'box', M(T(0, cy + CHh/2, 0), S(CW, CHh, CD)), CARC, spec=0.4))
    I.append(it(r, 'box', M(T(-0.38, cy + 1.35, CD/2 + 0.02), S(0.74, 2.5, 0.04)), DOOR, spec=0.7))
    I.append(it(r, 'box', M(T(0.38, cy + 1.35, CD/2 + 0.02), S(0.74, 2.5, 0.04)), DOOR, spec=0.7))
    I.append(it(r, 'box', M(T(0, cy + 2.75, CD/2 + 0.03), S(0.6, 0.18, 0.04)), (0.1, 0.1, 0.12), emis=0.0))
    I.append(it(r, 'box', M(T(0, top + 0.1, 0), S(CW + 0.1, 0.2, 0.5)), RED, spec=0.3))          # crosshead
    I.append(it(r, 'box', M(T(0, cy - 0.1, 0), S(CW + 0.1, 0.2, 0.5)), RED, spec=0.3))           # plank
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(sx*1.56, cy + CHh/2, 0), S(0.12, CHh + 0.4, 0.5)), RED, spec=0.3))  # stiles
    # hitch + hoist ropes
    I.append(it(r, 'box', M(T(0, top + 0.3, 0), S(1.3, 0.2, 0.3)), DARK))
    for (x, kind, al, rad) in hoist_ropes(t):
        kw = dict(spec=0.6) if al >= 0.999 else dict(spec=0.6, alpha=al, order=2)
        p_car = np.array([x, top + 0.35, 0.0]); p_top = np.array([x, DRUM[1], 0.0])
        if kind == 'ok':
            rod(r, I, p_car, p_top, rad, ROPE, **kw)
        else:
            if n == 'onerope': ts = T_SNAP2; brk = Y0['onerope'] + CHh + 6.0
            elif n == 'end': ts = T_IF; brk = Y0['end'] + CHh + 5.0
            else: ts = -0.6; brk = 33.0
            age = t - ts
            # upper piece springs up and whips
            up_len = max(1.5, (DRUM[1] - brk) - 6.0*(1 - math.exp(-age*3)))
            chain(r, I, whip_pts(p_top, up_len, True, t, 0.6 + 0.6*math.exp(-age*1.5), 1.0), rad, ROPE, spec=0.6)
            # lower piece flops on the car
            lo_len = (brk - (Y0[base_shot(n)] + CHh)) if n != 'hook' and n != 'hook2' else 4.0
            chain(r, I, whip_pts(p_car, max(1.0, lo_len*0.8), False, t, 1.1, 2.0), rad, ROPE, spec=0.6)
    # ---- safety gear (both rails, under the car) ----
    if n != 'onerope':
        wu = wedge_u(t)
        for sx in (-1, 1):
            hx = sx*RAILX
            I.append(it(r, 'box', M(T(hx, cy - 0.45, -0.4), S(0.7, 0.8, 0.08)), DARK, spec=0.4))
            I.append(it(r, 'box', M(T(hx, cy - 0.1, -0.1), S(0.7, 0.12, 0.6)), DARK, spec=0.4))
            for sz in (-1, 1):
                zw = sz*(0.24 - 0.12*wu); yw = cy - 0.6 + 0.3*wu
                I.append(it(r, 'box', M(T(hx, yw, zw), S(0.34, 0.5, 0.12)), YEL, spec=0.6, emis=0.25*wu))
        # linkage rod from lever down to the right safety
        lv = lever(t)
        rod(r, I, (1.62, top + 0.15 + 0.25*lv, 0.75), (1.62, cy - 0.5 + 0.25*lv, 0.75), 0.04, YEL)
        rod(r, I, (1.62, cy - 0.5 + 0.25*lv, 0.75), (RAILX, cy - 0.5 + 0.25*lv, 0.35), 0.04, YEL)
        # lever on car top: pivot -> governor rope
        piv = np.array([1.62, top + 0.15, 0.9])
        tip = piv + np.array([math.cos(lv)*(GOV_LX - piv[0]), math.sin(lv)*(GOV_LX - piv[0]), 0])
        rod(r, I, piv, tip, 0.06, GOVC, spec=0.5)
        I.append(it(r, 'sph', M(T(*tip), S(0.1)), GOVC, spec=0.6))
    # ---- governor ----
    if show_gov(t):
        phi = gov_phi(t); fl = fling(t)
        # bracket + ratchet ring
        I.append(it(r, 'box', M(T(GOV[0], GOV[1] + 0.9, GOV[2] - 0.2), S(1.6, 0.2, 0.6)), DARK))
        I.append(it(r, 'box', M(T(GOV[0], GOV[1] + 0.35, GOV[2] - 0.3), S(0.2, 1.1, 0.2)), DARK))
        for j in range(12):
            an = j*math.pi/6
            p = GOV + np.array([0.72*math.cos(an), 0.72*math.sin(an), 0.14])
            I.append(it(r, 'box', M(T(*p), R((0, 0, 1), an), S(0.16, 0.08, 0.1)), (0.35, 0.36, 0.4), spec=0.5))
        I.append(it(r, 'cyl', M(T(*GOV), R((1, 0, 0), math.pi/2), T(0, -0.08, 0), S(GOV_R, 0.16, GOV_R)), GOVC, spec=0.6,
                    emis=0.3 if n == 'toy' else 0.0))
        for sp in (0, math.pi/2):
            I.append(it(r, 'box', M(T(GOV[0], GOV[1], GOV[2] + 0.1), R((0, 0, 1), phi + sp), S(0.9, 0.07, 0.04)), (0.9, 0.92, 0.95)))
        for j in (0, 1):
            an = phi + j*math.pi
            piv = GOV + np.array([0.16*math.cos(an), 0.16*math.sin(an), 0.14])
            out = an + math.pi/2 - fl*1.15
            wp = piv + np.array([0.34*math.cos(out), 0.34*math.sin(out), 0])
            rod(r, I, piv, wp, 0.035, (0.9, 0.9, 0.92))
            I.append(it(r, 'sph', M(T(*wp), S(0.1)), RED, spec=0.7, emis=0.15))
        I.append(it(r, 'cyl', M(T(*GOV), R((1, 0, 0), math.pi/2), T(0, 0.08, 0), S(0.07, 0.12, 0.07)), DARK))
        # governor rope loop + tension sheave
        br = build_rope(t)
        ylo = GOV[1] - br*(GOV[1] - TENS_Y)
        rod(r, I, (GOV_LX, GOV[1], GOV[2]), (GOV_LX, ylo, GOV[2]), 0.035, GOVC, spec=0.5)
        rod(r, I, (GOV_RX, GOV[1], GOV[2]), (GOV_RX, ylo, GOV[2]), 0.035, GOVC, spec=0.5)
        I.append(it(r, 'cyl', M(T(GOV[0], TENS_Y, GOV[2]), R((1, 0, 0), math.pi/2), T(0, -0.07, 0), S(GOV_R, 0.14, GOV_R)), DARK))
        I.append(it(r, 'box', M(T(GOV[0], TENS_Y - 0.4, GOV[2]), S(0.4, 0.5, 0.4)), (0.4, 0.4, 0.42)))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((9000, 7))
DUST = np.stack([-2.1 + PS[:900, 0]*5.3, PS[:900, 1]*HS, -1.4 + PS[:900, 2]*3.0], 1)

def sparks(t, src, rate, n0, cnt, vel_up, col=(1.0, 0.7, 0.2), size=0.05):
    sd = PS[n0:n0 + cnt]; life = 0.35 + 0.3*sd[:, 0]
    age = ((t*rate/cnt + sd[:, 1]) % 1.0)*life
    v = np.stack([(sd[:, 2] - 0.5)*5, vel_up + sd[:, 3]*3, (sd[:, 4] - 0.5)*5 + 1.0], 1)
    p = np.asarray(src) + v*age[:, None] + np.stack([np.zeros(cnt), -6*age*age, np.zeros(cnt)], 1)
    fade = 1 - age/life
    c = np.tile(col, (cnt, 1))*(0.7 + 0.3*fade[:, None])
    return np.hstack([p, (size*fade + 0.01)[:, None], c])

def particles(t):
    k, n, a, b = shot_of(t); out = []
    cy = car_y(t)
    # dust motes in the shaft (they streak past when the car falls)
    d = DUST
    out.append(np.hstack([d, np.full((len(d), 1), 0.03), np.tile([0.95, 0.95, 0.9], (len(d), 1))]))
    # governor rope markers (show the rope moving / stopping)
    if show_gov(t):
        s = gov_travel(t); br = build_rope(t)
        span = GOV[1] - TENS_Y; ys = (np.arange(0, span, 0.9) + s) % span + TENS_Y
        ys2 = (np.arange(0, span, 0.9) - s) % span + TENS_Y
        ylo = GOV[1] - br*span
        ys = ys[ys > ylo]; ys2 = ys2[ys2 > ylo]
        out.append(np.stack([np.full(len(ys), GOV_LX), ys, np.full(len(ys), GOV[2]), np.full(len(ys), 0.06),
                             np.full(len(ys), 1.0), np.full(len(ys), 0.95), np.full(len(ys), 0.95)], 1))
        out.append(np.stack([np.full(len(ys2), GOV_RX), ys2, np.full(len(ys2), GOV[2]), np.full(len(ys2), 0.06),
                             np.full(len(ys2), 1.0), np.full(len(ys2), 0.95), np.full(len(ys2), 0.95)], 1))
    # snap sparks
    if n in ('hook', 'hook2'):
        out.append(sparks(t, (0.0, 33.0, 0.0), 260, 1000, 200, 2.0))
        out.append(sparks(t, (0.0, cy + CHh + 3.0, 0.3), 160, 1300, 120, 4.0, col=(1.0, 0.85, 0.4)))
    if n == 'onerope' and t > T_SNAP2:
        u = t - T_SNAP2
        sp = sparks(t, (0.0, Y0['onerope'] + CHh + 6.0, 0.0), 300, 1500, 200, 2.0)
        sp[:, 3] *= max(0.0, 1 - u/0.8)
        out.append(sp)
    if n == 'end' and t > T_IF:
        out.append(sparks(t, (0.0, Y0['end'] + CHh + 5.0, 0.0), 300, 1700, 160, 2.0))
    # governor latch sparks
    if n == 'lock' and t > T_LOCK:
        u = t - T_LOCK
        sp = sparks(t, GOV + np.array([0.0, 0.7, 0.2]), 400, 2000, 150, 1.0)
        sp[:, 3] *= max(0.0, 1 - u/0.7); out.append(sp)
    # wedges grinding on the rails
    if n in ('wedges', 'stops', 'stops2') or (n == 'lock2' and t > T_JERKS):
        if n == 'wedges': gpow = 0.25 + 0.75*ss(T_WEDGES, T_RAILS, t)
        elif n == 'lock2': gpow = 0.25
        else: gpow = max(0.0, -car_speed(t)/4.5)
        if gpow > 0.02:
            for i, sx in enumerate((-1, 1)):
                sp = sparks(t, (sx*RAILX, cy - 0.7, 0.3), 300, 2400 + i*260, 140, 3.0 + 6*gpow, size=0.022)
                sp[:, 3] *= gpow
                out.append(sp)
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')

def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    cy = car_y(t)
    if n in ('speeds',):
        g_ = ease((t - T_SPEEDS + 0.1)/0.3)
        p0 = np.array([-2.0, cy + 2.6, 1.4]); A.append((p0, p0 + np.array([0, -2.6*g_, 0]), (255, 90, 70), g_))
    if n == 'lock2':
        g_ = ss(T_JERKS - 0.25, T_JERKS + 0.1, t)
        p0 = np.array([GOV_LX + 0.35, cy + CHh + 0.5, 0.9]); A.append((p0, p0 + np.array([0, 1.3*g_, 0]), (255, 200, 60), g_))
    if n == 'wedges':
        g_ = ss(T_YANKS - 0.1, T_YANKS + 0.2, t)*(1 - ss(T_RAILS + 0.2, T_RAILS + 0.4, t))
        p0 = np.array([-RAILX + 0.35, cy - 1.3, 0.45]); A.append((p0, p0 + np.array([0, 0.75*g_, 0]), (255, 200, 60), g_))
    return A

def anchors(t):
    cy = car_y(t); top = cy + CHh; lv = lever(t); fl = fling(t); phi = gov_phi(t)
    piv = np.array([1.62, top + 0.15, 0.9])
    tip = piv + np.array([math.cos(lv)*(GOV_LX - piv[0]), math.sin(lv)*(GOV_LX - piv[0]), 0])
    an = phi; wp0 = GOV + np.array([0.16*math.cos(an), 0.16*math.sin(an), 0.14])
    out = an + math.pi/2 - fl*1.15
    wp = wp0 + np.array([0.34*math.cos(out), 0.34*math.sin(out), 0])
    return dict(wheel=GOV + np.array([0, 0, 0.12]),
                weight=wp,
                govrope=np.array([GOV_LX, top + 1.3, GOV[2]]),
                lever=tip,
                wedge=np.array([-RAILX, cy - 0.6 + 0.3*wedge_u(t), 0.3 - 0.12*wedge_u(t)]),
                rail=np.array([-RAILX - 0.1, cy - 1.3, 0.07]),
                rope=np.array([0.0, top + 2.5, 0.0]),
                car=np.array([0.0, cy + 2.0, CD/2]))

IMPACTS = sorted([(0.25, 0.9), (T_SNAPPED, 1.0), (T_TOY, 0.6), (T_ONE, 0.6), (T_SNAP2, 1.0), (T_SEVERAL, 0.7),
                  (T_EACH, 0.6), (T_ALONE, 0.8), (T_NOT, 1.0), (T_SPEEDS, 0.8), (T_DOWN, 0.7), (T_ADDED, 1.0), (T_WHEEL, 0.6),
                  (T_OWN, 0.6), (T_WAIT, 0.7), (T_STOPS7, 0.7), (T_YEP, 0.8), (T_FAST, 0.6), (T_OUT, 0.8),
                  (T_LOCK, 1.0), (T_JERKS, 0.9), (T_YANKS, 0.7), (T_WEDGES, 0.8), (T_RAILS, 0.9), (T_GRAVITY, 0.6),
                  (T_AMUSED, 0.8), (T_STOPS, 0.9), (T_FINE, 0.6), (T_IF, 1.0)])
GLITCH = [T_NOT, T_WAIT, T_AMUSED]

FOLLOW = {'hook', 'hook2', 'speeds', 'wheel2', 'lock2', 'wedges', 'stops', 'stops2', 'end'}
C = {
 'hook': [((5.0, 4.5, 8.5), (0.5, 2.8, 0.0), 56), ((4.2, 4.0, 7.2), (0.5, 3.0, 0.0), 52)],
 'hook2': [((-3.5, -3.5, 9.5), (0.0, 2.8, 0.0), 56), ((-3.0, -3.0, 8.5), (0.0, 3.2, 0.0), 52)],
 'toy': [((3.8, 40.0, 4.6), (2.55, 40.5, 0.9), 50), ((3.4, 40.3, 3.9), (2.55, 40.5, 0.9), 44)],
 'onerope': [((4.5, 26.0, 11.0), (0.0, 25.0, 0.0), 52), ((4.0, 25.6, 10.0), (0.0, 24.6, 0.0), 50)],
 'several': [((3.0, 26.5, 10.0), (0.0, 27.0, 0.0), 50), ((2.6, 26.5, 9.0), (0.0, 27.0, 0.0), 47)],
 'several2': [((2.2, 26.4, 5.2), (0.0, 26.3, 0.0), 46), ((2.0, 26.6, 4.6), (0.0, 26.4, 0.0), 44)],
 'notclose': [((5.0, 22.5, 9.0), (0.0, 24.0, 0.0), 52), ((4.5, 22.8, 8.0), (0.0, 24.0, 0.0), 48)],
 'speeds': [((4.5, 1.5, 8.5), (0.0, 2.2, 0.0), 56), ((3.8, 1.0, 7.5), (0.0, 2.4, 0.0), 50)],
 'wheel': [((6.5, 37.0, 9.5), (2.3, 38.4, 0.7), 54), ((5.8, 36.6, 8.6), (2.3, 38.2, 0.7), 50)],
 'wheel2': [((4.6, 5.0, 4.8), (1.7, 3.5, 0.6), 46), ((4.3, 5.2, 4.3), (1.8, 3.6, 0.6), 43)],
 'wait': [((3.7, 40.3, 3.4), (2.55, 40.6, 0.9), 42), ((3.4, 40.4, 3.0), (2.55, 40.6, 0.9), 36)],
 'fling': [((2.2, 40.9, 4.4), (2.55, 40.6, 0.9), 46), ((2.6, 40.8, 3.9), (2.55, 40.6, 0.9), 42)],
 'lock': [((3.3, 40.3, 4.0), (2.55, 40.6, 0.9), 44), ((3.1, 40.4, 3.5), (2.55, 40.65, 0.9), 40)],
 'lock2': [((4.2, 4.8, 4.4), (1.9, 3.4, 0.7), 44), ((4.0, 4.9, 4.0), (1.9, 3.5, 0.7), 40)],
 'wedges': [((-2.1, -0.4, 3.8), (-1.6, -0.6, 0.0), 46), ((-2.0, -0.5, 3.2), (-1.6, -0.6, 0.0), 42)],
 'stops': [((6.0, 3.5, 10.0), (0.5, 1.8, 0.0), 52), ((5.5, 3.2, 9.0), (0.5, 1.8, 0.0), 50)],
 'stops2': [((3.8, 2.4, 6.6), (0.3, 1.7, 0.0), 48), ((3.5, 2.3, 6.0), (0.3, 1.7, 0.0), 44)],
 'end': [((6.0, 5.0, 10.5), (0.5, 3.0, 0.0), 58), ((5.0, 4.5, 8.5), (0.5, 2.8, 0.0), 56)],
}
def SHADOW_FOR(n, t):
    if n in ('toy', 'wait', 'fling', 'lock'): return (tuple(GOV), 4.0)
    return ((0.5, car_y(t) + 1.5, 0.0), 9.0)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n in FOLLOW:
        cy = car_y(t); e = e + np.array([0, cy, 0]); tg = tg + np.array([0, cy, 0])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if n in ('hook', 'hook2', 'speeds'): sh = max(sh, 0.06)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
