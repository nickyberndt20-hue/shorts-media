"""Newton's apple: it never hit his head (history myth, brand TLTY 2i). Sets: tree, bonk, college, farm, garden, space.
Young Newton = generic low-poly figure with long 1600s hair (no likeness). Hidden loop detail: a pale Moon already hangs in the sky of the
first shot; the 'twenty more years' beat shows the Moon and the apple pulled by the same Earth."""
import kit
from kit import *
TREE0 = ((0.55, 1.55, 3.6), (-0.2, 1.65, 0.0), 54)
TREE1 = ((0.45, 1.6, 3.2), (-0.2, 1.7, 0.0), 52)
SPEC = [
 (0, None, 'tree', TREE0, TREE1),
 (0, 'newton', 'tree', ((0.25, 1.9, 1.5), (0.0, 1.9, 0.0), 50), ((0.22, 1.95, 1.3), (0.0, 1.95, 0.0), 48)),
 (1, None, 'tree', ((1.2, 1.2, 3.0), (0.0, 1.2, 0.0), 54), ((1.0, 1.2, 2.7), (0.0, 1.1, 0.0), 52)),
 (1, 'head', 'tree', ((0.6, 0.6, 1.6), (0.3, 0.5, 0.0), 50), ((0.55, 0.55, 1.4), (0.3, 0.45, 0.0), 48)),
 (2, None, 'bonk', ((0.0, 1.7, 2.0), (0.0, 1.65, 0.0), 50), ((0.0, 1.7, 1.8), (0.0, 1.65, 0.0), 48)),
 (2, 'that', 'bonk', ((0.5, 1.9, 2.6), (0.0, 1.9, 0.0), 54), ((0.45, 1.9, 2.3), (0.0, 1.9, 0.0), 52)),
 (3, None, 'college', ((0.0, 2.6, 7.0), (0.0, 2.0, 0.0), 56), ((0.0, 2.4, 6.2), (0.0, 1.8, 0.0), 56)),
 (3, 'home', 'farm', ((1.0, 1.8, 6.0), (0.0, 1.4, 0.0), 56), ((0.9, 1.7, 5.4), (0.0, 1.4, 0.0), 56)),
 (4, None, 'garden', ((1.6, 1.3, 3.6), (-0.4, 1.6, 0.0), 54), ((1.4, 1.3, 3.2), (-0.4, 1.6, 0.0), 52)),
 (4, 'apple', 'garden', ((0.4, 1.2, 2.6), (-0.6, 1.4, 0.0), 52), ((0.35, 1.2, 2.3), (-0.6, 1.3, 0.0), 50)),
 (5, None, 'garden', ((0.2, 1.5, 4.0), (-0.5, 1.4, 0.0), 56), ((0.2, 1.5, 3.6), (-0.5, 1.4, 0.0), 56)),
 (5, 'always', 'garden', ((-0.3, 1.2, 2.6), (-0.6, 1.2, 0.0), 54), ((-0.3, 1.1, 2.3), (-0.6, 1.1, 0.0), 52)),
 (6, None, 'tree', ((1.0, 1.4, 3.6), (0.0, 1.6, 0.0), 54), ((0.8, 1.4, 3.2), (0.0, 1.6, 0.0), 52)),
 (6, 'gravity', 'tree', ((0.1, 1.6, 2.6), (0.0, 1.85, 0.0), 54), ((0.1, 1.6, 2.3), (0.0, 1.9, 0.0), 52)),
 (7, None, 'tree', ((0.05, 1.68, 0.95), (0.0, 1.66, 0.0), 44), ((0.05, 1.68, 0.8), (0.0, 1.66, 0.0), 40)),
 (8, None, 'space', ((0.0, 0.5, 9.0), (0.0, 0.0, 0.0), 54), ((0.0, 0.5, 8.0), (0.0, 0.0, 0.0), 54)),
 (8, 'twenty', 'space', ((2.0, 1.5, 6.5), (0.5, 0.0, 0.0), 54), ((1.8, 1.4, 6.0), (0.5, 0.0, 0.0), 52)),
 (9, None, 'tree', ((1.0, 1.6, 3.9), (-0.2, 1.6, 0.0), 56), ((0.8, 1.6, 3.5), (-0.2, 1.6, 0.0), 54)),
 (10, None, 'tree', ((0.8, 1.6, 3.9), (-0.2, 1.65, 0.0), 56), TREE1),
 (10, 'hoped', 'tree', TREE1, TREE0),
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
GRASS = (0.35, 0.6, 0.22); LEAF = (0.22, 0.5, 0.18); BARK = (0.42, 0.27, 0.14); APPLE = (0.9, 0.12, 0.08); COAT = (0.35, 0.22, 0.14)
STONE = (0.72, 0.66, 0.55); ROOF = (0.45, 0.2, 0.15); HAIR = (0.42, 0.28, 0.16)
BGS = dict(tree=(0.55, 0.75, 0.95), bonk=(0.45, 0.15, 0.55), college=(0.5, 0.55, 0.62), farm=(0.6, 0.78, 0.95), garden=(0.6, 0.78, 0.95), space=(0.02, 0.02, 0.06))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (16.0, 60.0)
T_NOPE = wt(8, 'nope'); T_BONK = wt(2, 'bonk'); T_DROP = wt(4, 'drop')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def apple(r, I, p, s=1.0):
    p = np.asarray(p, float); I.append(it(r, 'sph', M(T(*p), S(0.09*s, 0.085*s, 0.09*s)), APPLE, spec=1.3))
    cyl(r, I, p + np.array([0, 0.07*s, 0]), p + np.array([0.01, 0.13*s, 0]), 0.008*s, BARK)
    I.append(it(r, 'sph', M(T(*(p + np.array([0.04, 0.11, 0])*s)), S(0.04*s, 0.012*s, 0.025*s)), LEAF))
def tree(r, I, t, x=-0.9, z=-0.5):
    cyl(r, I, (x, 0, z), (x, 1.7, z), 0.16, BARK)
    for (bx, by) in ((-0.4, 1.5), (0.5, 1.6)): cyl(r, I, (x, 1.3, z), (x + bx, 1.3 + by*0.5, z + 0.1), 0.07, BARK)
    for (cx, cy, cz, rr) in ((0, 2.35, 0, 0.85), (0.7, 2.2, 0.2, 0.6), (-0.6, 2.15, 0.1, 0.6), (0.2, 2.8, -0.1, 0.55)):
        I.append(it(r, 'ico', M(T(x + cx, cy + 0.015*math.sin(t*2 + cx), z + cz), S(rr)), LEAF, spec=0.2))
    for j in range(9):
        a = RNG[50 + j]; th = a[0]*6.28; apple(r, I, (x + 0.85*math.cos(th)*a[1] + 0.3, 1.85 + 0.5*a[2], z + 0.55 + 0.2*a[3]), 0.9)
def ground(r, I, w=20):
    box(r, I, (0, -0.05, 0), (w, 0.1, w), GRASS, spec=0.1)
def newton(r, I, t, x=0.0, z=0.0, face=0.0, jaw=0.0, cheer=False, look=0.0, old=False, hands=None, arms=0.0, walk=0.0):
    P = M(T(x, 0.0, z), RY(face), RX(-look))
    hc = (0.92, 0.92, 0.9) if old else HAIR
    person(r, I, P, t, coat=COAT, legs=(0.25, 0.2, 0.15), hair=hc, jaw=jaw, cheer=cheer, hands=hands, arms=arms, seed=walk)
    for sx in (-1, 1): I.append(it(r, 'sph', M(P, T(sx*0.165, 1.52, -0.07), S(0.065, 0.2, 0.08)), hc))       # long 1600s hair
    box(r, I, wp(P, (0, 1.42, 0.17)), (0.14, 0.06, 0.04), WHITE, rot=RY(face))                                 # collar
def sky_moon(r, I, p=(1.6, 4.4, -6.0)): sph(r, I, p, 0.35, (0.95, 0.95, 0.88), emis=0.6)
def tree_set(r, I, t, s):
    ground(r, I); tree(r, I, t); sky_moon(r, I)
    if s == 0:
        u = cl((t - 0.0)/max(0.5, st(1)))
        apple(r, I, (0.05, 2.75 - 0.55*u, 0.08), 1.1)
        newton(r, I, t, look=0.25, jaw=0.6)
    elif s == 1:
        u = ss(st(1), wt(1, 'head') + 0.1, t)
        p = (0.05 + 0.4*u, 2.2 - 2.12*u + 0.08*max(0, math.sin((t - wt(1, 'head'))*14))*max(0, 1 - (t - wt(1, 'head'))*2) if t > wt(1, 'head') else 2.2 - 2.12*u, 0.08 + 0.2*u)
        apple(r, I, p, 1.1); newton(r, I, t, look=0.2*(1 - u), jaw=0.5)
        if t > wt(1, 'never') - 0.05: redx(r, I, (0.0, 2.05, 0.3), pop(t, wt(1, 'never')), 0.35)
    elif s == 6:
        newton(r, I, t, cheer=t > wt(6, 'gravity'), jaw=1.2 if t > wt(6, 'gravity') else 0.3)
        apple(r, I, (0.35, 0.08, 0.3), 1.1)
        u = pop(t, wt(6, 'gravity'))
        if u > 0.01: sph(r, I, (0.0, 2.35, 0.0), 0.16*u, (1.0, 0.95, 0.5), emis=1.0); cyl(r, I, (0, 2.17, 0), (0, 2.22, 0), 0.07*u, GREY)
    elif s == 7: newton(r, I, t, jaw=1.6, cheer=True)
    elif s == 9: newton(r, I, t, old=True, arms=1.0, jaw=0.8)
    else: newton(r, I, t, look=0.25, jaw=0.6); apple(r, I, (0.05, 2.75 - 0.25*cl((t - st(10))/1.5), 0.08), 1.1)
def bonk(r, I, t, s):
    box(r, I, (0, -0.05, 0), (8, 0.1, 8), (0.55, 0.3, 0.6))
    tb = T_BONK
    if t < wt(2, 'that') - 0.05:
        newton(r, I, t, jaw=0.4, hands=[(-0.45, 1.25 + 0.05*math.sin(t*10), 0.25), (0.45, 1.25 + 0.05*math.sin(t*10 + 1), 0.25)])
        I.append(it(r, 'box', M(T(0.0, 1.15, 0.32), RX(-0.4), S(0.5, 0.35, 0.02)), CREAM))      # his notes: no bonk anywhere
        if t > wt(2, 'said'): redx(r, I, (0.0, 1.15, 0.4), pop(t, wt(2, 'said')), 0.3)
    else:
        hit = t > tb
        newton(r, I, t, jaw=1.6 if hit else 0.5, look=-0.25*pop(t, tb, 0.15) if hit else 0.0)
        y = 2.9 - 1.0*cl((t - (tb - 0.25))/0.25) if not hit else 1.9 + 1.6*(t - tb) - 4.0*(t - tb)**2
        apple(r, I, (0.15*(t - tb) if hit else 0.0, y, 0.0), 1.8)
        if hit:
            for k in range(6):
                a = t*4 + k*1.047; sp = (0.35*math.cos(a), 2.05 + 0.08*math.sin(t*8 + k), 0.35*math.sin(a))
                spike(r, I, sp, (sp[0], sp[1] + 0.12, sp[2]), 0.06, GOLD, emis=0.8)
def college(r, I, t, s):
    ground(r, I); box(r, I, (0, -0.04, 1.0), (1.4, 0.1, 8), (0.6, 0.55, 0.45))
    box(r, I, (0, 1.6, -1.0), (6.0, 3.2, 1.4), STONE, spec=0.2)
    for x in (-2.6, 2.6): box(r, I, (x, 2.4, -1.0), (0.8, 4.8, 1.6), STONE, spec=0.2); spike(r, I, (x, 4.8, -1.0), (x, 5.6, -1.0), 0.55, ROOF)
    for x in (-1.6, -0.8, 0.8, 1.6): box(r, I, (x, 2.3, -0.28), (0.4, 0.7, 0.05), (0.3, 0.35, 0.45), spec=1.0)
    u = ss(wt(3, 'closed'), wt(3, 'closed') + 0.35, t)
    for sx in (-1, 1): box(r, I, (sx*(0.6 - 0.3*u), 0.9, -0.25), (0.6, 1.8, 0.08), DKWOOD)
    if u > 0.9:
        for a in (0.5, -0.5): box(r, I, (0, 0.9, -0.18), (1.4, 0.14, 0.05), (0.85, 0.75, 0.4), rot=RZ(a))
    newton(r, I, t, x=0.2 + 0.8*ss(wt(3, 'closed'), en(3), t), z=1.0, face=0.3, jaw=0.9 if u > 0.5 else 0.2)
def farm(r, I, t, s):
    ground(r, I); tree(r, I, t, x=1.6, z=-1.2)
    box(r, I, (-0.6, 1.1, -1.5), (2.6, 2.2, 1.6), STONE, spec=0.2)
    I.append(it(r, 'box', M(T(-0.6, 2.4, -1.5), RZ(0.785), S(1.4, 1.4, 1.7)), ROOF))
    box(r, I, (-0.6, 0.6, -0.69), (0.5, 1.2, 0.05), DKWOOD)
    for x in (-1.4, 0.2): box(r, I, (x, 1.5, -0.69), (0.4, 0.4, 0.04), (0.95, 0.85, 0.5), emis=0.4)
    w = ss(wt(3, 'home'), en(3) + 0.3, t); newton(r, I, t, x=1.8 - 1.6*w, z=0.4, face=-1.2, arms=0.6, walk=1)
def garden(r, I, t, s):
    ground(r, I); tree(r, I, t); sky_moon(r, I)
    newton(r, I, t, x=0.1, z=0.55, face=-0.7, look=0.15 if s == 4 else 0.05, jaw=0.8 if t > T_DROP else 0.2)
    x0, z0 = -0.65, 0.2
    if s == 4:
        y = 1.95 if t < T_DROP else max(0.08, 1.95 - 4.9*(t - T_DROP)**2*1.6)
    else: y = 1.95 if t < wt(5, 'straight') else 1.95 - 1.87*cl((t - wt(5, 'straight'))/0.55)
    apple(r, I, (x0, y, z0), 1.2)
    if s == 5:
        for k in range(9): box(r, I, (x0, 0.15 + 0.22*k, z0), (0.02, 0.1, 0.02), WHITE, emis=0.8*pop(t, st(5) + 0.05*k))
        u = pop(t, wt(5, 'down'))
        if u > 0.01:
            b = np.array([x0 + 0.3, 1.3, z0]); tip = b - np.array([0, 0.8*u, 0])
            cyl(r, I, b, tip + np.array([0, 0.18, 0]), 0.04, (0.2, 0.9, 0.35), emis=0.5); spike(r, I, tip + np.array([0, 0.18, 0]), tip, 0.1, (0.2, 0.9, 0.35), emis=0.5)
def space(r, I, t, s):
    E = np.array([0.0, 0.0, 0.0]); sph(r, I, E, 1.0, (0.2, 0.45, 0.9), spec=0.6)
    for (cx, cy, cz, rr) in ((0.4, 0.5, 0.6, 0.45), (-0.5, -0.2, 0.7, 0.4), (0.1, -0.6, 0.7, 0.35)): sph(r, I, (cx, cy, cz), rr, (0.25, 0.6, 0.25))
    a = 0.6 + 0.5*(t - st(8)); m = np.array([3.0*math.cos(a), 0.4*math.sin(a), -3.0*math.sin(a)]); sph(r, I, m, 0.3, (0.85, 0.85, 0.8), emis=0.3)
    for k in range(40): b = 6.283*k/40; box(r, I, (3.0*math.cos(b), 0.4*math.sin(b), -3.0*math.sin(b)), (0.04, 0.04, 0.04), WHITE, emis=0.6)
    ap = np.array([0.0, 1.35 - 0.1*math.sin(t*3), 0.3]); apple(r, I, ap, 2.0)
    u = pop(t, wt(8, 'theory'))
    for p0 in (m, ap):
        d = E - p0; L = np.linalg.norm(d); dd = d/L; tip = p0 + dd*min(L - 1.05, 0.9)*u
        if u > 0.02: cyl(r, I, p0 + dd*0.3, tip, 0.04, (1.0, 0.85, 0.2), emis=0.7); spike(r, I, tip, tip + dd*0.22, 0.1, (1.0, 0.85, 0.2), emis=0.7)
SETF = dict(tree=tree_set, bonk=bonk, college=college, farm=farm, garden=garden, space=space)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'space':
        for j in range(200): a = RNG[600 + j]; out.append([(a[0] - .5)*30, (a[1] - .5)*30, -12 - 6*a[2], 0.03, 1, 1, 1])
    if s_ in ('tree', 'garden', 'farm'):
        for j in range(25): a = RNG[900 + j]; u = (t*0.15 + a[0]) % 1; out.append([-2.5 + 5*a[1], 2.8 - 2.8*u, -1 + 2*a[2], 0.02, 0.5, 0.75, 0.3])
    burst(out, t, wt(1, 'never'), (0.0, 2.05, 0.3), 3600, 90, (0.95, 0.2, 0.15))
    burst(out, t, T_BONK, (0.0, 1.95, 0.1), 3500, 35, (1.0, 0.9, 0.3), sp=1.2, r=0.03)
    burst(out, t, T_NOPE, (0.0, 1.4, 0.8), 3700, 130, (0.3, 1.0, 0.5))
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(head=np.array([0.0, 1.85, 0.1]), apple=np.array([-0.65, 1.95, 0.2]), ground_apple=np.array([0.45, 0.1, 0.28]),
                college=np.array([0.0, 0.9, -0.2]), farm=np.array([-0.6, 2.2, -1.5]), moon=np.array([3.0, 0.4, 0.0]), earth=np.array([0.0, 1.0, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(1, 'never'), 1.0), (wt(1, 'head'), 0.7), (T_BONK, 1.0), (wt(3, 'closed'), 0.8), (wt(3, 'home'), 0.6),
           (wt(4, 'drop'), 0.8), (wt(5, 'straight'), 0.7), (wt(6, 'gravity'), 1.0), (wt(7, 0), 1.0), (T_NOPE, 1.0), (wt(8, 'twenty'), 0.8),
           (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'never'), T_BONK, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
