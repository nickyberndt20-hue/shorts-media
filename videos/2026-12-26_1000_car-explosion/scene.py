"""Movies lied to you about car crashes (physics myth, brand TLTY 2i). Sets: street (movie fireball / crash / leak), tank (cutaway fuel tank).
Stunt fan = generic low-poly figure. Hidden loop detail: in the first shot a red pyro box with a wire sits under the movie car;
the replay makes sense of it (the boom is a movie trick, the tank alone would not do that)."""
import kit
from kit import *
K0 = ((2.4, 1.5, 4.6), (0.0, 0.9, 0.0), 52)
K1 = ((1.9, 1.35, 3.9), (0.0, 0.85, 0.0), 50)
SPEC = [
 (0, None, 'street', K0, K1),
 (0, 'car', 'street', ((-1.6, 1.1, 3.0), (0.0, 0.8, 0.0), 48), ((-1.4, 1.05, 2.6), (0.0, 0.8, 0.0), 46)),
 (1, None, 'street', ((0.5, 1.3, 5.6), (-0.6, 0.7, 0.0), 54), ((0.2, 1.25, 5.0), (-0.8, 0.7, 0.0), 52)),
 (1, 'explode', 'street', ((-0.4, 1.2, 3.4), (-1.3, 0.7, 0.0), 50), ((-0.5, 1.2, 3.0), (-1.3, 0.7, 0.0), 48)),
 (2, None, 'tank', ((0.0, 0.3, 4.4), (0.0, 0.0, 0.0), 52), ((0.3, 0.35, 3.9), (0.0, 0.0, 0.0), 50)),
 (2, 'safe', 'tank', ((-0.4, 0.4, 3.2), (0.0, 0.05, 0.0), 50), ((-0.35, 0.4, 2.9), (0.0, 0.05, 0.0), 48)),
 (3, None, 'tank', ((0.4, 0.4, 4.2), (0.0, 0.05, 0.0), 52), ((0.2, 0.35, 3.8), (0.0, 0.0, 0.0), 50)),
 (3, 'only', 'tank', ((-0.2, 0.7, 3.0), (0.0, 0.45, 0.0), 50), ((-0.1, 0.7, 2.7), (0.0, 0.45, 0.0), 48)),
 (4, None, 'tank', ((0.0, 0.3, 4.4), (0.0, 0.0, 0.0), 52), ((0.2, 0.35, 3.9), (0.0, 0.05, 0.0), 50)),
 (4, 'air', 'tank', ((0.0, 0.55, 3.0), (0.0, 0.35, 0.0), 50), ((0.0, 0.55, 2.7), (0.0, 0.35, 0.0), 48)),
 (5, None, 'street', ((1.6, 1.3, 4.4), (0.0, 0.6, 0.0), 54), ((1.4, 1.2, 3.9), (0.0, 0.5, 0.0), 52)),
 (5, 'goes', 'street', ((0.9, 0.7, 3.0), (0.2, 0.2, 0.3), 50), ((0.8, 0.65, 2.7), (0.2, 0.2, 0.3), 48)),
 (6, None, 'street', ((0.9, 1.65, 4.0), (1.5, 1.35, 1.1), 44), ((0.95, 1.62, 3.7), (1.5, 1.4, 1.1), 40)),
 (7, None, 'street', ((1.8, 1.2, 4.6), (0.2, 0.5, 0.3), 54), ((1.5, 1.15, 4.1), (0.2, 0.5, 0.3), 52)),
 (7, 'fire', 'street', ((0.6, 0.8, 3.2), (0.2, 0.3, 0.3), 50), ((0.5, 0.75, 2.9), (0.2, 0.3, 0.3), 48)),
 (8, None, 'street', ((2.8, 1.6, 5.2), (0.0, 0.9, 0.0), 54), ((2.6, 1.55, 4.8), (0.0, 0.9, 0.0), 52)),
 (9, None, 'street', ((2.6, 1.5, 4.9), (0.0, 0.9, 0.0), 54), K1),
 (9, 'hoped', 'street', K1, K0),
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
ROAD = (0.22, 0.22, 0.25); WALLC = (0.62, 0.6, 0.58); CARC = (0.15, 0.4, 0.85); GLASS = (0.55, 0.75, 0.9); TANKC = (0.55, 0.58, 0.62)
FUEL = (1.0, 0.72, 0.15); VAPOR = (0.85, 0.95, 0.6); FIRE = (1.0, 0.45, 0.05); SHIRT = (0.85, 0.3, 0.2)
BGS = dict(street=(0.55, 0.7, 0.9), tank=(0.05, 0.05, 0.1))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 6.0)
FOG = (16.0, 60.0)
T_CRASH = wt(1, 'never'); T_NOPE = wt(7, 'nope'); T_FIRE = wt(7, 'spilled'); T_RIGHT = wt(6, 0)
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

def car(r, I, x, t, crush=0.0, col=CARC, burnt=0.0):
    """low-poly sedan along x, front at -x. crush squeezes the front."""
    c = mix(col, (0.12, 0.1, 0.1), burnt); L = 2.2 - 0.6*crush; f = x - 1.1 + 0.6*crush
    box(r, I, (x + 0.3*crush, 0.5, 0), (L, 0.45, 1.0), c, spec=1.2)
    box(r, I, (x + 0.15 + 0.3*crush, 0.92, 0), (1.15, 0.4, 0.92), c, spec=1.2)
    box(r, I, (x + 0.15 + 0.3*crush, 0.93, 0.47), (1.0, 0.3, 0.02), GLASS, spec=2.0, emis=0.15)
    if crush > 0.05:
        for j in range(3): I.append(it(r, 'box', M(T(f + 0.05, 0.55 + 0.1*j, 0), RZ(0.5*(j - 1)*crush), S(0.12, 0.12, 1.02)), mix(c, (0.3, 0.3, 0.3), 0.4), spec=1.0))
    for wx in (f + 0.45, x + 0.75):
        for wz in (-0.5, 0.5): I.append(it(r, 'cyl', M(T(wx, 0.28, wz), RX(math.pi/2), S(0.28, 0.1, 0.28)), BLACK, spec=0.4))
    box(r, I, (f + 0.02, 0.55, 0.35), (0.04, 0.1, 0.18), (1, 1, 0.8), emis=1.0); box(r, I, (f + 0.02, 0.55, -0.35), (0.04, 0.1, 0.18), (1, 1, 0.8), emis=1.0)
def street_base(r, I, wall=False):
    box(r, I, (0, -0.05, 0), (30, 0.1, 14), ROAD, spec=0.3)
    for k in range(-6, 7): box(r, I, (k*1.6, 0.005, 1.6), (0.8, 0.01, 0.1), (0.95, 0.9, 0.3), emis=0.2)
    box(r, I, (0, 1.6, -4.5), (30, 3.2, 0.4), (0.8, 0.72, 0.6))
    for k in range(-5, 6): box(r, I, (k*2.4, 1.9, -4.28), (0.9, 0.9, 0.04), GLASS, spec=1.5, emis=0.1)
    if wall: box(r, I, (-2.6, 0.7, 0), (0.6, 1.4, 2.4), WALLC, mat=1)
def guy(r, I, t, x=1.6, z=1.2, face=-0.6, jaw=0.0, hands=None, cheer=False, arms=0.0, lean=0.0):
    person(r, I, M(T(x, 0, z), RY(face)), t, coat=SHIRT, legs=(0.2, 0.22, 0.35), hair=(0.12, 0.08, 0.05), jaw=jaw, hands=hands, cheer=cheer, arms=arms, lean=lean)
def flames(r, I, t, c, w=1.2, h=0.55, n=9, seed=0):
    for j in range(n):
        a = RNG[700 + seed + j]; x = c[0] + (a[0] - 0.5)*w; z = c[2] + (a[1] - 0.5)*0.5
        hh = h*(0.6 + 0.4*a[2])*(0.8 + 0.2*math.sin(t*18 + j))
        spike(r, I, (x, c[1], z), (x + 0.05*math.sin(t*9 + j), c[1] + hh, z), 0.11*(0.7 + 0.5*a[3]), mix(FIRE, (1, 0.85, 0.2), a[4]), emis=1.4)
def street(r, I, t, s):
    if s in (0, 8, 9):             # the MOVIE: big fireball + hidden pyro box under the car
        street_base(r, I); car(r, I, 0.0, t, burnt=0.5)
        box(r, I, (0.3, 0.08, 0.0), (0.3, 0.16, 0.25), (0.9, 0.1, 0.1), emis=0.4); cyl(r, I, (0.45, 0.1, 0.0), (2.6, 0.02, 1.4), 0.012, BLACK)
        for k in range(3):      # movie lights
            x = -2.5 + 2.5*k; cyl(r, I, (x, 0, -2.2), (x, 2.4, -2.2), 0.04, BLACK); box(r, I, (x, 2.5, -2.1), (0.4, 0.3, 0.3), (1, 1, 0.9), emis=1.0)
    elif s == 1:
        street_base(r, I, wall=True)
        u = cl((t - st(1))/(T_CRASH - st(1))); x = 2.4 - 3.9*ease(u) if t < T_CRASH else -1.5
        car(r, I, x, t, crush=pop(t, T_CRASH, 0.2)*0.8)
        redx(r, I, (-1.4, 1.6, 0.6), pop(t, wt(1, 'explode')), 0.7)
        if t > T_CRASH:
            for j in range(6):
                a = RNG[500 + j]; u2 = ((t - T_CRASH)*0.6 + a[0]) % 1
                sph(r, I, (-2.2 + 0.4*a[1], 0.6 + 1.2*u2, 0.2*a[2]), 0.18*(0.4 + u2), (0.6, 0.6, 0.62), alpha=0.35*(1 - u2), order=5)
    else:                           # 5, 6, 7: leak under a parked car, fan waits for the boom
        street_base(r, I); car(r, I, 0.0, t)
        box(r, I, (0.45, 0.22, 0.0), (0.7, 0.18, 0.7), TANKC, spec=1.0)
        pr = 0.25 + 0.55*cl((t - st(5))/1.6)
        I.append(it(r, 'cyl', M(T(0.3, 0.012, 0.4), S(pr, 0.01, pr*0.7)), FUEL, emis=0.3, spec=2.0))
        for j in range(3):
            u2 = ((t*1.8 + j*0.33) % 1); sph(r, I, (0.4, 0.13 - 0.12*u2, 0.25), 0.03, FUEL, emis=0.4)
        waiting = t < T_NOPE
        if waiting:
            hp = [(1.39, 1.62, 1.22), (1.78, 1.62, 1.34)]     # covering his ears
            guy(r, I, t, face=-0.3, jaw=1.5 if s == 6 else 0.6, hands=hp, lean=0.15)
        else:
            guy(r, I, t, face=-0.3, jaw=0.3, arms=0.6, lean=-0.05)
        if t > T_FIRE: flames(r, I, t, (0.3, 0.0, 0.45), w=1.1, h=0.45 + 0.15*pop(t, T_FIRE, 0.5))
        redx(r, I, (0.3, 1.5, 0.9), pop(t, wt(7, 'not')), 0.55)
def tank_body(r, I, fill, t):
    w, h = 2.4, 1.2
    box(r, I, (0, -h/2 - 0.04, -0.3), (w + 0.1, 0.08, 0.7), TANKC, spec=1.2)
    box(r, I, (0, h/2 + 0.04, -0.3), (w + 0.1, 0.08, 0.7), TANKC, spec=1.2)
    for sx in (-1, 1): box(r, I, (sx*(w/2 + 0.04), 0, -0.3), (0.08, h + 0.16, 0.7), TANKC, spec=1.2)
    box(r, I, (0, 0, -0.62), (w, h, 0.04), (0.3, 0.32, 0.35))
    fh = h*fill
    box(r, I, (0, -h/2 + fh/2, -0.35), (w - 0.02, fh, 0.5), FUEL, emis=0.25, spec=1.8)
    for j in range(5):            # gentle slosh highlight
        x = -1.0 + 0.5*j; box(r, I, (x, -h/2 + fh + 0.01*math.sin(t*4 + j), -0.08), (0.42, 0.02, 0.02), (1, 0.9, 0.5), emis=0.6)
    cyl(r, I, (0.9, h/2 + 0.08, -0.3), (0.9, h/2 + 0.4, -0.3), 0.12, TANKC, spec=1.2)
def tank(r, I, t, s):
    if s == 2:
        tank_body(r, I, 0.97, t); check(r, I, (0, 0.05, 0.45), pop(t, wt(2, 'safe')), 0.7)
    elif s == 3:
        tank_body(r, I, 0.4, t)
        redx(r, I, (0, -0.25, 0.4), pop(t, wt(3, 'explode')), 0.45)
        if t > wt(3, 'only') - 0.2:
            for j in range(14):
                a = RNG[800 + j]; u2 = ((t*0.5 + a[0]) % 1)
                sph(r, I, (-1.0 + 2.0*a[1], -0.1 + 0.6*u2, -0.3 + 0.3*a[2]), 0.06 + 0.06*u2, VAPOR, alpha=0.55, order=5, emis=0.3)
        if t > wt(3, 'burns'): flames(r, I, t, (0.0, 0.25, -0.3), w=1.6, h=0.25*pop(t, wt(3, 'burns'), 0.4) + 0.01, n=7, seed=40)
    else:
        tank_body(r, I, 0.97, t)
        if t > wt(4, 'air'):
            u = pop(t, wt(4, 'air'))
            for k in range(3):
                sph(r, I, (-0.6 + 0.6*k, 0.56, -0.1), 0.07*u, (1, 1, 1), alpha=0.6, order=5)
                redx(r, I, (-0.6 + 0.6*k, 0.56, 0.2), u, 0.12)
SETF = dict(street=street, tank=tank)
def arrows(t): return []
def fireball(out, t, c=(0.0, 1.0, 0.0), base=0):
    for j in range(110):
        a = RNG[base + j]; u = (t*0.55 + a[0]) % 1
        th = a[1]*6.283; ph = (a[2] - 0.3)*2.2; q = 0.3 + 1.6*u*(0.5 + a[3])
        col = mix((1.0, 0.95, 0.5), (0.9, 0.2, 0.02), cl(u*1.6)) if u < 0.7 else mix((0.9, 0.2, 0.02), (0.15, 0.12, 0.12), (u - 0.7)/0.3)
        out.append([c[0] + q*math.cos(th)*math.cos(ph), c[1] + 0.1 + q*0.7*math.sin(ph) + 1.1*u, c[2] - 0.6 + q*math.sin(th)*math.cos(ph)*0.5, 0.13 + 0.2*u, *col])
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'street' and s in (0, 8, 9): fireball(out, t)
    if s_ == 'tank':
        for j in range(120): a = RNG[600 + j]; out.append([(a[0] - .5)*14, (a[1] - .5)*8, -6 - 4*a[2], 0.02, 0.6, 0.7, 1.0])
    burst(out, t, T_CRASH, (-2.2, 0.7, 0.3), 3600, 70, (1.0, 0.85, 0.3), sp=1.6, r=0.03)
    burst(out, t, T_NOPE, (0.3, 0.6, 0.8), 3700, 130, (0.3, 1.0, 0.5))
    burst(out, t, wt(2, 'safe'), (0.0, 0.05, 0.45), 3300, 60, (0.3, 1.0, 0.5), sp=1.4, r=0.03)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(car=np.array([0.0, 1.0, 0.0]), tank=np.array([0.0, 0.3, 0.0]), liquid=np.array([-0.6, -0.3, 0.0]),
                vapor=np.array([0.4, 0.35, -0.2]), top=np.array([0.0, 0.56, 0.0]), puddle=np.array([0.3, 0.05, 0.45]),
                fan=np.array([1.6, 1.7, 1.2]), wall=np.array([-2.4, 1.2, 0.3]), pyro=np.array([0.3, 0.1, 0.1]))
IMPACTS = [(0.05, 1.0), (wt(0, 'car'), 0.7), (T_CRASH, 1.0), (wt(1, 'explode'), 0.7), (wt(2, 'safe'), 0.8), (wt(3, 'explode'), 0.7),
           (wt(3, 'burns'), 0.8), (wt(4, 'air'), 0.7), (wt(5, 'boom'), 1.0), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_FIRE, 0.8),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_CRASH, wt(5, 'boom'), T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
