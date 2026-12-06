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

SENT_NAMES = ['hook', 'factfake', 'greeks', 'measured', 'scholars', 'doubt', 'wait', 'nope', 'smaller', 'critics', 'lucky', 'book', 'end']
EXTRA = [('hook2', wt(0, 'flat') - 0.06), ('factfake2', wt(1, 'flips') - 0.06), ('greeks2', wt(2, 'knew') - 0.06),
         ('measured2', wt(3, 'how') - 0.06), ('scholars2', wt(4, 'very') - 0.06), ('doubt2', wt(5, 'much') - 0.06),
         ('wait2', wt(6, 'edge') - 0.06), ('nope2', wt(7, 'argued') - 0.06), ('smaller2', wt(8, 'much') - 0.06),
         ('critics2', wt(9, 'asia') - 0.06), ('lucky2', wt(10, 'america') - 0.06), ('book2', wt(11, 'eighteen') - 0.06),
         ('book3', wt(11, 'helped') - 0.06), ('end2', wt(12, 'send') - 0.06), ('factfake3', wt(1, 'the') - 0.06), ('hook3', wt(0, 'thought') - 0.06)]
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

T_FLAT = wt(0, 'flat'); T_RIGHT = wt(0, 'right'); T_FACT = wt(1, 'fact'); T_FAKE1 = wt(1, 'fake'); T_FLIPS = wt(1, 'flips')
T_BALL_W = wt(2, 'knew'); T_MEAS = wt(3, 'measured'); T_SCH = wt(4, 'scholars'); T_SAME = wt(4, 'same'); T_COL = wt(5, 'columbus')
T_WAIT = wt(6, 'wait'); T_EDGE = wt(6, 'edge'); T_NOPE = wt(7, 'nope'); T_SIZE = wt(7, 'size'); T_SMALL = wt(8, 'smaller')
T_RIGHT9 = wt(9, 'right'); T_FAR = wt(9, 'farther'); T_LUCKY = wt(10, 'lucky'); T_AMER = wt(10, 'america'); T_1828 = wt(11, 'eighteen')
T_HELP = wt(11, 'helped'); T_VERD = wt(12, 'verdict'); T_FAKE = wt(12, 'fake'); T_SEND = wt(12, 'send')
T_BALL = T_NOPE

SPACE = (0.02, 0.03, 0.08); SKY = (0.72, 0.84, 0.95); PARCH = (0.93, 0.86, 0.72)
OCEAN = (0.15, 0.42, 0.78); LAND = (0.35, 0.65, 0.3)
def world(n):
    bn = base(n)
    if bn in ('hook', 'factfake', 'wait', 'end'): return 'disc'
    if bn in ('greeks', 'measured'): return 'greek'
    if bn in ('scholars', 'book'): return 'study'
    if bn in ('doubt', 'lucky'): return 'sea'
    return 'globes'
def BG_FOR(t):
    w = world(shot_of(t)[1])
    return SPACE if w in ('disc', 'globes') else (SKY if w in ('greek', 'sea') else (0.25, 0.18, 0.12))
WZ = dict(disc=0.0, greek=40.0, study=80.0, sea=-40.0, globes=120.0)
def SHADOW_FOR(n, t):
    return ((0, 0.8, WZ[world(n)]), 5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(48)); r.mesh('sph', g.sphere(24, 40))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('ell', g.superellipsoid(1, 1, 16, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))

# continents as (lat, lon, size) blobs
CONT = [(50, 10, 0.32), (40, 30, 0.3), (10, 20, 0.35), (-10, 25, 0.3), (45, 80, 0.4), (30, 100, 0.35), (60, 100, 0.35),
        (45, -100, 0.4), (35, -90, 0.3), (-15, -60, 0.35), (-30, -65, 0.25), (-25, 135, 0.3), (65, -40, 0.2)]
def sph_pt(c, rad, lat, lon, spin=0.0):
    la = math.radians(lat); lo = math.radians(lon) + spin
    return np.array(c) + rad*np.array([math.cos(la)*math.sin(lo), math.sin(la), math.cos(la)*math.cos(lo)])
def globe(r, I, c, rad, spin=0.0, alpha=1.0):
    I.append(it(r, 'sph', M(T(*c), S(rad)), OCEAN, spec=0.6, shin=60))
    for (la, lo, sz) in CONT:
        p = sph_pt(c, rad*0.985, la, lo, spin)
        n = (p - np.array(c))/rad
        I.append(it(r, 'ell', M(T(*p), R(np.cross([0, 1, 0], n) + 1e-6*np.array([1, 0, 0]), math.acos(cl(n[1], -1, 1))), S(sz*rad*0.6, 0.04*rad, sz*rad*0.5)), LAND, spec=0.2))

def ship(r, I, p, sc_=1.0, tilt=0.0, yaw=0.0):
    B = M(T(*p), R((0, 1, 0), yaw), R((0, 0, 1), tilt), S(sc_))
    I.append(it(r, 'rb', M(B, T(0, 0.12, 0), S(0.5, 0.14, 0.17)), (0.45, 0.28, 0.15), spec=0.3))
    I.append(it(r, 'cyl', M(B, T(0, 0.2, 0), S(0.025, 0.85, 0.025)), (0.35, 0.22, 0.12)))
    for k, (y, w) in enumerate(((0.45, 0.36), (0.78, 0.28))):
        I.append(it(r, 'box', M(B, T(0, y + 0.05, 0.03), S(w*0.08, 0.26, w)), (0.97, 0.95, 0.88), spec=0.1))
    I.append(it(r, 'box', M(B, T(0.38, 0.95, 0), S(0.01, 0.06, 0.1)), (0.85, 0.15, 0.1)))

def disc_world(r, t, I):
    k, n, a, b = shot_of(t); bn = base(n)
    flip = 0.0
    if bn == 'factfake' and n != 'factfake':
        flip = ease((t - T_FLIPS + 0.05)/0.6)*math.pi if n == 'factfake2' else 0.0
    tilt = 0.0
    B = M(T(0, 0, 0), R((1, 0, 0), flip), R((0, 1, 0), t*0.2))
    if t > T_FLIPS + 0.25 and n == 'factfake2':
        # the flip reveals a ball
        u = eob((t - T_FLIPS - 0.25)/0.35)
        globe(r, I, (0, 0, 0), 1.3*u + 0.05, spin=t*0.3)
        return
    # disc: ocean top, land in middle, rock underside, ice wall rim
    I.append(it(r, 'cyl', M(B, T(0, -0.6, 0), S(2.2, 0.6, 2.2)), (0.45, 0.35, 0.28), spec=0.1))
    I.append(it(r, 'cyl', M(B, T(0, -0.02, 0), S(2.2, 0.04, 2.2)), OCEAN, spec=0.7, shin=80))
    for (x, z, s_) in ((0.2, 0.3, 0.7), (-0.6, -0.4, 0.5), (0.8, -0.6, 0.4)):
        I.append(it(r, 'ell', M(B, T(x, 0.02, z), S(s_, 0.06, s_*0.8)), LAND, spec=0.1))
    I.append(it(r, 'cyl', M(B, T(0, -0.6, 0), S(1.6, 0.4, 1.6)), (0.35, 0.27, 0.2)))
    # sun above
    I.append(it(r, 'sph', M(T(1.6, 2.6, -2.0), S(0.3)), (1.0, 0.85, 0.3), emis=1.2))
    # ship near the edge, tipping over
    if bn in ('hook', 'wait', 'end') or n == 'factfake':
        tp = 0.0
        if bn == 'hook': tp = 0.4 + 0.5*ss(a, T_RIGHT, t)
        if bn == 'wait': tp = 1.1*ss(T_EDGE - 0.3, T_EDGE + 0.4, t)
        if bn == 'end': tp = 0.25
        ex = 2.05 + 0.12*tp
        ship(r, I, (ex, 0.0 - 0.25*tp*tp, 0.6), sc_=0.55, tilt=-tp, yaw=0.0)
    # big red cross on verdict
    if bn == 'end' and t > T_FAKE - 0.05:
        u = eob((t - T_FAKE + 0.05)/0.3); sc2 = 1 + 2.0*(1 - u)
        for sgn in (-1, 1):
            I.append(it(r, 'box', M(T(0, 0.3, 1.8), R((0, 0, 1), sgn*0.785), S(3.2*sc2, 0.32*sc2, 0.12)), (0.9, 0.12, 0.1), emis=0.35))

def greek_world(r, t, I):
    Z = WZ['greek']
    k, n, a, b = shot_of(t)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(40, 0.1, 40)), (0.85, 0.78, 0.6)))
    if base(n) == 'greeks':
        # temple: steps + columns + roof
        I.append(it(r, 'box', M(T(0, 0.1, Z - 1.5), S(4.4, 0.2, 1.6)), (0.93, 0.92, 0.88)))
        for j in range(6):
            I.append(it(r, 'cyl', M(T(-1.9 + j*0.76, 0.2, Z - 1.5), S(0.14, 2.0, 0.14)), (0.95, 0.94, 0.9), spec=0.2))
        I.append(it(r, 'box', M(T(0, 2.3, Z - 1.5), S(4.6, 0.25, 1.7)), (0.93, 0.92, 0.88)))
        I.append(it(r, 'box', M(T(0, 2.55, Z - 1.5), R((0, 0, 1), 0.0), S(4.0, 0.3, 1.4)), (0.9, 0.88, 0.83)))
        u = eob((t - T_BALL_W + 0.1)/0.35) if t > T_BALL_W - 0.1 else 0.0
        globe(r, I, (0, 1.25, Z + 0.4), 0.7*max(0.15, u) if n == 'greeks2' else 0.0001, spin=t*0.5)
    else:
        # measuring: big globe with two sticks; parallel sun rays; one stick casts a shadow
        c = np.array([0, 0.0, Z])
        globe(r, I, c, 1.6, spin=0.0)
        for lat, col in ((30, (0.9, 0.9, 0.9)), (37, (0.9, 0.9, 0.9))):
            p = sph_pt(c, 1.6, lat, 0)
            nrm = (p - c)/1.6
            I.append(it(r, 'cyl', seg(p, p + nrm*0.35, 0.025), (0.95, 0.95, 0.95), spec=0.4))
        I.append(it(r, 'sph', M(T(-0.2, 4.5, Z + 0.5), S(0.35)), (1.0, 0.85, 0.3), emis=1.2))

def study_world(r, t, I):
    Z = WZ['study']
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.35, 0.25, 0.16)))
    I.append(it(r, 'box', M(T(0, 0.4, Z), S(2.6, 0.8, 1.4)), (0.42, 0.27, 0.14), spec=0.3))
    for sx in (-1, 1):   # candles
        I.append(it(r, 'cyl', M(T(sx*1.0, 0.8, Z - 0.4), S(0.06, 0.35, 0.06)), (0.95, 0.92, 0.8)))
        fl = 1 + 0.15*math.sin(t*23 + sx)
        I.append(it(r, 'ell', M(T(sx*1.0, 1.2, Z - 0.4), S(0.035, 0.07*fl, 0.035)), (1.0, 0.75, 0.25), emis=1.5))
    if bn == 'scholars':
        # open book with a round-Earth drawing, globe floating above
        for sx in (-1, 1):
            I.append(it(r, 'box', M(T(sx*0.35, 0.84, Z + 0.1), R((0, 0, 1), -sx*0.08), S(0.68, 0.04, 0.9)), PARCH))
        I.append(it(r, 'cyl', M(T(0.35, 0.87, Z + 0.1), S(0.22, 0.01, 0.22)), (0.3, 0.45, 0.7)))
        for j in range(5):
            I.append(it(r, 'box', M(T(-0.35, 0.87, Z - 0.2 + j*0.13), S(0.5, 0.004, 0.025)), (0.35, 0.3, 0.25)))
        up = 0.2*math.sin(t*2)
        globe(r, I, (0, 1.75 + up*0.3, Z), 0.42 + (0.1*ss(T_SAME - 0.1, T_SAME + 0.3, t) if n == 'scholars2' else 0), spin=t*0.8)
        # scholars' hats (generic figures) left/right
        for sx in (-1.6, 1.6):
            I.append(it(r, 'rb', M(T(sx, 0.9, Z - 0.6), S(0.25, 0.8, 0.2)), (0.35, 0.2, 0.4)))
            I.append(it(r, 'sph', M(T(sx, 1.85, Z - 0.6), S(0.18)), (0.93, 0.78, 0.65)))
            I.append(it(r, 'cyl', M(T(sx, 2.0, Z - 0.6), S(0.2, 0.06, 0.2)), (0.1, 0.1, 0.12)))
    else:
        # closed book 1828 sliding in, rumour cloud of flat discs spreading out
        slide = ease((t - st(11) + 0.1)/0.4)
        I.append(it(r, 'box', M(T(0, 0.88, Z + 0.1 + (1 - slide)*1.5), R((0, 1, 0), 0.2), S(1.0, 0.14, 1.3)), (0.6, 0.12, 0.1), spec=0.4))
        I.append(it(r, 'box', M(T(0.02, 0.88, Z + 0.1 + (1 - slide)*1.5), R((0, 1, 0), 0.2), S(0.96, 0.1, 1.24)), PARCH))
        if n == 'book3':
            for j in range(10):
                u = cl((t - T_HELP)*1.2 - j*0.05)
                ang = j/10*2*math.pi
                p = np.array([math.cos(ang)*2.2*u, 1.0 + 1.2*u + 0.2*math.sin(j), Z + math.sin(ang)*1.2*u])
                if u > 0: I.append(it(r, 'cyl', M(T(*p), R((1, 0, 0), 0.3), S(0.18, 0.03, 0.18)), OCEAN, spec=0.5))

def sea_world(r, t, I):
    Z = WZ['sea']
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(200, 0.1, 200)), (0.2, 0.45, 0.72), spec=0.8, shin=90))
    for j, (x, z) in enumerate(((0, 0), (-1.2, -0.8), (1.0, -1.1))):
        bob = 0.04*math.sin(t*3 + j)
        sx = x + (t - a)*0.4
        ship(r, I, (sx, bob, Z + z), sc_=1.2 if j == 0 else 1.0, tilt=0.05*math.sin(t*2.3 + j), yaw=0.0)
    if bn == 'lucky':
        # land rises out of the sea in front of the ships
        u = eob((t - T_AMER + 0.1)/0.45) if n == 'lucky2' else 0.0
        if u > 0:
            I.append(it(r, 'ell', M(T(4.0, -0.6 + 0.9*u, Z - 0.5), S(1.6, 0.9, 3.5)), LAND, spec=0.1))
            for j in range(5):
                I.append(it(r, 'cyl', M(T(3.4 + 0.3*j, 0.2*u, Z - 1.5 + j*0.6), S(0.05, 0.6*u, 0.05)), (0.4, 0.28, 0.15)))
                I.append(it(r, 'sph', M(T(3.4 + 0.3*j, 0.85*u, Z - 1.5 + j*0.6), S(0.28*u)), (0.2, 0.55, 0.25)))

def globes_world(r, t, I):
    Z = WZ['globes']
    k, n, a, b = shot_of(t); bn = base(n)
    for x in range(-40, 41, 8):
        I.append(it(r, 'sph', M(T(x*0.3, 3 + (x % 5), Z - 12), S(0.04)), (1, 1, 1), emis=1.0))
    if bn == 'nope':
        grow = ss(T_SIZE - 0.1, T_SIZE + 0.4, t) if n == 'nope2' else 0.0
        globe(r, I, (-0.75, 1.0, Z), 0.45, spin=t*0.4)
        globe(r, I, (0.65 + 0.3*grow, 1.0, Z), 0.45 + 0.4*grow, spin=t*0.4)
    elif bn == 'smaller':
        sq = 1 - 0.35*ss(T_SMALL - 0.1, T_SMALL + 0.4, t) if n == 'smaller2' else 1.0
        globe(r, I, (0, 1.0, Z), 0.9*sq, spin=1.2)
    else:   # critics: the real, bigger Earth
        gr = 0.6 + 0.4*ease((t - a)/0.5) if n == 'critics' else 1.0
        globe(r, I, (0, 1.0, Z), 0.9*gr*1.15, spin=1.2)

def scene_items(r, t, opts):
    n = shot_of(t)[1]; w = world(n)
    I = []
    dict(disc=disc_world, greek=greek_world, study=study_world, sea=sea_world, globes=globes_world)[w](r, t, I)
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((800, 4))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n); w = world(n)
    out = []
    if w == 'disc' and not (n == 'factfake2' and t > T_FLIPS + 0.4):
        # waterfall pouring off the rim + stars
        for kk in range(260):
            sd = PS[kk]
            ang = sd[0]*2*math.pi
            u = (t*0.8 + sd[1]) % 1.0
            rr = 2.2 + u*0.25
            p = np.array([math.cos(ang)*rr, -u*u*3.0, math.sin(ang)*rr])
            if bn == 'factfake' and n != 'factfake': continue
            out.append([*p, 0.025, 0.55, 0.75, 1.0])
        for kk in range(150):
            sd = PS[300 + kk]
            out.append([(sd[0] - 0.5)*30, (sd[1] - 0.3)*20, -12 - sd[2]*10, 0.03, 1, 1, 1])
    if w == 'globes' or n == 'factfake2':
        Z = WZ['globes'] if w == 'globes' else 0.0
        for kk in range(150):
            sd = PS[300 + kk]
            out.append([(sd[0] - 0.5)*30, (sd[1] - 0.3)*20, Z - 12 - sd[2]*10, 0.03, 1, 1, 1])
    if w == 'greek' and bn == 'measured':
        Z = WZ['greek']
        for j in range(6):
            x = -1.0 + j*0.4
            for kk in range(25):
                y = 4.2 - ((t*3 + kk*0.17) % 4.2)
                out.append([x, y, Z + 1.7, 0.02, 1.0, 0.85, 0.3])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')

def arrows(t):
    k, n, a, b = shot_of(t); bn = base(n)
    Z = WZ['globes']
    if bn == 'smaller':
        sq = 1 - 0.35*ss(T_SMALL - 0.1, T_SMALL + 0.4, t) if n == 'smaller2' else 1.0
        c = np.array([0, 1.0, Z]); rad = 0.9*sq*1.05
        p0 = sph_pt(c, rad, 45, -50); p1 = sph_pt(c, rad, 40, 50)
        return [(p0, p0 + (p1 - p0)*ss(a, a + 0.5, t), (255, 210, 63), 1.0)]
    if bn == 'critics':
        gr = 0.6 + 0.4*ease((t - a)/0.5) if n == 'critics' else 1.0
        c = np.array([0, 1.0, Z]); rad = 0.9*gr*1.15*1.05
        p0 = sph_pt(c, rad, 45, -70); p1 = sph_pt(c, rad, 40, 70)
        return [(p0, p0 + (p1 - p0)*ss(a, a + 0.6, t), (235, 80, 70), 1.0)]
    if bn == 'measured' and n == 'measured2':
        return []
    return []

def anchors(t):
    Z = WZ['greek']
    c = np.array([0, 0.0, Z])
    p1 = sph_pt(c, 1.95, 30, 0); p2 = sph_pt(c, 1.95, 37, 0)
    return dict(ship=np.array([2.1, 0.3, 0.6]), edge=np.array([2.2, 0.0, 0.6]), stick=p2, book=np.array([0.35, 0.9, WZ['study'] + 0.1]),
                small=np.array([-0.75, 1.5, WZ['globes']]), big=np.array([1.0, 1.9, WZ['globes']]), land=np.array([3.6, 0.9, WZ['sea'] - 0.5]),
                ships=np.array([0.2, 1.1, WZ['sea']]))

IMPACTS = sorted([(0.2, 1.0), (T_FLAT, 0.8), (T_FACT, 0.6), (T_FLIPS, 0.9), (T_BALL_W, 0.8), (T_MEAS, 0.6), (T_SAME, 0.6), (T_COL, 0.6),
                  (T_EDGE, 0.8), (T_NOPE, 1.0), (T_SIZE, 0.7), (T_SMALL, 0.8), (T_FAR, 0.8), (T_AMER, 1.0), (T_1828, 0.7), (T_FAKE, 1.0)])
GLITCH = [T_WAIT, T_FAKE1, T_HELP]

C = {
 'hook': [((3.4, 1.0, 2.4), (1.8, 0.0, 0.5), 44), ((3.0, 0.9, 2.1), (1.9, 0.0, 0.5), 40)],
 'hook3': [((-0.5, 2.2, 4.2), (0.8, -0.2, 0), 44), ((-0.3, 2.0, 3.9), (0.9, -0.2, 0), 42)],
 'hook2': [((0.0, 3.2, 5.2), (0, -0.3, 0), 44), ((0.0, 3.6, 5.8), (0, -0.3, 0), 46)],
 'factfake': [((0.0, 2.2, 5.6), (0, -0.2, 0), 46), ((0.3, 2.0, 5.2), (0, -0.2, 0), 44)],
 'factfake3': [((-2.4, 1.2, 4.6), (0, -0.2, 0), 46), ((-2.0, 1.0, 4.4), (0, -0.2, 0), 44)],
 'factfake2': [((0.0, 0.8, 5.4), (0, 0.0, 0), 46), ((0.0, 0.6, 4.8), (0, 0.0, 0), 44)],
 'greeks': [((0.0, 1.4, 46.0), (0, 1.3, 40), 46), ((0.3, 1.4, 45.4), (0, 1.3, 40), 44)],
 'greeks2': [((0.6, 1.5, 43.4), (0, 1.25, 40.4), 42), ((0.4, 1.4, 43.0), (0, 1.25, 40.4), 40)],
 'measured': [((0, 1.0, 46.5), (0, 0.6, 40), 44), ((0.3, 1.2, 46.0), (0, 0.7, 40), 42)],
 'measured2': [((1.4, 1.8, 43.6), (0, 1.0, 41.2), 40), ((1.2, 1.9, 43.3), (0, 1.0, 41.2), 38)],
 'scholars': [((0, 2.0, 84.0), (0, 1.2, 80), 46), ((0.3, 1.9, 83.6), (0, 1.2, 80), 44)],
 'scholars2': [((0.8, 1.9, 82.0), (0, 1.6, 80), 40), ((0.6, 1.9, 81.8), (0, 1.65, 80), 38)],
 'doubt': [((2.6, 1.2, -35.0), (0, 0.6, -40.4), 46), ((2.3, 1.1, -35.4), (0.2, 0.6, -40.4), 44)],
 'doubt2': [((-1.0, 0.8, -37.4), (0.6, 0.6, -40), 42), ((-0.8, 0.8, -37.6), (0.7, 0.6, -40), 40)],
 'wait': [((3.6, 1.6, 2.6), (2.0, 0.1, 0.6), 42), ((3.4, 1.4, 2.4), (2.1, 0.0, 0.6), 40)],
 'wait2': [((3.0, -0.2, 2.2), (2.2, -0.3, 0.6), 42), ((2.9, -0.4, 2.0), (2.2, -0.5, 0.6), 40)],
 'nope': [((0, 1.0, 125.0), (0, 1.0, 120), 44), ((0, 1.0, 124.4), (0, 1.0, 120), 42)],
 'nope2': [((0.2, 1.1, 125.6), (0.2, 1.0, 120), 44), ((0.2, 1.1, 125.0), (0.2, 1.0, 120), 44)],
 'smaller': [((0, 1.0, 124.6), (0, 1.0, 120), 44), ((0.3, 1.1, 124.2), (0, 1.0, 120), 42)],
 'smaller2': [((0, 1.0, 123.8), (0, 1.0, 120), 44), ((0, 1.0, 123.2), (0, 1.0, 120), 42)],
 'critics': [((0, 1.0, 125.0), (0, 1.0, 120), 46), ((0, 1.0, 124.6), (0, 1.0, 120), 46)],
 'critics2': [((0.4, 1.2, 124.4), (0, 1.0, 120), 46), ((0.2, 1.2, 124.0), (0, 1.0, 120), 44)],
 'lucky': [((-1.6, 1.2, -35.4), (0.6, 0.6, -40.4), 46), ((-1.3, 1.1, -35.6), (0.8, 0.6, -40.4), 44)],
 'lucky2': [((-0.8, 1.6, -34.6), (2.4, 0.5, -40.4), 46), ((-0.6, 1.6, -34.8), (2.6, 0.5, -40.4), 46)],
 'book': [((0, 3.0, 84.6), (0, 0.9, 80.1), 44), ((0.2, 2.8, 84.0), (0, 0.9, 80.1), 42)],
 'book2': [((1.4, 2.0, 83.2), (0, 0.9, 80.1), 42), ((1.2, 1.9, 83.0), (0, 0.9, 80.1), 40)],
 'book3': [((0, 2.6, 85.0), (0, 1.3, 80), 46), ((0, 2.8, 85.6), (0, 1.3, 80), 48)],
 'end': [((0.0, 2.8, 5.6), (0, -0.2, 0), 46), ((0.0, 2.6, 5.2), (0, -0.2, 0), 44)],
 'end2': [((0.6, 1.6, 3.6), (1.6, 0.0, 0.5), 44), ((3.4, 1.0, 2.4), (1.8, 0.0, 0.5), 44)],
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
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
