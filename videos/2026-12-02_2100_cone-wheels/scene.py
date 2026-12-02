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

SENT_NAMES = ['hook', 'tease', 'axle', 'curve', 'scrape', 'cones', 'wait', 'shift', 'steer', 'notfast', 'grows', 'springs', 'end']
EXTRA = [('hook2', wt(0, 'side') - 0.06), ('tease2', wt(1, 'steers') - 0.06), ('axle2', wt(2, 'solid') - 0.06),
         ('curve2', wt(3, 'outer') - 0.06), ('scrape2', wt(4, 'hear') - 0.06), ('cones2', wt(5, 'wheels') - 0.06),
         ('wait2', wt(6, 'won') - 0.06), ('shift2', wt(7, 'outer') - 0.06), ('steer2', wt(8, 'steers') - 0.06),
         ('notfast2', wt(9, 'not') - 0.06), ('grows2', wt(10, 'into') - 0.06), ('springs2', wt(11, 'calm') - 0.06),
         ('end2', wt(12, 'train') - 0.06)]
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

T_SLAM = wt(0, 'slamming'); T_SIDE = wt(0, 'side'); T_BLAME = wt(1, 'blame'); T_TRICK = wt(1, 'trick'); T_STEERS1 = wt(1, 'steers')
T_BOTH = wt(2, 'both'); T_SOLID = wt(2, 'solid'); T_AXLE = wt(2, 'axle')
T_CURVE = wt(3, 'curve'); T_OUTER3 = wt(3, 'outer'); T_LONGER = wt(3, 'longer')
T_SCRAPES = wt(4, 'scrapes'); T_HEAR = wt(4, 'hear'); T_SQUEAL = wt(4, 'squeal')
T_FIX = wt(5, 'fix'); T_SHAPED = wt(5, 'shaped'); T_CONES = wt(5, 'cones')
T_WAIT = wt(6, 'wait'); T_CONES6 = wt(6, 'cones'); T_ROLL = wt(6, 'roll'); T_OFF = wt(6, 'off')
T_NOPE = wt(7, 'nope'); T_OUTER7 = wt(7, 'outer'); T_SLIDES = wt(7, 'slides'); T_FAT = wt(7, 'fat')
T_FARTHER = wt(8, 'farther'); T_STEERS = wt(8, 'steers')
T_SOLVED = wt(9, 'solved'); T_NOT = wt(9, 'not'); T_HIGH = wt(9, 'high')
T_GENTLE = wt(10, 'gentle'); T_GROWS = wt(10, 'grows'); T_SLAM10 = wt(10, 'slamming')
T_SPRINGS = wt(11, 'springs'); T_SMART = wt(11, 'smart'); T_CALM = wt(11, 'calm')
T_WITHOUT = wt(12, 'without'); T_DOING = wt(12, 'doing')
T_BALL = st(5) + 0.1            # audio.py: breakdown drops into the reveal ("The fix?")

# ---------------- track ----------------
RC = 14.0; GA = 0.75          # curve radius, half gauge
RAIL_TOP = 0.30
def path(s):
    """centreline point, heading angle (rotation about +y)"""
    if s < 0: return np.array([s, 0.0, 0.0]), 0.0
    th = s/RC
    return np.array([RC*math.sin(th), 0.0, -RC*(1 - math.cos(th))]), th
def fwd_of(th): return np.array([math.cos(th), 0.0, -math.sin(th)])
def side_of(th): return np.array([math.sin(th), 0.0, math.cos(th)])   # +side = right = outer rail on the curve

def is_curve(n): return base(n) in ('curve', 'scrape', 'shift', 'steer')
def s_of(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if is_curve(n):
        s0 = {'curve': 3.0, 'curve2': 5.5, 'scrape': 6.0, 'scrape2': 7.2, 'shift': 6.0, 'shift2': 7.0, 'steer': 3.0, 'steer2': 7.5}[n]
        return s0 + 1.6*(t - a)
    v = 9.0 if bn in ('hook', 'notfast', 'grows', 'end') else 2.5
    if bn in ('axle', 'cones', 'wait', 'tease'): v = 1.0
    return -30.0 + v*(t - a)

def taper(t):   # 0 = plain cylinder wheels, 1 = cones
    n = shot_of(t)[1]; bn = base(n)
    if bn in ('axle', 'curve', 'scrape'): return 0.0
    if n == 'cones': return 0.0
    if n == 'cones2': return ss(T_SHAPED - 0.05, T_CONES + 0.25, t)
    return 1.0
def hunt_amp(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn in ('hook', 'end'): return 1.0
    if n == 'notfast': return 0.25
    if n == 'notfast2': return 0.25 + 0.25*ss(T_NOT, b, t)
    if n == 'grows': return 0.35 + 0.35*ss(T_GROWS - 0.2, b, t)
    if n == 'grows2': return 1.0
    if n == 'springs': return 1.0 - 0.5*ss(T_SPRINGS, b, t)
    if n == 'springs2': return 0.5 - 0.45*ss(a, T_CALM + 0.6, t)
    if bn in ('tease', 'steer'): return 0.12
    return 0.0
def springs_on(t):
    n = shot_of(t)[1]
    if n == 'springs': return ease((t - T_SPRINGS + 0.1)/0.35)
    return 1.0 if n == 'springs2' else 0.0
def lat_of(t, s):
    """lateral wheelset offset (+ = right/outer) and yaw"""
    n = shot_of(t)[1]; A = 0.10*hunt_amp(t)
    lam = 4.0
    lat = A*math.sin(2*math.pi*s/lam); yaw = -A*2*math.pi/lam*math.cos(2*math.pi*s/lam)*2.2
    # wait2 joke: slides toward the edge, then snaps back
    if n == 'wait2': lat += 0.09*math.sin(math.pi*cl((t - T_ROLL + 0.1)/0.9))
    if base(n) in ('shift', 'steer'):
        sh = ss(T_SLIDES - 0.1, T_SLIDES + 0.4, t) if n == 'shift' else 1.0
        lat += 0.055*sh
    if n in ('scrape', 'scrape2'): lat += 0.07; yaw += 0.03*math.sin(t*40)
    return lat, yaw

def body_roll(t):
    s = s_of(t); lat, yaw = lat_of(t, s); return -lat*1.6

# ---------------- meshes ----------------
def lathe(profile, n=48):
    """profile: list of (y, r) along the axle (local y), returns mesh"""
    pr = np.array(profile, float); m = len(pr)
    ang = np.linspace(0, 2*np.pi, n+1)
    P = np.zeros((m, n+1, 3)); N = np.zeros((m, n+1, 3))
    for i in range(m):
        i0, i1 = max(0, i-1), min(m-1, i+1)
        dy, dr = pr[i1, 0] - pr[i0, 0], pr[i1, 1] - pr[i0, 1]
        nr, ny = dy, -dr; L = math.hypot(nr, ny) + 1e-9; nr /= L; ny /= L
        for j, a in enumerate(ang):
            P[i, j] = (pr[i, 1]*math.cos(a), pr[i, 0], pr[i, 1]*math.sin(a))
            N[i, j] = (nr*math.cos(a), ny, nr*math.sin(a))
    return g.grid_tris(P, N, flip=True)
def wheel_profile(tp):
    # y: 0 = inner (flange) face, 1 = outer face. radius 1 = tread at flange root
    rr = 1.0 - 0.24*tp
    return [(0.0, 0.0), (0.0, 0.55), (0.0, 1.16), (0.06, 1.18), (0.14, 1.12), (0.2, 1.0), (0.2001, 1.0), (1.0, rr), (1.0001, rr), (1.0, 0.0)]
NTP = 8
WR = 0.43; WW = 0.17; FLANGE_Z = GA - 0.06     # wheel radius, width, inner face offset

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(40)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    for k in range(NTP + 1): r.mesh(f'wh{k}', lathe(wheel_profile(k/NTP)))
    r.mesh('ring', g.tube([(math.cos(a), 0, math.sin(a)) for a in np.linspace(0, 2*math.pi, 64, endpoint=False)], 0.025, 8, closed=True))
    hel = [(0.12*math.cos(a), a/(2*math.pi*6), 0.12*math.sin(a)) for a in np.linspace(0, 2*math.pi*6, 200)]
    r.mesh('coil', g.tube(hel, 0.018, 8))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg_model(p0, p1, rad):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d)
    if L < 1e-6: return None
    y = d/L; ref = np.array([1.0, 0, 0]) if abs(y[0]) < 0.9 else np.array([0, 0, 1.0])
    x = np.cross(y, ref); x /= np.linalg.norm(x); z = np.cross(x, y)
    m = np.eye(4); m[:3, 0] = x*rad; m[:3, 1] = y*L; m[:3, 2] = z*rad; m[:3, 3] = p0
    return m

STEEL = (0.72, 0.74, 0.78); DARK = (0.2, 0.21, 0.23); RAILC = (0.55, 0.52, 0.5); WOOD = (0.42, 0.33, 0.26)
BODYC = (0.86, 0.22, 0.20); YEL = (1.0, 0.8, 0.2); BLU = (0.3, 0.6, 1.0); REDC = (1.0, 0.3, 0.25)

def frame_at(s):
    p, th = path(s); return p, th, fwd_of(th), side_of(th)
def ws_pose(t, s):
    """wheelset centre and basis (fwd, up, side) incl. hunting"""
    p, th, f, sd = frame_at(s)
    lat, yaw = lat_of(t, s)
    hd = th + yaw
    f2 = fwd_of(hd); sd2 = side_of(hd)
    c = p + sd*lat + np.array([0, RAIL_TOP + WR, 0])
    return c, f2, sd2
def basis(f, sd):
    m = np.eye(4); m[:3, 0] = f; m[:3, 1] = (0, 1, 0); m[:3, 2] = sd; return m

def rail_hl(t, side, s):
    """highlight colour for the curve shots"""
    n = shot_of(t)[1]
    if n == 'curve2' and s > 0:
        sweep = 4 + 30*ss(T_OUTER3, T_LONGER + 0.3, t)
        if s < sweep: return (REDC if side > 0 else BLU), 0.5
    return None, 0.0

def wheelset_items(r, I, t, s, hero=True, wheel_rot=0.0):
    c, f, sd = ws_pose(t, s)
    tp = taper(t); k = int(round(tp*NTP))
    B = basis(f, sd)
    n = shot_of(t)[1]
    axc = STEEL
    if n == 'axle2': axc = tuple(lerp(STEEL, YEL, ss(T_SOLID - 0.1, T_SOLID + 0.2, t)))
    I.append(it(r, 'cyl', M(T(*c), B, T(0, 0, -FLANGE_Z), R((1, 0, 0), math.pi/2), S(0.075, 2*FLANGE_Z, 0.075)), axc, spec=0.7, shin=60,
                emis=0.35 if n == 'axle2' else 0.0))
    for sg in (-1, 1):
        # wheel: local y axis along the axle, pointing outward
        Mw = M(T(*c), B, T(0, 0, sg*FLANGE_Z), R((1, 0, 0), sg*math.pi/2), R((0, 1, 0), wheel_rot), S(WR, WW, WR))
        I.append(it(r, f'wh{k}', Mw, (0.62, 0.64, 0.68), spec=0.8, shin=70))
        # spokes / disc mark so rotation reads
        for j in range(3):
            a = wheel_rot + j*2*math.pi/3
            p = c + sd*sg*(FLANGE_Z + WW + 0.005) + (f*math.cos(a) + np.array([0, 1.0, 0])*math.sin(a))*WR*0.55
            I.append(it(r, 'sph', M(T(*p), S(0.045)), DARK))
        # contact rings (shift shots)
        if base(n) == 'shift' and tp > 0.5:
            lat, _ = lat_of(t, s)
            g_ = ss(T_SLIDES, T_FAT, t) if n == 'shift' else 1.0
            if g_ > 0.02:
                # rail centre sits at GA; wheel local y of contact
                yl = (GA - sg*lat - FLANGE_Z)/WW
                yl = cl(yl, 0.22, 0.95)
                rr = WR*(1.0 - 0.24*(yl - 0.2)/0.8)
                pc = c + sd*sg*(FLANGE_Z + yl*WW)
                col = YEL if sg > 0 else BLU
                I.append(it(r, 'ring', M(T(*pc), B, R((1, 0, 0), math.pi/2), S(rr*1.01, 1, rr*1.01)), col, emis=0.8*g_, spec=0.2))
    # axle boxes
    for sg in (-1, 1):
        I.append(it(r, 'box', M(T(*c), B, T(0, 0, sg*(FLANGE_Z + WW + 0.12)), S(0.34, 0.26, 0.2)), DARK, spec=0.3))
    return c, f, sd

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n)
    I = [it(r, 'sph', M(T(*e), S(600)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.55, 0), S(900, 1.0, 900)), (0.45, 0.58, 0.38), spec=0.03))
    s = s_of(t)
    # track around the wheelset
    s_lo, s_hi = s - 26, s + 34
    seg = 0.8
    for i in range(int((s_hi - s_lo)/seg)):
        s0 = math.floor(s_lo/seg)*seg + i*seg
        if s0 > RC*math.pi*0.55: break
        p0, th0 = path(s0); p1, th1 = path(s0 + seg)
        mid = (p0 + p1)/2; hd = (th0 + th1)/2; f = fwd_of(hd); sd = side_of(hd)
        Bm = basis(f, sd)
        I.append(it(r, 'box', M(T(*mid), Bm, T(0, 0.03, 0), S(seg*1.001, 0.06, 3.6)), (0.52, 0.5, 0.48), mat=5, spec=0.05))
        for sg in (-1, 1):
            hl, em = rail_hl(t, sg, s0)
            col = hl if hl else RAILC
            I.append(it(r, 'box', M(T(*mid), Bm, T(0, RAIL_TOP - 0.06, sg*GA), S(seg*1.002, 0.12, 0.07)), col, spec=0.9, shin=80, emis=em))
            I.append(it(r, 'box', M(T(*mid), Bm, T(0, 0.17, sg*GA), S(seg*1.002, 0.1, 0.14)), (0.4, 0.38, 0.36), spec=0.3))
        for q in (0.0, 0.5):
            I.append(it(r, 'box', M(T(*mid), Bm, T((q - 0.25)*seg, 0.09, 0), S(0.22, 0.12, 2.5)), WOOD, spec=0.05))
    # bogie: two wheelsets 2.4 apart (lead one is the hero)
    rot = -s/WR
    c1, f1, sd1 = wheelset_items(r, I, t, s, True, rot)
    c2, f2, sd2 = wheelset_items(r, I, t, s - 2.4, False, rot)
    pm, th, fm, sdm = frame_at(s - 1.2)
    lat1, _ = lat_of(t, s); lat2, _ = lat_of(t, s - 2.4)
    fc = (c1 + c2)/2 + np.array([0, 0.18, 0])
    fb = (c1 - c2)/np.linalg.norm(c1 - c2); sb = np.cross(fb, np.array([0, 1.0, 0])); sb /= np.linalg.norm(sb)
    Bf = basis(fb, sb)
    sp = springs_on(t)
    lift = 0.28*sp
    for sg in (-1, 1):
        I.append(it(r, 'box', M(T(*fc), Bf, T(0, 0.18 + lift, sg*(FLANGE_Z + WW + 0.12)), S(3.4, 0.2, 0.22)), (0.25, 0.27, 0.3), spec=0.3))
        if sp > 0.01:
            for cc in (c1, c2):
                pb = cc + sb*sg*(FLANGE_Z + WW + 0.12) + np.array([0, 0.13, 0])
                I.append(it(r, 'coil', M(T(*pb), S(1.0, 0.33*sp + 0.01, 1.0)), YEL, spec=0.8, emis=0.25))
    I.append(it(r, 'box', M(T(*fc), Bf, T(0, 0.18 + lift, 0), S(0.5, 0.18, 2*(FLANGE_Z + WW + 0.12))), (0.25, 0.27, 0.3), spec=0.3))
    # car body (hidden in top views)
    if bn not in ('curve', 'steer', 'shift', 'axle', 'cones', 'wait') and n != 'grows':
        rl = body_roll(t)*(1 - 0.85*sp)
        pb_, thb, fbb, sbb = frame_at(s - 5.5)
        cb = pb_ + np.array([0, RAIL_TOP + WR + 0.55 + lift + 1.75, 0]) + sbb*(lat1*0.8)
        Bb = basis(fbb, sbb)
        I.append(it(r, 'box', M(T(*cb), Bb, R((1, 0, 0), rl), S(15.0, 3.2, 2.9)), BODYC, spec=0.4))
        I.append(it(r, 'box', M(T(*cb), Bb, R((1, 0, 0), rl), T(0, 0.55, 0), S(14.2, 0.9, 2.94)), (0.18, 0.22, 0.3), spec=0.9))
        I.append(it(r, 'box', M(T(*cb), Bb, R((1, 0, 0), rl), T(0, -1.3, 0), S(15.02, 0.25, 2.92)), (0.95, 0.95, 0.95), spec=0.3))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((9000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def sparks(t, src, rate, n0, cnt, vel, col=(1.0, 0.7, 0.2), size=0.012, spread=3.0, grav=6.0):
    sd = PS[n0:n0 + cnt]; life = 0.25 + 0.25*sd[:, 0]
    age = ((t*rate/cnt + sd[:, 1]) % 1.0)*life
    v = np.asarray(vel) + (sd[:, 2:5] - 0.5)*spread
    p = np.asarray(src) + v*age[:, None] + np.stack([np.zeros(cnt), -grav*age*age, np.zeros(cnt)], 1)
    fade = 1 - age/life
    c = np.tile(col, (cnt, 1))*(0.7 + 0.3*fade[:, None])
    return pk(p, size*fade + 0.004, c)
def flange_contact(t, s, sg):
    c, f, sd = ws_pose(t, s)
    return c + sd*sg*(FLANGE_Z - 0.01) - np.array([0, WR*0.95, 0]) + f*0.12
def particles(t):
    k, n, a, b = shot_of(t); out = []; bn = base(n)
    s = s_of(t)
    lat, yaw = lat_of(t, s)
    slam = hunt_amp(t) > 0.6 and springs_on(t) < 0.5
    if slam and abs(lat) > 0.05:
        sg = -1 if lat > 0 else 1   # flange of the opposite wheel hits its rail
        c, f, sd = ws_pose(t, s)
        src = flange_contact(t, s, -sg)
        out.append(sparks(t, src, 900, 0, 160, -f*3 + np.array([0, 1.5, 0]) + sd*(-sg)*1.0, spread=3.0))
    if bn == 'scrape':
        src = flange_contact(t, s, 1)
        c, f, sd = ws_pose(t, s)
        g_ = 1.0 if n == 'scrape2' else ss(T_SCRAPES - 0.1, T_SCRAPES + 0.1, t)
        sp = sparks(t, src, 1200, 300, 220, -f*3 + np.array([0, 1.8, 0]) + sd*1.2, spread=3.5, size=0.014)
        sp[:, 3] *= g_; out.append(sp)
    if bn in ('notfast', 'hook', 'grows', 'end'):
        # speed streaks of dust along the track
        cnt = 60; sd_ = PS[1000:1000 + cnt]
        p0, th, f, sdv = frame_at(s)
        for j in range(5):
            x = ((sd_[:, 0]*30 - t*25 - j*0.25) % 30) - 15
            p = p0 + np.outer(x, f) + np.outer((sd_[:, 1] - 0.5)*5, sdv) + np.outer(0.05 + sd_[:, 2]*0.6, [0, 1, 0])
            out.append(pk(p, np.full(cnt, 0.012*(1 - j/6)), np.tile((0.95, 0.95, 0.9), (cnt, 1))))
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    s = s_of(t)
    if base(n) in ('hook', 'grows') or n == 'end2':
        c, f, sd = ws_pose(t, s); lat, _ = lat_of(t, s)
        sg = 1 if math.cos(2*math.pi*s/4.0) > 0 else -1
        p0 = c + np.array([0, 0.9, 0]) + f*0.6
        A.append((p0, p0 + sd*sg*0.55, (255, 90, 70), 0.95))
    if n == 'steer2':
        c, f, sd = ws_pose(t, s)
        for sg, L_, col in ((1, 1.7, (255, 210, 63)), (-1, 1.2, (90, 150, 255))):
            p0 = c + sd*sg*GA + np.array([0, 0.2, 0]) + f*0.6
            A.append((p0, p0 + f*L_, col, 0.95))
    return A

def anchors(t):
    s = s_of(t); c, f, sd = ws_pose(t, s); lat, _ = lat_of(t, s)
    def contact(sg):
        yl = cl((GA - sg*lat - FLANGE_Z)/WW, 0.22, 0.95)
        rr = WR*(1.0 - 0.24*(yl - 0.2)/0.8)
        return c + sd*sg*(FLANGE_Z + yl*WW) - np.array([0, rr*0.7, 0]) + f*rr*0.7
    p0, th, f0, sd0 = frame_at(s + 3.0)
    return dict(axle=c + sd*0.25 + np.array([0, 0.05, 0]),
                wheel=c + sd*(FLANGE_Z + WW) + np.array([0, WR*0.6, 0]),
                wheelL=c - sd*(FLANGE_Z + WW) + np.array([0, WR*0.6, 0]),
                fat=contact(1), thin=contact(-1),
                outer=p0 + sd0*GA + np.array([0, RAIL_TOP, 0]), inner=p0 - sd0*GA + np.array([0, RAIL_TOP, 0]),
                flange=c + sd*FLANGE_Z - np.array([0, WR, 0]),
                spring=c + sd*(FLANGE_Z + WW + 0.12) + np.array([0, 0.3, 0]),
                body=c + np.array([0, 2.6, 0]) - f*4.0)

IMPACTS = sorted([(0.2, 0.9), (T_SLAM, 0.8), (T_SIDE, 0.7), (T_TRICK, 0.6), (T_SOLID, 0.6), (T_LONGER, 0.6), (T_SCRAPES, 0.9), (T_SQUEAL, 0.7),
                  (T_CONES, 0.9), (T_WAIT, 0.8), (T_OFF, 0.6), (T_NOPE, 0.8), (T_FAT, 0.6), (T_STEERS, 0.7), (T_NOT, 0.9), (T_SLAM10, 0.9),
                  (T_CALM, 0.6), (T_DOING, 0.8)])
GLITCH = [T_SCRAPES, T_WAIT, T_NOT]

# camera keys in the LOCAL frame of the lead wheelset path point (x fwd, y up, z right)
C = {
 'hook': [((3.6, 0.75, 2.4), (0.0, 0.45, 0.0), 42), ((3.2, 0.7, 2.1), (0.0, 0.45, 0.0), 38)],
 'hook2': [((9.0, 2.4, 6.5), (-3.0, 1.8, 0.0), 46), ((8.0, 2.1, 5.6), (-3.0, 1.8, 0.0), 44)],
 'tease': [((0.9, 0.55, 1.6), (0.0, 0.42, 0.75), 40), ((0.7, 0.5, 1.35), (0.0, 0.42, 0.78), 34)],
 'tease2': [((-1.2, 0.95, 1.9), (0.0, 0.45, 0.7), 42), ((-1.0, 0.9, 1.6), (0.0, 0.45, 0.7), 38)],
 'axle': [((3.2, 0.8, 0.8), (0.0, 0.55, 0.0), 44), ((2.9, 0.78, 0.9), (0.0, 0.55, 0.0), 42)],
 'axle2': [((2.0, 1.3, 1.6), (0.0, 0.7, 0.0), 44), ((1.7, 1.2, 1.3), (0.0, 0.7, 0.0), 42)],
 'curve': [((-6.0, 14.0, 6.0), (6.0, 0.0, -2.0), 50), ((-4.0, 15.0, 5.0), (7.0, 0.0, -2.5), 50)],
 'curve2': [((-3.0, 17.0, 6.0), (8.0, 0.0, -3.5), 54), ((-1.0, 18.0, 6.0), (9.0, 0.0, -4.0), 54)],
 'scrape': [((1.4, 0.55, 2.2), (0.0, 0.35, 0.75), 42), ((1.1, 0.5, 1.9), (0.0, 0.35, 0.78), 36)],
 'scrape2': [((-1.6, 0.75, 2.0), (0.0, 0.35, 0.75), 40), ((-1.3, 0.7, 1.7), (0.0, 0.35, 0.75), 34)],
 'cones': [((2.4, 0.9, 1.2), (0.0, 0.62, 0.3), 44), ((2.1, 0.85, 1.0), (0.0, 0.62, 0.3), 42)],
 'cones2': [((2.2, 0.75, 0.0), (0.0, 0.62, 0.0), 46), ((1.9, 0.72, 0.0), (0.0, 0.62, 0.0), 44)],
 'wait': [((1.3, 0.7, 1.0), (0.0, 0.6, 0.72), 40), ((1.0, 0.7, 0.85), (0.0, 0.6, 0.75), 32)],
 'wait2': [((2.4, 0.8, 0.0), (0.0, 0.6, 0.0), 46), ((2.2, 0.8, 0.2), (0.0, 0.6, 0.0), 44)],
 'shift': [((2.3, 0.75, 0.0), (0.0, 0.6, 0.0), 46), ((2.1, 0.72, 0.0), (0.0, 0.6, 0.0), 44)],
 'shift2': [((1.3, 0.55, 0.75), (0.0, 0.45, 0.65), 40), ((1.1, 0.52, 0.7), (0.0, 0.45, 0.68), 34)],
 'steer': [((-4.5, 4.5, 2.2), (0.6, 0.4, 0.0), 46), ((-3.8, 4.0, 1.8), (0.6, 0.4, 0.0), 44)],
 'steer2': [((-1.0, 6.5, 0.6), (2.2, 0.3, 0.0), 46), ((-0.6, 6.0, 0.5), (2.4, 0.3, 0.0), 44)],
 'notfast': [((6.0, 1.2, 3.8), (-2.0, 1.4, 0.0), 50), ((4.5, 1.0, 3.2), (-2.0, 1.2, 0.0), 46)],
 'notfast2': [((1.8, 0.6, 2.0), (0.0, 0.4, 0.4), 44), ((1.5, 0.55, 1.7), (0.0, 0.4, 0.45), 40)],
 'grows': [((-1.2, 6.0, 0.4), (0.6, 0.3, 0.0), 48), ((-1.0, 5.0, 0.3), (0.6, 0.3, 0.0), 46)],
 'grows2': [((1.6, 0.55, 1.9), (0.0, 0.35, 0.55), 44), ((1.3, 0.5, 1.6), (0.0, 0.35, 0.6), 38)],
 'springs': [((2.2, 1.4, 5.8), (-1.2, 0.75, 0.6), 40), ((1.8, 1.3, 5.2), (-1.2, 0.75, 0.6), 40)],
 'springs2': [((9.0, 2.2, 6.5), (-3.0, 1.8, 0.0), 46), ((8.0, 2.0, 5.6), (-3.0, 1.8, 0.0), 44)],
 'end': [((8.5, 2.3, 6.0), (-3.0, 1.8, 0.0), 46), ((7.5, 2.0, 5.2), (-3.0, 1.8, 0.0), 44)],
 'end2': [((1.9, 0.6, 2.2), (0.0, 0.35, 0.55), 48), ((1.6, 0.55, 1.9), (0.0, 0.35, 0.55), 46)],
}
WIDE = ('curve', 'curve2', 'steer', 'steer2', 'hook2', 'springs2', 'end', 'notfast', 'grows', 'springs', 'hook')
for _n, _v in C.items():
    if _n in WIDE: continue
    C[_n] = [(tuple(np.array(tg) + (np.array(e) - np.array(tg))*1.65), tg, f) for (e, tg, f) in _v]
C['cones2'] = [((4.0, 0.62, 0.95), (0.0, 0.5, 0.78), 22), ((3.6, 0.6, 0.95), (0.0, 0.5, 0.78), 20)]
def SHADOW_FOR(n, t):
    s = s_of(t); p, th = path(s)
    bn = base(n)
    if bn in ('curve',): return (tuple(path(s + 6)[0]), 16.0)
    if n in ('hook2', 'springs2', 'end', 'notfast'): return (tuple(p + np.array([-3.0, 1.5, 0])), 10.0)
    return (tuple(p + np.array([0, 0.5, 0])), 3.5)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    el = lerp(e0, e1, u); tl = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    s = s_of(t); p, th, fw, sd = frame_at(s)
    up = np.array([0, 1.0, 0])
    e = p + fw*el[0] + up*el[1] + sd*el[2]; tg = p + fw*tl[0] + up*tl[1] + sd*tl[2]
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if hunt_amp(t) > 0.6 and springs_on(t) < 0.5: sh = max(sh, 0.10)
    if base(n) == 'scrape': sh = max(sh, 0.06)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(e - tg))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
