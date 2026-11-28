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
def eob(t):  # ease out back (overshoot)
    t = cl(t); c = 1.7; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

GA = 0.7175
Y_FOOT, Y_WEB, Y_HEAD, Y_TOP = 0.40, 0.412, 0.53, 0.57
X0, X1 = -50.0, 90.0
SL = 0.6
JOINTS = [3.0 + 6*k for k in range(-8, 15)]

# ---------------- shots: one per sentence ----------------
NAMES = ['hook', 'spaghetti', 'grow', 'snaps', 'gaps', 'notclose', 'clack', 'hammer', 'insane', 'welded',
         'kinkagain', 'nope', 'stretch', 'relax', 'concrete', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]

# key times
T_SPAG = wt(1, 'spaghetti'); T_MILE = wt(2, 'one'); T_SNAP = wt(3, 'snaps')
T_GAPS = wt(4, 'gaps'); T_NOT = wt(5, 'not')
CLACKS = [wt(6, 'clack', occ=k) for k in range(3)]
T_INSANE = wt(8, 'insane'); T_WELD = wt(9, 'welded'); T_ENDLESS = wt(9, 'endless')
T_KINKS = wt(10, 'kinks'); T_NOPE = wt(11, 'nope'); T_TRICK = wt(11, 'trick')
T_STRETCH = wt(12, 'stretch'); T_SUN = wt(13, 'sun'); T_RELAX = wt(13, 'relaxes')
T_CONC = wt(14, 'concrete'); T_INCH = wt(14, 'inch')

def heat(t):
    k, n, a, b = shot_of(t)
    if n == 'hook': return 1.0
    if n == 'spaghetti': return ss(wt(1, 'summer') - 0.3, wt(1, 'summer') + 0.5, t)
    if n in ('grow', 'snaps'): return 1.0
    if n == 'kinkagain': return ss(a, a + 0.6, t)
    if n == 'nope': return 1.0 - ss(T_NOPE, T_NOPE + 0.5, t)
    if n == 'relax': return ss(T_SUN - 0.2, T_SUN + 0.6, t)
    return 0.0
def kink(t):
    k, n, a, b = shot_of(t)
    if n == 'hook': return 0.55
    if n == 'spaghetti': return 0.55*eob((t - T_SPAG + 0.15)/0.7)
    if n == 'snaps': return 0.55*eob((t - T_SNAP + 0.05)/0.35)
    if n == 'kinkagain': return 0.10*ss(T_KINKS - 0.2, T_KINKS + 0.4, t)*(0.6 + 0.4*math.sin(t*9))
    if n == 'nope': return 0.10*(1 - ss(T_NOPE - 0.05, T_NOPE + 0.15, t))
    return 0.0
KX0, KW = 9.0, 2.4
def zoff(x, t):
    A = kink(t)
    if A <= 0: return np.zeros_like(x)
    u = (x - KX0)/KW
    return A*2.33*u*np.exp(-u*u)
def gap_w(t):
    k, n, a, b = shot_of(t)
    if n == 'gaps': return 0.05*eob((t - T_GAPS + 0.05)/0.35)
    if n in ('notclose', 'clack', 'hammer', 'insane'): return 0.05
    if n == 'welded': return 0.05*(1 - ease((t - T_WELD + 0.2)/0.5))
    return 0.0
def welded_on(t):
    n = shot_of(t)[1]
    return NAMES.index(n) >= NAMES.index('welded') and not (n == 'welded' and t < T_WELD - 0.2)
def concrete(t):
    n = shot_of(t)[1]
    if n == 'concrete': return ease((t - T_CONC + 0.1)/0.5)
    return 1.0 if n == 'end' else 0.0
def clips(t):
    n = shot_of(t)[1]
    if n == 'concrete': return eob((t - T_INCH + 0.6)/0.3)
    return 1.0 if n == 'end' else 0.0
def grow(t):
    if shot_of(t)[1] == 'grow': return ease((t - T_MILE + 0.2)/1.8)
    return 0.0
def damage(t):
    n = shot_of(t)[1]
    if n == 'hammer': return ss(st(7) + 0.3, en(7), t)
    if n == 'insane': return 1.0
    return 0.0

# ---------------- meshes ----------------
def sweep_rect(P, w, y0, y1):
    d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
    nrm = np.c_[-d[:, 1], d[:, 0]]
    L = P + nrm*w; Rr = P - nrm*w
    def v3(Q, y): return np.c_[Q[:, 0], np.full(len(Q), y), Q[:, 1]]
    tri = []
    def strip(A, B, nA, nB):
        a0, a1, b0, b1 = A[:-1], A[1:], B[:-1], B[1:]
        na0, na1, nb0, nb1 = nA[:-1], nA[1:], nB[:-1], nB[1:]
        p = np.stack([a0, b0, b1, a0, b1, a1], 1).reshape(-1, 3); n = np.stack([na0, nb0, nb1, na0, nb1, na1], 1).reshape(-1, 3)
        tri.append(np.hstack([p, n]))
    up = np.tile([0, 1, 0.], (len(P), 1)); dn = -up
    nl = np.c_[nrm[:, 0], np.zeros(len(P)), nrm[:, 1]]
    strip(v3(Rr, y1), v3(L, y1), up, up); strip(v3(L, y0), v3(Rr, y0), dn, dn)
    strip(v3(L, y1), v3(L, y0), nl, nl); strip(v3(Rr, y0), v3(Rr, y1), -nl, -nl)
    for idx, sgn in ((0, -1), (-1, 1)):
        dd = np.r_[d[idx, 0], 0, d[idx, 1]]*sgn
        q = [np.r_[L[idx, 0], y0, L[idx, 1]], np.r_[Rr[idx, 0], y0, Rr[idx, 1]], np.r_[Rr[idx, 0], y1, Rr[idx, 1]], np.r_[L[idx, 0], y1, L[idx, 1]]]
        order = (0, 1, 2, 0, 2, 3) if sgn > 0 else (0, 2, 1, 0, 3, 2)
        tri.append(np.array([np.r_[q[i], dd] for i in order]))
    return np.vstack(tri).astype('f4')
def rail_mesh(segs, zc, t, dens):
    parts = []
    for (a, b) in segs:
        n = max(2, int((b-a)/dens))
        xs = np.linspace(a, b, n+1)
        P = np.c_[xs, zc + zoff(xs, t)]
        parts += [sweep_rect(P, 0.075, Y_FOOT, Y_WEB), sweep_rect(P, 0.009, Y_WEB, Y_HEAD), sweep_rect(P, 0.036, Y_HEAD, Y_TOP)]
    return np.vstack(parts)
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder()); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())
    r.mesh('ell', g.superellipsoid(1, 1, 24, 36)); r.mesh('rb', g.superellipsoid(0.25, 0.25, 20, 40))
    r.mesh('car', g.superellipsoid(0.2, 0.15, 24, 48))

STEEL = (0.55, 0.56, 0.60); HOT = (1.0, 0.42, 0.14)
WOOD = np.array([0.40, 0.28, 0.18]); CONC = np.array([0.72, 0.72, 0.70])
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def rail_segments(t):
    n = shot_of(t)[1]
    if n == 'grow': return [(X0, 0.0 + 0.45*grow(t))]
    gw = gap_w(t)
    if gw < 0.001: return [(X0, X1)]
    segs = []; a = X0
    for j in JOINTS:
        segs.append((a, j - gw/2)); a = j + gw/2
    segs.append((a, X1)); return segs

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'ell', M(T(*e), S(300)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'ell', M(T(e[0]-110, e[1]+190, e[2]+125), S(9)), (1.0, 0.93, 0.6), emis=1.0, noshadow=True))
    I.append(it(r, 'box', M(T(20, -0.05, 0), S(500, 0.1, 500)), (0.46, 0.54, 0.30), spec=0.02))
    I.append(it(r, 'box', M(T(20, 0.15, 0), S(X1-X0+40, 0.30, 3.6)), (0.56, 0.55, 0.53), spec=0.05, mat=5))
    for sgn in (-1, 1):
        I.append(it(r, 'box', M(T(20, 0.07, sgn*2.05), R((1, 0, 0), sgn*0.5), S(X1-X0+40, 0.08, 0.75)), (0.54, 0.53, 0.51), spec=0.05, mat=5))
    cc = concrete(t); col = tuple(WOOD*(1-cc) + CONC*cc)
    xs = np.arange(math.ceil(X0/SL)*SL, X1, SL)
    zz = zoff(xs, t); dz = np.gradient(zz, xs)
    cp = clips(t)
    for x, z_, s_ in zip(xs, zz, dz):
        if abs(x - e[0]) > 75: continue
        ang = -math.atan(s_)
        I.append(it(r, 'box', M(T(x, 0.32, z_), R((0, 1, 0), ang), S(0.24 + 0.02*cc, 0.16, 2.6)), col, spec=0.05 + 0.1*cc))
        if cp > 0 and abs(x - e[0]) < 25:
            for sgn in (-1, 1):
                for side in (-1, 1):
                    y = 0.42 + 0.35*(1-cp)
                    I.append(it(r, 'box', M(T(x, y, z_ + sgn*GA + side*0.09), R((0, 1, 0), ang), S(0.06, 0.03, 0.05)), (0.25, 0.27, 0.32), spec=0.6))
    h = heat(t)
    rc = tuple(np.array(STEEL)*(1-h) + np.array(HOT)*h)
    dens = 0.2 if kink(t) > 0 else 1000
    for sgn in (-1, 1):
        mm = r.mesh(f'rail{sgn}', rail_mesh(rail_segments(t), sgn*GA, t, dens))
        I.append(dict(mesh=mm, model=np.eye(4, dtype='f4'), col=rc, spec=0.7, shin=80, emis=0.45*h))
    gw = gap_w(t)
    if gw > 0.002:
        fade = (1 - ss(T_WELD - 0.3, T_WELD + 0.1, t)) if n == 'welded' else 1
        for j in JOINTS:
            if abs(j - e[0]) > 30: continue
            for sgn in (-1, 1):
                for side in (-1, 1):
                    I.append(it(r, 'box', M(T(j, 0.47, sgn*GA + side*0.022), S(0.6, 0.08, 0.014*fade + 0.0001)), (0.35, 0.36, 0.38), spec=0.4))
                    for bx in (-0.2, -0.07, 0.07, 0.2):
                        I.append(it(r, 'cyl', M(T(j+bx, 0.47, sgn*GA + side*0.03), R((1, 0, 0), math.pi/2*side), S(0.014, 0.02*fade+0.0001, 0.014)), (0.3, 0.3, 0.32), spec=0.5))
                dm = damage(t)
                if dm > 0:
                    for dx in (-1, 1):
                        I.append(it(r, 'box', M(T(j + dx*(gw/2 + 0.03), Y_TOP - 0.004*dm, sgn*GA), S(0.06, 0.012, 0.074)), (0.22, 0.17, 0.14), spec=0.1))
    if welded_on(t) and n != 'grow':
        glow = (1 - ss(T_WELD + 0.3, T_WELD + 2.0, t)) if n == 'welded' else 0.0
        for j in JOINTS:
            if abs(j - e[0]) > 30: continue
            for sgn in (-1, 1):
                I.append(it(r, 'box', M(T(j, 0.49, sgn*GA), S(0.04, 0.13, 0.08)),
                            tuple(np.array([0.42, 0.42, 0.44])*(1-glow) + np.array([1.0, 0.7, 0.3])*glow), emis=glow, spec=0.4))
    if n in ('clack', 'hammer', 'notclose'):
        I += bogie(r, t)
    if n == 'hook':
        I += train(r, t, x0=60 - (t)*9.0, dirn=-1)
    if n == 'end':
        I += train(r, t, x0=-25 + (t - st(15))*18, dirn=1)
    return I

# bogie motion, tuned so wheel hits line up with the three "clack"s
V_CL = 2.5/max(0.2, (CLACKS[1] - CLACKS[0]))
def bogie_x(t):
    n = shot_of(t)[1]
    if n == 'clack': return (3.0 - 1.25) + (t - CLACKS[0])*V_CL
    if n == 'hammer':
        a = st(7) - 0.08; u = (t - a)
        return -6 + (u*22.0) % 30
    if n == 'notclose': return -4.0
    return -100
def wheel_bump(x):
    b = 0.0
    for j in JOINTS:
        u = (x - j)
        if -0.05 < u < 0.05: b = min(b, -0.016*math.exp(-(u/0.03)**2))
        elif 0.05 <= u < 0.4: b += 0.008*math.sin((u-0.05)/0.35*math.pi*2)*math.exp(-(u-0.05)*7)
    return b
def bogie(r, t):
    I = []; bx = bogie_x(t)
    for ox in (-1.25, 1.25):
        x = bx + ox; y = Y_TOP + 0.46 + wheel_bump(x)
        rot = -(x/0.46)
        for sgn in (-1, 1):
            Wm = M(T(x, y, sgn*(GA+0.01)), R((0, 0, 1), rot), R((1, 0, 0), math.pi/2))
            I.append(it(r, 'cyl', M(Wm, T(0, -0.065, 0), S(0.46, 0.13, 0.46)), (0.32, 0.33, 0.36), spec=0.7, shin=70))
            I.append(it(r, 'cyl', M(T(x, y, sgn*(GA-0.07)), R((0, 0, 1), rot), R((1, 0, 0), math.pi/2), T(0, -0.012, 0), S(0.50, 0.024, 0.50)), (0.30, 0.31, 0.34), spec=0.6))
            for sp in range(6):
                a = rot + sp*math.pi/3
                I.append(it(r, 'box', M(T(x, y, sgn*(GA+0.075)), R((0, 0, 1), a), T(0.2, 0, 0), S(0.3, 0.05, 0.02)), (0.45, 0.46, 0.5), spec=0.5))
        I.append(it(r, 'cyl', M(T(x, y, 0), R((1, 0, 0), math.pi/2), T(0, -0.9, 0), S(0.08, 1.8, 0.08)), (0.4, 0.41, 0.44), spec=0.6))
    yb = Y_TOP + 0.46 + 0.5*(wheel_bump(bx-1.25) + wheel_bump(bx+1.25))
    for sgn in (-1, 1):
        I.append(it(r, 'rb', M(T(bx, yb + 0.05, sgn*1.0), S(1.75, 0.16, 0.08)), (0.20, 0.22, 0.26), spec=0.4))
    I.append(it(r, 'rb', M(T(bx, yb + 0.22, 0), S(0.5, 0.1, 1.1)), (0.22, 0.24, 0.28), spec=0.4))
    return I
def train(r, t, x0, dirn):
    I = []
    for c in range(3):
        cx = x0 - dirn*c*19.5
        I.append(it(r, 'car', M(T(cx, 2.35, 0), S(9.4, 1.55, 1.45)), (0.94, 0.95, 0.96), spec=0.6, shin=80))
        I.append(it(r, 'car', M(T(cx, 2.0, 0), S(9.42, 0.16, 1.47)), (0.88, 0.25, 0.22), spec=0.5))
        for w in range(9):
            for zs in (-1, 1):
                I.append(it(r, 'rb', M(T(cx - 7.5 + w*1.9, 2.7, zs*1.44), S(0.6, 0.35, 0.03)), (0.15, 0.2, 0.28), spec=1.0, shin=120))
        for ox in (-7.0, 7.0):
            for sgn in (-1, 1):
                I.append(it(r, 'cyl', M(T(cx+ox, 1.03, sgn*GA), R((1, 0, 0), math.pi/2), T(0, -0.07, 0), S(0.46, 0.14, 0.46)), (0.25, 0.26, 0.3), spec=0.6))
    I.append(it(r, 'ell', M(T(x0 + dirn*9.0, 2.2, 0), S(2.6, 1.4, 1.45)), (0.94, 0.95, 0.96), spec=0.6, shin=80))
    I.append(it(r, 'ell', M(T(x0 + dirn*10.0, 2.65, 0), S(1.4, 0.55, 1.2)), (0.12, 0.16, 0.24), spec=1.0, shin=120))
    if dirn < 0:  # headlights
        for zs in (-0.8, 0.8):
            I.append(it(r, 'sph', M(T(x0 - 11.3, 1.6, zs), S(0.18)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))
    return I

# ---------------- particles ----------------
_cells = {}
def stone_cell(c):
    if c in _cells: return _cells[c]
    rg = np.random.default_rng(1000 + c)
    n = 420
    x = c + rg.random(n); z = rg.uniform(-1.78, 1.78, n)
    inner = np.abs(z) < 1.32
    y = np.where(inner, 0.305 + rg.random(n)*0.03, 0.24 - (np.abs(z)-1.32)*0.35 + rg.random(n)*0.02)
    sz = 0.018 + rg.random(n)*0.017
    gcol = 0.40 + rg.random(n)*0.28
    a = np.c_[x, y, z, sz, gcol*1.03, gcol, gcol*0.95].astype('f4')
    _cells[c] = a; return a
def stones(cx0, cx1):
    return np.vstack([stone_cell(c) for c in range(int(math.floor(cx0)), int(math.ceil(cx1)))])
RNG = np.random.default_rng(9)
PS = RNG.random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); e = camera(t)[0]
    rng_ = {'hook': (-4, 28), 'spaghetti': (-4, 28), 'snaps': (1, 22), 'stretch': (-3, 24), 'relax': (-3, 24), 'end': (-12, 26),
            'kinkagain': (-3, 24), 'nope': (-3, 24), 'insane': (-4, 20), 'clack': (-4, 9)}.get(n, (-6, 9))
    P = stones(e[0]+rng_[0], e[0]+rng_[1])
    extra = []
    if n == 'welded' and T_WELD - 0.3 < t < T_WELD + 1.6:
        for kk in range(320):
            sd = PS[kk]; aa = t - (T_WELD - 0.3 + sd[0]*0.8)
            if aa < 0 or aa > 0.9: continue
            v = np.array([(sd[1]-0.5)*3, 1.2 + sd[2]*2.5, (sd[3]-0.5)*3])
            p = np.array([3.0, 0.57, GA]) + v*aa - np.array([0, 4.9*aa*aa, 0])
            if p[1] < 0.3: continue
            extra.append([*p, 0.008*(1-aa), 1.0, 0.75 + 0.2*sd[4], 0.3])
    if n in ('clack', 'hammer'):
        for j in JOINTS:
            for ox in (-1.25, 1.25):
                x = bogie_x(t) + ox; u = x - j
                if 0 < u < 0.3:
                    for kk in range(24):
                        sd = PS[(kk*7 + int(j)) % 4000]
                        extra.append([j + (sd[0]-0.5)*0.14, Y_TOP + 0.02 + sd[1]*0.12*u*6, GA*(1 if sd[2] > 0.5 else -1) + (sd[3]-0.5)*0.12, 0.007, 1.0, 0.85, 0.5])
    if extra: P = np.vstack([P, np.array(extra, 'f4')])
    return P

# ---------------- overlay data ----------------
def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'grow':
        g_ = grow(t)
        if g_ > 0.02: A.append((np.array([0.0, 0.75, GA]), np.array([0.45*g_, 0.75, GA]), (255, 210, 63), min(1, g_*4)))
    if n == 'snaps' and t > wt(3, 'nowhere') - 0.1:
        aa = ss(wt(3, 'nowhere') - 0.1, wt(3, 'nowhere') + 0.3, t)
        A.append((np.array([KX0-7, 0.6, 0]), np.array([KX0-3.2, 0.6, 0]), (255, 210, 63), aa))
        A.append((np.array([KX0+7, 0.6, 0]), np.array([KX0+3.2, 0.6, 0]), (255, 210, 63), aa))
        if t > T_SNAP:
            for x, sgn in ((KX0 - 1.2, -1), (KX0 + 1.2, 1)):
                A.append((np.array([x, 0.6, sgn*1.2]), np.array([x, 0.6, sgn*2.4]), (255, 90, 70), 1.0))
    if n in ('stretch', 'relax'):
        aa = ss(T_STRETCH - 0.2, T_STRETCH + 0.3, t) if n == 'stretch' else 1.0
        kk = 1 - 0.85*ss(T_RELAX - 0.2, T_RELAX + 1.0, t) if n == 'relax' else 1.0
        for x0, sgn in ((2.5, -1), (5.5, 1)):
            for zs in (-1, 1):
                p0 = np.array([x0, 0.72, zs*GA]); A.append((p0, p0 + np.array([sgn*2.2*kk, 0, 0]), (110, 170, 255), aa))
    return A

def anchors(t):
    bx = bogie_x(t)
    return dict(rail=np.array([KX0-3, Y_TOP, GA]), kink=np.array([KX0+KW*0.7, Y_TOP, zoff(np.array([KX0+KW*0.7]), t)[0]+GA]),
                end=np.array([0.45*grow(t), Y_TOP, GA]), joint=np.array([3.0, Y_TOP, GA]), wheel=np.array([bx+1.25, 1.03, GA+0.1]),
                weld=np.array([3.0, 0.62, GA]), stretch=np.array([4.0, 0.72, GA]), sleeper=np.array([3.0, 0.40, 1.15]),
                clip=np.array([3.0, 0.45, GA+0.09]), dmg=np.array([3.03, Y_TOP, GA]), train=np.array([0, 2.4, 1.45]))

# impact moments for overlay/audio: (time, strength)
def impacts():
    L = [(0.25, 1.0), (T_SPAG, 0.8), (T_SNAP, 1.0), (T_GAPS, 0.5), (T_NOT, 0.8), (T_WELD, 0.7), (T_NOPE, 0.9), (T_INCH, 0.6)]
    for j in JOINTS:
        for ox in (-1.25, 1.25):
            # crossing time in clack shot
            tt = CLACKS[0] + ((j - ox) - (3.0 - 1.25))/V_CL
            if st(6) - 0.08 <= tt < st(7) - 0.08: L.append((tt, 0.7))
    return sorted(L)
IMPACTS = impacts()
GLITCH = [T_NOT, T_NOPE]

# ---------------- camera ----------------
def cam_path(keys, t):
    if t <= keys[0][0]: k = keys[0]; return np.array(k[1]), np.array(k[2]), k[3]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            u = ease((t-a[0])/(b[0]-a[0]))
            return lerp(a[1], b[1], u), lerp(a[2], b[2], u), a[3]*(1-u)+b[3]*u
    k = keys[-1]; return np.array(k[1]), np.array(k[2]), k[3]
C = {
 'hook': [((-3.0, 1.25, 0.6), (14, 0.5, 0.2), 40), ((-1.2, 1.05, 0.5), (14, 0.5, 0.2), 36)],
 'spaghetti': [((-5.0, 1.55, 0.35), (14, 0.30, 0.0), 42), ((-2.5, 1.30, 0.25), (14, 0.35, 0.1), 40)],
 'grow': [((-1.4, 1.0, 2.4), (-0.1, 0.5, GA), 36), ((-0.6, 0.9, 1.9), (0.25, 0.5, GA), 33)],
 'snaps': [((1.5, 8.5, 0.6), (11, 0.4, 0), 40), ((3.0, 7.0, 0.4), (11, 0.4, 0), 40)],
 'gaps': [((1.7, 1.2, 2.1), (3.0, 0.5, GA), 32), ((2.2, 0.95, 1.5), (3.0, 0.52, GA), 29)],
 'notclose': [((2.6, 0.80, 1.25), (3.0, 0.55, GA), 26), ((2.7, 0.78, 1.15), (3.0, 0.55, GA), 24)],
 'clack': [((-3.6, 1.5, 3.6), (2.0, 0.75, 0.6), 38), ((0.2, 1.35, 3.4), (5.2, 0.75, 0.6), 38)],
 'hammer': [((2.0, 0.75, 1.35), (3.0, 0.58, GA), 30), ((2.3, 0.70, 1.15), (3.0, 0.58, GA), 28)],
 'insane': [((-4.0, 2.2, 3.0), (6, 0.4, 0), 42), ((-1.0, 1.2, 1.2), (6, 0.5, 0.3), 36)],
 'welded': [((2.0, 1.05, 1.6), (3.0, 0.52, GA), 32), ((-6.0, 6.0, 4.0), (20, 0.4, 0), 42)],
 'kinkagain': [((-2.0, 1.4, 1.2), (12, 0.4, 0.2), 40), ((-1.0, 1.3, 0.9), (12, 0.4, 0.2), 38)],
 'nope': [((-0.5, 1.2, 0.8), (12, 0.4, 0.2), 34), ((-0.3, 1.15, 0.7), (12, 0.4, 0.2), 33)],
 'stretch': [((-2.5, 1.6, 2.4), (6, 0.45, 0.2), 38), ((-1.5, 1.5, 2.2), (7, 0.45, 0.2), 38)],
 'relax': [((-1.0, 1.5, 2.2), (7, 0.45, 0.2), 38), ((0.0, 1.3, 1.9), (7, 0.45, 0.2), 36)],
 'concrete': [((1.2, 1.5, 2.4), (3.2, 0.40, 0.3), 36), ((1.8, 1.2, 1.8), (3.3, 0.40, 0.3), 33)],
 'end': [((6.0, 1.7, 7.5), (-4, 1.6, 0), 40), ((5.0, 1.5, 6.5), (2, 1.6, 0), 40)],
}
SHADOW = {'hook': ((6, 0.4, 0), 12), 'spaghetti': ((6, 0.4, 0), 12), 'grow': ((0, 0.4, 0.5), 3), 'snaps': ((9, 0.4, 0), 9),
          'gaps': ((3, 0.4, 0.5), 3), 'notclose': ((3, 0.4, 0.5), 3), 'clack': ((4, 0.6, 0.5), 5), 'hammer': ((3, 0.4, 0.5), 3),
          'insane': ((5, 0.4, 0), 9), 'welded': ((6, 0.4, 0), 14), 'kinkagain': ((7, 0.4, 0), 9), 'nope': ((7, 0.4, 0), 9),
          'stretch': ((4, 0.4, 0), 7), 'relax': ((4, 0.4, 0), 7), 'concrete': ((3, 0.4, 0), 4), 'end': ((0, 1, 0), 20)}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a)) if n not in ('welded',) else ease((t - T_ENDLESS + 0.3)/1.4)
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    # punch-in at each cut
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45:
            sh = max(sh, 0.035*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    amp = 0.01
    e = e + np.array([math.sin(t*0.7)*amp + sh*math.sin(t*73), math.sin(t*0.9+1)*amp*0.7 + sh*math.sin(t*57), sh*0.5*math.sin(t*41)])
    return e, tg, f, n
