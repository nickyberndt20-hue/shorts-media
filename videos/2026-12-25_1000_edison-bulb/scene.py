"""Edison didn't invent the light bulb (history myth, brand TLTY 2i). Sets: lab, timeline, england, sneak, filaments, court.
Edison = generic low-poly 1870s inventor (dark suit, grey hair, no likeness); Swan = generic bearded Victorian (no likeness).
Hidden loop detail: in the first shot a second, older bulb already glows on the shelf behind him (Swan's); the England beat explains it."""
import kit
from kit import *
LAB0 = ((0.6, 1.7, 3.6), (0.0, 1.55, 0.0), 52)
LAB1 = ((0.5, 1.75, 3.2), (0.0, 1.6, 0.0), 50)
SPEC = [
 (0, None, 'lab', LAB0, LAB1),
 (0, 'light', 'lab', ((0.3, 2.0, 2.0), (0.25, 1.95, 0.0), 50), ((0.28, 2.0, 1.75), (0.25, 1.95, 0.0), 48)),
 (1, None, 'lab', ((1.4, 1.6, 3.2), (0.1, 1.5, 0.0), 54), ((1.2, 1.6, 2.8), (0.1, 1.5, 0.0), 52)),
 (1, 'invent', 'lab', ((0.4, 1.9, 1.9), (0.25, 1.9, 0.0), 50), ((0.35, 1.9, 1.6), (0.25, 1.9, 0.0), 48)),
 (2, None, 'timeline', ((0.0, 2.2, 7.5), (0.0, 1.0, 0.0), 54), ((0.6, 2.0, 6.6), (0.0, 1.0, 0.0), 54)),
 (2, 'decades', 'timeline', ((-2.8, 1.6, 4.2), (-1.5, 1.0, 0.0), 54), ((-1.8, 1.5, 4.0), (-0.5, 1.0, 0.0), 54)),
 (3, None, 'england', ((1.2, 1.9, 6.0), (0.0, 1.6, 0.0), 56), ((1.0, 1.8, 5.2), (0.0, 1.5, 0.0), 56)),
 (3, 'swan', 'england', ((0.8, 1.6, 3.0), (0.2, 1.5, 0.6), 54), ((0.7, 1.6, 2.6), (0.2, 1.5, 0.6), 52)),
 (3, 'glowed', 'england', ((0.3, 1.9, 2.3), (0.45, 1.75, 0.6), 50), ((0.3, 1.9, 2.0), (0.45, 1.75, 0.6), 48)),
 (4, None, 'sneak', ((0.0, 1.7, 4.6), (0.0, 1.3, 0.0), 56), ((0.0, 1.6, 4.0), (0.0, 1.3, 0.0), 54)),
 (4, 'stole', 'sneak', ((-1.2, 1.5, 3.0), (-0.2, 1.4, 0.0), 54), ((-1.0, 1.5, 2.6), (-0.2, 1.4, 0.0), 52)),
 (5, None, 'sneak', ((1.0, 1.58, 0.9), (0.0, 1.42, 0.2), 44), ((0.88, 1.58, 0.82), (0.0, 1.42, 0.2), 40)),
 (6, None, 'filaments', ((0.0, 2.4, 6.2), (0.0, 1.2, 0.0), 56), ((0.0, 2.2, 5.4), (0.0, 1.2, 0.0), 56)),
 (6, 'sixteen', 'filaments', ((2.4, 1.8, 4.2), (0.3, 1.1, 0.0), 54), ((2.0, 1.7, 3.7), (0.3, 1.1, 0.0), 52)),
 (6, 'last', 'filaments', ((0.3, 1.55, 0.2), (-0.2, 1.42, -1.5), 46), ((0.25, 1.52, -0.1), (-0.2, 1.42, -1.5), 44)),
 (7, None, 'court', ((0.0, 1.9, 5.0), (0.0, 1.3, 0.0), 56), ((0.0, 1.8, 4.4), (0.0, 1.3, 0.0), 54)),
 (7, 'partners', 'court', ((0.9, 1.8, 3.2), (0.0, 1.5, 0.0), 54), ((0.8, 1.8, 2.8), (0.0, 1.55, 0.0), 52)),
 (8, None, 'lab', ((1.2, 1.7, 3.9), (0.0, 1.5, 0.0), 56), ((1.0, 1.7, 3.5), (0.0, 1.5, 0.0), 54)),
 (9, None, 'lab', ((0.8, 1.7, 3.9), (0.0, 1.55, 0.0), 56), LAB1),
 (9, 'hoped', 'lab', LAB1, LAB0),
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
SUIT = (0.16, 0.16, 0.2); GREYH = (0.78, 0.78, 0.76); SWANC = (0.35, 0.25, 0.18); BEARD = (0.55, 0.42, 0.3)
FLOOR = (0.45, 0.3, 0.18); WALL = (0.55, 0.42, 0.3); STONE = (0.72, 0.66, 0.55); ROOF = (0.35, 0.2, 0.18)
GLOW = (1.0, 0.85, 0.45); GLASS = (0.85, 0.92, 1.0); BRASS = (0.8, 0.62, 0.25)
BGS = dict(lab=(0.12, 0.08, 0.06), timeline=(0.06, 0.06, 0.12), england=(0.08, 0.1, 0.22), sneak=(0.1, 0.08, 0.14),
           filaments=(0.05, 0.05, 0.08), court=(0.25, 0.18, 0.12))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (16.0, 60.0)
T_NOPE = wt(6, 'nope'); T_INV = wt(1, 'invent'); T_GLOW = wt(3, 'glowed'); T_STOLE = wt(4, 'stole')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def bulb(r, I, p, s=1.0, on=1.0, flick=0.0, t=0.0):
    """pear-shaped bulb, base at p (screw base down), glass alpha, glowing filament."""
    p = np.asarray(p, float)
    cyl(r, I, p, p + np.array([0, 0.12*s, 0]), 0.055*s, BRASS, spec=1.4)
    for k in range(3): cyl(r, I, p + np.array([0, 0.02*s + 0.035*k*s, 0]), p + np.array([0, 0.035*s + 0.035*k*s, 0]), 0.06*s, (0.6, 0.45, 0.2))
    g_ = on*(1 - flick*(0.5 + 0.5*math.sin(t*47)))
    c = p + np.array([0, 0.27*s, 0])
    cyl(r, I, p + np.array([-0.03*s, 0.12*s, 0]), c + np.array([-0.04*s, 0.02*s, 0]), 0.006*s, GREY)
    cyl(r, I, p + np.array([0.03*s, 0.12*s, 0]), c + np.array([0.04*s, 0.02*s, 0]), 0.006*s, GREY)
    for k in range(4):
        a0 = -0.04 + 0.02*k; cyl(r, I, c + np.array([a0*s, 0.02*s, 0]), c + np.array([(a0 + 0.02)*s, 0.06*s*(1 if k % 2 == 0 else 0.4), 0]), 0.008*s, mix((0.4, 0.3, 0.2), GLOW, g_), emis=1.6*g_)
    I.append(it(r, 'sph', M(T(*(c + np.array([0, 0.03*s, 0]))), S(0.16*s, 0.19*s, 0.16*s)), mix((0.7, 0.75, 0.8), GLOW, 0.8*g_), alpha=0.35 + 0.25*g_, emis=0.9*g_, spec=1.6, order=5))
    if g_ > 0.05: I.append(it(r, 'sph', M(T(*(c + np.array([0, 0.03*s, 0]))), S(0.3*s*g_)), GLOW, alpha=0.12*g_, emis=1.0, order=6))
def edison(r, I, t, x=0.0, z=0.0, face=0.0, jaw=0.0, cheer=False, look=0.0, hands=None, arms=0.0, walk=0.0, lean=0.0):
    P = M(T(x, 0.0, z), RY(face))
    person(r, I, P, t, coat=SUIT, legs=SUIT, hair=GREYH, jaw=jaw, cheer=cheer, hands=hands, arms=arms, seed=walk, lean=lean + look)
    box(r, I, wp(P, (0, 1.4, 0.18)), (0.16, 0.05, 0.04), WHITE, rot=RY(face)); box(r, I, wp(P, (0, 1.36, 0.2)), (0.07, 0.04, 0.03), BLACK, rot=RY(face))
def swan(r, I, t, x=0.0, z=0.0, face=0.0, jaw=0.0, cheer=False, hands=None, arms=0.0):
    P = M(T(x, 0.0, z), RY(face))
    person(r, I, P, t, coat=SWANC, legs=(0.25, 0.2, 0.16), hair=BEARD, beard=BEARD, jaw=jaw, cheer=cheer, hands=hands, arms=arms, seed=2)
def lab_room(r, I, t):
    room(r, I, WALL, FLOOR, z=-1.6)
    box(r, I, (-1.2, 1.6, -1.35), (1.6, 0.06, 0.4), DKWOOD)                     # shelf
    for k, x in enumerate((-1.7, -1.4, -1.0)): box(r, I, (x, 1.78, -1.35), (0.12, 0.3, 0.12), (0.3, 0.45 + 0.1*k, 0.6), alpha=0.6, spec=1.5)
    bulb(r, I, (-0.6, 1.63, -1.35), 0.55, on=0.9, t=t)                           # hidden loop detail: Swan's older bulb
    box(r, I, (0.4, 0.9, -0.2), (1.8, 0.08, 0.9), WOOD); [box(r, I, (0.4 + sx*0.8, 0.45, -0.2 + sz*0.35), (0.08, 0.9, 0.08), DKWOOD) for sx in (-1, 1) for sz in (-1, 1)]
def lab(r, I, t, s):
    lab_room(r, I, t)
    if s == 0:
        edison(r, I, t, x=-0.35, z=0.25, cheer=t > wt(0, 'light'), jaw=0.6)
        bulb(r, I, (0.25, 1.55, 0.0), 1.6, on=1.0, t=t)
        box(r, I, (0.25, 1.5, 0.0), (0.3, 0.06, 0.3), BRASS, spec=1.2); box(r, I, (0.25, 1.2, 0.0), (0.2, 0.6, 0.2), DKWOOD)
    elif s == 1:
        u = pop(t, T_INV)
        edison(r, I, t, x=-0.35, z=0.25, jaw=1.4 if t > T_INV else 0.6, cheer=t < T_INV)
        bulb(r, I, (0.25, 1.55, 0.0), 1.6, on=1.0 - 0.9*cl((t - T_INV)/0.15), flick=0.6, t=t)
        box(r, I, (0.25, 1.5, 0.0), (0.3, 0.06, 0.3), BRASS, spec=1.2); box(r, I, (0.25, 1.2, 0.0), (0.2, 0.6, 0.2), DKWOOD)
        redx(r, I, (0.25, 2.0, 0.4), u, 0.45)
    elif s == 8:
        edison(r, I, t, x=-0.35, z=0.25, arms=1.0, jaw=0.8)
        bulb(r, I, (0.25, 1.55, 0.0), 1.6, on=1.0, t=t); box(r, I, (0.25, 1.2, 0.0), (0.2, 0.6, 0.2), DKWOOD)
    else:
        edison(r, I, t, x=-0.35, z=0.25, cheer=t < wt(9, 'hoped'), jaw=0.6)
        bulb(r, I, (0.25, 1.55, 0.0), 1.6, on=1.0, t=t)
        box(r, I, (0.25, 1.5, 0.0), (0.3, 0.06, 0.3), BRASS, spec=1.2); box(r, I, (0.25, 1.2, 0.0), (0.2, 0.6, 0.2), DKWOOD)
YEARS = (-3.0, -1.6, -0.2, 1.4)
def timeline(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.12, 0.12, 0.2), spec=0.3)
    box(r, I, (0, 0.03, 0.9), (8.0, 0.04, 0.1), GOLD, emis=0.3)
    for k, x in enumerate(YEARS):
        box(r, I, (x, 0.08, 0.9), (0.06, 0.1, 0.3), GOLD, emis=0.4)
        cyl(r, I, (x, 0, 0), (x, 0.9, 0), 0.05, GREY)
        on = pop(t, st(2) + 0.25 + 0.42*k, 0.2)
        bulb(r, I, (x, 0.9, 0), 1.2, on=on, flick=0.3 if k < 3 else 0.0, t=t + k)
    edison(r, I, t, x=3.0, z=0.3, face=-0.6, jaw=1.2 if t > wt(2, 'decades') else 0.4)
def england(r, I, t, s):
    box(r, I, (0, -0.05, 0), (16, 0.1, 12), (0.25, 0.4, 0.22), spec=0.1)
    box(r, I, (0, 1.3, -1.8), (3.6, 2.6, 1.6), STONE, spec=0.2)
    I.append(it(r, 'box', M(T(0, 2.9, -1.8), RZ(0.785), S(1.85, 1.85, 1.7)), ROOF))
    lit = pop(t, T_GLOW, 0.3)
    for x in (-1.1, 1.1):
        for y in (0.9, 2.0): box(r, I, (x, y, -0.99), (0.5, 0.5, 0.04), mix((0.15, 0.17, 0.25), GLOW, lit), emis=0.9*lit)
    box(r, I, (0, 0.6, -0.99), (0.6, 1.2, 0.05), DKWOOD)
    for j in range(5): box(r, I, (-3 + 1.5*j, 0.35, 1.8), (0.08, 0.7, 0.08), DKWOOD)
    swan(r, I, t, x=-0.2, z=0.6, face=0.3, jaw=1.0 if t > T_GLOW else 0.3, hands=[None, (0.4, 1.45, 0.75)])
    bulb(r, I, (0.42, 1.48, 0.62), 0.9, on=0.15 + 0.85*lit, flick=0.15, t=t)
def sneak(r, I, t, s):
    room(r, I, (0.25, 0.22, 0.32), (0.3, 0.25, 0.2), z=-1.8)
    box(r, I, (0.9, 0.85, -0.4), (0.9, 0.06, 0.6), WOOD); box(r, I, (0.9, 0.42, -0.4), (0.12, 0.84, 0.12), DKWOOD)
    took = t > T_STOLE + 0.1
    if s == 4:
        u = ss(st(4), T_STOLE, t)
        edison(r, I, t, x=-1.6 + 1.6*u, z=0.2, face=1.0, lean=0.35, walk=1, arms=0.4,
               hands=[None, (0.45, 1.05, -0.3)] if took else None, jaw=0.4)
        bp = (0.45, 1.0, -0.3) if took else (0.9, 0.88, -0.4)
        bulb(r, I, bp, 0.9, on=1.0, t=t)
        if took: redx(r, I, (0.9, 1.25, -0.2), 0.0)
    else:
        edison(r, I, t, x=0.0, z=0.2, face=1.0, lean=0.2, jaw=1.6, hands=[None, (0.45, 1.05, -0.3)])
        bulb(r, I, (0.45, 1.0, -0.3), 0.9, on=1.0, t=t)
def filaments(r, I, t, s):
    room(r, I, (0.2, 0.18, 0.16), (0.3, 0.22, 0.15), z=-2.5)
    for row in range(3):
        box(r, I, (0, 0.6 + 0.6*row, -1.8 + 0.3*row), (5.2, 0.06, 0.35), DKWOOD)
        for k in range(12):
            x = -2.4 + 0.44*k; idx = row*12 + k; a = RNG[1200 + idx]
            t_on = st(6) + 0.15 + 0.06*idx; t_off = t_on + 0.25 + 0.4*a[0]
            on = 1.0 if t_on < t < t_off else 0.0
            if t > wt(6, 'last') and idx == 17: on = 1.0
            bulb(r, I, (x, 0.63 + 0.6*row, -1.8 + 0.3*row), 0.6*(1 + 0.25*pop(t, wt(6, 'last'))*(idx == 17)), on=on, t=t + idx)
    for (x, f) in ((-1.4, 0.4), (1.4, -0.4)):
        P = M(T(x, 0, 0.5), RY(f)); person(r, I, P, t, coat=(0.45, 0.4, 0.35), legs=(0.2, 0.2, 0.22), hair=(0.25, 0.18, 0.1), arms=0.7, jaw=0.5, seed=x)
    edison(r, I, t, x=0.0, z=0.9, jaw=1.4 if t > wt(6, 'last') else 0.4, cheer=t > wt(6, 'last'))
def court(r, I, t, s):
    room(r, I, (0.55, 0.4, 0.28), (0.35, 0.22, 0.12), z=-2.0)
    box(r, I, (0, 0.7, -1.2), (2.4, 1.4, 0.7), DKWOOD); box(r, I, (0, 1.45, -1.2), (2.6, 0.1, 0.8), WOOD)
    P = M(T(0, 0.55, -1.6)); person(r, I, P, t, coat=BLACK, legs=BLACK, hair=WHITE, jaw=0.3)
    hit = wt(7, 'sued'); gp = (0.6, 1.75 - 0.25*max(0, math.sin(min(1, (t - hit)*5)*math.pi)) if t > hit else 1.75, -1.0)
    cyl(r, I, gp, (gp[0] + 0.25, gp[1] + 0.05, gp[2]), 0.07, WOOD); cyl(r, I, (gp[0] + 0.12, gp[1], gp[2]), (gp[0] + 0.12, gp[1] - 0.3, gp[2]), 0.02, WOOD)
    pt = wt(7, 'partners'); u = ss(pt - 0.1, pt + 0.3, t)
    xe = -1.2 + 0.85*u; xs = 1.2 - 0.85*u
    hm = ((xe + xs)/2, 1.1, 0.75)
    edison(r, I, t, x=xe, z=0.6, face=0.9, jaw=1.2 if hit < t < pt else 0.6, hands=[None, hm] if u > 0.6 else None, arms=0.8 if u < 0.1 and t > hit else 0)
    swan(r, I, t, x=xs, z=0.6, face=-0.9, jaw=1.2 if hit < t < pt else 0.6, hands=[hm, None] if u > 0.6 else None, arms=0.8 if u < 0.1 and t > hit else 0)
    if u > 0.05: bulb(r, I, (0, 2.0, 0.6), 1.1, on=u, t=t)
SETF = dict(lab=lab, timeline=timeline, england=england, sneak=sneak, filaments=filaments, court=court)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('lab', 'filaments', 'court'):
        for j in range(30): a = RNG[900 + j]; u = (t*0.08 + a[0]) % 1; out.append([-2.5 + 5*a[1], 0.3 + 2.6*u, -1 + 2*a[2], 0.015, 1.0, 0.85, 0.5])
    if s_ == 'england':
        for j in range(60): a = RNG[700 + j]; out.append([(a[0] - .5)*16, 4 + 4*a[1], -8 - 4*a[2], 0.03, 1, 1, 1])
    burst(out, t, T_INV, (0.25, 2.0, 0.4), 3600, 90, (0.95, 0.2, 0.15))
    burst(out, t, T_GLOW, (0.45, 1.75, 0.62), 3500, 60, (1.0, 0.9, 0.4), sp=1.4, r=0.03)
    burst(out, t, T_NOPE, (0.0, 1.4, 0.8), 3700, 130, (0.3, 1.0, 0.5))
    burst(out, t, wt(7, 'partners'), (0.0, 2.1, 0.6), 3300, 80, (1.0, 0.85, 0.3), sp=1.6, r=0.04)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(bulb=np.array([0.25, 1.85, 0.0]), swanbulb=np.array([0.42, 1.8, 0.62]), house=np.array([0.0, 2.6, -1.0]),
                first=np.array([YEARS[0], 1.2, 0.0]), edison_tl=np.array([3.0, 1.8, 0.3]), shelf=np.array([-0.6, 1.9, -1.35]),
                stolen=np.array([0.45, 1.3, -0.3]), lastbulb=np.array([-0.2, 1.5, -1.5]), gavel=np.array([0.7, 1.75, -1.0]))
IMPACTS = [(0.05, 1.0), (wt(0, 'light'), 0.6), (T_INV, 1.0), (wt(2, 'decades'), 0.7), (wt(3, 'swan'), 0.6), (T_GLOW, 0.9),
           (T_STOLE, 0.8), (wt(5, 0), 1.0), (T_NOPE, 1.0), (wt(6, 'sixteen'), 0.7), (wt(6, 'last'), 0.8),
           (wt(7, 'sued'), 1.0), (wt(7, 'partners'), 0.8), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_INV, T_STOLE, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
