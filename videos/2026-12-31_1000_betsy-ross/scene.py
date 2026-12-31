"""School lied to you about Betsy Ross: there is no proof she made the first flag. Her grandson William Canby first told the story in 1870,
almost 100 years later. Francis Hopkinson (a signer of the Declaration) billed the government for designing the flag (1780) and asked for a
cask of wine; it was never paid.
Sets: room (colonial sewing room, seamstress with the stars-and-stripes on a stand), hall (1870 lecture, grandson at a podium, audience),
desk (Hopkinson writes the bill, wine cask next to the desk).
Hidden loop detail: in the first shot the flag on the stand has no needle thread / the stitching never finishes (red X lands on it in s1)."""
import kit
from kit import *
K0 = ((2.6, 1.9, 4.6), (0.2, 1.25, 0.0), 54)
K1 = ((2.3, 1.85, 4.1), (0.2, 1.25, 0.0), 52)
SPEC = [
 (0, None, 'room', K0, K1),
 (0, 'about', 'room', ((0.6, 1.5, 2.6), (0.6, 1.35, -0.3), 50), ((0.6, 1.5, 2.3), (0.6, 1.35, -0.3), 48)),
 (1, None, 'room', ((-1.8, 1.7, 3.6), (0.2, 1.3, -0.2), 54), ((-1.6, 1.7, 3.2), (0.2, 1.3, -0.2), 52)),
 (1, 'made', 'room', ((1.4, 1.4, 2.0), (0.6, 1.3, -0.3), 50), ((1.3, 1.4, 1.8), (0.6, 1.3, -0.3), 46)),
 (2, None, 'hall', ((0.8, 1.8, 4.6), (0.0, 1.5, -0.2), 54), ((0.7, 1.8, 4.1), (0.0, 1.5, -0.2), 52)),
 (2, 'story', 'hall', ((0.5, 1.75, 1.7), (0.0, 1.6, -0.4), 48), ((0.45, 1.72, 1.5), (0.0, 1.6, -0.4), 44)),
 (3, None, 'hall', ((-2.6, 2.6, 5.4), (0.0, 1.4, -0.5), 58), ((-2.3, 2.5, 4.9), (0.0, 1.4, -0.5), 56)),
 (4, None, 'room', ((-2.4, 1.3, 3.0), (0.3, 1.3, -0.2), 54), ((-2.1, 1.35, 2.7), (0.3, 1.3, -0.2), 52)),
 (5, None, 'room', ((-0.4, 1.7, 1.6), (-0.6, 1.6, 0.2), 46), ((-0.4, 1.68, 1.45), (-0.6, 1.6, 0.2), 42)),
 (6, None, 'desk', ((1.8, 1.9, 3.4), (0.0, 1.0, -0.2), 54), ((1.6, 1.85, 3.0), (0.0, 1.0, -0.2), 52)),
 (6, 'bill', 'desk', ((1.5, 2.0, 1.5), (0.1, 0.95, -0.1), 50), ((1.35, 1.9, 1.35), (0.1, 0.95, -0.1), 48)),
 (7, None, 'desk', ((-2.0, 1.3, 2.8), (0.6, 0.7, 0.2), 54), ((-1.8, 1.25, 2.5), (0.6, 0.7, 0.2), 52)),
 (7, 'never', 'desk', ((0.9, 1.9, 2.2), (0.2, 0.9, 0.0), 52), ((0.8, 1.85, 2.0), (0.2, 0.9, 0.0), 48)),
 (8, None, 'room', ((-2.8, 2.2, 4.8), (0.1, 1.3, -0.2), 56), ((-2.5, 2.1, 4.3), (0.1, 1.3, -0.2), 54)),
 (9, None, 'room', ((3.0, 2.0, 5.3), (0.2, 1.25, 0.0), 56), K1),
 (9, 'hoped', 'room', K1, K0),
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
WALL = (0.62, 0.5, 0.36); FLOOR = (0.42, 0.27, 0.14); DRESS = (0.45, 0.2, 0.22); FBLUE = (0.1, 0.17, 0.5); FRED = (0.78, 0.1, 0.1)
BGS = dict(room=(0.2, 0.14, 0.1), hall=(0.15, 0.12, 0.1), desk=(0.18, 0.13, 0.09))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.14, 0.1))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 6.0)
FOG = (30.0, 120.0)
T_ZERO = wt(1, 'zero'); T_RIGHT = wt(5, 0); T_NOPE = wt(6, 'nope'); T_BILL = wt(6, 'bill'); T_WINE = wt(7, 'wine'); T_NEVER = wt(7, 'never')
T_1870 = wt(2, '1870')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
FC = np.array([0.6, 1.35, -0.3]); FW, FH = 1.5, 0.95
def flag(r, I, t, c=FC, sc=1.0, wave=0.03):
    for k in range(13):     # 13 stripes, slight wave
        y = c[1] + sc*(FH/2 - FH*(k + 0.5)/13)
        for j in range(4):
            x = c[0] + sc*(-FW/2 + FW*(j + 0.5)/4); z = c[2] + wave*math.sin(t*3 + j*1.3 + k*0.1)
            box(r, I, (x, y, z), (sc*FW/4 + 0.005, sc*FH/13 + 0.002, 0.015), FRED if k % 2 == 0 else WHITE, spec=0.2)
    cx, cy = c[0] + sc*(-FW/2 + 0.32), c[1] + sc*(FH/2 - 0.255)
    box(r, I, (cx, cy, c[2] + 0.015 + wave*math.sin(t*3 + 0.5)), (sc*0.64, sc*0.51, 0.02), FBLUE, spec=0.2)
    for k in range(13):     # circle of 13 stars
        a = k*2*math.pi/13
        sph(r, I, (cx + sc*0.17*math.cos(a), cy + sc*0.17*math.sin(a), c[2] + 0.04 + wave*math.sin(t*3 + 0.5)), (sc*0.028, sc*0.028, 0.01), WHITE, emis=0.6)

def lady(r, I, t, s, jaw=0.0):
    Pm = M(T(-0.55, 0, 0.1), RY(0.85))
    hx = 0.02 + 0.05*math.sin(t*8)
    person(r, I, Pm, t, coat=DRESS, legs=DRESS, hair=(0.35, 0.2, 0.1), skirt=True, jaw=jaw,
           hands=(np.array([-0.05 + hx, 1.2, -0.22]), np.array([-0.08, 1.05, -0.2])))
    I.append(it(r, 'sph', M(Pm, T(0, 1.79, -0.01), S(0.2, 0.08, 0.2)), WHITE))     # bonnet
    box(r, I, (0.02 + hx, 1.2, -0.22), (0.12, 0.006, 0.006), (0.8, 0.8, 0.85), spec=1.5)    # needle

def room_set(r, I, t, s):
    room(r, I, WALL, FLOOR, z=-1.8, mat=0)
    box(r, I, (-1.6, 1.2, -1.6), (1.2, 2.4, 0.3), (0.5, 0.38, 0.27))          # fireplace
    box(r, I, (-1.6, 0.5, -1.45), (0.6, 0.7, 0.05), (0.08, 0.05, 0.04))
    sph(r, I, (-1.6, 0.4, -1.4), (0.18, 0.12, 0.05), (1.0, 0.5, 0.1), emis=1.0 + 0.3*math.sin(t*11))
    box(r, I, (1.9, 1.6, -1.65), (0.9, 1.1, 0.05), (0.75, 0.85, 0.95), emis=0.6)  # window
    for x in (1.9,): box(r, I, (x, 1.6, -1.6), (0.04, 1.1, 0.04), DKWOOD); box(r, I, (1.9, 1.6, -1.6), (0.9, 0.04, 0.04), DKWOOD)
    for x in (FC[0] - FW/2 - 0.05, FC[0] + FW/2 + 0.05): cyl(r, I, (x, 0, FC[2]), (x, FC[1] + FH/2 + 0.1, FC[2]), 0.03, DKWOOD)   # stand
    flag(r, I, t)
    lady(r, I, t, s, jaw=0.7 if s == 5 else 0.0)
    box(r, I, (1.7, 0.4, 0.3), (0.6, 0.8, 0.5), WOOD)            # sewing table with cloth rolls
    for k, col in enumerate((FRED, WHITE, FBLUE)): cyl(r, I, (1.5 + 0.2*k, 0.86, 0.15), (1.5 + 0.2*k, 0.86, 0.45), 0.07, col)
    if s == 1: redx(r, I, FC + [0, 0, 0.15], pop(t, T_ZERO - 0.03), 0.6)
    if s == 5:   # question mark over her head
        q = np.array([-0.55, 2.25, 0.1]); I.append(it(r, 'ring', M(T(*q), S(0.13)), GOLD, emis=1.0)); sph(r, I, q - [0, 0.27, 0], 0.04, GOLD, emis=1.0)

def hall(r, I, t, s):
    room(r, I, (0.45, 0.3, 0.22), (0.3, 0.2, 0.12), z=-1.6)
    for x in (-2.0, 2.0): box(r, I, (x, 1.8, -1.45), (0.35, 3.6, 0.3), (0.55, 0.42, 0.3))     # pillars
    box(r, I, (0, 2.6, -1.45), (1.8, 0.7, 0.04), (0.5, 0.08, 0.08), emis=0.15)                  # red banner
    box(r, I, (0, 0.5, 0), (0.7, 1.0, 0.5), DKWOOD, spec=0.5)                                    # podium
    box(r, I, (0, 1.02, 0.05), (0.8, 0.05, 0.6), WOOD)
    Pm = M(T(0, 0, -0.45), RY(0.0))
    talk = 0.5 + 0.5*math.sin(t*16)
    person(r, I, Pm, t, coat=(0.12, 0.12, 0.14), legs=(0.12, 0.12, 0.14), hair=(0.4, 0.3, 0.2), beard=(0.4, 0.3, 0.2), jaw=0.4 + 0.3*talk,
           hands=(wp(Pm, (-0.35, 1.25 + 0.1*math.sin(t*6), 0.4)), wp(Pm, (0.35, 1.05, 0.45))))
    box(r, I, (0.1, 1.06, 0.1), (0.3, 0.01, 0.22), CREAM, emis=0.2)
    for j in range(7):      # audience seen from behind
        x = -2.1 + 0.7*j; z = 1.6 + 0.5*(j % 2)
        person(r, I, M(T(x, 0, z), RY(math.pi)), t, coat=((0.3, 0.2, 0.15), (0.15, 0.2, 0.3), (0.25, 0.25, 0.2))[j % 3], hat='bowler' if j % 3 == 1 else None, hatcol=BLACK)
    if s == 3:      # years spinning past
        u = ss(st(3), en(3), t)
        I.append(it(r, 'ring', M(T(0, 2.6, -1.3), RZ(-t*5), S(0.4 + 0.1*u)), GOLD, emis=0.9))

def desk(r, I, t, s):
    room(r, I, (0.5, 0.4, 0.3), (0.35, 0.22, 0.12), z=-1.6)
    box(r, I, (0, 0.75, 0), (1.4, 0.08, 0.8), DKWOOD)
    for x in (-0.62, 0.62): box(r, I, (x, 0.37, 0), (0.08, 0.74, 0.7), DKWOOD)
    box(r, I, (0.15, 0.8, 0.05), (0.42, 0.02, 0.55), CREAM, emis=0.25)          # the bill
    n = int(7*ss(st(6), wt(6, 'it') + 0.2, t)) if s == 6 else 7
    for k in range(n): box(r, I, (0.13, 0.815, -0.17 + 0.065*k), (0.3 - 0.05*(k % 3), 0.003, 0.012), BLACK)
    cyl(r, I, (-0.45, 0.79, -0.2), (-0.45, 1.0, -0.2), 0.035, CREAM); sph(r, I, (-0.45, 1.05, -0.2), (0.03, 0.06, 0.03), (1.0, 0.75, 0.2), emis=1.0)
    Pm = M(T(0.1, 0, -0.65), RY(0.0)); qx = 0.15 + 0.07*math.sin(t*9)
    person(r, I, Pm, t, coat=(0.2, 0.25, 0.4), legs=(0.7, 0.65, 0.55), hair=WHITE, lean=-0.2, jaw=0.6 if s == 7 and t > T_NEVER else 0.0,
           hands=(np.array([-0.2, 0.84, 0.12]), np.array([qx, 0.86, 0.1])))
    cyl(r, I, (qx, 0.84, 0.1), (qx + 0.05, 1.1, 0.15), 0.01, WHITE)
    # wine cask on its side next to the desk
    u = pop(t, T_WINE - 0.05, 0.35) if s == 7 else (1.0 if s > 7 else 0.0)
    if s == 7 or s == 6:
        g_ = max(0.05, u if s == 7 else 0.0)
        if s == 7:
            Q = M(T(1.15, 0.42*g_, 0.35), S(g_), RZ(math.pi/2))
            I.append(it(r, 'cyl', M(Q, T(0, -0.45, 0), S(0.4, 0.9, 0.4)), WOOD, spec=0.5))
            for y in (-0.35, 0.0, 0.35): I.append(it(r, 'cyl', M(Q, T(0, y - 0.03, 0), S(0.42, 0.06, 0.42)), (0.25, 0.25, 0.27), spec=1.2))
            I.append(it(r, 'cyl', M(Q, T(0, 0.45, 0), S(0.33, 0.01, 0.33)), (0.4, 0.05, 0.12)))
    if s == 7: redx(r, I, (0.15, 0.95, 0.1), pop(t, T_NEVER - 0.03), 0.35)
SETF = dict(room=room_set, hall=hall, desk=desk)
def arrows(t): return []
def particles(t):
    out = []
    for j in range(60):     # candle-lit dust
        a = RNG[1600 + j]; u = (t*0.12 + a[0]) % 1; out.append([-2.0 + 4.0*a[1], 0.3 + 2.4*u, -1.2 + 2.4*a[2], 0.007, 1.0, 0.85, 0.6])
    burst(out, t, T_NOPE, (0.15, 1.2, 0.1), 3800, 80, (1.0, 0.85, 0.4), 0.6, 1.6, 0.025)
    burst(out, t, T_WINE, (1.15, 0.5, 0.35), 3600, 60, (0.6, 0.05, 0.15), 0.6, 1.5, 0.02)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(flag=FC + [0, 0.3, 0], lady=np.array([-0.55, 2.0, 0.1]), grandson=np.array([0.0, 2.0, -0.45]), podium=np.array([0, 1.0, 0.2]),
                bill=np.array([0.15, 0.85, 0.05]), cask=np.array([1.15, 0.85, 0.35]), hop=np.array([0.1, 1.95, -0.65]))
IMPACTS = [(0.05, 1.0), (wt(0, 'betsy'), 0.8), (T_ZERO, 0.9), (wt(1, 'flag'), 0.6), (wt(2, 'grandson'), 0.6), (T_1870, 0.9),
           (wt(3, 'hundred'), 0.8), (wt(4, 'claimed'), 0.6), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, 'declaration'), 0.7), (T_BILL, 0.9),
           (T_WINE, 1.0), (T_NEVER, 0.9), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_ZERO, T_NOPE, T_NEVER]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
