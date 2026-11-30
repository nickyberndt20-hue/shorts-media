import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M

TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']; DUR = TM['total']
def wt(sent, word, which='t0', occ=0):
    k = 0
    for w in WORDS:
        if w['s'] == sent and w['w'].strip('.,?!:').lower().startswith(word.lower()):
            if k == occ: return w[which]
            k += 1
    raise KeyError((sent, word))
def cl(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, x):
    if b == a: return 1.0 if x >= a else 0.0
    t = cl((x-a)/(b-a)); return t*t*(3-2*t)
def ease(t): t = cl(t); return t*t*t*(t*(6*t-15)+10)
def eob(t): t = cl(t); c = 1.7; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

NAMES = ['hook', 'open', 'buoy', 'fix', 'one', 'notclose', 'spill', 'tray', 'simple',
         'seal', 'wait', 'nope', 'box', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_HOLE0 = wt(0, 'hole'); T_SINK0 = wt(0, 'sink'); T_DOESNT = wt(0, "doesn't")
T_RUSH = wt(1, 'rushes'); T_OPEN = wt(1, 'open'); T_FILLS = wt(1, 'fills'); T_END1 = wt(1, 'end', occ=1)
T_TOO = wt(2, 'too'); T_RUNS = wt(2, 'runs'); T_BUOY = wt(2, 'buoyancy')
T_FIX = wt(3, 'fix'); T_WALLS = wt(3, 'walls'); T_BULK = wt(3, 'bulkheads')
T_HOLE4 = wt(4, 'hole'); T_ONE4 = wt(4, 'one'); T_REST = wt(4, 'rest'); T_AFLOAT = wt(4, 'afloat')
T_NOT = wt(5, 'not')
T_LOW = wt(6, 'low'); T_DEEPER = wt(6, 'deeper'); T_SPILLS = wt(6, 'spills'); T_TOP6 = wt(6, 'top')
T_ANOTHER = wt(7, 'another'); T_TRAY = wt(7, 'tray'); T_TITANIC = wt(7, 'titanic')
T_SIMPLE = wt(8, 'simple')
T_SEALED = wt(9, 'sealed'); T_WALLS9 = wt(9, 'walls'); T_DECK = wt(9, 'deck'); T_HIGH = wt(9, 'high')
T_WAIT = wt(10, 'wait'); T_CREW = wt(10, 'crew'); T_THROUGH = wt(10, 'through')
T_NOPE = wt(11, 'nope'); T_DOORS = wt(11, 'doors'); T_BRIDGE = wt(11, 'bridge'); T_CLOSE = wt(11, 'close'); T_ONCE = wt(11, 'once')
T_SHUT = wt(12, 'shut'); T_EVERY = wt(12, 'every'); T_SEALBOX = wt(12, 'sealed')
T_NOTICE = wt(13, 'notice'); T_HEAVYD = wt(13, 'heavy')
T_BALL = T_SEALED   # audio.py: reveal drop
WILD_I = 8

# ---------------- ship geometry (local frame; waterline at y=0) ----------------
HX = 10.0; HZ = 1.8; YB = -2.5; YD = 2.0
BX = [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5]
EDGES = [-HX] + BX + [HX]          # 7 compartments, index 6 = bow
BH_LOW = 0.8
DOOR_Z = 0.45; DOOR_Y0 = YB + 0.1; DOOR_Y1 = -0.9
HOLE = np.array([8.9, -1.5, HZ])

def pose(t):
    """heave (world y of local origin), pitch (rad, negative = bow down)"""
    k, n, a, b = shot_of(t)
    if n == 'hook': return -0.15, -0.015
    if n == 'open': return -0.1*ss(T_RUSH, en(1), t), 0.0
    if n == 'buoy': u = ss(T_TOO - 0.2, T_BUOY + 0.4, t); return -0.1 - 4.2*u**1.3, -0.04*u
    if n in ('one', 'notclose'):
        u = ss(T_HOLE4, T_REST, t) if n == 'one' else 1.0; return -0.15*u, -0.015*u
    if n == 'spill': u = ss(T_LOW - 0.2, T_SPILLS, t); return -0.15 - 0.35*u, -0.015 - 0.045*u
    if n == 'tray': u = ss(st(7), T_TITANIC + 0.3, t); return -0.5 - 1.2*u, -0.06 - 0.075*u
    if n == 'seal': u = ss(T_HIGH - 0.3, en(9), t); return -0.15*u, -0.015*u
    if n in ('end',): return -0.15, -0.015
    return 0.0, 0.0

def ship_m(t):
    h, p = pose(t)
    return M(T(0, h, 0), R((0, 0, 1), p))
def W(t, p):
    m = ship_m(t); v = m @ np.array([*p, 1.0]); return v[:3]

def bulk_h(t):
    """bulkhead top (local y) or None if no bulkheads"""
    k, n, a, b = shot_of(t)
    if n in ('open', 'buoy'): return None
    if n == 'fix': return BH_LOW
    if n in ('one', 'notclose', 'spill', 'tray', 'simple'): return BH_LOW
    if n == 'seal': return BH_LOW + (YD - BH_LOW)*eob((t - T_WALLS9 + 0.1)/0.45)
    return YD
def bulk_vis(t, j):
    n = shot_of(t)[1]
    if n == 'fix':
        return eob((t - (T_WALLS - 0.1 + 0.14*j))/0.3)
    return 1.0 if bulk_h(t) is not None else 0.0
def deck_vis(t):
    n = shot_of(t)[1]
    if n == 'seal': return ease((t - T_DECK + 0.2)/0.5)
    if n in ('hook', 'wait', 'nope', 'box', 'end'): return 1.0
    return 0.0
def door_shut(t, j):
    """0 open .. 1 closed"""
    n = shot_of(t)[1]
    if n == 'wait': return 0.0
    if n == 'nope':
        if j == 3: return ease((t - T_CLOSE + 0.1)/0.4)
        return ease((t - T_ONCE + 0.1 - 0.06*abs(j - 3))/0.35)
    return 1.0

def levels(t):
    """returns ('open', level) or list of 7 compartment levels (local y)"""
    k, n, a, b = shot_of(t)
    dry = [YB]*7
    if n == 'open': return ('open', YB + 1.6*ss(T_RUSH, en(1) + 0.2, t))
    if n == 'buoy': return ('open', YB + 1.6 + 2.2*ss(st(2), T_BUOY + 0.3, t))
    L = list(dry)
    if n == 'hook': L[6] = YB + 2.6*ss(0.2, T_SINK0, t)
    if n in ('one',): L[6] = YB + 2.6*ss(T_HOLE4 - 0.1, T_ONE4 + 0.6, t)
    if n == 'notclose': L[6] = YB + 2.6
    if n == 'spill':
        L[6] = YB + 2.6 + (BH_LOW + 0.05 - (YB + 2.6))*ss(T_LOW - 0.2, T_SPILLS, t) + 0.5*ss(T_SPILLS, T_TOP6 + 0.5, t)
        L[5] = YB + 1.2*ss(T_SPILLS, en(6) + 0.1, t)
    if n == 'tray':
        L[6] = BH_LOW + 0.6
        # cascade: compartment 5,4,3,2 fill one after another
        tc = [st(7) - 0.4, wt(7, 'compartment') + 0.2, T_ANOTHER, wt(7, 'like'), T_TRAY, wt(7, 'part')]
        for c, i in enumerate([5, 4, 3, 2]):
            L[i] = YB + (BH_LOW + 0.3 - YB)*ss(tc[c], tc[c] + 1.4, t)
    if n == 'seal': L[6] = YB + 2.8*ss(T_HIGH - 0.4, en(9), t)
    if n in ('box', 'end'): L[6] = YB + 2.6
    return L

def spill_pts(t):
    """local points where water pours over a bulkhead: list of (bulkhead j, strength)"""
    k, n, a, b = shot_of(t); out = []
    if n == 'spill': out.append((5, ss(T_SPILLS - 0.1, T_SPILLS + 0.3, t)))
    if n == 'tray':
        L = levels(t)
        for j, i in ((5, 6), (4, 5), (3, 4), (2, 3), (1, 2)):
            if L[i] > BH_LOW - 0.15 and i != 6 or j == 5: out.append((j, 1.0))
    return out

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(20)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36))

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d

HULL_LO = (0.62, 0.16, 0.14); HULL_HI = (0.16, 0.18, 0.22); STEEL = (0.70, 0.72, 0.75); BULK = (0.92, 0.62, 0.18)
WATER = (0.15, 0.45, 0.85); SEA = (0.10, 0.32, 0.52); DECKC = (0.95, 0.75, 0.25); DOORC = (0.85, 0.85, 0.88)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    Ms = ship_m(t)
    def bx(x0, x1, y0, y1, z0, z1, col, **kw):
        return it(r, 'box', Ms @ M(T((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), S(x1-x0, y1-y0, z1-z0)), col, **kw)
    # hull: bottom, back wall (two tones), ends
    I.append(bx(-HX, HX, YB - 0.15, YB, -HZ, HZ, HULL_LO, spec=0.3))
    I.append(bx(-HX, HX, YB, 0.0, -HZ - 0.12, -HZ, HULL_LO, spec=0.3))
    I.append(bx(-HX, HX, 0.0, YD, -HZ - 0.12, -HZ, HULL_HI, spec=0.3))
    for xe, xo in ((-HX - 0.12, -HX), (HX, HX + 0.12)):
        I.append(bx(xe, xo, YB, 0.0, -HZ - 0.12, HZ + 0.12, HULL_LO, spec=0.3))
        I.append(bx(xe, xo, 0.0, YD, -HZ - 0.12, HZ + 0.12, HULL_HI, spec=0.3))
    # bow wedge
    for kk in range(6):
        f = kk/6; L_ = 2.4*(1 - f)
        I.append(bx(HX + 0.12, HX + 0.12 + L_, YB + 0.6 + f*0.0 + kk*0.0, YD, -HZ*(0.9 - 0.13*kk), HZ*(0.9 - 0.13*kk), HULL_HI if kk % 1 == 0 else HULL_LO, spec=0.3))
    # front rails (outline of the glass cutaway wall)
    I.append(bx(-HX, HX, YD - 0.12, YD, HZ, HZ + 0.12, HULL_HI, spec=0.3))
    I.append(bx(-HX, HX, YB - 0.15, YB + 0.1, HZ, HZ + 0.12, HULL_LO, spec=0.3))
    I.append(bx(-HX, HX, -0.04, 0.04, HZ, HZ + 0.13, (0.95, 0.95, 0.95), emis=0.3))   # waterline stripe
    # superstructure + funnel (generic)
    I.append(bx(-6.5, -1.0, YD, YD + 1.4, -1.3, 1.3, (0.93, 0.93, 0.90), spec=0.3))
    I.append(bx(-5.8, -2.0, YD + 1.4, YD + 2.2, -1.0, 1.0, (0.93, 0.93, 0.90), spec=0.3))
    I.append(it(r, 'cyl', Ms @ M(T(-3.8, YD + 2.2, 0), S(0.55, 1.6, 0.55)), (0.85, 0.45, 0.15), spec=0.4))
    for xw in np.arange(-6.0, -1.2, 0.7):
        I.append(bx(xw, xw + 0.35, YD + 0.6, YD + 0.95, 1.3, 1.33, (0.2, 0.3, 0.45), emis=0.2))
    # bulkheads with door openings
    bh = bulk_h(t)
    if bh is not None:
        for j, xb in enumerate(BX):
            v = bulk_vis(t, j)
            if v <= 0.01: continue
            top = YB + (bh - YB)*v
            col = BULK
            I.append(bx(xb - 0.07, xb + 0.07, YB, top, -HZ, -DOOR_Z, col, spec=0.4, emis=0.1))
            I.append(bx(xb - 0.07, xb + 0.07, YB, top, DOOR_Z, HZ, col, spec=0.4, emis=0.1))
            if top > DOOR_Y1: I.append(bx(xb - 0.07, xb + 0.07, DOOR_Y1, top, -DOOR_Z, DOOR_Z, col, spec=0.4, emis=0.1))
            I.append(bx(xb - 0.07, xb + 0.07, YB, DOOR_Y0, -DOOR_Z, DOOR_Z, col, spec=0.4, emis=0.1))
            if v > 0.95 and n not in ('fix', 'open', 'buoy'):
                s_ = door_shut(t, j)
                zc = -HZ + DOOR_Z + 0.05 + (0 - (-HZ + DOOR_Z + 0.05))*s_
                I.append(bx(xb + 0.08, xb + 0.16, DOOR_Y0, DOOR_Y1 + 0.05, zc - DOOR_Z - 0.03, zc + DOOR_Z + 0.03, DOORC, spec=0.8, shin=60))
                I.append(bx(xb + 0.15, xb + 0.2, (DOOR_Y0 + DOOR_Y1)/2 - 0.05, (DOOR_Y0 + DOOR_Y1)/2 + 0.05, zc + DOOR_Z - 0.2, zc + DOOR_Z - 0.08, (0.2, 0.2, 0.22)))
    # watertight deck
    dv = deck_vis(t)
    if dv > 0.01:
        x1 = -HX + 2*HX*dv
        I.append(bx(-HX, x1, YD - 0.1, YD + 0.02, -HZ, HZ, DECKC if n in ('seal',) else (0.55, 0.50, 0.42), spec=0.4, emis=0.25 if n == 'seal' else 0.0))
    # crew member walking through the door (wait shot)
    if n in ('wait', 'nope'):
        u = (t - st(10))/(en(10) - st(10)) if n == 'wait' else 1.0
        xp = 0.0 + 2.6*cl(u) if n == 'wait' else 2.6
        I.append(it(r, 'cyl', Ms @ M(T(xp, YB, 0.0), S(0.17, 1.0, 0.17)), (0.20, 0.35, 0.75)))
        I.append(it(r, 'sph', Ms @ M(T(xp, YB + 1.18, 0.0), S(0.17)), (0.95, 0.78, 0.62)))
        I.append(it(r, 'cyl', Ms @ M(T(xp, YB + 1.32, 0.0), S(0.19, 0.08, 0.19)), (1.0, 0.85, 0.1)))
    # sea surface (skipped for the underwater close-ups)
    if e[1] > 0.05: I.append(it(r, 'box', M(T(0, -25.0, 0), S(1000, 50.0, 1000)), SEA, alpha=0.38, order=1, spec=1.2, shin=80, center=(0, -0.01, 0) if e[1] > 0 else (0, -100, 0)))
    # water inside
    L = levels(t)
    if isinstance(L, tuple):
        lv = L[1]
        if lv > YB + 0.02: I.append(bx(-HX + 0.01, HX - 0.01, YB, lv, -HZ + 0.01, HZ - 0.01, WATER, alpha=0.72, order=2, emis=0.15, spec=1.0))
    else:
        for i in range(7):
            lv = L[i]
            if lv > YB + 0.02:
                x0 = EDGES[i] + (0.08 if i > 0 else 0.01); x1 = EDGES[i+1] - (0.08 if i < 6 else 0.01)
                I.append(bx(x0, x1, YB, min(lv, YD - 0.12), -HZ + 0.01, HZ - 0.01, WATER, alpha=0.72, order=2, emis=0.15, spec=1.0, center=tuple(W(t, ((x0+x1)/2, 0, 0)))))
    # sealed-box highlight
    if n == 'box':
        for i in range(7):
            tt = T_EVERY + 0.12*i
            gv = ss(tt, tt + 0.2, t)*(0.6 + 0.4*math.sin(t*8 + i))
            if gv > 0.02:
                x0 = EDGES[i] + 0.1; x1 = EDGES[i+1] - 0.1
                I.append(bx(x0, x1, YB + 0.05, YD - 0.15, -HZ + 0.05, HZ - 0.05, (0.3, 1.0, 0.5), alpha=0.25*gv, order=3, emis=0.9, noshadow=True))
    # front glass wall
    I.append(bx(-HX, HX, YB, YD, HZ, HZ + 0.04, (0.75, 0.85, 0.95), alpha=0.12, order=4, fres=0.25, noshadow=True))
    return I

def glows(t): return []
RNG = np.random.default_rng(7)
PS = RNG.random((4000, 6))
def jet_amt(t):
    k, n, a, b = shot_of(t)
    if n == 'hook': return 1.0 - 0.6*ss(T_DOESNT - 0.3, en(0), t)
    if n == 'open': return 1.0
    if n == 'buoy': return 1.0 - ss(T_RUNS, T_BUOY, t)
    if n == 'one': return ss(T_HOLE4 - 0.1, T_HOLE4 + 0.2, t)
    if n in ('notclose', 'spill', 'tray'): return 0.7
    if n == 'seal': return ss(T_HIGH - 0.4, T_HIGH, t)
    return 0.0
def particles(t):
    k, n, a, b = shot_of(t); out = []
    ja = jet_amt(t)
    Ms = ship_m(t)
    def wp(p): v = Ms @ np.array([*p, 1.0]); return v[:3]
    if ja > 0.01:
        for kk in range(int(260*ja)):
            sd = PS[kk]
            life = (t*1.8 + sd[0]) % 1.0
            p = HOLE + np.array([(sd[1] - 0.5)*0.25 - life*0.5*(sd[3] - 0.3), (sd[2] - 0.5)*0.2 - 1.2*life*life + 0.3*life, -life*2.6*(0.6 + 0.4*sd[4])])
            out.append([*wp(p), 0.035*(1 - 0.5*life), 0.70, 0.85, 1.0])
    for j, s_ in spill_pts(t):
        xb = BX[j]
        for kk in range(int(220*s_)):
            sd = PS[kk + 1000]
            life = (t*1.5 + sd[0]) % 1.0
            p = np.array([xb + 0.1 - life*0.6, BH_LOW + 0.1 - 2.6*life*life, (sd[1] - 0.5)*2*HZ*0.9])
            out.append([*wp(p), 0.03, 0.60, 0.82, 1.0])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'buoy':
        g_ = ease((t - T_RUNS)/0.35)
        for x in (-5, 0, 5):
            p0 = np.array([x, pose(t)[0] + YD + 3.0, 2.2]); A.append((p0, p0 - np.array([0, 2.2*g_, 0]), (255, 80, 70), g_))
    if n == 'tray':
        g_ = ease((t - st(7))/0.35)
        p0 = W(t, (8.0, YD + 2.5, 2.2)); A.append((p0, p0 + np.array([0, -2.2*g_, 0]), (255, 80, 70), g_))
    return A

def anchors(t):
    return dict(hole=W(t, HOLE), bulk=W(t, (BX[5], BH_LOW, HZ)), bulk_top=W(t, (BX[5], bulk_h(t) or 0.0, 0.0)),
                comp=W(t, (8.8, YB + 0.8, HZ)), deck=W(t, (0.0, YD, 0.5)), door=W(t, (BX[3], (DOOR_Y0 + DOOR_Y1)/2, 0.0)),
                waterline=W(t, (-6.0, 0.0, HZ)), rest=W(t, (-3.0, YB + 0.6, HZ)))

IMPACTS = sorted([(0.25, 1.0), (T_SINK0, 0.8), (T_RUSH, 0.7), (T_RUNS, 0.9), (T_WALLS, 0.9), (T_HOLE4, 0.8),
                  (T_NOT, 0.8), (T_SPILLS, 0.9), (T_TRAY, 0.8), (T_SEALED, 1.0), (T_DECK, 0.9), (T_WAIT, 0.8),
                  (T_NOPE, 0.9), (T_CLOSE, 0.9), (T_ONCE, 0.8), (T_SHUT, 0.9), (T_HEAVYD, 0.5)])
GLITCH = [T_NOT, T_WAIT]

C = {
 'hook': [((15.0, 3.5, 15.0), (5.5, -0.3, 0.0), 40), ((12.5, 2.8, 11.0), (6.5, -0.4, 0.0), 38)],
 'open': [((11.0, 4.0, 14.0), (4.0, -0.8, 0.0), 44), ((8.0, 5.0, 16.0), (3.0, -0.8, 0.0), 46)],
 'buoy': [((-8.0, 5.0, 20.0), (0.0, -1.5, 0.0), 46), ((-10.0, 6.0, 22.0), (0.0, -2.8, 0.0), 46)],
 'fix': [((10.0, 7.0, 13.0), (0.5, -0.8, 0.0), 44), ((7.0, 8.0, 14.0), (0.0, -0.8, 0.0), 44)],
 'one': [((14.0, 3.5, 12.0), (5.5, -0.6, 0.0), 42), ((14.0, 4.5, 15.0), (3.5, -0.6, 0.0), 44)],
 'notclose': [((13.0, 4.0, 11.0), (5.0, -0.6, 0.0), 40), ((12.0, 3.5, 9.5), (5.5, -0.6, 0.0), 38)],
 'spill': [((11.0, 3.2, 9.0), (6.5, -0.3, 0.0), 40), ((10.0, 3.5, 8.0), (6.8, -0.4, 0.0), 40)],
 'tray': [((10.0, 6.0, 17.0), (2.0, -1.5, 0.0), 46), ((6.0, 7.0, 19.0), (1.0, -2.0, 0.0), 46)],
 'simple': [((12.0, 6.0, 12.0), (0.0, -0.5, 0.0), 44), ((-6.0, 7.0, 15.0), (0.0, -0.5, 0.0), 44)],
 'seal': [((9.0, 7.5, 13.0), (1.0, 0.0, 0.0), 44), ((11.0, 6.0, 14.0), (2.5, -0.3, 0.0), 44)],
 'wait': [((3.6, -0.3, 4.2), (1.3, -1.6, 0.0), 44), ((3.2, -0.6, 3.6), (1.4, -1.6, 0.0), 44)],
 'nope': [((3.4, -0.4, 4.0), (1.4, -1.6, 0.0), 44), ((8.0, 4.0, 11.0), (0.5, -1.0, 0.0), 44)],
 'box': [((10.0, 6.5, 13.0), (0.0, -0.4, 0.0), 44), ((7.0, 7.0, 15.0), (0.0, -0.4, 0.0), 44)],
 'end': [((16.0, 4.0, 14.0), (3.0, 0.0, 0.0), 44), ((24.0, 6.0, 22.0), (2.0, 0.0, 0.0), 46)],
}
for _n, _v in C.items():
    if _n == 'wait': continue
    _o = []
    for _j, (e_, t_, f_) in enumerate(_v):
        if _n == 'nope' and _j == 0: _o.append((e_, t_, f_)); continue
        e_ = np.asarray(t_) + (np.asarray(e_) - np.asarray(t_))*np.array([1.8, 2.2, 1.8]); t_ = tuple(np.asarray(t_) + np.array([0, 2.0, 0])); e_ = e_ + np.array([0, 0.3, 0]); _o.append((tuple(e_), t_, f_))
    C[_n] = _o
SHADOW = {n: ((0, 0, 0), 14) for n in NAMES}
SHADOW['wait'] = ((1.5, -1.5, 0), 4); SHADOW['nope'] = ((1.5, -1.5, 0), 8)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if n == 'simple':   # orbit around the ship
        ang = 0.75 - 1.5*u
        e = np.array([17.0*math.sin(ang), 6.5, 17.0*math.cos(ang)])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
