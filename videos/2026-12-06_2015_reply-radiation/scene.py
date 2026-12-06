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
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

SENT_NAMES = ['hook', 'year', 'wrap', 'nolight', 'crystals', 'drawer', 'develop', 'shapes', 'wait', 'rays', 'chamber', 'banana', 'end']
EXTRA = [('hook2', wt(0, 'radiation') - 0.06), ('year2', wt(1, '1896') - 0.06), ('wrap2', wt(2, 'black') - 0.06),
         ('nolight2', wt(3, 'not') - 0.06), ('crystals2', wt(4, 'top') - 0.06), ('drawer2', wt(5, 'dark') - 0.06),
         ('develop2', wt(6, 'developed') - 0.06), ('shapes2', wt(7, 'dark') - 0.06), ('wait2', wt(8, 'through') - 0.06),
         ('rays2', wt(9, 'today') - 0.06), ('chamber2', wt(10, 'watch') - 0.06), ('banana2', wt(11, 'tiny') - 0.06),
         ('end2', wt(12, 'then') - 0.06),
         ('year3', wt(1, 'what') - 0.06), ('rays3', wt(9, 'radiation') - 0.06), ('end3', wt(12, 'darkened') - 0.06),
         ('wrap3', wt(2, 'plate') - 0.06), ('crystals3', wt(4, 'crystals') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n.rstrip('23')

T_RAD0 = wt(0, 'radiation'); T_YEAR = wt(1, '1896'); T_BLACK = wt(2, 'black'); T_NOL = wt(3, 'no'); T_SPECK = wt(3, 'speck')
T_URAN = wt(4, 'uranium'); T_TOP = wt(4, 'top'); T_DARK = wt(5, 'dark'); T_DAYS = wt(6, 'days'); T_DEV = wt(6, 'developed')
T_SHAPES = wt(7, 'shapes'); T_CLEAR = wt(7, 'clear'); T_WAIT = wt(8, 'wait'); T_THROUGH = wt(8, 'through')
T_EXACT = wt(9, 'exactly'); T_INV = wt(9, 'invisible'); T_RADW = wt(9, 'radiation'); T_CLOUD = wt(10, 'cloud'); T_TRAILS = wt(10, 'trails')
T_BANANA = wt(11, 'banana'); T_TINY = wt(11, 'tiny'); T_STILL = wt(12, 'still'); T_PLATE = wt(12, 'plate')
T_BALL = st(9) + 0.1            # breakdown drops into the reveal ("Exactly.")

# ---- colours ----
WOOD = (0.45, 0.28, 0.15); DWOOD = (0.30, 0.18, 0.10); PLATE = (0.86, 0.84, 0.76); PAPER = (0.06, 0.06, 0.07)
CRYS = (0.80, 0.92, 0.30); RAY = (0.45, 1.0, 0.45); MARK = (0.10, 0.09, 0.08); FLOOR = (0.12, 0.12, 0.14)

CLUMPS = [(-0.55, -0.85, 0.19), (0.45, -0.55, 0.16), (-0.15, 0.15, 0.21), (0.55, 0.75, 0.17), (-0.6, 1.0, 0.14)]
def world(n):
    bn = base(n)
    if bn == 'chamber': return 'chamber'
    if bn == 'banana': return 'banana'
    return 'lab'

def build(r):
    r.mesh('box', g.box()); r.mesh('obox', g.box_open_top()); r.mesh('cyl', g.cylinder(48)); r.mesh('sph', g.sphere(14, 20))
    r.mesh('ico', g.icosphere()); r.mesh('bigsph', g.sphere(30, 40))
    path = [(2.2*math.sin(a), -2.2*math.cos(a) + 2.2, 0) for a in np.linspace(-0.85, 0.85, 40)]
    r.mesh('banana', g.tube(path, 0.34, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

# ---- state of the lab over time ----
def drawer_dz(t):
    if st(5) - 0.1 <= t < st(6): return -4.2*ease((t - (T_DARK - 0.45))/0.5)
    if st(6) <= t < st(7): return -4.2*(1 - ease((t - st(6))/0.55))
    return 0.0
def paper_state(t, bn):
    """(y offset, alpha)  y offset > 0 = lifted away."""
    if bn in ('hook', 'year', 'wait', 'rays'): return 0.0, 0.5
    if bn == 'wrap': return 2.6*(1 - ease((t - (T_BLACK - 0.15))/0.35)), 1.0
    if bn == 'develop': return 3.5*ease((t - (T_DEV - 0.1))/0.5), 1.0
    if bn in ('shapes', 'end'): return 99.0, 1.0
    return 0.0, 1.0
def crystal_state(t, bn):
    """(visible, y offset)"""
    if bn in ('hook', 'year', 'wait', 'rays'): return True, 0.0
    if bn in ('wrap', 'nolight'): return False, 0.0
    if bn == 'crystals':
        u = (t - (T_URAN - 0.25))/0.4
        if u < 0: return False, 0.0
        y = 3.0*(1 - min(1, u))**2 + (0.12*abs(math.sin((u - 1)*9))*math.exp(-(u - 1)*4) if u > 1 else 0)
        return True, y
    if bn == 'drawer': return True, 0.0
    if bn == 'develop': return True, 3.5*ease((t - (T_DEV - 0.1))/0.5)
    return False, 0.0
def mark_amount(t, bn):
    if bn in ('shapes', 'end'):
        return 1.0 if bn == 'end' else 0.15 + 0.85*ease((t - (T_SHAPES - 0.25))/0.4)
    if bn in ('hook', 'year', 'wait', 'rays'): return 0.22 + 0.04*math.sin(t*7)   # faint hint in the first shot (rewatch detail)
    if bn == 'develop': return 0.15*ss(T_DEV + 0.2, T_DEV + 0.6, t)
    return 0.0

def lab_items(r, I, t):
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(0, -1.35, -3), S(40, 0.1, 40)), FLOOR, spec=0.05))
    I.append(it(r, 'box', M(T(0, -0.25, -4.7), S(4.2, 2.1, 5.0)), DWOOD, spec=0.2))          # cabinet
    I.append(it(r, 'box', M(T(0, 0.15, -2.18), S(3.5, 0.85, 0.04)), (0.02, 0.02, 0.02)))     # dark drawer slot
    dz = drawer_dz(t)
    D = T(0, 0, dz)
    I.append(it(r, 'obox', M(D, T(0, -0.05, 0), S(3.0, 0.6, 4.0)), WOOD, spec=0.25))          # drawer
    I.append(it(r, 'box', M(D, T(0, 0.22, 2.05), S(3.4, 0.75, 0.1)), WOOD, spec=0.3))          # drawer front
    I.append(it(r, 'sph', M(D, T(0, 0.25, 2.16), S(0.13)), (0.8, 0.65, 0.3), spec=0.9, shin=80))
    I.append(it(r, 'box', M(D, T(0, 0.0, 0), S(2.2, 0.06, 3.0)), PLATE, spec=0.5, shin=70))  # photo plate
    m = mark_amount(t, bn)
    if m > 0.01:
        for i, (x, z, s_) in enumerate(CLUMPS):
            for j in range(3):
                ox = 0.12*math.sin(i*3 + j*2.1); oz = 0.12*math.cos(i*5 + j*1.3); sc_ = s_*(1.0 - 0.25*j)
                I.append(it(r, 'sph', M(D, T(x + ox, 0.031, z + oz), R((0, 1, 0), i + j), S(sc_*1.45, 0.003, sc_*1.2)),
                            tuple(lerp(PLATE, MARK, m*0.45)), spec=0.05))
                I.append(it(r, 'sph', M(D, T(x + ox, 0.033, z + oz), R((0, 1, 0), i + j), S(sc_*1.0, 0.003, sc_*0.8)),
                            tuple(lerp(PLATE, MARK, m*0.9)), spec=0.05))
    py, pa = paper_state(t, bn)
    if py < 50:
        kw = dict(alpha=pa, order=1) if pa < 1 else {}
        I.append(it(r, 'box', M(D, T(0, 0.075 + py, 0), R((1, 0, 0), 0.25*cl(py/3.0)), S(2.4, 0.07, 3.2)), PAPER, spec=0.3, **kw))
    vis, cy = crystal_state(t, bn)
    if vis:
        glow = 0.35 + 0.25*(bn in ('hook', 'wait', 'rays', 'year'))
        for i, (x, z, s_) in enumerate(CLUMPS):
            for j in range(3):
                ox = 0.12*math.sin(i*3 + j*2.1); oz = 0.12*math.cos(i*5 + j*1.3)
                sc_ = s_*(1.0 - 0.25*j)
                I.append(it(r, 'ico', M(D, T(x + ox, 0.13 + cy + sc_*0.45, z + oz), R((0.3, 1, 0.2), i + j), S(sc_, sc_*0.75, sc_*0.9)), CRYS,
                            emis=glow, spec=0.8, shin=90))

def chamber_items(r, I, t):
    I.append(it(r, 'box', M(T(0, -1.35, -3), S(40, 0.1, 40)), FLOOR, spec=0.05))
    I.append(it(r, 'box', M(T(0, -0.9, 0), S(3.6, 0.8, 3.6)), (0.05, 0.05, 0.06), spec=0.6))     # cold black base
    I.append(it(r, 'box', M(T(0, 0.6, 0), S(3.4, 2.2, 3.4)), (0.7, 0.85, 1.0), mat=3, alpha=0.18, order=2, noshadow=True))
    
def banana_items(r, I, t):
    I.append(it(r, 'box', M(T(0, -1.35, -3), S(40, 0.1, 40)), FLOOR, spec=0.05))
    I.append(it(r, 'cyl', M(T(0, -1.3, 0), S(2.4, 0.15, 2.4)), (0.55, 0.57, 0.62), spec=0.6))      # plate
    wob = 0.08*math.sin((t - st(11))*6)*math.exp(-(t - st(11))*2.5)
    bm = M(T(0, -0.8, 0), R((0, 1, 0), 0.35*math.sin(t*0.8)), R((0, 0, 1), wob))
    I.append(it(r, 'banana', bm, (0.98, 0.82, 0.18), spec=0.5, shin=50))
    for a in (-0.85, 0.85):
        p = (2.2*math.sin(a), -2.2*math.cos(a) + 2.2, 0)
        I.append(it(r, 'sph', M(bm, T(*p), S(0.2)), (0.35, 0.25, 0.1)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t)
    I = []
    w = world(n)
    if w == 'lab': lab_items(r, I, t)
    elif w == 'chamber': chamber_items(r, I, t)
    else: banana_items(r, I, t)
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(7)
PS = RNG.random((9000, 8))
def pk(p, s, c): return np.hstack([p, np.broadcast_to(np.asarray(s, float), (len(p),)).reshape(-1, 1), np.asarray(c)])
def rays(t, down_only=False, cnt=420, reach=3.2):
    out = []
    sd = PS[:cnt]
    ci = (sd[:, 0]*len(CLUMPS)).astype(int)
    src = np.array([[CLUMPS[i][0], 0.25, CLUMPS[i][1]] for i in ci])
    th = sd[:, 1]*2*math.pi
    if down_only: ph_ = math.pi*(0.62 + 0.3*sd[:, 2])
    else: ph_ = np.arccos(2*sd[:, 2] - 1)
    d = np.stack([np.sin(ph_)*np.cos(th), np.cos(ph_), np.sin(ph_)*np.sin(th)], 1)
    ph = (t*1.6 + sd[:, 3]) % 1.0
    for k in range(6):                         # short streaks
        q = np.clip(ph - k*0.018, 0, 1)
        L = q*(0.4 if down_only else reach)
        p = src + d*L[:, None]
        if down_only: p[:, 1] = np.maximum(p[:, 1], 0.04)
        s = (0.017 - 0.003*k)*(1 - 0.5*ph)
        out.append(pk(p, s, np.tile(RAY, (cnt, 1))*(1 - 0.15*k)))
    return np.vstack(out)
def chamber_trails(t, n0=3000):
    out = []
    for k in range(14):
        sd = PS[n0 + k]
        per = 0.9 + 0.8*sd[0]; ph = ((t + sd[1]*per)/per) % 1.0; cyc = int((t + sd[1]*per)/per)
        rr = np.random.default_rng(k*100 + cyc).random(5)
        p0 = np.array([(rr[0] - 0.5)*2.6, -0.35 + rr[1]*0.15, (rr[2] - 0.5)*2.6])
        ang = rr[3]*2*math.pi; ln = 0.6 + rr[4]*1.6
        dd = np.array([math.cos(ang), 0.05, math.sin(ang)])
        grow = min(1, ph/0.12); fade = 1 - ss(0.35, 1.0, ph)
        m = 40; u = np.linspace(0, 1, m)*grow
        p = p0 + dd[None, :]*(u*ln)[:, None]
        p += 0.03*np.stack([np.sin(u*40 + k), np.zeros(m), np.cos(u*33 + k)], 1)*ph
        s = (0.03 + 0.03*ph)*fade
        out.append(pk(p, np.full(m, s), np.tile((0.92, 0.96, 1.0), (m, 1))))
    sd = PS[5000:5400]                            # drifting mist
    p = np.stack([(sd[:, 0] - 0.5)*3.1, -0.4 + sd[:, 1]*0.4 + 0.05*np.sin(t + sd[:, 2]*6), (sd[:, 3] - 0.5)*3.1], 1)
    out.append(pk(p, 0.012, np.tile((0.6, 0.65, 0.75), (400, 1))))
    return np.vstack(out)
def banana_sparks(t, n0=6000, cnt=40):
    sd = PS[n0:n0 + cnt]
    a = (sd[:, 0] - 0.5)*1.7
    ph = (t*0.5 + sd[:, 1]) % 1.0
    ang = 0.35*math.sin(t*0.8)
    p = np.stack([2.2*np.sin(a), -2.2*np.cos(a) + 2.2 - 0.8 + ph*1.5, (sd[:, 2] - 0.5)*0.5], 1)
    c, s_ = math.cos(ang), math.sin(ang)
    p = np.stack([p[:, 0]*c + p[:, 2]*s_, p[:, 1], -p[:, 0]*s_ + p[:, 2]*c], 1)
    return pk(p, 0.025*(1 - ph), np.tile(RAY, (cnt, 1)))
def lightrain(t, n0=7000, cnt=220):        # "no light gets in": light bounces off the black paper
    sd = PS[n0:n0 + cnt]
    ph = (t*1.3 + sd[:, 0]) % 1.0
    x = (sd[:, 1] - 0.5)*2.6; z = (sd[:, 2] - 0.5)*3.4
    y = np.where(ph < 0.6, 3.5 - ph/0.6*3.35, 0.15 + (ph - 0.6)*2.5)
    xo = np.where(ph < 0.6, 0, (ph - 0.6)*(sd[:, 3] - 0.5)*5)
    return pk(np.stack([x + xo, y, z], 1), 0.03, np.tile((1.0, 0.92, 0.6), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn in ('hook', 'year'): return rays(t).astype('f4')
    if bn == 'wait': return np.vstack([rays(t, down_only=True, cnt=300), rays(t, cnt=150)]).astype('f4')
    if bn == 'rays': return rays(t, cnt=600, reach=4.5).astype('f4')
    if bn == 'nolight': return lightrain(t).astype('f4')
    if bn == 'chamber': return chamber_trails(t).astype('f4')
    if bn == 'banana': return banana_sparks(t).astype('f4')
    return np.zeros((0, 7), 'f4')
def glows(t): return []
def night(t): return 0.0
def arrows(t): return []

def anchors(t):
    dz = drawer_dz(t)
    return dict(plate=np.array([0.9, 0.05, 1.2 + dz]), paper=np.array([0.9, 0.12, 1.3 + dz]),
                crystals=np.array([-0.15, 0.6, 0.15 + dz]), mark=np.array([0.45, 0.04, -0.55 + dz]),
                chamber=np.array([1.7, 1.2, 1.7]), banana=np.array([0, 0.2, 0]))

IMPACTS = sorted([(0.12, 0.8), (T_RAD0, 0.7), (T_YEAR, 0.8), (T_BLACK + 0.2, 0.7), (T_NOL, 0.6), (T_SPECK, 0.5),
                  (T_URAN + 0.15, 0.8), (T_TOP, 0.5), (T_DARK, 0.9), (T_DEV, 0.6), (T_SHAPES, 0.9), (T_CLEAR, 0.6),
                  (T_WAIT, 0.8), (T_THROUGH, 0.7), (T_BALL, 1.0), (T_INV, 0.6), (T_RADW, 0.9), (T_CLOUD, 0.6), (T_TRAILS, 0.6),
                  (T_BANANA, 0.6), (T_TINY, 0.5), (T_STILL, 0.8), (T_PLATE, 0.6)])
GLITCH = [T_NOL, T_WAIT, T_SHAPES, T_STILL]

def dyn_cam(n, t):
    dz = drawer_dz(t)
    if n == 'hook':
        u = ease(t/1.4)
        return (tuple(lerp((3.6, 4.2, 5.4), (2.8, 3.2, 4.2), u)), (0, -0.2, 0.0), 42)
    if n == 'hook2': return ((-3.0, 3.0, 3.8), (0, -0.2, 0.1), 40)
    if n == 'year':
        a = 0.5 + 0.4*ease((t - st(1))/1.6)
        return ((7*math.sin(a), 4.5, 7*math.cos(a)), (0, -0.1, -0.5), 42)
    if n == 'year3': return ((-4.5, 3.0, 4.5), (0, 0.1, 0), 40)
    if n == 'year2': return ((0.0, 7.0, 4.2), (0, 0, 0.2), 44)
    if n == 'wrap': return ((4.6, 6.2, 6.6), (0, -0.2, 0.2), 44)
    if n == 'wrap3': return ((0.0, 5.8, 6.2), (0, -0.4, 0.4), 42)
    if n == 'wrap2': return ((-4.0, 4.4, 5.6), (0, 0.0, 0.2), 44)
    if n == 'nolight': return ((4.5, 3.4, 5.0), (0, 0.8, 0), 46)
    if n == 'nolight2': return ((-3.4, 2.6, 4.2), (0, 0.4, 0), 44)
    if n == 'crystals': return ((3.6, 4.4, 5.2), (0, 0.4, 0.1), 44)
    if n == 'crystals3': return ((4.2, 2.8, 3.4), (0, 0.4, 0.0), 42)
    if n == 'crystals2': return ((-2.6, 3.0, 3.6), (0, -0.1, 0.1), 42)
    if n == 'drawer': return ((5.5, 2.6, 6.2), (0, 0.0, -1.2), 44)
    if n == 'drawer2': return ((6.5, 1.6, 4.5), (0, 0.0, -1.8), 42)
    if n == 'develop': return ((4.8, 3.2, 6.0), (0, 0.2, -0.6), 44)
    if n == 'develop2': return ((0.8, 6.0, 4.5), (0, 0.3, 0.2), 46)
    if n == 'shapes':
        u = ease((t - st(7) + 0.08)/1.0)
        return (tuple(lerp((0.0, 8.5, 2.6), (0.0, 6.6, 1.0), u)), (0, 0, 0.05), 44)
    if n == 'shapes2': return ((0.4, 5.4, 1.4), (0, 0, -0.1), 44)
    if n == 'wait': return ((3.6, 2.4, 4.4), (0, -0.2, 0.2), 40)
    if n == 'wait2': return ((-2.6, 1.6, 3.4), (0, -0.1, 0.0), 40)
    if n == 'rays':
        u = ease((t - st(9) + 0.08)/1.2)
        return (tuple(lerp((2.2, 2.0, 3.0), (5.5, 5.0, 7.0), u)), (0, 0.4, 0), 46)
    if n == 'rays3': return ((0.0, 7.5, 5.0), (0, 0.2, 0), 46)
    if n == 'rays2': return ((-5.5, 4.0, 6.0), (0, 0.3, 0), 46)
    if n == 'chamber':
        a = 0.5 + 0.3*ease((t - st(10))/1.2)
        return ((6.5*math.sin(a), 2.6, 6.5*math.cos(a)), (0, 0.1, 0), 42)
    if n == 'chamber2': return ((0.6, 2.0, 3.6), (0, -0.4, 0), 42)
    if n == 'banana': return ((0.0, 3.0, 14.0 - 1.5*ease((t - st(11))/1.2)), (0, -1.6, 0), 34)
    if n == 'banana2': return ((4.5, 4.5, 11.0), (0, -1.7, 0), 34)
    if n == 'end': return ((0.0, 7.4 - 0.8*ease((t - st(12))/1.5), 1.6), (0, 0, 0.05), 44)
    if n == 'end3': return ((0.0, 5.6, 1.0), (0, 0, -0.05), 44)
    if n == 'end2': return ((2.0, 3.2, 4.2), (0, 0.1, 0.1), 42)
    return None

def SHADOW_FOR(n, t):
    if world(n) == 'chamber': return ((0.0, 0.0, 0.0), 3.0)
    if world(n) == 'banana': return ((0.0, -1.0, 0.0), 3.0)
    return ((0.0, 0.0, -0.5), 4.5)
def LDIR_FOR(t): return (0.35, -0.85, -0.4)
def BG_FOR(t):
    n = shot_of(t)[1]
    if base(n) == 'drawer' and t > T_DARK - 0.2: return (0.008, 0.008, 0.015)
    return (0.03, 0.035, 0.055)
def FOG_FOR(t): return (60.0, 200.0)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    e, tg, f = dyn_cam(n, t)
    e, tg = np.array(e, float), np.array(tg, float)
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    dist = float(np.linalg.norm(tg - e))
    ang = 0.004 + 0.02*sh
    tg = tg + dist*np.array([0, ang*math.sin(t*57) + 0.002*math.sin(t*0.9), ang*math.sin(t*73) + 0.003*math.sin(t*0.7)])*(f/40.0)
    return e, tg, f, n
