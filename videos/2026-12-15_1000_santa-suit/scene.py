"""Santa's suit (fact-or-fake, brand TLTY 2i). Sets: camp (1863 snow camp), studio (soda ad shoot), artist (easel)."""
from kit import *
CAMP_HERO = ((0.35, 1.5, 3.3), (0.0, 1.52, 0.6), 50)
SPEC = [
 (0, None, 'camp', ((0.25, 1.4, 2.7), (0.0, 1.55, 0.6), 48), CAMP_HERO),
 (1, None, 'camp', ((-1.0, 1.0, 3.2), (0.0, 1.35, 0.6), 50), ((-0.8, 1.0, 2.9), (0.0, 1.35, 0.6), 48)),
 (1, 'war', 'camp', ((1.6, 2.2, 5.0), (0.0, 1.2, 0.0), 54), ((1.3, 2.1, 4.6), (0.0, 1.2, 0.0), 52)),
 (2, None, 'studio', ((0.0, 1.7, 5.4), (0.0, 1.35, 0.0), 54), ((0.0, 1.7, 4.9), (0.0, 1.35, 0.0), 52)),
 (2, 'dressed', 'studio', ((-1.7, 1.5, 2.9), (-0.8, 1.35, 0.0), 48), ((-1.6, 1.5, 2.6), (-0.8, 1.35, 0.0), 46)),
 (3, None, 'studio', ((1.9, 0.8, 4.3), (0.2, 1.5, 0.0), 54), ((1.7, 0.8, 4.0), (0.2, 1.5, 0.0), 52)),
 (4, None, 'studio', ((2.5, 2.3, 3.9), (0.2, 1.2, 0.0), 54), ((2.2, 2.2, 3.6), (0.2, 1.2, 0.0), 52)),
 (4, 'soda', 'studio', ((0.0, 1.0, 4.9), (0.05, 1.5, 0.0), 54), ((0.0, 1.0, 4.6), (0.05, 1.5, 0.0), 54)),
 (5, None, 'studio', ((-0.3, 1.8, 3.4), (-0.6, 1.55, 0.0), 48), ((-0.35, 1.75, 3.0), (-0.6, 1.5, 0.0), 46)),
 (5, 'those', 'studio', ((0.6, 1.2, 4.6), (0.1, 1.4, 0.0), 54), ((0.5, 1.2, 4.2), (0.1, 1.4, 0.0), 52)),
 (6, None, 'studio', ((-1.1, 1.75, 2.5), (-0.8, 1.5, 0.0), 46), ((-1.0, 1.75, 2.2), (-0.8, 1.5, 0.0), 44)),
 (7, None, 'camp', ((0.0, 7.5, 13.0), (0.0, 1.0, -1.0), 54), ((0.0, 3.2, 8.0), (0.0, 1.0, -0.5), 54)),
 (8, None, 'artist', ((1.7, 1.9, 3.4), (0.1, 1.45, 0.0), 52), ((1.4, 1.8, 3.0), (0.1, 1.45, 0.0), 50)),
 (8, 'visiting', 'camp', ((-2.4, 1.5, 4.0), (-0.9, 1.0, 0.6), 52), ((-2.1, 1.4, 3.6), (-0.9, 1.0, 0.6), 50)),
 (8, 'homesick', 'camp', ((-0.6, 1.3, 3.4), (-1.5, 0.95, 0.9), 46), ((-0.7, 1.25, 3.1), (-1.5, 0.95, 0.9), 44)),
 (9, None, 'camp', ((1.8, 1.8, 4.4), (0.0, 1.15, 0.6), 52), ((1.5, 1.7, 4.0), (0.0, 1.15, 0.6), 50)),
 (9, 'christmas', 'camp', ((-0.5, 1.5, 3.3), (0.05, 1.35, 0.7), 46), ((-0.4, 1.5, 3.0), (0.05, 1.35, 0.7), 44)),
 (10, None, 'camp', ((0.05, 1.68, 2.2), (0.0, 1.6, 0.6), 42), ((0.05, 1.68, 1.95), (0.0, 1.6, 0.6), 38)),
 (11, None, 'camp', ((0.0, 1.3, 3.5), (0.0, 1.25, 0.6), 48), ((0.0, 1.3, 3.2), (0.0, 1.25, 0.6), 48)),
 (11, 'stars', 'camp', ((0.6, 1.0, 3.2), (0.0, 1.35, 0.6), 48), ((0.5, 1.0, 2.9), (0.0, 1.35, 0.6), 48)),
 (12, None, 'camp', ((1.5, 1.4, 2.8), (0.65, 1.35, 0.9), 48), ((1.35, 1.35, 2.5), (0.65, 1.35, 0.9), 46)),
 (12, 'puppet', 'camp', ((1.05, 1.15, 2.5), (0.72, 1.08, 1.0), 46), ((1.0, 1.1, 2.3), (0.72, 1.08, 1.0), 44)),
 (13, None, 'artist', ((0.2, 1.75, 3.4), (0.3, 1.5, 0.0), 50), ((0.3, 1.7, 3.0), (0.3, 1.5, 0.0), 48)),
 (13, 'make', 'artist', ((0.9, 1.6, 2.0), (0.5, 1.55, -0.2), 46), ((0.85, 1.6, 1.8), (0.5, 1.55, -0.2), 44)),
 (14, None, 'camp', ((0.0, 1.9, 4.6), (0.0, 1.3, 0.4), 54), ((0.0, 1.8, 4.2), (0.0, 1.3, 0.4), 52)),
 (14, 'chad', 'camp', ((1.8, 1.8, 4.2), (0.0, 1.3, 0.4), 54), ((1.6, 1.7, 3.9), (0.0, 1.3, 0.4), 52)),
 (14, 'soyjak', 'camp', ((-1.8, 1.8, 4.2), (0.0, 1.3, 0.4), 54), ((-1.6, 1.7, 3.9), (0.0, 1.3, 0.4), 52)),
 (15, None, 'camp', ((-0.5, 1.5, 3.4), (0.0, 1.35, 0.6), 50), ((-0.3, 1.5, 3.2), (0.0, 1.35, 0.6), 50)),
 (15, 'hoped', 'camp', CAMP_HERO, ((0.25, 1.4, 2.7), (0.0, 1.55, 0.6), 48)),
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
T_BALL = wt(11, 'nope'); T_STARS = wt(11, 'stars'); T_RED = wt(13, 'red'); T_PUP = wt(12, 'puppet')
BGS = dict(camp=(0.16, 0.2, 0.36), studio=(0.2, 0.05, 0.06), artist=(0.24, 0.17, 0.12))
def BG_FOR(t): return BGS[SETOF[shot_of(t)[1]]]
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (14.0, 60.0)

def camp(r, I, t, s):
    box(r, I, (0, -0.1, -8), (60, 0.2, 60), (0.86, 0.9, 0.97), spec=0.2)
    for j, (x, z, q) in enumerate([(-3.4, -2.6, 0.2), (3.3, -2.8, -0.2), (-6.2, -6, 0), (0.4, -6.5, 0.1), (6.5, -6.5, 0), (-2.6, -10, 0), (3.5, -11, 0)]):
        I.append(it(r, 'cone', M(T(x, 2.5, z), RY(q), S(1.7, -2.6, 1.7)), CREAM)); sph(r, I, (x, 2.5, z), 0.1, DKWOOD)
        spike(r, I, (x, 0, z + 1.4), (x, 1.4, z + 0.85), 0.45, (0.2, 0.15, 0.12))
    for x, z in [(-9, -9), (-5, -13), (8.5, -11), (1.5, -15), (10, -5), (-10, -4)]:
        for q in range(3): I.append(it(r, 'cone', M(T(x, 2.4 + q*1.1, z), S(1.5 - 0.38*q, -1.7, 1.5 - 0.38*q)), (0.12, 0.32, 0.22)))
    fx, fz = -1.45, 1.5     # fire
    for q in range(3): cyl(r, I, (fx + 0.35*math.cos(q*2.1), 0.05, fz + 0.35*math.sin(q*2.1)), (fx - 0.1*math.cos(q*2.1), 0.28, fz - 0.1*math.sin(q*2.1)), 0.07, DKWOOD)
    for q in range(4):
        h = 0.45 + 0.2*math.sin(t*13 + q*2); spike(r, I, (fx + 0.12*math.cos(q*1.6), 0.1, fz + 0.12*math.sin(q*1.6)), (fx + 0.08*math.sin(t*9 + q), 0.15 + h, fz), 0.13, (1.0, 0.5 + 0.12*q, 0.08), emis=0.95)
    blue = (0.13, 0.2, 0.42)
    wow = s in (10, 11)
    for q, (x, z, a) in enumerate([(-2.15, 0.7, 0.7), (-1.1, -0.1, 0.25), (1.75, -0.1, -0.5), (2.4, 0.9, -0.9)]):
        shiver = 0.03*math.sin(t*38 + q*2) if s == 8 else 0.0
        hop = 0.12*abs(math.sin(t*7 + q)) if s in (0, 1, 9, 14, 15) else 0
        person(r, I, M(T(x + shiver, hop - (0.25 if s == 8 else 0), z), RY(a)), t, coat=blue, legs=(0.4, 0.5, 0.66), hat='cap', hatcol=(0.1, 0.15, 0.32), seed=q,
               jaw=1.0 if wow else 0.0, lean=-0.25 if s == 8 else (0.2*ss(wt(10, 'right'), wt(10, 'right') + .15, t) if wow else 0), cheer=s in (0, 1, 14, 15), hands=None)
    flag = 1.0 if s in (0, 1, 12, 14, 15) or (s == 11 and t > T_STARS - 0.05) else 0.0
    spin = 0.0
    if s == 11: spin = 2*math.pi*ease((t - (T_STARS - 0.45))/0.6)
    Pm = M(T(0, 0.06*abs(math.sin(t*6)), 0.6), RY(spin + 0.06*math.sin(t*3)))
    rh = wp(Pm, (0.72, 1.5, 0.35)); lh = wp(Pm, (-0.6, 1.85 + 0.1*math.sin(t*9), 0.25))
    gift = s in (8, 9, 10)
    if gift: lh = wp(Pm, (-0.5, 1.15, 0.5)); rh = wp(Pm, (0.5, 1.2, 0.5))
    santa(r, I, Pm, t, flag=flag, red=0.0 if s in (7, 8, 9, 10, 11) and flag < .5 else 1.0, hands=[lh, rh], jaw=0.8 if s in (0, 1, 14, 15) else 0)
    if gift:
        for hd, c in ((lh, GREEN), (rh, (0.75, 0.2, 0.2))): box(r, I, hd + np.array([0, 0.12, 0.08]), (0.3, 0.26, 0.3), c); box(r, I, hd + np.array([0, 0.12, 0.08]), (0.07, 0.28, 0.32), GOLD)
    else:  # puppet on strings
        j = math.sin(t*11); top = rh; p = top + np.array([0.06*math.sin(t*5), -0.62, 0.12])
        box(r, I, top, (0.34, 0.04, 0.06), DKWOOD)
        for sx in (-1, 1): cyl(r, I, top + np.array([sx*0.14, 0, 0]), p + np.array([sx*0.14, 0.1 + 0.06*j*sx, 0]), 0.008, WHITE)
        I.append(it(r, 'rb', M(T(*p), S(0.1, 0.14, 0.07)), (0.35, 0.35, 0.38))); sph(r, I, p + np.array([0, 0.22, 0]), 0.085, (0.8, 0.6, 0.4))
        I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.28, 0]))), S(0.1, 0.02, 0.1)), BLACK)); I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.28, 0]))), S(0.06, 0.13, 0.06)), BLACK))
        for ex in (-0.03, 0.03): sph(r, I, p + np.array([ex, 0.23, 0.08]), 0.016, BLACK)
        for sx in (-1, 1):
            cyl(r, I, p + np.array([sx*0.09, 0.08, 0]), p + np.array([sx*0.17, 0.1 + 0.07*j*sx, 0.03]), 0.028, (0.35, 0.35, 0.38))
            cyl(r, I, p + np.array([sx*0.05, -0.1, 0]), p + np.array([sx*(0.07 + 0.05*j), -0.32, 0.04]), 0.032, (0.25, 0.22, 0.2))
    # sleigh
    box(r, I, (0.2, 0.45, -1.5), (1.8, 0.5, 0.9), (0.6, 0.12, 0.1)); box(r, I, (1.0, 0.9, -1.5), (0.15, 0.7, 0.9), (0.6, 0.12, 0.1))
    for z in (-1.9, -1.1): cyl(r, I, (-0.9, 0.08, z), (1.2, 0.08, z), 0.05, GOLD)
    for q in range(3): box(r, I, (-0.3 + 0.45*q, 0.9, -1.5), (0.38, 0.36, 0.38), [GREEN, (0.2, 0.35, 0.7), GOLD][q])

def soda(r, I, p, s, col=(0.28, 0.1, 0.04)):
    m = M(T(*p), S(s)); I.append(it(r, 'cyl', M(m, S(0.3, 1.1, 0.3)), col, spec=1.6, shin=90)); I.append(it(r, 'cyl', M(m, T(0, 0.35, 0), S(0.31, 0.4, 0.31)), RED))
    I.append(it(r, 'sph', M(m, T(0, 1.1, 0), S(0.3, 0.3, 0.3)), col, spec=1.6)); I.append(it(r, 'cyl', M(m, T(0, 1.3, 0), S(0.11, 0.5, 0.11)), col, spec=1.6)); I.append(it(r, 'cyl', M(m, T(0, 1.78, 0), S(0.13, 0.1, 0.13)), GOLD, spec=1.4))
def studio(r, I, t, s):
    room(r, I, (0.62, 0.13, 0.12), (0.5, 0.2, 0.16), mat=0)
    for q in range(12):
        a = q*math.pi/6 + t*0.35; box(r, I, (1.6*math.cos(a), 1.8 + 1.6*math.sin(a), -2.9), (0.4, 2.2, 0.03), (0.95, 0.68, 0.25), rot=RZ(a + math.pi/2))
    fake = s in (5, 6)
    bounce = 0.1*abs(math.sin(t*7))
    if s == 4: # santa pops out of a giant bottle crate like merch
        box(r, I, (-0.9, 0.35, 0), (1.5, 0.7, 1.2), WOOD)
    dy = 0.45*abs(math.sin(t*6)) if s == 4 else 0
    Pm = M(T(-0.8, dy + (0.25 if s == 4 else 0), 0), RY(0.2))
    santa(r, I, Pm, t, hands=[None, wp(Pm, (0.6, 1.55, 0.5))], jaw=1.0 if fake or s == 3 else 0.4)
    soda(r, I, wp(Pm, (0.6, 1.35, 0.5)), 0.3)
    fall = ease((t - wt(5, 'fake'))/0.45) if fake else 0.0
    m = M(T(1.0, 0, -0.3), RZ(-1.25*fall), RY(0.1*math.sin(t*4)), S(1.3)); J = []
    soda(r, J, (0, 0, 0), 1.0)
    for x in J: x['model'] = m @ x['model']
    I.extend(J)
    for x in (-2.6, 2.7):  # studio lamps
        cyl(r, I, (x, 0, -1.2), (x, 2.4, -1.2), 0.05, BLACK); box(r, I, (x, 2.6, -1.1), (0.7, 0.7, 0.3), BLACK); box(r, I, (x, 2.6, -0.94), (0.6, 0.6, 0.05), (1, 0.95, 0.8), emis=1.0)
    if s in (2, 4):
        for q in range(7): soda(r, I, (-2.4 + 0.75*q, 0, 1.0 - (0.2 if q % 2 else 0)), 0.32) if q not in (2, 3) else None
def artist(r, I, t, s):
    room(r, I, (0.4, 0.3, 0.22), WOOD)
    box(r, I, (-1.9, 2.5, -2.95), (1.3, 1.6, 0.06), (0.3, 0.4, 0.65), emis=0.5); box(r, I, (-1.9, 2.5, -2.9), (0.07, 1.6, 0.06), DKWOOD); box(r, I, (-1.9, 2.5, -2.9), (1.3, 0.07, 0.06), DKWOOD)
    # easel + canvas with a chunky Santa drawing that fills in
    for x in (-0.15, 1.25): cyl(r, I, (x, 0, -0.4), (0.55, 2.7, -0.62), 0.045, DKWOOD)
    box(r, I, (0.55, 1.5, -0.35), (1.35, 1.75, 0.07), (0.95, 0.92, 0.84)); box(r, I, (0.55, 0.6, -0.28), (1.4, 0.08, 0.18), DKWOOD)
    red = ss(wt(13, 'helped'), T_RED + 0.15, t) if s == 13 else 0.0
    grow = ss(st(8), st(8) + 1.0, t) if s == 8 else 1.0
    coat = mix((0.55, 0.45, 0.35), RED, red); z = -0.3
    def flat(x, y, w, h, col, dz=0.0, kk='sph'): I.append(it(r, kk, M(T(0.55 + x, 1.45 + y, z + dz), S(w*grow + .001, h*grow + .001, 0.03)), col))
    flat(0, -0.3, 0.42, 0.42, coat); flat(0, -0.3, 0.44*2, 0.07, BLACK, 0.03, 'box'); flat(0, 0.22, 0.2, 0.22, SKIN, 0.01); flat(0, 0.1, 0.22, 0.2, WHITE, 0.03)
    flat(0.02, 0.45, 0.2, 0.16, coat, 0.02); flat(0, 0.36, 0.24, 0.05, WHITE, 0.05); flat(0.22, 0.5, 0.06, 0.06, WHITE, 0.04)
    for ex in (-0.07, 0.07): flat(ex, 0.25, 0.025, 0.03, BLACK, 0.05)
    br = np.array([0.35 + 0.25*math.sin(t*8), 1.45 + 0.25*math.sin(t*5.3), 0.0])
    Pm = M(T(-0.55, 0, 0.35), RY(0.9)); hd = br + np.array([-0.2, -0.05, 0.12])
    person(r, I, Pm, t, coat=(0.22, 0.3, 0.25), hair=(0.15, 0.1, 0.08), beard=(0.15, 0.1, 0.08), hands=[None, hd])
    cyl(r, I, hd, br, 0.018, WOOD); sph(r, I, br, 0.045, coat)
    can(r, I, T(1.5, 0, 0.5), 0.7, col=RED, drip=1.0, band=(0.8, 0.8, 0.8))
    for q in range(5): I.append(it(r, 'box', M(T(-1.5 + 0.5*q, 0.02 + 0.01*q, 1.2 + 0.2*(q % 2)), RY(q*0.7), S(0.4, 0.01, 0.55)), (0.93, 0.9, 0.82)))
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []
    dict(camp=camp, studio=studio, artist=artist)[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []
    if SETOF[n] == 'camp':
        for j in range(420):
            a = RNG[j]; y = (a[1]*8 - t*(0.8 + a[3]*0.8)) % 8
            out.append([(a[0] - 0.5)*16 + 0.3*math.sin(t + j), y, 3.5 - a[2]*16, 0.02 + 0.02*a[4], 0.95, 0.97, 1.0])
        for j in range(24):
            a = RNG[900 + j]; u = (t*0.9 + a[0]) % 1; out.append([-1.45 + (a[1] - .5)*.5*u, 0.3 + 1.6*u, 1.5, 0.025*(1 - u), 1.0, 0.6, 0.15])
        if s == 11 and t > T_STARS - 0.05:
            u = t - T_STARS + 0.05
            for j in range(90):
                a = RNG[1200 + j]; th = a[0]*6.283; v = 1.5 + 2.5*a[1]; c = [RED, WHITE, (0.25, 0.4, 0.95)][j % 3]
                out.append([v*u*math.cos(th), 1.2 + v*u*math.sin(th) - 2*u*u, 0.8 + a[2]*u, 0.05*max(0.1, 1 - u), *c])
    if SETOF[n] == 'studio':
        for j in range(70):   # fizz bubbles
            a = RNG[300 + j]; u = (t*0.6 + a[0]) % 1; out.append([1.0 + (a[1] - .5)*1.4, 0.2 + 3.4*u, -0.6 + a[2]*1.0, 0.02 + 0.03*a[3], 0.95, 0.75, 0.5])
    if SETOF[n] == 'artist' and s == 13 and t > T_RED - .1:
        u = t - T_RED + .1
        for j in range(70):
            a = RNG[1500 + j]; th = a[0]*6.283; v = 0.8 + 2*a[1]; out.append([0.55 + v*u*math.cos(th), 1.5 + v*u*math.sin(th) - 2.5*u*u, -0.1 + a[2]*u, 0.04, *RED])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def arrows(t): return []
def anchors(t): return dict(puppet=np.array([0.74, 1.1, 1.1]), suit=np.array([0.0, 1.2, 0.95]), canvas=np.array([0.55, 1.5, -0.3]), bottle=np.array([1.0, 1.3, 0.1]))
IMPACTS = sorted([(0.05, 1.0), (wt(1, 'war'), 1.0), (wt(2, 'soda'), 0.8), (wt(2, 'dressed'), 0.6), (wt(3, 'fact'), 0.7), (wt(3, 'fake'), 0.8), (wt(4, 'soda'), 0.7),
   (wt(5, 'fake'), 1.0), (wt(5, '1931'), 0.8), (wt(6, '1902'), 0.9), (wt(7, 'american'), 0.8), (wt(8, 'homesick'), 0.6), (wt(10, 'right'), 1.0), (wt(11, 'nope'), 1.0),
   (T_STARS, 1.0), (T_PUP, 0.8), (T_RED, 1.0)])
GLITCH = [wt(2, 'internet'), wt(5, 'fake'), wt(7, 'go'), wt(13, 'later')]
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
