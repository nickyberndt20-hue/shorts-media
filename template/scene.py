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

H = 60.0; SEG = 2.0; NSEG = int(H/SEG)
BALL_Y, BALL_R = 52.5, 2.4; CEIL_Y = 58.6; DECK_Y = 48.6
NAMES = ['hook', 'sway', 'seasick', 'stiffer', 'notreally', 'heavy', 'wild', 'ball', 'fight', 'dangerous', 'absorbers', 'calm', 'taipei', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]

# --- J-cuts (owner request 2026-12-14, PIPELINE.md 2h) ---------------------------------------------
# The voice of the next sentence starts BEFORE the picture cuts to its shot, so every cut feels "pulled"
# by the story instead of a hard reset. Only cuts at sentence starts move; mid-sentence cuts stay as they are.
JCUT = 0.28            # how long the next sentence's audio leads the picture (s); 0 = J-cuts off
JCUT_HARD = ('nope', 'wait', 'exactly', 'bro', 'nah')   # sentences starting with a punch word keep a hard cut ON the word
JCUT_SKIP = set()      # extra sentence indices that should keep a hard cut
JCUT_MIN_SHOT = 0.45   # never make a shot shorter than this
def apply_jcuts(names, times):
    """times = shot start times + [DUR] (sorted). Returns (new times, J windows [(voice start, picture cut)])."""
    times = list(times); win = []
    if JCUT <= 0: return times, win
    for k in range(1, len(names)):
        t = times[k]
        i = next((i for i in range(1, len(SENTS)) if abs(t - st(i)) < 0.15), None)
        if i is None or i in JCUT_SKIP: continue
        first = next((w['w'] for w in WORDS if w['s'] == i), '').strip(".,?!:'\"…").lower()
        if first in JCUT_HARD: continue
        new = min(st(i) + JCUT, times[k+1] - JCUT_MIN_SHOT)
        if new <= t + 0.05: continue
        win.append((t, new)); times[k] = new
    return times, win
SHOT_T, JWIN = apply_jcuts(NAMES, SHOT_T)
def vis(t):
    """Map a word time to the moment its picture is on screen (inside a J window -> the cut). Use for things
    that belong to the NEW shot: anchored labels, impacts/shake, flashes. Captions + SFX stay on the voice."""
    for a, b in JWIN:
        if a <= t < b: return b
    return t

def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_STIFF = wt(3, 'stiffer'); T_STEEL = wt(3, 'steel'); T_CONC = wt(3, 'concrete')
T_NOT = wt(4, 'not'); T_WOBB = wt(5, 'wobbles'); T_WILD = wt(6, 'wild')
T_BALL = wt(7, 'ball'); T_SIX = wt(7, 'six')
T_LEFT = wt(8, 'left'); T_RIGHT = wt(8, 'right'); T_FIGHT = wt(8, 'fights')
T_DANGER = wt(9, 'dangerous'); T_EXACT = wt(10, 'exactly'); T_ABS = wt(10, 'absorbers'); T_SOAK = wt(10, 'soak')
T_DROPS = wt(11, 'drops'); T_TAIPEI = wt(12, 'taipei'); T_SEE = wt(12, 'see'); T_ABOVE = wt(13, 'above')

def sway(t):
    """tower top displacement (scene units, exaggerated)"""
    k, n, a, b = shot_of(t)
    P = 2.6
    if n == 'hook': return 1.4*math.sin(2*math.pi*t/P)
    if n in ('sway', 'seasick'): return 2.2*math.sin(2*math.pi*(t-a)/P)*ss(a, a+0.6, t)
    if n == 'stiffer': return 2.2*(1 - 0.45*ss(T_STIFF, T_CONC+0.5, t))*math.sin(2*math.pi*(t-a)/P)
    if n in ('notreally', 'heavy'): return (1.2 + 0.8*ss(T_WOBB - 0.3, T_WOBB + 0.3, t))*math.sin(2*math.pi*(t-a)/P)
    if n == 'wild': return 0.8*math.sin(2*math.pi*(t-a)/P)
    if n == 'ball': return 1.0*math.sin(2*math.pi*(t-a)/P)*(1 - 0.5*ss(T_BALL+0.3, en(7), t))
    if n == 'fight': return -1.8*math.cos(math.pi*(t - T_LEFT)/(T_RIGHT - T_LEFT + 0.35))
    if n == 'dangerous': return 0.5*math.sin(2*math.pi*(t-a)/1.6)
    if n == 'absorbers': return 0.9*math.sin(2*math.pi*(t-a)/P)*(1 - 0.75*ss(T_ABS, T_SOAK + 0.8, t))
    if n == 'calm': return 2.2*math.sin(2*math.pi*(t-a)/P)*(1 - 0.85*ss(a, T_DROPS + 0.6, t))
    if n in ('taipei', 'end'): return 0.25*math.sin(2*math.pi*(t-a)/P)
    return 0.0
def ball_rel(t):
    k, n, a, b = shot_of(t)
    if n == 'dangerous': return 3.2*math.sin(2*math.pi*(t-a)/1.6 + 0.3)*ss(a, T_DANGER, t) + 0.8*math.sin(2*math.pi*(t-a)/1.6)
    if n == 'ball':
        return -0.6*sway(t)*ss(T_BALL+0.3, T_BALL+1.0, t)
    return -0.85*sway(t)
def ball_on(t):
    n = shot_of(t)[1]
    return n == 'hook' or NAMES.index(n) >= NAMES.index('ball')
def ball_drop(t):  # extra height for the drop-in
    if shot_of(t)[1] == 'ball': return 18*(1 - eob((t - T_BALL + 0.25)/0.5))
    return 0.0
def pistons(t):
    n = shot_of(t)[1]
    if n == 'hook': return 1.0
    if n == 'absorbers': return eob((t - T_ABS + 0.1)/0.35)
    if NAMES.index(n) > NAMES.index('absorbers'): return 1.0
    return 0.0
def cutaway(t):
    n = shot_of(t)[1]
    return 0.0 if n in ('sway', 'stiffer', 'notreally', 'heavy', 'calm') else 1.0
def bulk(t):
    n = shot_of(t)[1]
    if n == 'stiffer': return eob((t - T_STIFF + 0.1)/0.4)
    if n in ('notreally', 'heavy'): return 1.0
    return 0.0
def braces(t):
    n = shot_of(t)[1]
    if n == 'stiffer': return ease((t - T_STEEL + 0.1)/0.5)
    if n in ('notreally', 'heavy'): return 1.0
    return 0.0
def grey(t):
    n = shot_of(t)[1]
    if n == 'stiffer': return ease((t - T_CONC + 0.1)/0.4)
    if n in ('notreally', 'heavy'): return 1.0
    return 0.0

def dx_at(y, t):
    return sway(t)*(y/H)**2
def slope_at(y, t):
    return 2*sway(t)*y/H**2

def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(32, 48)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36)); r.mesh('rb', g.superellipsoid(0.25, 0.25, 20, 40)); r.mesh('cone', g.cone())

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

RNG = np.random.default_rng(4)
CITY = []
for gx in range(-9, 10):
    for gz in range(-9, 6):
        if abs(gx) <= 1 and abs(gz) <= 1: continue
        if RNG.random() < 0.25: continue
        h = RNG.uniform(4, 22) * (1.0 if abs(gx) + abs(gz) > 3 else 0.7)
        w = RNG.uniform(5, 8); d_ = RNG.uniform(5, 8)
        c = RNG.uniform(0.62, 0.86)
        CITY.append((gx*11.0, gz*11.0, w, h, d_, (c, c*1.0, c*1.03), RNG.random() < 0.5))

def person(r, p, col, lean=0.0, sick=0.0):
    I = []
    Pm = M(T(*p), R((0, 0, 1), lean))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.22, 0.55, 0.16)), col, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), tuple(np.array([0.93, 0.78, 0.65])*(1-sick) + np.array([0.6, 0.85, 0.45])*sick), spec=0.2))
    return I

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(400)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(800, 0.1, 800)), (0.40, 0.48, 0.32), spec=0.02))
    I.append(it(r, 'box', M(T(0, 0.01, 0), S(240, 0.02, 230)), (0.36, 0.37, 0.40), spec=0.05))
    for (x, z, w, h, d_, c, glassy) in CITY:
        if glassy: I.append(it(r, 'box', M(T(x, h/2, z), S(w, h, d_)), c, mat=6, spec=0.4))
        else: I.append(it(r, 'box', M(T(x, h/2, z), S(w, h, d_)), c, spec=0.1))
    # tower
    cut = cutaway(t); bk = bulk(t); gr = grey(t); br = braces(t)
    W = 10.0 + 2.6*bk
    facade = tuple(np.array([0.80, 0.84, 0.88])*(1-gr) + np.array([0.62, 0.62, 0.60])*gr)
    for i in range(NSEG):
        y0 = i*SEG; yc = y0 + SEG/2
        Mi = M(T(dx_at(yc, t), yc, 0), R((0, 0, 1), -math.atan(slope_at(yc, t))))
        top = yc > 44
        if top and cut > 0.5:
            th = 0.35
            I.append(it(r, 'box', M(Mi, T(0, 0, -W/2 + th/2), S(W, SEG*0.999, th)), facade, mat=6, spec=0.5, shin=60))
            for sx in (-1, 1):
                I.append(it(r, 'box', M(Mi, T(sx*(W/2 - th/2), 0, 0), S(th, SEG*0.999, W)), facade, mat=6, spec=0.5, shin=60))
            I.append(it(r, 'box', M(Mi, T(0, 0, W/2 - 0.05), S(W, SEG*0.999, 0.1)), (0.85, 0.92, 1.0), alpha=0.06, fres=0.25, noshadow=True,
                        center=(dx_at(yc, t), yc, W/2), order=3))
        else:
            I.append(it(r, 'box', M(Mi, S(W, SEG*0.999, W)), facade, mat=6, spec=0.5, shin=60))
        if br > 0.01 and i % 3 == 0:
            for side in (-1, 1):
                for diag in (-1, 1):
                    L_ = math.hypot(W, SEG*3)
                    ang = diag*math.atan2(SEG*3, W)
                    I.append(it(r, 'box', M(Mi, T(0, SEG*1.0, side*(W/2+0.12)), R((0, 0, 1), ang), S(L_*br, 0.35, 0.18)), (0.30, 0.32, 0.36), spec=0.4))
    # crown + spire
    yc = H + 2.0
    Mc = M(T(dx_at(H, t)*1.05, yc, 0), R((0, 0, 1), -math.atan(slope_at(H, t))))
    I.append(it(r, 'box', M(Mc, S(W*0.8, 4.0, W*0.8)), (0.78, 0.82, 0.86), mat=6, spec=0.5))
    I.append(it(r, 'cyl', M(Mc, T(0, 2, 0), S(0.35, 9, 0.35)), (0.85, 0.86, 0.88), spec=0.8))
    # interior slabs in the top part (visible through glass)
    if cut > 0:
        for ys in (DECK_Y - 4.6, DECK_Y, CEIL_Y):
            Ms = M(T(dx_at(ys, t), ys, 0), R((0, 0, 1), -math.atan(slope_at(ys, t))))
            if ys == DECK_Y:
                # deck with a round opening below the ball
                for (ox, oz, sx, sz) in ((-3.5, 0, 3.0, W-0.4), (3.5, 0, 3.0, W-0.4), (0, -3.5, 4.0, 3.0), (0, 3.5, 4.0, 3.0)):
                    I.append(it(r, 'box', M(Ms, T(ox, 0, oz), S(sx, 0.4, sz)), (0.70, 0.71, 0.73), spec=0.2))
            else:
                I.append(it(r, 'box', M(Ms, S(W-0.4, 0.4, W-0.4)), (0.70, 0.71, 0.73), spec=0.2))
        # core column below the deck
        I.append(it(r, 'box', M(T(dx_at(DECK_Y - 2.5, t), DECK_Y - 2.4, 0), S(2.0, 4.4, 2.0)), (0.6, 0.6, 0.62)))
    # damper
    if ball_on(t):
        tx = dx_at(BALL_Y, t)
        bx = tx + ball_rel(t); by = BALL_Y + ball_drop(t) + 0.06*ball_rel(t)**2
        bp = np.array([bx, by, 0.0])
        I.append(it(r, 'sph', M(T(*bp), S(BALL_R)), (0.93, 0.72, 0.25), spec=1.0, shin=90, emis=0.08))
        for (ax_, az) in ((-1.1, -1.1), (1.1, -1.1), (-1.1, 1.1), (1.1, 1.1)):
            top = np.array([dx_at(CEIL_Y, t) + ax_*1.8, CEIL_Y - 0.2, az*1.8])
            bot = bp + np.array([ax_*0.9, BALL_R*0.75, az*0.9])
            I.append(it(r, 'cyl', seg(bot, top, 0.12), (0.25, 0.26, 0.3), spec=0.5))
        pc = pistons(t)
        if pc > 0.01:
            for kk in range(8):
                a_ = kk*math.pi/4
                anc = np.array([dx_at(DECK_Y, t) + 3.9*math.cos(a_), DECK_Y + 0.2, 3.9*math.sin(a_)])
                tip = bp + np.array([BALL_R*0.75*math.cos(a_), -BALL_R*0.55, BALL_R*0.75*math.sin(a_)])
                tip = anc + (tip - anc)*pc
                mid = anc + (tip - anc)*0.55
                I.append(it(r, 'cyl', seg(anc, mid, 0.32), (0.85, 0.30, 0.25), spec=0.5))
                I.append(it(r, 'cyl', seg(mid - (tip-anc)*0.05, tip, 0.15), (0.85, 0.87, 0.9), spec=1.0, shin=100))
    # people / props
    if n == 'seasick':
        tx = dx_at(DECK_Y + 4.6, t); sl = math.atan(slope_at(54, t))
        yfl = DECK_Y + 0.2
        I += person(r, (tx - 1.0, yfl, 1.5), (0.25, 0.4, 0.7), lean=-sl*3 + 0.15*math.sin(t*3), sick=ss(wt(2, 'seasick') - 0.3, wt(2, 'seasick') + 0.3, t))
        I.append(it(r, 'box', M(T(tx + 1.2, yfl + 0.75, 1.2), R((0, 0, 1), -sl), S(1.8, 0.08, 1.0)), (0.55, 0.42, 0.30)))
        sw = 0.5*math.sin(2*math.pi*(t-a)/2.6 + 1.2)
        top = np.array([tx + 0.2, CEIL_Y - 0.3, 0.5]); lamp = top + np.array([math.sin(sw)*3.2, -math.cos(sw)*3.2, 0])
        I.append(it(r, 'cyl', seg(lamp, top, 0.03), (0.2, 0.2, 0.2)))
        I.append(it(r, 'cone', M(T(*lamp), R((1, 0, 0), math.pi), T(0, -0.5, 0), S(0.45, 0.5, 0.45)), (0.95, 0.85, 0.4), emis=0.4))
    if n == 'taipei':
        tx = dx_at(DECK_Y, t)
        cols = [(0.8, 0.3, 0.3), (0.3, 0.5, 0.8), (0.3, 0.7, 0.4), (0.85, 0.7, 0.3), (0.5, 0.4, 0.7), (0.9, 0.9, 0.9)]
        for kk, (px, pz) in enumerate(((-3.6, 2.6), (-2.4, 3.6), (3.4, 2.8), (2.2, 3.8), (-3.8, -1.0), (3.9, -0.6))):
            I += person(r, (tx + px, DECK_Y + 0.2, pz), cols[kk], lean=0.05*math.sin(t*2 + kk))
        for kk in range(16):
            a_ = kk*math.pi/8
            I.append(it(r, 'cyl', M(T(tx + 2.9*math.cos(a_), DECK_Y + 0.2, 2.9*math.sin(a_)), S(0.05, 1.0, 0.05)), (0.8, 0.82, 0.86), spec=0.8))
    if n == 'end':
        tx = dx_at(DECK_Y - 4.4, t)
        I += person(r, (tx + 0.8, DECK_Y - 4.4, 2.0), (0.25, 0.4, 0.7))
        I.append(it(r, 'box', M(T(tx + 2.0, DECK_Y - 4.4 + 0.75, 1.8), S(1.8, 0.08, 1.0)), (0.55, 0.42, 0.30)))
    return I

# ---------------- particles: wind streaks ----------------
PS = RNG.random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t)
    out = []
    if n in ('sway', 'stiffer', 'notreally', 'heavy', 'calm', 'hook', 'seasick', 'dangerous'):
        nst = 70 if n != 'seasick' else 30
        for kk in range(nst):
            sd = PS[kk]
            y = 15 + sd[1]*50; z = (6 + sd[2]*14)*(1 if sd[3] > 0.35 else -1)
            x = ((sd[0]*120 + t*45*(0.8 + 0.4*sd[4])) % 120) - 60
            for j in range(7):
                out.append([x - j*0.7, y, z, 0.10*(1 - j/8), 0.95, 0.97, 1.0])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'fight':
        sw = sway(t); br_ = ball_rel(t)
        tp = np.array([dx_at(57, t), 57.0, 6.0]); bp = np.array([dx_at(BALL_Y, t) + br_, BALL_Y, 3.0])
        A.append((tp, tp + np.array([sw*2.0, 0, 0]), (255, 90, 70), min(1, abs(sw))))
        A.append((bp, bp + np.array([br_*2.0, 0, 0]), (255, 210, 63), min(1, abs(br_))))
    if n in ('sway', 'stiffer'):
        sw = sway(t)
        if abs(sw) > 0.3:
            tp = np.array([dx_at(H, t) + 6.5*np.sign(sw), H - 4, 6.0])
            A.append((tp, tp + np.array([sw*3.0, 0, 0]), (255, 210, 63), 0.9))
    return A

def anchors(t):
    tx = dx_at(BALL_Y, t)
    bx = tx + ball_rel(t)
    return dict(ball=np.array([bx, BALL_Y + ball_drop(t) + BALL_R*0.6, BALL_R*0.6]), top=np.array([dx_at(H, t), H, 5.0]),
                person=np.array([dx_at(52, t) - 1.0, DECK_Y + 1.6, 1.5]), piston=np.array([dx_at(DECK_Y, t) + 2.8, DECK_Y + 1.0, 2.8]),
                tower=np.array([dx_at(30, t) + 5, 30, 5]), brace=np.array([dx_at(24, t) + 6.4, 24, 6.4]),
                deck=np.array([dx_at(DECK_Y, t) - 3.2, DECK_Y + 1.5, 3.2]), lamp=np.array([dx_at(55, t), 55, 0.5]))

IMPACTS = sorted([(0.25, 1.0), (T_STIFF, 0.6), (T_NOT, 0.8), (T_WOBB, 0.6), (T_BALL + 0.2, 1.0), (T_DANGER, 0.9), (T_EXACT, 0.6), (T_ABS, 0.7), (T_SEE, 0.5)])
GLITCH = [T_NOT, T_DANGER]

C = {
 'hook': [((10, 55, 24), (0, 52, 0), 40), ((6, 53.5, 17), (0, 52.5, 0), 38)],
 'sway': [((75, 22, 105), (0, 36, 0), 38), ((60, 24, 90), (0, 38, 0), 38)],
 'seasick': [((4, 52, 16), (0, 50.5, 0), 40), ((2.5, 51, 13), (-0.5, 50.2, 0.8), 38)],
 'stiffer': [((65, 20, 92), (0, 36, 0), 38), ((50, 22, 76), (0, 36, 0), 40)],
 'notreally': [((35, 30, 50), (0, 44, 0), 38), ((30, 32, 45), (0, 46, 0), 36)],
 'heavy': [((-62, 44, 82), (0, 32, 0), 40), ((-52, 42, 70), (0, 34, 0), 40)],
 'wild': [((0, 38, 70), (0, 54, 0), 38), ((0, 50, 32), (0, 54, 0), 36)],
 'ball': [((10, 56, 24), (0, 54, 0), 40), ((8, 54, 19), (0, 52.5, 0), 38)],
 'fight': [((0, 52.5, 28), (0, 52.5, 0), 38), ((0, 52.5, 25), (0, 52.5, 0), 38)],
 'dangerous': [((7, 52, 18), (0, 52, 0), 42), ((5, 52, 15), (0, 52, 0), 40)],
 'absorbers': [((8, 57, 18), (0, 50.5, 0), 40), ((6, 56, 15), (0, 50.5, 0), 38)],
 'calm': [((85, 35, 100), (0, 36, 0), 36), ((72, 38, 88), (0, 38, 0), 36)],
 'taipei': [((-7, 50.8, 13), (0, 51.5, 0), 44), ((-5.5, 50.6, 11), (0, 52, 0), 42)],
 'end': [((4.5, 45.8, 11), (0.8, 45.4, 1.5), 40), ((2.5, 47.5, 14), (0, 52, 0), 46)],
}
SHADOW = {n: ((0, 40, 0), 70) for n in NAMES}
for n in ('hook', 'seasick', 'ball', 'fight', 'dangerous', 'absorbers', 'taipei', 'end'): SHADOW[n] = ((0, 52, 0), 12)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    if n == 'end': u = ease((t - T_ABOVE + 1.4)/1.6)
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    # follow tower sway a bit in close shots
    if n in ('hook', 'seasick', 'ball', 'fight', 'dangerous', 'absorbers', 'taipei', 'end'):
        tx = dx_at(52, t); e = e + np.array([tx*0.6, 0, 0]); tg = tg + np.array([tx*0.8, 0, 0])
    if n == 'seasick':
        e = e + np.array([0, 0.25*math.sin(t*2.4), 0])
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - vis(ti)   # J-cut: shake hits when the new shot is on screen
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 1.0 if n not in ('sway', 'stiffer', 'heavy', 'calm', 'wild', 'notreally') else 4.0
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
