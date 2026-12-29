"""School lied to you about glass: old windows are not melting; panes are thick at the bottom because uneven glass was set thick side down (physics myth, brand TLTY 2i).
Sets: church (stone wall, tall leaded window, sun beams; myth version drips and sags), school (teacher + tour guide at the board),
pane (one old pane on a stand seen from the side: wedge shape, ruler, giant clock spinning through a billion years),
workshop (glowing crown-glass disc spinning, lumpy; a builder drops a cut pane into the frame thick side down).
Hidden loop detail: in the first shot one pane already shows its thick lower edge; sentence 7 explains it."""
import kit
from kit import *
K0 = ((2.4, 2.4, 5.2), (0.0, 2.5, -1.0), 54)
K1 = ((2.1, 2.4, 4.7), (0.0, 2.5, -1.0), 52)
SPEC = [
 (0, None, 'church', K0, K1),
 (0, 'about', 'church', ((1.0, 2.2, 2.6), (0.0, 2.2, -1.0), 50), ((0.9, 2.2, 2.3), (0.0, 2.1, -1.0), 48)),
 (1, None, 'church', ((-2.6, 1.8, 4.6), (0.0, 2.3, -1.0), 54), ((-2.3, 1.8, 4.1), (0.0, 2.2, -1.0), 52)),
 (1, 'melting', 'church', ((0.6, 1.3, 2.4), (0.0, 1.0, -0.9), 50), ((0.5, 1.2, 2.1), (0.0, 0.9, -0.9), 48)),
 (2, None, 'school', ((0.6, 1.8, 3.8), (0.0, 1.4, -1.0), 54), ((0.4, 1.75, 3.3), (0.0, 1.4, -1.0), 52)),
 (2, 'told', 'school', ((-1.2, 1.7, 3.0), (-0.4, 1.4, -1.0), 50), ((-1.1, 1.65, 2.7), (-0.4, 1.45, -1.0), 48)),
 (3, None, 'pane', ((2.6, 1.4, 1.6), (0.0, 1.2, 0.0), 54), ((2.4, 1.35, 1.4), (0.0, 1.15, 0.0), 52)),
 (3, 'thicker', 'pane', ((2.2, 0.9, 0.2), (0.0, 0.85, 0.0), 46), ((2.0, 0.85, 0.15), (0.0, 0.8, 0.0), 42)),
 (4, None, 'church', ((1.6, 2.0, 3.6), (0.0, 2.0, -1.0), 54), ((1.4, 1.9, 3.2), (0.0, 1.8, -1.0), 52)),
 (5, None, 'church', ((1.0, 1.3, 1.8), (-0.2, 0.9, -0.9), 46), ((0.9, 1.25, 1.6), (-0.2, 0.85, -0.9), 42)),
 (6, None, 'pane', ((-2.6, 2.2, 3.6), (0.4, 1.6, 0.0), 56), ((-2.3, 2.1, 3.2), (0.4, 1.6, 0.0), 54)),
 (6, 'billion', 'pane', ((0.8, 2.6, 3.0), (1.2, 2.4, -0.8), 50), ((0.8, 2.55, 2.6), (1.2, 2.4, -0.8), 46)),
 (7, None, 'workshop', ((3.0, 2.4, 4.8), (0.0, 1.4, 0.0), 54), ((2.7, 2.3, 4.3), (0.0, 1.4, 0.0), 52)),
 (7, 'builders', 'workshop', ((-1.6, 2.2, 3.8), (1.8, 1.6, -1.0), 54), ((-1.3, 2.1, 3.4), (1.8, 1.4, -1.0), 52)),
 (8, None, 'church', ((-2.2, 2.2, 4.8), (0.0, 2.5, -1.0), 54), ((-2.0, 2.2, 4.4), (0.0, 2.5, -1.0), 52)),
 (9, None, 'church', ((2.8, 2.4, 5.8), (0.0, 2.5, -1.0), 55), K1),
 (9, 'hoped', 'church', K1, K0),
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
STONE = (0.55, 0.52, 0.48); GLASS = (0.55, 0.85, 0.9); LEAD = (0.2, 0.2, 0.23); HOT = (1.0, 0.55, 0.12); BOARD = (0.1, 0.25, 0.18)
BGS = dict(church=(0.14, 0.12, 0.2), school=(0.6, 0.5, 0.35), pane=(0.2, 0.22, 0.3), workshop=(0.12, 0.08, 0.06))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 8.0)
FOG = (30.0, 120.0)
T_NOPE = wt(6, 'nope'); T_RIGHT = wt(5, 0); T_THICK = wt(3, 'thicker'); T_SAG = wt(4, 'slow'); T_DOWN = wt(7, 'down')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def wedge(r, I, c, w, h, t0, t1, col=GLASS, n=4, sag=0.0, alpha=0.6, emis=0.15):
    """pane centred at c (x, y, z), width w, height h; thickness grows from t0 (top) to t1 (bottom). sag bulges the bottom."""
    for k in range(n):
        u = (k + 0.5)/n; th = t0*(1 - u) + t1*u
        y = c[1] + h/2 - h*u - sag*u*u*0.25
        I.append(it(r, 'box', M(T(c[0], y, c[2]), S(w*(1 + sag*u*0.12), h/n + 0.005 + sag*0.05, th)), col, alpha=alpha, spec=1.6, shin=80.0, emis=emis, order=1))

def window(r, I, t, s, myth=0.0):
    box(r, I, (0, 2.5, -1.2), (12, 7, 0.4), STONE, mat=1)
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.35, 0.32, 0.3), mat=1)
    for j in range(3):          # sun beams through the window
        I.append(it(r, 'box', M(T(0.4 + 0.3*j, 1.4, 0.2), RX(0.7), S(0.25, 0.04, 3.0)), (1.0, 0.92, 0.6), alpha=0.18, emis=1.0, order=2))
    box(r, I, (0, 2.5, -0.98), (1.9, 3.3, 0.06), LEAD)
    for row in range(3):
        for col in range(2):
            cx = -0.42 + 0.84*col; cy = 3.5 - 1.0*row
            thick = (0.02, 0.06) if (row, col) == (2, 0) else (0.02, 0.035)
            wedge(r, I, (cx, cy, -0.93), 0.74, 0.92, *thick, sag=myth*(0.8 + 0.4*math.sin(t*3 + row + col)))
    for x in (-0.84, 0.0, 0.84): box(r, I, (x, 2.5, -0.9), (0.05, 3.1, 0.06), LEAD)
    for y in (1.0, 2.0, 3.0, 4.0): box(r, I, (0, y, -0.9), (1.75, 0.05, 0.06), LEAD)
    sph(r, I, (0, 4.15, -0.95), (0.95, 0.45, 0.05), LEAD)

def church(r, I, t, s):
    myth = 0.0
    if s in (0, 1, 8, 9): myth = 0.8
    if s == 4: myth = 0.35 + 1.4*ss(T_SAG, T_SAG + 0.8, t)
    if s == 5: myth = 1.75
    window(r, I, t, s, myth)
    if myth > 0.3:              # myth drips running down from the panes
        for j in range(6):
            a = RNG[300 + j]; u = (t*0.35*(0.6 + a[0]) + a[1]) % 1
            x = -0.75 + 0.3*j; y = 1.05 - 0.9*u*myth
            I.append(it(r, 'sph', M(T(x, y, -0.88), S(0.05 + 0.03*myth, 0.08 + 0.06*myth, 0.04)), GLASS, alpha=0.7, spec=1.8, emis=0.3, order=1))
    if s == 1: redx(r, I, (0.0, 1.0, -0.7), pop(t, wt(1, 'not') - 0.05, 0.25), 0.4)

def school(r, I, t, s):
    room(r, I, (0.82, 0.74, 0.55), (0.5, 0.35, 0.2), z=-1.8)
    box(r, I, (0, 1.7, -1.86), (2.6, 1.2, 0.04), BOARD)
    for k in range(3): box(r, I, (-0.8 + 0.55*k, 1.95 - 0.12*k, -1.83), (0.4 + 0.1*k, 0.04, 0.01), WHITE, emis=0.5)
    wedge(r, I, (0.7, 1.75, -1.8), 0.6, 0.8, 0.02, 0.06, alpha=0.7, n=3, sag=0.6 + 0.3*math.sin(t*3))     # glass "flowing" on the board
    pt = M(T(-0.7, 0, -0.9), RY(0.5))
    person(r, I, pt, t, coat=(0.45, 0.2, 0.3), hair=(0.25, 0.15, 0.08), hands=(None, wp(pt, (0.5, 1.85 + 0.05*math.sin(t*8), 0.35))))
    gd = M(T(0.9, 0, -0.4), RY(-0.5))     # tour guide with a little flag
    person(r, I, gd, t, coat=(0.9, 0.5, 0.1), hair=(0.15, 0.1, 0.05), hat='cap', hatcol=(0.9, 0.5, 0.1), jaw=0.6 if t > wt(2, 'told') else 0.0,
           hands=(None, wp(gd, (0.4, 1.9 + 0.08*math.sin(t*10), 0.2))))
    fp = wp(gd, (0.4, 1.9 + 0.08*math.sin(t*10), 0.2)); cyl(r, I, fp, fp + np.array([0, 0.6, 0]), 0.015, BLACK)
    box(r, I, tuple(fp + np.array([0.12, 0.5, 0])), (0.24, 0.16, 0.01), RED)

def pane(r, I, t, s):
    room(r, I, (0.3, 0.32, 0.4), (0.25, 0.22, 0.2), z=-2.5)
    box(r, I, (0, 0.2, 0), (1.2, 0.4, 0.6), DKWOOD)
    wedge(r, I, (0, 1.2, 0), 0.9, 1.6, 0.04, 0.16, n=6, alpha=0.65)     # one old pane, side view shows the wedge
    for k in range(9):      # ruler with ticks on the thick end
        box(r, I, (0.5, 0.45 + 0.18*k, 0.12), (0.04, 0.01, 0.06 + 0.04*(k % 2)), WHITE, emis=0.4)
    if s == 3:
        u = pop(t, T_THICK, 0.3)
        if u > 0: box(r, I, (0.55, 0.5, 0.0), (0.05, 0.05, 0.17*u), RED, emis=0.6)
    if s == 6:      # the giant clock races through a billion years; the pane does not move
        cx = np.array([1.2, 2.4, -0.9])
        I.append(it(r, 'cyl', M(T(*cx), RX(math.pi/2), S(0.75, 0.06, 0.75)), (0.95, 0.93, 0.88), emis=0.3))
        I.append(it(r, 'ring', M(T(*(cx + [0, 0, 0.04])), S(0.78)), GOLD, spec=1.6))
        sp = 2.0 + 40.0*ss(T_NOPE, wt(6, 'billion'), t)
        for k, (L, w, f) in enumerate(((0.5, 0.05, 1.0), (0.65, 0.03, 12.0))):
            a = t*sp*f*0.1
            I.append(it(r, 'box', M(T(*(cx + [0, 0, 0.07])), RZ(-a), T(0, L/2, 0), S(w, L, 0.01)), BLACK))
        for k in range(12):
            a = k*math.pi/6; I.append(it(r, 'box', M(T(cx[0] + 0.62*math.sin(a), cx[1] + 0.62*math.cos(a), cx[2] + 0.05), RZ(-a), S(0.03, 0.1, 0.01)), BLACK))

def workshop(r, I, t, s):
    room(r, I, (0.3, 0.22, 0.16), (0.25, 0.2, 0.16), z=-3.0)
    box(r, I, (-1.6, 0.8, -2.2), (1.4, 1.6, 1.0), (0.35, 0.3, 0.28), mat=1)       # furnace
    sph(r, I, (-1.6, 0.9, -1.68), (0.35, 0.3, 0.05), HOT, emis=1.0)
    # spinning lumpy crown-glass disc on a rod
    sp = t*9
    cyl(r, I, (-0.9, 1.5, 0.6), (0.0, 1.5, 0.0), 0.025, IRON if 'IRON' in globals() else GREY)
    D = M(T(0, 1.5, 0), RY(-0.6), RZ(math.pi/2), RY(sp))
    I.append(it(r, 'cyl', M(D, S(0.85, 0.03, 0.85)), mix(HOT, GLASS, 0.35), emis=0.6, spec=1.6))
    for k in range(7):     # lumps: thicker in some places
        a = k*0.9 + 0.3; rr = 0.25 + 0.08*k
        I.append(it(r, 'sph', M(D, T(rr*math.cos(a), 0.0, rr*math.sin(a)), S(0.16, 0.05 + 0.02*(k % 3), 0.12)), mix(HOT, GLASS, 0.3), emis=0.6))
    I.append(it(r, 'sph', M(D, S(0.18, 0.08, 0.18)), HOT, emis=0.9))
    gb = M(T(-1.2, 0, 1.0), RY(0.9))
    person(r, I, gb, t, coat=(0.35, 0.25, 0.18), hair=(0.15, 0.1, 0.05), hands=(wp(gb, (-0.1, 1.45, 0.45)), wp(gb, (0.15, 1.5, 0.5))))
    # builder puts a pane into a window frame, thick side down
    fx = np.array([1.8, 1.4, -1.0])
    box(r, I, (fx[0], fx[1], fx[2] - 0.15), (1.2, 1.6, 0.1), (0.45, 0.3, 0.18))
    box(r, I, (fx[0], fx[1], fx[2] - 0.08), (0.9, 1.3, 0.04), (0.1, 0.1, 0.12))
    u = ss(wt(7, 'put') - 0.1, T_DOWN + 0.1, t) if s == 7 else 0.0
    py = fx[1] + 1.2*(1 - u); pz = fx[2] + 0.4*(1 - u)
    wedge(r, I, (fx[0], py, pz), 0.85, 1.2, 0.02, 0.1, n=4, alpha=0.7, emis=0.25)
    bd = M(T(fx[0] - 0.9, 0, fx[2] + 0.9), RY(0.6))
    person(r, I, bd, t, coat=(0.2, 0.4, 0.6), hair=(0.3, 0.2, 0.1), hat='cap', hatcol=(0.2, 0.4, 0.6),
           hands=(np.array([fx[0] - 0.42, py, pz + 0.05]), np.array([fx[0] - 0.42, py - 0.3, pz + 0.05])))
SETF = dict(church=church, school=school, pane=pane, workshop=workshop)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]; s = SOF[n]
    if s_ == 'church':     # dust in the sun beams
        for j in range(120):
            a = RNG[2200 + j]; u = (t*0.12 + a[0]) % 1
            out.append([0.3 + (a[1] - .5)*1.6, 0.2 + 3.4*u, -0.7 + 2.5*a[2], 0.01, 1.0, 0.95, 0.75])
    if s_ == 'workshop':   # sparks off the hot disc
        for j in range(90):
            a = RNG[2600 + j]; u = (t*1.4 + a[0]) % 1; th = a[1]*6.283
            out.append([0.9*u*math.cos(th), 1.5 + 0.9*u*math.sin(th) - 0.6*u*u, 0.9*u*a[2], 0.015*(1 - u) + 0.003, 1.0, 0.6 + 0.3*a[3], 0.2])
    if s_ == 'pane' and s == 6:   # calendar pages flying by
        for j in range(60):
            a = RNG[2900 + j]; u = (t*1.5 + a[0]) % 1
            out.append([-1.5 + 3.5*u, 2.9 + 0.8*a[1] - 0.6*u, -1.6 - 0.6*a[2], 0.035, 0.95, 0.95, 0.9])
    burst(out, t, T_NOPE, (0.0, 1.4, 0.3), 3600, 90, (0.7, 0.95, 1.0), 0.6, 1.5, 0.02)
    burst(out, t, T_DOWN, (1.8, 0.8, -0.9), 3800, 70, (1.0, 0.9, 0.5), 0.6, 1.2, 0.015)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(window=np.array([0.0, 3.6, -0.9]), bottom=np.array([-0.42, 1.08, -0.9]), drip=np.array([0.0, 0.7, -0.85]),
                thick=np.array([0.0, 0.45, 0.08]), thin=np.array([0.0, 1.95, 0.02]), clock=np.array([1.2, 2.9, -0.85]),
                disc=np.array([0.0, 1.8, 0.0]), frame=np.array([1.8, 2.05, -1.0]), board=np.array([0.7, 2.1, -1.8]))
IMPACTS = [(0.05, 1.0), (wt(0, 'glass'), 0.8), (wt(1, 'melting'), 0.8), (wt(2, 'teachers'), 0.6), (wt(2, 'flows'), 0.7),
           (T_THICK, 1.0), (T_SAG, 0.8), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(6, 'billion'), 1.0),
           (wt(7, 'lumpy'), 0.6), (T_DOWN, 1.0), (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [wt(1, 'melting'), T_NOPE, T_DOWN]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
