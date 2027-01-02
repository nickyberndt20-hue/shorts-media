"""The internet lied to you about rice: rice is a poor way to dry a wet phone. Gazelle 2014 sponge test (100 g each, 24 h):
open air 7.6 mL removed, uncooked white rice 4.0 mL (last of the drying agents). Apple support (Feb 2024): don't put your iPhone in a bag of
rice, small particles of rice could damage it; tap it connector-down, let it dry in open air.
Sets: bowl (phone stuck in a bowl of rice, drops still leaking), feed (person with phone, posts with hearts rising), test (3 sponges: rice,
open plate, sealed box), cups (two glass cylinders filling with the water each method pulled out), port (close-up of the charging port,
rice bits flying in).
Hidden loop detail: in the first shot a tiny water drop already leaks out of the phone's port while it sits in the rice."""
import kit
from kit import *
K0 = ((0.55, 1.05, 2.25), (0.0, 0.55, 0.0), 44)
K1 = ((0.5, 1.0, 2.0), (0.0, 0.55, 0.0), 42)
SPEC = [
 (0, None, 'bowl', K0, K1),
 (0, 'about', 'bowl', ((-0.35, 0.95, 1.55), (0.0, 0.5, 0.0), 44), ((-0.32, 0.92, 1.4), (0.0, 0.5, 0.0), 42)),
 (1, None, 'bowl', ((1.05, 0.8, 1.85), (0.0, 0.52, 0.0), 46), ((0.95, 0.78, 1.65), (0.0, 0.52, 0.0), 44)),
 (1, 'drying', 'bowl', ((0.65, 0.8, 1.6), (0.0, 0.42, 0.0), 44), ((0.6, 0.78, 1.45), (0.0, 0.42, 0.0), 42)),
 (2, None, 'feed', ((0.0, 1.6, 3.6), (0.0, 1.5, 0.0), 50), ((0.0, 1.6, 3.2), (0.0, 1.55, 0.0), 48)),
 (2, 'swore', 'feed', ((0.9, 1.9, 2.2), (0.0, 1.9, 0.0), 50), ((0.8, 1.9, 2.0), (0.0, 1.95, 0.0), 46)),
 (3, None, 'test', ((0.0, 1.7, 3.9), (0.0, 0.3, 0.0), 50), ((0.0, 1.6, 3.6), (0.0, 0.3, 0.0), 48)),
 (3, 'sponges', 'test', ((-0.6, 0.95, 1.5), (-0.78, 0.3, 0.0), 46), ((-0.63, 0.9, 1.35), (-0.78, 0.3, 0.0), 44)),
 (4, None, 'test', ((-0.2, 1.2, 2.3), (-0.6, 0.35, 0.0), 48), ((-0.3, 1.15, 2.1), (-0.7, 0.35, 0.0), 46)),
 (4, 'most', 'test', ((-0.78, 0.85, 1.35), (-0.78, 0.4, 0.0), 46), ((-0.78, 0.83, 1.2), (-0.78, 0.4, 0.0), 44)),
 (5, None, 'test', ((-0.72, 0.65, 0.95), (-0.78, 0.35, 0.0), 44), ((-0.72, 0.63, 0.85), (-0.78, 0.35, 0.0), 40)),
 (6, None, 'cups', ((0.0, 1.5, 4.4), (0.0, 0.8, 0.0), 48), ((0.0, 1.45, 4.1), (0.0, 0.8, 0.0), 46)),
 (6, 'open', 'cups', ((0.5, 1.4, 3.6), (0.0, 0.8, 0.0), 48), ((0.45, 1.4, 3.4), (0.0, 0.8, 0.0), 46)),
 (6, 'twice', 'cups', ((0.0, 1.2, 3.5), (0.0, 0.8, 0.0), 50), ((0.0, 1.2, 3.3), (0.0, 0.8, 0.0), 48)),
 (7, None, 'port', ((0.0, 1.1, 1.6), (0.0, 0.07, 0.0), 46), ((0.0, 1.05, 1.45), (0.0, 0.07, 0.0), 44)),
 (7, 'rice', 'port', ((0.25, 0.5, 0.95), (0.0, 0.07, 0.3), 44), ((0.22, 0.47, 0.85), (0.0, 0.07, 0.3), 42)),
 (8, None, 'bowl', ((-0.9, 1.2, 2.0), (0.0, 0.5, 0.0), 48), ((-0.8, 1.15, 1.8), (0.0, 0.5, 0.0), 46)),
 (9, None, 'bowl', ((1.2, 1.3, 2.6), (0.0, 0.55, 0.0), 48), K1),
 (9, 'hoped', 'bowl', K1, K0),
]
NAMES, SHOT_T, JWIN, C, SETOF, SOF = build_shots(SPEC)
def vis(t):
    for a, b in JWIN:
        if a <= t < b: return b
    return t
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
BGS = dict(bowl=(0.32, 0.36, 0.42), feed=(0.18, 0.2, 0.3), test=(0.3, 0.34, 0.4), cups=(0.12, 0.14, 0.2), port=(0.1, 0.1, 0.14))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.3, 0.3, 0.35))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 4.0)
FOG = (20.0, 80.0)
T_TERR = wt(1, 'terrible'); T_SWORE = wt(2, 'swore'); T_TEST = wt(3, 'test'); T_MOST = wt(4, 'most'); T_RIGHT = wt(5, 0)
T_NOPE = wt(6, 'nope'); T_TWICE = wt(6, 'twice'); T_WARN = wt(7, 'warn'); T_BITS = wt(7, 'bits')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(0.5*u + .01, 0.07, 0.02)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
RICE = (0.96, 0.95, 0.9); BOWL = (0.2, 0.42, 0.62); WATER = (0.3, 0.6, 1.0); SPONGE = (1.0, 0.82, 0.2); PHONE = (0.1, 0.1, 0.12)
SCREEN = (0.25, 0.55, 0.95); TABLE = (0.55, 0.36, 0.2)
def table(r, I, w=6.0): box(r, I, (0, -0.05, 0), (w, 0.1, 3.0), TABLE, spec=0.3); box(r, I, (0, 1.5, -1.6), (w, 3.2, 0.1), (0.75, 0.78, 0.8))
def phone(r, I, Pm, glow=1.0, port=True):
    I.append(it(r, 'rb', M(Pm, S(0.17, 0.35, 0.022)), PHONE, spec=1.2))
    I.append(it(r, 'box', M(Pm, T(0, 0.0, 0.021), S(0.3, 0.64, 0.004)), SCREEN, emis=0.9*glow, spec=1.5))
    sph(r, I, wp(Pm, (0, 0.28, 0.024)), 0.012, BLACK)
    if port: I.append(it(r, 'box', M(Pm, T(0, -0.35, 0), S(0.06, 0.02, 0.018)), BLACK))
def grains(r, I, c, rad, n, y, base=0, sc=1.0):
    for j in range(n):
        a = RNG[base + j]; th = a[0]*6.283; q = rad*math.sqrt(a[1])
        I.append(it(r, 'sph', M(T(c[0] + q*math.cos(th), y + 0.02*a[2] - 0.05*(q/rad)**2, c[2] + q*math.sin(th)), RY(a[3]*6.3), RZ(0.4*a[4]), S(0.022*sc, 0.009*sc, 0.009*sc)), RICE, spec=0.5))
PH = M(T(0.0, 0.5, 0.0), RX(-0.18), RZ(0.12))
def bowl(r, I, t, s):
    table(r, I)
    I.append(it(r, 'cyl', M(T(0, 0.0, 0), S(0.55, 0.34, 0.55)), BOWL, spec=0.9))
    I.append(it(r, 'sph', M(T(0, 0.33, 0), S(0.52, 0.09, 0.52)), RICE, spec=0.3))
    grains(r, I, (0, 0, 0), 0.5, 90, 0.41)
    phone(r, I, PH, glow=0.6 + 0.4*math.sin(t*3)**2)
    # drops leaking out of the port / sliding down (the rice does not pull them out)
    for j in range(4):
        u = (t*0.9 + j*0.25) % 1.0
        p = wp(PH, (0.08*(j - 1.5), 0.3 - 0.55*u, 0.03)); sph(r, I, p, 0.018, WATER, emis=0.4, spec=1.5)
    if s == 1 and t < wt(1, 'drying') - 0.06:
        redx(r, I, (0.0, 0.85, 0.2), pop(t, vis(T_TERR)), 0.6)
    for sx in (-1, 1): box(r, I, (sx*1.2, 0.02, 0.4), (0.3, 0.04, 0.2), (0.9, 0.9, 0.92))   # napkins
def feed(r, I, t, s):
    box(r, I, (0, -0.05, 0), (10, 0.1, 6), (0.35, 0.3, 0.3)); box(r, I, (0, 2.5, -2.0), (10, 5, 0.1), (0.25, 0.3, 0.45))
    Pm = M(T(-0.15, 0, 0.3), RY(0.2))
    hand = wp(Pm, (0.25, 1.25, 0.38))
    person(r, I, Pm, t, coat=(0.75, 0.25, 0.2), legs=(0.2, 0.2, 0.3), hair=(0.2, 0.12, 0.08), jaw=0.6 if s == 5 else 0.2,
           hands=(hand, wp(Pm, (-0.3, 1.0, 0.2))))
    phone(r, I, M(T(*hand), T(0, 0.12, 0.04), RX(-0.3), S(0.6)))
    n = int(10*ss(st(2) - 0.1, T_SWORE + 0.4, t))
    for k in range(n):
        a = RNG[300 + k]; u = ((t - st(2))*0.35 + a[0]) % 1.0
        x = -1.5 + 3.0*a[1]; y = 1.0 + 2.2*u; z = -0.6 - 0.6*a[2]
        box(r, I, (x, y, z), (0.55, 0.32, 0.03), WHITE, emis=0.3)
        box(r, I, (x - 0.1, y + 0.05, z + 0.02), (0.28, 0.05, 0.01), SCREEN, emis=0.4)
        sph(r, I, (x + 0.17, y - 0.06, z + 0.03), 0.045, RED, emis=0.6)
def sponge(r, I, c, wet=1.0, sq=1.0):
    col = mix(SPONGE, (0.75, 0.55, 0.1), wet)
    box(r, I, c, (0.3, 0.14*sq, 0.22), col, spec=0.2)
    for j in range(6):
        a = RNG[900 + j]; sph(r, I, (c[0] - 0.13 + 0.26*a[0], c[1] + 0.081*sq, c[2] - 0.09 + 0.18*a[1]), 0.02, (0.6, 0.45, 0.1))
    if wet > 0.3:
        for j in range(2):
            u = (kit.SENTS[0]['t0'] + j*0.5 + RNG[950 + j][0]) % 1.0
XR, XB = -0.78, 0.78
def test(r, I, t, s):
    table(r, I)
    # rice bowl with a sponge half buried
    I.append(it(r, 'cyl', M(T(XR, 0.0, 0), S(0.33, 0.3, 0.33)), BOWL, spec=0.9))
    I.append(it(r, 'sph', M(T(XR, 0.29, 0), S(0.31, 0.07, 0.31)), RICE))
    grains(r, I, (XR, 0, 0), 0.29, 40, 0.35, base=200)
    sponge(r, I, (XR, 0.36, 0.0), wet=1.0)
    # open-air plate
    I.append(it(r, 'cyl', M(T(0, 0.0, 0), S(0.3, 0.04, 0.3)), WHITE, spec=0.8))
    sponge(r, I, (0.0, 0.12, 0.0), wet=0.6)
    # sealed clear box
    box(r, I, (XB, 0.2, 0), (0.44, 0.36, 0.4), (0.8, 0.9, 1.0), alpha=0.3, order=5, spec=1.5)
    sponge(r, I, (XB, 0.09, 0.0), wet=1.0)
    for j in range(3):   # drips on every sponge
        for cx in (XR, 0.0, XB):
            u = (t*1.2 + j*0.33 + cx) % 1.0
            sph(r, I, (cx - 0.1 + 0.1*j, 0.3 - 0.25*u + (0.25 if cx < -0.5 else 0.0), 0.13), 0.015, WATER, emis=0.4)
    if s in (4, 5):   # the wrong guess: rice gets a golden crown
        u = pop(t, vis(T_MOST) if s == 4 else st(5) - 0.5)
        q = np.array([XR, 0.62 + 0.05*math.sin(t*6), 0.0])
        if u > 0.01:
            I.append(it(r, 'cyl', M(T(*q), S(0.14*u, 0.08*u, 0.14*u)), GOLD, emis=0.8, spec=1.5))
            for k in range(5):
                a = k*1.257; spike(r, I, q + [0.12*u*math.cos(a), 0.08*u, 0.12*u*math.sin(a)], q + [0.12*u*math.cos(a), 0.17*u, 0.12*u*math.sin(a)], 0.03*u, GOLD, emis=0.8)
CY = 1.5

def cups(r, I, t, s):
    table(r, I)
    for cx, lvl, col in ((-0.5, 4.0/7.6, WATER), (0.5, 1.0, WATER)):
        u = ss(st(6) - 0.1, T_TWICE + 0.3, t) if s == 6 else 1.0
        h = 1.3*lvl*u
        I.append(it(r, 'cyl', M(T(cx, 0.0, 0), S(0.26, CY, 0.26)), (0.85, 0.92, 1.0), alpha=0.25, order=6, spec=2.0))
        if h > 0.01: I.append(it(r, 'cyl', M(T(cx, 0.0, 0), S(0.24, h, 0.24)), col, emis=0.35, spec=1.4))
        for k in range(1, 8): box(r, I, (cx + 0.2, 0.19*k, 0.24), (0.08, 0.012, 0.01), WHITE, emis=0.5)
    # what each cup stands for: a little rice heap and a fan-shaped "air" swirl
    I.append(it(r, 'sph', M(T(-0.5, 0.05, 0.55), S(0.2, 0.06, 0.12)), RICE)); grains(r, I, (-0.5, 0, 0.55), 0.16, 20, 0.1, base=600)
    for k in range(3):
        a = t*2.0 + k*2.09; sph(r, I, (0.5 + 0.15*math.cos(a), 0.12, 0.55 + 0.08*math.sin(a)), 0.03, (0.8, 0.95, 1.0), emis=0.8)
    if s == 6: redx(r, I, (-0.5, 1.75, 0.1), pop(t, T_NOPE) * (1 - ss(wt(6, 'open'), wt(6, 'open') + 0.2, t)), 1.0)
def port(r, I, t, s):
    box(r, I, (0, -0.05, 0), (6, 0.1, 4), TABLE, spec=0.3)
    Pm = M(T(0, 0.1, -0.2), RX(-math.pi/2 + 0.15), S(1.6))   # phone lying on its back, bottom edge toward the camera
    Q = M(T(0, 0.02, 0.35), RX(XR))
    I.append(it(r, 'rb', M(T(0, 0.07, -0.25), S(0.3, 0.035, 0.58)), PHONE, spec=1.2))
    box(r, I, (0, 0.105, -0.25), (0.52, 0.004, 1.0), SCREEN, emis=0.5)
    box(r, I, (0, 0.07, 0.335), (0.16, 0.04, 0.02), BLACK)          # port
    hot = ss(T_BITS, T_BITS + 0.4, t) if s == 7 else 0.0
    sph(r, I, (0, 0.07, 0.34), (0.08, 0.025, 0.01), (1.0, 0.2, 0.1), emis=2.0*hot*(0.6 + 0.4*math.sin(t*20)))
    for j in range(14):     # rice bits flying into the port
        a = RNG[700 + j]; u = ((t - st(7))*0.9 + a[0]) % 1.0
        p0 = np.array([-0.5 + a[1], 0.4 + 0.3*a[2], 0.9]); p1 = np.array([0.0, 0.07, 0.34])
        p = lerp(p0, p1, u) + [0, 0.15*math.sin(u*math.pi), 0]
        I.append(it(r, 'sph', M(T(*p), RY(a[3]*6 + t*4), S(0.03, 0.012, 0.012)), RICE))
    for j in range(5): I.append(it(r, 'sph', M(T(-0.03 + 0.015*j, 0.07, 0.345), RY(j), S(0.025, 0.011, 0.011)), RICE))
SETF = dict(bowl=bowl, feed=feed, test=test, cups=cups, port=port)
def arrows(t): return []
def particles(t):
    out = []
    n = shot_of(t)[1]; S_ = SETOF[n]
    if S_ == 'port' and t > T_BITS:
        for j in range(30):
            a = RNG[1200 + j]; u = ((t - T_BITS)*2 + a[0]) % 1
            out.append([-0.05 + 0.1*a[1], 0.08 + 0.2*u, 0.36 + 0.1*u*a[2], 0.01*(1 - u), 1.0, 0.6, 0.2])
    burst(out, t, T_NOPE, (0.5, 1.4, 0), 3800, 80, (0.5, 0.8, 1.0), 0.6, 1.5, 0.03)
    burst(out, t, vis(T_SWORE), (0.0, 2.2, 0), 2400, 60, (1.0, 0.3, 0.35), 0.6, 1.8, 0.03)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(phone=wp(PH, (0, 0.15, 0.03)), drops=wp(PH, (0.08, 0.02, 0.03)), rice_sp=np.array([XR, 0.44, 0.0]), air_sp=np.array([0.0, 0.2, 0.0]),
                box_sp=np.array([XB, 0.42, 0.0]), cup_r=np.array([-0.5, 1.3*4.0/7.6, 0.25]), cup_a=np.array([0.5, 1.3, 0.25]),
                port=np.array([0.0, 0.07, 0.34]), bowl=np.array([0.0, 0.42, 0.3]))
IMPACTS = [(0.05, 1.0), (wt(0, 'rice'), 0.9), (T_TERR, 0.9), (wt(1, 'drying'), 0.6), (T_SWORE, 0.8), (T_TEST, 0.6), (wt(3, 'sponges'), 0.7),
           (T_MOST, 0.8), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, 'open'), 0.6), (T_TWICE, 0.9), (T_WARN, 0.6), (T_BITS, 0.9),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_NOPE, T_BITS]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
