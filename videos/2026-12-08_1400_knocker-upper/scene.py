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
def mix(a, b, u): return tuple(np.array(a)*(1-u) + np.array(b)*u)

SENT_NAMES = ['hook', 'job', 'clock', 'hire', 'door', 'notclose', 'street', 'stick', 'wait', 'nope', 'pea', 'late', 'end']
EXTRA = [('hook2', wt(0, 'peas') - 0.06), ('clock2', wt(2, 'unreliable') - 0.06), ('clock3', wt(2, 'back') - 0.06),
         ('hire2', wt(3, 'the') - 0.06), ('door2', wt(4, 'banged') - 0.06), ('notclose2', wt(5, 'not') - 0.06),
         ('stick2', wt(7, 'windows') - 0.06), ('wait2', wt(8, 'somebody') - 0.06), ('nope2', wt(9, 'and') - 0.06),
         ('pea2', wt(10, 'pea') - 0.06), ('late2', wt(11, 'into') - 0.06), ('end2', wt(12, 'pea') - 0.06)]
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

T_PEAS = wt(0, 'peas'); T_WIN = wt(0, 'windows'); T_JOB = wt(1, 'job'); T_ALARM = wt(1, 'alarm')
T_PRICEY = wt(2, 'pricey'); T_UNREL = wt(2, 'unreliable'); T_BACK = wt(2, 'back')
T_HIRED = wt(3, 'hired'); T_KU = wt(3, 'knocker'); T_BANG = wt(4, 'banged'); T_FRONT = wt(4, 'front'); T_DOORS = wt(4, 'doors')
T_NOT = wt(5, 'not'); T_WOKE = wt(6, 'woke'); T_WHOLE = wt(6, 'whole'); T_TAPPED = wt(7, 'tapped'); T_LONG = wt(7, 'long')
T_WAIT = wt(8, 'wait'); T_RIGHT = wt(8, 'right'); T_NOPE = wt(9, 'nope'); T_SLEPT = wt(9, 'slept')
T_HIGH = wt(10, 'high'); T_SHOOT = wt(10, 'pea'); T_70 = wt(11, '1970s'); T_WOULD = wt(12, 'would'); T_EPEA = wt(12, 'pea')
T_BALL = T_NOPE

NIGHT = (0.05, 0.07, 0.15); DAWN = (0.42, 0.40, 0.55); DAY = (0.70, 0.82, 0.95); ROOM = (0.20, 0.17, 0.15)
SKIN = (0.93, 0.78, 0.65); COAT = (0.28, 0.24, 0.22); SHAWL = (0.45, 0.18, 0.16)
LIT = (1.0, 0.82, 0.42); DARKWIN = (0.07, 0.09, 0.17)
def BG_FOR(t):
    n = shot_of(t)[1]; b = base(n)
    if b == 'clock': return ROOM
    if n == 'nope2': return DAY
    if b == 'late': return mix(NIGHT, DAWN, ss(st(11), en(11), t))
    return NIGHT
def SHADOW_FOR(n, t):
    b = base(n)
    if b == 'clock': return ((0, 0.8, -40), 2.5)
    if n == 'nope2': return ((0, 0.6, 40), 3)
    if b in ('notclose', 'street', 'hire') or n in ('door',): return ((0, 1.5, 0), 7)
    return ((0, 1.2, 0.3), 4.5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

# ---------------- people ----------------
def person(r, I, p, t, sc_=1.0, col=COAT, skin=SKIN, yaw=0.0, hands=None, cap=True, shawl=True, lie=False, nightcap=False, eyes_closed=False):
    Pm = M(T(*p), R((0, 1, 0), yaw), S(sc_))
    if lie: Pm = M(T(*p), R((0, 1, 0), yaw), R((0, 0, 1), math.pi/2), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.24, 0.55, 0.17)), col, spec=0.2))
    if shawl: I.append(it(r, 'rb', M(Pm, T(0, 0.98, 0), S(0.27, 0.13, 0.2)), SHAWL, spec=0.1))
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), skin, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.42, -0.04), S(0.185, 0.12, 0.17)), (0.35, 0.25, 0.18), spec=0.3))
    if cap:
        I.append(it(r, 'cyl', M(Pm, T(0, 1.47, 0.02), S(0.21, 0.07, 0.21)), (0.18, 0.17, 0.17)))
        I.append(it(r, 'box', M(Pm, T(0, 1.48, 0.2), S(0.24, 0.02, 0.1)), (0.18, 0.17, 0.17)))
    if nightcap:
        I.append(it(r, 'cyl', M(Pm, T(0, 1.42, 0), R((0, 0, 1), 0.5), S(0.16, 0.32, 0.16)), (0.92, 0.92, 0.95)))
        I.append(it(r, 'sph', M(Pm, T(-0.18, 1.72, 0), S(0.06)), (0.92, 0.92, 0.95)))
    for sx in (-0.065, 0.065):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.36, 0.17), S(0.025, 0.006 if eyes_closed else 0.025, 0.025)), (0.08, 0.08, 0.08)))
    I.append(it(r, 'box', M(Pm, T(0, 1.24, 0.18), S(0.08, 0.02, 0.02)), (0.5, 0.2, 0.2)))
    if hands is not None:
        for sh, hp in zip(((-0.24, 1.05, 0), (0.24, 1.05, 0)), hands):
            shw = (Pm @ np.array([*sh, 1.0], 'f4'))[:3] if False else np.array(p) + (R((0, 1, 0), yaw)[:3, :3] @ np.array(sh))*sc_
            I.append(it(r, 'cyl', seg(shw, hp, 0.045*sc_), col))
            I.append(it(r, 'sph', M(T(*hp), S(0.06*sc_)), skin, spec=0.2))

# ---------------- street ----------------
NH = 13
def house_x(k): return (k - 6)*1.5
WIN_UP = np.array([0.0, 2.15, 0.03])
def lit(k, fl, t):
    n = shot_of(t)[1]; b = base(n)
    rng = (k*7 + fl*3) % 5
    if b in ('hook', 'end'):
        if k == 6 and fl == 1: return t > (T_WIN + 0.25 if b == 'hook' else T_EPEA + 0.45)
        return False
    if b == 'job': return k == 6 and fl == 1
    if b == 'door': return k == 6 and fl == 0 and t > T_FRONT
    if b in ('notclose', 'street'):
        if k == 6: return True
        d = abs(k - 6)
        return t > T_NOT + 0.05 + d*0.13 + rng*0.03
    if b == 'stick': return k == 6 and fl == 1 and t > T_LONG
    if b == 'pea': return k == 6 and fl == 1 and t > T_SHOOT + 0.35
    if b == 'late': return (k == 6 and fl == 1 and t > T_70) or (rng == 0 and fl == 1)
    if b == 'nope': return rng == 1
    if b == 'hire': return False
    return False
def heads(k, t):
    b = base(shot_of(t)[1])
    if b not in ('street',) or k == 6: return 0.0
    d = abs(k - 6)
    return ss(T_WOKE + d*0.1, T_WOKE + d*0.1 + 0.25, t)

def street(r, I, t, dim=0.5):
    def D(c): return tuple(np.array(c)*dim)
    I.append(it(r, 'box', M(T(0, -0.05, 3.0), S(40, 0.1, 6.0)), D((0.30, 0.29, 0.30)), spec=0.15))
    for k in range(-14, 15):
        I.append(it(r, 'box', M(T(k*1.3, -0.0, 2.2 + (k % 2)*0.6), S(0.5, 0.02, 0.25)), D((0.36, 0.34, 0.34))))
    I.append(it(r, 'box', M(T(0, 0.04, 0.7), S(40, 0.08, 1.4)), D((0.55, 0.53, 0.5))))
    for k in range(NH):
        xc = house_x(k); hgt = 3.1 + 0.15*((k*5) % 3)
        brick = mix((0.55, 0.26, 0.18), (0.62, 0.34, 0.24), ((k*3) % 4)/4)
        I.append(it(r, 'box', M(T(xc, hgt/2, -0.6), S(1.47, hgt, 1.2)), D(brick), spec=0.05))
        I.append(it(r, 'box', M(T(xc, hgt + 0.08, -0.6), S(1.5, 0.16, 1.3)), D((0.22, 0.2, 0.22))))
        I.append(it(r, 'box', M(T(xc + 0.45, hgt + 0.35, -0.8), S(0.25, 0.5, 0.25)), D((0.45, 0.22, 0.16))))
        dc = [(0.12, 0.3, 0.2), (0.45, 0.1, 0.1), (0.1, 0.15, 0.35)][k % 3]
        jig = 0.0
        if base(shot_of(t)[1]) == 'door' and k == 6:
            for tb in (T_BANG, T_FRONT, T_DOORS):
                dd = t - tb
                if 0 <= dd < 0.25: jig = 0.025*math.sin(dd*90)*(1 - dd/0.25)
        I.append(it(r, 'box', M(T(xc - 0.38 + jig, 0.62, 0.02), S(0.46, 1.16, 0.08)), D(dc), spec=0.3))
        I.append(it(r, 'sph', M(T(xc - 0.22 + jig, 0.6, 0.08), S(0.035)), (0.8, 0.7, 0.3), spec=1.0))
        for fl, wp, ws in ((0, (xc + 0.3, 0.85), (0.48, 0.6)), (1, (xc, 2.15), (0.56, 0.66))):
            I.append(it(r, 'box', M(T(wp[0], wp[1], 0.01), S(ws[0] + 0.1, ws[1] + 0.1, 0.04)), D((0.85, 0.82, 0.75))))
            L_ = lit(k, fl, t)
            I.append(it(r, 'box', M(T(wp[0], wp[1], 0.03), S(*ws, 0.04)), LIT if L_ else DARKWIN, emis=0.9 if L_ else 0.0, spec=0.9))
            I.append(it(r, 'box', M(T(wp[0], wp[1], 0.055), S(0.03, ws[1], 0.02)), D((0.85, 0.82, 0.75))))
            I.append(it(r, 'box', M(T(wp[0], wp[1], 0.055), S(ws[0], 0.03, 0.02)), D((0.85, 0.82, 0.75))))
            if fl == 1:
                hu = heads(k, t)
                if hu > 0:
                    hp = (wp[0], wp[1] - 0.25 + 0.3*hu, 0.12)
                    I.append(it(r, 'sph', M(T(*hp), S(0.13)), SKIN, emis=0.15))
                    I.append(it(r, 'cyl', M(T(hp[0], hp[1] + 0.08, hp[2]), R((0, 0, 1), 0.5*(1 if k % 2 else -1)), S(0.11, 0.24, 0.11)), (0.95, 0.95, 0.97), emis=0.2))
                    I.append(it(r, 'box', M(T(hp[0], hp[1] + 0.03, hp[2] + 0.12), S(0.12, 0.02, 0.02)), (0.1, 0.1, 0.1)))
    # gas street lamp
    for lx in ((4.75 if base(shot_of(t)[1]) == 'hire' else 2.25), -4.75):
        I.append(it(r, 'cyl', M(T(lx, 0, 1.2), S(0.05, 2.5, 0.05)), (0.15, 0.15, 0.16), spec=0.6))
        I.append(it(r, 'box', M(T(lx, 2.6, 1.2), S(0.24, 0.3, 0.24)), (1.0, 0.85, 0.5), emis=1.0))
    # moon + factory
    I.append(it(r, 'sph', M(T(-6, 9, -22), S(1.1)), (0.95, 0.95, 0.85), emis=1.0, noshadow=True))
    I.append(it(r, 'box', M(T(7, 1.6, -9), S(5, 3.2, 3)), D((0.32, 0.27, 0.26))))
    I.append(it(r, 'cyl', M(T(8.6, 0, -8.5), S(0.45, 7.5, 0.45)), D((0.42, 0.26, 0.2))))
    for wx in range(5):
        I.append(it(r, 'box', M(T(5.2 + wx*0.9, 1.9, -7.48), S(0.5, 0.7, 0.03)), (1.0, 0.75, 0.35), emis=0.7))

# ---------------- props ----------------
def alarm_clock(r, I, C, sc_, t, ring=0.0, fall=0.0, spin=0.0):
    jx = ring*0.04*math.sin(t*70); rz = ring*0.12*math.sin(t*55) + fall*1.4
    B = M(T(C[0] + jx, C[1], C[2]), R((0, 0, 1), rz), S(sc_))
    I.append(it(r, 'cyl', M(B, R((1, 0, 0), math.pi/2), S(0.5, 0.25, 0.5), T(0, -0.5, 0)), (0.75, 0.12, 0.12), spec=0.8, shin=70))
    I.append(it(r, 'cyl', M(B, T(0, 0, 0.13), R((1, 0, 0), math.pi/2), S(0.42, 0.02, 0.42)), (0.97, 0.95, 0.88)))
    for k in range(12):
        a = k/12*2*math.pi
        I.append(it(r, 'box', M(B, T(0.35*math.sin(a), 0.35*math.cos(a), 0.15), S(0.03, 0.06, 0.01)), (0.1, 0.1, 0.1)))
    for L_, w_, sp in ((0.3, 0.035, 1.0), (0.22, 0.05, 1/12)):
        a = -(t*spin*sp)*2*math.pi + (0.4 if sp == 1 else 2.3)
        I.append(it(r, 'box', M(B, T(0, 0, 0.16), R((0, 0, 1), a), S(w_, L_, 0.01), T(0, 0.5, 0)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        bj = ring*0.05*math.sin(t*90 + sx)
        I.append(it(r, 'sph', M(B, T(sx*0.3 + bj, 0.52, 0), S(0.2, 0.2, 0.2)), (0.9, 0.78, 0.3), spec=1.0, shin=90))
        I.append(it(r, 'cyl', M(B, T(sx*0.3, -0.62, 0), S(0.05, 0.2, 0.05)), (0.2, 0.2, 0.2)))
    I.append(it(r, 'box', M(B, T(ring*0.12*math.sin(t*90), 0.62, 0), S(0.04, 0.2, 0.04)), (0.2, 0.2, 0.2)))

def ku_pose(t):
    """knocker-upper position + world hands + pole/tube tip"""
    b = base(shot_of(t)[1])
    p = np.array([0.95, 0.0, 0.95]); yaw = -2.45
    return p, yaw

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'clock':
        Z = -40.0
        I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.35, 0.25, 0.18)))
        I.append(it(r, 'box', M(T(0, 2.5, Z - 1.5), S(20, 5, 0.2)), (0.45, 0.38, 0.3)))
        I.append(it(r, 'box', M(T(0, 0.6, Z), S(2.2, 0.08, 1.0)), (0.42, 0.28, 0.16), spec=0.3))
        for sx in (-1, 1):
            I.append(it(r, 'box', M(T(sx*1.0, 0.3, Z), S(0.07, 0.6, 0.8)), (0.32, 0.2, 0.12)))
        I.append(it(r, 'cyl', M(T(-0.8, 0.64, Z + 0.2), S(0.07, 0.35, 0.07)), (0.95, 0.92, 0.82)))
        I.append(it(r, 'sph', M(T(-0.8, 1.05 + 0.01*math.sin(t*30), Z + 0.2), S(0.05, 0.09, 0.05)), (1.0, 0.75, 0.3), emis=1.0))
        ring = 1.0 if n == 'clock' else 0.0
        fall = ss(T_UNREL + 0.15, T_UNREL + 0.45, t) if n == 'clock2' else (1.0 if n == 'clock3' else 0.0)
        spin = 0.3 if n == 'clock' else (6.0 if n == 'clock2' else 0.0)
        alarm_clock(r, I, (0, 1.32 - 0.35*fall, Z + 0.1), 1.0, t, ring=ring, fall=fall, spin=spin)
        if n == 'clock3':
            # spring popped out
            u = eob((t - SHOT_T[NAMES.index('clock3')])/0.3)
            for j in range(10):
                a_ = j*0.9
                I.append(it(r, 'sph', M(T(0.55 + 0.25*u*math.cos(a_), 0.95 + 0.05*j*u, Z + 0.3 + 0.25*u*math.sin(a_)), S(0.035)), (0.75, 0.75, 0.78), spec=1.0))
        return I
    if n == 'nope2':
        Z = 40.0
        I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.45, 0.32, 0.22)))
        I.append(it(r, 'box', M(T(0, 2.5, Z - 1.2), S(20, 5, 0.2)), (0.75, 0.68, 0.55)))
        I.append(it(r, 'box', M(T(0.3, 1.7, Z - 1.08), S(1.2, 1.0, 0.04)), (0.75, 0.88, 1.0), emis=0.9))
        I.append(it(r, 'sph', M(T(0.55, 1.95, Z - 1.06), S(0.22, 0.22, 0.02)), (1.0, 0.9, 0.35), emis=1.0))
        I.append(it(r, 'box', M(T(0, 0.3, Z), S(1.9, 0.3, 0.9)), (0.45, 0.3, 0.18)))
        I.append(it(r, 'box', M(T(0, 0.5, Z), S(1.8, 0.14, 0.85)), (0.92, 0.92, 0.95)))
        I.append(it(r, 'box', M(T(0.5, 0.66, Z + 0.02), S(0.9, 0.12, 0.87)), (0.55, 0.3, 0.3)))
        I.append(it(r, 'rb', M(T(-0.72, 0.62, Z), S(0.22, 0.08, 0.3)), (1, 1, 1)))
        person(r, I, (0.75, 0.62, Z), t, sc_=0.9, yaw=0.0, lie=True, cap=False, shawl=False, nightcap=True, eyes_closed=True)
        return I
    street(r, I, t, dim=0.62 if bn == 'late' else 0.5)
    # ---- knocker-upper figure ----
    p0 = np.array([0.95, 0.0, 0.95]); yaw = -2.45
    hands = None; tool = None
    if bn in ('hook', 'end', 'pea'):
        # pea shooter at the mouth aimed at the upper window
        head = p0 + np.array([0, 1.32, 0])
        tgt = np.array([0.0, 2.15, 0.06])
        dv = (tgt - head)/np.linalg.norm(tgt - head)
        mouth = head + dv*0.2
        hands = [mouth + dv*0.12 + np.array([0, -0.03, 0.03]), mouth + dv*0.3 + np.array([0, -0.02, -0.03])]
        I.append(it(r, 'cyl', seg(mouth, mouth + dv*0.5, 0.03), (0.35, 0.25, 0.12), spec=0.3))
        tshots = {'hook': [-0.05, T_PEAS - 0.25, T_WIN - 0.15], 'end': [T_EPEA - 0.25, T_EPEA + 0.05], 'pea': [T_SHOOT - 0.2, T_SHOOT + 0.1]}[bn]
        for ts in tshots:
            u = (t - ts)/0.35
            if 0 <= u <= 1:
                p = lerp(mouth + dv*0.5, tgt, u)
                I.append(it(r, 'sph', M(T(*p), S(0.075)), (0.35, 0.85, 0.25), emis=0.45))
            elif 1 < u < 2.2:
                v = u - 1
                p = tgt + np.array([0.15*v, 0.25*v - 0.9*v*v, 0.35*v])
                I.append(it(r, 'sph', M(T(*p), S(0.075)), (0.35, 0.85, 0.25), emis=0.45))
    elif bn in ('stick', 'late', 'nope'):
        tap = 0.0
        if bn == 'stick' and t > T_TAPPED: tap = abs(math.sin((t - T_TAPPED)*16))
        if bn == 'late': tap = abs(math.sin(t*14))
        if bn == 'nope':
            p0 = np.array([0.95 - (t - st(9))*0.6, 0.0, 0.95]); yaw = -1.6
            hands = [p0 + np.array([-0.1, 1.15, 0.15]), p0 + np.array([0.1, 1.0, 0.18])]
            I.append(it(r, 'cyl', seg(hands[0] + np.array([0.9, -0.7, 0]), hands[0] + np.array([-1.0, 0.9, 0]), 0.022), (0.55, 0.42, 0.25)))
        else:
            tip = np.array([0.0, 2.2, 0.06 + 0.07*tap])
            hold = p0 + np.array([-0.15, 1.1, -0.15])
            dv = (tip - hold)/np.linalg.norm(tip - hold)
            hands = [hold, hold + dv*0.3]
            I.append(it(r, 'cyl', seg(hold - dv*0.4, tip, 0.022), (0.55, 0.42, 0.25)))
            for j in range(4):
                I.append(it(r, 'cyl', seg(tip - dv*0.02 + np.array([0.01*j - 0.015, 0, 0]), tip - dv*0.02 + np.array([0.01*j - 0.015, -0.16, 0.01]), 0.006), (0.7, 0.7, 0.72)))
    elif bn == 'door':
        p0 = np.array([0.3, 0.0, 0.62]); yaw = -2.33
        sw = 0.0
        for tb in (T_BANG, T_FRONT, T_DOORS):
            dd = t - tb + 0.12
            if 0 <= dd < 0.3: sw = max(sw, math.sin(dd/0.3*math.pi))
        hands = [np.array(lerp((0.05, 1.3, 0.45), (-0.3, 1.0, 0.13), sw)), p0 + np.array([0.15, 0.85, 0.12])]
    elif bn in ('wait',):
        p0 = np.array([0.95, 0.0, 0.95]); yaw = 0.35
        hands = [p0 + np.array([-0.2, 1.3, 0.25]), p0 + np.array([0.3, 0.85, 0.05])]
        I.append(it(r, 'cyl', seg(p0 + np.array([0.3, 0.05, 0.08]), p0 + np.array([0.3, 2.6, 0.0]), 0.022), (0.55, 0.42, 0.25)))
    elif bn == 'job':
        p0 = np.array([0.95, 0.0, 0.95]); yaw = 0.4
        hands = [p0 + np.array([-0.3, 1.0, 0.2]), p0 + np.array([0.3, 0.85, 0.05])]
        u = eob((t - T_JOB + 0.05)/0.35)
        alarm_clock(r, I, (1.85, 1.75, 1.1), 0.55*u + 0.01, t, ring=1.0 if t > T_ALARM else 0.3, spin=0.5)
    elif bn == 'hire':
        p0 = np.array([3.5 - (t - st(3))*0.75, 0.0, 0.85]); yaw = -1.57
        bob = 0.03*abs(math.sin(t*7))
        p0 = p0 + np.array([0, bob, 0])
        hands = [p0 + np.array([0.0, 1.1, 0.1]), p0 + np.array([0.05, 0.85, -0.15])]
        I.append(it(r, 'cyl', seg(p0 + np.array([0.8, 0.6, 0.1]), p0 + np.array([-0.9, 2.2, 0.1]), 0.022), (0.55, 0.42, 0.25)))
    elif bn in ('notclose', 'street'):
        p0 = np.array([0.15, 0.0, 0.8]); yaw = 0.2
        hands = [p0 + np.array([-0.3, 1.45, 0.1]), p0 + np.array([0.3, 1.45, 0.1])] if bn == 'street' else [p0 + np.array([-0.3, 0.8, 0.05]), p0 + np.array([0.3, 0.8, 0.05])]
    person(r, I, tuple(p0), t, sc_=1.0, yaw=yaw, hands=hands)
    if bn == 'notclose' and t > T_NOT - 0.05:
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 1.6, 1.6), R((0, 0, 1), sgn*0.785), S(1.4*sc2, 0.16*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    if bn == 'late':
        # a boxy 1970s car parked at the kerb
        C0 = np.array([-2.2, 0, 1.9])
        I.append(it(r, 'box', M(T(*(C0 + [0, 0.42, 0])), S(1.9, 0.38, 0.8)), (0.75, 0.55, 0.15), spec=0.7))
        I.append(it(r, 'box', M(T(*(C0 + [-0.1, 0.76, 0])), S(1.0, 0.32, 0.74)), (0.55, 0.7, 0.8), spec=1.0, alpha=0.85, order=1, center=tuple(C0 + [0, 0.8, 0])))
        for sx in (-0.62, 0.62):
            for sz in (-0.4, 0.4):
                I.append(it(r, 'cyl', M(T(*(C0 + [sx, 0.2, sz])), R((1, 0, 0), math.pi/2), S(0.2, 0.1, 0.2), T(0, -0.5, 0)), (0.08, 0.08, 0.09)))
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((1500, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('hire', 'notclose', 'street', 'hook', 'end', 'late', 'nope', 'wait', 'stick', 'pea', 'door', 'job'):
        src = np.array([8.6, 7.5, -8.5])
        for kk in range(90):
            sd = PS[kk]
            u = (t*0.25 + sd[0]) % 1.0
            p = src + np.array([u*3.5 + (sd[1] - 0.5)*0.8*u, u*2.5, (sd[2] - 0.5)*u])
            g_ = 0.22 + 0.1*sd[3]
            out.append([p[0], p[1], p[2], 0.25 + 0.6*u, g_, g_, g_ + 0.02])
    if bn == 'door':
        for tb in (T_BANG, T_FRONT, T_DOORS):
            dd = t - tb
            if 0 <= dd < 0.5:
                for kk in range(30):
                    sd = PS[200 + kk]
                    p = np.array([-0.38 + (sd[0] - 0.5)*0.5, 0.6 + (sd[1] - 0.5)*1.0, 0.1 + dd*1.2*sd[2]])
                    out.append([p[0], p[1] - dd*dd, p[2], 0.02*(1 - dd*2), 0.6, 0.55, 0.5])
    if n == 'nope2':
        Z = 40.0
        for kk in range(3):
            u = (t*0.6 + kk/3) % 1.0
            out.append([-0.5 + u*0.4, 0.95 + u*0.8, Z + 0.2, 0.025 + 0.03*u, 0.95, 0.95, 1.0])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(win=np.array([0.0, 2.15, 0.05]), door=np.array([-0.38, 1.0, 0.05]), ku=np.array([0.95, 1.5, 0.95]),
                clock=np.array([0.0, 1.32, -39.9]), tube=np.array([0.75, 1.55, 0.8]), sun=np.array([0.55, 1.95, 38.94]))

IMPACTS = sorted([(0.2, 1.0), (T_WIN + 0.2, 0.8), (T_ALARM, 0.8), (T_PRICEY, 0.6), (T_UNREL + 0.4, 0.9), (T_KU, 0.8),
                  (T_BANG, 0.8), (T_FRONT, 0.7), (T_DOORS, 0.8), (T_NOT, 0.9), (T_WOKE, 0.7), (T_NOPE, 1.0),
                  (T_SHOOT + 0.3, 0.8), (T_70, 1.0), (T_EPEA + 0.4, 0.8)])
GLITCH = [T_NOT, T_WAIT, T_70 - 0.05]

C = {
 'hook': [((-1.6, 1.2, 3.6), (0.75, 1.6, 0.6), 50), ((-1.3, 1.25, 3.3), (0.7, 1.65, 0.6), 46)],
 'hook2': [((-0.7, 1.75, 1.7), (0.05, 2.1, 0.1), 40), ((-0.6, 1.8, 1.5), (0.05, 2.12, 0.1), 36)],
 'job': [((2.2, 1.6, 4.4), (1.3, 1.4, 0.9), 42), ((2.0, 1.55, 4.0), (1.4, 1.5, 0.9), 38)],
 'clock': [((0.6, 1.6, -37.0), (0, 1.3, -40), 40), ((0.3, 1.5, -37.4), (0, 1.3, -40), 36)],
 'clock2': [((-0.5, 1.4, -37.6), (0, 1.2, -40), 38), ((-0.4, 1.3, -37.8), (0, 1.1, -40), 36)],
 'clock3': [((1.0, 1.4, -37.6), (0.1, 0.95, -40), 40), ((0.8, 1.3, -37.8), (0.2, 0.95, -40), 38)],
 'hire': [((1.0, 2.6, 8.5), (1.5, 2.2, -1), 52), ((0.6, 2.4, 8.0), (1.0, 2.0, -1), 50)],
 'hire2': [((1.6, 1.4, 3.8), (1.8, 1.2, 0.85), 40), ((1.5, 1.35, 3.5), (1.6, 1.25, 0.85), 38)],
 'door': [((-1.6, 1.4, 3.0), (-0.1, 1.0, 0.3), 46), ((-1.4, 1.35, 2.7), (-0.15, 1.0, 0.3), 44)],
 'door2': [((-1.2, 1.2, 1.9), (-0.2, 1.0, 0.25), 42), ((-1.1, 1.15, 1.7), (-0.25, 1.0, 0.25), 40)],
 'notclose': [((0, 2.4, 8.0), (0, 1.8, 0), 50), ((0, 2.3, 7.4), (0, 1.8, 0), 48)],
 'notclose2': [((0, 2.2, 9.5), (0, 1.8, 0), 56), ((0, 2.1, 9.0), (0, 1.8, 0), 56)],
 'street': [((-1.5, 1.4, 4.6), (-2.0, 2.0, 0), 46), ((-2.6, 1.4, 4.2), (-3.0, 2.0, 0), 44)],
 'stick': [((2.6, 1.1, 3.6), (0.4, 1.7, 0.3), 46), ((2.4, 1.2, 3.3), (0.3, 1.8, 0.3), 42)],
 'stick2': [((1.3, 1.9, 1.9), (0.0, 2.1, 0.1), 40), ((1.1, 2.0, 1.7), (0.0, 2.15, 0.1), 36)],
 'wait': [((1.6, 1.4, 3.4), (0.95, 1.4, 0.95), 40), ((1.4, 1.4, 3.1), (0.95, 1.4, 0.95), 36)],
 'wait2': [((0.6, 1.5, 3.0), (0.95, 1.6, 0.95), 38), ((0.7, 1.5, 2.7), (0.95, 1.6, 0.95), 34)],
 'nope': [((1.5, 1.4, 4.4), (0.2, 1.3, 0.9), 46), ((1.0, 1.4, 4.2), (-0.3, 1.3, 0.9), 44)],
 'nope2': [((0.7, 2.3, 43.4), (0, 0.8, 40), 48), ((0.5, 2.2, 43.1), (0, 0.8, 40), 44)],
 'pea': [((-1.4, 0.45, 3.0), (0.3, 1.9, 0.4), 54), ((-1.2, 0.5, 2.8), (0.3, 2.0, 0.4), 50)],
 'pea2': [((0.9, 2.3, 1.5), (0.05, 2.1, 0.1), 38), ((0.8, 2.3, 1.35), (0.05, 2.15, 0.1), 34)],
 'late': [((-0.6, 1.6, 6.0), (-0.6, 1.4, 0.5), 50), ((-0.2, 1.5, 5.4), (-0.3, 1.5, 0.5), 46)],
 'late2': [((1.8, 1.2, 4.0), (0.2, 1.8, 0.3), 46), ((1.6, 1.25, 3.6), (0.2, 1.85, 0.3), 42)],
 'end': [((-1.3, 1.25, 3.3), (0.7, 1.65, 0.6), 46), ((-1.6, 1.2, 3.6), (0.75, 1.6, 0.6), 50)],
 'end2': [((-0.6, 1.8, 1.5), (0.05, 2.12, 0.1), 36), ((-1.6, 1.2, 3.6), (0.75, 1.6, 0.6), 50)],
}
PULL = {'stick': 1.5, 'job': 1.35, 'wait': 1.3, 'wait2': 1.25, 'hire2': 1.35, 'nope': 1.4, 'late2': 1.4, 'door': 1.3, 'door2': 1.4}
for _k, _v in PULL.items():
    C[_k] = [(tuple(np.array(tg) + (np.array(e) - np.array(tg))*_v), tg, f) for (e, tg, f) in C[_k]]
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
    if base(n) == 'clock' and n == 'clock': sh = max(sh, 0.02)
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
