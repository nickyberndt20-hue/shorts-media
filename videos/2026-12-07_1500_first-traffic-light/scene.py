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
def mix(a, b, u): return tuple(np.array(a)*(1-u) + np.array(b)*u)

SENT_NAMES = ['hook', 'fof', 'london', 'engineer', 'arms', 'night', 'cop', 'notclose', 'leak', 'boom', 'verdict', 'gone', 'end']
EXTRA = [('hook2', wt(0, 'exploded') - 0.06), ('fof2', wt(1, 'guess') - 0.06), ('london2', wt(2, 'carriages') - 0.06),
         ('london3', wt(2, 'parliament') - 0.06), ('engineer2', wt(3, 'built') - 0.06), ('arms2', wt(4, 'stop') - 0.06),
         ('night2', wt(5, 'red') - 0.06), ('cop2', wt(6, 'hand') - 0.06), ('notclose2', wt(7, 'not') - 0.06),
         ('leak2', wt(8, 'pole') - 0.06), ('boom2', wt(9, 'burned') - 0.06), ('gone2', wt(11, 'over') - 0.06),
         ('end2', wt(12, 'runs') - 0.06), ('london4', wt(2, 'jammed') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] in '234' else n

T_EXPL = wt(0, 'exploded'); T_FACT = wt(1, 'fact'); T_GUESS = wt(1, 'guess'); T_1868 = wt(2, '1868'); T_JAM = wt(2, 'jammed')
T_PARL = wt(2, 'parliament'); T_RAIL = wt(3, 'railway'); T_BUILT = wt(3, 'built'); T_ARMS = wt(4, 'arms'); T_STOP = wt(4, 'stop')
T_NIGHT = wt(5, 'night'); T_RED = wt(5, 'red'); T_GREEN = wt(5, 'green'); T_COP = wt(6, 'police'); T_HAND = wt(6, 'hand')
T_NOT = wt(7, 'not'); T_LEAK = wt(8, 'leaked'); T_POLE = wt(8, 'pole'); T_BOOM = wt(9, 'boom'); T_BLEW = wt(9, 'blew')
T_BURN = wt(9, 'burned'); T_VERD = wt(10, 'verdict'); T_VFACT = wt(10, 'fact'); T_50 = wt(11, '50'); T_SEND = wt(12, 'send')
T_BALL = T_BOOM

POST = (0.12, 0.26, 0.18); GOLD = (0.85, 0.7, 0.3); STONE = (0.78, 0.70, 0.52); ROAD = (0.42, 0.38, 0.33)
REDL = (1.0, 0.15, 0.1); GREENL = (0.2, 1.0, 0.35); COPC = (0.08, 0.1, 0.22); SKIN = (0.93, 0.78, 0.65)
BG_DAY = (0.74, 0.76, 0.74); BG_NIGHT = (0.03, 0.04, 0.08); BG_RAIL = (0.78, 0.82, 0.86)
NIGHT_SHOTS = ('hook', 'hook2', 'night', 'night2', 'leak', 'leak2', 'boom', 'boom2', 'end', 'end2', 'fof', 'fof2')
def night(t): return shot_of(t)[1] in NIGHT_SHOTS
def BG_FOR(t):
    n = base(shot_of(t)[1])
    if n == 'engineer': return BG_RAIL
    return BG_NIGHT if night(t) else BG_DAY
def SHADOW_FOR(n, t):
    if base(n) == 'engineer': return ((0, 1, 40), 4)
    return ((0, 1.5, -0.8), 5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

PX = np.array([0.0, 0.0, -1.0])     # signal post base
LAMP = PX + np.array([0, 4.15, 0])
def blast(t):
    """0..1 explosion strength"""
    n = base(shot_of(t)[1])
    if n == 'hook': return math.exp(-max(0, t - 0.15)*1.2) if t < T_EXPL else min(1, 0.3 + 0.7*math.exp(-(t - T_EXPL)*2))
    if n == 'boom': return 0.0 if t < T_BOOM - 0.05 else math.exp(-(t - T_BOOM)*1.4)
    return 0.0
def lamp_col(t):
    n = base(shot_of(t)[1])
    if n == 'night': return GREENL if t > T_GREEN - 0.05 else REDL
    if n in ('leak', 'cop', 'end'): return REDL if (t % 1.6) < 0.8 else GREENL
    return REDL

def person(r, I, p, t, sc_=1.0, col=COPC, helmet=True, sick=0.0, lean=0.0, arm=None):
    Pm = M(T(*p), R((0, 0, 1), lean), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.24, 0.55, 0.17)), col, spec=0.3))
    for sx in (-0.08, 0.08):
        I.append(it(r, 'sph', M(Pm, T(sx*1.2, 0.8, 0.17), S(0.025)), GOLD, spec=0.9))
    face = mix(SKIN, (0.25, 0.2, 0.18), sick)
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), face, spec=0.2))
    for sx in (-0.065, 0.065):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.36, 0.17), S(0.025)), (0.05, 0.05, 0.05)))
    I.append(it(r, 'box', M(Pm, T(0, 1.24, 0.18), S(0.08, 0.02 + 0.03*sick, 0.02)), (0.45, 0.15, 0.15)))
    if helmet:
        I.append(it(r, 'sph', M(Pm, T(0, 1.55, -0.01), S(0.17, 0.26, 0.18)), col, spec=0.5))
        I.append(it(r, 'sph', M(Pm, T(0, 1.83, 0), S(0.035)), GOLD, spec=0.9))
        I.append(it(r, 'sph', M(Pm, T(0, 1.55, 0.17), S(0.04)), GOLD, spec=0.9))
    if arm is not None:
        sh = np.array(p) + np.array([0.24 if arm[0] > p[0] else -0.24, 1.05, 0])*sc_
        I.append(it(r, 'cyl', seg(sh, arm, 0.045*sc_), col))
        I.append(it(r, 'sph', M(T(*arm), S(0.055*sc_)), face))

def signal_post(r, I, t, arm_ang=0.0, lit=0.0, broken=0.0):
    B = M(T(*PX))
    I.append(it(r, 'cyl', M(B, S(0.36, 0.5, 0.36)), POST, spec=0.5))
    I.append(it(r, 'cyl', M(B, T(0, 0.5, 0), S(0.2, 3.0, 0.2)), POST, spec=0.5))
    for y in (0.5, 1.6, 3.5):
        I.append(it(r, 'cyl', M(B, T(0, y, 0), S(0.26, 0.08, 0.26)), GOLD, spec=0.9, shin=80))
    # crank at the base
    I.append(it(r, 'cyl', M(B, T(0.25, 1.0, 0), R((0, 0, 1), math.pi/2), S(0.04, 0.15, 0.04)), GOLD, spec=0.9))
    I.append(it(r, 'cyl', M(B, T(0.4, 1.0, 0), R((1, 0, 0), t*3 if base(shot_of(t)[1]) == 'cop' else 0), T(0, 0.12, 0), S(0.03, 0.12, 0.03)), GOLD, spec=0.9))
    # semaphore arms (pivot at top, 0 = horizontal = stop, 1 = hanging down)
    for sgn in (-1, 1):
        piv = np.array([sgn*0.2, 3.55, 0.0])
        ang = sgn*(arm_ang*1.25)
        A = M(B, T(*piv), R((0, 0, 1), -ang if sgn > 0 else -ang))
        I.append(it(r, 'box', M(A, T(sgn*0.55, 0, 0), S(1.1, 0.16, 0.05)), (0.85, 0.12, 0.1), spec=0.4))
        I.append(it(r, 'box', M(A, T(sgn*0.55, 0, 0.03), S(0.9, 0.04, 0.02)), (0.95, 0.95, 0.95)))
    # lantern
    if broken < 0.5:
        lc = lamp_col(t)
        I.append(it(r, 'box', M(B, T(0, 3.95, 0), S(0.42, 0.5, 0.42)), (0.1, 0.1, 0.1), spec=0.6))
        I.append(it(r, 'box', M(B, T(0, 3.95, 0), S(0.46, 0.38, 0.3)), mix((0.4, 0.4, 0.4), lc, max(lit, 0.2)), emis=2.2*lit, spec=0.8))
        I.append(it(r, 'cyl', M(B, T(0, 4.2, 0), S(0.28, 0.1, 0.28)), GOLD, spec=0.9))
        I.append(it(r, 'sph', M(B, T(0, 4.35, 0), S(0.1)), GOLD, spec=0.9))
    else:
        # jagged stump
        for k in range(5):
            a = k/5*2*math.pi
            I.append(it(r, 'box', M(B, T(0.15*math.cos(a), 3.75, 0.15*math.sin(a)), R((0, 1, 0), a), R((0, 0, 1), 0.3), S(0.08, 0.3, 0.04)), (0.12, 0.12, 0.12)))

def horse_cart(r, I, x, z, t, dirn=1, col=(0.45, 0.28, 0.15), trot=1.0):
    B = M(T(x, 0, z), R((0, 1, 0), 0 if dirn > 0 else math.pi))
    bob = 0.03*abs(math.sin(t*9*trot))
    dark = mix(col, (0.08, 0.06, 0.05), 0.5)
    I.append(it(r, 'rb', M(B, T(0.65, 0.95 + bob, 0), S(0.5, 0.2, 0.17)), col, spec=0.3))
    I.append(it(r, 'cyl', M(B, seg((1.0, 1.0 + bob, 0), (1.25, 1.45 + bob, 0), 0.1)), col))
    I.append(it(r, 'rb', M(B, T(1.38, 1.42 + bob, 0), R((0, 0, 1), -0.5), S(0.22, 0.09, 0.09)), col))
    I.append(it(r, 'box', M(B, T(1.12, 1.35 + bob, 0), R((0, 0, 1), -1.0), S(0.36, 0.06, 0.05)), dark))
    for sz in (-0.05, 0.05):
        I.append(it(r, 'box', M(B, T(1.28, 1.56 + bob, sz), S(0.04, 0.1, 0.03)), col))
    I.append(it(r, 'cyl', M(B, seg((0.15, 1.0 + bob, 0), (-0.02, 0.6, 0), 0.05)), dark))
    for k, (lx, lz) in enumerate(((0.3, 0.1), (0.3, -0.1), (1.0, 0.1), (1.0, -0.1))):
        sw = 0.3*math.sin(t*9*trot + k*1.6)*trot
        top = np.array([lx, 0.85 + bob, lz]); foot = np.array([lx + 0.15*sw, 0.0, lz])
        I.append(it(r, 'cyl', M(B, seg(foot, top, 0.045)), dark))
    I.append(it(r, 'box', M(B, T(-0.45, 0.8, 0), S(0.8, 0.45, 0.65)), (0.15, 0.15, 0.17), spec=0.5))
    I.append(it(r, 'box', M(B, T(-0.45, 1.07, 0), S(0.84, 0.06, 0.7)), (0.3, 0.12, 0.1)))
    for sz in (-0.36, 0.36):
        I.append(it(r, 'cyl', M(B, T(-0.45, 0.4, sz), R((1, 0, 0), math.pi/2), R((0, 1, 0), -t*5*dirn*trot), S(0.4, 0.04, 0.4), T(0, -0.5, 0)), (0.35, 0.22, 0.1)))
    I.append(it(r, 'cyl', M(B, seg((-0.05, 0.85, 0.2), (0.4, 0.95, 0.12), 0.02)), (0.3, 0.2, 0.1)))
    I.append(it(r, 'cyl', M(B, seg((-0.05, 0.85, -0.2), (0.4, 0.95, -0.12), 0.02)), (0.3, 0.2, 0.1)))

def parliament(r, I):
    Z = -6.0
    I.append(it(r, 'box', M(T(0, 1.6, Z), S(16, 3.2, 1.5)), STONE, spec=0.1))
    for k in range(-15, 16):
        I.append(it(r, 'box', M(T(k*0.5, 3.45, Z + 0.7), S(0.08, 0.5, 0.08)), STONE))
        if k % 2 == 0:
            for y in (1.0, 2.2):
                I.append(it(r, 'box', M(T(k*0.5, y, Z + 0.76), S(0.18, 0.6, 0.02)), (0.3, 0.32, 0.38), spec=0.7))
    # clock tower (generic)
    I.append(it(r, 'box', M(T(4.5, 3.6, Z + 0.2), S(1.0, 7.2, 1.0)), STONE, spec=0.1))
    I.append(it(r, 'cyl', M(T(4.5, 5.8, Z + 0.72), R((1, 0, 0), math.pi/2), S(0.38, 0.04, 0.38)), (0.95, 0.92, 0.8), emis=0.15))
    I.append(it(r, 'box', M(T(4.5, 7.6, Z + 0.2), R((0, 1, 0), 0.785), S(0.6, 0.8, 0.6)), (0.25, 0.3, 0.28)))

def street(r, I, t, carts=4, chaos=0.0):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(60, 0.1, 30)), ROAD, spec=0.05))
    I.append(it(r, 'box', M(T(0, 0.0, -2.2), S(60, 0.14, 1.6)), (0.6, 0.58, 0.55)))
    parliament(r, I)
    cols = [(0.45, 0.28, 0.15), (0.2, 0.15, 0.12), (0.7, 0.55, 0.35), (0.35, 0.3, 0.28)]
    JAM = [(-3.4, 0.5, 1), (-1.3, 0.55, 1), (0.8, 0.45, 1), (2.9, 0.5, 1), (-2.4, 1.9, -1), (-0.2, 2.0, -1), (2.0, 1.85, -1), (4.2, 1.95, -1)]
    for k in range(min(carts, len(JAM))):
        x0, z0, d_ = JAM[k]
        x = x0 + d_*0.12*t + chaos*0.12*math.sin(t*2.3 + k)
        horse_cart(r, I, x, z0 + chaos*0.06*math.sin(t*3 + k), t, dirn=d_, col=cols[k % 4], trot=0.35)

def rail_scene(r, I, t):
    Z = 40.0
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.5, 0.48, 0.4)))
    for sz in (-0.35, 0.35):
        I.append(it(r, 'box', M(T(0, 0.08, Z + sz), S(30, 0.08, 0.06)), (0.55, 0.55, 0.58), spec=0.9))
    for k in range(-20, 21):
        I.append(it(r, 'box', M(T(k*0.6, 0.03, Z), S(0.16, 0.05, 1.1)), (0.35, 0.25, 0.15)))
    # railway semaphore signal
    P = np.array([-0.8, 0, Z - 1.0])
    I.append(it(r, 'cyl', M(T(*P), S(0.07, 3.0, 0.07)), (0.9, 0.9, 0.88)))
    ang = 0.7*(1 - ss(T_RAIL, T_RAIL + 0.5, t)) if t < T_BUILT else 0.7*ss(T_BUILT, T_BUILT + 0.3, t)
    A = M(T(*(P + [0.1, 2.8, 0.05])), R((0, 0, 1), -ang))
    I.append(it(r, 'box', M(A, T(0.45, 0, 0), S(0.9, 0.14, 0.04)), (0.85, 0.12, 0.1)))
    I.append(it(r, 'box', M(A, T(0.6, 0, 0.025), S(0.1, 0.14, 0.02)), (0.95, 0.95, 0.95)))
    # engineer with top hat holding a blueprint
    person(r, I, (0.6, 0, Z + 0.9), t, sc_=1.0, col=(0.2, 0.18, 0.16), helmet=False, arm=np.array([1.0, 1.0, Z + 1.15]))
    I.append(it(r, 'cyl', M(T(0.6, 1.5, Z + 0.9), S(0.13, 0.32, 0.13)), (0.08, 0.08, 0.08)))
    I.append(it(r, 'cyl', M(T(0.6, 1.5, Z + 0.9), S(0.22, 0.02, 0.22)), (0.08, 0.08, 0.08)))
    if t > T_BUILT - 0.1:
        u = eob((t - T_BUILT + 0.1)/0.35)
        I.append(it(r, 'box', M(T(1.1, 1.1, Z + 1.2), R((0, 1, 0), -0.4), S(0.55*u + 0.01, 0.4*u + 0.01, 0.01)), (0.25, 0.45, 0.85), emis=0.2))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'engineer': rail_scene(r, I, t); return I
    if bn == 'gone':
        street(r, I, t, carts=8, chaos=1.0)
        # empty base only
        I.append(it(r, 'cyl', M(T(*PX), S(0.36, 0.12, 0.36)), (0.3, 0.3, 0.3)))
        return I
    nite = night(t)
    street(r, I, t, carts=8 if bn == 'london' else 0, chaos=1.0 if bn == 'london' else 0.0)
    if bn == 'london' and n in ('london', 'london2', 'london4'):
        return I
    arm = 0.0
    if bn == 'arms': arm = 1.0 - ss(T_STOP - 0.4, T_STOP, t)
    if bn in ('night', 'leak', 'end', 'hook', 'boom', 'fof'): arm = 0.6
    if bn == 'cop': arm = 0.5 + 0.5*math.sin((t - a)*3)
    lit = 1.0 if nite else 0.0
    bl = blast(t)
    broken = 1.0 if (bn == 'verdict' or (bn == 'boom' and t > T_BOOM) or (bn == 'hook' and t > 0.15)) else 0.0
    signal_post(r, I, t, arm_ang=arm, lit=lit, broken=broken)
    cop_burn = 0.0; lean = 0.0
    if bn == 'boom' and t > T_BOOM: cop_burn = 0.7; lean = 0.35*ss(T_BOOM, T_BOOM + 0.3, t)
    if bn == 'hook' and t > 0.15: cop_burn = 0.7; lean = 0.35
    if bn == 'verdict': cop_burn = 0.7; lean = 0.2
    if bn in ('cop', 'night', 'leak', 'boom', 'hook', 'end', 'verdict', 'notclose', 'arms', 'fof'):
        armp = PX + np.array([0.45, 1.0 + (0.12*math.sin((t - a)*3) if bn == 'cop' else 0), 0.1]) if bn != 'boom' or t < T_BOOM else None
        person(r, I, PX + np.array([1.0, 0, 0.2]), t, sc_=1.0, sick=cop_burn, lean=-lean, arm=armp)
    if bl > 0.01:
        I.append(it(r, 'sph', M(T(*LAMP), S(0.4 + 1.6*(1 - bl) )), (1.0, 0.75, 0.3), emis=3.0*bl, alpha=min(0.9, bl), order=2, center=tuple(LAMP)))
    if bn == 'notclose' and t > T_NOT - 0.05:
        u = eob((t - T_NOT + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 2.4, 0.6), R((0, 0, 1), sgn*0.785), S(1.8*sc2, 0.2*sc2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))
    if bn == 'verdict' and t > T_VFACT - 0.05:
        u = eob((t - T_VFACT + 0.05)/0.3); s2 = 0.3 + 0.7*u
        I.append(it(r, 'box', M(T(0.45, 2.6, 0.6), R((0, 0, 1), 0.8), S(0.16*s2, 0.7*s2, 0.1)), (0.3, 0.85, 0.4), emis=0.4))
        I.append(it(r, 'box', M(T(0.1, 2.42, 0.6), R((0, 0, 1), -0.75), S(0.16*s2, 0.4*s2, 0.1)), (0.3, 0.85, 0.4), emis=0.4))
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((1500, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    t0 = None
    if bn == 'hook': t0 = 0.15 if t < T_EXPL else T_EXPL
    if bn == 'boom' and t >= T_BOOM - 0.02: t0 = T_BOOM
    if t0 is not None:
        d = t - t0
        for kk in range(260):
            sd = PS[kk]
            v = (sd[:3] - 0.5)*np.array([6, 5, 6]) + np.array([0, 1.5, 0])
            p = LAMP + v*d*(1.2 - 0.5*d) + np.array([0, -1.5*d*d, 0])
            fade = max(0.0, 1 - d*0.7)
            if fade <= 0: continue
            hot = sd[3]
            col = (1.0, 0.45 + 0.45*hot, 0.1 + 0.2*hot) if kk < 180 else (0.15, 0.15, 0.15)
            out.append([p[0], p[1], p[2], (0.04 + 0.06*sd[4])*(0.6 + 0.6*fade), *col])
    if bn in ('leak',):
        for kk in range(120):
            sd = PS[400 + kk]
            u = (t*0.7 + sd[0]) % 1.0
            p = PX + np.array([(sd[1] - 0.5)*0.15, 0.3 + u*3.6, (sd[2] - 0.5)*0.15]) + np.array([0.05*math.sin(t*4 + sd[3]*9), 0, 0])
            out.append([p[0], p[1], p[2], 0.035, 0.55, 0.8, 0.45])
    if bn in ('verdict', 'boom') and (bn == 'verdict' or t > T_BOOM + 0.4):
        for kk in range(90):
            sd = PS[700 + kk]
            u = (t*0.4 + sd[0]) % 1.0
            p = LAMP + np.array([(sd[1] - 0.5)*0.5 + u*0.6, u*2.0, (sd[2] - 0.5)*0.5])
            out.append([p[0], p[1], p[2], 0.05 + 0.12*u, 0.25, 0.25, 0.27])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(lamp=LAMP + np.array([0.25, 0, 0]), arm=PX + np.array([1.2, 3.55, 0]), cop=PX + np.array([1.0, 1.85, 0.2]),
                crank=PX + np.array([0.45, 1.0, 0.0]), pole=PX + np.array([0.0, 2.2, 0.0]), parl=np.array([4.5, 6.5, -5.5]),
                sig=np.array([-0.4, 2.8, 39.0]))

IMPACTS = sorted([(0.2, 1.0), (T_EXPL, 1.0), (T_GUESS, 0.5), (T_1868, 0.7), (T_JAM, 0.6), (T_BUILT, 0.7), (T_STOP, 0.8),
                  (T_RED, 0.6), (T_GREEN, 0.6), (T_NOT, 0.9), (T_POLE, 0.6), (T_BOOM, 1.0), (T_BURN, 0.7), (T_VFACT, 1.0), (T_50, 0.8)])
GLITCH = [T_NOT, T_LEAK, T_VERD]

C = {
 'hook': [((1.6, 2.6, 5.6), (0, 2.8, -1), 50), ((1.2, 2.8, 5.0), (0, 3.0, -1), 48)],
 'hook2': [((-1.6, 3.4, 3.6), (0, 3.6, -1), 46), ((-1.3, 3.5, 3.2), (0, 3.7, -1), 44)],
 'fof': [((0.0, 3.0, 6.2), (0, 2.4, -1), 52), ((0.4, 2.8, 5.6), (0, 2.4, -1), 50)],
 'fof2': [((2.2, 4.4, 3.4), (0, 3.6, -1), 44), ((1.9, 4.3, 3.0), (0, 3.7, -1), 42)],
 'london': [((-3.0, 1.8, 5.4), (0, 0.9, 1.0), 50), ((-2.6, 1.7, 5.0), (0, 0.9, 1.0), 48)],
 'london2': [((2.2, 1.3, 4.6), (0, 0.8, 1.2), 46), ((1.8, 1.2, 4.3), (-0.4, 0.8, 1.2), 44)],
 'london4': [((0, 3.6, 7.0), (0, 0.8, 1.0), 52), ((0, 3.2, 6.4), (0, 0.8, 1.0), 50)],
 'london3': [((1.0, 2.0, 5.0), (4.0, 4.5, -5.5), 52), ((1.4, 2.2, 4.4), (4.2, 5.0, -5.5), 50)],
 'engineer': [((2.6, 1.6, 44.6), (0.2, 1.6, 40), 48), ((2.2, 1.6, 44.2), (0.2, 1.6, 40), 46)],
 'engineer2': [((2.2, 1.6, 43.8), (0.4, 1.4, 40.6), 44), ((2.0, 1.6, 43.5), (0.4, 1.4, 40.6), 42)],
 'arms': [((0.0, 2.6, 6.6), (0, 2.8, -1), 52), ((0.3, 2.8, 6.0), (0, 2.9, -1), 50)],
 'arms2': [((0.0, 3.6, 3.0), (0, 3.5, -1), 46), ((0.0, 3.6, 2.6), (0, 3.5, -1), 44)],
 'night': [((1.4, 3.0, 4.4), (0, 3.4, -1), 46), ((1.0, 3.2, 3.8), (0, 3.6, -1), 44)],
 'night2': [((0.2, 4.0, 1.6), (0, 3.95, -1), 42), ((-0.2, 4.0, 1.4), (0, 3.95, -1), 40)],
 'cop': [((2.6, 1.6, 3.6), (0.6, 1.2, -0.6), 46), ((2.2, 1.5, 3.2), (0.6, 1.2, -0.6), 44)],
 'cop2': [((1.4, 1.2, 1.4), (0.5, 1.0, -0.8), 42), ((1.2, 1.15, 1.2), (0.5, 1.0, -0.8), 40)],
 'notclose': [((0, 2.6, 7.0), (0, 2.2, 0), 52), ((0, 2.4, 6.4), (0, 2.2, 0), 50)],
 'notclose2': [((2.4, 2.0, 5.4), (0, 2.2, 0), 48), ((2.0, 2.0, 5.0), (0, 2.2, 0), 46)],
 'leak': [((1.2, 1.2, 3.0), (0, 1.8, -1), 46), ((1.0, 1.6, 2.8), (0, 2.6, -1), 44)],
 'leak2': [((-0.8, 3.0, 2.6), (0, 3.4, -1), 44), ((-0.6, 3.2, 2.3), (0, 3.6, -1), 42)],
 'boom': [((1.6, 2.6, 5.6), (0, 2.8, -1), 50), ((2.0, 2.4, 6.2), (0, 2.6, -1), 52)],
 'boom2': [((1.8, 1.6, 2.6), (0.8, 1.4, -0.6), 44), ((1.6, 1.5, 2.3), (0.8, 1.4, -0.6), 42)],
 'verdict': [((0, 2.4, 6.4), (0, 2.4, 0), 52), ((0, 2.5, 5.8), (0, 2.5, 0), 50)],
 'gone': [((0, 3.0, 7.0), (0, 1.2, 0), 52), ((0.8, 2.6, 6.2), (0, 1.0, 0), 50)],
 'gone2': [((-2.6, 1.4, 4.0), (0, 0.8, 0.6), 48), ((-2.2, 1.3, 3.6), (0, 0.8, 0.6), 46)],
 'end': [((-1.2, 2.4, 5.2), (0, 3.0, -1), 50), ((-0.4, 2.5, 5.4), (0, 2.9, -1), 50)],
 'end2': [((1.2, 2.6, 5.4), (0, 2.9, -1), 50), ((1.6, 2.6, 5.6), (0, 2.8, -1), 50)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if blast(t) > 0.3: sh = max(sh, 0.05*blast(t))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
