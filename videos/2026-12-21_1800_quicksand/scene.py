"""Quicksand can't pull you under (physics myth, brand TLTY 2i). Sets: pit, movie, dense, float, yank, car, escape. The explorer is a generic figure, no likeness."""
import kit
from kit import *
HERO0 = ((0.5, 1.7, 4.6), (0.0, 0.9, 0.0), 56)
HERO = ((-0.4, 1.6, 5.0), (0.0, 0.9, 0.0), 56)
SPEC = [
 (0, None, 'pit', HERO0, HERO),
 (0, 'about', 'pit', ((-1.0, 0.7, 3.2), (0.0, 1.0, 0.0), 56), ((-0.8, 0.7, 2.8), (0.0, 1.0, 0.0), 56)),
 (1, None, 'pit', ((1.0, 2.6, 4.4), (0.0, 0.5, 0.0), 56), ((0.7, 2.4, 3.9), (0.0, 0.5, 0.0), 56)),
 (1, 'ever', 'pit', ((0.0, 0.9, 3.0), (0.0, 1.1, 0.0), 56), ((0.0, 0.9, 2.6), (0.0, 1.1, 0.0), 54)),
 (2, None, 'movie', ((0.6, 1.6, 5.4), (0.0, 1.9, 0.0), 56), ((0.4, 1.6, 4.9), (0.0, 1.9, 0.0), 56)),
 (2, 'sinking', 'movie', ((-0.4, 1.7, 3.6), (0.0, 1.6, -1.5), 56), ((-0.3, 1.7, 3.2), (0.0, 1.6, -1.5), 56)),
 (3, None, 'dense', ((0.0, 1.8, 7.8), (0.0, 1.3, 0.0), 56), ((0.0, 1.7, 7.0), (0.0, 1.3, 0.0), 56)),
 (3, 'twice', 'dense', ((-0.9, 1.5, 6.0), (-0.4, 1.1, 0.0), 56), ((-0.7, 1.5, 5.4), (-0.4, 1.1, 0.0), 56)),
 (4, None, 'float', ((0.0, 1.2, 5.2), (0.0, 0.4, 0.0), 58), ((0.0, 1.1, 4.7), (0.0, 0.4, 0.0), 58)),
 (4, 'stop', 'float', ((0.9, 0.6, 3.6), (0.0, 0.5, 0.0), 56), ((0.7, 0.6, 3.2), (0.0, 0.5, 0.0), 56)),
 (5, None, 'yank', ((0.6, 1.5, 4.0), (0.0, 1.0, 0.0), 56), ((0.4, 1.4, 3.5), (0.0, 1.0, 0.0), 56)),
 (5, 'leg', 'yank', ((-1.2, 0.9, 3.6), (0.0, 0.8, 0.0), 56), ((-1.0, 0.9, 3.2), (0.0, 0.8, 0.0), 56)),
 (6, None, 'yank', ((0.1, 0.95, 2.5), (0.0, 0.75, 0.0), 56), ((0.1, 0.95, 2.2), (0.0, 0.75, 0.0), 54)),
 (7, None, 'car', ((0.0, 1.9, 6.2), (0.0, 1.9, 0.0), 56), ((0.0, 1.9, 5.6), (0.0, 1.9, 0.0), 56)),
 (7, 'force', 'car', ((1.4, 1.0, 4.4), (0.0, 2.0, 0.0), 56), ((1.1, 1.0, 4.0), (0.0, 2.1, 0.0), 56)),
 (8, None, 'escape', ((0.5, 2.2, 5.2), (0.0, 0.4, 0.0), 56), ((0.3, 2.0, 4.6), (0.0, 0.4, 0.0), 56)),
 (8, 'lean', 'escape', ((-1.4, 1.0, 3.4), (0.0, 0.5, 0.0), 56), ((-1.2, 1.0, 3.0), (0.0, 0.5, 0.0), 56)),
 (9, None, 'pit', ((0.0, 1.6, 5.4), (0.0, 1.0, 0.0), 56), ((0.0, 1.6, 5.0), (0.0, 1.0, 0.0), 56)),
 (9, 'chad', 'pit', ((1.2, 1.6, 5.0), (0.0, 1.0, 0.0), 56), ((1.1, 1.6, 4.7), (0.0, 1.0, 0.0), 56)),
 (9, 'soyjak', 'pit', ((-1.2, 1.6, 5.0), (0.0, 1.0, 0.0), 56), ((-1.1, 1.6, 4.7), (0.0, 1.0, 0.0), 56)),
 (10, None, 'pit', ((0.0, 1.7, 5.6), (0.0, 0.9, 0.0), 56), HERO),
 (10, 'hoped', 'pit', HERO, HERO0),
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
QS = (0.62, 0.47, 0.28); QSD = (0.45, 0.33, 0.18); KHAKI = (0.72, 0.62, 0.4); LEAF = (0.18, 0.5, 0.2); TRUNK = (0.4, 0.26, 0.14); CAR = (0.15, 0.55, 0.85)
BGS = dict(pit=(0.55, 0.78, 0.7), movie=(0.1, 0.08, 0.14), dense=(0.3, 0.2, 0.45), float=(0.5, 0.75, 0.9), yank=(0.55, 0.78, 0.7), car=(0.85, 0.35, 0.25), escape=(0.6, 0.85, 0.75))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.2, 0.25))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (30.0, 120.0)
T_BALL = wt(7, 'nope'); T_STOP = wt(4, 'stop'); T_TWICE = wt(3, 'twice')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def helmet(r, I, Pm):
    I.append(it(r, 'sph', M(Pm, T(0, 1.75, 0), S(0.2, 0.15, 0.22)), CREAM, spec=0.6)); I.append(it(r, 'cyl', M(Pm, T(0, 1.7, 0), S(0.3, 0.02, 0.32)), CREAM)); I.append(it(r, 'cyl', M(Pm, T(0, 1.74, 0), S(0.205, 0.03, 0.225)), (0.5, 0.35, 0.2)))
def explorer(r, I, P, t, coat=KHAKI, legs=(0.45, 0.38, 0.25), **kw):
    person(r, I, P, t, coat=coat, legs=legs, hair=(0.3, 0.2, 0.1), **kw); Q = M(P, RX(-0.25*kw.get('jaw', 0.0) - kw.get('lean', 0.0))); helmet(r, I, Q)
    I.append(it(r, 'box', M(Q, T(0, 1.05, -0.22), S(0.38, 0.45, 0.16)), (0.35, 0.4, 0.22)))
def tree(r, I, x, z, h=3.2, s=1.0):
    cyl(r, I, (x, 0, z), (x, h, z), 0.15*s, TRUNK)
    for q in range(5): a = q*1.2566; I.append(it(r, 'cone', M(T(x + 0.6*s*math.cos(a), h + 0.1, z + 0.6*s*math.sin(a)), RY(-a), RZ(-1.2), T(0, 0.6*s, 0), S(0.35*s, 1.2*s, 0.12*s)), LEAF))
    sph(r, I, (x, h + 0.25, z), 0.45*s, mix(LEAF, (0.1, 0.3, 0.1), 0.4))
def ground(r, I, t, pool=1.0):
    box(r, I, (0, -0.06, 0), (30, 0.1, 30), (0.35, 0.55, 0.22), spec=0.1)
    I.append(it(r, 'cyl', M(T(0, -0.02, 0), S(2.4*pool, 0.05, 2.0*pool)), QS, spec=0.25))
    for q in range(3): u = (t*0.5 + q/3) % 1; I.append(it(r, 'ring', M(T(0, 0.035, 0), RX(math.pi/2), S(0.4 + 1.8*u*pool, 0.35 + 1.5*u*pool, 1.0)), QSD, alpha=1 - u, order=1))
    for (x, z, h) in ((-3.2, -2.5, 3.4), (3.4, -2.0, 3.0), (-2.2, -5.0, 3.8), (2.4, -5.5, 3.6), (0.2, -7, 4.0)): tree(r, I, x, z, h)
    for q in range(8): a = RNG[900 + q]; sph(r, I, ((a[0] - .5)*7, 0.05, 1.5 + 1.2*a[1]), (0.25, 0.12, 0.2), (0.25, 0.45, 0.18))
def pit(r, I, t, s):
    ground(r, I, t); y = -0.85 + 0.04*math.sin(t*3); P = M(T(0, y, 0), RZ(0.08*math.sin(t*4)))
    explorer(r, I, P, t, hands=[wp(P, (-0.6, 2.0 + 0.25*math.sin(t*12), 0.15)), wp(P, (0.6, 2.0 - 0.25*math.sin(t*12), 0.15))], jaw=1.3, wide=1.1)
    I.append(it(r, 'cyl', M(T(0, 0.0, 0), S(0.42, 0.05, 0.36)), QSD))
    if shot_of(t)[1] == 's01a':   # red X over "pulled under"
        redx(r, I, (0, 1.2, 0.6), pop(t, wt(1, 'pull')), 0.9)
def movie(r, I, t, s):
    room(r, I, (0.1, 0.08, 0.12), (0.15, 0.1, 0.1)); box(r, I, (0, 2.3, -2.85), (4.6, 2.8, 0.05), (0.95, 0.9, 0.8), emis=0.55)
    u = cl((t - st(2))/2.0); P = M(T(0, 1.2 - 1.6*u, -2.78), S(0.75)); explorer(r, I, P, t, coat=BLACK, legs=BLACK, hands=[wp(P, (-0.5, 2.0 + 0.2*math.sin(t*12), 0.1)), wp(P, (0.5, 2.0, 0.1))], jaw=1.3)
    box(r, I, (0, 0.65, -2.76), (4.6, 1.0, 0.05), (0.55, 0.45, 0.3), emis=0.4)
    I.append(it(r, 'cone', M(T(0, 2.3, 3.5), RX(-math.pi/2 - 0.05), S(2.1, 6.4, 1.3)), (1, 0.95, 0.75), emis=0.8, alpha=0.12, order=1))
    for q in range(7): x = -1.8 + 0.6*q; P = M(T(x, -0.4, 1.4), RY(math.pi), S(0.8)); person(r, I, P, t, coat=(0.3, 0.3, 0.4), hair=(0.2, 0.15, 0.1), seed=q)
def scale(r, I, t, tilt):
    cyl(r, I, (0, 0, 0), (0, 0.9, 0), 0.12, GREY); box(r, I, (0, 0.05, 0), (0.8, 0.1, 0.6), GREY, spec=1.0)
    m = M(T(0, 0.95, 0), RZ(tilt)); I.append(it(r, 'box', M(m, S(4.2, 0.12, 0.5)), WOOD, spec=0.6)); return m
def dense(r, I, t, s):
    room(r, I, (0.3, 0.2, 0.45), (0.25, 0.18, 0.3)); u = ease((t - T_TWICE)/0.5); tilt = 0.32*u - 0.05*(1 - u)*math.sin(t*4)
    m = scale(r, I, t, tilt)
    cb = wp(m, (-1.5, 0.06, 0)); I.append(it(r, 'box', M(T(*cb), RZ(tilt), T(0, 0.45, 0), S(0.9, 0.9, 0.9)), QS, spec=0.3))
    for q in range(2): sym_ = q; I.append(it(r, 'box', M(T(*cb), RZ(tilt), T(-0.22 + 0.44*q, 1.2 + 0.05*math.sin(t*6 + q), 0), S(0.3, 0.3, 0.3)), GOLD, emis=0.4))
    pb = wp(m, (1.5, 0.06, 0)); P = M(T(*pb), RZ(tilt), S(0.7)); explorer(r, I, P, t, hands=[wp(P, (-0.55, 2.0, 0.1)), wp(P, (0.55, 2.0, 0.1))], jaw=0.4 + 0.8*u)
    I.append(it(r, 'box', M(T(*pb), RZ(tilt), T(0, 1.55, 0), S(0.3, 0.3, 0.3)), GOLD, emis=0.4))
def float_(r, I, t, s):
    box(r, I, (0, -1.5, -1.0), (6, 3.0, 0.2), (0.3, 0.5, 0.2))
    I.append(it(r, 'box', M(T(0, -0.95, 0), S(4.6, 1.9, 1.6)), QS, alpha=0.55, order=1, spec=0.2))
    for q in range(40): a = RNG[1000 + q]; sph(r, I, ((a[0] - .5)*4.4, -1.85 + 1.8*a[1], (a[2] - .5)*1.4), 0.05, QSD)
    u = ease((t - st(4))/1.2); y = 0.3 - 1.25*u + 0.04*math.sin(t*4)*u; P = M(T(0, y, 0)); explorer(r, I, P, t, hands=[wp(P, (-0.6, 1.4, 0.2)), wp(P, (0.6, 1.4, 0.2))], jaw=0.6)
def arrows(t):
    if SETOF[shot_of(t)[1]] != 'float': return []
    a = cl((t - st(4) - 0.3)/0.3); return [((x, -1.6, 0.6), (x, -0.6, 0.6), (80, 200, 110), a) for x in (-0.35, 0.35)]
def yank(r, I, t, s):
    ground(r, I, t); y = -0.85; P = M(T(0, y, 0), RX(0.25 + 0.06*math.sin(t*20)))
    explorer(r, I, P, t, hands=[wp(P, (-0.25, 0.85 + 0.05*math.sin(t*20), 0.35)), wp(P, (0.25, 0.85 + 0.05*math.sin(t*20), 0.35))], jaw=1.4 if s == 6 else 0.9, wide=1.1)
    I.append(it(r, 'cyl', M(T(0, 0.0, 0), S(0.42, 0.05, 0.36)), QSD))
    if s == 6:
        for q in range(8): a = RNG[660 + q]; u = (t*1.6 + a[0]) % 1; sx = 1 if q % 2 else -1; sph(r, I, wp(P, (sx*(0.2 + 0.5*u), 1.8 + 0.3*math.sin(math.pi*u) - 0.4*u*a[1], 0.15)), 0.05*(1 - 0.5*u), (0.5, 0.8, 1), emis=0.7)
def carbody(r, I, m):
    I.append(it(r, 'rb', M(m, S(1.15, 0.32, 0.6)), CAR, spec=1.4)); I.append(it(r, 'rb', M(m, T(-0.1, 0.38, 0), S(0.6, 0.25, 0.52)), mix(CAR, WHITE, 0.6), spec=1.6))
    for sx in (-1, 1):
        for sz in (-1, 1): I.append(it(r, 'cyl', M(m, T(sx*0.7, -0.3, sz*0.55), RX(math.pi/2), S(0.24, 0.16, 0.24)), BLACK, spec=0.6))
    for sz in (-1, 1): sph(r, I, wp(m, (1.13, 0.05, sz*0.35)), 0.08, (1, 0.95, 0.6), emis=1.0)
def car(r, I, t, s):
    room(r, I, (0.8, 0.32, 0.22), (0.4, 0.2, 0.15)); [I.append(it(r, 'cone', M(T(0, 2.0, -2.85), RZ(q*math.pi/6 + t*0.6), S(0.5, 6, 0.02)), (0.95, 0.45, 0.3), emis=0.25)) for q in range(12)]
    j = 0.04*math.sin(t*30); P = M(T(j, 0, 0.3)); explorer(r, I, P, t, hands=[wp(P, (-0.55, 2.35, 0.05)), wp(P, (0.55, 2.35, 0.05))], jaw=1.5, wide=1.3)
    lift = ease((t - st(7))/0.6); carbody(r, I, M(T(j, 0.5 + 2.4*lift, 0.3), RY(0.25), RZ(0.06*math.sin(t*25))))
def escape(r, I, t, s):
    ground(r, I, t); u = ease((t - wt(8, 'lean'))/0.9); w = 0.25*math.sin(t*9)*(1 - u)
    P = M(T(0.0 + 1.6*ease((t - wt(8, 'float'))/0.8), -0.55 + 0.45*u, 0.1), RX(-1.35*u))
    explorer(r, I, P, t, hands=[wp(P, (-0.7, 1.3, 0.0)), wp(P, (0.7, 1.3, 0.0))], jaw=0.4 + 0.6*(1 - u))
    for sx in (-1, 1): sph(r, I, wp(P, (sx*0.12 + w*sx, 0.2, 0.05)), 0.09, (0.2, 0.2, 0.25))
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('pit', 'yank', 'escape'):
        for j in range(70): a = RNG[3100 + j]; u = (t*1.2 + a[0]) % 1; th = a[1]*6.283; out.append([0.6*math.cos(th)*(0.5 + u), 0.05 + 0.6*math.sin(math.pi*u)*a[2], 0.5*math.sin(th)*(0.5 + u), 0.04*(1 - 0.5*u), *QSD])
    if s_ == 'movie':
        for j in range(60): a = RNG[3700 + j]; out.append([(a[0] - .5)*3, 2.3 + (a[1] - .5)*2.4, 0.5 + 3*a[2], 0.01, 1, 1, 0.9])
    for j in range(40): a = RNG[3300 + j]; u = (t*0.15 + a[0]) % 1; out.append([(a[1] - .5)*8, 4.2*(1 - u), -2 + 3*a[2], 0.014, 1.0, 0.95, 0.7])
    burst(out, t, T_BALL, (0, 1.6, 0.4), 3600, 130, (0.3, 1.0, 0.5)); burst(out, t, vis(T_STOP), (0, 0.2, 0.4), 3500, 120, QSD, 0.6); burst(out, t, wt(1, 'pull'), (0, 0.6, 0.5), 3800, 120, QSD, 0.6)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(hat=np.array([0.0, 1.0, -2.7]), waist=np.array([0.0, 0.1, 0.3]))
IMPACTS = [(0.05, 1.0), (wt(1, 'pull'), 1.0), (wt(1, 'ever'), 1.0), (wt(2, 'sinking'), 0.8), (T_TWICE, 1.0), (wt(4, 'float'), 0.8), (T_STOP, 1.0),
           (wt(5, 'yank'), 0.9), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'lift'), 1.0), (wt(7, 'car'), 0.9), (wt(8, 'wiggle'), 0.7), (wt(8, 'float'), 0.9), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'ever'), T_TWICE, T_BALL, wt(7, 'car')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()['float_' if f == 'float' else f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
