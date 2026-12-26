"""Marco Polo did not bring pasta from China (history myth, brand TLTY 2i). Sets: table (spaghetti), sea (Polo's ship + sailor),
press (1929 pasta magazine), sicily (pasta drying racks). Figures are generic low-poly people (no likeness).
Hidden loop detail: a tiny ship in a bottle stands next to the spaghetti in the first shot; the sailor beat explains it."""
import kit
from kit import *
K0 = ((0.0, 1.35, 1.45), (0.0, 1.0, 0.0), 50)
K1 = ((0.2, 1.3, 1.25), (0.0, 1.0, 0.0), 48)
SPEC = [
 (0, None, 'table', K0, K1),
 (0, 'spaghetti', 'table', ((-0.5, 1.2, 1.2), (0.0, 1.05, 0.0), 48), ((-0.45, 1.18, 1.05), (0.0, 1.05, 0.0), 46)),
 (1, None, 'sea', ((3.2, 2.0, 6.5), (0.0, 1.3, 0.0), 54), ((2.8, 1.9, 5.8), (0.0, 1.3, 0.0), 52)),
 (1, 'pasta', 'sea', ((0.6, 2.0, 3.6), (-0.6, 1.4, 0.0), 50), ((0.5, 2.0, 3.2), (-0.6, 1.4, 0.0), 48)),
 (2, None, 'press', ((0.0, 1.6, 4.2), (0.0, 1.2, 0.0), 54), ((0.3, 1.6, 3.7), (0.0, 1.2, 0.0), 52)),
 (2, 'made', 'press', ((-0.5, 1.5, 2.6), (0.0, 1.3, 0.0), 50), ((-0.45, 1.5, 2.3), (0.0, 1.3, 0.0), 48)),
 (3, None, 'sea', ((2.4, 2.2, 4.8), (0.6, 1.6, 0.2), 54), ((2.1, 2.1, 4.3), (0.6, 1.6, 0.2), 52)),
 (3, 'spaghetti', 'sea', ((1.2, 2.3, 2.8), (0.6, 2.1, 0.3), 48), ((1.1, 2.3, 2.5), (0.6, 2.1, 0.3), 44)),
 (4, None, 'table', ((1.4, 1.6, 3.2), (0.3, 1.1, 0.0), 54), ((1.2, 1.55, 2.8), (0.3, 1.1, 0.0), 52)),
 (4, 'before', 'table', ((0.9, 1.5, 2.4), (0.6, 1.25, 0.2), 50), ((0.85, 1.5, 2.2), (0.6, 1.25, 0.2), 48)),
 (5, None, 'table', ((0.3, 1.75, 2.1), (0.85, 1.6, 0.5), 44), ((0.32, 1.75, 1.9), (0.85, 1.6, 0.5), 40)),
 (6, None, 'sicily', ((0.0, 2.4, 7.0), (0.0, 1.0, 0.0), 54), ((0.4, 2.2, 6.2), (0.0, 1.0, 0.0), 52)),
 (6, 'pasta', 'sicily', ((-1.2, 1.4, 3.6), (-0.4, 1.2, 0.0), 50), ((-1.0, 1.4, 3.2), (-0.4, 1.2, 0.0), 48)),
 (7, None, 'press', ((0.6, 1.5, 4.4), (0.0, 1.1, 0.0), 54), ((0.4, 1.5, 3.9), (0.0, 1.1, 0.0), 52)),
 (7, 'american', 'press', ((1.4, 1.2, 3.0), (1.1, 0.7, 0.3), 50), ((1.3, 1.2, 2.7), (1.1, 0.7, 0.3), 48)),
 (8, None, 'table', ((0.6, 1.7, 2.8), (0.0, 1.0, 0.0), 54), ((0.5, 1.7, 2.5), (0.0, 1.0, 0.0), 52)),
 (9, None, 'table', ((0.4, 1.6, 2.5), (0.0, 0.95, 0.0), 54), K1),
 (9, 'hoped', 'table', K1, K0),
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
NOODLE = (0.98, 0.85, 0.45); SAUCE = (0.85, 0.12, 0.06); CLOTH = (0.85, 0.15, 0.12); SEA = (0.1, 0.35, 0.6); HULL = (0.45, 0.27, 0.13)
SAIL = (0.93, 0.88, 0.75); PAPER = (0.93, 0.9, 0.82); INK = (0.15, 0.15, 0.18); SAND = (0.88, 0.78, 0.55); HILL = (0.45, 0.6, 0.3)
BGS = dict(table=(0.95, 0.85, 0.7), sea=(0.55, 0.75, 0.95), press=(0.25, 0.22, 0.28), sicily=(0.6, 0.8, 0.98))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (16.0, 60.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_SPAG = wt(3, 'spaghetti')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def check(r, I, p, u, s=1.0):
    if u <= 0.01: return
    I.append(it(r, 'box', M(T(*p), S(s*u), T(-0.25, -0.1, 0), RZ(-0.785), S(0.45, 0.14, 0.06)), (0.2, 0.9, 0.35), emis=0.6))
    I.append(it(r, 'box', M(T(*p), S(s*u), T(0.18, 0.12, 0), RZ(0.9), S(0.95, 0.14, 0.06)), (0.2, 0.9, 0.35), emis=0.6))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def noodles(r, I, c, t, n=30, rad=0.22, h=0.08, lift=0.0, seed=0):
    c = np.asarray(c, float)
    for j in range(n):
        a = RNG[900 + seed + j]; th0 = a[0]*6.283; rr = rad*(0.3 + 0.7*a[1])
        p0 = c + np.array([rr*math.cos(th0), h*a[2], rr*math.sin(th0)])
        p1 = c + np.array([rr*math.cos(th0 + 1.6), h*a[3], rr*math.sin(th0 + 1.6)])
        cyl(r, I, p0, p1, 0.022, NOODLE, spec=1.0)
    if lift > 0:      # fork twirl pulling strands up
        top = c + np.array([0, 0.15 + 0.35*lift, 0])
        for j in range(11):
            a = RNG[950 + seed + j]; b = c + np.array([(a[0] - .5)*0.25, 0.04, (a[1] - .5)*0.25])
            cyl(r, I, b, top + np.array([0.03*math.sin(t*6 + j), 0, 0.03*math.cos(t*6 + j)]), 0.018, NOODLE, spec=1.0)
        cyl(r, I, top - np.array([0, 0.05, 0]), top + np.array([0.15, 0.45, 0.05]), 0.015, (0.8, 0.8, 0.85), spec=2.0)
def plate(r, I, c, t, lift=0.0, full=True):
    c = np.asarray(c, float)
    I.append(it(r, 'cyl', M(T(*c), S(0.34, 0.025, 0.34)), WHITE, spec=1.2))
    if full:
        noodles(r, I, c + np.array([0, 0.03, 0]), t, lift=lift)
        sph(r, I, c + np.array([0, 0.11, 0]), (0.1, 0.04, 0.1), SAUCE, spec=1.0)
        for j in range(3): sph(r, I, c + np.array([0.06*math.cos(j*2.1), 0.12, 0.06*math.sin(j*2.1)]), 0.025, (0.4, 0.2, 0.1))
def table_base(r, I):
    room(r, I, (0.92, 0.82, 0.62), (0.5, 0.35, 0.22))
    box(r, I, (0, 0.4, -0.2), (2.6, 0.8, 1.4), DKWOOD); box(r, I, (0, 0.82, -0.2), (2.7, 0.04, 1.5), CLOTH)
    for k in range(-3, 4): box(r, I, (k*0.38, 0.845, -0.2), (0.06, 0.005, 1.5), WHITE)
def bottle_ship(r, I, p):
    p = np.asarray(p, float)
    I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.06, 0]))), RZ(math.pi/2), S(0.06, 0.16, 0.06)), (0.6, 0.85, 0.7), alpha=0.35, order=4, spec=2.0))
    box(r, I, p + np.array([0, 0.04, 0]), (0.12, 0.02, 0.04), HULL); box(r, I, p + np.array([0, 0.08, 0]), (0.005, 0.06, 0.05), SAIL)
def cook(r, I, t, x=0.9, z=0.5, face=-0.5, jaw=0.0, arms=0.0, cheer=False, eyes=None):
    person(r, I, M(T(x, 0, z), RY(face)), t, coat=WHITE, legs=(0.2, 0.2, 0.25), hair=(0.15, 0.1, 0.06), hat='bowler', hatcol=WHITE,
           beard=(0.2, 0.12, 0.06), jaw=jaw, arms=arms, cheer=cheer, eyes=eyes)
def table(r, I, t, s):
    table_base(r, I); bottle_ship(r, I, (0.45, 0.86, -0.05))
    if s in (0, 8, 9):
        plate(r, I, (0.0, 0.85, 0.0), t, lift=0.5 + 0.5*math.sin(t*2.2))
    else:                  # 4, 5: empty plate, the cook wonders
        plate(r, I, (0.0, 0.85, 0.0), t, full=False)
        I.append(it(r, 'sph', M(T(0.0, 1.35, 0.0), S(0.12 + 0.02*math.sin(t*5))), (1.0, 0.8, 0.2), emis=0.6))   # "?" bulb
        box(r, I, (0.0, 1.15, 0.0), (0.04, 0.1, 0.04), (1.0, 0.8, 0.2), emis=0.6)
        cook(r, I, t, jaw=1.6 if s == 5 else 0.4, arms=0.4 if s == 4 else 0.0)
def ship(r, I, t, x=0.0, crate=True):
    bob = 0.05*math.sin(t*2.0); P = M(T(x, bob, 0), RZ(0.03*math.sin(t*1.7)))
    I.append(it(r, 'box', M(P, T(0, 0.55, 0), S(3.0, 0.6, 1.0)), HULL, spec=0.5))
    I.append(it(r, 'box', M(P, T(1.25, 0.95, 0), S(0.6, 0.3, 1.0)), DKWOOD))
    I.append(it(r, 'box', M(P, T(-1.3, 0.95, 0), S(0.5, 0.25, 0.9)), DKWOOD))
    I.append(it(r, 'cyl', M(P, T(0, 2.0, 0), S(0.05, 1.3, 0.05)), DKWOOD))
    I.append(it(r, 'box', M(P, T(0.02, 2.2, 0), RY(0.2), S(0.03, 1.4, 1.6)), SAIL, spec=0.3))
    if crate:
        I.append(it(r, 'box', M(P, T(-0.6, 1.05, 0.1), S(0.45, 0.35, 0.45)), WOOD))
        for j in range(5): I.append(it(r, 'cyl', M(P, T(-0.75 + 0.07*j, 1.25, 0.1), S(0.012, 0.1, 0.012)), NOODLE))
def sea(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), SEA, spec=1.6)
    for j in range(16):
        a = RNG[1000 + j]; x = (a[0] - .5)*14; z = (a[1] - .6)*10
        box(r, I, (x + 0.3*math.sin(t + j), 0.02, z), (0.6, 0.02, 0.06), (0.8, 0.9, 1.0), emis=0.2)
    ship(r, I, t)
    if s == 1:
        redx(r, I, (-0.6, 1.9, 0.5), pop(t, wt(1, 'pasta')), 0.6)
    if s == 3:
        jump = 0.25*pop(t, T_SPAG, 0.3)*(1 if t < T_SPAG + 0.6 else 0)
        person(r, I, M(T(0.6, 0.85 + jump, 0.25), RY(0.4)), t, coat=(0.2, 0.3, 0.6), legs=(0.9, 0.9, 0.9), hair=(0.3, 0.18, 0.1),
               hat='cap', hatcol=(0.9, 0.9, 0.9), jaw=0.8 if t > T_SPAG else 0.2, cheer=t > T_SPAG)
def magazine(r, I, p, t, open_=1.0, red=0.0):
    p = np.asarray(p, float)
    for sx in (-1, 1):
        a = sx*0.25*(1 - open_)
        I.append(it(r, 'box', M(T(*p), RY(a), T(sx*0.5, 0, 0), S(1.0, 1.3, 0.03)), PAPER, spec=0.3))
        for k in range(8):
            w = 0.8 if k else 0.85
            I.append(it(r, 'box', M(T(*p), RY(a), T(sx*0.5, 0.5 - 0.12*k, 0.02), S(w, 0.05 if k else 0.12, 0.01)), INK if k else (0.7, 0.1, 0.1)))
    # little drawing of the "sailor" on the right page
    I.append(it(r, 'sph', M(T(*(p + np.array([0.5, -0.32, 0.03]))), S(0.09)), mix(SKIN, RED, red)))
def press(r, I, t, s):
    room(r, I, (0.4, 0.36, 0.42), (0.25, 0.22, 0.2))
    box(r, I, (0, 0.4, -0.3), (2.4, 0.8, 1.2), (0.3, 0.3, 0.33), spec=1.0)
    if s == 2:
        stamp = 0.4*abs(math.sin(t*6)) if t < wt(2, 'made') else 0.0
        box(r, I, (0, 1.9 + stamp, -0.3), (1.2, 0.2, 0.8), (0.35, 0.35, 0.38), spec=1.2); cyl(r, I, (0, 2.0 + stamp, -0.3), (0, 3.4, -0.3), 0.08, GREY)
        magazine(r, I, (0, 1.25, 0.0), t, open_=pop(t, wt(2, 'made'), 0.4))
    else:   # 7: stacks of generic pasta boxes (no brand) + coins
        magazine(r, I, (-0.6, 1.25, -0.2), t, red=0.0)
        for k in range(3):
            for j in range(3 - k):
                x = 0.7 + 0.32*j + 0.16*k; y = 0.85 + 0.42*k
                box(r, I, (x, y + 0.2, 0.3), (0.28, 0.4, 0.18), (0.2, 0.35, 0.8), spec=0.6)
                box(r, I, (x, y + 0.25, 0.4), (0.24, 0.12, 0.01), (0.95, 0.85, 0.3), emis=0.3)
        for j in range(6):
            a = RNG[1100 + j]; y = 0.82 + 0.02*j
            I.append(it(r, 'cyl', M(T(0.25 + 0.05*a[0], y, 0.5), S(0.08, 0.01, 0.08)), GOLD, spec=2.0, emis=0.2))
def rack(r, I, x, z, t):
    for sx in (-0.5, 0.5): cyl(r, I, (x + sx, 0, z), (x + sx, 1.6, z), 0.03, WOOD)
    cyl(r, I, (x - 0.5, 1.55, z), (x + 0.5, 1.55, z), 0.025, WOOD)
    for j in range(10):
        xx = x - 0.42 + 0.093*j; sw = 0.03*math.sin(t*2 + j)
        cyl(r, I, (xx, 1.55, z), (xx + sw, 0.75, z + 0.02), 0.012, NOODLE, spec=0.8)
def sicily(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), SEA, spec=1.6)
    I.append(it(r, 'sph', M(T(0, -0.6, -1.0), S(5.0, 0.8, 3.2)), SAND))
    I.append(it(r, 'sph', M(T(-1.5, -0.4, -3.2), S(2.6, 2.4, 1.4)), HILL))
    for k, (x, z) in enumerate(((-1.6, 0.4), (-0.4, 0.6), (0.8, 0.3))): rack(r, I, x, z, t)
    sph(r, I, (2.6, 4.0, -6.0), 0.6, (1.0, 0.9, 0.5), emis=1.2)
    check(r, I, (1.4, 2.2, 0.6), pop(t, wt(6, 'earlier')), 0.6)
SETF = dict(table=table, sea=sea, press=press, sicily=sicily)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'table' and s in (0, 8, 9):
        for j in range(18):
            a = RNG[1200 + j]; u = (t*0.6 + a[0]) % 1
            out.append([(a[1] - .5)*0.3, 1.0 + 0.6*u, (a[2] - .5)*0.3, 0.03*(1 - u) + 0.005, 0.95, 0.95, 0.95])
    if s_ == 'press':
        for j in range(60): a = RNG[600 + j]; out.append([(a[0] - .5)*8, 0.5 + a[1]*3, -2.5 + a[2]*2, 0.012, 0.9, 0.85, 0.6])
    burst(out, t, wt(1, 'not'), (-0.6, 1.9, 0.5), 3600, 90, (0.95, 0.2, 0.15))
    burst(out, t, T_SPAG, (0.6, 2.2, -0.3), 3500, 40, (1.0, 0.85, 0.3), sp=1.6, r=0.03)
    burst(out, t, T_NOPE, (0.0, 1.5, 0.6), 3700, 130, (0.3, 1.0, 0.5))
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(plate=np.array([0.0, 0.95, 0.0]), bottle=np.array([0.45, 0.92, -0.05]), crate=np.array([-0.6, 1.25, 0.1]),
                sailor=np.array([0.6, 2.6, 0.25]), mag=np.array([0.5, -0.32 + 1.25, 0.03]), racks=np.array([-0.4, 1.4, 0.6]),
                boxes=np.array([1.0, 1.4, 0.3]), cook=np.array([0.9, 1.8, 0.5]))
IMPACTS = [(0.05, 1.0), (wt(0, 'spaghetti'), 0.7), (wt(1, 'not'), 1.0), (wt(1, 'pasta'), 0.7), (wt(2, 'made'), 1.0), (T_SPAG, 1.0),
           (wt(4, 'before'), 0.6), (T_RIGHT, 1.0), (T_NOPE, 1.0), (wt(6, 'pasta'), 0.7), (wt(7, 'american'), 0.8),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'not'), T_SPAG, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
