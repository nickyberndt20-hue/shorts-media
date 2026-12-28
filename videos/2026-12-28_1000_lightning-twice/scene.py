"""That saying lied to you about lightning: it strikes the same place again and again (physics myth, brand TLTY 2i).
Sets: city (night skyline, tall pointy tower getting hit), saying (grandpa in a cosy room, storm in the window),
field (lone tree + a hiker who thinks the struck spot is safe), home (hiker runs indoors).
Hidden loop detail: in the first shot a second, thin bolt already flickers on the tower's spire; s6 explains it (it hits again and again)."""
import kit
from kit import *
K0 = ((0.0, 3.2, 15.0), (0.0, 5.2, 0.0), 58)
K1 = ((0.6, 3.0, 13.8), (0.0, 5.4, 0.0), 56)
SPEC = [
 (0, None, 'city', K0, K1),
 (0, 'about', 'city', ((-2.2, 7.5, 6.5), (0.0, 9.2, 0.0), 54), ((-1.9, 7.8, 6.0), (0.0, 9.3, 0.0), 52)),
 (1, None, 'city', ((2.5, 2.0, 12.5), (0.0, 6.0, 0.0), 60), ((2.0, 2.2, 11.5), (0.0, 6.2, 0.0), 58)),
 (1, 'twenty', 'city', ((-3.0, 1.2, 10.0), (0.0, 6.5, 0.0), 62), ((-2.6, 1.3, 9.3), (0.0, 6.8, 0.0), 60)),
 (2, None, 'saying', ((0.4, 1.7, 3.6), (0.0, 1.35, 0.0), 54), ((0.25, 1.65, 3.2), (0.0, 1.35, 0.0), 52)),
 (2, 'twice', 'saying', ((-0.9, 1.6, 2.6), (0.0, 1.5, 0.0), 50), ((-0.75, 1.6, 2.35), (0.0, 1.5, 0.0), 48)),
 (2, 'old', 'saying', ((1.0, 1.4, 2.4), (-0.3, 1.5, -1.6), 52), ((0.9, 1.45, 2.1), (-0.3, 1.5, -1.6), 50)),
 (3, None, 'field', ((4.5, 2.2, 7.0), (0.0, 1.6, 0.0), 54), ((3.9, 2.1, 6.3), (0.0, 1.6, 0.0), 52)),
 (3, 'safe', 'field', ((1.6, 1.4, 3.2), (0.4, 1.2, 0.0), 50), ((1.4, 1.35, 2.9), (0.4, 1.2, 0.0), 48)),
 (4, None, 'field', ((1.1, 1.3, 2.4), (0.4, 1.3, 0.0), 46), ((1.0, 1.3, 2.2), (0.4, 1.3, 0.0), 42)),
 (5, None, 'field', ((-3.5, 1.0, 7.5), (0.0, 2.8, 0.0), 62), ((-3.0, 1.0, 6.8), (0.0, 2.8, 0.0), 60)),
 (5, 'tall', 'field', ((3.0, 0.6, 6.0), (0.0, 3.2, 0.0), 60), ((2.6, 0.6, 5.5), (0.0, 3.2, 0.0), 58)),
 (6, None, 'city', ((0.0, 2.4, 12.0), (0.0, 6.5, 0.0), 58), ((0.4, 2.5, 11.0), (0.0, 6.8, 0.0), 56)),
 (6, 'again', 'city', ((2.4, 8.4, 5.6), (0.0, 9.3, 0.0), 52), ((2.1, 8.6, 5.1), (0.0, 9.3, 0.0), 50)),
 (7, None, 'home', ((2.8, 2.0, 6.5), (0.0, 1.3, 0.0), 54), ((2.3, 1.9, 5.8), (0.0, 1.3, 0.0), 52)),
 (7, 'indoors', 'home', ((-1.2, 1.5, 4.2), (0.0, 1.3, -1.0), 52), ((-1.0, 1.5, 3.8), (0.0, 1.3, -1.0), 50)),
 (8, None, 'field', ((4.0, 1.9, 7.4), (0.0, 1.8, 0.0), 56), ((3.5, 1.9, 6.8), (0.0, 1.8, 0.0), 54)),
 (9, None, 'city', ((0.5, 3.1, 14.2), (0.0, 5.3, 0.0), 57), K1),
 (9, 'hoped', 'city', K1, K0),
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
NIGHT = (0.06, 0.07, 0.18); ELEC = (0.7, 0.88, 1.0); VIO = (0.55, 0.45, 1.0); STONE = (0.62, 0.6, 0.56); GRASS = (0.12, 0.3, 0.12)
WINDOW = (1.0, 0.82, 0.45); BARK = (0.3, 0.18, 0.09); LEAF = (0.12, 0.38, 0.14)
T_NOPE = wt(5, 'nope'); T_RIGHT = wt(4, 0)
def flash(t): return max(0.0, math.sin(t*7.3))**6*0.8 + 0.2*(int(t*14) % 2)
def BG_FOR(t):
    s = SETOF[shot_of(t)[1]]
    if s == 'saying': return (0.32, 0.2, 0.12)
    return mix(NIGHT, (0.32, 0.34, 0.62), 0.55*flash(t))
def SHADOW_FOR(n, t): return ((0, 2.0, 0), 12.0)
FOG = (30.0, 140.0)
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def bolt(r, I, p0, p1, t, rad=0.06, seed=0, n=9, amp=0.28, branch=True):
    k = int(t*13) + seed*31; p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); pts = []
    for q in range(n + 1):
        u = q/n; a = RNG[(k*17 + q*7) % 3900]; w = amp*math.sin(math.pi*u)**0.5; pts.append(p0*(1 - u) + p1*u + np.array([(a[0] - .5)*2*w, (a[1] - .5)*0.5*w, (a[2] - .5)*w]))
    for a, b in zip(pts, pts[1:]): cyl(r, I, a, b, rad, (1, 1, 1), emis=1.0); cyl(r, I, a, b, rad*2.4, VIO, emis=1.0, alpha=0.3, order=2)
    if branch:
        for q in (2, 4, 6):
            if q >= n: continue
            z = RNG[(k*11 + q) % 3900]; p = pts[q]; d = np.array([(1 if z[0] > .5 else -1)*(0.4 + 0.5*z[1]), -0.5 - 0.3*z[2], 0])*2
            m = p + d*0.5 + np.array([0, 0.12, 0]); cyl(r, I, p, m, rad*0.55, ELEC, emis=1.0); cyl(r, I, m, p + d, rad*0.4, ELEC, emis=1.0)
def clouds(r, I, t, y=13.5, z=-3.0, n=11, w=16.0):
    f = 0.35*flash(t)
    for q in range(n):
        a = RNG[300 + q]
        sph(r, I, (-w/2 + w*q/(n - 1), y + 0.8*a[0] + 0.1*math.sin(t*3 + q), z - 2.5*a[1]), (2.0 + 0.8*a[2], 1.1 + 0.4*a[3], 1.5), mix((0.2, 0.2, 0.36), ELEC, 0.35*f), emis=0.1 + 0.4*f)
TOP = np.array([0.0, 10.4, 0.0])
def tower(r, I, t):
    for (y0, h, w) in ((0, 5.0, 2.2), (5.0, 2.4, 1.6), (7.4, 1.4, 1.1), (8.8, 0.6, 0.7)):
        box(r, I, (0, y0 + h/2, 0), (w, h, w), STONE, spec=0.8)
        for k in range(int(h/0.5)):
            for sx in (-1, 0, 1): box(r, I, (sx*w*0.3, y0 + 0.3 + 0.5*k, w/2 + 0.01), (w*0.16, 0.22, 0.02), WINDOW, emis=0.8 if (k*7 + sx*3) % 5 else 0.1)
    spike(r, I, (0, 9.4, 0), TOP, 0.12, (0.75, 0.77, 0.82), spec=2.0)
def skyline(r, I, t):
    box(r, I, (0, -0.05, 0), (60, 0.1, 40), (0.08, 0.09, 0.12))
    for j in range(16):
        a = RNG[500 + j]; x = (j - 7.5)*1.9 + 0.4*a[0]
        if abs(x) < 1.6: continue
        h = 1.5 + 3.5*a[1]; z = -2 - 4*a[2]; w = 1.1 + 0.6*a[3]
        box(r, I, (x, h/2, z), (w, h, w), mix((0.25, 0.26, 0.32), STONE, 0.3*a[4]), spec=0.6)
        for k in range(int(h/0.6)): box(r, I, (x, 0.35 + 0.6*k, z + w/2 + 0.01), (w*0.6, 0.18, 0.02), WINDOW, emis=0.6 if (j + k) % 3 else 0.05)
def city(r, I, t, s):
    skyline(r, I, t); tower(r, I, t); clouds(r, I, t)
    on = (int(t*6) % 3 != 2) or s in (0, 1)
    if s == 6: on = (int(t*7) % 2 == 0)
    if on: bolt(r, I, (0.6, 13.2, -0.5), TOP, t, 0.09, 1 + (int(t*6) if s == 6 else 0), 10, 0.9)
    if s in (0, 9) and int(t*9) % 3 == 0: bolt(r, I, (-1.2, 12.8, -0.8), TOP, t, 0.035, 7, 8, 0.6, False)    # hidden second bolt
    sph(r, I, TOP, 0.22 + 0.1*math.sin(t*41), (1, 1, 1), emis=1.0); sph(r, I, TOP, 0.6 + 0.15*math.sin(t*33), VIO, emis=1.0, alpha=0.3, order=2)
    if s in (0, 9):   # a tiny tree out in the park for scale: lonely, low, never hit
        tree(r, I, M(T(4.5, 0, 3.0), S(0.6)), t, burnt=0.0)
def tree(r, I, Pm, t, burnt=0.0):
    col = mix(BARK, BLACK, burnt); cyl(r, I, wp(Pm, (0, 0, 0)), wp(Pm, (0, 2.2, 0)), 0.2*float(np.linalg.norm(Pm[:3, 0])), col)
    for j, (x, y, z, s_) in enumerate(((0, 3.0, 0, 1.15), (-0.6, 2.5, 0.2, 0.8), (0.6, 2.6, -0.1, 0.85), (0.1, 3.7, 0.1, 0.7))):
        I.append(it(r, 'ico', M(Pm, T(x, y + 0.03*math.sin(t*3 + j), z), S(s_)), mix(LEAF, BLACK, 0.6*burnt)))
TREE = np.array([0.0, 4.2, 0.0])
def hiker(r, I, Pm, t, **kw): person(r, I, Pm, t, coat=(0.9, 0.55, 0.1), legs=(0.2, 0.25, 0.45), hair=(0.35, 0.2, 0.1), **kw)
def field(r, I, t, s):
    box(r, I, (0, -0.05, 0), (60, 0.1, 40), GRASS); clouds(r, I, t, 9.5, -3.0, 9, 14.0)
    for j in range(14): a = RNG[600 + j]; cyl(r, I, ((a[0] - .5)*20, 0, -6 - 6*a[1]), ((a[0] - .5)*20, 0.4 + 0.4*a[2], -6 - 6*a[1]), 0.5, (0.1, 0.24, 0.1))
    tree(r, I, M(T(0, 0, 0)), t, burnt=0.7)
    sph(r, I, (0, 0.02, 0), (1.1, 0.03, 1.1), (0.08, 0.06, 0.05))          # scorch mark on the ground
    calm = s in (3, 4)
    hx = 0.55 if s != 8 else 0.7
    hiker(r, I, M(T(hx, 0, 0.5), RY(-0.4)), t, jaw=1.4 if s in (4, 5) else 0.2, cheer=calm and s == 3, arms=0.0)
    if s == 3 and t < wt(3, 'safe'): bolt(r, I, (0.4, 9.0, -0.5), TREE, t, 0.04, 3, 8, 0.6, False)      # fading old hit
    if s in (5, 8) or (s == 4 and t > T_RIGHT + 0.25):
        bolt(r, I, (0.5, 9.4, -0.4), TREE, t, 0.1, 2 + int(t*5), 9, 0.8); sph(r, I, TREE, 0.35 + 0.1*math.sin(t*37), (1, 1, 1), emis=1.0)
def saying(r, I, t, s):
    room(r, I, (0.55, 0.38, 0.25), (0.35, 0.22, 0.14), z=-2.0)
    f = flash(t); box(r, I, (-0.3, 1.6, -1.88), (1.2, 1.0, 0.03), mix(NIGHT, ELEC, 0.6*f), emis=0.6 + 0.4*f)        # window with storm
    for x in (-0.9, 0.3): box(r, I, (x, 1.6, -1.86), (0.08, 1.1, 0.05), DKWOOD)
    box(r, I, (-0.3, 1.6, -1.86), (1.3, 0.08, 0.05), DKWOOD)
    if int(t*5) % 3 == 0: bolt(r, I, (-0.5, 2.05, -1.85), (-0.1, 1.15, -1.85), t, 0.015, 5, 6, 0.12, False)
    box(r, I, (0.6, 0.25, -0.3), (1.0, 0.5, 0.8), (0.55, 0.12, 0.12))                           # armchair
    box(r, I, (0.6, 0.75, -0.65), (1.0, 0.7, 0.15), (0.55, 0.12, 0.12))
    wise = t > wt(2, 'twice') - 0.1
    person(r, I, M(T(0.6, 0.0, 0.1), RY(-0.3)), t, coat=(0.35, 0.4, 0.3), hair=WHITE, beard=WHITE, jaw=0.6 if wise else 0.2, lean=-0.1 if wise else 0.0,
           hands=(None, wp(M(T(0.6, 0, 0.1), RY(-0.3)), (0.35, 1.75 + 0.06*math.sin(t*9), 0.25))) if wise else None)
def home(r, I, t, s):
    box(r, I, (0, -0.05, 0), (60, 0.1, 40), GRASS); clouds(r, I, t, 7.0, -4.0, 9, 14.0)
    box(r, I, (0, 1.3, -1.5), (3.6, 2.6, 2.4), (0.75, 0.68, 0.55))
    for sx in (-1, 1): I.append(it(r, 'box', M(T(sx*0.95, 3.15, -1.5), RZ(sx*0.6), S(2.4, 0.15, 2.7)), (0.55, 0.15, 0.12)))
    box(r, I, (0, 0.8, -0.28), (0.8, 1.6, 0.05), (0.12, 0.1, 0.08), emis=0.0); box(r, I, (0, 0.8, -0.27), (0.7, 1.5, 0.02), WINDOW, emis=0.9)
    for x in (-1.2, 1.2): box(r, I, (x, 1.5, -0.28), (0.6, 0.5, 0.03), WINDOW, emis=0.8)
    u = ss(st(7), en(7) - 0.2, t); hiker(r, I, M(T(1.6*(1 - u), 0, 1.0 - 1.1*u), RY(math.pi*0.8 if u < 0.95 else math.pi)), t + 0.0, arms=1.0, jaw=0.8 if u < 0.7 else 0.2)
    if int(t*6) % 2: bolt(r, I, (4.0, 7.0, -4), (4.6, 0.0, -5), t, 0.06, 9, 9, 0.6)
SETF = dict(city=city, field=field, saying=saying, home=home)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ in ('city', 'field', 'home'):
        for j in range(300):
            a = RNG[3000 + j]; u = (t*(1.6 + a[3]) + a[0]) % 1; y = 12*(1 - u)
            out.append([(a[1] - .5)*18, y, -5 + 12*a[2], 0.02, 0.6, 0.75, 1.0])
    if s_ == 'city':
        for j in range(70): a = RNG[3400 + j]; u = (t*(1.8 + a[4]) + a[0]) % 1; th = a[1]*6.283; q = 1.5*u*(0.4 + a[2]); out.append([TOP[0] + q*math.cos(th), TOP[1] + 0.6*q*abs(math.sin(th)) - 2.0*u*u, q*(a[3] - .3), 0.05*(1 - u) + .005, 1.0, 0.85, 0.4])
    burst(out, t, T_NOPE, TREE, 3600, 140, ELEC, 0.8, 3.0)
    burst(out, t, wt(1, 'hit'), TOP, 3800, 120, (1.0, 0.8, 0.3), 0.7, 3.0)
    burst(out, t, wt(6, 'again'), TOP, 3700, 110, (1, 1, 1), 0.6, 3.0)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(top=TOP.copy(), tree=TREE.copy(), hiker=np.array([0.55, 1.8, 0.5]), grandpa=np.array([0.6, 1.8, 0.1]), door=np.array([0.0, 1.6, -0.27]), scorch=np.array([0.0, 0.05, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(0, 'lightning'), 0.8), (wt(1, 'hit'), 1.0), (wt(1, 'twenty'), 0.8), (wt(2, 'never'), 0.6), (wt(2, 'old'), 0.6),
           (wt(3, 'safe'), 0.6), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(5, 'tall'), 0.8), (wt(5, 'pointy'), 0.6), (wt(6, 'same'), 0.8), (wt(6, 'again'), 1.0),
           (wt(6, 'again', occ=1), 0.9), (wt(7, 'thunder'), 0.8), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'hit'), T_NOPE, wt(6, 'again')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
