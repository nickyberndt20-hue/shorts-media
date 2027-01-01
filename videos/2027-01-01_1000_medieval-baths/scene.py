"""Movies lied to you about medieval baths: medieval towns had many public bathhouses (Paris: over 32 by the 13th century), criers called
"the baths are hot!", most people bathed about weekly. The big decline came later, in the 1500s, when syphilis ("the new plague", Erasmus 1526)
scared people away and bathhouses closed.
Sets: bath (bathhouse interior: wooden tubs with bathers, steam, oven glow, bath keeper), street (timber houses, bathhouse sign, town crier
with a horn; in s06 the bathhouse door is boarded up).
Hidden loop detail: in the first shot a wooden plank already leans next to the bathhouse keeper -- the same plank boards up the door later."""
import kit
from kit import *
K0 = ((0.2, 2.3, 5.2), (0.0, 0.7, -0.6), 56)
K1 = ((0.2, 2.1, 4.6), (0.0, 0.7, -0.6), 54)
SPEC = [
 (0, None, 'bath', K0, K1),
 (0, 'medieval', 'bath', ((1.2, 1.3, 1.6), (0.0, 0.7, -0.3), 50), ((1.05, 1.25, 1.4), (0.0, 0.7, -0.3), 46)),
 (1, None, 'bath', ((-3.2, 2.9, 4.6), (0.0, 0.6, -1.0), 58), ((-2.8, 2.7, 4.1), (0.0, 0.6, -1.0), 56)),
 (1, 'bathhouses', 'bath', ((2.8, 1.5, 2.6), (0.4, 0.8, -0.6), 52), ((2.5, 1.45, 2.3), (0.4, 0.8, -0.6), 48)),
 (2, None, 'street', ((-1.2, 1.7, 4.2), (0.3, 1.5, -1.0), 54), ((-1.0, 1.7, 3.7), (0.3, 1.5, -1.0), 52)),
 (2, 'baths', 'street', ((1.4, 2.1, 1.5), (0.6, 1.85, -1.25), 50), ((1.3, 2.05, 1.25), (0.6, 1.85, -1.25), 46)),
 (3, None, 'bath', ((-1.5, 1.4, 2.0), (-0.1, 0.6, -0.2), 50), ((-1.3, 1.35, 1.8), (-0.1, 0.6, -0.2), 46)),
 (3, 'once', 'bath', ((0.0, 3.6, 2.6), (0.0, 0.4, -0.6), 56), ((0.0, 3.3, 2.3), (0.0, 0.4, -0.6), 54)),
 (4, None, 'bath', ((2.4, 1.2, 2.8), (0.0, 0.7, -0.2), 54), ((2.1, 1.2, 2.5), (0.0, 0.7, -0.2), 52)),
 (5, None, 'bath', ((0.0, 1.05, 1.35), (0.0, 0.75, -0.2), 46), ((0.0, 1.03, 1.2), (0.0, 0.75, -0.2), 42)),
 (6, None, 'street', ((0.2, 1.8, 4.4), (1.0, 1.4, -1.6), 54), ((0.3, 1.8, 3.9), (1.0, 1.4, -1.6), 52)),
 (6, '1500s', 'street', ((1.3, 1.5, 1.6), (1.2, 1.3, -1.7), 50), ((1.25, 1.5, 1.4), (1.2, 1.3, -1.7), 46)),
 (7, None, 'bath', ((-2.6, 2.0, 3.6), (0.0, 0.8, -0.6), 56), ((-2.3, 1.95, 3.2), (0.0, 0.8, -0.6), 54)),
 (7, 'out', 'bath', ((2.2, 2.4, 3.8), (0.0, 1.0, -0.6), 58), ((2.0, 2.3, 3.4), (0.0, 1.0, -0.6), 56)),
 (8, None, 'street', ((-2.4, 2.4, 5.0), (0.5, 1.5, -1.2), 58), ((-2.1, 2.3, 4.5), (0.5, 1.5, -1.2), 56)),
 (9, None, 'bath', ((-2.0, 2.6, 5.6), (0.0, 0.7, -0.6), 58), K1),
 (9, 'hoped', 'bath', K1, K0),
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
STONE = (0.55, 0.5, 0.44); FLOOR = (0.42, 0.36, 0.3); WATER = (0.25, 0.55, 0.75); PLASTER = (0.85, 0.78, 0.62); BEAM = (0.25, 0.15, 0.08)
ROOF = (0.55, 0.22, 0.14); COBBLE = (0.4, 0.38, 0.36)
BGS = dict(bath=(0.2, 0.16, 0.13), street=(0.55, 0.65, 0.8))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.16, 0.13))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 6.0)
FOG = (30.0, 120.0)
T_THIRTY = wt(1, 'thirty'); T_HOT = wt(2, 'hot'); T_WEEK = wt(3, 'week'); T_RIGHT = wt(5, 0); T_NOPE = wt(6, 'nope')
T_1500 = wt(6, '1500s'); T_DISEASE = wt(7, 'disease'); T_OUT = wt(7, 'out')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

TUBS = [(-1.7, -0.9), (0.0, -0.2), (1.7, -0.9), (-0.9, -2.0), (0.9, -2.0)]
HAIR = [(0.35, 0.2, 0.1), (0.15, 0.1, 0.06), (0.75, 0.55, 0.25), (0.5, 0.3, 0.15), (0.2, 0.15, 0.1)]
def tub(r, I, x, z, rad=0.6):
    cyl(r, I, (x, 0, z), (x, 0.62, z), rad, WOOD, spec=0.4)
    for y in (0.12, 0.5): cyl(r, I, (x, y, z), (x, y + 0.05, z), rad + 0.02, (0.3, 0.3, 0.32), spec=1.2)
    cyl(r, I, (x, 0.6, z), (x, 0.605, z), rad - 0.05, WATER, spec=1.6, emis=0.15)
def bather(r, I, t, j, x, z, rise=0.0, jaw=0.0, scrub=False):
    y = -0.86 + 1.0*rise
    Pm = M(T(x, y, z), RY(0.25*math.sin(j*2.1)))
    hands = None
    if rise < 0.05:
        sx = 0.05*math.sin(t*9 + j) if scrub else 0.0
        hands = (np.array([x - 0.45, 0.68, z + 0.15]), np.array([x + 0.2 + sx, 0.8 + (0.08*math.sin(t*12) if scrub else -0.05), z + 0.35]))
    person(r, I, Pm, t, coat=(0.92, 0.9, 0.82), legs=SKIN, hair=HAIR[j % 5], jaw=jaw, hands=hands, beard=(0.3, 0.2, 0.1) if j == 2 else None, seed=j)
    if scrub: box(r, I, (x + 0.2 + 0.05*math.sin(t*9 + j), 0.78 + 0.08*math.sin(t*12), z + 0.38), (0.14, 0.07, 0.09), CREAM, spec=0.2)   # soap

def bath(r, I, t, s):
    room(r, I, STONE, FLOOR, z=-3.2)
    for x in (-3.0, -1.0, 1.0, 3.0): box(r, I, (x, 2.0, -3.05), (0.22, 4.0, 0.15), BEAM)
    box(r, I, (0, 3.2, -3.05), (8, 0.22, 0.15), BEAM)
    # oven / fire that heats the water (bathhouses often shared heat with bakeries)
    box(r, I, (-2.6, 0.7, -2.8), (1.3, 1.4, 0.6), (0.45, 0.38, 0.33))
    sph(r, I, (-2.6, 0.55, -2.45), (0.38, 0.3, 0.08), (1.0, 0.5, 0.1), emis=1.1 + 0.3*math.sin(t*11))
    box(r, I, (2.6, 2.2, -3.0), (0.9, 0.8, 0.05), (0.9, 0.85, 0.7), emis=0.7)        # window
    rise = 0.0
    if s == 7: rise = ss(T_DISEASE + 0.15, T_OUT + 0.1, t)
    for j, (x, z) in enumerate(TUBS):
        tub(r, I, x, z)
        rj = rise*(0.8 + 0.4*RNG[20 + j][0])
        jaw = 0.8 if (s == 5 and j == 1) or (s == 7 and rise > 0.2) else (0.35 + 0.25*math.sin(t*7 + j) if s in (0, 9) and j in (0, 2) else 0.0)
        if s == 7 and rise > 0.2:   # jump out of the tub and run away
            xr = x + (2.5 if x >= 0 else -2.5)*ss(T_OUT, en(7) + 0.4, t)
            bather(r, I, t, j, xr, z + 0.3*rise, rise=min(1.0, rj), jaw=jaw)
        else:
            bather(r, I, t, j, x, z, jaw=jaw, scrub=(s == 3 and j == 1) or (s in (0, 1, 9) and j == 4))
    # bath keeper with a bucket, plank leaning next to him (loop detail)
    Pm = M(T(2.7, 0, 0.5), RY(-0.9))
    person(r, I, Pm, t, coat=(0.45, 0.32, 0.2), legs=(0.3, 0.22, 0.15), hair=(0.3, 0.2, 0.1), beard=(0.3, 0.2, 0.1),
           jaw=0.7 if s == 7 else 0.0, hands=(wp(Pm, (-0.38, 0.95, 0.25)), wp(Pm, (0.38, 0.95, 0.25))))
    bk = wp(Pm, (0.0, 0.8, 0.35)); cyl(r, I, bk - [0, 0.2, 0], bk + [0, 0.15, 0], 0.18, WOOD); cyl(r, I, bk + [0, 0.14, 0], bk + [0, 0.15, 0], 0.16, WATER, emis=0.2)
    box(r, I, (3.35, 0.9, -0.2), (0.2, 1.8, 0.05), (0.55, 0.38, 0.22), rot=RZ(0.15))
    if s == 5:   # question mark over the middle bather
        q = np.array([0.0, 1.35, -0.2]); I.append(it(r, 'ring', M(T(*q), S(0.13)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.27, 0], 0.04, GOLD, emis=1.0)

def house(r, I, x, z, w, h, d=1.6, col=PLASTER):
    box(r, I, (x, h/2, z), (w, h, d), col)
    for k in range(3): box(r, I, (x - w/2 + w*(k + 0.5)/3, h/2, z + d/2 + 0.02), (0.08, h, 0.04), BEAM)
    box(r, I, (x, h*0.5, z + d/2 + 0.02), (w, 0.08, 0.04), BEAM)
    for sx in (-1, 1): box(r, I, (x + sx*w*0.25, h + 0.35, z), (w*0.62, 0.08, d + 0.2), ROOF, rot=RZ(-sx*0.6))
    box(r, I, (x - w*0.2, h*0.72, z + d/2 + 0.03), (0.35, 0.4, 0.03), (0.95, 0.8, 0.45), emis=0.5)

def street(r, I, t, s):
    box(r, I, (0, -0.05, 0), (16, 0.1, 14), COBBLE, spec=0.2, mat=5)
    house(r, I, -2.6, -2.0, 2.2, 2.8); house(r, I, 3.6, -2.2, 1.8, 3.2, col=(0.8, 0.72, 0.58))
    # bathhouse: stone front, door, sign with a tub, steam from the chimney
    box(r, I, (1.2, 1.5, -2.5), (2.4, 3.0, 1.4), (0.6, 0.55, 0.48))
    for sx in (-1, 1): box(r, I, (1.2 + sx*0.6, 3.35, -2.5), (1.5, 0.08, 1.6), ROOF, rot=RZ(-sx*0.6))
    cyl(r, I, (1.8, 3.0, -2.6), (1.8, 4.0, -2.6), 0.15, (0.45, 0.4, 0.36))
    box(r, I, (1.2, 0.8, -1.78), (0.8, 1.6, 0.05), DKWOOD)
    box(r, I, (0.55, 2.2, -1.5), (0.04, 0.04, 0.5), BLACK)
    box(r, I, (0.55, 1.95, -1.3), (0.6, 0.4, 0.05), WOOD)
    cyl(r, I, (0.55, 1.88, -1.27), (0.55, 2.0, -1.27), 0.14, WATER, emis=0.4)
    if s == 6 or s == 8:   # boarded up
        u = pop(t, T_NOPE + 0.05, 0.35) if s == 6 else 1.0
        for a in (0.55, -0.55): box(r, I, (1.2, 0.8, -1.72), (1.25*u + 0.01, 0.16, 0.05), (0.55, 0.38, 0.22), rot=RZ(a))
        if s == 6: redx(r, I, (1.2, 1.0, -1.6), pop(t, T_1500 - 0.03), 0.5)
    # town crier with a horn (s02) / passers-by
    talk = 0.5 + 0.5*math.sin(t*15)
    Pm = M(T(-0.4, 0, -0.2), RY(0.5))
    crier = s == 2
    person(r, I, Pm, t, coat=(0.6, 0.12, 0.1), legs=(0.2, 0.2, 0.25), hair=(0.35, 0.22, 0.1), hat='bowler' if not crier else 'cap', hatcol=(0.15, 0.25, 0.15),
           jaw=0.5 + 0.4*talk if crier else 0.0, hands=(wp(Pm, (-0.3, 1.9 + 0.08*math.sin(t*10), 0.2)), wp(Pm, (0.12, 1.6, 0.4))) if crier else None)
    if crier:
        m0 = wp(Pm, (0.02, 1.58, 0.22)); m1 = wp(Pm, (0.1, 1.62, 0.85))
        spike(r, I, m1, m0, 0.2, GOLD, spec=1.6)
        bl = wp(Pm, (-0.3, 2.0 + 0.08*math.sin(t*10), 0.2)); I.append(it(r, 'cone', M(T(*bl), S(0.12, -0.18, 0.12)), GOLD, spec=1.4))
        # sound rings
        for k in range(3 if t < wt(2, 'baths') - 0.1 else 0):
            u = ((t*2.2 + k/3) % 1); c = wp(Pm, (0.15, 1.62, 1.0 + 1.4*u))
            I.append(it(r, 'ring', M(T(*c), RY(0.5), S(0.2 + 0.5*u)), (1.0, 0.9, 0.5), emis=1.0*(1 - u)))
    for j, (x, z) in enumerate([(2.6, 0.8), (-2.0, 0.9)]):
        person(r, I, M(T(x, 0, z), RY(-0.6 if x > 0 else 0.6)), t, coat=((0.3, 0.35, 0.2), (0.35, 0.25, 0.4))[j], legs=(0.25, 0.2, 0.15),
               hair=HAIR[j + 2], jaw=0.8 if s == 6 else 0.0, seed=j)
SETF = dict(bath=bath, street=street)
def arrows(t): return []
def particles(t):
    out = []
    n = shot_of(t)[1]; S_ = SETOF[n]
    if S_ == 'bath':
        for j, (x, z) in enumerate(TUBS):     # steam
            for k in range(14):
                a = RNG[200 + j*20 + k]; u = (t*0.35 + a[0]) % 1
                out.append([x + (a[1] - .5)*0.8 + 0.2*u, 0.62 + 1.6*u, z + (a[2] - .5)*0.8, 0.03*(1 - u) + 0.008, 0.95, 0.95, 0.95])
        if SOF[n] == 7:   # green "new plague" mist rolls in
            g_ = ss(T_DISEASE - 0.1, T_DISEASE + 0.5, t)
            for j in range(120):
                a = RNG[900 + j]; x = -4 + 8*a[0] + 0.3*math.sin(t*2 + j); out.append([x, 0.2 + 1.6*a[1], -2.5 + 4*a[2], 0.05*g_ + 0.001, 0.35, 0.85, 0.25])
    else:
        for k in range(30):     # chimney steam
            a = RNG[400 + k]; u = (t*0.3 + a[0]) % 1
            out.append([1.8 + (a[1] - .5)*0.4 + 0.5*u, 4.0 + 1.2*u, -2.6 + (a[2] - .5)*0.4, 0.1*(1 - u) + 0.02, 0.95, 0.95, 0.95])
    burst(out, t, T_HOT, (0.55, 1.95, -1.2), 3000, 70, (1.0, 0.8, 0.3), 0.6, 1.6, 0.025)
    burst(out, t, T_NOPE, (1.2, 1.0, -1.5), 3800, 80, (1.0, 0.85, 0.4), 0.6, 1.6, 0.025)
    burst(out, t, T_WEEK, (0.0, 0.8, -0.2), 3200, 70, (0.6, 0.85, 1.0), 0.6, 1.5, 0.025)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(sign=np.array([0.55, 1.95, -1.25]), door=np.array([1.2, 1.2, -1.7]), tub=np.array([0.0, 0.9, -0.2]), crier=np.array([-0.4, 1.9, -0.2]),
                keeper=np.array([2.7, 1.9, 0.5]), oven=np.array([-2.6, 0.6, -2.4]))
IMPACTS = [(0.05, 1.0), (wt(0, 'medieval'), 0.8), (T_THIRTY, 0.9), (wt(1, 'bathhouses'), 0.6), (wt(2, 'criers'), 0.6), (T_HOT, 0.9),
           (wt(3, 'bathed'), 0.6), (T_WEEK, 0.8), (wt(4, 'dirty'), 0.7), (T_RIGHT, 0.8), (T_NOPE, 1.0), (T_1500, 0.9),
           (T_DISEASE, 0.8), (T_OUT, 0.9), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_NOPE, T_DISEASE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
