"""TV lied to you about toilets: they don't flush backwards in Australia (physics myth, brand TLTY 2i).
Sets: bath (toilet bowl with swirl), globe (toilets on top and bottom of the Earth), tv (old TV + viewers), storm (hurricane spiral,
tiny toilet for scale). Hidden loop detail: in the first shot the rim jets are already visible as little blue slits; the jets beat explains them."""
import kit
from kit import *
K0 = ((0.0, 1.75, 1.55), (0.0, 0.62, 0.0), 50)
K1 = ((0.2, 1.7, 1.35), (0.0, 0.62, 0.0), 48)
SPEC = [
 (0, None, 'bath', K0, K1),
 (0, 'toilets', 'bath', ((-0.6, 1.3, 1.3), (0.0, 0.55, 0.0), 46), ((-0.5, 1.25, 1.15), (0.0, 0.55, 0.0), 44)),
 (1, None, 'globe', ((0.0, 1.3, 7.5), (0.0, 1.3, 0.0), 54), ((0.4, 1.3, 6.8), (0.0, 1.3, 0.0), 52)),
 (1, 'australia', 'globe', ((1.0, -0.9, 4.2), (-0.2, -1.5, 0.0), 50), ((0.85, -1.0, 3.8), (-0.2, -1.5, 0.0), 48)),
 (2, None, 'tv', ((0.4, 2.9, 4.6), (0.0, 1.0, -1.2), 54), ((0.6, 2.8, 4.1), (0.0, 1.0, -1.2), 52)),
 (2, 'millions', 'tv', ((1.2, 1.6, -0.6), (0.0, 1.4, 1.0), 50), ((1.05, 1.6, -0.45), (0.0, 1.4, 1.0), 48)),
 (3, None, 'storm', ((0.0, 6.0, 9.0), (0.0, 0.5, 0.0), 54), ((0.6, 5.6, 8.0), (0.0, 0.5, 0.0), 52)),
 (3, 'hurricanes', 'storm', ((2.5, 4.0, 6.0), (0.0, 0.8, 0.0), 50), ((2.2, 3.7, 5.4), (0.0, 0.8, 0.0), 48)),
 (4, None, 'bath', ((0.9, 1.5, 1.6), (0.0, 0.6, 0.0), 54), ((0.75, 1.45, 1.4), (0.0, 0.6, 0.0), 52)),
 (4, 'toilet', 'bath', ((0.0, 1.35, 0.85), (0.0, 0.45, 0.05), 46), ((0.0, 1.3, 0.75), (0.0, 0.45, 0.05), 44)),
 (5, None, 'bath', ((0.05, 1.05, 0.65), (0.0, 0.4, 0.05), 44), ((0.05, 1.0, 0.6), (0.0, 0.4, 0.05), 40)),
 (6, None, 'storm', ((5.5, 1.2, 7.5), (0.0, 1.2, 0.0), 54), ((5.0, 1.15, 6.8), (0.0, 1.2, 0.0), 52)),
 (6, 'small', 'storm', ((4.3, 0.5, 4.9), (3.3, 0.25, 3.3), 46), ((4.15, 0.45, 4.65), (3.3, 0.25, 3.3), 44)),
 (7, None, 'bath', ((0.0, 1.6, 1.2), (0.0, 0.4, 0.0), 50), ((0.15, 1.55, 1.05), (0.0, 0.4, 0.0), 48)),
 (7, 'jets', 'bath', ((0.55, 0.9, 0.7), (0.0, 0.4, 0.0), 46), ((0.5, 0.88, 0.62), (0.0, 0.4, 0.0), 44)),
 (8, None, 'bath', ((0.8, 1.7, 1.9), (0.0, 0.6, 0.0), 54), ((0.6, 1.7, 1.7), (0.0, 0.6, 0.0), 52)),
 (9, None, 'bath', ((0.4, 1.75, 1.7), (0.0, 0.62, 0.0), 52), K1),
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
PORC = (0.95, 0.96, 0.98); WATER = (0.25, 0.6, 0.95); TILE = (0.55, 0.78, 0.82); FLOOR = (0.85, 0.8, 0.72); OCEAN = (0.08, 0.3, 0.55)
LAND = (0.3, 0.6, 0.25); SKY = (0.05, 0.06, 0.12); CLOUD = (0.95, 0.96, 1.0)
BGS = dict(bath=(0.8, 0.9, 0.95), globe=(0.04, 0.05, 0.12), tv=(0.25, 0.22, 0.3), storm=(0.55, 0.7, 0.9))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (20.0, 80.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_JETS = wt(7, 'jets')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def toilet(r, I, Pm, t, jets=0.0):
    """toilet with the bowl centre at local (0, 0.4, 0.05); tank behind"""
    I.append(it(r, 'cyl', M(Pm, S(0.17, 0.3, 0.2)), PORC, spec=1.6, shin=60.0))
    I.append(it(r, 'sph', M(Pm, T(0, 0.3, 0.05), S(0.3, 0.14, 0.38)), PORC, spec=1.6, shin=60.0))
    I.append(it(r, 'ring', M(Pm, T(0, 0.455, 0.05), RX(math.pi/2), S(0.27, 0.34, 0.6)), PORC, spec=1.6, shin=60.0))
    I.append(it(r, 'cyl', M(Pm, T(0, 0.44, 0.05), S(0.25, 0.012, 0.31)), (0.12, 0.45, 0.9), spec=2.0, emis=0.25))
    I.append(it(r, 'box', M(Pm, T(0, 0.72, -0.36), S(0.55, 0.5, 0.2)), PORC, spec=1.4))
    I.append(it(r, 'box', M(Pm, T(0, 0.99, -0.36), S(0.6, 0.05, 0.24)), PORC, spec=1.4))
    I.append(it(r, 'box', M(Pm, T(0.2, 0.9, -0.25), S(0.08, 0.03, 0.03)), (0.75, 0.75, 0.8), spec=2.0))   # handle
    I.append(it(r, 'box', M(Pm, T(0, 0.7, -0.22), RX(-0.15), S(0.5, 0.55, 0.03)), PORC, spec=1.2))     # open lid
    for k in range(8):           # rim jets: small slits under the rim, glow when shown
        a = k*0.785; x = 0.25*math.cos(a); z = 0.05 + 0.31*math.sin(a)
        I.append(it(r, 'box', M(Pm, T(x, 0.455, z), RY(-a), S(0.025, 0.02, 0.05)), (0.2, 0.5, 1.0), emis=0.3 + 1.2*jets))
def bath(r, I, t, s):
    room(r, I, TILE, FLOOR, mat=1)
    box(r, I, (0, 1.6, -2.9), (14, 0.06, 0.05), WHITE)
    toilet(r, I, M(T(0, 0, 0)), t, jets=pop(t, T_JETS, 0.3) if s == 7 else 0.0)
    if s == 7 and t > T_JETS:     # glowing jet arrows along the rim, all pointing the same way round
        for k in range(8):
            a = k*0.785 + 0.4; p0 = np.array([0.24*math.cos(a), 0.46, 0.05 + 0.3*math.sin(a)])
            tg = np.array([-math.sin(a)*0.24, -0.02, math.cos(a)*0.3]); tg = tg/np.linalg.norm(tg)
            spike(r, I, p0, p0 + tg*0.09, 0.025, (0.3, 0.8, 1.0), emis=1.0)
    I.append(it(r, 'cyl', M(T(-1.0, 0, -1.6), S(0.04, 0.9, 0.04)), (0.75, 0.75, 0.8), spec=2.0))       # paper holder
    I.append(it(r, 'cyl', M(T(-1.0, 0.85, -1.5), RX(math.pi/2), S(0.1, 0.12, 0.1)), WHITE))
def mini_toilet(r, I, Pm, t): toilet(r, I, M(Pm, S(0.45)), t)
def globe(r, I, t, s):
    R0 = 1.6; c = np.array([0.0, 1.3, 0.0])
    G = M(T(*c), RY(t*0.25))
    I.append(it(r, 'sph', M(G, S(R0)), OCEAN, spec=1.4))
    for j in range(9):
        a = RNG[700 + j]; th = a[0]*6.283; ph = (a[1] - 0.5)*2.4
        p = np.array([math.cos(ph)*math.cos(th), math.sin(ph), math.cos(ph)*math.sin(th)])*R0*0.97
        I.append(it(r, 'sph', M(G, T(*p), S(0.45 + 0.3*a[2], 0.3 + 0.2*a[3], 0.45)), LAND))
    mini_toilet(r, I, M(T(0, c[1] + R0 - 0.02, 0)), t)                                   # north: normal way up
    mini_toilet(r, I, M(T(0.3, c[1] - R0 + 0.02, 0.15), RZ(math.pi)), t)                 # south ("Australia"): upside down
def tv(r, I, t, s):
    room(r, I, (0.5, 0.42, 0.55), (0.35, 0.25, 0.2))
    box(r, I, (0, 0.35, -1.6), (1.4, 0.7, 0.7), DKWOOD)
    box(r, I, (0, 1.15, -1.6), (1.3, 0.95, 0.8), (0.35, 0.33, 0.3), spec=0.8)
    box(r, I, (0, 1.15, -1.19), (1.0, 0.72, 0.02), (1.0, 0.85, 0.2), emis=1.0)              # glowing yellow cartoon screen
    for k in range(6):                     # a spinning swirl on the screen
        a = t*5 + k*1.047
        box(r, I, (0.18*math.cos(a), 1.15 + 0.18*math.sin(a), -1.17), (0.12, 0.04, 0.01), (0.2, 0.5, 1.0), emis=1.0, rot=RZ(a))
    for x in (-0.9, 0.9): cyl(r, I, (x*0.3, 1.6, -1.6), (x, 2.2, -1.7), 0.015, GREY)         # antenna
    box(r, I, (0, 0.25, 2.0), (3.0, 0.5, 0.6), (0.6, 0.15, 0.15))                            # couch
    believe = t > wt(2, 'believe') - 0.1
    for j, x in enumerate((-1.05, 0.0, 1.05)):
        person(r, I, M(T(x, 0.0, 1.0 + (0.5 if j == 1 else 0.0)), RY(math.pi)), t, coat=(0.25 + 0.25*j, 0.3, 0.55 - 0.15*j), jaw=1.4 if believe else 0.3, cheer=believe and j == 1, seed=j)
def storm(r, I, t, s):
    box(r, I, (0, -0.05, 0), (80, 0.1, 60), OCEAN, spec=1.6)
    for j in range(22):
        a = RNG[800 + j]; x = (a[0] - .5)*30; z = (a[1] - .7)*24
        box(r, I, (x + 0.5*math.sin(t + j), 0.02, z), (0.9, 0.02, 0.08), (0.8, 0.9, 1.0), emis=0.2)
    I.append(it(r, 'cyl', M(T(0, 0.8, 0), S(0.5, 1.6, 0.5)), (0.3, 0.45, 0.7), alpha=0.5, order=3))      # calm eye
    if s == 6:
        mini_toilet(r, I, M(T(3.3, 0.0, 3.3), RY(-0.6), S(0.6)), t)
        box(r, I, (3.3, 0.0, 3.3), (0.6, 0.04, 0.6), (0.85, 0.8, 0.7))
SETF = dict(bath=bath, globe=globe, tv=tv, storm=storm)
def arrows(t): return []
def swirl(out, c, t, rad, dirn, n=70, base=2000, col=(0.85, 0.95, 1.0), size=0.012, flat=True, height=0.0, w=4.0):
    for j in range(n):
        a = RNG[base + j]; u = (t*0.5 + a[0]) % 1; rr = rad*(1 - 0.8*u)
        th = a[1]*6.283 + dirn*w*t*(1 + 1.5*u)
        out.append([c[0] + rr*math.cos(th), c[1] + height*a[2], c[2] + rr*math.sin(th)*(1.25 if flat else 1.0), size*(1.2 - u), *col])
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'bath':
        swirl(out, (0, 0.452, 0.05), t, 0.23, 1.0 if s != 7 else 1.0, n=90, w=5.0 if s in (0, 8, 9) else 3.5)
        if s in (0, 8, 9):         # dramatic splash in the hook
            for j in range(40):
                a = RNG[2200 + j]; u = (t*1.2 + a[0]) % 1; th = a[1]*6.283
                out.append([0.22*math.cos(th)*(1 + 0.6*u), 0.46 + 0.5*u - 0.9*u*u, 0.05 + 0.28*math.sin(th)*(1 + 0.6*u), 0.018*(1 - u) + 0.004, 0.7, 0.88, 1.0])
    if s_ == 'globe':
        for j in range(60): a = RNG[2400 + j]; out.append([(a[0] - .5)*16, (a[1] - .3)*10, -6 - a[2]*4, 0.02, 1, 1, 1])
        swirl(out, (0, 2.95, 0.05), t, 0.45, 1.0, n=40, base=2500, col=(1.0, 0.7, 0.2), size=0.03, w=3.0)
        swirl(out, (0.3, -0.35, 0.2), t, 0.45, -1.0, n=40, base=2550, col=(0.8, 0.4, 1.0), size=0.03, w=3.0)
    if s_ == 'storm':
        for j in range(420):
            a = RNG[2600 + (j % 400)]; arm = j % 3; rr = 0.7 + 5.5*a[0]
            th = arm*2.094 + rr*0.9 + 0.35*t*(1 + 2.0/rr) + a[1]*0.4
            out.append([rr*math.cos(th), 1.4 + 0.6*a[2] - 0.08*rr, rr*math.sin(th), 0.12 + 0.12*a[3], *CLOUD])
    burst(out, t, wt(1, 'flush'), (0.3, -0.6, 0.4), 3600, 90, (0.95, 0.2, 0.15), sp=1.6, r=0.04)
    burst(out, t, T_NOPE, (0.0, 0.8, 0.3), 3700, 130, (0.3, 1.0, 0.5), sp=1.2, r=0.03)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(bowl=np.array([0.0, 0.45, 0.05]), south=np.array([0.3, -0.55, 0.15]), north=np.array([0.0, 3.2, 0.0]),
                tv=np.array([0.0, 1.55, -1.2]), eye=np.array([0.0, 2.0, 0.0]), mini=np.array([3.3, 0.45, 3.3]), jets=np.array([0.24, 0.46, 0.05]))
IMPACTS = [(0.05, 1.0), (wt(0, 'toilets'), 0.7), (wt(1, 'backwards'), 1.0), (wt(1, 'australia'), 0.7), (wt(2, 'cartoon'), 0.8),
           (wt(3, 'spin'), 0.8), (wt(3, 'hurricanes'), 0.7), (wt(4, 'toilet'), 0.6), (T_RIGHT, 1.0), (T_NOPE, 1.0), (wt(6, 'small'), 0.8),
           (T_JETS, 0.8), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'backwards'), wt(3, 'spin'), T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
