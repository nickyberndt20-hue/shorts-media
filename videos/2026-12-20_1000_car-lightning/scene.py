"""Lightning hits a car (physics: busted tire myth, brand TLTY 2i). Sets: hit, cabin, told, sky, rubber, fried, shell, window."""
import kit
from kit import *
HERO0 = ((0.5, 1.5, 5.6), (0.0, 1.85, 0.0), 56)
HERO = ((-0.2, 1.4, 6.1), (0.0, 1.85, 0.0), 56)
SPEC = [
 (0, None, 'hit', HERO0, HERO),
 (1, None, 'hit', ((1.6, 1.1, 5.2), (0.0, 1.6, 0.0), 58), ((1.2, 1.0, 4.7), (0.0, 1.6, 0.0), 58)),
 (1, 'this', 'hit', ((-1.5, 2.6, 4.9), (0.0, 1.35, 0.0), 56), ((-1.2, 2.4, 4.4), (0.0, 1.35, 0.0), 56)),
 (1, 'family', 'cabin', ((0.5, 1.7, 4.2), (0.0, 1.35, 0.3), 52), ((0.3, 1.65, 3.6), (0.0, 1.35, 0.3), 52)),
 (2, None, 'told', ((0.6, 1.6, 5.4), (0.0, 1.35, 0.0), 54), ((0.4, 1.5, 4.9), (0.0, 1.35, 0.0), 54)),
 (2, 'rubber', 'told', ((-0.6, 1.3, 5.0), (0.0, 1.4, 0.0), 56), ((-0.45, 1.3, 4.6), (0.0, 1.4, 0.0), 56)),
 (3, None, 'sky', ((0.8, 1.2, 7.4), (0.0, 2.9, 0.0), 62), ((0.6, 1.2, 7.8), (0.0, 3.2, 0.0), 64)),
 (3, 'jumped', 'sky', ((-1.6, 0.7, 5.2), (0.0, 2.9, 0.0), 68), ((-1.3, 0.6, 4.9), (0.0, 3.2, 0.0), 70)),
 (4, None, 'rubber', ((0.9, 1.5, 4.6), (0.0, 1.35, 0.0), 54), ((0.7, 1.5, 4.2), (0.0, 1.35, 0.0), 54)),
 (4, 'it', 'rubber', ((-0.7, 1.1, 4.8), (0.0, 1.45, 0.0), 56), ((-0.5, 1.1, 4.4), (0.0, 1.45, 0.0), 56)),
 (5, None, 'fried', ((0.5, 1.6, 4.6), (0.0, 1.25, 0.0), 54), ((0.35, 1.6, 4.1), (0.0, 1.25, 0.0), 54)),
 (5, 'gets', 'fried', ((-0.5, 1.2, 3.7), (0.0, 1.3, 0.0), 56), ((-0.35, 1.2, 3.3), (0.0, 1.3, 0.0), 56)),
 (6, None, 'fried', ((0.1, 1.4, 3.2), (0.0, 1.35, 0.0), 56), ((0.1, 1.4, 2.9), (0.0, 1.35, 0.0), 54)),
 (7, None, 'shell', ((0.0, 1.7, 5.4), (0.0, 1.5, 0.0), 54), ((0.0, 1.7, 5.0), (0.0, 1.5, 0.0), 54)),
 (7, 'metal', 'shell', ((1.9, 1.9, 4.5), (0.0, 1.35, 0.0), 54), ((1.4, 1.8, 4.3), (0.0, 1.35, 0.0), 54)),
 (7, 'around', 'shell', ((-1.4, 1.2, 4.6), (0.0, 1.3, 0.0), 54), ((-1.0, 1.2, 4.1), (0.0, 1.3, 0.0), 54)),
 (8, None, 'window', ((0.5, 1.5, 4.5), (0.0, 1.35, 0.0), 54), ((0.35, 1.5, 4.1), (0.0, 1.35, 0.0), 54)),
 (8, "don't", 'window', ((-0.5, 1.2, 3.9), (0.1, 1.1, 0.0), 54), ((-0.35, 1.2, 3.4), (0.1, 1.1, 0.0), 54)),
 (9, None, 'hit', ((0.0, 1.5, 5.8), (0.0, 1.7, 0.0), 56), ((0.0, 1.5, 5.4), (0.0, 1.7, 0.0), 56)),
 (9, 'chad', 'hit', ((1.5, 1.4, 5.3), (0.0, 1.7, 0.0), 56), ((1.35, 1.4, 5.0), (0.0, 1.7, 0.0), 56)),
 (9, 'soyjak', 'hit', ((-1.5, 1.4, 5.3), (0.0, 1.7, 0.0), 56), ((-1.35, 1.4, 5.0), (0.0, 1.7, 0.0), 56)),
 (10, None, 'hit', ((0.0, 1.45, 6.3), (0.0, 1.85, 0.0), 56), HERO),
 (10, 'hoped', 'hit', HERO, HERO0),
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
NIGHT = (0.07, 0.08, 0.2); ELEC = (0.7, 0.88, 1.0); VIO = (0.55, 0.45, 1.0); CAR = (0.9, 0.14, 0.1); ASPH = (0.2, 0.21, 0.26); SAFE = (0.2, 0.9, 0.45)
BGS = dict(told=(0.6, 0.45, 0.2), fried=(0.3, 0.06, 0.06), window=NIGHT, rubber=(0.16, 0.1, 0.3))
def flash(t): return max(0.0, math.sin(t*7.3))**6*0.8 + 0.2*(int(t*14) % 2)
def BG_FOR(t):
    s = SETOF[shot_of(t)[1]]
    if s in ('hit', 'sky', 'cabin', 'shell'): return mix(NIGHT, (0.3, 0.32, 0.6), 0.55*flash(t))
    return BGS.get(s, NIGHT)
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def dust(out, t, base, n=60, col=(1.0, 0.85, 0.55), w=5.0, r=0.014, v=-0.2):
    for j in range(n): a = RNG[base + j]; u = (t*abs(v) + a[0]) % 1; out.append([(a[1] - .5)*w, 4.2*((1 - u) if v < 0 else u), -2 + 3*a[2], r, *col])
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
FOG = (30.0, 120.0)
T_BALL = wt(7, 'nope'); T_BLAST = wt(4, 'blasts')
def build(r): kit.build(r)
def bolt(r, I, p0, p1, t, rad=0.06, seed=0, n=9, amp=0.28, branch=True):
    k = int(t*13) + seed*31; p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); pts = []
    for q in range(n + 1):
        u = q/n; a = RNG[(k*17 + q*7) % 3900]; w = amp*math.sin(math.pi*u)**0.5; pts.append(p0*(1 - u) + p1*u + np.array([(a[0] - .5)*2*w, (a[1] - .5)*0.5*w, (a[2] - .5)*w]))
    for a, b in zip(pts, pts[1:]): cyl(r, I, a, b, rad, (1, 1, 1), emis=1.0); cyl(r, I, a, b, rad*2.4, VIO, emis=1.0, alpha=0.3, order=2)
    if branch:
        for q in (2, 4, 6):
            if q >= n: continue
            z = RNG[(k*11 + q) % 3900]; p = pts[q]; d = np.array([(1 if z[0] > .5 else -1)*(0.4 + 0.5*z[1]), -0.5 - 0.3*z[2], 0]); m = p + d*0.5 + np.array([0, 0.12, 0]); cyl(r, I, p, m, rad*0.55, ELEC, emis=1.0); cyl(r, I, m, p + d, rad*0.4, ELEC, emis=1.0)
def head(r, I, p, s, hair, t, jaw=0.2, up=0.0, girl=False, look=0.0):
    p = np.asarray(p, float); m = M(T(*p), RY(look), S(s)); I.append(it(r, 'sph', M(m, S(0.22, 0.25, 0.21)), SKIN)); I.append(it(r, 'sph', M(m, T(0, 0.1, -0.05), S(0.235, 0.2, 0.22)), hair)); I.append(it(r, 'sph', M(m, T(0, -0.01, 0.22), S(0.035, 0.04, 0.05)), mix(SKIN, RED, 0.2)))
    if girl: [I.append(it(r, 'sph', M(m, T(sx*0.23, -0.04, -0.06), S(0.09, 0.2, 0.1)), hair)) for sx in (-1, 1)]
    for sx in (-1, 1): I.append(it(r, 'sph', M(m, T(sx*0.085, 0.05, 0.185), S(0.052 + 0.02*jaw)), WHITE, emis=0.25)); I.append(it(r, 'sph', M(m, T(sx*0.085, 0.05, 0.235 + 0.015*jaw), S(0.024)), BLACK))
    I.append(it(r, 'sph', M(m, T(0, -0.115, 0.17), S(0.08, 0.02 + 0.06*jaw, 0.05)), (0.35, 0.04, 0.06) if jaw > 0.4 else WHITE, emis=0.1))
    if up > 0:
        for q in range(7): a = -1.1 + 0.37*q; b = wp(m, (0.2*math.sin(a), 0.14 + 0.12*math.cos(a), -0.02)); e = wp(m, (0.45*math.sin(a) + 0.02*math.sin(t*40 + q), 0.2 + 0.38*up*math.cos(a) + 0.06, -0.02)); spike(r, I, b, e, 0.07*s, hair)
FAM = [((-0.46, 1.36, 0.35), 1.0, (0.25, 0.14, 0.07), False, BLACK), ((0.46, 1.34, 0.35), 0.95, (0.75, 0.45, 0.15), True, (0.3, 0.7, 0.5)), ((-0.02, 1.33, -0.25), 0.8, (0.5, 0.28, 0.1), False, GOLD)]
def wheel(r, I, Q, c, rad=0.38, w=0.3, flat=0.0):
    m = M(Q, T(*c), RZ(math.pi/2), T(0, -w/2, 0)); I.append(it(r, 'cyl', M(m, S(rad, w, rad)), (0.06, 0.06, 0.07), spec=0.5)); I.append(it(r, 'cyl', M(m, T(0, -0.02, 0), S(rad*0.55, w + 0.04, rad*0.55)), (0.75, 0.77, 0.82), spec=1.6))
def car(r, I, Q, t, jaw=0.2, up=0.0, body=1.0, wave=False, glass=0.2, cut=False):
    al = dict(alpha=body, order=2) if body < 1 else {}
    B = lambda c, s_, col, key='box', **k: I.append(it(r, key, M(Q, T(*c), S(*s_)), col, **{**al, **k}))
    B((0, 0.66, 0.0), (1.0, 0.3, 1.75), CAR, 'rb', spec=1.6); B((0, 0.5, 0.0), (1.9, 0.28, 3.3), mix(CAR, BLACK, 0.25), spec=1.0); B((0, 0.9, 1.15), (1.65, 0.12, 1.1), CAR, spec=1.6); B((0, 0.42, 1.74), (1.95, 0.2, 0.16), (0.75, 0.77, 0.82), spec=1.8); B((0, 0.68, 1.72), (0.8, 0.2, 0.06), BLACK, spec=1.2)
    for q in range(4): B((-0.3 + 0.2*q, 0.68, 1.76), (0.06, 0.2, 0.04), (0.75, 0.77, 0.82), spec=1.8)
    for sx in (-1, 1): B((sx*0.68, 0.7, 1.7), (0.19, 0.15, 0.12), (1, 0.95, 0.65), 'sph', emis=1.0); B((sx*1.06, 1.12, 0.65), (0.2, 0.14, 0.1), CAR, spec=1.2)
    for sx in (-1, 1):
        cyl(r, I, wp(Q, (sx*0.9, 0.92, 0.78)), wp(Q, (sx*0.74, 1.78, 0.4)), 0.055, CAR, spec=1.4); cyl(r, I, wp(Q, (sx*0.9, 0.92, -1.1)), wp(Q, (sx*0.74, 1.78, -0.75)), 0.06, CAR); cyl(r, I, wp(Q, (sx*0.92, 0.92, -0.2)), wp(Q, (sx*0.76, 1.78, -0.2)), 0.05, CAR)
        for z in (1.1, -1.15): wheel(r, I, Q, (sx*0.88, 0.38, z))
    B((0, 1.82, -0.18), (1.62, 0.12, 1.3), CAR, spec=1.8); cyl(r, I, wp(Q, (0.7, 1.85, -0.6)), wp(Q, (0.85, 2.35, -0.75)), 0.02, GREY)
    if glass: I.append(it(r, 'box', M(Q, T(0, 1.35, 0.6), RX(-0.42), S(1.55, 0.92, 0.02)), (0.6, 0.85, 1.0), alpha=glass, spec=2.5, order=3))
    for q, (p, s_, h, g_, c) in enumerate(FAM):
        j = 0.02*math.sin(t*37 + q)*up + 0.025*math.sin(t*6 + q*2); pp = (p[0] + j, p[1] + 0.02*abs(math.sin(t*7 + q)), p[2]); head(r, I, wp(Q, pp), s_, h, t, jaw, up, g_); I.append(it(r, 'rb', M(Q, T(p[0], p[1] - 0.43, p[2] - 0.05), S(0.24*s_, 0.24, 0.16)), c))
        if wave: sph(r, I, wp(Q, (p[0] + 0.28, p[1] + 0.05 + 0.1*math.sin(t*13 + q), p[2] + 0.2)), 0.085, SKIN); cyl(r, I, wp(Q, (p[0] + 0.2, p[1] - 0.3, p[2] + 0.05)), wp(Q, (p[0] + 0.28, p[1] + 0.02 + 0.1*math.sin(t*13 + q), p[2] + 0.2)), 0.05, c)
    if not wave: I.append(it(r, 'ring', M(Q, T(-0.46, 1.0, 0.72), RX(-0.5), S(0.2, 0.2, 0.8)), BLACK))
def road(r, I, t, mv=0.0):
    box(r, I, (0, -0.06, -2), (26, 0.1, 24), (0.1, 0.18, 0.14)); box(r, I, (0, -0.01, -2), (4.6, 0.06, 24), ASPH, spec=1.2, shin=30.0); [box(r, I, (0, 0.025, 5 - 1.8*q + (t*mv) % 1.8), (0.14, 0.02, 0.9), (1, 0.85, 0.3), emis=0.25) for q in range(11)]
    for sx in (-1, 1): box(r, I, (sx*2.15, 0.025, -2), (0.1, 0.02, 24), WHITE, emis=0.15); [(cyl(r, I, (sx*(3.0 + 0.4*(q % 2)), 0, -1.5 - 2.2*q), (sx*(3.0 + 0.4*(q % 2)), 0.8, -1.5 - 2.2*q), 0.1, DKWOOD), spike(r, I, (sx*(3.0 + 0.4*(q % 2)), 0.6, -1.5 - 2.2*q), (sx*(3.0 + 0.4*(q % 2)) + 0.06*math.sin(t*5 + q), 2.9, -1.5 - 2.2*q), 0.75, (0.08, 0.28, 0.2))) for q in range(5)]
def clouds(r, I, t, y=4.6, z=-1.0, n=11):
    f = 0.35*flash(t)
    for q in range(n): a = RNG[300 + q]; sph(r, I, (-3.3 + 6.6*q/(n - 1), y + 0.35*a[0] + 0.05*math.sin(t*3 + q), z - 1.2*a[1]), (0.75 + 0.35*a[2], 0.5 + 0.2*a[3], 0.6), mix((0.2, 0.2, 0.36), ELEC, 0.35*f), emis=0.1 + 0.4*f)
def hit(r, I, t, s):
    road(r, I, t); clouds(r, I, t); j = 0.03*math.sin(t*61); Q = M(T(j, 0.04*abs(math.sin(t*23)), 0), RY(-0.22)); car(r, I, Q, t, jaw=1.0 if s == 0 else 0.5, up=0.0)
    top = wp(Q, (0.1, 1.9, -0.1)); bolt(r, I, (0.5, 4.7, -0.9), top, t, 0.075, 1, 8, 0.4); sph(r, I, top, 0.16 + 0.08*math.sin(t*41), (1, 1, 1), emis=1.0); sph(r, I, top, 0.4 + 0.1*math.sin(t*33), VIO, emis=1.0, alpha=0.3, order=2)
    for q, sx in enumerate((-1, 1)): bolt(r, I, wp(Q, (sx*0.95, 0.4, 1.1)), wp(Q, (sx*1.25, 0.0, 1.45)), t, 0.02, 5 + q, 4, 0.12, False)
    if int(t*3) % 2: bolt(r, I, (-2.6, 5.0, -6), (-2.0, 0.4, -7), t, 0.05, 9, 9, 0.6)
def cabin(r, I, t, s):
    road(r, I, t); Q = M(T(0, 0, 0), RY(0.06*math.sin(t*3))); car(r, I, Q, t, jaw=0.2, wave=True, glass=0.1); bolt(r, I, (0.4, 4.4, -0.5), wp(Q, (0.2, 1.9, 0.0)), t, 0.06, 2, 7, 0.3)
def tire(r, I, m, t, pieces=0.0, col=(0.07, 0.07, 0.085)):      # big standing tire, axis z, radius 1
    for q in range(16):
        a = q*math.pi/8; z = RNG[500 + q]; d = np.array([math.cos(a), math.sin(a), 0]); p = d*(0.84 + 2.6*pieces*(0.4 + z[0])) + np.array([0, -1.8*pieces**2, 1.2*pieces*(z[1] - .3)]); rt = RZ(a + pieces*(z[2] - .5)*9)
        I.append(it(r, 'rb', M(m, T(*p), rt, S(0.18, 0.2, 0.24)), col, spec=0.7)); I.append(it(r, 'box', M(m, T(*(p + d*0.17)), rt, S(0.07, 0.2, 0.46)), mix(col, WHITE, 0.12), spec=0.5))
    I.append(it(r, 'cyl', M(m, RX(math.pi/2), T(0, -0.16, 0), S(0.66, 0.32, 0.66)), (0.75, 0.77, 0.82), spec=1.8)); [I.append(it(r, 'box', M(m, RZ(q*math.pi/5), S(1.1, 0.1, 0.37)), (0.45, 0.48, 0.55), spec=1.4)) for q in range(5)]; I.append(it(r, 'cyl', M(m, RX(math.pi/2), T(0, -0.21, 0), S(0.16, 0.42, 0.16)), RED, spec=1.4))
def rays(r, I, col, t, y=1.7): [I.append(it(r, 'cone', M(T(0, y, -2.85), RZ(q*math.pi/6 + t*0.6), S(0.5, 6, 0.02)), col, emis=0.25)) for q in range(12)]
def told(r, I, t, s):
    room(r, I, (0.85, 0.6, 0.22), (0.45, 0.3, 0.18)); rays(r, I, (0.95, 0.74, 0.35), t, 1.5); box(r, I, (0.45, 0.16, -0.3), (1.7, 0.34, 1.0), (0.55, 0.12, 0.5)); tire(r, I, M(T(0.45, 1.36 + 0.04*math.sin(t*6), -0.3), RZ(t*0.8)), t)
    for q in range(10): a = q*math.pi/5 + t; sph(r, I, (0.45 + 1.22*math.cos(a), 1.36 + 1.22*math.sin(a), -0.45), 0.07, GOLD, emis=0.8)
    P = M(T(-0.85, 0, 0.15), RY(0.45)); person(r, I, P, t, coat=(0.3, 0.45, 0.7), hair=WHITE, beard=WHITE, wide=1.2, hands=[wp(P, (-0.45, 1.0, 0.2)), np.array([-0.2, 1.65 + 0.1*math.sin(t*12), 0.35])], jaw=0.5 + 0.5*abs(math.sin(t*13)))
    P = M(T(-0.3, 0, 0.95), RY(0.2), S(0.6)); person(r, I, P, t, coat=GOLD, legs=NAVY, hair=(0.4, 0.22, 0.1), hands=[wp(P, (-0.4, 1.9 + 0.1*math.sin(t*11), 0.1)), wp(P, (0.4, 1.9 - 0.1*math.sin(t*11), 0.1))], jaw=0.8)
def sky(r, I, t, s):
    road(r, I, t); clouds(r, I, t, 7.2, -0.6, 13); Q = M(T(0.15, 0, 0), RY(-0.3), S(0.62)); car(r, I, Q, t, jaw=0.9); u = cl((t - st(3) + 0.05)/0.25); a = np.array([0.6, 7.1, -0.6]); b = wp(Q, (0, 1.9, -0.1)); bolt(r, I, a, a*(1 - u) + b*u, t, 0.1, 3, 13, 0.6)
    v = ease((t - wt(3, 'bolt'))/0.5); H = 0.05 + 6.6*v; x = -1.35
    box(r, I, (x, H/2, 0.3), (0.34, H, 0.06), (1.0, 0.82, 0.15), emis=0.35); [box(r, I, (x + (0.07 if q % 2 else 0.02), 0.3*q + 0.1, 0.34), (0.2 if q % 2 else 0.3, 0.045, 0.03), BLACK) for q in range(int(H/0.3))]; box(r, I, (x, 0.16, 0.36), (0.55, 0.4, 0.3), RED, spec=1.2)
def rubber(r, I, t, s):
    room(r, I, (0.3, 0.2, 0.55), (0.2, 0.16, 0.32)); rays(r, I, (0.42, 0.3, 0.72), t); u = max(0.0, t - T_BLAST); tire(r, I, M(T(0, 1.35, 0), RZ(0.25*math.sin(t*3))), t, pieces=min(1.5, u*1.6) if u > 0 else 0.0)
    if u <= 0:
        for sx in (0.0,): box(r, I, (0.0, 2.62, 0.2), (0.52, 0.16, 0.05), (1.0, 0.82, 0.15), emis=0.35); [box(r, I, (-0.2 + 0.1*q, 2.64, 0.24), (0.02, 0.1, 0.02), BLACK) for q in range(5)]
        if t > wt(4, 'it') - 0.1: bolt(r, I, (0.6, 5.2, 0.2), (0.1, 2.3, 0.1), t, 0.09, 4, 7, 0.3)
    else: bolt(r, I, (0.6, 5.2, 0.3), (-0.1, 0.0, 0.5), t, 0.12, 4, 11, 0.4); sph(r, I, (0, 1.35, 0.3), 0.5*math.exp(-u*3) + 0.1, (1, 1, 1), emis=1.0)
def fried(r, I, t, s):
    room(r, I, (0.5, 0.1, 0.1), (0.2, 0.08, 0.08)); rays(r, I, (0.7, 0.2, 0.12), t, 1.4); f = int(t*15) % 2
    for q, (p, s_, h, g_, c) in enumerate(FAM):
        x, y, z = p[0]*1.25, p[1] + (0.45 if q == 2 else 0.0), p[2] - (0.3 if q == 2 else 0); j = 0.04*math.sin(t*47 + q*2); box(r, I, (x, y - 0.6, z - 0.3), (0.62, 1.2, 0.2), (0.35, 0.25, 0.22)); sph(r, I, (x, y + 0.1, z - 0.3), (0.2, 0.16, 0.1), (0.35, 0.25, 0.22)); head(r, I, (x + j, y, z), s_*1.15, h, t, 1.6, 1.0 + 0.2*math.sin(t*31 + q), g_); I.append(it(r, 'rb', M(T(x + j, y - 0.52, z - 0.05), S(0.3, 0.3, 0.18)), c))
        for sx in (-1, 1): hd = np.array([x + sx*0.36, y - 0.02 + 0.08*math.sin(t*29 + sx + q), z + 0.15]); cyl(r, I, (x + sx*0.2, y - 0.4, z), hd, 0.06, c); sph(r, I, hd, 0.09, SKIN)
        if f: bolt(r, I, (x - 0.35, y + 0.55, z + 0.2), (x + 0.35, y + 0.3, z + 0.25), t, 0.018, q, 5, 0.15, False)
    box(r, I, (0, 0.45, 0.75), (2.2, 0.3, 0.3), (0.12, 0.12, 0.14), spec=0.8); I.append(it(r, 'ring', M(T(-0.57, 0.75, 0.85), RX(-0.4), S(0.28, 0.28, 1.0)), BLACK))
def shell(r, I, t, s):
    road(r, I, t); Q = M(T(0, 0, 0), RY(0.15*math.sin(t*1.7))); car(r, I, Q, t, jaw=0.2, wave=t > wt(7, 'around') - 0.2, glass=0.12); top = wp(Q, (0.0, 1.92, -0.1)); bolt(r, I, (0.3, 4.8, -0.8), top, t, 0.08, 6, 8, 0.35); clouds(r, I, t)
    paths = []
    for sx in (-1, 1):
        for z0, z1 in ((0.4, 1.1), (-0.2, 0.0), (-0.75, -1.1)): paths.append([(0, 1.92, -0.1), (sx*0.78, 1.86, z0), (sx*0.99, 0.95, z1*0.8), (sx*1.06, 0.5, z1), (sx*1.12, 0.02, z1*1.1)])
    paths += [[(0, 1.92, -0.1), (sx*0.3, 1.9, 0.5), (sx*0.35, 1.0, 1.0), (sx*0.45, 0.95, 1.7), (sx*0.5, 0.4, 1.86), (sx*0.6, 0.02, 2.0)] for sx in (-1, 1)]
    for k, p in enumerate(paths):
        P_ = [wp(Q, x) for x in p]
        for a, b in zip(P_, P_[1:]): cyl(r, I, a, b, 0.022, ELEC, emis=1.0, alpha=0.75, order=2)
        L_ = len(P_) - 1
        for q in range(5): u = ((t*1.5 + q/5 + k*0.13) % 1)*L_; i0 = min(L_ - 1, int(u)); sph(r, I, P_[i0]*(1 - u + i0) + P_[i0 + 1]*(u - i0), 0.065, (1, 1, 1), emis=1.0)
    I.append(it(r, 'sph', M(Q, T(0, 1.25, 0.0), S(0.78, 0.6, 0.8)), SAFE, alpha=0.16, emis=0.8, order=2))
def window(r, I, t, s):
    road(r, I, t); box(r, I, (0, 0.55, 0.0), (3.4, 1.1, 0.25), CAR, spec=1.8); box(r, I, (0, 1.1, 0.02), (3.4, 0.08, 0.3), (0.75, 0.77, 0.82), spec=2.0); box(r, I, (0, 2.5, 0.0), (3.4, 0.16, 0.25), CAR, spec=1.8); [box(r, I, (sx*1.25, 1.8, 0.0), (0.16, 1.4, 0.25), CAR, spec=1.8) for sx in (-1, 1)]; box(r, I, (0, 1.5, -1.3), (3.4, 3.0, 0.1), (0.35, 0.28, 0.4))
    up = ease((t - st(8) - 0.1)/0.7); h = 0.05 + 1.3*up; I.append(it(r, 'box', M(T(0, 1.12 + h/2, 0.0), S(2.36, h, 0.03)), (0.6, 0.88, 1.0), alpha=0.2, spec=2.5, emis=0.05, order=3)); box(r, I, (0, 1.12 + h, 0.0), (2.36, 0.05, 0.06), WHITE, emis=0.5)
    nt = t > wt(8, "don't") - 0.1
    for q, (x, s_, hr, g_, c) in enumerate(((-0.45, 1.5, (0.5, 0.28, 0.1), False, GOLD), (0.5, 1.4, (0.75, 0.45, 0.15), True, (0.3, 0.7, 0.5)))):
        head(r, I, (x, 1.68 + 0.03*math.sin(t*9 + q), -0.55), s_, hr, t, 0.9 if nt else 0.3, 0.0, g_); I.append(it(r, 'rb', M(T(x, 1.0, -0.6), S(0.4, 0.4, 0.2)), c))
        if nt: [sph(r, I, (x + sx*0.42, 1.55 + 0.03*math.sin(t*15 + sx), -0.35), 0.11, SKIN) for sx in (-1, 1)]
    Hc = np.array([0.35, 0.78, 0.18]); box(r, I, Hc, (0.6, 0.14, 0.1), (0.85, 0.87, 0.92), spec=2.4); box(r, I, Hc + [0, 0, -0.04], (0.72, 0.28, 0.06), (0.3, 0.05, 0.05))
    bolt(r, I, (-1.7, 4.5, 0.2), (-1.35, 2.5, 0.15), t, 0.06, 7, 6, 0.25); bolt(r, I, (-1.35, 2.5, 0.18), (-1.3, 0.2, 0.2), t, 0.03, 8, 8, 0.1, False)
    if nt: bolt(r, I, Hc + [-0.4, 0, 0.1], Hc + [0.4, 0, 0.1], t, 0.02, 9, 6, 0.15, False); redx(r, I, Hc + np.array([0, 0.0, 0.22]), pop(t, wt(8, 'touch') - 0.05), 0.62)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('hit', 'sky', 'cabin', 'shell', 'window'):
        for j in range(260): a = RNG[3000 + j]; u = (t*(1.6 + a[3]) + a[0]) % 1; y = 7*(1 - u); [out.append([(a[1] - .5)*9 + 0.1*k, y + 0.09*k, -4 + 6.2*a[2], 0.016, 0.6, 0.75, 1.0]) for k in range(3)]
    if s_ in ('hit', 'cabin', 'shell'):
        for j in range(80): a = RNG[3400 + j]; u = (t*(1.8 + a[4]) + a[0]) % 1; th = a[1]*6.283; q = 1.3*u*(0.4 + a[2]); out.append([q*math.cos(th), 1.95 + 0.7*q*abs(math.sin(th)) - 1.6*u*u, -0.1 + q*(a[3] - .3), 0.035*(1 - u) + .004, 1.0, 0.85, 0.4])
    if s_ in ('told', 'rubber', 'fried'): dust(out, t, 3500, 45)
    burst(out, t, T_BLAST, (0, 1.35, 0.3), 3600, 140, (1.0, 0.65, 0.15), 0.8, 3.0); burst(out, t, T_BALL, (0, 1.9, 0.6), 3800, 120, ELEC); burst(out, t, wt(1, 0), (0, 2.0, 0.3), 3700, 110, (1, 1, 1), 0.5)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(tire=np.array([0.45, 1.36, 0.0]), handle=np.array([0.35, 0.78, 0.3]), roof=np.array([0.0, 1.9, 0.3]))
IMPACTS = [(0.05, 1.0), (wt(1, 0), 1.0), (wt(1, 'this'), 0.7), (wt(1, 'fine'), 0.9), (wt(2, 'told'), 0.6), (wt(2, 'rubber'), 0.9), (wt(3, 0), 1.0), (wt(3, 'jumped'), 0.9), (wt(3, 'miles'), 0.8), (wt(4, 'rubber'), 0.7), (T_BLAST, 1.0), (wt(5, 'everyone'), 0.8), (wt(5, 'fried'), 1.0), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'metal'), 0.9), (wt(7, 'around'), 0.9), (wt(8, 'shut'), 0.7), (wt(8, 'touch'), 1.0)]
GLITCH = [wt(1, 0), wt(3, 0), T_BLAST, T_BALL, wt(8, "don't")]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
