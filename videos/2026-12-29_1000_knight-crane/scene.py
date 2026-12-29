"""Movies lied to you about knight armor: no knight was ever craned onto his horse (history myth, brand TLTY 2i).
Sets: film (1944-style film set: wooden crane dangles a knight over a horse, movie camera, the armor expert shaking his head),
scale (knight on a big scale, dial swings to 50 LB), field (grass, the knight tips over like the myth says, then springs up, runs and mounts alone).
Hidden loop detail: in the first shot the horse's stirrup already glints gold; sentence 7 ("One foot in the stirrup") explains it."""
import kit
from kit import *
K0 = ((2.9, 3.3, 6.6), (0.0, 3.1, 0.0), 54)
K1 = ((2.6, 3.3, 6.0), (0.0, 3.15, 0.0), 52)
SPEC = [
 (0, None, 'film', K0, K1),
 (0, 'about', 'film', ((1.9, 4.4, 4.2), (0.0, 3.85, 0.0), 50), ((1.7, 4.35, 3.8), (0.0, 3.85, 0.0), 48)),
 (1, None, 'film', ((-4.4, 3.4, 7.0), (-0.8, 3.2, 0.0), 58), ((-4.0, 3.3, 6.4), (-0.6, 3.2, 0.0), 56)),
 (1, 'craned', 'film', ((2.6, 2.4, 5.4), (0.0, 3.6, 0.0), 54), ((2.4, 2.4, 5.0), (0.0, 3.7, 0.0), 52)),
 (2, None, 'film', ((4.6, 2.2, 1.6), (3.0, 1.5, 3.2), 52), ((4.4, 2.15, 1.2), (3.0, 1.5, 3.2), 50)),
 (2, 'against', 'film', ((-1.4, 2.0, 4.8), (-2.6, 1.45, 2.6), 50), ((-1.5, 1.95, 4.4), (-2.6, 1.45, 2.6), 46)),
 (3, None, 'scale', ((2.4, 1.9, 4.6), (0.0, 1.3, 0.0), 54), ((2.1, 1.85, 4.1), (0.0, 1.3, 0.0), 52)),
 (3, 'spread', 'scale', ((-1.3, 1.9, 4.0), (0.2, 1.2, 0.0), 54), ((-1.2, 1.85, 3.6), (0.2, 1.2, 0.0), 52)),
 (4, None, 'field', ((0.4, 1.8, 5.2), (-2.4, 0.9, 1.0), 54), ((0.2, 1.7, 4.7), (-2.4, 0.7, 1.0), 52)),
 (5, None, 'field', ((-1.3, 1.6, 2.6), (-2.7, 0.35, 0.9), 46), ((-1.5, 1.5, 2.4), (-2.7, 0.35, 0.9), 42)),
 (6, None, 'field', ((0.6, 2.0, 6.6), (-1.6, 1.0, 0.8), 56), ((0.8, 2.0, 6.0), (-0.6, 1.1, 0.6), 54)),
 (6, 'mount', 'field', ((2.4, 2.2, 4.6), (-0.2, 1.4, 0.4), 54), ((2.2, 2.1, 4.2), (-0.2, 1.5, 0.4), 52)),
 (7, None, 'field', ((2.2, 1.6, 3.9), (-0.35, 1.05, 0.5), 50), ((2.0, 1.6, 3.6), (-0.35, 1.15, 0.5), 48)),
 (7, 'up', 'field', ((2.6, 2.4, 5.0), (0.0, 1.9, 0.0), 54), ((2.3, 2.3, 4.5), (0.0, 1.9, 0.0), 52)),
 (8, None, 'film', ((-3.4, 2.6, 6.8), (0.0, 2.3, 0.0), 56), ((-3.1, 2.5, 6.2), (0.0, 2.3, 0.0), 54)),
 (9, None, 'film', ((3.4, 3.2, 7.4), (0.0, 3.0, 0.0), 56), K1),
 (9, 'hoped', 'film', K1, K0),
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
STEEL = (0.72, 0.75, 0.8); HORSE = (0.45, 0.27, 0.14); MANE = (0.16, 0.1, 0.06); LEATHER = (0.5, 0.16, 0.1); IRON = (0.4, 0.42, 0.46)
GRASS = (0.3, 0.55, 0.22); FLOOR = (0.32, 0.22, 0.14)
BGS = dict(film=(0.1, 0.09, 0.14), scale=(0.55, 0.45, 0.32), field=(0.5, 0.68, 0.88))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 8.0)
FOG = (30.0, 120.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_UP = wt(7, 'up'); T_FALL = wt(4, 'barely')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def knight(r, I, Pm, t, run=0.0, flail=0.0, sit=0.0, glow=0.0, hands=None, plume=RED, feet=None):
    """low-poly knight in plate armor, feet at the origin, facing +z. run: leg/arm swing, flail: panicking limbs, sit: legs apart for riding."""
    col = mix(STEEL, GOLD, glow); kw = dict(spec=1.8, shin=60.0, emis=0.35*glow)
    ph = t*14
    for j, sx in enumerate((-1, 1)):
        sw = run*0.7*math.sin(ph + j*math.pi) + flail*0.6*math.sin(t*11 + j*2.1)
        hip = wp(Pm, (sx*0.12, 0.88, 0)); ft = wp(Pm, (sx*(0.12 + 0.35*sit), 0.88 - 0.82*math.cos(sw)*(1 - 0.35*sit), 0.82*math.sin(sw) + 0.25*sit))
        if feet is not None and feet[j] is not None: ft = np.asarray(feet[j], float)
        cyl(r, I, hip, ft, 0.095, col, **kw); sph(r, I, ft, (0.1, 0.07, 0.15), mix(col, BLACK, 0.3), spec=1.4)
        sph(r, I, lerp(hip, ft, 0.5), 0.11, col, **kw)       # knee cop
    I.append(it(r, 'rb', M(Pm, T(0, 1.12, 0), S(0.3, 0.38, 0.22)), col, **kw))
    I.append(it(r, 'box', M(Pm, T(0, 0.86, 0), S(0.62, 0.12, 0.46)), mix(col, BLACK, 0.25), spec=1.2))     # skirt plates
    for sx in (-1, 1): sph(r, I, wp(Pm, (sx*0.31, 1.44, 0)), (0.15, 0.12, 0.15), col, **kw)                  # shoulder plates
    I.append(it(r, 'sph', M(Pm, T(0, 1.68, 0.0), S(0.2, 0.23, 0.2)), col, **kw))                            # helmet
    I.append(it(r, 'box', M(Pm, T(0, 1.69, 0.19), S(0.24, 0.035, 0.05)), BLACK))                             # visor slit
    I.append(it(r, 'cone', M(Pm, T(0, 1.98, -0.05), RX(-0.5), S(0.07, 0.32, 0.07)), plume))
    for j, sx in enumerate((-1, 1)):
        if hands is not None and hands[j] is not None: hd = np.asarray(hands[j], float)
        else: hd = wp(Pm, (sx*0.42, 0.98 + flail*0.7*(0.5 + 0.5*math.sin(t*12 + j*2.5)), 0.12 + run*0.35*math.sin(ph + j*math.pi + math.pi)))
        cyl(r, I, wp(Pm, (sx*0.3, 1.4, 0)), hd, 0.075, col, **kw); sph(r, I, hd, 0.085, mix(col, BLACK, 0.2), spec=1.4)

def horse(r, I, Pm, t, stirrup_glow=0.4):
    """horse facing +z, back at y ~1.75, stirrup hangs on the +x side near z=0.05."""
    I.append(it(r, 'rb', M(Pm, T(0, 1.4, 0), S(0.42, 0.42, 1.05)), HORSE, spec=0.5))
    for sx in (-1, 1):
        for sz in (-1, 1):
            k = 0.08*math.sin(t*3 + sx + 2*sz)
            cyl(r, I, wp(Pm, (sx*0.24, 1.15, sz*0.72)), wp(Pm, (sx*0.24, 0.08, sz*0.72 + k)), 0.08, HORSE)
            sph(r, I, wp(Pm, (sx*0.24, 0.06, sz*0.72 + k)), (0.1, 0.07, 0.12), MANE)
    cyl(r, I, wp(Pm, (0, 1.55, 0.85)), wp(Pm, (0, 2.25, 1.22)), 0.17, HORSE)
    nod = 0.06*math.sin(t*2.4)
    I.append(it(r, 'rb', M(Pm, T(0, 2.2 + nod, 1.45), RX(0.55), S(0.14, 0.15, 0.34)), HORSE))
    for sx in (-1, 1):
        I.append(it(r, 'cone', M(Pm, T(sx*0.08, 2.48 + nod, 1.26), S(0.05, 0.14, 0.05)), HORSE))
        sph(r, I, wp(Pm, (sx*0.12, 2.3 + nod, 1.45)), 0.03, BLACK)
    I.append(it(r, 'box', M(Pm, T(0, 2.0, 0.98), RX(-0.62), S(0.07, 0.12, 0.8)), MANE))
    cyl(r, I, wp(Pm, (0, 1.6, -1.0)), wp(Pm, (0.1*math.sin(t*3), 0.75, -1.3)), 0.09, MANE)
    I.append(it(r, 'rb', M(Pm, T(0, 1.84, 0.05), S(0.36, 0.09, 0.42)), LEATHER, spec=0.6))
    cyl(r, I, wp(Pm, (0.42, 1.78, 0.05)), wp(Pm, (0.46, 1.02, 0.05)), 0.02, BLACK)
    I.append(it(r, 'ring', M(Pm, T(0.46, 0.93, 0.05), RY(math.pi/2), S(0.09)), GOLD, spec=1.8, emis=stirrup_glow))
    I.append(it(r, 'box', M(Pm, T(0.46, 0.86, 0.05), S(0.05, 0.02, 0.16)), GOLD, spec=1.8, emis=stirrup_glow))

HM = M(T(0, 0, 0), RY(-math.pi/2))
FALLP = np.array([-2.6, 0.0, 1.0]); STAND = np.array([-0.6, 0.0, 0.85]); SEAT = np.array([0.0, 0.95, 0.0])
def film(r, I, t, s):
    room(r, I, (0.16, 0.14, 0.2), FLOOR, w=22, z=-3.5)
    horse(r, I, HM, t, stirrup_glow=0.6)
    # wooden crane: post, arm, crank, rope down to the knight
    cyl(r, I, (-3.0, 0, -0.6), (-3.0, 6.1, -0.6), 0.14, DKWOOD); box(r, I, (-3.0, 0.1, -0.6), (1.2, 0.2, 1.2), DKWOOD)
    cyl(r, I, (-3.0, 6.0, -0.6), (0.2, 6.0, -0.1), 0.1, WOOD); cyl(r, I, (-3.0, 4.9, -0.6), (-1.6, 6.0, -0.4), 0.06, WOOD)
    cyl(r, I, (-3.2, 1.2, -0.3), (-2.8, 1.2, -0.3), 0.18, IRON)       # crank drum
    sw = 0.13*math.sin(t*2.2) + (0.05*math.sin(t*9) if s in (0, 1) else 0.0)
    jerk = -0.25*pop(t, wt(1, 'craned'), 0.3)*(1 - ss(wt(1, 'craned') + 0.3, wt(1, 'craned') + 0.8, t)) if s == 1 else 0.0
    top = np.array([0.2, 6.0, -0.1]); L = 1.35
    Pk = M(T(*top), RZ(sw), T(0, -L - 1.95 + jerk, 0), RY(-0.4))
    cyl(r, I, top, wp(Pk, (0, 1.95, -0.05)), 0.025, (0.85, 0.78, 0.6))
    cyl(r, I, wp(Pk, (-0.3, 1.4, 0)), wp(Pk, (0.3, 1.4, 0)), 0.03, (0.85, 0.78, 0.6))       # harness bar
    knight(r, I, Pk, t, flail=1.0 if s in (0, 1, 8, 9) else 0.5)
    # movie camera on a tripod + lights
    cm = M(T(3.0, 0, 3.2), RY(-2.4))
    for a in range(3): th = a*2.09; cyl(r, I, wp(cm, (0, 1.3, 0)), wp(cm, (0.5*math.cos(th), 0, 0.5*math.sin(th))), 0.03, BLACK)
    I.append(it(r, 'box', M(cm, T(0, 1.5, 0), S(0.45, 0.4, 0.7)), (0.15, 0.15, 0.17), spec=1.2))
    for z in (-0.15, 0.25): I.append(it(r, 'cyl', M(cm, T(0, 1.95, z), RY(t*4), RZ(math.pi/2), S(0.24, 0.08, 0.24)), (0.22, 0.22, 0.25), spec=1.2))
    I.append(it(r, 'cyl', M(cm, T(0, 1.5, 0.45), RX(math.pi/2), S(0.12, 0.25, 0.12)), BLACK, spec=2.0))
    for x in (-5.5, 5.0):
        cyl(r, I, (x, 0, -2.0), (x, 3.2, -2.0), 0.05, BLACK); I.append(it(r, 'cyl', M(T(x, 3.4, -2.0), RX(1.2), RY(0.0), S(0.4, 0.4, 0.4)), (0.2, 0.2, 0.22)))
        sph(r, I, (x, 3.4, -1.7), (0.32, 0.32, 0.1), (1.0, 0.95, 0.75), emis=1.0)
    # the armor expert (sentence 2): shakes his head, red X
    ex = M(T(-2.6, 0, 2.6), RY(0.7 + (0.35*math.sin(t*16) if s == 2 and t > wt(2, 'against') else 0.0)))
    person(r, I, ex, t, coat=(0.2, 0.25, 0.4), hair=(0.85, 0.85, 0.85), hat='bowler', hatcol=(0.3, 0.25, 0.2),
           jaw=0.8 if s == 2 else 0.0, hands=(None, wp(ex, (0.45, 1.7, 0.3))) if s == 2 else None)
    if s == 2: redx(r, I, (-2.6, 2.35, 2.6), pop(t, wt(2, 'advice') - 0.05, 0.25), 0.35)

def scale(r, I, t, s):
    room(r, I, (0.75, 0.62, 0.42), (0.45, 0.3, 0.18), z=-2.2)
    box(r, I, (0, 0.12, 0), (1.4, 0.24, 1.2), (0.3, 0.32, 0.36), spec=1.2)
    cyl(r, I, (0.0, 0.24, -0.55), (0.0, 1.5, -0.55), 0.05, IRON)
    I.append(it(r, 'cyl', M(T(0, 1.9, -0.55), RX(math.pi/2), S(0.48, 0.06, 0.48)), (0.95, 0.93, 0.88), emis=0.3))
    I.append(it(r, 'ring', M(T(0, 1.9, -0.5), S(0.5)), GOLD, spec=1.6))
    for k in range(9):
        a = math.pi*(0.8 - 1.6*k/8); I.append(it(r, 'box', M(T(0.4*math.sin(a), 1.9 + 0.4*math.cos(a), -0.49), RZ(-a), S(0.02, 0.08, 0.01)), BLACK))
    u = ss(st(3), st(3) + 0.9, t) if s == 3 else 1.0
    ang = math.pi*0.8 - 1.0*u*math.pi*0.8 + 0.15*math.sin(t*14)*(1 - u) - 0.05     # needle swings to about 50 LB
    I.append(it(r, 'box', M(T(0, 1.9, -0.47), RZ(ang), T(0, 0.17, 0), S(0.03, 0.34, 0.01)), RED, emis=0.6))
    gl = 0.6*ss(wt(3, 'spread') - 0.05, wt(3, 'spread') + 0.3, t)*(0.7 + 0.3*math.sin(t*12))
    knight(r, I, M(T(0, 0.24, 0.1), RY(0.25)), t, glow=gl)

def field(r, I, t, s):
    box(r, I, (0, -0.05, 0), (70, 0.1, 50), GRASS)
    for j in range(7):
        a = RNG[1200 + j]; x = -12 + 4*j; z = -9 - 4*a[0]
        cyl(r, I, (x, 0, z), (x, 1.2, z), 0.15, DKWOOD); I.append(it(r, 'cone', M(T(x, 1.0, z), S(1.0, 2.6 + a[1], 1.0)), (0.15, 0.4, 0.18)))
    for k in range(8): box(r, I, (-6 + 1.6*k, 0.55, -3.2), (0.08, 1.1, 0.08), WOOD)
    box(r, I, (-0.4, 0.8, -3.2), (12.8, 0.08, 0.06), WOOD)
    horse(r, I, HM, t, stirrup_glow=0.6 if s == 7 else 0.25)
    # knight: 4 tips over (the myth), 5 lies there, 6 springs up + runs to the horse, 7 foot in stirrup + swings up
    if s in (4, 5):
        fa = ss(T_FALL - 0.1, T_FALL + 0.45, t) if s == 4 else 1.0
        wob = 0.12*math.sin(t*9)*(1 - fa)
        Pk = M(T(*FALLP), RY(0.6), RX(-1.45*fa + wob), T(0, 0.12*fa, 0))
        knight(r, I, Pk, t, flail=1.0 if fa > 0.5 else 0.15)
    elif s == 6:
        u = ss(T_NOPE + 0.25, wt(6, 'mount') - 0.05, t)
        up = ss(T_NOPE, T_NOPE + 0.3, t)
        p = FALLP*(1 - u) + STAND*u
        hop = 0.12*abs(math.sin(t*14))*min(1.0, 4*u*(1 - u))
        Pk = M(T(p[0], p[1] + hop, p[2]), RY(0.6*(1 - u) + 1.9*u*(1 - u)*4*0.5 + math.pi*u*0), RX(-1.45*(1 - up) + 0.2*min(1.0, 4*u*(1 - u))), T(0, 0.12*(1 - up), 0))
        knight(r, I, Pk, t, run=min(1.0, 4*u*(1 - u)) if up > 0.9 else 0.0)
    elif s == 7:
        u = ss(T_UP - 0.05, T_UP + 0.5, t)
        if u <= 0.0:   # foot in the stirrup, hand on the saddle
            Pk = M(T(*STAND), RY(math.pi - 0.5))
            knight(r, I, Pk, t, hands=(np.array([-0.2, 1.88, 0.3]), np.array([-0.55, 1.85, 0.35])), feet=(np.array([-0.08, 0.95, 0.5]), None))
        else:
            p = STAND*(1 - u) + SEAT*u + np.array([0, 0.6*math.sin(u*math.pi), 0])
            knight(r, I, M(T(*p), RY(math.pi*(1 - u) - math.pi/2*u)), t, sit=u, flail=0.3*(1 - u))
    else:
        knight(r, I, M(T(*SEAT), RY(-math.pi/2)), t, sit=1.0)
SETF = dict(film=film, scale=scale, field=field)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'film':   # dust in the spotlight beams
        for j in range(120):
            a = RNG[2200 + j]; u = (t*0.15 + a[0]) % 1
            out.append([(a[1] - .5)*8, 0.3 + 4.0*u, (a[2] - .5)*4, 0.012, 1.0, 0.95, 0.75])
    if s_ == 'field':
        burst(out, t, T_FALL + 0.4, (-2.6, 0.2, 1.0), 3100, 80, (0.45, 0.35, 0.2), 0.7, 1.6, 0.04)
        burst(out, t, T_UP + 0.45, (0.0, 1.9, 0.0), 3300, 90, (1.0, 0.85, 0.3), 0.7, 1.8, 0.03)
    burst(out, t, T_NOPE, (-2.6, 0.5, 1.0), 3600, 90, (1.0, 0.85, 0.4), 0.6, 1.5, 0.02)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    n = shot_of(t)[1]; s = SOF[n]
    kn = np.array([0.2, 4.3, -0.1])
    if s == 7: kn = SEAT + np.array([0, 1.7, 0])
    if s == 6: u = ss(T_NOPE + 0.25, wt(6, 'mount') - 0.05, t); kn = FALLP*(1 - u) + STAND*u + np.array([0, 1.7, 0])
    return dict(knight=kn, crane=np.array([-2.2, 6.0, -0.5]), camera=np.array([3.0, 1.9, 3.2]), expert=np.array([-2.6, 1.95, 2.6]),
                dial=np.array([0.0, 2.25, -0.5]), stirrup=np.array([-0.05, 0.93, 0.46]), horse=np.array([0.0, 1.9, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(0, 'knight'), 0.8), (wt(1, 'craned'), 1.0), (wt(1, 'horse'), 0.6), (wt(2, 'movie'), 0.6), (wt(2, 'advice'), 0.8),
           (wt(3, '50'), 1.0), (wt(3, 'spread'), 0.6), (T_FALL + 0.4, 1.0), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, 'mount'), 0.8),
           (wt(7, 'stirrup'), 0.6), (T_UP + 0.45, 1.0), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'craned'), T_NOPE, T_UP]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
