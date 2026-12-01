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

NAMES = ['hook', 'swirls', 'leftright', 'tugs', 'swing', 'bigger', 'amused', 'wrapped', 'heights',
         'shove', 'notclose', 'morewind', 'wait', 'exactly', 'topthird', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def SH(n): return SHOT_T[NAMES.index(n)], SHOT_T[NAMES.index(n)+1]

T_WEIRD = wt(0, 'weird'); T_SPIRAL0 = wt(0, 'spiral'); T_WOBBLE0 = wt(0, 'wobble'); T_JELLY = wt(0, 'jelly')
T_WIND = wt(1, 'wind'); T_ROUND = wt(1, 'round'); T_SWIRLS = wt(1, 'swirls')
T_LEFT1 = wt(2, 'left'); T_RIGHT = wt(2, 'right'); T_LEFT2 = wt(2, 'left', occ=1)
T_TUGS = wt(3, 'tugs'); T_SIDE = wt(3, 'sideways')
T_TIME = wt(4, 'time'); T_SWING = wt(4, 'swing')
T_PUSH5 = wt(5, 'push'); T_BIGGER = wt(5, 'bigger')
T_AMUSED = wt(6, 'amused'); T_NOT6 = wt(6, 'not')
T_WRAPPED = wt(7, 'wrapped'); T_SPIRAL7 = wt(7, 'spiral')
T_DIFF = wt(8, 'different'); T_HEIGHTS = wt(8, 'heights')
T_NEVER = wt(9, 'never'); T_SHOVE = wt(9, 'shove')
T_NOT = wt(10, 'not')
T_FINS = wt(11, 'fins'); T_MORE = wt(11, 'more')
T_WAIT = wt(12, 'wait'); T_HARDER = wt(12, 'harder')
T_EXACTLY = wt(13, 'exactly')
T_TOP = wt(14, 'top'); T_THIRD = wt(14, 'third'); T_SWINGS = wt(14, 'swings')
T_LOOK = wt(15, 'look'); T_SPIRAL15 = wt(15, 'spiral')
T_BALL = T_WRAPPED       # audio.py: breakdown drops into the reveal
WILD_I = 7

# ---------------- layout ----------------
CR, CH = 0.9, 16.0      # chimney radius / height
NSEG = 9; SEGH = CH/NSEG
P_SHED = 1.0            # one left+right swirl pair per second (visual)
NSTRAKE = 3; TURNS = 3.0

def kf(t, pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return float(np.interp(t, xs, ys))

def amp(t):
    """sideways sway amplitude (radians at the base, spread over the height)"""
    return kf(t, [(0, 0.0), (T_WOBBLE0 - 0.05, 0.0), (T_WOBBLE0 + 0.25, 0.16), (en(0), 0.14), (st(1) + 0.1, 0.012),
                  (st(2), 0.02), (st(3), 0.03), (en(3), 0.045), (st(4), 0.05), (en(4), 0.075), (st(5), 0.08), (en(5), 0.12),
                  (st(6), 0.15), (en(6), 0.17), (T_WRAPPED, 0.11), (en(7), 0.02), (en(8), 0.004), (st(10), 0.0), (DUR, 0.0)])
def sway_freq(t):
    n = shot_of(t)[1]
    if n == 'hook' or n == 'amused': return 2.2   # jelly
    return 1.0/P_SHED
_TG = np.arange(0, DUR + 1, 1/240.0)
_PH = np.concatenate([[0], np.cumsum([2*math.pi*sway_freq(x) for x in _TG[:-1]])/240.0])
def theta(t): return amp(t)*math.sin(float(np.interp(t, _TG, _PH)))
def lean(t):
    """downstream lean (wind drag)"""
    return kf(t, [(0, 0.0), (T_FINS, 0.0), (T_MORE + 0.3, 0.07), (T_HARDER, 0.08), (T_HARDER + 0.4, 0.17), (en(13), 0.17),
                  (T_THIRD + 0.2, 0.17), (T_THIRD + 0.8, 0.05), (DUR, 0.05)])
def spiral_range(t):
    """(lo, hi) in heights that carry the spiral fin"""
    n = shot_of(t)[1]
    if n == 'hook': return (CH*2/3, CH) if t < T_WOBBLE0 - 0.05 else (CH, CH)
    if n in ('swirls', 'leftright', 'tugs', 'swing', 'bigger', 'amused'): return (CH, CH)
    if n == 'wrapped': return (0.0, CH*ease((t - T_WRAPPED + 0.1)/(T_SPIRAL7 + 0.6 - T_WRAPPED)))
    if n == 'topthird': return (CH*2/3*ease((t - T_TOP + 0.1)/(T_THIRD + 0.3 - T_TOP)), CH)
    if n == 'end': return (CH*2/3, CH)
    return (0.0, CH)
def stagger(t):
    lo, hi = spiral_range(t)
    return 1.0 if hi - lo > 1.0 else 0.0
def night(t): return 0.0

def seg_mats(t):
    th = theta(t); ln = lean(t); out = []
    m = np.eye(4)
    for k in range(NSEG):
        out.append(m.copy())
        m = m @ M(T(0, SEGH, 0), R((1, 0, 0), th/NSEG*(1.6 if k < NSEG//2 else 0.6)), R((0, 0, 1), -ln/NSEG))
    out.append(m)
    return out
def chim_pt(t, y, ang=0.0, rad=0.0):
    ms = seg_mats(t); k = min(NSEG - 1, int(y/SEGH)); yl = y - k*SEGH
    p = ms[k] @ np.array([rad*math.cos(ang), yl, rad*math.sin(ang), 1.0])
    return p[:3]

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(48)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    # spiral fin: NSTRAKE strakes, cut into NSEG pieces (local coords of each segment)
    for s_ in range(NSTRAKE):
        for k in range(NSEG):
            ys = np.linspace(k*SEGH, (k+1)*SEGH, 14)
            path = [(math.cos(2*math.pi*(TURNS*y/CH + s_/NSTRAKE))*(CR + 0.12), y - k*SEGH,
                     math.sin(2*math.pi*(TURNS*y/CH + s_/NSTRAKE))*(CR + 0.12)) for y in ys]
            r.mesh(f'strake{s_}_{k}', g.tube(path, 0.13, n=10))

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d

GRASS = (0.45, 0.64, 0.38); STEEL = (0.72, 0.74, 0.78); RED = (0.85, 0.22, 0.18); FIN = (1.0, 0.78, 0.18)
CONC = (0.68, 0.68, 0.66); BLDG = (0.80, 0.76, 0.70)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'sph', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(400, 1.0, 400)), GRASS, spec=0.05))
    I.append(it(r, 'box', M(T(-1, 0.01, 0), S(9, 0.02, 7)), CONC, spec=0.1))
    # factory building next to the chimney
    I.append(it(r, 'box', M(T(-3.6, 1.4, -2.6), S(4.0, 2.8, 3.2)), BLDG, spec=0.15))
    I.append(it(r, 'box', M(T(-3.6, 2.85, -2.6), S(4.2, 0.1, 3.4)), (0.4, 0.42, 0.46)))
    for wx in (-4.8, -3.6, -2.4):
        I.append(it(r, 'box', M(T(wx, 1.8, -0.99), S(0.7, 0.7, 0.02)), (0.35, 0.5, 0.65), spec=0.8))
    # base plinth
    I.append(it(r, 'cyl', M(T(0, 0, 0), S(CR + 0.5, 0.4, CR + 0.5)), CONC, spec=0.1))
    ms = seg_mats(t)
    for kk in range(NSEG):
        col = RED if kk >= NSEG - 2 and (kk % 2 == 1) else STEEL
        I.append(it(r, 'cyl', ms[kk] @ S(CR, SEGH + 0.02, CR), col, spec=0.5, shin=50))
        # joint rings
        I.append(it(r, 'cyl', ms[kk] @ M(T(0, -0.04, 0), S(CR + 0.04, 0.08, CR + 0.04)), (0.55, 0.57, 0.6), spec=0.6))
    # top rim + dark opening
    I.append(it(r, 'cyl', ms[NSEG] @ M(T(0, -0.1, 0), S(CR + 0.08, 0.14, CR + 0.08)), (0.4, 0.42, 0.45), spec=0.6))
    I.append(it(r, 'cyl', ms[NSEG] @ M(T(0, 0.0, 0), S(CR - 0.1, 0.06, CR - 0.1)), (0.08, 0.08, 0.09)))
    # spiral fin pieces
    lo, hi = spiral_range(t)
    glow = 0.0
    if n == 'hook': glow = 0.35*ss(T_WEIRD - 0.1, T_SPIRAL0 + 0.1, t)
    if n == 'wrapped': glow = 0.3
    if n in ('morewind', 'wait'): glow = 0.2
    if n in ('topthird', 'end'): glow = 0.3*ss(T_THIRD, T_THIRD + 0.3, t) if n == 'topthird' else 0.15
    for kk in range(NSEG):
        y0 = kk*SEGH
        if y0 + 0.01 < lo or y0 + SEGH*0.5 > hi: continue
        for s_ in range(NSTRAKE):
            I.append(it(r, f'strake{s_}_{kk}', ms[kk], FIN, spec=0.7, emis=glow))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(7)
PS = RNG.random((9000, 7))
LAYERS = np.linspace(1.2, CH - 0.6, 9)

def swirl_vis(t):
    n = shot_of(t)[1]
    if n == 'hook': return 0.0
    if n == 'swirls': return ss(T_ROUND, T_SWIRLS, t)
    return 1.0
def wind_speed(t):
    n = shot_of(t)[1]
    if n in ('morewind', 'wait', 'exactly'): return 7.0
    return 4.0

def particles(t):
    k, n, a, b = shot_of(t); out = []
    # wind streams flowing in +x, bending around the chimney
    cnt = 1500; sd = PS[:cnt]
    sp = wind_speed(t)
    L_ = 26.0
    x = ((t*sp + sd[:, 0]*L_) % L_) - 13.0
    z = (sd[:, 1] - 0.5)*7.0
    y = 0.6 + sd[:, 2]*(CH + 1.5)
    push = CR*1.25*np.exp(-(x/1.3)**2)*np.exp(-(z/1.6)**2)
    z = z + np.sign(z + 1e-3)*push
    m = ~((np.abs(x) < CR*1.1) & (np.abs(z) < CR*1.1) & (y < CH))
    if n in ('swirls', 'leftright', 'tugs', 'swing', 'bigger', 'amused', 'heights', 'shove'):
        m &= ~((x > CR) & (np.abs(z) < 1.4))   # keep the wake clear for the swirls
    wc = np.tile([0.92, 0.97, 1.0], (cnt, 1))
    out.append(np.hstack([np.stack([x, y, z], 1), np.full((cnt, 1), 0.035), wc])[m])
    # swirls (vortex street) behind the chimney
    sv = swirl_vis(t)
    if sv > 0.01:
        stg = stagger(t); KP = 12
        for li, ly in enumerate(LAYERS):
            tau = stg*(ly/CH)*P_SHED*1.35
            j0 = int(math.floor((t - tau)/(P_SHED/2)))
            for j in range(j0 - 7, j0 + 1):
                tj = j*P_SHED/2 + tau; age = t - tj
                if age < 0 or age > 3.6: continue
                side = 1 if j % 2 == 0 else -1
                cx = CR + 0.5 + 1.9*age; cz = side*(0.55 + 0.1*age)
                rr = (0.3 + 0.16*age)*min(1, age/0.25)
                ang = np.arange(KP)*2*math.pi/KP + side*6.0*age
                px = cx + rr*np.cos(ang); pz = cz + rr*np.sin(ang)
                py = ly + (PS[8000 + li*KP: 8000 + (li+1)*KP, 0] - 0.5)*0.5
                fade = sv*min(1, (3.6 - age)/0.8)
                col = (1.0, 0.62, 0.2) if side > 0 else (0.3, 0.62, 1.0)
                sz = 0.05*fade + 0.008
                out.append(np.stack([px, py, pz, np.full(KP, sz), np.full(KP, col[0]), np.full(KP, col[1]), np.full(KP, col[2])], 1))
    # bolts / bits flying off the angry jelly chimney
    if n == 'amused':
        u = t - st(6) + 0.08
        cnt = 120; sd = PS[7000:7000 + cnt]
        life = u*(0.6 + 0.6*sd[:, 0])
        c0 = chim_pt(t, CH - 0.5)
        vv = np.stack([(sd[:, 1] - 0.5)*6, 1 + 4*sd[:, 2], (sd[:, 3] - 0.5)*6], 1)
        p = c0 + vv*life[:, None] + np.stack([np.zeros(cnt), -4.9*life*life, np.zeros(cnt)], 1)
        out.append(np.hstack([p, np.full((cnt, 1), 0.07), np.tile([0.5, 0.5, 0.55], (cnt, 1))]))
    # sparkles when the spiral wraps on
    if n == 'wrapped':
        lo, hi = spiral_range(t)
        cnt = 160; sd = PS[7300:7300 + cnt]
        yy = hi - sd[:, 0]*1.2
        ang = sd[:, 1]*2*math.pi
        rr = CR + 0.3 + sd[:, 2]*0.6
        p = np.stack([rr*np.cos(ang), yy, rr*np.sin(ang)], 1)
        cols = np.array([(1.0, 0.85, 0.2), (1.0, 1.0, 0.7), (1.0, 0.6, 0.2)])[(sd[:, 3]*3).astype(int)]
        m = (yy > 0.2) & (hi < CH - 0.05)
        out.append(np.hstack([p, np.full((cnt, 1), 0.06), cols])[m])
    if n == 'topthird':
        lo, hi = spiral_range(t)
        if 0.5 < lo < CH*2/3 - 0.05:
            cnt = 160; sd = PS[7600:7600 + cnt]
            yy = lo - sd[:, 0]*1.0; ang = sd[:, 1]*2*math.pi; rr = CR + 0.3 + sd[:, 2]*0.6
            p = np.stack([rr*np.cos(ang), yy, rr*np.sin(ang)], 1)
            out.append(np.hstack([p, np.full((cnt, 1), 0.06), np.tile([1.0, 0.85, 0.3], (cnt, 1))]))
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')

def glows(t): return []

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n in ('tugs', 'swing', 'bigger'):
        th = theta(t); top = chim_pt(t, CH*0.8)
        s_ = 1 if th >= 0 else -1
        g_ = min(1, abs(th)/max(1e-3, amp(t)))
        if n == 'tugs': g_ *= ss(T_TUGS - 0.1, T_TUGS + 0.2, t)
        A.append((top + np.array([0, 0, s_*1.2]), top + np.array([0, 0, s_*(1.2 + 2.6*g_)]), (255, 110, 70), g_))
    if n in ('morewind', 'wait', 'exactly'):
        g_ = ease((t - T_FINS + 0.1)/0.3) if n == 'morewind' else 1.0
        for yy in (CH*0.78, CH*0.9):
            p1 = chim_pt(t, yy) - np.array([CR + 0.4, 0, 0])
            A.append((p1 - np.array([4.0*g_, 0, 0]), p1, (90, 170, 255), g_))
        if n != 'morewind':
            g2 = ease((t - T_HARDER + 0.1)/0.3) if n == 'wait' else 1.0
            p0 = chim_pt(t, CH*0.55) + np.array([CR + 0.5, 0, 0])
            A.append((p0, p0 + np.array([3.2*g2, 0, 0]), (255, 110, 70), g2))
    if n == 'swirls':
        g_ = ease((t - T_WIND + 0.1)/0.3)
        p0 = np.array([-7.5, CH*0.75, 0.0]); A.append((p0, p0 + np.array([4.5*g_, 0, 0]), (90, 170, 255), g_))
    return A

def anchors(t):
    return dict(spiral=chim_pt(t, CH*0.88, ang=0.6, rad=CR + 0.15),
                spiral_mid=chim_pt(t, CH*0.55, ang=0.6, rad=CR + 0.15),
                spiral_top=chim_pt(t, CH*0.8, ang=0.6, rad=CR + 0.15),
                top=chim_pt(t, CH - 0.3, ang=0.6, rad=CR),
                upper=chim_pt(t, CH*0.83, ang=0.6, rad=CR),
                wind=np.array([-5.0, CH*0.75, 0.0]),
                swirl=np.array([CR + 2.6, LAYERS[8], 0.6]),
                base=np.array([0.6, 0.6, CR + 0.4]))

IMPACTS = sorted([(0.25, 0.9), (T_SPIRAL0, 0.6), (T_WOBBLE0, 0.9), (T_JELLY, 0.7), (T_WIND, 0.6), (T_SWIRLS, 0.8),
                  (T_LEFT1, 0.6), (T_RIGHT, 0.6), (T_LEFT2, 0.6), (T_TUGS, 0.8), (T_SIDE, 0.6), (T_SWING, 0.7),
                  (T_BIGGER, 0.9), (T_NOT6, 0.7), (T_AMUSED, 0.9), (T_WRAPPED, 1.0), (T_SPIRAL7, 0.7), (T_DIFF, 0.7),
                  (T_HEIGHTS, 0.6), (T_NEVER, 0.7), (T_SHOVE, 0.8), (T_NOT, 1.0), (T_FINS, 0.6), (T_MORE, 0.9),
                  (T_WAIT, 0.7), (T_HARDER, 0.9), (T_EXACTLY, 1.0), (T_TOP, 0.7), (T_THIRD, 0.9), (T_SWINGS, 0.6),
                  (T_LOOK, 0.6), (T_SPIRAL15, 0.7)])
GLITCH = [T_NOT, T_WAIT]

C = {
 'hook': [((14.0, 9.0, 11.0), (0.0, 11.0, 0.0), 50), ((17.0, 7.5, 4.0), (0.0, 9.5, 0.0), 56)],
 'swirls': [((3.0, 26.0, 9.0), (3.0, 12.0, 0.0), 46), ((4.0, 25.0, 7.0), (3.5, 12.0, 0.0), 44)],
 'leftright': [((17.0, 15.0, 0.6), (2.5, 11.5, 0.0), 40), ((16.0, 15.5, 0.4), (2.5, 11.5, 0.0), 38)],
 'tugs': [((19.0, 10.0, 2.0), (0.0, 9.0, 0.0), 52), ((18.0, 10.0, -2.0), (0.0, 9.0, 0.0), 52)],
 'swing': [((18.0, 9.0, -3.0), (0.0, 9.0, 0.0), 52), ((17.0, 10.0, -1.0), (0.0, 9.5, 0.0), 50)],
 'bigger': [((13.0, 15.0, 2.5), (0.0, 12.0, 0.0), 46), ((12.0, 15.5, 1.5), (0.0, 12.5, 0.0), 44)],
 'amused': [((18.0, 6.0, 2.0), (0.0, 9.5, 0.0), 56), ((17.0, 6.5, 1.0), (0.0, 9.5, 0.0), 56)],
 'wrapped': [((12.0, 7.0, 12.0), (0.0, 8.5, 0.0), 56), ((-6.0, 8.0, 15.5), (0.0, 8.5, 0.0), 56)],
 'heights': [((18.0, 11.0, 0.8), (2.5, 8.5, 0.0), 54), ((17.0, 11.5, 0.6), (2.5, 8.5, 0.0), 52)],
 'shove': [((17.0, 9.0, -6.0), (1.0, 9.0, 0.0), 54), ((16.0, 10.0, -5.0), (1.0, 9.0, 0.0), 54)],
 'notclose': [((11.0, 6.0, 13.0), (0.0, 10.0, 0.0), 54), ((10.0, 6.5, 12.0), (0.0, 10.5, 0.0), 52)],
 'morewind': [((1.0, 10.0, 21.0), (0.5, 9.5, 0.0), 52), ((1.5, 11.0, 19.0), (0.5, 10.0, 0.0), 50)],
 'wait': [((3.0, 11.0, 17.0), (1.0, 10.0, 0.0), 54), ((3.0, 11.5, 16.0), (1.0, 10.0, 0.0), 54)],
 'exactly': [((2.0, 12.0, 15.0), (1.0, 11.0, 0.0), 52), ((2.0, 12.0, 14.5), (1.0, 11.0, 0.0), 52)],
 'topthird': [((13.0, 8.0, 19.0), (0.0, 8.5, 0.0), 56), ((14.0, 8.5, 18.0), (0.0, 8.5, 0.0), 56)],
 'end': [((8.0, 2.5, 12.0), (0.0, 10.5, 0.0), 60), ((12.0, 5.0, 18.0), (0.0, 9.5, 0.0), 56)],
}
SHADOW = {n: ((0.0, 6.0, 0.0), 18) for n in NAMES}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    if n == 'end': u = ease((t - st(15))/max(0.5, (b - st(15) - 0.4)))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
