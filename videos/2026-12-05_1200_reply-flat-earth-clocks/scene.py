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

SENT_NAMES = ['hook', 'sun', 'day', 'dark', 'berlin', 'ny', 'tokyo', 'wait', 'impossible', 'ball', 'half', 'spin', 'end']
EXTRA = [('hook2', wt(0, 'flat') - 0.06), ('sun2', wt(1, 'flat') - 0.06), ('day2', wt(2, 'everywhere') - 0.06),
         ('dark2', wt(3, 'dark') - 0.06), ('berlin2', wt(4, 'pitch') - 0.06), ('ny2', wt(5, 'three') - 0.06),
         ('tokyo2', wt(6, 'still') - 0.06), ('wait2', wt(7, 'three') - 0.06), ('impossible2', wt(8, 'flat') - 0.06),
         ('ball2', wt(9, 'easy') - 0.06), ('half2', wt(10, "that's") - 0.06), ('spin2', wt(11, 'spins') - 0.06),
         ('end2', wt(12, 'explain') - 0.06)]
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

T_FLAT0 = wt(0, 'flat'); T_SUN = wt(1, 'sun'); T_EVERY = wt(2, 'everywhere'); T_DARK = wt(3, 'dark')
T_BERLIN = wt(4, 'berlin'); T_PITCH = wt(4, 'pitch'); T_NY = wt(5, 'new'); T_THREE = wt(5, 'three')
T_TOKYO = wt(6, 'tokyo'); T_STILL = wt(6, 'still'); T_WAIT = wt(7, 'wait'); T_SKIES = wt(7, 'skies')
T_IMPOSSIBLE = wt(8, 'impossible'); T_EASY = wt(9, 'easy'); T_HALF = wt(10, 'half'); T_DAYW = wt(10, "that's")
T_NIGHT = wt(11, 'night'); T_SPINS = wt(11, 'spins'); T_STILLFLAT = wt(12, 'still'); T_COMMENTS = wt(12, 'comments')
T_BALL = st(9) + 0.1            # breakdown drops into the reveal ("But on a ball?")

GR = 4.0                          # globe radius
DISC_R = 4.5
OCEAN = (0.13, 0.42, 0.78); NIGHT_OCEAN = (0.025, 0.045, 0.12); LAND = (0.30, 0.62, 0.28); NIGHT_LAND = (0.04, 0.08, 0.06)
ICE = (0.93, 0.95, 0.98); SUNC = (1.0, 0.82, 0.3); PIN_DAY = (1.0, 0.78, 0.2); PIN_NIGHT = (0.45, 0.6, 1.0)
SUN_DIR = np.array([-1.0, 0.0, 0.0])          # globe scenes: sun far away on -x

def world(n):
    bn = base(n)
    if bn in ('hook', 'sun', 'day', 'wait', 'impossible'): return 'flat'
    return 'globe'

# cities: hour angle from local noon (deg) and latitude. Berlin 21:00 / New York 15:00 / Tokyo 05:00 (same moment, Dec, standard time)
CITIES = dict(berlin=((21 - 12)*15.0, 52.5), ny=((15 - 12)*15.0, 40.7), tokyo=((5 - 12)*15.0, 35.7))
def spin_ang(t):
    return math.radians(28.0)*ss(st(11), DUR, t) if t >= st(11) else 0.0
def gdir(theta_deg, lat_deg, spin=0.0):
    th = math.radians(theta_deg) + spin; ph = math.radians(lat_deg)
    return np.array([-math.cos(ph)*math.cos(th), math.sin(ph), math.cos(ph)*math.sin(th)])
def city_dir(c, t): th, la = CITIES[c]; return gdir(th, la, spin_ang(t))
def is_day(d): return float(np.dot(d, SUN_DIR)) > 0.0

# flat disc positions (decorative map: just three spots on the disc)
FLAT_POS = dict(berlin=np.array([0.5, 0.1, -1.1]), ny=np.array([-2.0, 0.1, 0.2]), tokyo=np.array([2.3, 0.1, 0.9]))

def hemi(day=True, nu=60, nv=70):
    us = np.linspace(-np.pi/2, np.pi/2, nu+1)
    vs = np.linspace(np.pi/2, 3*np.pi/2, nv+1) if day else np.linspace(-np.pi/2, np.pi/2, nv+1)
    U, V = np.meshgrid(us, vs, indexing='ij')
    P = np.stack([np.cos(U)*np.cos(V), np.sin(U), np.cos(U)*np.sin(V)], -1)
    return g.grid_tris(P, P.copy())

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(64)); r.mesh('sph', g.sphere(14, 20)); r.mesh('ico', g.icosphere())
    r.mesh('day', hemi(True)); r.mesh('night', hemi(False)); r.mesh('bigsph', g.sphere(40, 60))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

# land blobs (lat, lon-ish hour angle offsets, size)
BLOBS = [(50, 140, 1.2), (45, 110, 1.0), (40, 55, 1.1), (15, 70, 0.9), (-15, 20, 1.3), (35, -100, 0.9), (55, -140, 1.2),
         (-25, -60, 1.1), (5, 175, 1.0), (-30, 130, 0.8), (60, 10, 1.0), (20, -20, 0.9), (-40, -150, 0.8)]

def pin(r, I, pos, nrm, col, h=0.9, s_=1.0):
    up = np.array([0, 1.0, 0]); ax = np.cross(up, nrm); sa = np.linalg.norm(ax)
    rot = np.eye(4, dtype='f4') if sa < 1e-6 else R(ax/sa, math.atan2(sa, float(np.dot(up, nrm))))
    I.append(it(r, 'cyl', M(T(*pos), rot, S(0.05*s_, h*s_, 0.05*s_)), (0.92, 0.92, 0.95)))
    I.append(it(r, 'sph', M(T(*pos), rot, T(0, h*s_, 0), S(0.2*s_)), col, emis=0.55, spec=0.6))

def globe_items(r, I, t):
    I.append(it(r, 'day', M(S(GR)), OCEAN, spec=0.7, shin=60))
    I.append(it(r, 'night', M(S(GR)), NIGHT_OCEAN, spec=0.2, shin=30))
    sp = spin_ang(t)
    for (la, th, s_) in BLOBS:
        d = gdir(th, la, sp); day = is_day(d)
        p = d*GR*0.985
        nrm = d; up = np.array([0, 1.0, 0]); ax = np.cross(up, nrm); sa = np.linalg.norm(ax)
        rot = R(ax/sa, math.atan2(sa, float(np.dot(up, nrm)))) if sa > 1e-6 else np.eye(4, dtype='f4')
        I.append(it(r, 'sph', M(T(*p), rot, S(s_, 0.12, s_*0.75)), LAND if day else NIGHT_LAND, spec=0.1))
    # thin atmosphere + sun
    I.append(it(r, 'bigsph', M(S(GR*1.05)), (0.5, 0.75, 1.0), alpha=0.12, emis=0.6, order=1, noshadow=True))
    I.append(it(r, 'bigsph', M(T(-26, 2.0, -9), S(3.2)), SUNC, emis=1.0, noshadow=True))
    for c in CITIES:
        d = city_dir(c, t)
        pin(r, I, d*GR, d, PIN_DAY if is_day(d) else PIN_NIGHT, h=0.5, s_=0.75)
        if not is_day(d):   # city lights at night
            for k in range(6):
                o = np.array([math.sin(k*2.1), math.cos(k*1.7), math.sin(k*1.3 + 1)])*0.18
                q = d*GR*1.002 + o - d*np.dot(o, d)
                I.append(it(r, 'sph', M(T(*q), S(0.045)), (1.0, 0.85, 0.45), emis=1.0, noshadow=True))

def flat_sun_pos(t):
    a = t*0.9
    return np.array([2.4*math.cos(a), 3.0 + 0.12*math.sin(t*2.0), 2.4*math.sin(a)])

def flat_items(r, I, t):
    k, n, a, b = shot_of(t); bn = base(n)
    tilt = 0.0
    if bn == 'impossible': tilt = 0.12*math.sin((t - st(8))*9)*math.exp(-(t - T_IMPOSSIBLE)*2.5) if t > T_IMPOSSIBLE else 0.0
    bm = M(R((0, 0, 1), tilt), R((0, 1, 0), t*0.25))
    def P(key, m, col, **kw): I.append(it(r, key, M(bm, m), col, **kw))
    P('cyl', M(T(0, -0.3, 0), S(DISC_R, 0.38, DISC_R)), OCEAN, spec=0.8, shin=60)
    P('cyl', M(T(0, -0.5, 0), S(DISC_R + 0.3, 0.55, DISC_R + 0.3)), ICE, spec=0.3)          # the "ice wall" rim
    P('cyl', M(T(0, -0.9, 0), S(DISC_R + 0.31, 0.42, DISC_R + 0.31)), (0.35, 0.28, 0.22))     # dirt underside
    for i, (la, th, s_) in enumerate(BLOBS[:9]):
        rr = (0.15 + 0.8*(90 - la)/180.0)*DISC_R*0.85; ang = math.radians(th)
        P('sph', M(T(rr*math.cos(ang), 0.08, rr*math.sin(ang)), S(s_*0.7, 0.08, s_*0.55)), LAND, spec=0.1)
    P('sph', M(T(0, 0.08, 0), S(0.45, 0.1, 0.45)), ICE)                                           # north pole in the middle
    if bn in ('wait', 'impossible'):
        for c, p in FLAT_POS.items():
            pm = M(bm, T(*p)); q = (pm @ np.array([0, 0, 0, 1.0]))[:3]
            pin(r, I, q, np.array([0, 1.0, 0]), PIN_DAY, h=0.7, s_=1.1)
    sp = flat_sun_pos(t)
    I.append(it(r, 'bigsph', M(T(*sp), S(0.45)), SUNC, emis=1.0, noshadow=True))
    if bn in ('day', 'wait', 'impossible', 'sun'):
        I.append(it(r, 'bigsph', M(T(*sp), S(0.8 + 0.06*math.sin(t*6))), SUNC, alpha=0.25, emis=1.0, order=2, noshadow=True))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t)
    I = []
    if world(n) == 'globe': globe_items(r, I, t)
    else: flat_items(r, I, t)
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(21)
PS = RNG.random((8000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def stars(n0=0, cnt=900):
    sd = PS[n0:n0 + cnt]
    th = sd[:, 0]*2*math.pi; ph = np.arccos(2*sd[:, 1] - 1)
    p = 70*np.stack([np.sin(ph)*np.cos(th), np.cos(ph), np.sin(ph)*np.sin(th)], 1)
    return pk(p, 0.07 + 0.12*sd[:, 2], np.tile((1, 1, 1), (cnt, 1)))
def sunrays(t, n0=2000, cnt=160):
    sd = PS[n0:n0 + cnt]
    sp = flat_sun_pos(t)
    ph = (t*0.8 + sd[:, 0]) % 1.0
    th = sd[:, 1]*2*math.pi; rr = ph*4.0
    p = sp + np.stack([rr*np.cos(th), -ph*3.0, rr*np.sin(th)], 1)
    return pk(p, 0.03*(1 - ph) + 0.012, np.tile((1.0, 0.85, 0.4), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t)
    out = [stars()]
    if world(n) == 'flat' and base(n) in ('sun', 'day', 'wait'): out.append(sunrays(t))
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); bn = base(n); A = []
    if bn == 'spin':      # spin direction arrow over the globe
        al = 0.95*ss(T_SPINS - 0.15, T_SPINS + 0.15, t) if t < T_SPINS + 0.2 else 0.95
        th0 = math.radians(60); th1 = math.radians(120)
        p0 = gdir(math.degrees(th0), 0, 0)*(GR + 0.9) + np.array([0, 2.9, 0]); p1 = gdir(math.degrees(th1), 0, 0)*(GR + 0.9) + np.array([0, 2.9, 0])
        A.append((p0, p1, (255, 210, 60), al))
    return A

def anchors(t):
    k, n, a, b = shot_of(t)
    if world(n) == 'globe':
        d = {c: city_dir(c, t)*(GR + 0.75) for c in CITIES}
        d['dayside'] = gdir(0, 10, 0)*GR*1.02; d['nightside'] = gdir(180, 10, 0)*GR*1.02
        return d
    bm = M(R((0, 1, 0), t*0.25))
    return {c: (bm @ np.array([*p, 1.0]))[:3] + np.array([0, 0.9, 0]) for c, p in FLAT_POS.items()} | dict(sun=flat_sun_pos(t))

IMPACTS = sorted([(0.12, 0.8), (T_FLAT0, 0.7), (T_SUN, 0.6), (T_EVERY, 0.7), (T_DARK, 0.9), (T_BERLIN, 0.6), (T_PITCH, 0.8),
                  (T_NY, 0.6), (T_THREE, 0.7), (T_TOKYO, 0.6), (T_STILL, 0.6), (T_WAIT, 0.8), (T_SKIES, 0.6),
                  (T_IMPOSSIBLE, 1.0), (T_BALL, 1.0), (T_EASY, 0.7), (T_HALF, 0.5), (T_DAYW, 0.6), (T_NIGHT, 0.6), (T_SPINS, 0.7),
                  (T_STILLFLAT, 0.8), (T_COMMENTS, 0.6)])
GLITCH = [T_DARK, T_WAIT, T_IMPOSSIBLE, T_STILLFLAT]

def city_cam(c, t, dist=4.6, up=0.6, fov=30, side=0.0):
    d = city_dir(c, t)
    tan = np.cross(np.array([0, 1.0, 0]), d); tan /= np.linalg.norm(tan)
    e = d*GR*dist + np.array([0, up, 0]) + tan*side
    return (tuple(e), tuple(d*GR*0.55), fov)
def slerp_dir(d0, d1, u):
    om = math.acos(cl(float(np.dot(d0, d1)), -1, 1))
    if om < 1e-4: return d0
    return (math.sin((1 - u)*om)*d0 + math.sin(u*om)*d1)/math.sin(om)
def swing_cam(c0, c1, t, t0, dur=0.55, dist=4.6, fov=30):
    u = ease((t - t0)/dur)
    d = slerp_dir(city_dir(c0, t), city_dir(c1, t), u); d = d/np.linalg.norm(d)
    dd = dist + 1.2*math.sin(u*math.pi)
    return (tuple(d*GR*dd + np.array([0, 0.6, 0])), tuple(d*GR*0.55), fov)

def dyn_cam(n, t):
    if n == 'hook':
        a = 0.6 + 0.5*ease(t/1.0)
        return ((19*math.cos(a), 11.0 - 2.5*ease(t/1.0), 19*math.sin(a)), (0, 0.6, 0), 48 - 5*ease(t/1.2))
    if n == 'hook2': return ((15.0, 7.0, 12.0), (0, 0.6, 0), 44)
    if n == 'sun':
        sp = flat_sun_pos(t); return ((sp[0]*2.5 + 6, 9.0, sp[2]*2.5 + 12), (sp[0]*0.4, 1.6, sp[2]*0.4), 46)
    if n == 'sun2': return ((0.0, 22.0, 6.0), (0, 0, 0), 48)
    if n == 'day': return ((0.0, 21.0 - 3*ease((t - st(2))/1.5), 9.0), (0, 0, 0), 48)
    if n == 'day2': return ((11.0, 14.0, 13.0), (0, 0, 0), 46)
    if n == 'dark':
        u = ease((t - st(3))/0.9)
        e0 = np.array(city_cam('berlin', t, dist=8.0)[0]); e1 = np.array(city_cam('berlin', t, dist=4.8)[0])
        return (tuple(lerp(e0, e1, u)), tuple(city_dir('berlin', t)*GR*0.5), 32)
    if n == 'dark2': return city_cam('berlin', t, dist=4.2, fov=28)
    if n == 'berlin': return city_cam('berlin', t, dist=4.6, side=1.2*ease((t - st(4))/1.2))
    if n == 'berlin2': return city_cam('berlin', t, dist=3.9, fov=28)
    if n == 'ny': return swing_cam('berlin', 'ny', t, st(5) - 0.08)
    if n == 'ny2': return city_cam('ny', t, dist=3.9, fov=28)
    if n == 'tokyo': return swing_cam('ny', 'tokyo', t, st(6) - 0.08, dur=0.6)
    if n == 'tokyo2': return city_cam('tokyo', t, dist=3.9, fov=28)
    if n == 'wait': return ((0.0, 21.0, 8.0), (0, 0, 0), 48)
    if n == 'wait2': return ((-9.0, 13.0, 14.0), (0, 0, 0), 46)
    if n == 'impossible': return ((12.0, 10.0, 13.0), (0, 0, 0), 44)
    if n == 'impossible2': return ((16.0, 3.5, 12.0), (0, -0.3, 0), 40)
    if n == 'ball':
        u = ease((t - st(9) + 0.08)/1.0)
        return (tuple(lerp((0.0, 3.0, 48.0), (4.0, 6.0, 26.0), u)), (0, -2.6, 0), 40)
    if n == 'ball2': return ((3.0, 5.0, 24.0), (0, -2.6, 0), 40)
    if n == 'half': return ((0.0, 5.0, 26.0), (-0.5, -2.6, 0), 40)
    if n == 'half2': return ((-10.0, 4.0, 22.0), (-0.5, -2.6, 0), 40)
    if n == 'spin': return ((10.0, 7.0, 21.0), (0.5, -2.6, 0), 40)
    if n == 'spin2': return ((2.0, 10.0, 24.0), (0, -2.4, 0), 40)
    if n == 'end': return ((0.0, 3.0, 29.0 - 3*ease((t - st(12))/2.0)), (0, -2.2, 0), 40)
    if n == 'end2': return ((15.0, 6.0, 20.0), (0, -2.2, 0), 40)
    return None

def SHADOW_FOR(n, t):
    if world(n) == 'globe': return ((0.0, 0.0, 0.0), 6.0)
    return ((0.0, 0.0, 0.0), 7.5)
def LDIR_FOR(t):
    n = shot_of(t)[1]
    if world(n) == 'globe': return tuple(-SUN_DIR*1.0 + np.array([0, -0.08, 0]))
    sp = flat_sun_pos(t); return tuple(-sp/np.linalg.norm(sp))
def BG_FOR(t): return (0.015, 0.02, 0.06)
def FOG_FOR(t): return (200.0, 400.0)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    e, tg, f = dyn_cam(n, t)
    e, tg = np.array(e, float), np.array(tg, float)
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    dist = float(np.linalg.norm(tg - e))
    ang = 0.004 + 0.02*sh
    tg = tg + dist*np.array([0, ang*math.sin(t*57) + 0.002*math.sin(t*0.9), ang*math.sin(t*73) + 0.003*math.sin(t*0.7)])*(f/40.0)
    return e, tg, f, n
