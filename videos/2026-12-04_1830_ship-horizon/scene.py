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

SENT_NAMES = ['hook', 'tease', 'vanish', 'options', 'guess', 'waves', 'fog', 'globe', 'hide', 'zoom', 'flat', 'busted', 'end']
EXTRA = [('hook2', wt(0, 'sea') - 0.06), ('tease2', wt(1, 'worried') - 0.06), ('vanish2', wt(2, 'bottom') - 0.06),
         ('options2', wt(3, 'c') - 0.06), ('guess2', en(4) + 0.1), ('waves2', wt(5, 'calm') - 0.06), ('fog2', wt(6, 'fades') - 0.06),
         ('globe2', wt(7, 'bulges') - 0.06), ('hide2', wt(8, 'bottom') - 0.06), ('zoom2', wt(9, 'still') - 0.06),
         ('flat2', wt(10, 'shrink') - 0.06), ('busted2', wt(11, 'busted') - 0.06), ('end2', wt(12, 'comment') - 0.06)]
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

T_SINK = wt(0, 'sink'); T_SEA = wt(0, 'sea'); T_WORRIED = wt(1, 'worried'); T_BOTTOM2 = wt(2, 'bottom')
T_A = wt(3, 'a'); T_B = wt(3, 'b'); T_C = wt(3, 'c'); T_GUESS = wt(4, 'guess'); T_NOPE5 = wt(5, 'nope'); T_CALM = wt(5, 'calm')
T_NOPE6 = wt(6, 'nope'); T_FADES = wt(6, 'fades'); T_ITS = wt(7, "it's"); T_BULGES = wt(7, 'bulges'); T_HIDES = wt(8, 'hides')
T_BOTTOM8 = wt(8, 'bottom'); T_ZOOM = wt(9, 'zoom'); T_STILL = wt(9, 'still'); T_FLAT = wt(10, 'flat'); T_SHRINK = wt(10, 'shrink')
T_BUSTED = wt(11, 'busted'); T_BOAT = wt(11, 'boat'); T_COMMENT = wt(12, 'comment')
T_BALL = st(7) + 0.1            # breakdown drops into the reveal ("It's C.")

RAD = 150.0; EYE_H = 0.45
SEA = (0.13, 0.33, 0.52); FLATSEA = (0.14, 0.36, 0.55); HULL = (0.12, 0.13, 0.16); RED = (0.75, 0.15, 0.12); WHITE = (0.93, 0.93, 0.95)
YEL = (1.0, 0.78, 0.2); GLOBE_R = 4.0

def sea_mesh(amp=0.0, t=0.0, nx=230, nz=110):
    xs = np.concatenate([np.linspace(-6, 20, 60), np.linspace(20.5, 90, nx - 60)]); zs = np.linspace(-45, 45, nz)
    X, Z = np.meshgrid(xs, zs, indexing='ij')
    Y = -(X*X + Z*Z)/(2*RAD)
    dx = -X/RAD; dz = -Z/RAD
    if amp > 0:
        env = amp*np.exp(-np.maximum(X - 2, 0)/9.0)
        k1, k2 = 1.3, 0.8
        Y = Y + env*(np.sin(k1*X - 2.6*t + 0.4*Z) + 0.6*np.sin(k2*X + 0.9*Z - 1.7*t))
        dx = dx + env*(k1*np.cos(k1*X - 2.6*t + 0.4*Z) + 0.6*k2*np.cos(k2*X + 0.9*Z - 1.7*t))
        dz = dz + env*(0.4*np.cos(k1*X - 2.6*t + 0.4*Z) + 0.6*0.9*np.cos(k2*X + 0.9*Z - 1.7*t))
    P = np.stack([X, Y, Z], -1)
    N = np.stack([-dx, np.ones_like(X), -dz], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    return g.grid_tris(P, N, flip=True)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 20)); r.mesh('ico', g.icosphere())
    r.mesh('globe', g.sphere(70, 140)); r.mesh('sea', sea_mesh()); r.mesh('seaw', sea_mesh(0.01))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def world(n):
    bn = base(n)
    if bn in ('globe', 'hide', 'busted'): return 'globe'
    if bn == 'flat': return 'flat'
    return 'sea'

def ship_dist(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn == 'hook': return 27.0 + 15.0*ss(0, en(0) + 0.1, t)
    if bn == 'tease': return 30.0
    if bn == 'vanish': return 24.0 + 18.0*ss(st(2), en(2), t)
    if bn in ('options', 'guess'): return 37.0
    if bn == 'waves': return 36.0
    if bn == 'fog': return 36.0
    if bn == 'zoom': return 41.0
    if bn == 'flat': return 24.0 + 40.0*ss(st(10), en(10) + 0.2, t)
    if bn == 'end': return 26.0 + 12.0*ss(st(12), DUR, t)
    return 36.0
def surf(x, z=0.0): return -(x*x + z*z)/(2*RAD)
SHIP_TOP = 3.6
def hidden(D):
    d0 = math.sqrt(2*RAD*EYE_H)
    return max(0.0, (D - d0)**2/(2*RAD))

def ship_items(r, I, base_m, t, crew=False):
    def P(key, m, col, **kw): I.append(it(r, key, M(base_m, m), col, **kw))
    P('box', M(T(0, 0.25, 0), S(5.0, 1.1, 1.4)), HULL, spec=0.4)
    P('box', M(T(0, -0.15, 0), S(5.02, 0.45, 1.42)), RED, spec=0.3)
    P('box', M(T(2.7, 0.35, 0), R((0, 1, 0), math.pi/4), S(0.99, 0.9, 0.99)), HULL, spec=0.4)
    P('box', M(T(-0.4, 1.3, 0), S(2.2, 1.0, 1.2)), WHITE, spec=0.3)
    P('box', M(T(-0.1, 2.1, 0), S(1.2, 0.6, 1.0)), WHITE, spec=0.3)
    for wx in (-1.2, -0.7, -0.2, 0.3):
        P('box', M(T(wx, 1.4, 0.61), S(0.25, 0.25, 0.02)), (0.2, 0.35, 0.5), spec=0.9)
        P('box', M(T(wx, 1.4, -0.61), S(0.25, 0.25, 0.02)), (0.2, 0.35, 0.5), spec=0.9)
    P('cyl', M(T(0.9, 1.6, 0), S(0.28, 1.1, 0.28)), YEL, spec=0.4)
    P('cyl', M(T(0.9, 2.62, 0), S(0.3, 0.12, 0.3)), HULL)
    P('cyl', M(T(-1.6, 1.8, 0), S(0.05, 1.8, 0.05)), (0.8, 0.8, 0.82))
    P('box', M(T(-1.6, 3.2, 0), S(0.05, 0.05, 0.8)), (0.8, 0.8, 0.82))
    P('sph', M(T(-1.6, 3.6, 0), S(0.09)), (1.0, 0.3, 0.2), emis=0.6)
    if crew:
        for q, cz in enumerate((-0.25, 0.3)):
            px = -2.25 + q*0.45
            P('cyl', M(T(px, 0.8, cz), S(0.13, 0.45, 0.13)), (0.95, 0.5, 0.15))
            P('sph', M(T(px, 1.38, cz), S(0.13)), (0.95, 0.8, 0.65))
            wave = 0.9 + 0.6*math.sin(t*11 + q)
            P('cyl', M(T(px, 1.15, cz + 0.13*np.sign(cz)), R((1, 0, 0), -np.sign(cz)*wave), S(0.04, 0.42, 0.04)), (0.95, 0.5, 0.15))

def ship_on_sea(r, I, t, D, crew=False, bob=0.0):
    ang = D/RAD
    bm = M(T(D, surf(D) - 0.22 + bob, 0), R((0, 0, 1), -math.atan(D/RAD)), R((0, 1, 0), 0.55 + 0.03*math.sin(t*1.3)), R((1, 0, 0), 0.02*math.sin(t*1.9)))
    ship_items(r, I, bm, t, crew)

def globe_ang(t):
    """observer angle, ship angle (radians, around z, measured from +x)"""
    k, n, a, b = shot_of(t); bn = base(n)
    ao = math.radians(105)
    if bn == 'globe': return ao, math.radians(78 - 10*ss(st(7), en(7), t))
    if bn == 'hide': return ao, math.radians(68 - 18*ss(st(8), en(8), t))
    return ao, math.radians(50)
OBS_H = 0.55
def globe_items(r, I, t):
    k, n, a, b = shot_of(t); bn = base(n)
    spin = 0.0
    if bn == 'busted': spin = (t - st(11))*1.2
    I.append(it(r, 'globe', M(R((0, 1, 0), spin), S(GLOBE_R)), (0.13, 0.36, 0.62), spec=0.6, shin=60))
    for (la, lo, s_) in ((0.3, 0.5, 1.3), (-0.4, 1.9, 1.1), (0.8, 3.2, 0.9), (-0.2, 4.4, 1.4), (0.5, 5.4, 0.8)):
        p = GLOBE_R*np.array([math.cos(la)*math.cos(lo), math.sin(la), math.cos(la)*math.sin(lo)])
        I.append(it(r, 'sph', M(R((0, 1, 0), spin), T(*(p*0.985)), S(s_, s_*0.75, s_)), (0.28, 0.58, 0.3), spec=0.1))
    I.append(it(r, 'sph', M(S(GLOBE_R*1.06)), (0.5, 0.75, 1.0), alpha=0.12, emis=0.6, order=1, noshadow=True))
    if bn == 'busted': return
    ao, as_ = globe_ang(t)
    # observer pawn on top of the globe (tilted to the surface)
    po = np.array([math.cos(ao), math.sin(ao), 0])*GLOBE_R
    rot = R((0, 0, 1), ao - math.pi/2)
    I.append(it(r, 'cyl', M(T(*po), rot, S(0.09, 0.35, 0.09)), (0.95, 0.5, 0.15)))
    I.append(it(r, 'sph', M(T(*po), rot, T(0, 0.45, 0), S(0.1)), (0.95, 0.8, 0.65)))
    # ship (exaggerated size) sitting on the surface
    ps = np.array([math.cos(as_), math.sin(as_), 0])*GLOBE_R
    bm = M(T(*ps), R((0, 0, 1), as_ - math.pi/2), R((0, 1, 0), 0.0), S(0.2))
    ship_items(r, I, bm, t)

def eye_globe(t):
    ao, _ = globe_ang(t)
    return np.array([math.cos(ao), math.sin(ao), 0])*(GLOBE_R + OBS_H)
def tangent_dir(t):
    ao, _ = globe_ang(t)
    E = eye_globe(t); d = float(np.linalg.norm(E))
    at = ao - math.acos(GLOBE_R/d)
    Tp = np.array([math.cos(at), math.sin(at), 0])*GLOBE_R
    v = Tp - E; return E, Tp, v/np.linalg.norm(v)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n); w = world(n)
    I = []
    if w == 'globe':
        globe_items(r, I, t)
        return I
    I.append(it(r, 'sph', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True))
    D = ship_dist(t)
    if w == 'flat':
        I.append(it(r, 'box', M(T(0, -0.5, 0), S(1200, 1.0, 1200)), FLATSEA, spec=0.9, shin=60))
        bm = M(T(D, 0, 0), R((0, 1, 0), 0.55 + 0.03*math.sin(t*1.3)))
        ship_items(r, I, bm, t)
        return I
    if bn == 'waves':
        amp = 0.6*(1 - ss(T_CALM - 0.1, T_CALM + 0.35, t))
        r.mesh('seaw', sea_mesh(max(0.001, amp), t))
        I.append(it(r, 'seaw', np.eye(4, dtype='f4'), SEA, spec=1.0, shin=70))
    else:
        I.append(it(r, 'sea', np.eye(4, dtype='f4'), SEA, spec=1.0, shin=70))
    ship_on_sea(r, I, t, D, crew=(bn == 'tease'))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(21)
PS = RNG.random((8000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def stars(n0=0, cnt=900):
    sd = PS[n0:n0 + cnt]
    th = sd[:, 0]*2*math.pi; ph = np.arccos(2*sd[:, 1] - 1)
    p = 60*np.stack([np.sin(ph)*np.cos(th), np.cos(ph), np.sin(ph)*np.sin(th)], 1)
    return pk(p, 0.06 + 0.1*sd[:, 2], np.tile((1, 1, 1), (cnt, 1)))
def gulls(t, D, n0=2000, cnt=6):
    sd = PS[n0:n0 + cnt]
    p = np.stack([D - 6 + sd[:, 0]*8 + t*0.8, surf(D) + 4 + sd[:, 1]*2 + 0.3*np.sin(t*3 + sd[:, 2]*6), (sd[:, 2] - 0.5)*6], 1)
    return pk(p, np.full(cnt, 0.08), np.tile((0.95, 0.95, 0.95), (cnt, 1)))
def smoke(t, D, n0=3000, cnt=110):
    sd = PS[n0:n0 + cnt]
    ph = (t*0.35 + sd[:, 0]) % 1.0
    base_ = np.array([D + 0.9*math.cos(0.55), surf(D) + 2.8, -0.9*math.sin(0.55)])
    p = base_ + np.stack([-ph*2.5 + (sd[:, 1] - 0.5)*0.4*ph, ph*1.6, (sd[:, 2] - 0.5)*0.6*ph], 1)
    return pk(p, 0.05 + 0.11*ph, np.tile((0.6, 0.61, 0.65), (cnt, 1)))
def splash(t, D, n0=4000, cnt=200):
    sd = PS[n0:n0 + cnt]
    ph = (t*1.1 + sd[:, 0]) % 1.0
    p = np.stack([D - 2.6 + (sd[:, 1] - 0.5)*0.5, surf(D) + 0.1 + ph*0.6 - ph*ph*0.9, (sd[:, 2] - 0.5)*2.2], 1)
    return pk(p, np.full(cnt, 0.04), np.tile((0.95, 0.97, 1.0), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n); w = world(n)
    if w == 'globe': return stars().astype('f4')
    D = ship_dist(t)
    if w == 'flat':
        return pk(np.array([[D, 3.0, 0.0]]), [0.001], [(1, 1, 1)]).astype('f4')
    out = [smoke(t, D), splash(t, D)]
    if bn == 'tease': out.append(gulls(t, D))
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []; bn = base(n)
    if bn in ('globe', 'hide'):
        E, Tp, d = tangent_dir(t)
        al = 0.95 if bn == 'hide' else 0.95*ss(T_BULGES - 0.1, T_BULGES + 0.2, t)
        A.append((E, E + d*5.2, (255, 210, 60), al))
    return A

def anchors(t):
    k, n, a, b = shot_of(t); w = world(n)
    if w == 'globe':
        E, Tp, d = tangent_dir(t)
        ao, as_ = globe_ang(t)
        return dict(you=E + np.array([0, 0.15, 0]), bulge=Tp*1.01, ship=np.array([math.cos(as_), math.sin(as_), 0])*(GLOBE_R + 0.3))
    D = ship_dist(t)
    if w == 'flat': return dict(ship=np.array([D, 1.0, 0.0]), hull=np.array([D, 0.2, 0.0]))
    hh = hidden(D)
    return dict(ship=np.array([D, surf(D) + 2.4, 0.0]), hull=np.array([D, surf(D) + max(0.3, hh*0.6), 0.0]),
                water=np.array([D - 3.0, surf(D - 3.0) + 0.05, 0.0]))

IMPACTS = sorted([(0.12, 0.8), (T_SINK, 0.7), (T_SEA, 0.6), (T_WORRIED, 0.6), (T_BOTTOM2, 0.7), (T_A, 0.5), (T_B, 0.5), (T_C, 0.5),
                  (T_GUESS, 0.6), (T_NOPE5, 0.8), (T_CALM, 0.5), (T_NOPE6, 0.8), (T_FADES, 0.5), (T_ITS, 1.0), (T_BULGES, 0.7),
                  (T_BOTTOM8, 0.6), (T_ZOOM, 0.5), (T_STILL, 0.8), (T_FLAT, 0.6), (T_SHRINK, 0.6), (T_BUSTED, 1.0), (T_COMMENT, 0.6)])
GLITCH = [T_SINK, T_NOPE5, T_NOPE6, T_BUSTED]

def sea_cam(D, fov, dx=0.0, dz=0.0, up=0.0):
    hh = hidden(D)
    ty = surf(D) + (hh + SHIP_TOP)/2 + up
    return ((dx, EYE_H + max(0, up*0.1), dz), (D, ty, 0.0), fov)
def dyn_cam(n, t):
    bn = base(n); D = ship_dist(t)
    if n == 'hook': return sea_cam(D, 13 - 2*ss(0, en(0), t))
    if n == 'hook2': return sea_cam(D, 10)
    if n == 'tease': return ((D - 7.0, surf(D) + 2.2, 5.0), (D, surf(D) + 1.4, 0.0), 40)
    if n == 'tease2': return ((D - 4.0, surf(D) + 1.8, 3.2), (D + 1.8, surf(D) + 1.2, 0.0), 38)
    if n == 'vanish': return sea_cam(D, 26, dz=0.6)
    if n == 'vanish2': return sea_cam(D, 11)
    if bn in ('options', 'guess'): return sea_cam(D, 16 if n in ('options', 'guess') else 12, dz=(0.0 if n != 'guess2' else 0.4))
    if bn == 'waves': return ((-1.0, EYE_H + 0.5, 1.0), (D, surf(D) + 0.2, 0.0), 20 if n == 'waves' else 14)
    if bn == 'fog': return sea_cam(D, 14 if n == 'fog' else 11)
    if n == 'zoom': return sea_cam(D, 12 - 8*ease((t - st(9))/1.0))
    if n == 'zoom2': return sea_cam(D, 3.2)
    if n == 'flat': return ((0.0, EYE_H, 0.0), (D, 1.2, 0.0), 13)
    if n == 'flat2': return ((0.0, EYE_H, 0.0), (D, 1.0, 0.0), 13)
    if n == 'end': return sea_cam(D, 14)
    if n == 'end2': return sea_cam(D, 11)
    return None
C = {
 'globe': [((2.0, 6.0, 13.5), (0.0, 3.0, 0.0), 44), ((1.5, 5.8, 11.5), (0.3, 3.2, 0.0), 42)],
 'globe2': [((0.5, 5.6, 7.0), (0.2, 4.0, 0.0), 40), ((0.6, 5.5, 6.2), (0.4, 4.0, 0.0), 38)],
 'hide': [((1.8, 5.4, 7.5), (1.0, 3.8, 0.0), 42), ((2.2, 5.0, 6.8), (1.6, 3.4, 0.0), 40)],
 'hide2': [((3.6, 3.6, 4.2), (2.4, 3.2, 0.0), 38), ((3.6, 3.4, 3.8), (2.6, 3.0, 0.0), 36)],
 'busted': [((0.0, 3.0, 25.0), (0.0, 0.0, 0.0), 44), ((0.0, 2.0, 22.0), (0.0, 0.0, 0.0), 42)],
 'busted2': [((-9.0, 5.0, 19.0), (0.0, 0.0, 0.0), 44), ((-8.0, 4.5, 17.0), (0.0, 0.0, 0.0), 42)],
}
def SHADOW_FOR(n, t):
    if world(n) == 'globe': return ((0.0, 0.0, 0.0), 6.0)
    D = ship_dist(t); return ((D, surf(D), 0.0), 5.0)
def BG_FOR(t):
    n = shot_of(t)[1]
    if world(n) == 'globe': return (0.02, 0.03, 0.07)
    return (0.8, 0.86, 0.92)
def FOG_FOR(t):
    n = shot_of(t)[1]
    if world(n) == 'globe': return (200.0, 400.0)
    if base(n) == 'fog':
        f = ss(T_NOPE6, T_FADES + 0.4, t)
        return (120.0 - 115.0*f, 400.0 - 340.0*f)
    return (120.0, 400.0)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    dc = dyn_cam(n, t)
    if dc is not None:
        e, tg, f = np.array(dc[0], float), np.array(dc[1], float), dc[2]
    else:
        (e0, t0_, f0), (e1, t1_, f1) = C[n]
        u = ease((t - a)/(b - a))
        e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    # shake as an angular jitter of the target (works for long lenses too)
    dist = float(np.linalg.norm(tg - e))
    ang = 0.004 + 0.02*sh
    tg = tg + dist*np.array([0, ang*math.sin(t*57) + 0.002*math.sin(t*0.9), ang*math.sin(t*73) + 0.003*math.sin(t*0.7)])*(f/40.0)
    return e, tg, f, n
