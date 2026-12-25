"""Microwaves don't cook from the inside out (physics myth, brand TLTY 2i). Sets: kitchen, cut (food cross-section), pie, piecut, frozen.
Hungry guy = generic low-poly figure. Hidden loop detail: in the first shot a tiny blue ice cube already pokes out of the middle of the
spinning dinner; the frozen-dinner beat explains it."""
import kit
from kit import *
K0 = ((0.0, 1.45, 2.6), (0.0, 1.15, 0.0), 52)
K1 = ((0.15, 1.4, 2.25), (0.0, 1.12, 0.0), 50)
SPEC = [
 (0, None, 'kitchen', K0, K1),
 (0, 'microwaves', 'kitchen', ((0.0, 1.25, 1.4), (0.0, 1.08, 0.0), 48), ((0.0, 1.22, 1.2), (0.0, 1.06, 0.0), 46)),
 (1, None, 'cut', ((0.0, 0.1, 4.4), (0.0, 0.0, 0.0), 52), ((0.3, 0.15, 3.9), (0.0, 0.0, 0.0), 50)),
 (1, 'inside', 'cut', ((-0.6, 0.2, 3.4), (0.0, 0.0, 0.0), 50), ((-0.5, 0.2, 3.1), (0.0, 0.0, 0.0), 48)),
 (2, None, 'cut', ((0.0, 0.1, 4.8), (0.0, 0.0, 0.0), 54), ((0.0, 0.1, 4.4), (0.0, 0.0, 0.0), 52)),
 (2, 'inch', 'cut', ((-0.4, 0.25, 2.8), (-0.55, 0.15, 0.0), 50), ((-0.38, 0.25, 2.5), (-0.55, 0.15, 0.0), 48)),
 (3, None, 'cut', ((0.3, 0.15, 4.2), (0.0, 0.0, 0.0), 52), ((0.2, 0.15, 3.7), (0.0, 0.0, 0.0), 50)),
 (3, 'outside', 'cut', ((0.0, 0.1, 3.3), (0.0, 0.0, 0.0), 50), ((0.0, 0.1, 3.0), (0.0, 0.0, 0.0), 48)),
 (4, None, 'pie', ((0.9, 1.6, 3.6), (0.0, 1.35, 0.9), 54), ((0.8, 1.6, 3.2), (0.0, 1.35, 0.9), 52)),
 (4, 'so', 'pie', ((-0.4, 1.55, 2.9), (0.0, 1.45, 0.9), 52), ((-0.35, 1.55, 2.7), (0.0, 1.45, 0.9), 50)),
 (5, None, 'pie', ((0.05, 1.7, 1.85), (0.0, 1.62, 0.9), 44), ((0.05, 1.7, 1.7), (0.0, 1.62, 0.9), 40)),
 (6, None, 'piecut', ((0.0, 0.5, 4.2), (0.0, 0.0, 0.0), 52), ((0.2, 0.5, 3.8), (0.0, 0.0, 0.0), 50)),
 (6, 'pass', 'piecut', ((-0.7, 0.3, 2.6), (-0.4, 0.05, 0.0), 48), ((-0.6, 0.3, 2.3), (-0.4, 0.05, 0.0), 46)),
 (7, None, 'frozen', ((0.0, 1.6, 2.6), (0.0, 1.0, 0.0), 54), ((0.2, 1.55, 2.3), (0.0, 1.0, 0.0), 52)),
 (7, 'icy', 'frozen', ((0.0, 1.45, 1.3), (0.0, 0.95, 0.0), 48), ((0.0, 1.4, 1.15), (0.0, 0.95, 0.0), 46)),
 (8, None, 'kitchen', ((0.6, 1.5, 3.0), (0.0, 1.15, 0.0), 54), ((0.5, 1.5, 2.7), (0.0, 1.15, 0.0), 52)),
 (9, None, 'kitchen', ((0.3, 1.45, 2.8), (0.0, 1.15, 0.0), 54), K1),
 (9, 'hoped', 'kitchen', K1, K0),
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
COUNTER = (0.85, 0.85, 0.82); TILE = (0.75, 0.85, 0.9); OVEN = (0.88, 0.88, 0.9); DARKG = (0.12, 0.13, 0.15)
COLD = (0.35, 0.6, 1.0); HOT = (1.0, 0.25, 0.05); WARM = (1.0, 0.6, 0.15); FOOD = (0.85, 0.6, 0.3); CRUST = (0.92, 0.75, 0.45)
FILL = (0.75, 0.1, 0.25); WAVE = (1.0, 0.95, 0.3); SHIRT = (0.2, 0.55, 0.45)
BGS = dict(kitchen=(0.75, 0.85, 0.9), cut=(0.05, 0.05, 0.1), pie=(0.75, 0.85, 0.9), piecut=(0.05, 0.05, 0.1), frozen=(0.6, 0.75, 0.9))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (16.0, 60.0)
T_NOPE = wt(6, 'nope'); T_X = wt(1, "don't"); T_BURN = wt(4, 'burns'); T_ICY = wt(7, 'icy')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def guy(r, I, t, x=0.0, z=0.0, face=0.0, jaw=0.0, cheer=False, hands=None, arms=0.0, lean=0.0, eyes=None):
    person(r, I, M(T(x, 0, z), RY(face)), t, coat=SHIRT, legs=(0.2, 0.25, 0.45), hair=(0.15, 0.1, 0.06), jaw=jaw, cheer=cheer, hands=hands, arms=arms, lean=lean, eyes=eyes)
def heat_col(h): return mix(COLD, WARM, cl(h*2)) if h < 0.5 else mix(WARM, HOT, cl(h*2 - 1))
def dinner(r, I, p, t, spin=0.0, ice=True, s=1.0):
    p = np.asarray(p, float)
    I.append(it(r, 'cyl', M(T(*p), RY(spin), S(0.32*s, 0.03, 0.32*s)), WHITE, spec=1.0))
    I.append(it(r, 'rb', M(T(*(p + np.array([0, 0.07*s, 0]))), RY(spin), S(0.2*s, 0.06*s, 0.14*s)), FOOD))
    if ice: I.append(it(r, 'box', M(T(*(p + np.array([0, 0.14*s, 0]))), RY(spin + 0.4), S(0.035*s)), COLD, emis=0.5, spec=1.6))
def microwave(r, I, t, on=1.0, door=0.0, mx=0.0):
    glow = on*(0.85 + 0.15*math.sin(t*30))
    box(r, I, (mx, 1.25, -0.2), (1.1, 0.06, 0.7), OVEN, spec=0.8); box(r, I, (mx, 0.65, -0.2), (1.1, 0.06, 0.7), OVEN, spec=0.8)
    box(r, I, (mx - 0.52, 0.95, -0.2), (0.06, 0.65, 0.7), OVEN, spec=0.8); box(r, I, (mx + 0.38, 0.95, -0.2), (0.34, 0.65, 0.7), OVEN, spec=0.8)
    box(r, I, (mx - 0.12, 0.95, -0.53), (0.8, 0.6, 0.04), mix((0.3, 0.3, 0.3), (1.0, 0.7, 0.3), glow), emis=0.9*glow)
    box(r, I, (mx - 0.12, 0.95, 0.16), (0.74, 0.54, 0.02), mix((0.4, 0.4, 0.42), (1.0, 0.8, 0.4), 0.4*glow), alpha=0.22, order=4, spec=1.8)
    for k in range(3): box(r, I, (mx + 0.38, 1.1 - 0.12*k, 0.18), (0.08, 0.06, 0.02), (0.2, 1.0, 0.4) if k == 0 else (0.6, 0.6, 0.6), emis=0.6 if k == 0 else 0)
    dinner(r, I, (mx - 0.12, 0.69, -0.15), t, spin=t*1.6, s=0.95)
def kitchen_room(r, I):
    box(r, I, (0, -0.05, 0), (12, 0.1, 10), (0.55, 0.45, 0.35), spec=0.2); box(r, I, (0, 3.0, -1.0), (12, 6, 0.2), TILE, mat=1)
    box(r, I, (0, 0.3, -0.3), (3.6, 0.6, 1.0), (0.4, 0.28, 0.18)); box(r, I, (0, 0.62, -0.3), (3.7, 0.04, 1.05), COUNTER, spec=0.8)
def kitchen(r, I, t, s):
    kitchen_room(r, I); microwave(r, I, t)
    if s == 8: guy(r, I, t, x=1.1, z=0.5, face=-0.5, arms=1.0, jaw=0.8)
CX = 0.0
def section(r, I, t, heat_fn, w=1.4, h=1.2, n=6, label_core=None):
    """food cut open: concentric rectangles from outside (k=0) to core (k=n-1); colour from heat_fn(k/(n-1))."""
    box(r, I, (0, -h/2 - 0.08, -0.2), (w + 1.0, 0.06, 1.4), WHITE, spec=1.0)
    box(r, I, (0, 0, -0.3), (w, h, 0.5), FOOD)
    for k in range(n):
        f = k/(n - 1); ww = w*(1 - 0.85*f); hh = h*(1 - 0.85*f)
        box(r, I, (0, 0, -0.04 + 0.01*k), (ww, hh, 0.02), heat_col(heat_fn(f)), emis=0.35*heat_fn(f))
def waves(r, I, t, t0, x0, x1, y=0.0, depth=0.35, col=WAVE, n=34, pass_=False):
    u = t - t0
    if u <= 0: return
    for j in range(n):
        f = j/n; x = x0 + (x1 - x0)*f
        front = x0 + (x1 - x0)*cl(u/0.6)
        if (x1 > x0 and x > front) or (x1 < x0 and x < front): continue
        amp = 0.12
        if not pass_ and abs(x - x1) < depth: amp *= max(0, (abs(x - x1) - 0.0)/depth)
        yy = y + amp*math.sin(f*22 - t*14)
        sph(r, I, (x, yy, 0.15), 0.035, col, emis=1.2)
def cut(r, I, t, s):
    if s == 1:
        section(r, I, t, lambda f: 0.15 + 0.15*f)
        if t > T_X - 0.2:
            u = cl((t - (T_X - 0.2))/0.4)
            for a in range(4):
                th = a*1.571 + 0.785; tip = np.array([0.6*math.cos(th)*u, 0.6*math.sin(th)*u, 0.25])
                cyl(r, I, (0, 0, 0.25), tip, 0.03, HOT, emis=0.6); spike(r, I, tip, tip*1.25 + np.array([0, 0, 0.06]), 0.07, HOT, emis=0.6)
            redx(r, I, (0, 0, 0.45), pop(t, wt(1, 'inside')), 0.4)
    elif s == 2:
        h = pop(t, wt(2, 'heat'), 0.5)
        section(r, I, t, lambda f: (0.95*h if f < 0.2 else 0.1))
        waves(r, I, t, st(2) + 0.1, -2.2, -0.7, depth=0.25)
        waves(r, I, t, st(2) + 0.1, 2.2, 0.7, depth=0.25)
        if t > wt(2, 'inch'):
            u = pop(t, wt(2, 'inch'))
            box(r, I, (-0.7 + 0.1, 0.72, 0.0), (0.2*u + 0.01, 0.03, 0.03), WHITE, emis=0.8)
            for sx in (-0.7, -0.5): box(r, I, (sx, 0.72, 0.0), (0.02, 0.12*u + 0.01, 0.03), WHITE, emis=0.8)
    else:
        p = 0.1 + 0.4*cl((t - wt(3, 'later'))/1.4)
        section(r, I, t, lambda f: max(0.1, 0.95 - 2.0*max(0, f - p)))
        for k in range(4):
            a = k*1.571; u = (t*0.9 + k*0.25) % 1; r0 = 0.7 - 0.45*u
            q = np.array([r0*math.cos(a), r0*math.sin(a), 0.25]); q2 = q*0.7
            if t > wt(3, 'from'): cyl(r, I, q, q2, 0.035, WARM, emis=0.7); spike(r, I, q2, q2*0.75, 0.08, WARM, emis=0.7)
def pie(r, I, p, t, bite=0.0, s=1.0):
    p = np.asarray(p, float)
    I.append(it(r, 'cyl', M(T(*p), S(0.32*s, 0.08*s, 0.32*s)), CRUST, spec=0.4))
    I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.08*s, 0]))), S(0.3*s, 0.02*s, 0.3*s)), mix(CRUST, (0.8, 0.55, 0.3), 0.3)))
    if bite > 0:
        I.append(it(r, 'sph', M(T(*(p + np.array([0.22*s, 0.06*s, 0.12*s]))), S(0.12*s*bite, 0.07*s*bite, 0.12*s*bite)), FILL, emis=0.6))
def pie_set(r, I, t, s):
    kitchen_room(r, I); microwave(r, I, t, on=0.0, mx=-1.1)
    burned = t > T_BURN
    hp = (0.18, 1.5 + (0.05*math.sin(t*25) if burned else 0), 1.05)
    guy(r, I, t, x=0.0, z=0.9, jaw=1.8 if burned else 0.3, cheer=burned and s == 4, hands=[None, hp] if not burned else None, eyes=(1.0, 0.3, 0.1) if burned else None)
    if not burned or s == 5:
        pie(r, I, (0.7, 0.66, -0.1) if s == 5 else (0.18, 1.44, 1.08), t, bite=1.0 if burned else 0.0, s=0.6 if s != 5 else 1.0)
    else:
        pie(r, I, (0.7, 0.66, -0.1), t, bite=1.0)
def piecut(r, I, t, s):
    box(r, I, (0, -0.33, -0.2), (3.6, 0.06, 1.4), WHITE, spec=1.0)
    hot = max(0.25*cl((t - st(6))/1.0), pop(t, wt(6, 'pass'), 0.4))
    box(r, I, (0, -0.2, -0.2), (2.6, 0.22, 0.6), CRUST, spec=0.3)                       # bottom crust
    box(r, I, (0, 0.22, -0.2), (2.6, 0.2, 0.6), CRUST, spec=0.3)                        # top crust
    box(r, I, (0, 0.01, -0.2), (2.5, 0.22, 0.58), mix(FILL, HOT, hot), emis=0.2 + 0.7*hot)
    for sx in (-1.33, 1.33): box(r, I, (sx, 0.01, -0.2), (0.12, 0.62, 0.6), CRUST)
    for k, x in enumerate((-0.8, 0.0, 0.8)):
        u = t - (wt(6, 'dry') + 0.1*k)
        if u > 0:
            yy = 1.4 - 2.2*cl(u/0.8)
            for j in range(8):
                y = yy + 0.12*j
                if y < 0.12 and t < wt(6, 'pass'): continue
                if y > 1.4: continue
                sph(r, I, (x + 0.08*math.sin(j*1.8 - t*14), max(y, 0.05), 0.12), 0.04, WAVE, emis=1.2)
    if t > wt(6, 'pass'):
        for j in range(16):
            a = RNG[300 + j]; u = (t*0.8 + a[0]) % 1
            sph(r, I, (-1.1 + 2.2*a[1], 0.38 + 0.8*u, -0.1), 0.05*(1 - u)*hot + 0.001, (1, 1, 1), alpha=0.5, order=5)
def frozen(r, I, t, s):
    kitchen_room(r, I)
    box(r, I, (0, 0.68, 0.1), (1.2, 0.06, 0.8), (0.2, 0.2, 0.22), spec=1.0)            # black tray
    for (x, z) in ((-0.38, 0.1), (0.38, 0.1)): box(r, I, (x, 0.74, z), (0.4, 0.08, 0.6), HOT, emis=0.5)
    box(r, I, (0, 0.76, 0.1), (0.34, 0.1, 0.6), COLD, emis=0.3, spec=1.6)
    for j in range(10):
        a = RNG[400 + j]; I.append(it(r, 'box', M(T(-0.12 + 0.24*a[0], 0.84 + 0.03*a[1], -0.15 + 0.5*a[2]), RY(a[3]*3), RX(0.6), S(0.04)), (0.85, 0.95, 1.0), emis=0.4, spec=2.0))
    stab = T_ICY; d = t - stab
    fy = 1.25 - 0.4*cl((d + 0.15)/0.15) + (0.05*math.sin(d*60)*math.exp(-d*6) if d > 0 else 0)
    cyl(r, I, (0.05, fy, 0.25), (0.05, fy + 0.55, 0.55), 0.02, (0.75, 0.75, 0.8), spec=1.5)
    for k in range(3): cyl(r, I, (0.02 + 0.03*k, fy - 0.12, 0.2), (0.02 + 0.03*k, fy, 0.25), 0.008, (0.75, 0.75, 0.8), spec=1.5)
    guy(r, I, t, x=0.0, z=-0.6, jaw=1.6 if d > 0 else 0.3, eyes=None)
    for k in range(2):
        u = ((t*0.6 + k*0.5) % 1)
        sph(r, I, (-0.38 + 0.76*k, 0.85 + 0.6*u, 0.1), 0.07*(1 - u) + 0.001, (1, 1, 1), alpha=0.4, order=5)
SETF = dict(kitchen=kitchen, cut=cut, pie=pie_set, piecut=piecut, frozen=frozen)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('cut', 'piecut'):
        for j in range(120): a = RNG[600 + j]; out.append([(a[0] - .5)*14, (a[1] - .5)*8, -6 - 4*a[2], 0.02, 0.6, 0.7, 1.0])
    burst(out, t, wt(1, 'inside'), (0, 0, 0.45), 3600, 90, (0.95, 0.2, 0.15))
    burst(out, t, T_BURN, (0.0, 1.56, 1.15), 3500, 40, (1.0, 0.5, 0.1), sp=1.2, r=0.025)
    burst(out, t, T_NOPE, (0.0, 0.3, 0.8), 3700, 130, (0.3, 1.0, 0.5))
    burst(out, t, T_ICY, (0.0, 0.9, 0.2), 3300, 40, (0.7, 0.9, 1.0), sp=1.0, r=0.02)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(core=np.array([0.0, 0.0, 0.0]), edge=np.array([-0.62, 0.3, 0.0]), filling=np.array([0.0, 0.05, 0.0]),
                crust=np.array([-0.3, 0.3, 0.0]), ice=np.array([0.0, 0.84, 0.1]), dinner=np.array([-0.12, 0.72, -0.15]),
                pie=np.array([0.18, 1.5, 1.08]), oven=np.array([-0.12, 1.1, 0.16]))
IMPACTS = [(0.05, 1.0), (wt(0, 'microwaves'), 0.6), (T_X, 0.8), (wt(1, 'inside'), 1.0), (wt(2, 'inch'), 0.8), (wt(3, 'outside'), 0.6),
           (T_BURN, 1.0), (wt(4, 'so'), 0.6), (wt(5, 0), 1.0), (T_NOPE, 1.0), (wt(6, 'pass'), 0.8), (T_ICY, 1.0),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'inside'), T_BURN, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
