"""The gladiator lie (history myth, brand TLTY 2i). Sets: arena, walk, ref, rent, pay, broke, thumb, film."""
import kit
from kit import *
HERO0 = ((0.2, 1.25, 5.0), (0.0, 1.45, 0.0), 56)
HERO = ((-0.3, 1.2, 5.5), (0.0, 1.45, 0.0), 56)
SPEC = [
 (0, None, 'arena', HERO0, HERO),
 (1, None, 'walk', ((0.8, 2.6, 8.3), (0.0, 1.3, 0.0), 54), ((0.5, 2.4, 7.5), (0.0, 1.3, 0.0), 54)),
 (1, 'probably', 'walk', ((-1.2, 1.1, 4.4), (-0.1, 1.1, 0.6), 56), ((-0.9, 1.1, 3.9), (-0.1, 1.1, 0.6), 56)),
 (2, None, 'ref', ((0.5, 1.5, 5.0), (0.0, 1.35, 0.0), 54), ((0.3, 1.5, 4.5), (0.0, 1.35, 0.0), 54)),
 (2, 'big', 'ref', ((-0.8, 1.0, 3.7), (0.0, 1.6, 0.1), 58), ((-0.6, 1.0, 3.3), (0.0, 1.65, 0.1), 58)),
 (3, None, 'rent', ((0.6, 1.7, 5.4), (0.0, 1.35, 0.0), 54), ((0.4, 1.6, 4.9), (0.0, 1.35, 0.0), 54)),
 (3, 'like', 'rent', ((-1.3, 1.4, 4.4), (0.1, 1.2, -0.1), 56), ((-1.1, 1.4, 4.0), (0.1, 1.2, -0.1), 56)),
 (4, None, 'pay', ((0.7, 1.5, 4.8), (0.0, 1.2, 0.0), 54), ((0.5, 1.5, 4.3), (0.0, 1.2, 0.0), 54)),
 (4, 'boss', 'pay', ((-0.9, 1.4, 3.9), (0.3, 1.4, 0.0), 54), ((-0.7, 1.4, 3.4), (0.3, 1.4, 0.0), 54)),
 (5, None, 'broke', ((0.4, 1.5, 5.0), (0.25, 1.3, 0.0), 56), ((0.35, 1.5, 4.6), (0.25, 1.3, 0.0), 56)),
 (5, 'buy', 'broke', ((-0.6, 1.2, 4.4), (0.2, 1.4, 0.0), 56), ((-0.5, 1.2, 4.0), (0.2, 1.4, 0.0), 56)),
 (6, None, 'thumb', ((0.6, 1.2, 5.6), (0.0, 1.9, 0.0), 56), ((0.4, 1.1, 5.0), (0.0, 1.95, 0.0), 56)),
 (6, 'meant', 'thumb', ((-0.7, 0.5, 4.2), (0.0, 1.9, -0.2), 60), ((-0.5, 0.5, 3.8), (0.0, 1.9, -0.2), 60)),
 (7, None, 'thumb', ((0.1, 1.1, 3.9), (0.0, 1.95, -0.2), 56), ((0.1, 1.1, 3.6), (0.0, 1.95, -0.2), 54)),
 (8, None, 'spin', ((0.0, 1.5, 5.2), (0.0, 1.75, 0.0), 54), ((0.0, 1.5, 4.8), (0.0, 1.75, 0.0), 54)),
 (8, 'nobody', 'spin', ((0.5, 1.4, 4.6), (0.0, 1.8, 0.0), 54), ((0.3, 1.4, 4.1), (0.0, 1.8, 0.0), 54)),
 (8, 'hollywood', 'film', ((0.8, 1.6, 5.0), (0.0, 1.45, 0.0), 54), ((0.6, 1.6, 4.5), (0.0, 1.45, 0.0), 54)),
 (9, None, 'arena', ((0.0, 1.2, 5.2), (0.0, 1.45, 0.0), 56), ((0.0, 1.2, 4.8), (0.0, 1.45, 0.0), 56)),
 (9, 'chad', 'arena', ((1.3, 1.2, 4.9), (0.0, 1.45, 0.0), 56), ((1.2, 1.2, 4.6), (0.0, 1.45, 0.0), 56)),
 (9, 'soyjak', 'arena', ((-1.3, 1.2, 4.9), (0.0, 1.45, 0.0), 56), ((-1.2, 1.2, 4.6), (0.0, 1.45, 0.0), 56)),
 (10, None, 'arena', ((0.0, 1.25, 5.7), (0.0, 1.45, 0.0), 56), HERO, ),
 (10, 'hoped', 'arena', HERO, HERO0),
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
FOG = (22.0, 80.0)
SH = dict()
T_BALL = wt(8, 'nope'); T_FALL = wt(4, 0) + 0.15
SAND = (0.86, 0.66, 0.4); STONE = (0.8, 0.68, 0.5); DKST = (0.3, 0.2, 0.14); BRONZE = (0.8, 0.5, 0.18); STEEL = (0.72, 0.75, 0.8)
SKY = (0.45, 0.68, 0.92)
BGS = dict(arena=SKY, walk=SKY, ref=SKY, rent=(0.95, 0.72, 0.4), pay=SKY, broke=(0.5, 0.2, 0.25), thumb=SKY, spin=(0.2, 0.14, 0.34), film=(0.16, 0.18, 0.28))
def build(r): kit.build(r)
def arenabg(r, I, t):
    box(r, I, (0, -0.06, -2), (26, 0.1, 22), SAND, spec=0.05)
    for k in range(15):
        a = math.radians(-70 + 10*k); R0 = 7.0; c = np.array([R0*math.sin(a), 0, -R0*math.cos(a)]); ry = RY(-a)
        box(r, I, c + [0, 0.85, 0], (1.3, 1.8, 0.4), STONE, rot=ry); box(r, I, c + [0, 1.8, 0], (1.35, 0.16, 0.6), RED if k % 2 else (0.95, 0.85, 0.6), rot=ry)
        if k % 2: i_ = c*0.965; box(r, I, i_ + [0, 0.55, 0], (0.62, 1.1, 0.08), DKST, rot=ry); I.append(it(r, 'cyl', M(T(*(i_ + [0, 1.1, 0])), ry, RX(math.pi/2), T(0, -0.04, 0), S(0.31, 0.08, 0.31)), DKST))
        for q in range(4): d = c*(1 + 0.16*(q + 0.6)); box(r, I, d + [0, 1.45 + 0.62*q, 0], (1.75 + 0.2*q, 0.62, 1.2), mix(STONE, DKST, 0.12*q), rot=ry)
def crowd(out, t, hype=1.0):
    cols = [(0.9, 0.3, 0.25), (0.95, 0.9, 0.8), (0.3, 0.45, 0.8), (0.95, 0.75, 0.25), (0.4, 0.7, 0.4)]
    for q in range(4):
        for j in range(40):
            a = math.radians(-68 + 3.5*j + 1.7*(q % 2)); R_ = 7.0*(1 + 0.16*(q + 0.45)); z = RNG[200 + q*40 + j]
            y = 1.95 + 0.62*q + 0.2*hype*abs(math.sin(t*(7 + 3*z[0]) + 6*z[1])); x, zz = R_*math.sin(a), -R_*math.cos(a); c = cols[int(z[2]*5) % 5]
            out.append([x, y, zz, 0.2, *c]); out.append([x, y + 0.3, zz + 0.05, 0.13, 0.9, 0.68, 0.52])
def blade(r, I, h, d, L=0.75, col=STEEL):
    h = np.asarray(h, float); d = np.asarray(d, float); d = d/np.linalg.norm(d)
    cyl(r, I, h - 0.1*d, h + 0.08*d, 0.04, DKWOOD); sph(r, I, h + 0.1*d, (0.12, 0.05, 0.08), GOLD, spec=1.4); cyl(r, I, h + 0.1*d, h + (L - 0.15)*d, 0.05, col, spec=2.0, shin=60.0, emis=0.1); spike(r, I, h + (L - 0.15)*d, h + L*d, 0.05, col, spec=2.0)
def glad(r, I, P, t, kind=0, hands=None, sword=None, shield=False, **kw):
    cloth = [RED, (0.15, 0.35, 0.75), (0.2, 0.55, 0.3)][kind % 3]
    person(r, I, P, t, coat=SKIN, legs=SKIN, hair=None if kind % 3 != 2 else (0.25, 0.15, 0.08), hands=hands, wide=1.15, **kw)
    I.append(it(r, 'rb', M(P, T(0, 0.78, 0), S(0.3, 0.17, 0.22)), cloth)); I.append(it(r, 'box', M(P, T(0, 0.62, 0.17), S(0.24, 0.42, 0.05)), cloth)); I.append(it(r, 'rb', M(P, T(0, 0.95, 0), S(0.33, 0.07, 0.24)), GOLD, spec=1.6))
    I.append(it(r, 'sph', M(P, T(0.31, 1.42, 0), S(0.17, 0.14, 0.17)), BRONZE, spec=1.6)); I.append(it(r, 'box', M(P, T(0, 1.2, 0.2), RZ(0.8), S(0.07, 0.62, 0.04)), DKWOOD))
    for sx in (-1, 1): I.append(it(r, 'cyl', M(P, T(sx*0.115, 0.12, 0.02), S(0.115, 0.36, 0.12)), BRONZE, spec=1.5))
    if kind % 3 != 2:
        I.append(it(r, 'sph', M(P, T(0, 1.74, -0.03), S(0.215, 0.2, 0.22)), BRONZE if kind % 3 == 0 else STEEL, spec=1.8, shin=50.0)); I.append(it(r, 'cyl', M(P, T(0, 1.74, 0.02), S(0.29, 0.035, 0.29)), GOLD, spec=1.4))
        for q in range(5): a = -0.9 + 0.45*q; I.append(it(r, 'rb', M(P, T(0, 1.88 + 0.12*math.cos(a), -0.02 - 0.24*math.sin(a)), RX(-a), S(0.045, 0.14, 0.09)), cloth, emis=0.1))
        for sx in (-1, 1): I.append(it(r, 'box', M(P, T(sx*0.14, 1.58, 0.13), S(0.07, 0.2, 0.1)), GOLD, spec=1.2))
    if shield and hands is not None and hands[0] is not None:
        Q = M(T(*hands[0]), R((0, 1, 0), shield if not isinstance(shield, bool) else 0.0)); I.append(it(r, 'rb', M(Q, T(0, -0.1, 0.1), S(0.3, 0.48, 0.07)), cloth, spec=0.9)); I.append(it(r, 'sph', M(Q, T(0, -0.1, 0.17), S(0.11, 0.11, 0.08)), GOLD, spec=1.8)); [I.append(it(r, 'box', M(Q, T(0, y, 0.165), S(0.5, 0.04, 0.03)), GOLD)) for y in (0.2, -0.4)]
    if sword is not None: blade(r, I, hands[1], sword)
def toga(r, I, P, t, col=WHITE, trim=(0.55, 0.12, 0.5), wide=1.35, laurel=True, **kw):
    person(r, I, P, t, coat=col, skirt=True, hair=(0.35, 0.3, 0.28), wide=wide, **kw); P = M(P, RX(-0.25*kw.get('jaw', 0.0))); I.append(it(r, 'box', M(P, T(0, 1.15, 0.25), RZ(0.7), S(0.16, 0.85, 0.05)), trim))
    if laurel: [I.append(it(r, 'sph', M(P, T(0.19*math.sin(a), 1.74, 0.0 + 0.19*math.cos(a)), S(0.055, 0.04, 0.055)), GOLD, spec=1.4)) for a in np.linspace(0, 5.5, 8)]
def duel(r, I, t, gap=0.72, spd=9.0):
    s_ = math.sin(t*spd); c = np.array([0.0, 1.75 + 0.06*s_, 0.35])
    for q, sx in enumerate((-1, 1)):
        lg = 0.05*math.sin(t*spd + q); P = M(T(sx*(gap + lg), 0, 0), RY(-sx*1.0), RX(0.14)); h = np.array([sx*0.42, 1.5 + 0.1*s_*(1 if q else -1), 0.45]); sh = wp(P, (-0.3 if sx > 0 else -0.45, 1.15, 0.42)) if q == 0 else wp(P, (0.45, 1.1, 0.35))
        hands = [sh, h] if q == 0 else [sh, h]
        glad(r, I, P, t, q, hands=hands, shield=-sx*0.7, sword=(c - h) + np.array([0, 0.12, 0]), jaw=1.1)
def arena(r, I, t, s):
    arenabg(r, I, t); duel(r, I, t)
    I.append(it(r, 'sph', M(T(0, 1.95, 0.4), S(0.1 + 0.07*abs(math.sin(t*9)))), (1, 0.9, 0.4), emis=1.0))
def walk(r, I, t, s):
    arenabg(r, I, t); n9 = 0
    for k in range(10):
        row, j = divmod(k, 5); x = -1.5 + 0.75*j + (0.2 if row else 0); z = 0.75 - 1.15*row; bob = 0.07*abs(math.sin(t*8 + k))
        if k == 8: P = M(T(x, 0.12, z + 0.35), RX(-1.45)); glad(r, I, P, t, k, hands=[wp(P, (-0.6, 1.5, 0)), wp(P, (0.6, 1.5, 0))]); continue
        P = M(T(x, bob, z), RY(0.12*math.sin(t*5 + k))); glad(r, I, P, t, k, cheer=True, jaw=1.1)
        u = pop(t, wt(1, 0) + 0.09*n9); n9 += 1
        if u > 0.02: c = np.array([x, 2.5 + bob + 0.1*row, z]); cyl(r, I, c + np.array([-0.16, 0.02, 0])*u, c + np.array([-0.04, -0.13, 0])*u, 0.045, (0.1, 1.0, 0.25), emis=0.8); cyl(r, I, c + np.array([-0.04, -0.13, 0])*u, c + np.array([0.2, 0.17, 0])*u, 0.045, (0.1, 1.0, 0.25), emis=0.8)
def ref(r, I, t, s):
    arenabg(r, I, t); u = pop(t, wt(2, 'referee') - 0.1); push = 0.18*u
    for q, sx in enumerate((-1, 1)):
        P = M(T(sx*(0.95 + push), 0, 0.05), RY(-sx*0.9), RX(-0.2*u)); glad(r, I, P, t, q, hands=[wp(P, (-0.42, 1.2, 0.4)), wp(P, (0.45, 1.35 + 0.1*math.sin(t*9 + q), 0.35))], shield=-sx*0.5, sword=(-sx*0.3, 1, 0.2), jaw=1.2)
    P = M(T(0, 0, -0.15)); h = np.array([0.36, 1.62 + 0.05*math.sin(t*10), 0.25]); person(r, I, P, t, coat=WHITE, skirt=True, hair=(0.2, 0.13, 0.08), hands=[wp(P, (-0.6, 1.45, 0.3)), h], jaw=1.3); [I.append(it(r, 'box', M(P, T(sx*0.14, 1.02, 0.2), S(0.07, 0.72, 0.04)), RED)) for sx in (-1, 1)]
    a = 0.22 + 0.16*math.sin(t*10); d = np.array([-math.sin(a), math.cos(a), 0.1]); cyl(r, I, h - 1.3*d, h + 1.35*d, 0.055, (0.75, 0.45, 0.15), spec=0.6); sph(r, I, h + 1.38*d, 0.1, GOLD, spec=1.6)
def car(r, I, x, z, col):
    Q = M(T(x, 0, z), RY(0.35)); 
    for c, s_, k in (((0, 0.42, 0), (1.9, 0.38, 0.95), col), ((-0.1, 0.78, 0), (1.0, 0.4, 0.82), (0.55, 0.8, 0.95)), ((-0.1, 1.0, 0), (0.95, 0.06, 0.84), col)): I.append(it(r, 'box', M(Q, T(*c), S(*s_)), k, spec=1.4))
    for sx in (-0.6, 0.6):
        for sz in (-0.48, 0.42): I.append(it(r, 'cyl', M(Q, T(sx, 0.22, sz), RX(math.pi/2), S(0.23, 0.12, 0.23)), BLACK)); I.append(it(r, 'cyl', M(Q, T(sx, 0.22, sz + 0.07), RX(math.pi/2), S(0.12, 0.08, 0.12)), STEEL))
    for sz in (-0.3, 0.3): I.append(it(r, 'sph', M(Q, T(0.96, 0.46, sz), S(0.06, 0.09, 0.1)), (1, 0.95, 0.6), emis=1.0))
def tag(r, I, p, t, u=1.0):
    p = np.asarray(p, float); m = M(T(*p), RZ(0.12*math.sin(t*7 + p[0])), S(max(.02, u))); I.append(it(r, 'box', M(m, T(0, -0.16, 0), S(0.34, 0.24, 0.04)), (1, 0.9, 0.2), emis=0.35)); I.append(it(r, 'cyl', M(m, T(-0.07, -0.16, 0.02), RX(math.pi/2), S(0.06, 0.04, 0.06)), GOLD, spec=1.8)); I.append(it(r, 'box', M(m, T(0.06, -0.16, 0.03), S(0.1, 0.05, 0.02)), BLACK))
def rent(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 12), (0.42, 0.42, 0.45)); [box(r, I, (x, 0.01, 0.6), (0.06, 0.02, 3.2), (1, 0.95, 0.8), emis=0.2) for x in (-1.75, -0.6, 0.6, 1.75)]
    for q in range(9): c = np.array([-3 + 0.75*q, 3.0 - 0.12*math.sin(q*0.4*math.pi + t*2), -2.2]); spike(r, I, c, c + np.array([0, -0.4, 0]), 0.2, [RED, (1, 0.85, 0.2), (0.2, 0.5, 0.9)][q % 3], emis=0.25)
    cyl(r, I, (-3.2, 3.05, -2.2), (3.2, 3.05, -2.2), 0.02, WHITE); [cyl(r, I, (x, 0, -2.2), (x, 3.1, -2.2), 0.06, WHITE) for x in (-2.6, 2.6)]
    isc = t > wt(3, 'like') - 0.15
    for q, x in enumerate((-1.15, 0.0)):
        box(r, I, (x, 0.12, -0.1), (0.85, 0.24, 0.8), (0.9, 0.2, 0.15)); P = M(T(x, 0.24, -0.1), RY(0.15 + 0.25*math.sin(t*2.5 + q))); glad(r, I, P, t, q, hands=[wp(P, (-0.4, 1.0, 0.25)), wp(P, (0.5, 1.75, 0.1))], sword=(0.1, 1, 0)); tag(r, I, wp(P, (0.0, 1.32, 0.36)), t)
    if isc: u = pop(t, wt(3, 'like') - 0.15, 0.35); car(r, I, 1.35 + 2.0*(1 - u), -0.5, (0.15, 0.45, 0.9)); tag(r, I, (1.2, 1.5, 0.1), t, u)
    else: box(r, I, (1.2, 0.12, -0.1), (0.85, 0.24, 0.8), (0.9, 0.2, 0.15)); P = M(T(1.2, 0.24, -0.1), RY(-0.2)); glad(r, I, P, t, 2, cheer=True, jaw=0.8); tag(r, I, wp(P, (0.0, 1.32, 0.36)), t)
def pile(r, I, x, z, n):
    for k in range(int(n)): a = RNG[600 + k]; h = 0.05 + 0.5*(1 - min(1, math.hypot(a[0] - .5, a[1] - .5)*2))*min(1, n/60); I.append(it(r, 'cyl', M(T(x + (a[0] - .5)*1.1, h*a[3] + .02, z + (a[1] - .5)*0.9), RX(a[2]*1.2), RZ(a[4]), S(0.1, 0.03, 0.1)), GOLD, spec=2.0, emis=0.15))
def pay(r, I, t, s):
    arenabg(r, I, t); u = ease((t - T_FALL)/0.45); P = M(T(-0.95, 0.12*u, -0.25 + 0.3*u), RY(0.2), RX(-1.45*u)); glad(r, I, P, t, 0, hands=[wp(P, (-0.6, 1.0 + 0.6*u, 0.1)), wp(P, (0.6, 1.0 + 0.6*u, 0.1))])
    v = cl((t - wt(4, 'paid') + 0.2)/0.9); pile(r, I, 0.0, 0.75, 8 + 60*v); P = M(T(0.75, 0, -0.1), RY(-0.35)); h = wp(P, (-0.42, 1.3, 0.45)); toga(r, I, P, t, hands=[h, wp(P, (0.4, 1.85, 0.15))], jaw=1.5); sph(r, I, h + np.array([-0.05, -0.02, 0.05]), (0.2, 0.2, 0.18), WOOD); cyl(r, I, h + np.array([-0.1, 0.1, 0.05]), h + np.array([-0.18, 0.2, 0.06]), 0.09, WOOD)
    if v > 0: [I.append(it(r, 'cyl', M(T(*(h*(1 - w) + np.array([0.0, 0.2, 0.8])*w + np.array([0, 0.5*w*(1 - w), 0]))), RX(t*9 + k), RZ(k), S(0.09, 0.03, 0.09)), GOLD, spec=2.0, emis=0.3)) for k in range(14) for w in [(t*1.9 + k/14) % 1]]
def broke(r, I, t, s):
    room(r, I, (0.62, 0.25, 0.3), (0.35, 0.2, 0.2)); [I.append(it(r, 'cone', M(T(0, 1.6, -2.85), RZ(q*math.pi/6 + t*0.5), S(0.45, 6, 0.02)), (0.8, 0.36, 0.34), emis=0.2)) for q in range(12)]
    P = M(T(-0.4, 0, 0.0), RY(0.1 + 0.05*math.sin(t*12))); toga(r, I, P, t, hands=[wp(P, (-0.62, 1.0, 0.25)), wp(P, (0.62, 1.0, 0.25))], jaw=1.6); [I.append(it(r, 'cone', M(T(*wp(P, (sx*0.6, 0.98, 0.28))), RX(math.pi), T(0, 0.0, 0), S(0.12, 0.3, 0.06)), CREAM)) for sx in (-1, 1)]
    for sx in (-1, 1): u = (t*1.7 + (sx > 0)*0.5) % 1; sph(r, I, wp(P, (sx*0.1, 1.62 - 0.5*u, 0.25)), 0.04, (0.5, 0.8, 1), emis=0.7)
    P = M(T(0.95, 0, 0.1), RY(-0.5)); h = wp(P, (0.0, 1.05, 0.5)); person(r, I, P, t, coat=(0.5, 0.15, 0.45), skirt=True, hair=BLACK, beard=BLACK, wide=1.3, hands=[h + np.array([-0.2, 0, 0]), h + np.array([0.2, 0, 0])], jaw=0.9 + 0.5*math.sin(t*11)); sph(r, I, h + np.array([0, 0.05, 0.1]), (0.34, 0.32, 0.26), WOOD); [I.append(it(r, 'cyl', M(T(*(h + np.array([0.2*math.cos(k*1.3)*(k % 3)/2, 0.35 + 0.02*k, 0.1 + 0.1*math.sin(k)]))), RX(k), S(0.09, 0.03, 0.09)), GOLD, spec=2, emis=0.2)) for k in range(9)]
    Q = M(T(-0.4, 0.1, 1.0), RZ(1.5), S(0.55)); glad(r, I, Q, t, 1) if s == 99 else None
def hand(r, I, m, up, col=SKIN):      # giant fist, thumb direction = angle `up` (0 = up, pi = down)
    m = M(m, RZ(up)); I.append(it(r, 'rb', M(m, S(0.62, 0.5, 0.4)), col, spec=0.3))
    for k in range(4): I.append(it(r, 'rb', M(m, T(0.1, 0.33 - 0.22*k, 0.34), S(0.46, 0.125, 0.2)), mix(col, (1, 0.8, 0.7), 0.25*(k % 2)), spec=0.3))
    I.append(it(r, 'rb', M(m, T(-0.28, 0.72, 0.12), RZ(0.12), S(0.2, 0.5, 0.2)), col, spec=0.3)); I.append(it(r, 'rb', M(m, T(-0.33, 1.02, 0.28), RZ(0.12), S(0.12, 0.15, 0.06)), (1, 0.88, 0.82)))
    I.append(it(r, 'rb', M(m, T(0.85, 0.0, -0.02), S(0.35, 0.42, 0.34)), col)); I.append(it(r, 'rb', M(m, T(1.2, 0.0, -0.02), S(0.18, 0.52, 0.42)), GOLD, spec=1.8))
def thumb(r, I, t, s):
    arenabg(r, I, t); d = wt(6, 'thumbs'); u = eob((t - d + 0.15)/0.3) if t < st(8) else 1; j = 0.05*math.sin(t*11); hand(r, I, M(T(0.1, 2.55 + j + 1.6*(1 - u), -0.4), RZ(j)), math.pi*min(1.05, max(0, u)))
    for q, x in enumerate((-0.8, 0.75)): P = M(T(x, 0, 0.55), RY(-x*0.7)); hk = [wp(P, (-0.25, 1.85, 0.15)), wp(P, (0.25, 1.85, 0.15))]; glad(r, I, M(P, T(0.02*math.sin(t*40), 0, 0)), t, 1 + q, hands=hk, jaw=1.5, lean=-0.12)
def spin(r, I, t, s):
    room(r, I, (0.34, 0.22, 0.55), (0.22, 0.16, 0.3)); [I.append(it(r, 'cone', M(T(0, 1.9, -2.85), RZ(q*math.pi/6 + t*0.7), S(0.5, 6, 0.02)), (0.46, 0.3, 0.7), emis=0.2)) for q in range(12)]
    u = t - T_BALL; a = math.pi if u < 0 else math.pi + 5.2*u + 0.5*math.sin(u*7); hand(r, I, T(-0.1, 1.95 + 0.06*math.sin(t*6), -0.3), a)
    for q, x in enumerate((-1.15, 1.2)):
        c = np.array([x, 2.75 + 0.08*math.sin(t*7 + q), 0.1])
        pts = [c + np.array([0.2*math.cos(b), 0.2*math.sin(b), 0]) for b in np.linspace(2.9, -1.2, 8)] + [c + np.array([0.0, -0.3, 0])]; [cyl(r, I, p0, p1, 0.055, (1, 0.85, 0.2), emis=0.6) for p0, p1 in zip(pts, pts[1:])]; sph(r, I, c + np.array([0, -0.47, 0]), 0.07, (1, 0.85, 0.2), emis=0.6)
    for q, x in enumerate((-0.75, 0.8)): P = M(T(x, 0, 0.6), RY(-x*0.4)); person(r, I, P, t, coat=[(0.3, 0.45, 0.7), (0.55, 0.4, 0.25)][q], hair=[WHITE, (0.3, 0.2, 0.12)][q], goggles=True, hands=[wp(P, (-0.55, 1.45 + 0.08*math.sin(t*9), 0.25)), wp(P, (0.55, 1.45 + 0.08*math.sin(t*8), 0.25))], jaw=0.7)
def film(r, I, t, s):
    room(r, I, (0.3, 0.32, 0.45), (0.25, 0.2, 0.18)); m = M(T(-0.55, 1.95, -1.0), RY(0.15)); I.append(it(r, 'box', M(m, S(2.0, 1.45, 0.1)), GOLD, spec=1.4)); I.append(it(r, 'box', M(m, T(0, 0, 0.05), S(1.75, 1.2, 0.08)), (0.75, 0.55, 0.35), emis=0.2)); hand(r, I, M(m, T(0.0, 0.12, 0.16), S(0.42, 0.42, 0.12)), math.pi)
    c = np.array([0.85, 1.45, 0.2]); Q = M(T(*c), RY(-0.6 - 1.2), S(1.0)); I.append(it(r, 'box', M(Q, S(0.36, 0.42, 0.7)), BLACK, spec=1.2)); I.append(it(r, 'cyl', M(Q, T(0, 0, 0.35), RX(math.pi/2), S(0.16, 0.3, 0.16)), GREY, spec=1.6)); [I.append(it(r, 'cyl', M(Q, T(-0.06, 0.42, z), RZ(math.pi/2), RY(t*6), S(0.27, 0.12, 0.27)), (0.25, 0.25, 0.3), spec=1.2)) for z in (-0.28, 0.28)]
    [cyl(r, I, c + np.array([0, -0.2, 0]), (c[0] + x, 0, c[2] + z), 0.035, DKWOOD) for x, z in ((-0.4, 0.3), (0.4, 0.3), (0, -0.5))]
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('arena', 'walk', 'ref', 'pay', 'thumb'):
        crowd(out, t, 1.6 if s_ in ('arena', 'walk') else 1.0)
        for j in range(45): a = RNG[3000 + j]; u = (t*0.5 + a[0]) % 1; out.append([(a[1] - .5)*4.5, 0.05 + 0.7*u, -0.6 + 1.8*a[2], 0.035*(1 - u) + .004, 0.95, 0.8, 0.55])
    if s_ == 'arena':
        for j in range(70): a = RNG[3200 + j]; u = (t*(1.8 + a[4]) + a[0]) % 1; th = a[1]*6.283; q = 1.1*u*(0.4 + a[2]); out.append([q*math.cos(th), 1.95 + q*math.sin(th) - 0.9*u*u, 0.45 + 0.5*a[3]*u, 0.032*(1 - u) + .003, 1.0, 0.8, 0.25])
    if s_ in ('rent', 'broke', 'spin', 'film'): dust(out, t, 3300, 45)
    burst(out, t, T_BALL, (0, 2.0, 0.4), 3600, col=(0.8, 0.5, 1.0)); burst(out, t, T_FALL + 0.42, (-0.95, 0.2, 0.6), 3500, 80, (0.95, 0.8, 0.55), 0.5)
    burst(out, t, wt(2, 'referee'), (0, 1.6, 0.4), 3800, 70, (1, 0.95, 0.6), 0.4)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(stick=np.array([0.05, 2.75, 0.3]), tag=np.array([0.0, 1.4, 0.2]), thumb=np.array([0.3, 1.8, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(1, 0), 0.9), (wt(1, 'alive'), 0.9), (wt(2, 'referee'), 1.0), (wt(2, 'big'), 0.9), (wt(3, 'rented'), 0.9), (wt(3, 'like'), 1.0), (T_FALL + 0.4, 1.0), (wt(4, 'full'), 1.0), (wt(5, 0), 0.9), (wt(5, 'buy'), 1.0), (wt(6, 'thumbs'), 1.0), (wt(6, 'meant'), 0.8), (wt(7, 0), 1.0), (T_BALL, 1.0), (wt(8, 'nobody'), 0.8), (wt(8, 'hollywood'), 0.9), (wt(8, 'painting'), 0.9)]
GLITCH = [wt(1, 'alive'), wt(3, 'like'), wt(6, 'thumbs'), T_BALL, wt(8, 'hollywood')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
