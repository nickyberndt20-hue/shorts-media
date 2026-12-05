import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M

TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']; DUR = TM['total']
def wt(sent, word, which='t0', occ=0):
    k = 0
    for w in WORDS:
        if w['s'] == sent and w['w'].strip(".,?!:'").lower().startswith(word.lower()):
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

SENT_NAMES = ['hook', 'secret', 'cracks', 'water', 'lumps', 'badly', 'sloppy', 'quick', 'through', 'wait', 'nope', 'heal', 'end']
EXTRA = [('hook2', wt(0, 'heals') - 0.06), ('secret2', wt(1, 'mistake') - 0.06), ('water2', wt(3, 'wall') - 0.06),
         ('lumps2', wt(4, 'tiny') - 0.06), ('badly2', wt(5, 'mixed') - 0.06), ('sloppy2', wt(6, 'not') - 0.06),
         ('quick2', wt(7, 'which') - 0.06), ('through2', wt(8, 'all') - 0.06), ('wait2', wt(9, 'lumps') - 0.06),
         ('nope2', wt(10, 'when') - 0.06), ('nope3', wt(10, 'water') - 0.06), ('heal2', wt(11, 'fills') - 0.06),
         ('end2', wt(12, 'heals') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] in '23' else n

T_HEALS = wt(0, 'heals'); T_CRACKS0 = wt(0, 'cracks'); T_SECRET = wt(1, 'secret'); T_MISTAKE = wt(1, 'mistake')
T_EVERY = wt(2, 'every'); T_CRACKS = wt(2, 'cracks'); T_WATER = wt(3, 'water'); T_FALL = wt(3, 'falling')
T_SCI = wt(4, 'scientists'); T_WHITE = wt(4, 'white'); T_BADLY = wt(5, 'badly'); T_SLOPPY = wt(6, 'sloppy'); T_NOT = wt(6, 'not')
T_QUICK = wt(7, 'quicklime'); T_HOT = wt(7, 'hot'); T_LUMPS8 = wt(8, 'lumps'); T_ALL = wt(8, 'all'); T_WAIT = wt(9, 'wait')
T_WEAK = wt(9, 'weaker'); T_NOPE = wt(10, 'nope'); T_HITS = wt(10, 'hits'); T_WATER10 = wt(10, 'water'); T_DISS = wt(11, 'dissolves')
T_FILLS = wt(11, 'fills'); T_STONE = wt(11, 'stone'); T_WOULD = wt(12, 'would'); T_HEALS12 = wt(12, 'heals')
T_BALL = T_NOPE

STONE = (0.76, 0.70, 0.60); CONC = (0.62, 0.61, 0.58); LIME = (0.97, 0.96, 0.92); CRACK = (0.08, 0.07, 0.07); WATERC = (0.35, 0.6, 0.95)
BG = (0.80, 0.87, 0.95)
SETS = dict(arch=0.0, modern=-30.0, lab=30.0, mix=60.0)
def set_of(n):
    b = base(n)
    return {'hook': 'arch', 'end': 'arch', 'secret': 'lab', 'cracks': 'modern', 'water': 'modern', 'lumps': 'lab', 'badly': 'mix',
            'sloppy': 'mix', 'quick': 'mix', 'through': 'lab', 'wait': 'lab', 'nope': 'lab', 'heal': 'lab'}[b]
def BG_FOR(t):
    return (0.18, 0.19, 0.22) if set_of(shot_of(t)[1]) == 'lab' else BG
def SHADOW_FOR(n, t):
    s_ = set_of(n)
    if s_ == 'arch': return ((0, 3, 0), 9)
    return ((SETS[s_], 1.0, 0), 4)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28)); r.mesh('ico', g.icosphere())
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ell', g.superellipsoid(1, 1, 16, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def align(u):
    u = np.asarray(u, float); u = u/(np.linalg.norm(u) + 1e-9)
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    return R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); L = np.linalg.norm(p1 - p0) + 1e-9
    return M(T(*p0), align(p1 - p0), S(r, L, r))

RNG = np.random.default_rng(5)
def crack_path(n, x0, y0, x1, y1, jag, seed):
    rg = np.random.default_rng(seed)
    P = []
    for k in range(n + 1):
        u = k/n
        P.append(np.array([x0 + (x1 - x0)*u + (rg.uniform(-jag, jag) if 0 < k < n else 0), y0 + (y1 - y0)*u + (rg.uniform(-jag, jag)*0.4 if 0 < k < n else 0)]))
    return P
def draw_crack(r, I, P, z, X, Y, grow, fill, w=0.03, wfac=1.0):
    """grow 0..1 = how far the crack has run; fill 0..1 = how much of it is healed (white new stone)"""
    nseg = len(P) - 1
    for k in range(nseg):
        u0 = k/nseg
        if grow <= u0: break
        f = cl((grow - u0)*nseg)
        a = P[k]; b = P[k] + (P[k+1] - P[k])*f
        healed = fill > u0 + 0.5/nseg
        col = LIME if healed else CRACK
        I.append(it(r, 'cyl', seg((X + a[0], Y + a[1], z), (X + b[0], Y + b[1], z), w*wfac*(1.0 if not healed else 0.9)), col,
                    emis=0.25 if healed else 0.0, spec=0.1))

# ---------- arch (hook / end) ----------
ARCH_CRACK = crack_path(8, -0.2, 3.4, 0.3, 1.0, 0.25, 3)
def arch_set(r, I, t):
    k, n, a, b = shot_of(t)
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(60, 0.1, 60)), (0.55, 0.6, 0.4)))
    I.append(it(r, 'box', M(T(0, -0.02, 6), S(60, 0.04, 6)), (0.3, 0.5, 0.75), spec=0.6))   # harbour water
    # three arches on piers
    for kx in (-4.0, 0.0, 4.0):
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(kx + sgn*1.55, 1.4, 0), S(0.9, 2.8, 1.4)), STONE, spec=0.1))
        for j in range(9):
            a0 = math.pi*j/9; a1 = math.pi*(j + 1)/9; am = (a0 + a1)/2
            c = np.array([kx + 1.55*math.cos(am), 2.8 + 1.55*math.sin(am), 0])
            I.append(it(r, 'box', M(T(*c), R((0, 0, 1), am - math.pi/2), S(0.55, 0.9, 1.4)), STONE, spec=0.1))
    I.append(it(r, 'box', M(T(0, 4.75, 0), S(12.6, 0.7, 1.4)), STONE, spec=0.1))
    for sx in (-6.0, -2.0, 2.0, 6.0):
        I.append(it(r, 'box', M(T(sx, 3.6, 0), S(1.8, 1.7, 1.4)), STONE, spec=0.1))
    for kx in range(-12, 13):  # stone joints on top band
        I.append(it(r, 'box', M(T(kx*0.5, 4.75, 0.705), S(0.02, 0.68, 0.01)), (0.6, 0.55, 0.47)))
    # crack on the centre-right pier face
    grow = 1.0; fill = 0.0
    if n == 'hook': grow = ss(0.1, T_CRACKS0, t)*0.3 + 0.7; fill = 0.0
    if n == 'hook2': fill = ss(T_HEALS, T_HEALS + 1.0, t)
    if base(n) == 'end':
        grow = 1.0; fill = ss(T_HEALS12, T_HEALS12 + 0.8, t) if n == 'end2' else 0.0
    draw_crack(r, I, ARCH_CRACK, 0.71, 1.55, 0.0, grow, fill, w=0.028)

# ---------- modern wall (cracks / water) ----------
MOD_CRACK = crack_path(10, -0.9, 2.6, 0.8, 0.2, 0.35, 8)
def modern_set(r, I, t):
    X = SETS['modern']
    k, n, a, b = shot_of(t)
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.5, 0.52, 0.5)))
    I.append(it(r, 'box', M(T(X, 1.4, 0), S(2.6, 2.8, 0.4)), CONC, spec=0.1))
    grow = ss(T_CRACKS - 0.1, T_CRACKS + 0.4, t) if base(n) == 'cracks' else 1.0
    wf = 1.0 + (1.2*ss(T_WATER, T_FALL + 0.5, t) if base(n) == 'water' else 0.0)
    draw_crack(r, I, MOD_CRACK, 0.21, X, 0.0, grow, 0.0, w=0.03, wfac=wf)
    # chunks falling off
    if base(n) == 'water':
        for j in range(5):
            tf = T_FALL + j*0.08; d = max(0.0, t - tf)
            p0 = np.array([X - 0.2 + j*0.15, 1.2 + 0.2*j, 0.25])
            p = p0 + np.array([0.3*d*(j - 2), -4.9*d*d, 1.2*d])
            p[1] = max(0.08, p[1])
            I.append(it(r, 'ico', M(T(*p), R((1, 1, 0), d*6 + j), S(0.12 + 0.03*(j % 2))), CONC))

# ---------- lab block (lumps, crack hitting a lump, healing) ----------
LUMPS = [(-0.55, 0.45), (0.35, 0.7), (-0.15, -0.25), (0.6, -0.45), (-0.7, -0.7), (0.1, 0.15), (0.75, 0.25), (-0.4, 0.0)]
AGG = [(RNG.uniform(-0.9, 0.9), RNG.uniform(-0.9, 0.9), RNG.uniform(0.04, 0.09)) for _ in range(40)]
LAB_CRACK = [np.array(p) for p in ((-1.0, 0.95), (-0.75, 0.62), (-0.62, 0.48), (-0.45, 0.3), (-0.3, 0.12), (-0.18, -0.05), (-0.15, -0.25))]
def lab_set(r, I, t):
    X = SETS['lab']; Y = 1.2; Zf = 0.31
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.28, 0.28, 0.3), spec=0.3))
    I.append(it(r, 'box', M(T(X, 0.1, 0), S(2.6, 0.2, 1.0)), (0.4, 0.38, 0.36)))
    I.append(it(r, 'box', M(T(X, Y, 0), S(2.0, 2.0, 0.6)), CONC, spec=0.1))
    for (ax, ay, rr) in AGG:
        I.append(it(r, 'ico', M(T(X + ax, Y + ay, Zf - rr*0.5), S(rr)), (0.5, 0.47, 0.42)))
    lump_glow = 0.0
    if bn == 'wait': lump_glow = 0.5 + 0.3*math.sin(t*12)
    show = 1.0
    if bn == 'lumps': show = eob((t - T_WHITE + 0.1)/0.35)
    for j, (lx, ly) in enumerate(LUMPS):
        rr = 0.11*show
        if bn == 'heal' and j == 2: rr *= 1 - 0.6*ss(T_DISS, T_FILLS + 0.5, t)
        if bn == 'through': rr *= eob((t - (T_LUMPS8 + j*0.12))/0.3)
        if rr < 0.005: continue
        col = tuple(np.array(LIME)*(1 - lump_glow) + np.array([1.0, 0.3, 0.2])*lump_glow)
        I.append(it(r, 'sph', M(T(X + lx, Y + ly, Zf - 0.03), S(rr, rr, rr*0.6)), col, spec=0.3, emis=0.2 + 0.4*lump_glow))
    # crack: runs in "nope", stops at the lump, heals in "heal"
    grow = 0.0; fill = 0.0
    if bn == 'nope': grow = ss(T_NOPE + 0.2, T_HITS + 0.2, t)
    if bn == 'heal': grow = 1.0; fill = ss(T_FILLS - 0.1, T_STONE + 0.3, t)
    if bn == 'secret' and n == 'secret2': grow = 1.0
    if grow > 0: draw_crack(r, I, LAB_CRACK, Zf + 0.005, X, Y, grow, fill, w=0.02, wfac=1.2)
    # magnifier for "scientists"
    if bn == 'lumps':
        mx = X - 0.55 + 0.45*ss(T_WHITE, T_WHITE + 0.6, t); my = Y + 0.45
        I.append(it(r, 'cyl', M(T(mx, my, Zf + 0.25), R((1, 0, 0), math.pi/2), S(0.32, 0.04, 0.32)), (0.85, 0.95, 1.0), alpha=0.25, fres=0.5, order=2, center=(mx, my, 0.6)))
        I.append(it(r, 'cyl', M(T(mx, my, Zf + 0.25), R((1, 0, 0), math.pi/2), S(0.34, 0.03, 0.34)), (0.15, 0.15, 0.17), spec=0.8))
        I.append(it(r, 'cyl', seg((mx + 0.24, my - 0.24, Zf + 0.25), (mx + 0.7, my - 0.7, Zf + 0.3), 0.05), (0.3, 0.2, 0.12)))

# ---------- mixing trough (badly / sloppy / quicklime) ----------
def mix_set(r, I, t):
    X = SETS['mix']
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.62, 0.52, 0.38)))
    W_, D_ = 2.2, 1.2
    for (cx, cz, sx, sz) in ((0, -D_/2, W_, 0.1), (0, D_/2, W_, 0.1), (-W_/2, 0, 0.1, D_), (W_/2, 0, 0.1, D_)):
        I.append(it(r, 'box', M(T(X + cx, 0.35, cz), S(sx, 0.7, sz)), (0.45, 0.3, 0.17), spec=0.2))
    hot = ss(T_QUICK, T_HOT + 0.3, t) if bn == 'quick' else 0.0
    mcol = tuple(np.array(CONC)*(1 - hot*0.6) + np.array([1.0, 0.5, 0.2])*hot*0.6)
    I.append(it(r, 'box', M(T(X, 0.55, 0), S(W_ - 0.1, 0.04, D_ - 0.1)), mcol, spec=0.2, emis=0.35*hot))
    rg = np.random.default_rng(2)
    for j in range(14):
        lx = rg.uniform(-0.9, 0.9); lz = rg.uniform(-0.45, 0.45)
        bob = 0.02*math.sin(t*5 + j)
        I.append(it(r, 'sph', M(T(X + lx, 0.58 + bob, lz), S(0.07, 0.045, 0.07)), LIME, spec=0.3, emis=0.15))
    # paddle stirring
    ang = t*3.0
    px, pz = X + 0.5*math.cos(ang), 0.3*math.sin(ang)
    I.append(it(r, 'cyl', seg((px, 0.45, pz), (px - 0.3, 1.9, pz + 0.2), 0.04), (0.5, 0.35, 0.2)))
    I.append(it(r, 'box', M(T(px, 0.5, pz), R((0, 1, 0), -ang), S(0.3, 0.2, 0.04)), (0.5, 0.35, 0.2)))
    # sloppy: big red X
    if bn == 'sloppy' and n == 'sloppy2':
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(X, 1.1, 0.8), R((0, 0, 1), sgn*0.785), S(1.6*sc2, 0.18*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t)
    I = []
    s_ = set_of(n)
    {'arch': arch_set, 'modern': modern_set, 'lab': lab_set, 'mix': mix_set}[s_](r, I, t)
    return I

PS = RNG.random((600, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n); out = []
    if bn == 'water' or (bn == 'nope' and t > T_WATER10 - 0.1) or (bn == 'heal' and t < T_FILLS):
        if bn == 'water':
            X = SETS['modern']; P = MOD_CRACK; z = 0.24; Y = 0.0
        else:
            X = SETS['lab']; P = LAB_CRACK; z = 0.33; Y = 1.2
        for kk in range(160):
            sd = PS[kk]; u = (t*0.7 + sd[0]) % 1
            seg_i = min(len(P) - 2, int(u*(len(P) - 1))); f = u*(len(P) - 1) - seg_i
            p = P[seg_i] + (P[seg_i + 1] - P[seg_i])*f
            out.append([X + p[0] + (sd[1] - 0.5)*0.04, Y + p[1] + (sd[2] - 0.5)*0.04, z + 0.01, 0.013, *WATERC])
        if bn == 'water':  # rain on the wall
            for kk in range(150):
                sd = PS[200 + kk]; u = (t*1.6 + sd[0]) % 1
                out.append([X + (sd[1] - 0.5)*3, 3.2 - u*3.2, 0.4 + sd[2]*0.8, 0.012, 0.6, 0.75, 1.0])
    if bn == 'quick':   # steam
        hot = ss(T_QUICK, T_HOT + 0.3, t)
        for kk in range(int(220*hot)):
            sd = PS[kk]; u = (t*0.5 + sd[0]) % 1
            out.append([SETS['mix'] + (sd[1] - 0.5)*2.0 + 0.2*math.sin(u*6 + kk), 0.6 + u*1.8, (sd[2] - 0.5)*1.0, 0.05*(1 - u) + 0.01, 0.95, 0.95, 0.95])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    Xl = SETS['lab']
    return dict(crackA=np.array([1.55 + 0.1, 2.3, 0.72]), lump=np.array([Xl - 0.15, 1.2 - 0.25, 0.33]), lump2=np.array([Xl - 0.55, 1.65, 0.33]),
                crackM=np.array([SETS['modern'] - 0.2, 1.4, 0.22]), mix=np.array([SETS['mix'], 0.6, 0.2]), block=np.array([Xl + 0.7, 2.1, 0.3]))

IMPACTS = sorted([(0.2, 1.0), (T_HEALS, 0.6), (T_MISTAKE, 0.6), (T_CRACKS, 1.0), (T_FALL, 0.9), (T_WHITE, 0.5), (T_NOT, 0.9),
                  (T_HOT, 0.7), (T_WAIT, 0.8), (T_NOPE, 1.0), (T_HITS + 0.2, 0.7), (T_FILLS, 0.6)])
GLITCH = [T_NOT, T_WAIT, T_MISTAKE]

Xm, Xl, Xx = SETS['modern'], SETS['lab'], SETS['mix']
C = {
 'hook': [((5.5, 3.2, 8.5), (1.2, 2.4, 0.3), 44), ((4.2, 2.8, 6.2), (1.4, 2.3, 0.4), 42)],
 'hook2': [((2.3, 2.2, 2.4), (1.6, 2.1, 0.7), 44), ((2.2, 2.15, 2.1), (1.6, 2.1, 0.7), 42)],
 'secret': [((Xl + 0.6, 1.6, 3.0), (Xl, 1.2, 0), 42), ((Xl + 0.4, 1.5, 2.6), (Xl, 1.2, 0), 40)],
 'secret2': [((Xl - 0.3, 1.3, 1.3), (Xl - 0.3, 1.25, 0.3), 46), ((Xl - 0.25, 1.25, 1.1), (Xl - 0.3, 1.2, 0.3), 44)],
 'cracks': [((Xm + 1.0, 1.6, 4.2), (Xm, 1.4, 0), 44), ((Xm + 0.7, 1.5, 3.6), (Xm, 1.4, 0), 42)],
 'water': [((Xm - 1.2, 1.8, 3.6), (Xm, 1.3, 0), 44), ((Xm - 1.0, 1.7, 3.2), (Xm, 1.3, 0), 42)],
 'water2': [((Xm + 0.4, 0.8, 3.0), (Xm, 0.9, 0), 46), ((Xm + 0.5, 0.7, 3.4), (Xm, 0.8, 0), 48)],
 'lumps': [((Xl, 1.3, 3.2), (Xl, 1.2, 0), 44), ((Xl, 1.3, 2.8), (Xl, 1.2, 0), 42)],
 'lumps2': [((Xl - 0.2, 1.5, 2.1), (Xl - 0.2, 1.45, 0.3), 44), ((Xl - 0.1, 1.5, 1.9), (Xl - 0.1, 1.45, 0.3), 42)],
 'badly': [((Xx + 1.6, 2.4, 3.0), (Xx, 0.6, 0), 44), ((Xx + 1.3, 2.2, 2.6), (Xx, 0.6, 0), 42)],
 'badly2': [((Xx - 1.0, 1.7, 2.0), (Xx, 0.6, 0), 42), ((Xx - 0.8, 1.6, 1.8), (Xx, 0.6, 0), 40)],
 'sloppy': [((Xx, 2.8, 2.2), (Xx, 0.6, 0), 44), ((Xx, 2.6, 2.0), (Xx, 0.6, 0), 42)],
 'sloppy2': [((Xx, 1.6, 3.6), (Xx, 0.9, 0), 44), ((Xx, 1.5, 3.2), (Xx, 0.9, 0), 44)],
 'quick': [((Xx + 1.8, 1.8, 2.6), (Xx, 0.9, 0), 46), ((Xx + 1.5, 1.7, 2.3), (Xx, 1.0, 0), 44)],
 'quick2': [((Xx - 0.6, 1.0, 2.2), (Xx, 1.1, 0), 46), ((Xx - 0.5, 0.9, 2.0), (Xx, 1.2, 0), 46)],
 'through': [((Xl + 0.9, 1.6, 3.2), (Xl, 1.2, 0), 44), ((Xl + 0.6, 1.5, 2.9), (Xl, 1.2, 0), 42)],
 'through2': [((Xl - 0.9, 1.0, 2.8), (Xl, 1.2, 0), 44), ((Xl - 0.7, 1.0, 2.6), (Xl, 1.2, 0), 42)],
 'wait': [((Xl, 1.2, 2.4), (Xl, 1.15, 0), 46), ((Xl, 1.2, 2.2), (Xl, 1.15, 0), 44)],
 'wait2': [((Xl - 0.15, 1.0, 1.3), (Xl - 0.15, 0.95, 0.3), 44), ((Xl - 0.15, 1.0, 1.15), (Xl - 0.15, 0.95, 0.3), 42)],
 'nope': [((Xl - 0.2, 1.4, 2.6), (Xl - 0.4, 1.3, 0), 42), ((Xl - 0.25, 1.35, 2.3), (Xl - 0.4, 1.25, 0), 40)],
 'nope2': [((Xl - 0.5, 1.5, 1.6), (Xl - 0.5, 1.35, 0.3), 44), ((Xl - 0.35, 1.25, 1.4), (Xl - 0.3, 1.1, 0.3), 42)],
 'nope3': [((Xl - 0.2, 1.0, 1.2), (Xl - 0.25, 1.0, 0.3), 44), ((Xl - 0.2, 0.98, 1.05), (Xl - 0.2, 0.98, 0.3), 42)],
 'heal': [((Xl - 0.3, 1.15, 1.4), (Xl - 0.3, 1.1, 0.3), 44), ((Xl - 0.3, 1.15, 1.25), (Xl - 0.3, 1.1, 0.3), 42)],
 'heal2': [((Xl + 0.3, 1.5, 2.2), (Xl - 0.4, 1.3, 0.3), 42), ((Xl + 0.2, 1.4, 2.0), (Xl - 0.4, 1.3, 0.3), 42)],
 'end': [((3.0, 2.3, 3.0), (1.55, 2.1, 0.6), 44), ((4.0, 2.6, 5.0), (1.4, 2.3, 0.4), 44)],
 'end2': [((6.5, 3.4, 10.0), (1.1, 2.4, 0.3), 44), ((5.5, 3.2, 8.5), (1.2, 2.4, 0.3), 44)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    zf = {'arch': 1.0, 'mix': 1.15}.get(set_of(n), 1.7)
    e = tg + (e - tg)*zf
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
