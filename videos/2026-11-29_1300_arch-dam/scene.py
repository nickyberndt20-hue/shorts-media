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

# ---------------- geometry constants ----------------
HD = 40.0            # dam height
CANY = 60.0          # canyon depth
RC = 30.0            # arch radius
LAY = 4.0            # arch layer height
NL = int(HD/LAY)
NSEG = 20
def hw(y): return 8.0 + 0.35*y          # canyon half width at height y
def arcz(x): return RC - math.sqrt(max(0.0, RC*RC - x*x))
def ath(y): return 2.2 + 4.0*(1 - y/HD)  # arch thickness
def gth(y, Hg=HD, m=1.0): return (3.5 + 20.0*(1 - y/Hg))*m   # gravity wedge thickness

NAMES = ['hook', 'pressure', 'bottom', 'oldfix', 'notclose', 'height', 'wild', 'arch', 'weaker', 'nope',
         'squeeze', 'sideways', 'less', 'catch', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

T_PUSH = wt(1, 'pushes'); T_DEEP = wt(1, 'deeper'); T_HARD = wt(2, 'hardest'); T_BOT = wt(2, 'bottom')
T_WEDGE = wt(3, 'wedge'); T_HEAVY = wt(3, 'heavy'); T_NOT = wt(4, 'not')
T_HEIGHT = wt(5, 'height'); T_WEIGHT = wt(5, 'weight'); T_MONEY = wt(5, 'money')
T_WILD = wt(6, 'wild'); T_ARCH = wt(7, 'arch'); T_WATER = wt(7, 'water')
T_WEAK = wt(8, 'weaker'); T_NOPE = wt(9, 'nope'); T_SQ = wt(10, 'squeezes'); T_PT = wt(10, 'pushed'); T_LOVE = wt(10, 'loves')
T_SIDE = wt(11, 'sideways'); T_WALLS = wt(11, 'walls'); T_LESS = wt(12, 'less')
T_ROCK = wt(13, 'rock'); T_NARROW = wt(13, 'narrow'); T_SPOT = wt(14, 'spot')
T_BALL = T_ARCH   # audio.py uses this name for the reveal drop

SECTION = ('pressure', 'bottom', 'oldfix', 'height', 'less')

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(32, 48)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36)); r.mesh('rb', g.superellipsoid(0.25, 0.25, 20, 40)); r.mesh('cone', g.cone())

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def bx(r, x0, x1, y0, y1, z0, z1, col, **kw):
    return it(r, 'box', M(T((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), S(x1-x0, y1-y0, z1-z0)), col, **kw)

RNG = np.random.default_rng(7)
STRATA = []
for j in range(int(CANY/3)):
    y0 = j*3.0; y1 = y0 + 3.0
    for side in (-1, 1):
        c = RNG.uniform(0.0, 1.0)
        col = tuple(np.array([0.70, 0.47, 0.32])*(0.85 + 0.25*c))
        STRATA.append((side, y0, y1, RNG.uniform(-0.7, 0.7), col))

# ---------------- state per shot ----------------
def dam_kind(t):
    n = shot_of(t)[1]
    if n in ('pressure', 'bottom'): return 'thin'
    if n in ('oldfix', 'notclose', 'height'): return 'gravity'
    if n == 'wild': return None
    if n == 'less': return 'both'
    return 'arch'
def wedge_m(t):
    n = shot_of(t)[1]
    if n == 'oldfix': return 0.15 + 0.85*eob((t - T_WEDGE + 0.1)/0.45)
    if n == 'height': return 1.0 + 0.55*ease((t - T_WEIGHT + 0.1)/0.5)
    return 1.0
def wedge_h(t):
    if shot_of(t)[1] == 'height': return HD + 12.0*ease((t - T_HEIGHT + 0.1)/0.6)
    return HD
def arch_grow(t):
    if shot_of(t)[1] == 'arch': return cl((t - T_ARCH + 0.35)/0.6)
    return 1.0
def water_level(t):
    k = dam_kind(t)
    if k is None: return 0.0
    if k == 'gravity': return wedge_h(t) - 3.0
    if shot_of(t)[1] == 'arch': return 2.0 + (HD - 5.0)*ease((t - T_ARCH)/1.2)
    return HD - 3.0
def squeeze(t):
    n = shot_of(t)[1]
    if n == 'squeeze': return ss(T_SQ - 0.1, T_PT, t)*(0.75 + 0.25*math.sin(t*14))
    if n == 'sideways': return 0.6
    return 0.0

CONC = np.array([0.80, 0.79, 0.76]); BLUEC = np.array([0.55, 0.78, 1.0]); WATER = (0.12, 0.40, 0.58)

def arch_items(r, t, half=False, col=None, alpha=1.0):
    I = []
    gr = arch_grow(t); sq = squeeze(t)
    c0 = tuple(CONC*(1 - 0.55*sq) + BLUEC*0.55*sq) if col is None else col
    for j in range(NL):
        y0 = j*LAY; y1 = y0 + LAY; yc = (y0+y1)/2
        lg = cl(gr*NL - j)
        if lg <= 0: continue
        h_ = LAY*lg
        th = ath(yc); tm = math.asin(min(0.99, (hw(y1) + 2.5)/RC))
        for i in range(NSEG):
            a0 = -tm + 2*tm*i/NSEG; a1 = -tm + 2*tm*(i+1)/NSEG
            if half and a1 > 1e-6: continue
            a = (a0+a1)/2
            px, pz = RC*math.sin(a), RC - RC*math.cos(a)
            nx, nz = -math.sin(a), math.cos(a)
            cx, cz = px + nx*th/2, pz + nz*th/2
            L = (RC + th/2)*(a1 - a0)*1.04
            I.append(it(r, 'box', M(T(cx, y0 + h_/2, cz), R((0, 1, 0), -a), S(L, h_*0.999, th)), c0, spec=0.18, alpha=alpha,
                        center=(cx, yc, cz), order=2))
        if j == NL - 1 and lg >= 1:   # crest walkway
            for i in range(NSEG):
                a0 = -tm + 2*tm*i/NSEG; a1 = -tm + 2*tm*(i+1)/NSEG
                if half and a1 > 1e-6: continue
                a = (a0+a1)/2; px, pz = RC*math.sin(a), RC - RC*math.cos(a)
                for off, hh in ((0.2, 1.0), (th - 0.2, 1.0)):
                    I.append(it(r, 'box', M(T(px - math.sin(a)*off, y1 + hh/2, pz + math.cos(a)*off), R((0, 1, 0), -a),
                                         S((RC)*(a1-a0)*1.04, hh, 0.35)), tuple(np.array(c0)*0.92), spec=0.2, alpha=alpha,
                                center=(px, y1, pz), order=2))
    return I

def gravity_items(r, t, half=False, col=(0.76, 0.75, 0.72), alpha=1.0):
    I = []; Hg = wedge_h(t); m = wedge_m(t); nl = 20
    for j in range(nl):
        y0 = j*Hg/nl; y1 = y0 + Hg/nl; yc = (y0+y1)/2
        w = hw(y1) + 3.0; th = gth(yc, Hg, m)
        x1 = 0.0 if half else w
        I.append(bx(r, -w, x1, y0, y1, 0.0, th, col, spec=0.12, alpha=alpha, center=(0, yc, th/2), order=1))
    return I

def thin_items(r, t, half=False):
    I = []; th = 2.5
    for j in range(10):
        y0 = j*HD/10; y1 = y0 + HD/10
        w = hw(y1) + 3.0
        c = CONC
        if shot_of(t)[1] == 'bottom':
            hot = ss(T_HARD - 0.2, T_HARD + 0.3, t)*(1 - y1/HD)**1.5*(0.7 + 0.3*math.sin(t*16))
            c = CONC*(1 - hot) + np.array([1.0, 0.25, 0.2])*hot
        I.append(bx(r, -w, 0.0 if half else w, y0, y1, 0.0, th, tuple(c), spec=0.12, emis=0.0))
    return I

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    half = n in SECTION
    I = [it(r, 'ell', M(T(*e), S(400)), (1, 1, 1), mat=4, noshadow=True)]
    # plateau + riverbed
    I.append(bx(r, -400, 400, -1.0, 0.0, -400, 400, (0.42, 0.33, 0.25), spec=0.02))
    for side in (-1, 1):
        if half and side > 0: continue
        x0 = hw(CANY) + 0.5
        I.append(bx(r, *( (-400, -x0) if side < 0 else (x0, 400) ), CANY - 0.2, CANY + 0.4, -400, 400, (0.58, 0.55, 0.36), mat=5, spec=0.02))
    # canyon walls (strata)
    for (side, y0, y1, jit, col) in STRATA:
        if half and side > 0: continue
        xi = hw((y0+y1)/2) + jit
        if side < 0: I.append(bx(r, -xi - 150, -xi, y0, y1, -300, 300, col, spec=0.05))
        else: I.append(bx(r, xi, xi + 150, y0, y1, -300, 300, col, spec=0.05))
    # downstream river
    I.append(bx(r, -6, 0 if half else 6, 0.0, 0.6, 2.0, 300, (0.18, 0.45, 0.55), spec=0.7, shin=80))
    # dam(s)
    kind = dam_kind(t); WL = water_level(t)
    if kind == 'thin': I += thin_items(r, t, half)
    elif kind == 'gravity': I += gravity_items(r, t, half)
    elif kind == 'arch': I += arch_items(r, t, half)
    elif kind == 'both':
        I += arch_items(r, t, True)
        ga = 0.22 + 0.13*ss(T_LESS - 0.2, T_LESS + 0.2, t)
        I += gravity_items(r, t, True, col=(1.0, 0.35, 0.3), alpha=ga)
    # reservoir
    if WL > 0.5:
        if kind in ('thin', 'gravity'):
            I.append(bx(r, -hw(WL) - 3, 0.0 if half else hw(WL) + 3, 0.0, WL, -300, 0.02, WATER, spec=0.9, shin=90, fres=0.3))
        elif kind == 'arch':
            nx = 24; X = hw(WL) + 2.5
            for i in range(nx):
                x0 = -X + 2*X*i/nx; x1 = x0 + 2*X/nx
                if half and x0 >= 0: continue
                zf = arcz(min(abs(x0), abs(x1))) + 0.1
                I.append(bx(r, x0, x1, 0.0, WL, -300, zf, WATER, spec=0.9, shin=90, fres=0.3))
    return I

# ---------------- particles: spray / dust ----------------
PS = RNG.random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t)
    out = []
    if n == 'sideways':
        u = t - T_SIDE
        if u > 0:
            for side in (-1, 1):
                tm = math.asin(min(0.99, (hw(30) + 1)/RC))
                px, pz = side*RC*math.sin(tm), RC - RC*math.cos(tm)
                for kk in range(90):
                    sd = PS[kk + (0 if side < 0 else 500)]
                    life = (u*1.2 + sd[0]) % 1.0
                    p = np.array([px + side*life*6*sd[1], 10 + sd[2]*30 + life*4, pz + (sd[3]-0.5)*6])
                    out.append([*p, 0.35*(1-life), 0.78, 0.62, 0.48])
    if n in ('hook', 'end', 'catch', 'weaker', 'nope'):
        # gentle mist at the base on the downstream side
        for kk in range(120):
            sd = PS[kk + 1000]
            life = (t*0.4 + sd[0]) % 1.0
            out.append([(sd[1]-0.5)*10, 0.5 + life*5, 6 + sd[2]*14, 0.3*(1-life), 0.92, 0.95, 1.0])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arcpt(a, y, off=0.0):
    return np.array([RC*math.sin(a) - math.sin(a)*off, y, RC - RC*math.cos(a) + math.cos(a)*off])

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n in ('pressure', 'bottom'):
        WL = water_level(t)
        for i, y in enumerate((WL - 4, WL - 12, WL - 20, WL - 28, 3.0)):
            depth = WL - y
            tin = T_PUSH + i*0.12 if n == 'pressure' else a
            g_ = ease((t - tin)/0.35)
            L = 2 + depth*0.42
            p1 = np.array([0.5, y, -0.3]); p0 = p1 - np.array([0, 0, L*g_])
            hot = n == 'bottom' and i >= 3
            A.append((p0, p1, (255, 80, 70) if hot else (90, 170, 255), min(1, g_*1.5)))
    if n == 'oldfix':
        g_ = ease((t - T_HEAVY + 0.1)/0.3)
        p0 = np.array([0.5, 30, 14]); A.append((p0, p0 + np.array([0, -20*g_, 0]), (255, 210, 63), g_))
    if n == 'arch':
        g_ = ease((t - T_WATER + 0.1)/0.3)
        p1 = arcpt(0, HD - 2, -1.0); A.append((p1 - np.array([0, 0, 22*g_]), p1, (90, 170, 255), g_))
    if n == 'squeeze':
        g1 = ease((t - T_SQ + 0.05)/0.35); g2 = ease((t - T_PT + 0.05)/0.35)
        y = HD + 1.5
        for aa in (-0.45, -0.22, 0.0, 0.22, 0.45):
            p1 = arcpt(aa, y - 3, -0.5); p0 = arcpt(aa, y - 3, -9*g1)
            A.append((p0, p1, (90, 170, 255), g1*(1 - 0.5*g2)))
        for s_ in (-1, 1):
            for aa in (0.08, 0.32):
                p0 = arcpt(s_*aa, y, 1.5); p1 = arcpt(s_*(aa + 0.22*g2), y, 1.5)
                A.append((p0, p1, (255, 210, 63), g2))
    if n == 'sideways':
        g_ = ease((t - T_SIDE + 0.1)/0.35)
        for s_ in (-1, 1):
            for y in (HD - 4, 22.0):
                tm = math.asin(min(0.99, (hw(y) - 1)/RC))
                p0 = arcpt(s_*(tm - 0.35), y, 2.0); p1 = arcpt(s_*tm, y, 2.0)
                d = p1 - p0; d /= np.linalg.norm(d)
                A.append((p0, p1 + d*8*g_, (255, 210, 63), g_))
    return A

def anchors(t):
    WL = water_level(t)
    tm = math.asin(min(0.99, (hw(HD) - 1)/RC))
    return dict(crest=arcpt(0, HD + 1, 3.0), lake=np.array([0, WL, -30.0]), face=np.array([0.5, WL - 10, -6.0]),
                base=np.array([0.5, 3.0, 1.2]), wedge=np.array([0.2, 14.0, 12.0]),
                abutL=arcpt(-tm, HD - 6, 2.0), abutR=arcpt(tm, HD - 6, 2.0),
                ghost=np.array([0.2, 10.0, 16.0]), archsec=np.array([0.2, 30.0, 1.5]),
                wallL=np.array([-hw(40) - 1, 40, 25.0]), wallR=np.array([hw(40) + 1, 40, 25.0]))

IMPACTS = sorted([(0.25, 1.0), (T_HARD, 0.6), (T_WEDGE, 0.8), (T_NOT, 0.8), (T_WEIGHT, 0.6), (T_ARCH + 0.2, 1.0),
                  (T_WEAK, 0.8), (T_NOPE, 0.9), (T_SIDE, 0.8), (T_LESS, 0.6), (T_SPOT, 0.5)])
GLITCH = [T_NOT, T_WEAK]

C = {
 'hook': [((30, 88, 112), (0, 25, 0), 40), ((18, 72, 82), (0, 30, 4), 38)],
 'pressure': [((112, 22, -6), (0, 21, -6), 40), ((98, 21, -6), (0, 20, -6), 40)],
 'bottom': [((66, 10, -5), (0, 10, -3), 40), ((56, 8, -4), (0, 8, -2), 40)],
 'oldfix': [((118, 24, 4), (0, 22, 4), 40), ((104, 23, 5), (0, 22, 5), 40)],
 'notclose': [((10, 70, 120), (0, 16, 12), 40), ((6, 64, 100), (0, 18, 12), 40)],
 'height': [((120, 30, 6), (0, 27, 6), 40), ((136, 34, 8), (0, 30, 8), 40)],
 'wild': [((0, 48, -95), (0, 10, 0), 42), ((0, 30, -45), (0, 4, 12), 40)],
 'arch': [((0.1, 150, 44), (0, 20, 3), 38), ((0.1, 136, 38), (0, 20, 4), 38)],
 'weaker': [((6, 10, 118), (0, 26, 2), 40), ((4, 12, 100), (0, 28, 2), 40)],
 'nope': [((4, 60, 42), (0, 38, 4), 38), ((3, 58, 36), (0, 38, 4), 36)],
 'squeeze': [((0.1, 122, 58), (0, 30, 2), 38), ((0.1, 112, 50), (0, 32, 3), 38)],
 'sideways': [((-36, 88, 74), (0, 26, 6), 40), ((-26, 82, 62), (0, 28, 6), 40)],
 'less': [((100, 22, 6), (0, 21, 7), 40), ((90, 22, 6), (0, 21, 7), 40)],
 'catch': [((0, 125, 165), (0, 22, 0), 38), ((0, 104, 135), (0, 26, 0), 38)],
 'end': [((-32, 72, 88), (0, 27, 2), 40), ((26, 76, 92), (0, 26, 2), 40)],
}
SHADOW = {n: ((0, 25, 0), 75) for n in NAMES}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 5.0
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
