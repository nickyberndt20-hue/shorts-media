"""School lied to you about summer: Earth is closest to the Sun in early January (perihelion 3 Jan 2027, ~147.1 million km), in northern winter.
Aphelion early July ~152.1 million km: only ~3 % difference. Seasons come from the ~23.4 degree tilt of Earth's axis. Many textbooks draw the orbit
as an exaggerated, stretched ellipse (NSTA).
Sets: space (Sun, Earth with tilted axis on its near-circular orbit, stars), snow (northern winter: snowy yard, house, snowman, shivering person),
book (open textbook with a stretched oval orbit), top (true orbit from above, closest/farthest markers), tilt (big tilted Earth, sun rays).
Hidden loop detail: in the first shot Earth already sits at its closest point and wears a white winter cap on top."""
import kit
from kit import *
K0 = ((1.1, 2.0, 10.4), (1.3, 0.0, 1.5), 48)
K1 = ((1.1, 1.9, 9.6), (1.3, 0.0, 1.5), 46)
SPEC = [
 (0, None, 'space', K0, K1),
 (0, 'about', 'space', ((5.4, 1.0, 4.1), (2.6, 0.0, 3.0), 44), ((5.1, 0.95, 4.0), (2.6, 0.0, 3.0), 40)),
 (1, None, 'space', ((0.2, 2.8, 8.8), (2.0, 0.0, 2.2), 52), ((0.3, 2.6, 8.2), (2.0, 0.0, 2.2), 50)),
 (1, 'closest', 'space', ((3.0, 1.0, 6.6), (1.9, 0.0, 2.2), 48), ((2.9, 0.95, 6.2), (1.9, 0.0, 2.2), 44)),
 (2, None, 'snow', ((0.5, 1.6, 5.0), (0.0, 1.2, 0.0), 54), ((0.5, 1.6, 4.5), (0.0, 1.2, 0.0), 52)),
 (2, 'middle', 'snow', ((-1.6, 1.3, 2.2), (-0.6, 1.2, 0.2), 50), ((-1.5, 1.3, 2.0), (-0.6, 1.2, 0.2), 46)),
 (3, None, 'book', ((0.0, 2.3, 1.6), (0.0, 0.8, -0.1), 52), ((0.0, 2.1, 1.4), (0.0, 0.8, -0.1), 50)),
 (3, 'stretched', 'book', ((0.45, 1.7, 0.6), (0.35, 0.8, -0.05), 48), ((0.42, 1.6, 0.52), (0.35, 0.8, -0.05), 44)),
 (4, None, 'space', ((3.6, 1.2, 6.0), (2.2, 0.0, 2.4), 48), ((3.4, 1.1, 5.5), (2.2, 0.0, 2.4), 46)),
 (5, None, 'snow', ((-0.9, 1.55, 1.2), (-0.6, 1.45, 0.2), 46), ((-0.88, 1.53, 1.05), (-0.6, 1.45, 0.2), 42)),
 (6, None, 'top', ((0.0, 11.0, 0.6), (0.0, 0.0, 0.0), 52), ((0.0, 10.4, 0.55), (0.0, 0.0, 0.0), 52)),
 (6, 'three', 'top', ((0.0, 8.5, 5.0), (0.0, 0.0, 0.0), 52), ((0.0, 8.0, 4.6), (0.0, 0.0, 0.0), 50)),
 (7, None, 'tilt', ((0.0, 0.4, 6.5), (0.0, 0.0, 0.0), 50), ((0.0, 0.4, 6.1), (0.0, 0.0, 0.0), 48)),
 (7, 'winter', 'tilt', ((-0.8, 1.0, 5.6), (0.1, 0.2, 0.0), 50), ((-0.7, 1.0, 5.2), (0.1, 0.2, 0.0), 48)),
 (8, None, 'book', ((-0.6, 2.2, 1.8), (0.1, 0.8, -0.1), 54), ((-0.5, 2.0, 1.6), (0.1, 0.8, -0.1), 52)),
 (9, None, 'space', ((7.0, 2.2, 8.6), (1.3, 0.0, 1.6), 52), K1),
 (9, 'hoped', 'space', K1, K0),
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
BGS = dict(space=(0.01, 0.01, 0.03), top=(0.01, 0.01, 0.03), tilt=(0.01, 0.01, 0.03), snow=(0.62, 0.7, 0.82), book=(0.22, 0.17, 0.13))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.01, 0.01, 0.03))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 10.0)
FOG = (60.0, 300.0)
T_CLOSEST = wt(1, 'closest'); T_WINTER = wt(2, 'winter'); T_OVAL = wt(3, 'oval'); T_RIGHT = wt(5, 0); T_NOPE = wt(6, 'nope')
T_THREE = wt(6, 'three'); T_TILT = wt(7, 'tilt'); T_AWAY = wt(7, 'away')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
SUNC = (1.0, 0.78, 0.25); OCEAN = (0.12, 0.35, 0.75); LAND = (0.25, 0.6, 0.25); ICE = (0.95, 0.97, 1.0); SNOW = (0.92, 0.94, 0.98)
TILT = math.radians(23.4)
EP = np.array([2.6, 0.0, 3.0])      # Earth at its closest point (space set)
def earth(r, I, t, c, rad, spin=0.6, glow_south=0.0, cap=1.0):
    c = np.asarray(c, float)
    Q = M(T(*c), RZ(-TILT))            # north pole tilted away from the Sun (Sun at -x side? tilt toward +x negative)
    I.append(it(r, 'sph', M(Q, S(rad)), OCEAN, spec=0.9))
    for k in range(6):                # continents spinning around the axis
        a = t*spin + k*1.05; lat = (-0.5, 0.35, 0.7, -0.15, 0.2, -0.75)[k]
        p = (rad*0.93*math.cos(lat)*math.cos(a), rad*0.93*math.sin(lat), rad*0.93*math.cos(lat)*math.sin(a))
        I.append(it(r, 'sph', M(Q, T(*p), S(rad*0.38, rad*0.22, rad*0.32)), LAND, spec=0.2, emis=0.5*glow_south if lat < 0 else 0.0))
    I.append(it(r, 'sph', M(Q, T(0, rad*0.78, 0), S(rad*0.62*cap, rad*0.32, rad*0.62*cap)), ICE, emis=0.15))      # winter cap
    cyl(r, I, wp(Q, (0, -rad*1.35, 0)), wp(Q, (0, rad*1.35, 0)), rad*0.04, (0.85, 0.85, 0.9), emis=0.4)       # axis
def sun(r, I, t, c=(0, 0, 0), rad=1.2):
    sph(r, I, c, rad*(1 + 0.02*math.sin(t*5)), SUNC, emis=2.2)
def dots(r, I, a, b, n=56, cx=0.0, col=(0.7, 0.75, 0.9), y=0.0, size=0.035):
    for k in range(n):
        u = k*2*math.pi/n; sph(r, I, (cx + a*math.cos(u), y, b*math.sin(u)), size, col, emis=0.9)

def space(r, I, t, s):
    sun(r, I, t)
    R0 = float(np.linalg.norm(EP)); dots(r, I, R0, R0)
    hot = 1.0 if s == 4 else 0.0
    earth(r, I, t, EP, 0.45)
    if s == 4:   # wrong idea: close = hot (red glow)
        sph(r, I, EP, 0.62, (1.0, 0.3, 0.1), emis=1.5*ss(st(4), wt(4, 'summer'), t), alpha=0.35, order=6)
        q = EP + [0, 1.0, 0]; I.append(it(r, 'ring', M(T(*q), S(0.18)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.35, 0], 0.05, GOLD, emis=1.0)
    if s == 1:   # distance bar Sun -> Earth
        u = ss(T_CLOSEST, T_CLOSEST + 0.5, t); cyl(r, I, (1.2*EP[0]/4, 0, 1.2*EP[2]/4), lerp(np.array([0.3, 0, 0.35]), EP*0.86, u), 0.03, GOLD, emis=1.0)

def snow(r, I, t, s):
    box(r, I, (0, -0.05, 0), (20, 0.1, 14), SNOW, spec=0.3)
    box(r, I, (2.0, 1.0, -2.0), (2.4, 2.0, 2.0), (0.6, 0.3, 0.2))
    for sx in (-1, 1): box(r, I, (2.0 + sx*0.62, 2.35, -2.0), (1.55, 0.14, 2.3), SNOW, rot=RZ(-sx*0.62))
    box(r, I, (1.5, 0.9, -0.99), (0.5, 0.5, 0.03), (1.0, 0.85, 0.45), emis=0.7)
    for k, (y, rr) in enumerate(((0.35, 0.38), (0.9, 0.28), (1.3, 0.2))): sph(r, I, (1.0, y, 0.6), rr, SNOW)    # snowman
    spike(r, I, (1.0, 1.3, 0.78), (1.0, 1.29, 1.0), 0.04, ORANGE)
    for ex in (-0.07, 0.07): sph(r, I, (1.0 + ex, 1.36, 0.78), 0.03, BLACK)
    sph(r, I, (-6.0, 1.0, -20.0), 1.4, SUNC, emis=1.6)        # low winter sun
    # shivering person with a cap
    sh = 0.03*math.sin(t*45)
    Pm = M(T(-0.6 + sh, 0, 0.2), RY(0.3))
    person(r, I, Pm, t, coat=(0.2, 0.35, 0.6), legs=(0.15, 0.15, 0.2), hair=(0.3, 0.2, 0.1), hat='cap', hatcol=(0.8, 0.15, 0.15),
           jaw=0.8 if s == 5 else 0.35, hands=(wp(Pm, (0.2, 1.3, 0.25)), wp(Pm, (-0.2, 1.3, 0.25))))
    cyl(r, I, wp(Pm, (-0.2, 1.48, 0.02)), wp(Pm, (0.2, 1.48, 0.02)), 0.11, (0.85, 0.15, 0.15))      # scarf
    if s == 5:
        q = np.array([-0.6, 2.25, 0.2]); I.append(it(r, 'ring', M(T(*q), S(0.13)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.27, 0], 0.04, GOLD, emis=1.0)

BOOKC = np.array([0.35, 0.82, -0.05])
def book(r, I, t, s):
    room(r, I, (0.55, 0.42, 0.3), (0.35, 0.22, 0.12), z=-1.6)
    box(r, I, (0, 0.72, 0), (1.8, 0.08, 1.0), DKWOOD)
    for sx in (-1, 1): box(r, I, (sx*0.35, 0.79, -0.05), (0.66, 0.04, 0.5), CREAM, rot=RZ(sx*0.06), emis=0.2)
    box(r, I, (0, 0.78, -0.05), (1.44, 0.03, 0.56), (0.5, 0.1, 0.1))   # cover
    for k in range(6): box(r, I, (-0.35, 0.83, -0.22 + 0.07*k), (0.45 - 0.08*(k % 2), 0.003, 0.012), (0.2, 0.2, 0.25))
    # stretched oval orbit drawn on the right page
    dr = ss(st(3), wt(3, 'oval') + 0.1, t) if s == 3 else 1.0
    n = int(40*dr)
    for k in range(n):
        u = k*2*math.pi/40; sph(r, I, (BOOKC[0] + 0.24*math.cos(u), BOOKC[1], BOOKC[2] + 0.09*math.sin(u)), 0.008, (0.15, 0.15, 0.2))
    sph(r, I, (BOOKC[0] - 0.15, BOOKC[1] + 0.02, BOOKC[2]), 0.035, SUNC, emis=1.2)
    a = t*1.5; sph(r, I, (BOOKC[0] + 0.24*math.cos(a), BOOKC[1] + 0.015, BOOKC[2] + 0.09*math.sin(a)), 0.02, OCEAN, emis=0.4)
    cyl(r, I, (-0.7, 0.8, 0.3), (-0.2, 0.8, 0.42), 0.015, GOLD)   # pencil

def top(r, I, t, s):
    sun(r, I, t, (0.04, 0, 0), 0.5)
    dots(r, I, 2.4, 2.397, n=64)
    earth(r, I, t, (-2.36, 0, 0), 0.3, cap=0.8)          # closest (January)
    earth(r, I, t, (2.44, 0, 0), 0.3, cap=0.8)           # farthest (July)
    u = ss(wt(6, 'closest'), wt(6, 'farthest') + 0.3, t)
    cyl(r, I, (-0.5, 0.05, 0), (-0.5 - 1.55*u, 0.05, 0), 0.04, GOLD, emis=1.0)
    cyl(r, I, (0.58, 0.05, 0), (0.58 + 1.6*u, 0.05, 0), 0.04, (0.5, 0.8, 1.0), emis=1.0)
    if s == 6 and t < wt(6, 'closest'): redx(r, I, (0, 0.5, 0), pop(t, T_NOPE - 0.03), 0.8)

TC = (0.45, 0.0, 0.0)
def tilt(r, I, t, s):
    earth(r, I, t, TC, 1.0, spin=0.4, glow_south=ss(st(7), T_TILT + 0.3, t))
    sph(r, I, (-14, 0.0, -6), 2.0, SUNC, emis=2.2)   # Sun off to the left (north pole leans away)
SETF = dict(space=space, snow=snow, book=book, top=top, tilt=tilt)
def arrows(t):
    n = shot_of(t)[1]
    if SETOF[n] != 'tilt': return []
    a = ss(T_TILT - 0.2, T_TILT + 0.3, t)
    out = []
    for y in (-0.9, -0.3, 0.3, 0.9):
        out.append((np.array([-2.6, y*0.7, 0.6]), np.array([-0.55 + 0.3*abs(y) + (0.25 if y > 0 else 0), y*0.7, 0.6]), (255, 205, 60), a))
    return out
def particles(t):
    out = []
    n = shot_of(t)[1]; S_ = SETOF[n]
    if S_ in ('space', 'top', 'tilt'):
        for j in range(160):
            a = RNG[100 + j]; th = a[0]*6.283; ph = (a[1] - 0.5)*3.0
            out.append([60*math.cos(th)*math.cos(ph), 60*math.sin(ph), 60*math.sin(th)*math.cos(ph), 0.12 + 0.1*a[2], 1.0, 1.0, 1.0])
    if S_ == 'snow':
        for j in range(160):
            a = RNG[500 + j]; u = (t*0.25 + a[0]) % 1
            out.append([-4 + 8*a[1] + 0.2*math.sin(t + j), 4.0 - 4.2*u, -3 + 6*a[2], 0.025, 1.0, 1.0, 1.0])
    burst(out, t, T_NOPE, (0, 0.4, 0), 3800, 80, (1.0, 0.85, 0.4), 0.6, 2.4, 0.05)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    q = M(T(0, 0, 0), RZ(-TILT))
    return dict(oval=BOOKC + [0.24, 0.02, 0], earth=EP + [0, 0.5, 0], peri=np.array([-2.36, 0.3, 0]), aph=np.array([2.44, 0.3, 0]),
                north=np.array(TC) + wp(q, (0, 0.95, 0.25)), south=np.array(TC) + wp(q, (0.15, -0.8, 0.55)), man=np.array([-0.6, 1.9, 0.2]))
IMPACTS = [(0.05, 1.0), (wt(0, 'summer'), 0.8), (T_CLOSEST, 0.9), (wt(2, 'middle'), 0.6), (T_WINTER, 0.8), (wt(3, 'textbooks'), 0.6),
           (T_OVAL, 0.9), (wt(4, 'close'), 0.6), (T_RIGHT, 0.8), (T_NOPE, 1.0), (T_THREE, 0.9), (T_TILT, 0.9), (T_AWAY, 0.8),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_NOPE, T_TILT]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
