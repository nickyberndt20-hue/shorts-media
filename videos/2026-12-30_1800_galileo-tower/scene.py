"""School lied to you about Galileo's tower: the Pisa drop probably never happened (only his student Viviani told it, decades later;
Galileo never wrote about it). Stevin and De Groot really did a drop test in Delft in 1586: lead balls, one 10x heavier, landed together.
Sets: pisa (leaning tower, little scholar on top, two balls), study (old student writing by candle / Galileo's empty page),
delft (square Dutch church tower, windmill, two men drop two lead balls onto a wooden platform).
Hidden loop detail: in the first shot the two falling balls fade out before they land (it never happened); sentence 7 shows a real landing."""
import kit
from kit import *
K0 = ((4.2, 3.0, 9.6), (0.3, 2.9, 0.0), 58)
K1 = ((3.7, 3.1, 8.6), (0.3, 3.0, 0.0), 56)
SPEC = [
 (0, None, 'pisa', K0, K1),
 (0, 'about', 'pisa', ((2.4, 7.0, 3.8), (0.4, 6.3, 0.0), 52), ((2.2, 6.9, 3.4), (0.4, 6.3, 0.0), 50)),
 (1, None, 'pisa', ((-3.6, 1.6, 7.6), (0.3, 3.0, 0.0), 58), ((-3.2, 1.7, 6.9), (0.3, 3.0, 0.0), 56)),
 (1, 'anything', 'pisa', ((4.0, 1.3, 6.0), (0.4, 2.4, 0.0), 56), ((3.7, 1.35, 5.5), (0.4, 2.5, 0.0), 54)),
 (2, None, 'study', ((1.6, 2.0, 3.4), (0.0, 1.2, 0.0), 52), ((1.4, 1.9, 3.0), (0.0, 1.2, 0.0), 50)),
 (2, 'decades', 'study', ((0.7, 1.6, 0.9), (0.05, 0.8, 0.0), 50), ((0.6, 1.5, 0.8), (0.05, 0.8, 0.0), 46)),
 (3, None, 'page', ((0.0, 2.4, 2.2), (0.0, 0.9, 0.0), 50), ((0.0, 2.3, 1.9), (0.0, 0.9, 0.0), 48)),
 (4, None, 'pisa', ((5.2, 2.0, 7.0), (0.3, 2.9, 0.0), 58), ((4.7, 2.1, 6.4), (0.3, 3.0, 0.0), 56)),
 (5, None, 'pisa', ((1.9, 7.0, 2.8), (0.3, 6.6, 0.3), 46), ((1.8, 6.95, 2.6), (0.3, 6.6, 0.3), 42)),
 (6, None, 'delft', ((-4.6, 3.2, 9.0), (0.0, 3.2, 0.0), 58), ((-4.1, 3.3, 8.2), (0.0, 3.3, 0.0), 56)),
 (6, 'engineer', 'delft', ((1.8, 6.6, 3.0), (0.0, 6.1, 0.0), 50), ((1.6, 6.5, 2.7), (0.0, 6.1, 0.0), 48)),
 (7, None, 'delft', ((3.0, 4.6, 6.4), (0.4, 3.6, 0.0), 58), ((2.8, 4.4, 5.9), (0.4, 3.4, 0.0), 58)),
 (7, 'they', 'delft', ((2.4, 1.0, 3.2), (0.9, 0.5, 0.6), 50), ((2.2, 0.95, 2.9), (0.9, 0.5, 0.6), 46)),
 (8, None, 'pisa', ((-4.4, 2.6, 8.8), (0.3, 2.9, 0.0), 58), ((-4.0, 2.7, 8.1), (0.3, 3.0, 0.0), 56)),
 (9, None, 'pisa', ((4.8, 3.4, 10.6), (0.3, 2.9, 0.0), 59), K1),
 (9, 'hoped', 'pisa', K1, K0),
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
MARBLE = (0.9, 0.87, 0.8); BRICK = (0.55, 0.25, 0.16); LEADC = (0.32, 0.33, 0.37); ROBE = (0.18, 0.12, 0.1); SKYB = (0.55, 0.75, 0.95)
BGS = dict(pisa=SKYB, study=(0.12, 0.08, 0.05), page=(0.12, 0.08, 0.05), delft=(0.62, 0.72, 0.85))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], SKYB)
def SHADOW_FOR(n, t): return ((0.3, 1.0, 0.4), 12.0)
FOG = (40.0, 160.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_LAND = wt(7, 'landed'); T_TEN = wt(7, 'ten'); T_NEVER = wt(1, 'never'); T_PAGE = wt(3, 'never')
TILT = -0.07; TOP = 5.6
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def tw(p):   # point on the leaning tower (tower frame -> world)
    return wp(RZ(TILT), p)

def tower(r, I, t):
    P = RZ(TILT)
    for k in range(8):
        y0 = 0.7*k; rad = 0.8 if k < 7 else 0.6
        I.append(it(r, 'cyl', M(P, T(0, y0, 0), S(rad, 0.66, rad)), MARBLE, spec=0.8))
        I.append(it(r, 'cyl', M(P, T(0, y0 + 0.62, 0), S(rad + 0.12, 0.08, rad + 0.12)), mix(MARBLE, (0.7, 0.66, 0.6), 0.5), spec=0.6))
        n = 10
        for j in range(n):      # arch pillars
            a = j*2*math.pi/n + 0.2
            I.append(it(r, 'box', M(P, T((rad + 0.06)*math.cos(a), y0 + 0.32, (rad + 0.06)*math.sin(a)), RY(-a), S(0.05, 0.5, 0.08)), WHITE, spec=0.6))
            if k > 0: I.append(it(r, 'box', M(P, T((rad + 0.01)*math.cos(a + 0.31), y0 + 0.3, (rad + 0.01)*math.sin(a + 0.31)), RY(-a - 0.31), S(0.02, 0.32, 0.2)), (0.25, 0.22, 0.2)))

def scholar(r, I, Pm, t, robe=ROBE, **kw):
    person(r, I, Pm, t, coat=robe, legs=robe, hair=(0.45, 0.3, 0.2), beard=(0.45, 0.3, 0.2), **kw)

def pisa(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), (0.35, 0.6, 0.25), spec=0.1)
    box(r, I, (-3.4, 0.6, -6.0), (4.5, 1.2, 1.5), MARBLE)     # cathedral hint behind
    I.append(it(r, 'cone', M(T(-3.4, 2.2, -6.0), S(1.0, -1.0, 1.0)), (0.55, 0.5, 0.45)))
    tower(r, I, t)
    G = M(T(*tw((0.25, TOP, 0.45))), RY(0.3))
    hold = s in (0, 1, 8, 9) or s == 5
    scholar(r, I, G, t, hands=(tw((0.6, TOP + 1.25, 0.7)), tw((0.6, TOP + 1.25, 0.25))) if hold else None, jaw=0.6 if s == 5 else 0.0)
    if s in (0, 1, 8, 9):     # two balls drop and fade before landing: it never happened
        ph = ((t + 0.55) % 1.6)/1.6
        y = TOP + 1.25 - 6.2*ph*ph; al = max(0.0, 1 - max(0, ph - 0.55)/0.35)
        for k, (zz, rr) in enumerate(((0.7, 0.14), (0.25, 0.09))):
            if al > 0.03: I.append(it(r, 'sph', M(T(*(tw((0.6, 0, zz)) + [0, y, 0])), S(rr)), LEADC if k == 0 else (0.6, 0.45, 0.25), spec=1.4, alpha=al, order=1))
        if s == 1:
            u = pop(t, T_NEVER - 0.05)
            redx(r, I, tw((0.7, 2.6, 0.9)), u, 0.9)
    if s in (0, 1, 9):      # a little crowd waits below
        for j in range(4):
            Pm = M(T(1.6 + 0.6*j, 0, 1.6 - 0.4*j), RY(-2.4))
            person(r, I, Pm, t, coat=((0.5, 0.15, 0.15), (0.2, 0.3, 0.5), (0.3, 0.4, 0.2), (0.5, 0.4, 0.2))[j], jaw=0.5, hat='bowler' if j % 2 else None, hatcol=BLACK)
    if s == 5:   # question mark over the scholar
        q = tw((0.25, TOP + 2.3, 0.45)); I.append(it(r, 'ring', M(T(*q), S(0.16)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.32, 0], 0.05, GOLD, emis=1.0)

def study(r, I, t, s):
    room(r, I, (0.45, 0.32, 0.22), (0.3, 0.2, 0.12), z=-1.6)
    box(r, I, (0, 0.75, 0), (1.6, 0.08, 0.9), DKWOOD)
    for x in (-0.7, 0.7): box(r, I, (x, 0.37, 0), (0.08, 0.74, 0.8), DKWOOD)
    box(r, I, (0.1, 0.8, 0.1), (0.6, 0.02, 0.45), CREAM, emis=0.15)
    for k in range(int(6*ss(st(2), wt(2, 'later'), t))):   # lines of writing appear
        box(r, I, (0.05 - 0.02*(k % 2), 0.815, -0.06 + 0.06*k), (0.42 - 0.06*(k % 3), 0.003, 0.012), BLACK)
    cyl(r, I, (-0.55, 0.79, -0.2), (-0.55, 1.05, -0.2), 0.04, CREAM)
    sph(r, I, (-0.55, 1.1, -0.2), (0.03, 0.06, 0.03), (1.0, 0.75, 0.2), emis=1.0)
    for k in range(3): box(r, I, (0.5, 0.85 + 0.08*k, -0.25), (0.35, 0.07, 0.25), ((0.5, 0.1, 0.1), (0.15, 0.3, 0.15), (0.3, 0.2, 0.1))[k])
    St = M(T(-0.1, 0, 0.75), RY(math.pi))
    qx = 0.1 + 0.08*math.sin(t*9)
    person(r, I, St, t, coat=(0.15, 0.15, 0.22), legs=(0.15, 0.15, 0.2), hair=(0.25, 0.15, 0.08), lean=-0.25,
           hands=(np.array([qx, 0.86, 0.2]), np.array([-0.25, 0.84, 0.25])))
    cyl(r, I, (qx, 0.84, 0.2), (qx + 0.05, 1.1, 0.25), 0.01, WHITE)      # quill
    if s == 2:   # the calendar years fly past: decades later
        u = ss(wt(2, 'decades'), wt(2, 'later') + 0.3, t)
        if u > 0: I.append(it(r, 'ring', M(T(0.3, 1.5, -0.6), RZ(-t*6), S(0.25 + 0.05*u)), GOLD, emis=0.8))

def page(r, I, t, s):
    room(r, I, (0.45, 0.32, 0.22), (0.3, 0.2, 0.12), z=-1.6)
    box(r, I, (0, 0.75, 0), (1.6, 0.08, 0.9), DKWOOD)
    box(r, I, (0, 0.8, 0.0), (0.7, 0.02, 0.55), CREAM, emis=0.2)       # Galileo's page: nothing about Pisa
    for k in range(4): box(r, I, (-0.05, 0.815, -0.2 + 0.06*k), (0.5, 0.003, 0.012), BLACK)
    for j in range(3):     # little drawing of an inclined plane (his real work)
        box(r, I, (0.05, 0.815, 0.12), (0.45, 0.004, 0.01), BLACK, rot=RY(0.0))
    I.append(it(r, 'box', M(T(0.0, 0.82, 0.16), RZ(0.0), RY(0.0), S(0.4, 0.004, 0.012)), BLACK))
    redx(r, I, (0.0, 0.9, 0.05), pop(t, wt(3, 'pisa') - 0.05), 0.35)
    sph(r, I, (-0.55, 1.1, -0.2), (0.03, 0.06, 0.03), (1.0, 0.75, 0.2), emis=1.0); cyl(r, I, (-0.55, 0.79, -0.2), (-0.55, 1.05, -0.2), 0.04, CREAM)

def delft(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), (0.35, 0.55, 0.25), spec=0.1)
    for k in range(5): box(r, I, (0, 1.1*k + 0.55, -0.6), (1.5 - 0.1*k, 1.1, 1.5 - 0.1*k), BRICK, spec=0.3, mat=1)
    box(r, I, (0, 5.6, -0.6), (1.1, 0.12, 1.1), (0.4, 0.2, 0.12))
    I.append(it(r, 'cone', M(T(0, 8.2, -0.6), S(0.6, -2.4, 0.6)), (0.25, 0.4, 0.35), spec=1.0))
    for k in range(4): box(r, I, (0, 1.1*k + 0.7, 0.16 - 0.05*k), (0.25, 0.5, 0.02), BLACK)
    # windmill in the back
    box(r, I, (-4.5, 1.2, -5.0), (1.0, 2.4, 1.0), (0.55, 0.45, 0.35)); I.append(it(r, 'cone', M(T(-4.5, 3.1, -5.0), S(0.8, -0.8, 0.8)), (0.3, 0.2, 0.15)))
    for k in range(4): I.append(it(r, 'box', M(T(-4.5, 2.7, -4.4), RZ(t*1.2 + k*math.pi/2), T(0, 0.9, 0), S(0.25, 1.8, 0.03)), CREAM))
    # two men on top, wooden platform below
    for j, (x, col) in enumerate(((-0.3, (0.15, 0.15, 0.2)), (0.35, (0.35, 0.2, 0.12)))):
        Pm = M(T(x, 5.66, -0.2), RY(0.2))
        person(r, I, Pm, t, coat=col, legs=col, hair=(0.5, 0.35, 0.2), hat='bowler' if j == 0 else None, hatcol=BLACK,
               hands=(None, wp(Pm, (0.45 if j else 0.3, 1.35, 0.55))) if t < wt(6, 'did') + 0.3 or s == 6 else None)
    box(r, I, (0.9, 0.12, 0.6), (1.2, 0.08, 1.2), WOOD)
    if s == 7:   # the real drop: both balls fall together and land together
        u = cl((t - (T_LAND - 1.6))/1.6); y = 6.9 - 6.6*u*u
        for k, (zz, rr, col) in enumerate(((0.35, 0.15, LEADC), (0.85, 0.15, (0.55, 0.56, 0.6)))):
            I.append(it(r, 'sph', M(T(0.85, max(0.31, y), zz), S(rr)), col, spec=1.4))
        if u >= 1: box(r, I, (0.9, 0.17, 0.6), (1.25, 0.02, 1.25), (0.35, 0.22, 0.1))
    elif s == 6:
        for k, zz in enumerate((0.35, 0.85)): sph(r, I, (0.85, 6.95, zz), 0.15, LEADC if k == 0 else (0.55, 0.56, 0.6), spec=1.4)
SETF = dict(pisa=pisa, study=study, page=page, delft=delft)
def arrows(t):
    n = shot_of(t)[1]
    if SETOF[n] == 'delft' and SOF[n] == 7 and t < T_LAND - 0.1:
        return [((-0.3, 6.6, 0.35), (-0.3, 4.6, 0.35), (255, 210, 63), 1.0)]
    return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('pisa', 'delft'):    # drifting clouds of birds/dust specks
        for j in range(40):
            a = RNG[1200 + j]; out.append([-6 + 12*((a[0] + t*0.03) % 1), 5 + 3*a[1], -8 - 3*a[2], 0.05, 1.0, 1.0, 1.0])
    if s_ in ('study', 'page'):    # candle dust
        for j in range(50):
            a = RNG[1600 + j]; u = (t*0.15 + a[0]) % 1; out.append([-0.9 + 1.8*a[1], 0.8 + 1.4*u, -0.5 + a[2], 0.006, 1.0, 0.85, 0.6])
    burst(out, t, T_LAND, (0.85, 0.3, 0.6), 3600, 90, (0.75, 0.6, 0.4), 0.6, 1.8, 0.014)
    burst(out, t, T_NOPE, (0.0, 6.0, 0.2), 3800, 80, (1.0, 0.85, 0.4), 0.6, 1.6, 0.025)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(top=tw((0.25, TOP + 1.9, 0.45)), balls=tw((0.6, TOP - 1.0, 0.7)), tower=tw((0.0, 3.0, 0.8)), student=np.array([-0.1, 1.85, 0.75]),
                paper=np.array([0.1, 0.82, 0.1]), page=np.array([0.0, 0.85, 0.0]), church=np.array([0.0, 6.2, -0.6]),
                men=np.array([0.0, 7.5, -0.2]), heavy=np.array([0.85, 0.35, 0.35]), light=np.array([0.85, 0.35, 0.85]), platform=np.array([0.9, 0.2, 0.6]))
IMPACTS = [(0.05, 1.0), (wt(0, 'galileo'), 0.8), (T_NEVER, 0.9), (wt(1, 'pisa'), 0.7), (wt(2, 'student'), 0.6), (wt(2, 'decades'), 0.7),
           (T_PAGE, 0.6), (wt(3, 'pisa'), 0.9), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, '1586'), 1.0), (T_TEN, 0.7), (T_LAND, 1.0),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_NEVER, T_NOPE, wt(3, 'pisa')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
