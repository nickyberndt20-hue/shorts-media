"""School lied to you about the Great Wall: you can't see it from space with your eyes. A 1932 Ripley's cartoon spread the claim (even
'from the Moon'); most of the wall is under ~6 m wide (about a road), from orbit that's like a garden hose seen from ~half a km;
China's first astronaut Yang Liwei (2003) said he could not see it.
Sets: orbit (Earth curve, space station, astronaut floating, tiny wall line), cartoon (1932 newspaper panel), wall (wall on green hills with a
car on top for width), field (football field with a garden hose at the far end).
Hidden loop detail: in the first shot the wall line on the Earth is there but almost invisible (a thin brown thread on brown land)."""
import kit
from kit import *
K0 = ((3.2, 2.4, 6.4), (0.0, 0.2, 0.0), 56)
K1 = ((2.9, 2.3, 5.8), (0.0, 0.2, 0.0), 54)
SPEC = [
 (0, None, 'orbit', K0, K1),
 (0, 'about', 'orbit', ((0.4, 0.2, 1.8), (-1.5, -7.3, -5.4), 40), ((0.3, -0.5, 1.2), (-1.5, -7.3, -5.4), 36)),
 (1, None, 'orbit', ((-2.6, 1.4, 3.4), (0.3, 0.6, 0.0), 54), ((-2.3, 1.4, 3.0), (0.3, 0.6, 0.0), 52)),
 (2, None, 'cartoon', ((0.3, 1.6, 5.0), (0.2, 1.4, 0.0), 52), ((0.3, 1.6, 4.5), (0.2, 1.4, 0.0), 50)),
 (2, 'myth', 'cartoon', ((0.9, 2.0, 2.4), (0.7, 2.0, 0.0), 48), ((0.85, 2.0, 2.1), (0.7, 2.0, 0.0), 44)),
 (3, None, 'wall', ((5.5, 4.0, 7.5), (0.0, 0.8, 0.0), 56), ((5.0, 3.6, 6.8), (0.0, 0.8, 0.0), 54)),
 (3, 'wide', 'wall', ((-2.7, 1.9, 0.8), (-1.4, 0.95, -0.7), 50), ((-2.5, 1.8, 0.6), (-1.4, 0.95, -0.7), 46)),
 (4, None, 'field', ((0.6, 0.45, 0.6), (0.0, 0.05, -1.0), 50), ((0.7, 0.55, 0.9), (0.0, 0.05, -1.0), 50)),
 (4, 'football', 'field', ((0.0, 1.6, -46.0), (0.0, 0.0, 0.0), 40), ((0.0, 1.7, -48.0), (0.0, 0.0, 0.0), 40)),
 (5, None, 'orbit', ((2.7, 1.6, 3.3), (0.6, 0.95, 0.5), 40), ((2.5, 1.55, 3.05), (0.6, 0.95, 0.5), 38)),
 (6, None, 'orbit', ((2.1, 1.8, 2.5), (0.75, 1.35, 0.65), 36), ((2.0, 1.78, 2.4), (0.75, 1.35, 0.65), 33)),
 (7, None, 'orbit', ((0.2, 0.0, 1.5), (-1.2, -7.4, -5.4), 40), ((0.1, -0.6, 1.0), (-1.2, -7.4, -5.4), 36)),
 (7, 'nothing', 'orbit', ((-1.8, 1.7, 3.4), (0.5, 0.9, 0.4), 44), ((-1.65, 1.65, 3.15), (0.5, 0.9, 0.4), 42)),
 (8, None, 'orbit', ((-3.4, 2.6, 6.0), (0.0, 0.3, 0.0), 58), ((-3.0, 2.5, 5.4), (0.0, 0.3, 0.0), 56)),
 (9, None, 'orbit', ((3.6, 2.6, 7.2), (0.0, 0.2, 0.0), 58), K1),
 (9, 'hoped', 'orbit', K1, K0),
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
BGS = dict(orbit=(0.01, 0.01, 0.03), cartoon=(0.3, 0.25, 0.2), wall=(0.55, 0.72, 0.92), field=(0.55, 0.72, 0.92))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.0, 0.0, 0.02))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 14.0)
FOG = (70.0, 400.0)
T_CANT = wt(1, "can't"); T_1932 = wt(2, '1932'); T_WIDE = wt(3, 'wide'); T_HOSE = wt(4, 'hose'); T_FIELD = wt(4, 'football')
T_RIGHT = wt(6, 0); T_NOPE = wt(7, 'nope'); T_NOTHING = wt(7, 'nothing'); T_2003 = wt(7, '2003')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
EC = np.array([0.0, -62.0, -12.0]); ER = 55.0
OCEAN = (0.1, 0.3, 0.65); LAND = (0.55, 0.45, 0.3); LAND2 = (0.3, 0.5, 0.25)
def on_earth(ax, az, h): return M(T(*EC), RZ(ax), RX(az), T(0, ER + h, 0))
def orbit(r, I, t, s):
    I.append(it(r, 'sph', M(T(*EC), S(ER)), OCEAN, spec=0.8))
    for k, (ax, az, sx, sz, col) in enumerate(((0.03, 0.12, 9, 7, LAND), (-0.12, 0.05, 8, 10, LAND2), (0.15, 0.15, 7, 5, LAND2), (0.02, -0.05, 12, 8, LAND), (-0.1, 0.2, 5, 4, LAND))):
        I.append(it(r, 'sph', M(on_earth(ax, az, -0.15), S(sx, 0.6, sz)), col, spec=0.2))
    # the Great Wall: a thread on the brown land (almost invisible)
    for j in range(6):
        I.append(it(r, 'box', M(on_earth(0.02 + 0.006*j, 0.12 + 0.004*(j % 2), 0.46), RY(0.4*(j % 2) - 0.2), S(0.4, 0.02, 0.03)), mix(LAND, (0.65, 0.55, 0.4), 0.5)))
    for k in range(7):     # clouds drift
        a = RNG[50 + k]
        I.append(it(r, 'sph', M(on_earth(-0.2 + 0.4*a[0] + 0.002*t, -0.1 + 0.35*a[1], 1.2), S(2.5 + 2*a[2], 0.15, 1.8 + 2*a[3])), WHITE, alpha=0.75, order=1))
    # space station
    cyl(r, I, (-1.6, 0.6, 0.0), (1.6, 0.6, 0.0), 0.28, (0.82, 0.82, 0.85), spec=1.2)
    cyl(r, I, (0.0, 0.6, -1.0), (0.0, 0.6, 1.0), 0.22, (0.75, 0.75, 0.78), spec=1.2)
    for x in (-1.3, 1.3):
        cyl(r, I, (x, 0.6, -0.3), (x, 0.6, -2.4), 0.03, GREY)
        for zz in (-1.0, -1.9): box(r, I, (x, 0.6, zz), (0.9, 0.02, 0.8), (0.15, 0.22, 0.55), spec=1.6)
    box(r, I, (0.55, 0.88, 0.15), (0.22, 0.02, 0.22), (0.5, 0.8, 1.0), emis=0.6)    # window
    # astronaut floating, looking down at Earth
    bob = 0.05*math.sin(t*1.5)
    Pm = M(T(0.75, 0.75 + bob, 0.6), RY(-0.6), RX(0.5), S(0.45))
    person(r, I, Pm, t, coat=(0.92, 0.92, 0.94), legs=(0.9, 0.9, 0.92), hair=(0.1, 0.08, 0.06), jaw=0.0,
           hands=None)
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.27)), (0.7, 0.85, 1.0), alpha=0.3, spec=2.0, order=2))
    box(r, I, wp(Pm, (0, 1.1, -0.25)), (0.18, 0.22, 0.09), WHITE)
    if s == 6:   # question mark
        q = wp(Pm, (0, 2.3, 0)); I.append(it(r, 'ring', M(T(*q), S(0.07)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.14, 0], 0.02, GOLD, emis=1.0)
    if s == 1: redx(r, I, wp(on_earth(0.03, 0.12, 1.5), (0, 0, 0)), pop(t, T_CANT - 0.03), 3.0)
    if s == 7:   # search ring sweeps over the land, finds nothing
        u = ss(T_2003, T_NOTHING, t)
        c = wp(on_earth(-0.01 + 0.06*u, 0.12, 0.8), (0, 0, 0))
        I.append(it(r, 'ring', M(T(*c), RX(math.pi/2), S(2.0)), GOLD, emis=1.0))
        redx(r, I, c + [0, 1.0, 0], pop(t, T_NOTHING - 0.03), 2.0)

def cartoon(r, I, t, s):
    room(r, I, (0.45, 0.38, 0.3), (0.3, 0.22, 0.15), z=-0.6)
    box(r, I, (0, 1.5, -0.4), (3.0, 2.2, 0.06), CREAM, emis=0.25)               # newspaper panel
    for (x, y, w, h) in ((0, 2.58, 3.0, 0.05), (0, 0.42, 3.0, 0.05), (-1.48, 1.5, 0.05, 2.2), (1.48, 1.5, 0.05, 2.2)):
        box(r, I, (x, y, -0.36), (w, h, 0.03), BLACK)
    sph(r, I, (0.75, 2.05, -0.33), (0.38, 0.38, 0.05), (0.75, 0.75, 0.72), emis=0.3)   # the Moon
    for (x, y) in ((0.6, 2.15), (0.9, 1.95), (0.72, 1.9)): sph(r, I, (x, y, -0.29), (0.06, 0.06, 0.02), (0.55, 0.55, 0.53))
    for j in range(7): box(r, I, (-1.1 + 0.3*j, 0.8 + 0.08*(j % 2), -0.34), (0.32, 0.1, 0.03), (0.4, 0.35, 0.3), rot=RZ(0.25*(1 - 2*(j % 2))))   # tiny wall
    for k in range(4): box(r, I, (-0.7, 2.35 - 0.1*k, -0.34), (1.0 - 0.15*k, 0.04, 0.01), BLACK)   # headline lines
    u = ss(st(2) + 0.2, wt(2, 'myth'), t)
    cyl(r, I, (-0.5, 1.3, -0.3), (-0.5 + 0.9*u + 0.1, 1.3 + 0.5*u + 0.05, -0.3), 0.035, BLACK)    # dotted 'view line' from Moon
    # a reader with the newspaper in front of the panel
    Pm = M(T(1.2, 0, 0.9), RY(-0.5))
    person(r, I, Pm, t, coat=(0.3, 0.3, 0.35), hat='bowler', hatcol=BLACK, jaw=0.6 if t > T_1932 else 0.0, hands=(wp(Pm, (-0.3, 1.3, 0.4)), wp(Pm, (0.3, 1.3, 0.4))))
    box(r, I, wp(Pm, (0, 1.35, 0.45)), (0.6, 0.4, 0.02), CREAM, rot=RY(-0.5))

def wall(r, I, t, s):
    box(r, I, (0, -0.05, 0), (80, 0.1, 80), (0.35, 0.55, 0.25), spec=0.1)
    for k, (x, z, a, b) in enumerate(((-6, -8, 7, 3), (6, -10, 8, 4), (-12, 4, 6, 2.5), (10, 3, 6, 2.2))):
        I.append(it(r, 'sph', M(T(x, 0, z), S(a, b, a*0.8)), (0.3, 0.5 + 0.05*k, 0.22), spec=0.1))
    pts = [(-9, -6), (-5, -3), (-2, -1), (0, 0), (3, 1.5), (6, 1.0), (9, 3)]
    for (x0, z0), (x1, z1) in zip(pts[:-1], pts[1:]):
        L_ = math.hypot(x1 - x0, z1 - z0); a = math.atan2(z1 - z0, x1 - x0)
        box(r, I, ((x0 + x1)/2, 0.4, (z0 + z1)/2), (L_ + 0.3, 0.8, 0.6), (0.62, 0.56, 0.47), rot=RY(-a), spec=0.3)
        n = int(L_/0.3)
        for j in range(n):
            u = (j + 0.5)/n; px, pz = x0 + (x1 - x0)*u, z0 + (z1 - z0)*u
            for sd in (-1, 1): box(r, I, (px - sd*0.27*math.sin(a), 0.88, pz + sd*0.27*math.cos(a)), (0.13, 0.16, 0.06), (0.58, 0.52, 0.44), rot=RY(-a))
        box(r, I, (x1, 0.7, z1), (1.0, 1.4, 1.0), (0.6, 0.54, 0.45), spec=0.3)       # tower
    # a car on the wall walkway: as wide as a road
    cx = -1.4 + 0.15*math.sin(t*0.6)
    a = math.atan2(1, 2)
    box(r, I, (cx, 0.9, cx/2), (0.62, 0.16, 0.3), (0.85, 0.15, 0.1), rot=RY(-a), spec=1.2)
    box(r, I, (cx - 0.03, 1.04, cx/2 - 0.01), (0.32, 0.14, 0.26), (0.6, 0.8, 0.95), rot=RY(-a), spec=1.4)
    if s == 3 and t > T_WIDE:   # width bracket
        u = pop(t, T_WIDE - 0.03)
        for sd in (-1, 1): box(r, I, (-1.4 - sd*0.3*math.sin(a), 1.25, -0.7 + sd*0.3*math.cos(a)), (0.03, 0.25*u + 0.01, 0.03), GOLD, emis=1.0)
        box(r, I, (-1.4, 1.38, -0.7), (0.03, 0.03, 0.62*u + 0.01), GOLD, emis=1.0, rot=RY(-a))

def field(r, I, t, s):
    box(r, I, (0, -0.05, -25), (60, 0.1, 120), (0.25, 0.55, 0.22), spec=0.1)
    for k in range(11): box(r, I, (0, 0.005, -9.1*k), (24, 0.01, 0.12), WHITE, emis=0.3)     # yard lines
    for x in (-12, 12): box(r, I, (x, 0.005, -45), (0.12, 0.01, 92), WHITE, emis=0.3)
    # garden hose lying straight across the near end
    cyl(r, I, (-3.0, 0.04, -1.0), (3.0, 0.04, -1.0), 0.04, (0.95, 0.45, 0.08), spec=1.0)
    for k in range(6):
        a = k*1.05; cyl(r, I, (3.0 + 0.3*math.cos(a), 0.025, -1.0 + 0.3*math.sin(a)), (3.0 + 0.3*math.cos(a + 1.05), 0.025, -1.0 + 0.3*math.sin(a + 1.05)), 0.04, (0.95, 0.45, 0.08))
    if s == 4 and t > T_HOSE:      # gold ring marks the hose (big enough to find it from the far end)
        I.append(it(r, 'ring', M(T(0, 0.06, -1.0), RX(math.pi/2), S(0.5 if t < T_FIELD else 4.0)), GOLD, emis=1.0))
SETF = dict(orbit=orbit, cartoon=cartoon, wall=wall, field=field)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'orbit':
        for j in range(140):    # stars
            a = RNG[1200 + j]; th = a[0]*6.283; ph = 0.2 + 1.2*a[1]
            out.append([40*math.cos(th)*math.cos(ph), 40*math.sin(ph) - 5, 40*math.sin(th)*math.cos(ph), 0.08, 1.0, 1.0, 0.95])
    burst(out, t, T_NOPE, (0.8, 1.2, 0.4), 3800, 80, (1.0, 0.85, 0.4), 0.6, 1.6, 0.025)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(earth=np.array([-0.1, -0.7, -2.0]), station=np.array([0.0, 1.0, 0.0]), astro=np.array([0.75, 1.5, 0.6]),
                moon=np.array([0.75, 2.05, -0.3]), panel=np.array([0, 2.6, -0.4]), car=np.array([-1.4, 1.1, -0.7]), wall=np.array([0, 0.9, 0]),
                hose=np.array([0, 0.05, -1.0]))
IMPACTS = [(0.05, 1.0), (wt(0, 'wall'), 0.8), (T_CANT, 0.9), (wt(1, 'space'), 0.6), (T_1932, 0.9), (wt(2, 'myth'), 0.6), (T_WIDE, 0.9),
           (wt(3, 'road'), 0.6), (T_HOSE, 0.8), (T_FIELD, 1.0), (wt(5, 'astronaut'), 0.7), (T_RIGHT, 0.8), (T_NOPE, 1.0), (T_2003, 0.7),
           (T_NOTHING, 1.0), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_CANT, T_NOPE, T_NOTHING]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
