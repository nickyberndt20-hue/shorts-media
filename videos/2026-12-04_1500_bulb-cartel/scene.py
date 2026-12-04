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

SENT_NAMES = ['hook', 'fof', 'deal', 'long', 'rule', 'wait', 'hot', 'lab', 'fine', 'verdict', 'drop', 'war', 'end']
EXTRA = [('hook2', wt(0, 'die') - 0.06), ('deal2', wt(2, 'makers') - 0.06), ('long2', wt(3, 'two') - 0.06),
         ('rule2', wt(4, 'no') - 0.06), ('wait2', wt(5, 'die') - 0.06), ('hot2', wt(6, 'burns') - 0.06),
         ('lab2', wt(7, 'test') - 0.06), ('fine2', wt(8, 'factory') - 0.06), ('verdict2', wt(9, 'it') - 0.06),
         ('drop2', wt(10, 'third') - 0.06), ('war2', wt(11, 'world') - 0.06), ('end2', wt(12, 'be') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] == '2' else n

T_SECRET = wt(0, 'secretly'); T_DIE = wt(0, 'die'); T_SOONER = wt(0, 'sooner'); T_FACT1 = wt(1, 'fact'); T_FAKE1 = wt(1, 'fake')
T_1924 = wt(2, '1924'); T_DEAL = wt(2, 'deal'); T_TWO = wt(3, 'two'); T_HOURS3 = wt(3, 'hours')
T_ONE = wt(4, 'one'); T_NO = wt(4, 'no'); T_WAIT = wt(5, 'wait'); T_DIE5 = wt(5, 'die'); T_EASY = wt(6, 'easy'); T_HOTTER = wt(6, 'hotter')
T_BRIGHTER = wt(6, 'brighter'); T_BURNS = wt(6, 'burns'); T_FASTER = wt(6, 'faster'); T_SEND = wt(7, 'send'); T_TEST = wt(7, 'test')
T_LONG8 = wt(8, 'long'); T_FINE = wt(8, 'fine'); T_OOPS = wt(8, 'oops'); T_VERDICT = wt(9, 'verdict'); T_FACT9 = wt(9, 'fact')
T_PHOEBUS = wt(9, 'phoebus'); T_DROPPED = wt(10, 'dropped'); T_THIRD = wt(10, 'third'); T_APART = wt(11, 'apart'); T_WORLD = wt(11, 'world')
T_BEGAN = wt(11, 'began'); T_GUESS = wt(12, 'guess'); T_HONEST = wt(12, 'honest')
T_BALL = st(9) + 0.1            # breakdown drops into the verdict

GLASS = (0.85, 0.92, 1.0); METAL = (0.72, 0.7, 0.66); GOLD = (0.95, 0.72, 0.25); WOOD = (0.42, 0.27, 0.16); DARK = (0.08, 0.08, 0.1)
FIL = (1.0, 0.78, 0.4)
PAWN_COLS = [(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.25, 0.65, 0.35), (0.85, 0.65, 0.15), (0.6, 0.3, 0.7), (0.9, 0.9, 0.9)]

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def hero_state(t):
    """brightness 0..1.6, broken filament, thickness, flicker"""
    k, n, a, b = shot_of(t); bn = base(n)
    s = dict(br=1.0, broken=False, th=1.0)
    if bn == 'hook':
        if t < T_DIE: s['br'] = 1.3 + 0.2*math.sin(t*40)
        else: s['br'] = 0.0; s['broken'] = True
    elif bn == 'fof':
        s['br'] = 0.9 if (int(t*9) % 3) else 0.2
    elif bn == 'long':
        s['br'] = 1.0
    elif bn == 'rule':
        if t < T_NO: s['br'] = 1.0
        else: s['br'] = 0.0; s['broken'] = True
    elif bn == 'wait':
        s['br'] = 0.8 + 0.1*math.sin(t*30)
    elif bn == 'hot':
        u = ss(T_HOTTER, T_BRIGHTER + 0.2, t); s['th'] = 1.0 - 0.55*u; s['br'] = 1.0 + 0.8*u
        if n == 'hot2' and t > T_FASTER: s['br'] = 0.0; s['broken'] = True
    elif bn == 'end':
        s['br'] = 1.2
    return s

def bulb_items(r, I, P, sc_, s, glass=True):
    P = np.asarray(P, float)
    def A(key, m, col, **kw): I.append(it(r, key, M(T(*P), S(sc_), m), col, **kw))
    br = s['br']
    # screw base
    A('cyl', M(T(0, 0.0, 0), S(0.34, 0.55, 0.34)), METAL, spec=0.9, shin=60)
    for k in range(4): A('cyl', M(T(0, 0.06 + k*0.12, 0), S(0.36, 0.05, 0.36)), (0.6, 0.58, 0.55), spec=0.9)
    A('sph', M(T(0, 0.0, 0), S(0.14, 0.08, 0.14)), DARK)
    # support wires
    for sx in (-1, 1):
        p0 = np.array([sx*0.1, 0.55, 0]); p1 = np.array([sx*0.28, 1.55, 0])
        v = p1 - p0; L = float(np.linalg.norm(v)); ang = math.atan2(-v[0], v[1])
        A('cyl', M(T(*p0), R((0, 0, 1), ang), S(0.012, L, 0.012)), (0.5, 0.5, 0.52))
    # filament: coil of small spheres between the wire tips
    thick = 0.016*s['th']
    col = tuple(np.clip(np.array(FIL)*(0.25 + 0.75*min(1, br)) + 0.3*max(0, br - 1), 0, 1.4))
    for q in range(60):
        u = q/59
        if s['broken'] and 0.42 < u < 0.6: continue
        x = -0.28 + 0.56*u; y = 1.55 + 0.05*math.sin(u*math.pi*9); z = 0.05*math.cos(u*math.pi*9)
        A('sph', M(T(x, y, z), S(thick*1.6)), col if br > 0.05 else (0.25, 0.22, 0.2), emis=min(1.0, 0.9*br))
    if br > 0.05:
        A('sph', M(T(0, 1.55, 0), S(0.35 + 0.15*br)), (1.0, 0.85, 0.5), alpha=min(0.55, 0.22*br), emis=1.0, order=1)
    if glass:
        A('sph', M(T(0, 1.45, 0), S(0.78, 0.86, 0.78)), GLASS, alpha=0.18 + (0.1 if br < 0.05 else 0.0), spec=1.4, shin=140, order=2,
          emis=0.25*min(1, br))
        A('cyl', M(T(0, 0.5, 0), S(0.38, 0.4, 0.38)), GLASS, alpha=0.18, spec=1.2, order=2)

def pawn(r, I, P, col, scale=1.0, tilt=0.0):
    P = np.asarray(P, float)
    I.append(it(r, 'cyl', M(T(*P), R((0, 0, 1), tilt), S(0.32*scale, 0.9*scale, 0.32*scale)), col, spec=0.3))
    I.append(it(r, 'sph', M(T(*P), R((0, 0, 1), tilt), T(0, 1.15*scale, 0), S(0.26*scale)), col, spec=0.3))
    I.append(it(r, 'cyl', M(T(*P), R((0, 0, 1), tilt), T(0, 1.35*scale, 0), S(0.3*scale, 0.04*scale, 0.3*scale)), DARK))
    I.append(it(r, 'cyl', M(T(*P), R((0, 0, 1), tilt), T(0, 1.35*scale, 0), S(0.19*scale, 0.3*scale, 0.19*scale)), DARK))

def table_items(r, I, t, split=0.0):
    # table as two half-boxes so it can split
    for sx in (-1, 1):
        off = sx*(0.0 + split*2.0); rot = sx*split*0.35
        I.append(it(r, 'box', M(T(sx*1.1 + off, 1.0, 0), R((0, 0, 1), rot), S(2.2, 0.14, 2.6)), WOOD, spec=0.3))
        I.append(it(r, 'cyl', M(T(sx*1.1 + off, 0.0, 0), S(0.12, 1.0, 0.12)), (0.3, 0.2, 0.12)))
    for i, c in enumerate(PAWN_COLS):
        ang = i/len(PAWN_COLS)*2*math.pi + 0.3
        x = 2.2*math.cos(ang); z = 1.9*math.sin(ang)
        sx = 1 if x > 0 else -1
        x += sx*split*3.0
        bob = 0.08*abs(math.sin(t*6 + i)) if base(shot_of(t)[1]) == 'deal' else 0.0
        pawn(r, I, (x, bob, z), c, 1.0, tilt=sx*split*0.6)

def clock_items(r, I, P, ang, col=(0.95, 0.95, 0.92)):
    P = np.asarray(P, float)
    I.append(it(r, 'cyl', M(T(*P), R((1, 0, 0), math.pi/2), S(0.9, 0.12, 0.9)), DARK, spec=0.5))
    I.append(it(r, 'cyl', M(T(*(P + [0, 0, 0.02])), R((1, 0, 0), math.pi/2), S(0.8, 0.12, 0.8)), col))
    for k in range(12):
        a = k/12*2*math.pi
        I.append(it(r, 'box', M(T(*(P + [0.68*math.sin(a), 0.68*math.cos(a), 0.15])), R((0, 0, 1), -a), S(0.04, 0.12, 0.02)), DARK))
    I.append(it(r, 'box', M(T(*(P + [0, 0, 0.17])), R((0, 0, 1), -ang), T(0, 0.3, 0), S(0.05, 0.6, 0.03)), (0.85, 0.15, 0.12)))
    I.append(it(r, 'sph', M(T(*(P + [0, 0, 0.18])), S(0.07)), DARK))

LAB = [(x, z) for x in (-2.4, -1.2, 0.0, 1.2, 2.4) for z in (-1.2, 0.0)]

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n)
    I = []
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(80, 1.0, 80)), (0.16, 0.15, 0.18), spec=0.2, mat=1))
    I.append(it(r, 'box', M(T(0, 8, -14), S(80, 20, 1)), (0.13, 0.12, 0.16), spec=0.05))
    if bn in ('hook', 'fof', 'long', 'rule', 'wait', 'hot', 'end'):
        bulb_items(r, I, (0, 0.0, 0), 1.6, hero_state(t))
        if bn in ('long', 'rule'):
            if bn == 'long': ang = (t - st(3))*4.0
            else: ang = min(t, T_NO) - st(4); ang = ang*5.5
            clock_items(r, I, (2.3, 2.6, -0.6), ang)
    if bn in ('deal', 'war'):
        sp = ss(T_APART - 0.1, T_APART + 0.6, t) if bn == 'war' else 0.0
        table_items(r, I, t, sp)
        for q, (bx, bz) in enumerate(((-0.8, 0.3), (0.0, -0.4), (0.8, 0.3))):
            hs = dict(br=(0.0 if (bn == 'war' and t > T_WORLD + q*0.15) else 1.0), broken=False, th=1.0)
            bulb_items(r, I, (bx + (np.sign(bx) if bx else 1)*sp*2.0, 1.07 - 0.0, bz), 0.32, hs)
    if bn in ('lab', 'fine'):
        I.append(it(r, 'box', M(T(0, 0.45, -0.6), S(6.4, 0.9, 2.8)), (0.75, 0.76, 0.8), spec=0.4))
        for i, (bx, bz) in enumerate(LAB):
            alive = True
            if bn == 'lab' and n == 'lab2': alive = t < T_TEST + 0.12*i
            if bn == 'fine': alive = (i == 7)
            bulb_items(r, I, (bx, 0.9, bz - 0.6), 0.45, dict(br=1.0 if alive else 0.0, broken=not alive, th=1.0))
        # factories in the back
        for q, fx in enumerate((-5.5, -3.0, 3.0, 5.5)):
            I.append(it(r, 'box', M(T(fx, 1.2, -6.5), S(2.0, 2.4, 2.0)), (0.45, 0.3, 0.26), spec=0.1))
            I.append(it(r, 'cyl', M(T(fx + 0.5, 2.4, -6.5), S(0.25, 1.6, 0.25)), (0.4, 0.28, 0.24)))
            for w_ in (-0.5, 0.5):
                I.append(it(r, 'box', M(T(fx + w_, 1.4, -5.49), S(0.4, 0.5, 0.02)), (1.0, 0.85, 0.45), emis=0.8))
        if bn == 'fine':
            for c in range(9):
                t0 = T_FINE - 0.1 + c*0.07; u = t - t0
                if u < 0: continue
                y = max(0.9 + 0.13*c + 0.06, 6.0 - 0.5*18*u*u)
                I.append(it(r, 'cyl', M(T(1.2 + 0.03*math.sin(c*2), y, 0.9), S(0.45, 0.12, 0.45)), GOLD, spec=1.2, shin=90))
    if bn == 'verdict':
        bulb_items(r, I, (0, 0.0, 0), 1.6, dict(br=0.0, broken=True, th=1.0))
        u = t - T_FACT9 + 0.25
        y = 5.0 if u < 0 else max(0.35, 5.0 - 0.5*30*u*u)
        I.append(it(r, 'box', M(T(1.9, y, 1.0), S(1.8, 0.7, 1.2)), (0.2, 0.7, 0.3), spec=0.4))
        I.append(it(r, 'cyl', M(T(1.9, y + 0.35, 1.0), S(0.18, 1.0, 0.18)), WOOD))
        I.append(it(r, 'sph', M(T(1.9, y + 1.45, 1.0), S(0.35)), WOOD, spec=0.3))
    if bn == 'drop':
        h0 = 1800/400.0; h1 = 1800/400.0*(1 - (1 - 1205/1800)*ss(T_DROPPED - 0.1, T_THIRD + 0.2, t))
        I.append(it(r, 'box', M(T(-1.0, h0/2, 0), S(1.2, h0, 1.2)), (0.95, 0.75, 0.3), spec=0.4))
        I.append(it(r, 'box', M(T(1.0, h1/2, 0), S(1.2, h1, 1.2)), (0.9, 0.3, 0.25), spec=0.4))
        I.append(it(r, 'box', M(T(1.0, h0 - 0.02, 0), S(1.24, 0.04, 1.24)), (1, 1, 1), alpha=0.5*ss(T_DROPPED, T_THIRD, t), order=1))
        bulb_items(r, I, (-1.0, h0, 0), 0.4, dict(br=1.0, broken=False, th=1.0))
        bulb_items(r, I, (1.0, h1, 0), 0.4, dict(br=1.0, broken=False, th=1.0))
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(5)
PS = RNG.random((9000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def burst(t, t0, src, n0, cnt, spd=3.0, col=(1.0, 0.8, 0.4), size=0.014, life=0.9, grav=4.0, up=1.0):
    age = t - t0
    if age < 0 or age > life: return None
    sd = PS[n0:n0 + cnt]
    v = (sd[:, 0:3] - 0.5)*spd; v[:, 1] = v[:, 1]*up + 0.3
    p = np.asarray(src) + v*age + np.stack([np.zeros(cnt), -0.5*grav*age*age*np.ones(cnt), np.zeros(cnt)], 1)
    return pk(p, (size*(0.5 + sd[:, 3]))*(1 - 0.6*age/life) + 0.003, np.tile(col, (cnt, 1)))
def smoke(t, t0, src, n0, cnt=120):
    age = t - t0
    if age < 0 or age > 2.5: return None
    sd = PS[n0:n0 + cnt]
    ph = (age*0.6 + sd[:, 0]*0.3)
    p = np.asarray(src) + np.stack([(sd[:, 1] - 0.5)*0.4 + 0.1*np.sin(ph*6 + sd[:, 2]*6), ph*1.2, (sd[:, 2] - 0.5)*0.3], 1)
    return pk(p, 0.015 + 0.025*ph, np.tile((0.45, 0.45, 0.48), (cnt, 1)))
def dust(t, n0=6000, cnt=300):
    sd = PS[n0:n0 + cnt]
    p = np.stack([(sd[:, 0] - 0.5)*14 + 0.3*np.sin(t*0.3 + sd[:, 3]*6), 0.2 + sd[:, 1]*7 + 0.2*np.sin(t*0.4 + sd[:, 4]*6), (sd[:, 2] - 0.5)*10], 1)
    return pk(p, np.full(cnt, 0.012), np.tile((1.0, 0.85, 0.6), (cnt, 1)))
def particles(t):
    k, n, a, b = shot_of(t); out = [dust(t)]; bn = base(n)
    FP = (0, 1.55*1.6, 0)
    if bn == 'hook':
        for q, x in enumerate((burst(t, T_DIE, FP, 0, 400, spd=5.0), smoke(t, T_DIE, FP, 500))):
            if x is not None: out.append(x)
    if bn == 'rule':
        for x in (burst(t, T_NO, FP, 1000, 300, spd=4.0), smoke(t, T_NO, FP, 1400)):
            if x is not None: out.append(x)
    if bn == 'hot':
        u = ss(T_HOTTER, T_BRIGHTER, t)
        if u > 0.1 and t < T_FASTER:
            sd = PS[2000:2120]; ph = (t*2 + sd[:, 0]) % 1.0
            p = np.array(FP) + np.stack([(sd[:, 1] - 0.5)*0.9*ph*2, (sd[:, 2] - 0.3)*ph*1.2, (sd[:, 3] - 0.5)*0.9*ph*2], 1)
            out.append(pk(p, 0.025*(1 - ph)*u, np.tile((1.0, 0.9, 0.5), (120, 1))))
        for x in (burst(t, T_FASTER, FP, 2500, 400, spd=5.5), smoke(t, T_FASTER, FP, 3000)):
            if x is not None: out.append(x)
    if bn == 'fine':
        x = burst(t, T_FINE + 0.25, (1.2, 1.1, 0.9), 3500, 200, spd=3.0, col=(1.0, 0.85, 0.3))
        if x is not None: out.append(x)
    if bn == 'verdict':
        x = burst(t, T_FACT9, (1.9, 0.1, 1.0), 4000, 400, spd=6.0, col=(0.4, 1.0, 0.5), up=0.4)
        if x is not None: out.append(x)
    if bn == 'war':
        x = burst(t, T_APART, (0, 1.1, 0), 4500, 400, spd=5.0, col=(0.6, 0.45, 0.3))
        if x is not None: out.append(x)
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'drop2':
        A.append((np.array([1.0, 1800/400.0 + 0.4, 0.8]), np.array([1.0, 1205/400.0 + 1.1, 0.8]), (235, 80, 70), 0.95))
    return A

def anchors(t):
    return dict(fil=np.array([0, 1.55*1.6, 0]), clock=np.array([2.3, 2.6, -0.4]), lab=np.array([0.0, 1.5, -0.6]),
                last=np.array([1.2, 1.6, 0.0]), table=np.array([0.0, 1.1, 0.0]), bar1=np.array([-1.0, 1800/400.0, 0.6]),
                bar2=np.array([1.0, 1205/400.0, 0.6]))

IMPACTS = sorted([(0.12, 0.8), (T_SECRET, 0.5), (T_DIE, 1.0), (T_FACT1, 0.6), (T_FAKE1, 0.6), (T_1924, 0.6), (T_DEAL, 0.6),
                  (T_TWO, 0.6), (T_ONE, 0.6), (T_NO, 0.9), (T_WAIT, 0.8), (T_HOTTER, 0.5), (T_FASTER, 0.9), (T_TEST, 0.6),
                  (T_FINE, 0.8), (T_OOPS, 0.5), (T_FACT9, 1.0), (T_PHOEBUS, 0.5), (T_THIRD, 0.7), (T_APART, 0.9), (T_WORLD, 0.6),
                  (T_GUESS, 0.6), (T_HONEST, 0.6)])
GLITCH = [T_DIE, T_NO, T_WAIT, T_FASTER, T_APART]

C = {
 'hook': [((1.8, 3.0, 6.6), (0.0, 2.1, 0.0), 40), ((1.4, 2.9, 5.6), (0.0, 2.2, 0.0), 38)],
 'hook2': [((-1.6, 2.5, 4.4), (0.0, 2.4, 0.0), 40), ((-1.4, 2.5, 3.8), (0.0, 2.45, 0.0), 38)],
 'fof': [((0.0, 2.2, 7.0), (0.0, 1.9, 0.0), 44), ((0.0, 2.2, 6.2), (0.0, 1.9, 0.0), 42)],
 'deal': [((5.0, 4.5, 6.5), (0.0, 0.9, 0.0), 44), ((2.0, 4.2, 7.5), (0.0, 0.9, 0.0), 44)],
 'deal2': [((-4.0, 3.0, 5.0), (0.0, 1.2, 0.0), 42), ((-3.4, 2.8, 4.4), (0.0, 1.2, 0.0), 40)],
 'long': [((2.0, 2.6, 7.0), (1.0, 2.2, 0.0), 44), ((1.8, 2.6, 6.2), (1.0, 2.3, 0.0), 42)],
 'long2': [((3.0, 2.8, 3.6), (2.3, 2.6, -0.6), 40), ((2.9, 2.75, 3.0), (2.3, 2.6, -0.6), 36)],
 'rule': [((1.6, 2.7, 6.0), (1.0, 2.3, 0.0), 44), ((1.4, 2.7, 5.4), (1.0, 2.3, 0.0), 42)],
 'rule2': [((0.6, 2.6, 3.8), (0.0, 2.4, 0.0), 40), ((0.5, 2.6, 3.2), (0.0, 2.45, 0.0), 36)],
 'wait': [((0.9, 2.7, 3.4), (0.0, 2.45, 0.0), 40), ((0.8, 2.65, 3.0), (0.0, 2.45, 0.0), 36)],
 'wait2': [((-2.0, 3.6, 4.0), (0.0, 2.2, 0.0), 42), ((-1.7, 3.3, 3.5), (0.0, 2.2, 0.0), 40)],
 'hot': [((1.0, 2.7, 3.4), (0.0, 2.45, 0.0), 40), ((0.8, 2.6, 2.9), (0.0, 2.45, 0.0), 36)],
 'hot2': [((-0.8, 2.3, 3.0), (0.0, 2.4, 0.0), 40), ((-0.6, 2.35, 2.6), (0.0, 2.45, 0.0), 36)],
 'lab': [((0.0, 4.2, 6.5), (0.0, 0.8, -1.5), 46), ((1.5, 3.8, 6.0), (0.0, 0.8, -1.5), 44)],
 'lab2': [((-2.5, 2.4, 3.6), (0.0, 1.0, -0.6), 44), ((-2.0, 2.2, 3.2), (0.0, 1.0, -0.6), 42)],
 'fine': [((1.6, 2.4, 3.6), (1.2, 1.2, -0.6), 42), ((1.5, 2.3, 3.2), (1.2, 1.2, -0.6), 40)],
 'fine2': [((3.2, 2.6, 4.8), (1.2, 1.4, 0.4), 44), ((2.9, 2.5, 4.4), (1.2, 1.3, 0.4), 42)],
 'verdict': [((3.5, 3.4, 8.5), (1.1, 1.4, 0.4), 46), ((3.2, 3.1, 7.8), (1.1, 1.3, 0.4), 44)],
 'verdict2': [((-2.5, 2.4, 6.0), (0.6, 1.6, 0.0), 44), ((-2.2, 2.4, 5.4), (0.6, 1.6, 0.0), 42)],
 'drop': [((0.0, 3.8, 10.0), (0.0, 2.8, 0.0), 44), ((0.5, 3.8, 9.2), (0.0, 2.8, 0.0), 42)],
 'drop2': [((3.4, 4.2, 7.6), (0.4, 2.9, 0.0), 44), ((3.0, 4.0, 7.0), (0.4, 2.9, 0.0), 42)],
 'war': [((0.0, 5.5, 7.0), (0.0, 1.0, 0.0), 46), ((0.0, 5.0, 6.5), (0.0, 1.0, 0.0), 44)],
 'war2': [((4.5, 3.0, 6.0), (0.0, 1.0, 0.0), 48), ((5.0, 3.4, 7.0), (0.0, 1.0, 0.0), 48)],
 'end': [((0.0, 2.2, 7.0), (0.0, 1.9, 0.0), 44), ((0.5, 2.5, 5.0), (0.0, 2.2, 0.0), 42)],
 'end2': [((1.0, 2.7, 4.2), (0.0, 2.3, 0.0), 40), ((1.2, 2.8, 4.4), (0.0, 2.3, 0.0), 40)],
}
def SHADOW_FOR(n, t): return ((0.0, 1.0, 0.0), 6.0)
def BG_FOR(t): return (0.07, 0.07, 0.1)
SHADOW = {}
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
    if n == 'hook': sh = max(sh, 0.05)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(e - tg))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
