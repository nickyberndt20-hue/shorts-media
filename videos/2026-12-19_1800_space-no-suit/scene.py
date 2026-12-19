"""No suit in space (physics: busted film myth, brand TLTY 2i). Sets: space, tongue, chamber, boom, skin, puff, ice, warm, rescue."""
import kit
from kit import *
HERO0 = ((0.2, 1.6, 4.3), (0.0, 1.62, 0.0), 56)
HERO = ((-0.3, 1.5, 4.8), (0.0, 1.62, 0.0), 56)
SPEC = [
 (0, None, 'space', HERO0, HERO),
 (1, None, 'tongue', ((0.5, 1.7, 4.3), (0.0, 1.6, 0.0), 54), ((0.3, 1.6, 3.7), (0.0, 1.6, 0.0), 54)),
 (1, 'tongue', 'tongue', ((-0.5, 0.9, 2.9), (0.0, 1.3, 0.2), 56), ((-0.35, 0.95, 2.5), (0.0, 1.3, 0.2), 56)),
 (1, 'and', 'tongue', ((0.0, 1.6, 4.0), (0.0, 1.6, 0.0), 54), ((0.0, 1.6, 3.6), (0.0, 1.6, 0.0), 54)),
 (2, None, 'chamber', ((0.8, 1.6, 5.4), (0.0, 1.35, 0.0), 54), ((0.6, 1.5, 4.8), (0.0, 1.35, 0.0), 54)),
 (2, 'lost', 'chamber', ((-0.7, 1.3, 4.0), (0.25, 1.3, 0.0), 56), ((-0.5, 1.3, 3.5), (0.25, 1.3, 0.0), 56)),
 (3, None, 'boom', ((0.4, 1.6, 4.9), (0.0, 1.55, 0.0), 54), ((0.25, 1.55, 4.4), (0.0, 1.55, 0.0), 54)),
 (3, 'nah', 'skin', ((-0.5, 1.4, 4.6), (0.0, 1.35, 0.0), 54), ((-0.35, 1.4, 4.1), (0.0, 1.35, 0.0), 54)),
 (4, None, 'puff', ((0.4, 1.4, 4.9), (0.0, 1.4, 0.0), 54), ((0.3, 1.4, 4.5), (0.0, 1.4, 0.0), 54)),
 (4, 'like', 'puff', ((-0.6, 0.9, 4.4), (0.0, 1.5, 0.0), 58), ((-0.45, 0.9, 4.1), (0.0, 1.5, 0.0), 58)),
 (5, None, 'ice', ((0.6, 1.5, 4.9), (0.0, 1.3, 0.0), 54), ((0.4, 1.5, 4.4), (0.0, 1.3, 0.0), 54)),
 (5, 'freeze', 'ice', ((-0.6, 1.2, 4.0), (0.0, 1.35, 0.0), 56), ((-0.45, 1.2, 3.6), (0.0, 1.35, 0.0), 56)),
 (6, None, 'ice', ((0.1, 1.4, 3.5), (0.0, 1.4, 0.0), 56), ((0.1, 1.4, 3.2), (0.0, 1.4, 0.0), 54)),
 (7, None, 'ice', ((0.0, 1.4, 4.8), (0.0, 1.35, 0.0), 54), ((0.0, 1.4, 4.5), (0.0, 1.35, 0.0), 54)),
 (7, 'with', 'warm', ((0.5, 1.5, 5.0), (0.0, 1.35, 0.0), 54), ((0.35, 1.5, 4.4), (0.0, 1.35, 0.0), 54)),
 (8, None, 'tank', ((0.4, 1.6, 4.7), (0.0, 1.4, 0.0), 54), ((0.3, 1.6, 4.2), (0.0, 1.4, 0.0), 54)),
 (8, 'he', 'rescue', ((0.8, 1.9, 4.9), (0.0, 1.0, 0.0), 54), ((0.6, 1.8, 4.5), (0.0, 1.0, 0.0), 54)),
 (8, 'got', 'rescue', ((-0.7, 1.4, 4.8), (0.0, 1.2, 0.0), 54), ((-0.5, 1.4, 4.3), (0.0, 1.3, 0.0), 54)),
 (9, None, 'space', ((0.0, 1.3, 4.8), (0.0, 1.35, 0.0), 56), ((0.0, 1.3, 4.4), (0.0, 1.35, 0.0), 56)),
 (9, 'chad', 'space', ((1.2, 1.3, 4.6), (0.0, 1.35, 0.0), 56), ((1.1, 1.3, 4.3), (0.0, 1.35, 0.0), 56)),
 (9, 'soyjak', 'space', ((-1.2, 1.3, 4.6), (0.0, 1.35, 0.0), 56), ((-1.1, 1.3, 4.3), (0.0, 1.35, 0.0), 56)),
 (10, None, 'space', ((0.0, 1.5, 5.0), (0.0, 1.62, 0.0), 56), HERO),
 (10, 'hoped', 'space', HERO, HERO0),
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
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.16, 0.16, 0.22))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), SH.get(SETOF[n], 7.0))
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
SH = dict()
T_POP = wt(2, 'lost'); T_BOOM = wt(3, 'explode'); T_BALL = wt(7, 'nope'); T_AIR = wt(8, 'got')
SUIT = (0.86, 0.88, 0.92); SIL = (0.66, 0.69, 0.75); BLUE = (0.12, 0.4, 0.85); DEEP = (0.03, 0.04, 0.11); ICE = (0.65, 0.88, 1.0)
BGS = dict(space=DEEP, tongue=(0.25, 0.1, 0.35), chamber=(0.2, 0.26, 0.34), boom=(0.2, 0.06, 0.08), skin=(0.1, 0.25, 0.4), puff=DEEP, ice=DEEP, warm=DEEP, tank=(0.35, 0.08, 0.1), rescue=(0.2, 0.26, 0.34))
def build(r): kit.build(r)
def earth(r, I, t, c=(1.9, 4.1, -7.5), R_=2.3):
    c = np.array(c); sph(r, I, c, R_, (0.12, 0.38, 0.9), spec=0.8, emis=0.25)
    for k in range(12): a = k*2.4 + 0.15*t; b = 0.5 + 2.1*((k*0.37) % 1); e = np.array([math.sin(b)*math.cos(a), math.cos(b), math.sin(b)*math.sin(a)]); e[2] = abs(e[2]); sph(r, I, c + e*R_*0.86, (0.62, 0.42, 0.45), (0.25, 0.65, 0.25) if k % 3 else WHITE, emis=0.2)
def suitman(r, I, P, t, puff=0.0, helmet=False, **kw):
    kw.setdefault('lean', -0.25*kw.get('jaw', 0.0)); kw['lean'] = kw['lean'] or -0.25*kw.get('jaw', 0.0)   # stay upright so suit parts and head line up
    w = 1.15 + 0.75*puff; person(r, I, P, t, coat=SUIT, legs=SUIT, hair=kw.pop('hair', (0.35, 0.2, 0.1)), wide=w, **kw)
    if puff > 0.02: I.append(it(r, 'sph', M(P, T(0, 0.95, 0.0), S(0.3 + 0.35*puff, 0.42 + 0.06*puff, 0.24 + 0.3*puff)), SUIT, spec=0.8)); [I.append(it(r, 'sph', M(P, T(sx*0.135, 1.575, 0.08), S(0.06 + 0.035*puff)), (0.97, 0.66, 0.56))) for sx in (-1, 1)]
    z = 0.2 + 0.36*puff
    I.append(it(r, 'box', M(P, T(0, 1.02, z), S(0.26, 0.2, 0.08)), SIL, spec=1.2)); [I.append(it(r, 'cyl', M(P, T(x, 1.04, z + 0.04), RX(math.pi/2), S(0.035, 0.03, 0.035)), c, emis=0.5)) for x, c in ((-0.07, RED), (0.0, GOLD), (0.07, (0.2, 0.9, 0.3)))]
    I.append(it(r, 'ring', M(P, T(0, 1.46, 0), RX(math.pi/2), S(0.21, 0.21, 1.3)), BLUE, spec=1.5)); I.append(it(r, 'rb', M(P, T(0, 1.2, -0.28), S(0.26, 0.34, 0.14)), SIL))
    if helmet: I.append(it(r, 'sph', M(P, T(0, 1.68, 0), S(0.33, 0.34, 0.33)), (0.8, 0.92, 1.0), alpha=0.32, spec=2.5, order=3))
def space(r, I, t, s):
    earth(r, I, t); m = M(T(0.0, 0.35 + 0.08*math.sin(t*2.2), 0), RZ(0.22*math.sin(t*1.7)), RY(0.25*math.sin(t*1.3))); fl = [wp(m, (-0.75, 1.65 + 0.16*math.sin(t*9), 0.25)), wp(m, (0.75, 1.65 - 0.16*math.sin(t*9), 0.25))]
    suitman(r, I, m, t, puff=0.35 + 0.1*math.sin(t*6), hands=fl, jaw=1.9); h = wp(m, (0.02, 1.5, 0.3)); sph(r, I, h + np.array([0, -0.02, 0.03]), (0.05, 0.035, 0.09), (0.95, 0.35, 0.4))
    c = np.array([1.05, 2.15 + 0.1*math.sin(t*2), -0.3]); Q = M(T(*c), RZ(t*0.9), RX(t*0.6)); I.append(it(r, 'sph', M(Q, S(0.3)), SUIT, spec=1.4)); I.append(it(r, 'sph', M(Q, T(0, 0, 0.09), S(0.25, 0.22, 0.24)), GOLD, spec=2.2, emis=0.2))
    c = np.array([-1.25, 2.6, -1.6]); Q = M(T(*c), RZ(0.4 + 0.1*math.sin(t)), RY(0.5)); I.append(it(r, 'cyl', M(Q, T(0, -0.35, 0), S(0.28, 0.7, 0.28)), SIL, spec=1.5)); [I.append(it(r, 'box', M(Q, T(sx*0.85, 0, 0), S(0.95, 0.42, 0.04)), (0.12, 0.25, 0.75), spec=1.8, emis=0.2)) for sx in (-1, 1)]
def rays(r, I, col, t, y=1.7): [I.append(it(r, 'cone', M(T(0, y, -2.85), RZ(q*math.pi/6 + t*0.6), S(0.5, 6, 0.02)), col, emis=0.25)) for q in range(12)]
def tongue(r, I, t, s):
    room(r, I, (0.36, 0.16, 0.5), (0.2, 0.12, 0.3)); rays(r, I, (0.5, 0.24, 0.66), t); c = np.array([0.0, 1.85 + 0.03*math.sin(t*9), -0.3]); ok = t > wt(1, 'and') - 0.05; o = 0.75 if ok else 1.0
    sph(r, I, c, (0.98, 1.1, 0.8), SKIN); sph(r, I, c + [0, 0.62, -0.12], (1.02, 0.62, 0.82), (0.35, 0.2, 0.1)); sph(r, I, c + [0, 0.02, 0.83], (0.16, 0.18, 0.2), mix(SKIN, RED, 0.2)); [sph(r, I, c + [sx*0.98, 0, 0], (0.16, 0.26, 0.16), SKIN) for sx in (-1, 1)]
    for sx in (-1, 1): sph(r, I, c + [sx*0.36, 0.28, 0.66], (0.23, 0.27, 0.16), WHITE, emis=0.25); sph(r, I, c + [sx*0.34 + 0.02*math.sin(t*23), 0.26, 0.8], 0.09, BLACK); box(r, I, c + [sx*0.38, 0.64, 0.68], (0.4, 0.08, 0.1), (0.25, 0.14, 0.07), rot=RZ(-sx*0.3))
    sph(r, I, c + [0, -0.5, 0.6], (0.48, 0.32*o, 0.2), (0.25, 0.03, 0.06)); box(r, I, c + [0, -0.28, 0.76], (0.5, 0.1, 0.08), WHITE)
    g_ = c + np.array([0, -0.62, 0.78]); sph(r, I, g_ + [0, 0, 0.05], (0.3, 0.12, 0.42), (0.95, 0.35, 0.42), spec=1.4); sph(r, I, g_ + [0, -0.1, 0.36], (0.27, 0.17, 0.16), (0.95, 0.35, 0.42), spec=1.4)
    for q in range(22):
        a = RNG[40 + q]; u = (t*(1.1 + a[0]) + a[1]) % 1; p = g_ + np.array([(a[2] - .5)*0.5, 0.1 + 0.75*u*(0.4 + a[3]), 0.12 + 0.3*a[4]]); sph(r, I, p, 0.035 + 0.07*math.sin(math.pi*min(1, u*1.1))*a[5] + 0.015, (0.75, 0.95, 1.0), spec=2.2, emis=0.35, alpha=0.8, order=2)
    I.append(it(r, 'ring', M(T(0, 0.72, -0.3), RX(math.pi/2), S(0.85, 0.75, 2.6)), BLUE, spec=1.5)); sph(r, I, (0, 0.1, -0.4), (1.5, 0.65, 0.7), SUIT)
    if ok: u = pop(t, wt(1, 'and') - 0.05); k = M(T(0.72, 0.95, 0.9), S(0.36*max(.02, u))); I.append(it(r, 'rb', M(k, S(0.62, 0.5, 0.4)), SUIT)); [I.append(it(r, 'rb', M(k, T(-0.1, 0.33 - 0.22*q, 0.34), S(0.46, 0.125, 0.2)), SUIT)) for q in range(4)]; I.append(it(r, 'rb', M(k, T(0.25, 0.75, 0.1), S(0.2, 0.5, 0.2)), SUIT))
def vac(r, I, t, lamp=RED):
    box(r, I, (0, -0.05, 0), (12, 0.1, 12), (0.34, 0.38, 0.44), spec=0.8); [box(r, I, (-3 + 0.75*q, 0.01, 0), (0.04, 0.02, 8), (0.2, 0.23, 0.28)) for q in range(9)]
    for q in range(16): a = q*math.pi/8; p = np.array([2.7*math.cos(a), 1.9 + 2.7*math.sin(a), -2.2]); box(r, I, p, (1.15, 0.45, 0.9), SIL if q % 2 else mix(SIL, BLACK, 0.25), rot=RZ(a + math.pi/2), spec=1.5); sph(r, I, p*np.array([0.94, 1, 1]) + [0, 0, 0.46], 0.08, GOLD, spec=1.6)
    I.append(it(r, 'cyl', M(T(0, 1.9, -2.7), RX(math.pi/2), S(2.6, 0.1, 2.6)), (0.42, 0.48, 0.56), spec=1.0)); box(r, I, (0, 3.0, -2.45), (1.9, 0.75, 0.1), DKWOOD, spec=1.0); box(r, I, (0, 3.0, -2.4), (1.75, 0.6, 0.1), (0.55, 0.85, 0.95), emis=0.45)
    for q, x in enumerate((-0.5, 0.0, 0.5)): sph(r, I, (x, 2.95 + 0.03*abs(math.sin(t*12 + q)), -2.32), 0.13, SKIN); sph(r, I, (x, 3.05, -2.34), (0.14, 0.09, 0.12), [(0.2, 0.12, 0.06), BLACK, (0.7, 0.5, 0.25)][q]); box(r, I, (x, 2.74, -2.32), (0.3, 0.16, 0.06), WHITE); [sph(r, I, (x + sx*0.05, 2.97, -2.2), 0.022, BLACK) for sx in (-1, 1)]
    on = int(t*6) % 2; [sph(r, I, (sx*1.45, 3.05, -2.1), 0.16, lamp, emis=1.0 if on else 0.15) for sx in (-1, 1)]
def hose(r, I, a, b, t, w=0.0, col=BLUE):
    a, b = np.asarray(a, float), np.asarray(b, float); pts = [a*(1 - u) + b*u + np.array([w*math.sin(t*15 + u*7)*u, -0.35*math.sin(math.pi*u) + w*math.cos(t*13 + u*6)*u, 0]) for u in np.linspace(0, 1, 9)]
    [cyl(r, I, p, q, 0.055, col, spec=1.0) for p, q in zip(pts, pts[1:])]; return pts[-1]
def chamber(r, I, t, s):
    vac(r, I, t); u = t - T_POP; j = 0.03*math.sin(t*37) if u > 0 else 0; P = M(T(-0.35 + j, 0, 0.1), RY(0.25)); hip = wp(P, (0.3, 1.1, 0.2))
    if u < 0: suitman(r, I, P, t, helmet=True, hands=[wp(P, (-0.5, 1.7 + 0.1*math.sin(t*8), 0.2)), None], jaw=0.1); hose(r, I, (2.0, 2.4, -0.6), hip, t)
    else:
        suitman(r, I, P, t, helmet=True, hands=[wp(P, (-0.28, 1.5 + 0.1*math.sin(t*15), 0.4)), hip + np.array([0.04, 0.02, 0.08])], jaw=1.8); e = hose(r, I, (2.0, 2.4, -0.6), (0.85, 1.25, 0.5), t, 0.22); sph(r, I, e, 0.1, GOLD, spec=1.8)
        for q in range(26): a = RNG[700 + q]; v = (t*2.4 + a[0]) % 1; sph(r, I, hip + np.array([0.15 + 1.5*v, (a[1] - .4)*1.1*v, 0.2 + (a[2] - .2)*0.9*v]), 0.04 + 0.13*v, WHITE, emis=0.4, alpha=0.75*(1 - v) + .05, order=2)
def boom(r, I, t, s):      # a cinema screen with the film version: a cartoon balloon man bursts into confetti
    room(r, I, (0.3, 0.08, 0.1), (0.16, 0.05, 0.07)); [cyl(r, I, (sx*(1.75 + 0.2*q), 0, -1.3), (sx*(1.75 + 0.2*q), 5, -1.3), 0.14, (0.7, 0.08, 0.1) if q % 2 else (0.5, 0.05, 0.08)) for sx in (-1, 1) for q in range(4)]
    box(r, I, (0, 2.15, -1.5), (3.3, 2.5, 0.1), GOLD, spec=1.2); box(r, I, (0, 2.15, -1.43), (3.1, 2.3, 0.1), (0.05, 0.06, 0.2), emis=0.3); [sph(r, I, (-1.4 + 2.8*RNG[60 + q][0], 1.1 + 2.1*RNG[60 + q][1], -1.36), 0.03, WHITE, emis=1.0) for q in range(18)]
    u = cl((t - st(3))/(T_BOOM - st(3) + 0.05))
    if t < T_BOOM + 0.05: m = M(T(0.03*math.sin(t*50)*u, 1.05, -1.0), S(0.95, 0.95, 0.6)); suitman(r, I, m, t, puff=0.2 + 1.1*u, hands=[wp(m, (-0.95, 1.5, 0.2)), wp(m, (0.95, 1.5, 0.2))], jaw=1.8)
    else:
        v = t - T_BOOM; [box(r, I, (q_[0], q_[1], -0.9 + 1.5*v*a[4]), (0.17, 0.12, 0.02), [RED, GOLD, (0.2, 0.8, 0.4), BLUE, WHITE][q % 5], rot=M(RY(t*9 + q), RX(t*7 + q)), emis=0.4) for q in range(44) for a in [RNG[820 + q]] for q_ in [(math.cos(a[0]*6.28)*(0.3 + 2.4*a[1]*min(1, v*2.5)), 2.1 + math.sin(a[0]*6.28)*(0.2 + 1.5*a[1]*min(1, v*2.5)) - 0.9*v*v)]]
        k = pop(t, T_BOOM + 0.05); [I.append(it(r, 'cone', M(T(0, 2.15, -1.2), RZ(q*math.pi/5), S(0.3*k + .01, 1.3*k*(1 + 0.2*(q % 2)) + .01, 0.05)), (1, 0.75, 0.15) if q % 2 else (1, 0.4, 0.1), emis=0.8)) for q in range(10)]
    for q, x in enumerate((-0.9, 0.0, 0.9)): sph(r, I, (x, 0.62 + 0.05*abs(math.sin(t*10 + q)), 0.95), 0.2, (0.3, 0.18, 0.1)); box(r, I, (x, 0.2, 1.05), (0.75, 0.7, 0.2), (0.65, 0.1, 0.12))
def skin(r, I, t, s):
    room(r, I, (0.16, 0.36, 0.56), (0.12, 0.2, 0.3)); rays(r, I, (0.24, 0.48, 0.7), t, 1.5); P = M(T(0, 0, 0), RY(0.1*math.sin(t*6))); person(r, I, P, t, coat=SKIN, legs=(0.15, 0.3, 0.7), hair=(0.35, 0.2, 0.1), wide=1.35, hands=[wp(P, (-0.62, 1.82 + 0.04*math.sin(t*14), 0.1)), wp(P, (0.62, 1.82 + 0.04*math.sin(t*14), 0.1))], jaw=0.5)
    for sx in (-1, 1): sph(r, I, wp(P, (sx*0.52, 1.5, 0.05)), (0.15, 0.17, 0.15), SKIN)
    for q in range(8):
        a = q*math.pi/4 + 0.2; d = np.array([math.cos(a), math.sin(a), 0]); L = 0.2 + 0.1*abs(math.sin(t*9 + q)); c = np.array([0, 1.3, -0.1]); b = c + d*np.array([0.85, 1.15, 0]); cyl(r, I, b, b + d*L, 0.06, (1, 0.6, 0.15), emis=0.6); spike(r, I, b + d*L, b + d*(L + 0.25), 0.15, (1, 0.6, 0.15), emis=0.6)
    I.append(it(r, 'sph', M(T(0, 1.25, 0), S(0.92, 1.35, 0.6)), (0.55, 0.95, 1.0), alpha=0.22, spec=2.4, order=3))
def puff(r, I, t, s):
    earth(r, I, t, (-1.8, 4.2, -7.5)); u = ease((t - st(4) + 0.1)/0.9); w = 0.05*math.sin(t*10)*u; m = M(T(0, 0.25 + 0.35*u + 0.06*math.sin(t*3), 0), RZ(0.12*math.sin(t*2.6)), S(1 + w, 1 - w, 1)); suitman(r, I, m, t, puff=0.05 + 1.25*u, hands=[wp(m, (-0.75 - 0.25*u, 1.35 + 0.1*math.sin(t*8), 0.15)), wp(m, (0.75 + 0.25*u, 1.35 - 0.1*math.sin(t*8), 0.15))], jaw=1.2)
    if t > wt(4, 'like') - 0.1:
        for q, (x, y, c) in enumerate(((-1.15, 2.6, RED), (1.2, 2.45, GOLD), (0.95, 0.55, (0.3, 0.85, 0.45)))): k = pop(t, wt(4, 'like') - 0.1 + 0.08*q); p = np.array([x, y + 0.08*math.sin(t*4 + q), -0.4]); sph(r, I, p, np.array([0.28, 0.34, 0.28])*max(.02, k), c, spec=2.0, emis=0.15); cyl(r, I, p + [0, -0.34*k, 0], p + [0.05*math.sin(t*5 + q), -1.0*k - .01, 0], 0.012, WHITE)
def ice(r, I, t, s):
    earth(r, I, t, (2.0, 4.3, -7.5), 1.9); fr = ease((t - wt(5, 'freeze') + 0.35)/0.5); j = 0.025*math.sin(t*60)*(1 if fr < 0.9 else 0.2); m = M(T(j, 0.15, 0), RZ(0.05*math.sin(t*2))); blue = mix(SKIN, ICE, fr)
    br = t - T_BALL
    suitman(r, I, m, t, hands=[wp(m, (0.2, 1.2, 0.35)), wp(m, (-0.2, 1.12, 0.35))], jaw=0.6 + 0.4*abs(math.sin(t*25)), hair=mix((0.35, 0.2, 0.1), WHITE, fr))
    if br < 0:
        if fr > 0.02: box(r, I, (0, 1.25, 0), (1.5*(0.4 + 0.6*fr), 2.45*fr + .01, 1.0), ICE, spec=2.5, alpha=0.42, order=3, emis=0.15); [spike(r, I, (-0.65 + 0.26*q, 0.12, 0.45), (-0.65 + 0.26*q, 0.1 - 0.35*fr - 0.1*(q % 2), 0.45), 0.09*fr + .005, ICE, spec=2.0, emis=0.2) for q in range(6)]
        box(r, I, (0, 2.5, 0.0), (1.55*fr + .01, 0.14*fr + .01, 1.05), WHITE, emis=0.2)
    else:
        for q in range(30): a = RNG[900 + q]; th = a[0]*6.28; d = np.array([math.cos(th), math.sin(th), 0.6*a[1]]); box(r, I, np.array([0, 1.3, 0.2]) + d*(0.6 + 4.5*br*(0.4 + a[2])), (0.12 + 0.25*a[3], 0.12 + 0.2*a[4], 0.12), ICE, rot=M(RY(t*8 + q), RX(t*6)), spec=2.2, emis=0.3)
    T_ = M(T(-1.1, 1.0, -0.2), RZ(0.08)); I.append(it(r, 'cyl', M(T_, S(0.11, 1.5, 0.11)), WHITE, spec=1.5)); I.append(it(r, 'sph', M(T_, S(0.2)), BLUE, emis=0.4)); I.append(it(r, 'cyl', M(T_, T(0, 0, 0.06), S(0.075, 0.1 + 1.25*(1 - cl((t - st(5))/1.3)), 0.075)), BLUE if br < 0 else RED, emis=0.5))
def warm(r, I, t, s):      # the body glows; only thin slow rays leave. next to it a steel bottle that keeps tea hot by the same trick
    earth(r, I, t, (2.2, 4.4, -7.5), 1.9); m = M(T(-0.5, 0.2 + 0.05*math.sin(t*3), 0), RZ(0.06*math.sin(t*2))); suitman(r, I, m, t, puff=0.2, hands=[wp(m, (-0.5, 1.75 + 0.06*math.sin(t*8), 0.2)), wp(m, (0.5, 1.2, 0.3))], jaw=0.3)
    I.append(it(r, 'sph', M(m, T(0, 1.05, -0.35), S(0.8, 1.2, 0.2)), (1.0, 0.45, 0.1), alpha=0.35, emis=1.0, order=1)); sph(r, I, wp(m, (0, 1.3, 0.35)), 0.09 + 0.02*math.sin(t*10), (1, 0.45, 0.1), emis=1.0)
    for q in range(5): u = (t*0.45 + q/5) % 1; a = 2.2 + 0.5*q; d = np.array([math.cos(a), math.sin(a), 0]); c = wp(m, (0, 1.2, 0.1)) + d*(0.75 + 0.6*u); pts = [c + d*0.09*k + np.array([-d[1], d[0], 0])*0.05*math.sin(k*1.6 + t*5) for k in range(6)]; [cyl(r, I, p0, p1, 0.028, (1, 0.5, 0.15), emis=1.0, alpha=1 - 0.7*u, order=1) for p0, p1 in zip(pts, pts[1:])]
    Q = M(T(0.72, 0.75, 0.2), RZ(-0.12 + 0.03*math.sin(t*6)), S(1.1)); I.append(it(r, 'cyl', M(Q, S(0.26, 0.95, 0.26)), (0.1, 0.5, 0.35), spec=1.8)); I.append(it(r, 'cyl', M(Q, T(0, 0.95, 0), S(0.22, 0.2, 0.22)), SIL, spec=2.0)); I.append(it(r, 'cyl', M(Q, T(0, 0.2, 0), S(0.268, 0.08, 0.268)), SIL, spec=2.0)); I.append(it(r, 'cyl', M(Q, T(0, 0.75, 0), S(0.268, 0.08, 0.268)), SIL, spec=2.0)); n = wp(Q, (0, 1.2, 0))
    [sph(r, I, n + np.array([0.06*math.sin(t*4 + q*2), 0.5*((t*0.6 + q/5) % 1), 0]), 0.05 + 0.07*((t*0.6 + q/5) % 1), WHITE, emis=0.4, alpha=0.6*(1 - (t*0.6 + q/5) % 1) + .03, order=2) for q in range(5)]
def tank(r, I, t, s):
    room(r, I, (0.45, 0.1, 0.14), (0.25, 0.08, 0.1)); rays(r, I, (0.62, 0.16, 0.2), t); Q = M(T(0.0, 0.45, 0.0), RZ(0.05*math.sin(t*9))); I.append(it(r, 'cyl', M(Q, S(0.48, 1.35, 0.48)), WHITE, spec=1.6)); I.append(it(r, 'sph', M(Q, T(0, 1.35, 0), S(0.48, 0.3, 0.48)), WHITE, spec=1.6)); I.append(it(r, 'cyl', M(Q, T(0, 1.6, 0), S(0.14, 0.2, 0.14)), GOLD, spec=1.8)); I.append(it(r, 'cyl', M(Q, T(0, 0.15, 0), S(0.49, 0.14, 0.49)), BLUE))
    g_ = M(Q, T(0, 0.85, 0.48)); I.append(it(r, 'cyl', M(g_, RX(math.pi/2), S(0.4, 0.08, 0.4)), BLACK)); I.append(it(r, 'cyl', M(g_, T(0, 0, 0.03), RX(math.pi/2), S(0.35, 0.08, 0.35)), CREAM, emis=0.3)); I.append(it(r, 'box', M(g_, T(-0.17, -0.12, 0.12), RZ(0.6), S(0.25, 0.09, 0.02)), RED, emis=0.5)); a = 1.9*(1 - ease((t - st(8))/0.6)) + 0.6 + 0.06*math.sin(t*30); I.append(it(r, 'box', M(g_, T(0, 0, 0.14), RZ(a), T(-0.12, 0, 0), S(0.3, 0.045, 0.03)), BLACK)); I.append(it(r, 'sph', M(g_, T(0, 0, 0.14), S(0.05)), BLACK))
    for sx in (-1, 1): sph(r, I, (sx*1.15, 2.55, -0.4), 0.17, RED, emis=1.0 if int(t*6) % 2 else 0.2); box(r, I, (sx*1.15, 2.36, -0.4), (0.4, 0.1, 0.4), BLACK)
def rescue(r, I, t, s):
    up = ease((t - wt(8, 'woke') + 0.12)/0.35); ok = t > T_AIR; vac(r, I, t, (0.15, 1.0, 0.3) if ok else RED); a = -1.45*(1 - up); P = M(T(0, 0.1 + 0.95*(1 - up), 0.75*(1 - up) - 0.1), RX(a)); box(r, I, (0, 0.72, -0.75), (1.1, 0.14, 2.1) if up < 0.5 else (0.01, 0.01, 0.01), BLUE, spec=0.8); [cyl(r, I, (x, 0, z), (x, 0.7, z), 0.05, SIL) for x in (-0.45, 0.45) for z in (-1.6, 0.2) if up < 0.5]; hs = [wp(P, (-0.55, 1.1 + 0.9*up, 0.1 + 0.1*up)), wp(P, (0.55, 1.1 + 0.9*up, 0.1 + 0.1*up))]
    suitman(r, I, P, t, hands=hs, jaw=1.2*up, lean=0.0)
    if not ok:
        for q in range(3): th = t*4 + q*2.09; sph(r, I, np.array([0.4*math.cos(th), 1.75, -0.7 + 0.4*math.sin(th)]), 0.07, GOLD, emis=0.9)
    else:
        for q in range(60): b = RNG[980 + q]; v = (t*1.3 + b[0]) % 1; sx = 1 if q % 2 else -1; sph(r, I, (sx*(2.1 - 1.9*v), 2.6 - 1.7*v*b[1] + 0.2*math.sin(t*5 + q), -0.8 + 1.5*b[2]), 0.05 + 0.1*v, ICE, emis=0.5, alpha=0.55*(1 - v) + .05, order=2)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('space', 'puff', 'ice', 'warm'):
        for j in range(170): a = RNG[3000 + j]; out.append([(a[0] - .5)*26, -7 + 20*a[1], -14 - 6*a[2], 0.03 + 0.05*a[3]*(0.6 + 0.4*math.sin(t*5 + j)), 1, 1, 0.95])
    if s_ == 'space':
        m = np.array([0.0, 1.85 + 0.08*math.sin(t*2.2), 0.4])
        for j in range(70): a = RNG[3200 + j]; u = (t*(1.2 + a[4]) + a[0]) % 1; th = a[1]*6.283; out.append([m[0] + 0.7*u*math.cos(th), m[1] + 0.7*u*math.sin(th), m[2] + 0.5*u, 0.035*(1 - u) + .004, 0.8, 0.95, 1.0])
    if s_ in ('tongue', 'boom', 'skin', 'tank', 'chamber', 'rescue'): dust(out, t, 3300, 40)
    burst(out, t, T_BALL, (0, 1.4, 0.4), 3600, 120, ICE); burst(out, t, T_BOOM + 0.04, (0, 2.1, -0.8), 3800, 110, (1, 0.7, 0.2)); burst(out, t, T_POP, (0.1, 1.1, 0.4), 3500, 90, (1, 1, 1), 0.5)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(hose=np.array([0.05, 1.1, 0.4]), tongue=np.array([0.0, 1.2, 0.9]), bottle=np.array([0.8, 1.45, 0.3]))
IMPACTS = [(0.05, 1.0), (wt(1, 'spit'), 0.9), (wt(1, 'tongue'), 1.0), (wt(1, 'lived'), 0.9), (wt(2, 0), 0.6), (T_POP, 1.0), (T_BOOM + 0.04, 1.0), (wt(3, 'nah'), 0.9), (wt(3, 'strong'), 0.8), (wt(4, 'puff'), 0.7), (wt(4, 'balloon'), 0.9), (wt(5, 'cold'), 0.7), (wt(5, 'freeze'), 1.0), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'slowly'), 0.6), (wt(8, 'danger'), 0.9), (wt(8, 'no'), 1.0), (wt(8, 'passed'), 0.8), (T_AIR, 0.9), (wt(8, 'woke'), 1.0)]
GLITCH = [wt(1, 'tongue'), T_POP, T_BOOM, T_BALL, wt(8, 'he')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
