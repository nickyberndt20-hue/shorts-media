"""Nero did not fiddle while Rome burned (history myth, brand TLTY 2i). Sets: fire (burning Rome + the myth Nero with a fiddle),
villa (Antium by the sea, smoke far away), desk (hostile Roman writers with scrolls), instr (the fiddle that did not exist yet),
garden (Nero's gardens open for the homeless), grain (cheap grain sacks). Figures are generic low-poly people (no likeness).
Hidden loop detail: in the first shot the "fiddle" Nero holds has no bow hair; the fiddle beat explains why it can't be real."""
import kit
from kit import *
K0 = ((0.0, 1.95, 3.7), (0.0, 1.7, 0.0), 50)
K1 = ((0.25, 1.9, 3.3), (0.0, 1.72, 0.0), 48)
SPEC = [
 (0, None, 'fire', K0, K1),
 (0, 'nero', 'fire', ((-0.7, 1.9, 2.0), (0.0, 1.8, 0.3), 46), ((-0.6, 1.9, 1.8), (0.0, 1.8, 0.3), 44)),
 (1, None, 'villa', ((2.6, 1.7, 4.2), (0.0, 1.2, 0.0), 54), ((2.2, 1.65, 3.7), (0.0, 1.2, 0.0), 52)),
 (1, 'rome', 'villa', ((0.8, 1.6, 2.8), (-3.0, 1.6, -10.0), 50), ((0.7, 1.6, 2.4), (-3.0, 1.8, -10.0), 46)),
 (2, None, 'desk', ((0.0, 1.8, 3.6), (0.0, 1.2, 0.0), 54), ((0.3, 1.75, 3.2), (0.0, 1.2, 0.0), 52)),
 (2, 'spread', 'desk', ((-0.3, 1.5, 1.8), (0.0, 1.0, 0.0), 48), ((-0.25, 1.45, 1.55), (0.0, 1.0, 0.0), 46)),
 (3, None, 'instr', ((0.0, 1.5, 2.6), (0.0, 1.2, 0.0), 50), ((0.2, 1.45, 2.2), (0.0, 1.2, 0.0), 48)),
 (3, 'thousand', 'instr', ((-0.8, 1.3, 1.9), (0.0, 1.15, 0.0), 46), ((-0.7, 1.3, 1.7), (0.0, 1.15, 0.0), 44)),
 (4, None, 'fire', ((1.6, 1.8, 3.4), (0.0, 1.3, 0.0), 54), ((1.3, 1.7, 3.0), (0.0, 1.3, 0.0), 52)),
 (4, 'burned', 'fire', ((-1.0, 1.4, 2.2), (0.0, 1.5, 0.0), 48), ((-0.9, 1.4, 2.0), (0.0, 1.5, 0.0), 46)),
 (5, None, 'fire', ((0.25, 1.7, 1.3), (0.0, 1.62, 0.4), 42), ((0.25, 1.7, 1.15), (0.0, 1.62, 0.4), 38)),
 (6, None, 'garden', ((0.0, 2.4, 6.5), (0.0, 1.0, 0.0), 54), ((0.5, 2.2, 5.8), (0.0, 1.0, 0.0), 52)),
 (6, 'gardens', 'garden', ((-1.4, 3.2, 4.4), (-0.2, 0.9, -0.8), 50), ((-1.2, 3.0, 4.0), (-0.2, 0.9, -0.8), 48)),
 (7, None, 'grain', ((0.0, 1.9, 4.2), (0.2, 1.4, 0.0), 54), ((0.4, 1.85, 3.7), (0.2, 1.4, 0.0), 52)),
 (7, 'eat', 'grain', ((1.4, 1.5, 2.6), (0.6, 1.1, 0.0), 48), ((1.3, 1.5, 2.3), (0.6, 1.1, 0.0), 46)),
 (8, None, 'fire', ((1.0, 1.9, 4.0), (0.0, 1.3, 0.0), 54), ((0.8, 1.85, 3.6), (0.0, 1.3, 0.0), 52)),
 (9, None, 'fire', ((0.6, 1.6, 3.4), (0.0, 1.35, 0.0), 52), K1),
 (9, 'hoped', 'fire', K1, K0),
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
TOGA = (0.93, 0.9, 0.84); PURPLE = (0.45, 0.12, 0.45); LAUREL = (0.25, 0.6, 0.2); FLAME = (1.0, 0.45, 0.05); STONE = (0.78, 0.74, 0.66)
ROOF = (0.7, 0.25, 0.12); SEA = (0.1, 0.38, 0.62); SAND = (0.9, 0.8, 0.58); GRASS = (0.3, 0.6, 0.25); SACK = (0.82, 0.7, 0.48); FIDDLE = (0.62, 0.3, 0.1)
BGS = dict(fire=(0.45, 0.14, 0.06), villa=(0.55, 0.75, 0.95), desk=(0.22, 0.18, 0.16), instr=(0.2, 0.2, 0.28), garden=(0.6, 0.82, 0.98), grain=(0.95, 0.85, 0.65))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 6.0)
FOG = (18.0, 70.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_X = wt(3, 'not')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def check(r, I, p, u, s=1.0):
    if u <= 0.01: return
    I.append(it(r, 'box', M(T(*p), S(s*u), T(-0.25, -0.1, 0), RZ(-0.785), S(0.45, 0.14, 0.06)), (0.2, 0.9, 0.35), emis=0.6))
    I.append(it(r, 'box', M(T(*p), S(s*u), T(0.18, 0.12, 0), RZ(0.9), S(0.95, 0.14, 0.06)), (0.2, 0.9, 0.35), emis=0.6))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def fiddle(r, I, Pm, t, bow=True):
    """violin: two flat body lobes + neck + scroll, local origin at the body centre, neck along +y"""
    I.append(it(r, 'sph', M(Pm, T(0, -0.1, 0), S(0.16, 0.13, 0.05)), FIDDLE, spec=1.4))
    I.append(it(r, 'sph', M(Pm, T(0, 0.1, 0), S(0.13, 0.11, 0.05)), FIDDLE, spec=1.4))
    I.append(it(r, 'box', M(Pm, T(0, 0.33, 0.01), S(0.04, 0.3, 0.03)), (0.12, 0.08, 0.05)))
    I.append(it(r, 'sph', M(Pm, T(0, 0.5, 0.0), S(0.035)), (0.12, 0.08, 0.05)))
    for sx in (-1, 1): I.append(it(r, 'box', M(Pm, T(sx*0.05, 0.0, 0.05), S(0.012, 0.09, 0.01)), BLACK))
    if bow:
        a = 0.25*math.sin(t*9)
        I.append(it(r, 'box', M(Pm, T(0.05, 0.0, 0.1), RZ(1.2 + a), S(0.015, 0.7, 0.015)), (0.3, 0.2, 0.1)))
def nero(r, I, t, Pm, jaw=0.0, cheer=False, arms=0.0, hands=None, eyes=None):
    person(r, I, Pm, t, coat=TOGA, legs=TOGA, hair=(0.45, 0.25, 0.1), skirt=True, wide=1.25, jaw=jaw, cheer=cheer, arms=arms, hands=hands, eyes=eyes)
    I.append(it(r, 'box', M(Pm, RX(-0.25*jaw), T(0.0, 1.15, 0.2), RZ(0.6), S(0.12, 0.75, 0.04)), PURPLE))   # purple sash
    for j in range(9):        # laurel wreath of little leaves
        a = j*0.7 - 2.8
        I.append(it(r, 'sph', M(Pm, RX(-0.25*jaw), T(0.17*math.sin(a), 1.75, 0.17*math.cos(a)), S(0.05, 0.03, 0.03)), LAUREL))
def house(r, I, x, z, w=1.2, h=1.3, d=1.0):
    box(r, I, (x, h/2, z), (w, h, d), STONE)
    for sx in (-1, 1): I.append(it(r, 'box', M(T(x + sx*w*0.25, h + 0.18, z), RZ(-sx*0.5), S(w*0.6, 0.08, d*1.05)), ROOF))
    box(r, I, (x, h*0.45, z + d/2 + 0.01), (0.25, 0.4, 0.02), (0.2, 0.08, 0.03), emis=0.0)
def flames(r, I, x, y, z, t, s=1.0, seed=0):
    for j in range(4):
        a = RNG[300 + seed*7 + j]; f = 0.75 + 0.35*math.sin(t*13 + j*1.7 + seed)
        p = (x + (a[0] - .5)*0.8*s, y, z + (a[1] - .5)*0.5*s)
        I.append(it(r, 'cone', M(T(*p), S(0.22*s, 0.9*s*f, 0.22*s)), FLAME if j % 2 else (1.0, 0.8, 0.2), emis=1.4))
def fire(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), (0.25, 0.2, 0.18), spec=0.2)
    for k, (x, z, h) in enumerate(((-2.6, -2.2, 1.6), (-1.0, -3.0, 2.2), (0.8, -2.6, 1.4), (2.6, -2.0, 1.9), (-3.4, -4.6, 2.4), (3.6, -4.2, 2.0), (0.0, -5.4, 2.8))):
        house(r, I, x, z, h=h); flames(r, I, x, h + 0.25, z, t, 1.1, k)
    box(r, I, (0, 0.15, 0.2), (1.6, 0.3, 1.2), (0.45, 0.3, 0.18))       # little stage
    Pm = M(T(0, 0.3, 0.3), RY(0.25*math.sin(t*1.3)))
    if s == 4:      # party: cheering, jumping
        nero(r, I, t, M(T(0, 0.3 + 0.08*abs(math.sin(t*7)), 0.3)), cheer=True, jaw=0.9)
        return
    hands = (wp(Pm, (-0.18, 1.48, 0.28)), wp(Pm, (0.25 + 0.12*math.sin(t*9), 1.32, 0.32)))
    nero(r, I, t, Pm, hands=hands, jaw=1.6 if s == 5 else 0.5)
    fiddle(r, I, M(Pm, T(-0.12, 1.42, 0.26), RZ(0.9), RX(-0.3)), t)
def villa(r, I, t, s):
    box(r, I, (0, -0.05, 0), (60, 0.1, 50), SEA, spec=1.6)
    I.append(it(r, 'sph', M(T(0.5, -0.4, 0.5), S(5.0, 0.6, 3.5)), SAND))
    box(r, I, (-1.6, 0.9, -1.2), (2.6, 1.6, 1.4), WHITE); box(r, I, (-1.6, 1.78, -1.2), (2.9, 0.16, 1.7), ROOF)
    for k in range(4): cyl(r, I, (-2.7 + 0.72*k, 0.1, -0.35), (-2.7 + 0.72*k, 1.7, -0.35), 0.08, WHITE)
    box(r, I, (0.6, 0.35, 0.3), (1.2, 0.3, 0.5), (0.6, 0.15, 0.15))                       # couch
    nero(r, I, t, M(T(0.6, 0.15, 0.7), RY(-0.5)), arms=0.4)
    cyl(r, I, (0.95, 1.0, 1.0), (0.95, 1.18, 1.0), 0.05, GOLD, spec=2.0)                   # cup
    for j in range(12):                     # far smoke column over Rome on the horizon
        u = ((t*0.25 + j/12) % 1)
        sph(r, I, (-3.0 + 0.6*math.sin(j + t*0.5), 0.3 + 4.0*u, -10.0), 0.4 + 0.8*u, (0.25, 0.22, 0.22))
    sph(r, I, (-3.0, 0.2, -10.0), (1.5, 0.35, 0.6), FLAME, emis=1.5)
    for k in range(8): box(r, I, (-0.3 - 0.35*k, 0.03, -1.0 - 1.1*k), (0.12, 0.02, 0.5), (0.95, 0.9, 0.6), emis=0.2)
def writer(r, I, t, x, face, jaw):
    person(r, I, M(T(x, 0, 0.4), RY(face)), t, coat=(0.55, 0.12, 0.12), legs=(0.55, 0.12, 0.12), hair=(0.2, 0.15, 0.1), skirt=True,
           beard=(0.3, 0.25, 0.2), jaw=jaw, arms=0.6, seed=int(x*10))
def desk(r, I, t, s):
    room(r, I, (0.45, 0.32, 0.22), (0.3, 0.2, 0.12))
    box(r, I, (0, 0.4, -0.2), (2.6, 0.8, 1.0), DKWOOD)
    for k in range(5): I.append(it(r, 'cyl', M(T(-0.9 + 0.45*k, 0.88, -0.3), RZ(math.pi/2), S(0.07, 0.35, 0.07)), CREAM))
    u = ss(wt(2, 'spread') - 0.1, wt(2, 'spread') + 0.4, t)
    box(r, I, (0, 0.82, 0.05), (0.7, 0.01, 0.1 + 0.6*u), CREAM, emis=0.2)        # scroll unrolls
    fiddle(r, I, M(T(0, 0.86, 0.1 + 0.15*u), RX(-math.pi/2), S(0.9*u + 0.01)), t, bow=False)    # they draw the fiddle on it
    writer(r, I, t, -1.0, 0.4, 1.2 if t > wt(2, 'hated') else 0.3)
    writer(r, I, t, 1.0, -0.4, 1.2 if t > wt(2, 'hated') else 0.3)
def instr(r, I, t, s):
    room(r, I, (0.3, 0.3, 0.4), (0.25, 0.25, 0.3))
    cyl(r, I, (0, 0, 0), (0, 0.8, 0), 0.3, STONE, spec=0.4)
    fall = ss(wt(3, 'thousand'), wt(3, 'thousand') + 0.5, t)
    fiddle(r, I, M(T(0, 1.25 - 0.8*fall, 0), RY(t*1.5), RZ(1.4*fall), S(1.6)), t, bow=False)
    redx(r, I, (0, 1.25, 0.5), pop(t, T_X), 0.45)
def tree(r, I, x, z, h=2.2):
    cyl(r, I, (x, 0, z), (x, h*0.6, z), 0.12, WOOD); I.append(it(r, 'ico', M(T(x, h*0.8, z), S(0.7, 0.6, 0.7)), (0.2, 0.5, 0.2)))
def garden(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), GRASS, spec=0.2)
    for x, z in ((-3, -2.5), (3.2, -2.2), (-4.5, -0.5), (4.5, -0.3), (0, -4)): tree(r, I, x, z)
    for k, (x, z) in enumerate(((-1.4, -0.8), (0.2, -1.4), (1.6, -0.7))):
        I.append(it(r, 'cone', M(T(x, 0, z), S(0.7, 1.1, 0.7)), WHITE if k % 2 == 0 else CREAM, spec=0.3))
    for j in range(6):          # families walking in
        a = RNG[1300 + j]; u = cl((t - st(6))/2.6)
        x = -3.5 + j*0.9 + 0.0; z = 2.2 - 1.6*u + 0.3*a[0]
        if j % 3 == 2: kid(r, I, M(T(x, 0, z), RY(math.pi)), t, coat=(0.3 + 0.4*a[1], 0.3, 0.5), arms=0.3, seed=j)
        else: person(r, I, M(T(x, 0, z), RY(math.pi + 0.3*(a[2] - .5))), t, coat=(0.35, 0.3 + 0.3*a[1], 0.25), skirt=j % 2 == 0, arms=0.2, seed=j)
    nero(r, I, t, M(T(0.4, 0, 0.9)), cheer=True, jaw=0.6)
    check(r, I, (-0.6, 2.4, 0.2), pop(t, wt(6, 'homeless')), 0.6)
def grain(r, I, t, s):
    box(r, I, (0, -0.05, 0), (40, 0.1, 30), SAND, spec=0.2)
    box(r, I, (0, 0.9, -1.8), (4.5, 1.8, 0.3), STONE)
    for k in range(3):
        for j in range(4 - k):
            I.append(it(r, 'rb', M(T(-0.9 + 0.55*j + 0.27*k, 0.3 + 0.48*k, -0.9), S(0.28, 0.25, 0.22)), SACK))
    box(r, I, (0.9, 2.25, -1.55), (1.1, 0.9, 0.08), DKWOOD)
    d = pop(t, wt(7, 'cut'))
    if d > 0:
        cyl(r, I, (0.9, 2.6, -1.45), (0.9, 2.6 - 0.4*d, -1.45), 0.07, (0.2, 0.9, 0.35), emis=0.6)
        spike(r, I, (0.9, 2.6 - 0.4*d, -1.45), (0.9, 2.2 - 0.45*d, -1.45), 0.18, (0.2, 0.9, 0.35), emis=0.6)
    for j in range(3):
        happy = t > wt(7, 'eat')
        person(r, I, M(T(-0.8 + 0.9*j, 0, 0.5), RY(math.pi*0.0 + 0.3*(j - 1))), t, coat=(0.4, 0.3 + 0.15*j, 0.25), cheer=happy, jaw=0.8 if happy else 0.2, seed=j)
SETF = dict(fire=fire, villa=villa, desk=desk, instr=instr, garden=garden, grain=grain)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'fire':
        for j in range(140):
            a = RNG[1500 + j]; u = (t*(0.5 + 0.4*a[3]) + a[0]) % 1
            x = (a[1] - .5)*8; z = -2.0 - a[2]*3.5
            out.append([x + 0.3*math.sin(t*2 + j), 1.6 + 3.0*u, z, 0.05*(1 - u) + 0.01, 1.0, 0.55 + 0.4*(1 - u), 0.15])
    burst(out, t, T_X, (0, 1.25, 0.5), 3600, 90, (0.95, 0.2, 0.15))
    burst(out, t, T_NOPE, (0.0, 1.8, 0.8), 3700, 130, (0.3, 1.0, 0.5))
    burst(out, t, wt(7, 'eat'), (0.0, 1.8, 0.5), 3400, 60, (1.0, 0.85, 0.3), sp=1.8, r=0.04)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(fiddle_i=np.array([0.0, 1.25, 0.0]), fiddle=np.array([-0.12, 1.72, 0.56]), nero=np.array([0.0, 2.05, 0.3]), smoke=np.array([-3.0, 2.5, -10.0]),
                scroll=np.array([0.0, 0.84, 0.4]), tents=np.array([0.2, 1.0, -1.4]), sacks=np.array([-0.3, 1.2, -0.9]))
IMPACTS = [(0.05, 1.0), (wt(0, 'nero'), 0.7), (wt(1, '35'), 1.0), (wt(1, 'rome'), 0.7), (wt(2, 'hated'), 0.8), (wt(2, 'spread'), 0.7),
           (T_X, 1.0), (wt(3, 'thousand'), 0.7), (wt(4, 'partied'), 0.8), (T_RIGHT, 1.0), (T_NOPE, 1.0), (wt(6, 'homeless'), 0.7),
           (wt(7, 'cut'), 0.8), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, '35'), T_X, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
