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

SENT_NAMES = ['hook', 'worst', 'guess', 'fix', 'bones', 'line', 'notclose', 'leak', 'wait', 'nope', 'burns', 'banned', 'end']
EXTRA = [('hook2', wt(0, 'for') - 0.06), ('worst2', wt(1, 'kid') - 0.06), ('guess2', wt(2, 'guesswork') - 0.06),
         ('fix2', wt(3, 'x-ray') - 0.06), ('bones2', wt(4, 'watched') - 0.06), ('leak2', wt(7, 'every') - 0.06),
         ('nope2', wt(9, 'all') - 0.06), ('burns2', wt(10, 'radiation') - 0.06), ('banned2', wt(11, 'banned') - 0.06),
         ('wait2', wt(8, 'kid') - 0.06), ('line2', wt(5, 'try') - 0.06),
         ('hook3', wt(0, 'x-rayed') - 0.06), ('notclose3', wt(6, 'not') - 0.06), ('fix3', wt(3, 'wooden') - 0.06), ('banned3', wt(11, 'most') - 0.06)]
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

T_FUN = wt(0, 'fun'); T_WORST = wt(1, 'worst'); T_GUESS = wt(2, 'guesswork'); T_FIX = wt(3, 'fix'); T_BOX = wt(3, 'wooden')
T_TUBE = wt(3, 'x-ray'); T_BONES = wt(4, 'bones'); T_WIGGLE = wt(4, 'wiggle'); T_KIDS = wt(5, 'kids'); T_NOT = wt(6, 'not')
T_LEAK = wt(7, 'leaked'); T_EVERY = wt(7, 'every'); T_WAIT = wt(8, 'wait'); T_ZAP = wt(8, 'zapped'); T_NOPE = wt(9, 'nope')
T_SELL = wt(9, 'sellers'); T_ALL = wt(9, 'all'); T_SERIOUS = wt(10, 'serious'); T_LATE = wt(11, 'late'); T_BANNED = wt(11, 'banned')
T_WOULD = wt(12, 'would')
T_BALL = T_NOPE                     # breakdown drops into "Nope."

WOOD = (0.50, 0.30, 0.16); DARKW = (0.32, 0.19, 0.10); BRASS = (0.85, 0.66, 0.30); GREEN = (0.45, 1.0, 0.5)
BG = (0.93, 0.86, 0.74)
def BG_FOR(t):
    return (0.02, 0.05, 0.03) if base(shot_of(t)[1]) == 'bones' or shot_of(t)[1] == 'hook3' else BG
def SHADOW_FOR(n, t):
    if base(n) == 'bones' or n == 'hook3': return ((0, 1, 60), 4)
    return ((0, 0.8, 0.5), 3.5)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28))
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

def person(r, p, col, sc_=1.0, lean=0.0, glow=0.0, face=(0.93, 0.78, 0.65)):
    I = []
    Pm = M(T(*p), R((1, 0, 0), lean), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.22, 0.55, 0.16)), col, spec=0.2, emis=glow*0.9))
    fc = tuple(np.array(face)*(1-glow) + np.array([1.0, 0.25, 0.15])*glow)
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), fc, spec=0.2, emis=glow*0.6))
    return I

# ---------- states ----------
def tube_on(t):
    n = base(shot_of(t)[1])
    if n in ('guess',): return 0.0
    if n == 'fix': return ss(T_TUBE, T_TUBE + 0.3, t)
    if n == 'banned': return 1 - ss(T_BANNED, T_BANNED + 0.2, t)
    return 1.0
def ray_amt(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn in ('guess', 'bones') or n == 'hook3': return 0.0
    if bn == 'fix': return 0.5*tube_on(t)
    if bn in ('leak',): return 1.0 + 0.6*ss(T_EVERY, T_EVERY + 0.4, t)
    if bn in ('notclose',): return 1.2
    if bn == 'banned': return 0.6*tube_on(t)
    if bn in ('line', 'worst', 'end', 'wait'): return 0.55
    if n in ('hook', 'hook2'): return 1.3
    return 0.8
def machine_alpha(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if n == 'fix2' or bn in ('leak', 'notclose'): return 0.35
    if n == 'hook': return 0.55
    if n == 'hook2': return 0.5
    return 1.0
def machine_drop(t):
    if shot_of(t)[1] == 'fix3': return 3.0*(1 - eob((t - T_BOX + 0.2)/0.45))
    return 0.0
def seller_glow(t):
    k, n, a, b = shot_of(t); bn = base(n)
    if bn == 'burns': return 0.5 + 0.35*math.sin(t*14)*0.5 + 0.2*ss(T_SERIOUS, T_SERIOUS + 0.3, t)
    if n == 'nope2': return 0.15*ss(a, b, t)
    return 0.0

RNG = np.random.default_rng(7)
SHOE_BOXES = []
for row in range(4):
    for kx in range(-9, 10):
        if RNG.random() < 0.15: continue
        c = [(0.85, 0.3, 0.25), (0.3, 0.5, 0.8), (0.9, 0.75, 0.3), (0.95, 0.95, 0.92), (0.35, 0.6, 0.4)][RNG.integers(5)]
        SHOE_BOXES.append((kx*0.5, 0.4 + row*0.55, c))
QUEUE = [(0.15, 1.15, (0.25, 0.55, 0.85)), (-0.1, 1.75, (0.85, 0.35, 0.3)), (0.12, 2.35, (0.3, 0.7, 0.4)), (-0.05, 2.95, (0.9, 0.7, 0.2))]

def machine(r, t, I):
    al = machine_alpha(t); dy = machine_drop(t); on = tube_on(t)
    kw = dict(alpha=al, order=2, center=(0, 0.6 + dy, 0.3)) if al < 1 else {}
    B = M(T(0, dy, 0))
    I.append(it(r, 'box', M(B, T(0, 0.575, 0), S(0.7, 1.15, 0.6)), WOOD, spec=0.35, shin=30, **kw))
    I.append(it(r, 'box', M(B, T(0, 1.2, -0.02), R((1, 0, 0), -0.25), S(0.62, 0.16, 0.5)), DARKW, spec=0.4, **kw))
    I.append(it(r, 'box', M(B, T(0, 0.04, 0), S(0.76, 0.08, 0.66)), DARKW, spec=0.3))
    # foot slot (glows when on)
    I.append(it(r, 'box', M(B, T(0, 0.22, 0.301), S(0.46, 0.2, 0.02)), (0.05, 0.12*on + 0.02, 0.05), emis=0.8*on))
    # viewing ports: centre for the customer, sides for parent + seller
    for (p0, p1, rr) in (((0, 1.25, 0.12), (0, 1.38, 0.3), 0.075), ((0.3, 1.24, 0.0), (0.45, 1.36, 0.02), 0.06), ((-0.3, 1.24, 0.0), (-0.45, 1.36, 0.02), 0.06)):
        P0 = np.array(p0) + [0, dy, 0]; P1 = np.array(p1) + [0, dy, 0]
        I.append(it(r, 'cyl', seg(P0, P1, rr), BRASS, spec=0.9, shin=80))
        I.append(it(r, 'cyl', seg(P1 - (P1-P0)*0.05, P1 + (P1-P0)*0.02, rr*0.75), (0.1, 0.4*on + 0.05, 0.12), emis=0.9*on))
    # x-ray tube (visible in cutaway)
    gl = on*(0.7 + 0.3*math.sin(t*30))
    I.append(it(r, 'cyl', M(B, T(-0.22, 0.14, 0), R((0, 0, 1), -math.pi/2), S(0.07, 0.44, 0.07)), (0.8, 0.9, 1.0), spec=1.0, alpha=0.6, order=1, center=(0, 0.14 + dy, 0)))
    I.append(it(r, 'sph', M(B, T(0, 0.14, 0), S(0.06)), (0.6, 1.0, 0.6), emis=1.5*gl))
    # step
    I.append(it(r, 'box', M(T(0, 0.07, 0.55), S(0.6, 0.14, 0.4)), DARKW, spec=0.3))

def shop(r, t, I):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 30)), (0.55, 0.38, 0.24), spec=0.15))
    for kx in range(-14, 15):
        I.append(it(r, 'box', M(T(kx*1.0, 0.002, 0), S(0.02, 0.004, 30)), (0.42, 0.28, 0.17)))
    I.append(it(r, 'box', M(T(0, 3, -3.1), S(24, 6, 0.2)), (0.92, 0.86, 0.74), spec=0.05))
    I.append(it(r, 'box', M(T(-6, 3, 0), S(0.2, 6, 24)), (0.88, 0.80, 0.68), spec=0.05))
    I.append(it(r, 'box', M(T(6, 3, 0), S(0.2, 6, 24)), (0.88, 0.80, 0.68), spec=0.05))
    for row in range(4):
        I.append(it(r, 'box', M(T(0, 0.12 + row*0.55, -2.85), S(10, 0.05, 0.45)), DARKW))
    for (x, y, c) in SHOE_BOXES:
        I.append(it(r, 'box', M(T(x, y, -2.85), S(0.44, 0.24, 0.4)), c, spec=0.1))
    # bench
    I.append(it(r, 'box', M(T(-2.4, 0.25, -0.5), S(1.6, 0.08, 0.5)), DARKW))

def feet_screen(r, t, I):
    """the fluoroscope view: glowing green screen with foot bones"""
    Z = 60.0
    I.append(it(r, 'box', M(T(0, 1, Z - 0.3), S(14, 14, 0.2)), (0.01, 0.02, 0.01)))
    I.append(it(r, 'box', M(T(0, 1, Z - 0.15), S(8.0, 9.0, 0.05)), (0.10, 0.45, 0.16), emis=0.7))
    k, n, a, b = shot_of(t)
    wig = 0.0
    if base(n) == 'bones': wig = 0.18*math.sin((t - T_WIGGLE)*16)*ss(T_WIGGLE - 0.3, T_WIGGLE, t)
    if n == 'hook3': wig = 0.15*math.sin(t*14)
    for side in (-1, 1):
        cx = side*0.62
        # shoe outline
        I.append(it(r, 'rb', M(T(cx, 0.95, Z - 0.08), S(0.36, 1.25, 0.03)), (0.3, 0.9, 0.4), alpha=0.35, emis=0.6, order=1, center=(cx, 1, Z)))
        bone = (0.85, 1.0, 0.85)
        I.append(it(r, 'ell', M(T(cx, 0.0, Z), S(0.17, 0.26, 0.05)), bone, emis=0.9))
        I.append(it(r, 'ell', M(T(cx + side*0.02, 0.35, Z), S(0.16, 0.16, 0.05)), bone, emis=0.9))
        for j in range(5):
            fx = (j - 2)*0.075*(-side)
            base_p = np.array([cx + fx*0.6, 0.5, Z]); tip = np.array([cx + fx*1.15, 1.2 - abs(j-0.5)*0.05 - (0.12 if j == 4 else 0), Z])
            I.append(it(r, 'cyl', seg(base_p, tip, 0.035 if j else 0.05), bone, emis=0.9))
            ang = wig*(1 if j % 2 else 0.7)
            d = np.array([math.sin(ang)*(-side)*0.2, math.cos(ang), 0])*(0.22 if j else 0.26)
            I.append(it(r, 'cyl', seg(tip + [0, 0.03, 0], tip + d, 0.03 if j else 0.045), bone, emis=0.9))
            I.append(it(r, 'sph', M(T(*(tip + d)), S(0.035)), bone, emis=0.9))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'bones' or n == 'hook3':
        feet_screen(r, t, I); return I
    shop(r, t, I)
    if bn == 'guess':
        # three shoes of different size, a foot tries each one
        sizes = [0.7, 1.0, 1.35]
        for j, s_ in enumerate(sizes):
            hop = 0.12*max(0, math.sin((t - a)*9 - j*1.3))
            I.append(it(r, 'rb', M(T(-0.6 + j*0.6, 0.06*s_ + hop, 1.0), S(0.11*s_, 0.06*s_, 0.22*s_)), [(0.75, 0.2, 0.2), (0.25, 0.4, 0.8), (0.2, 0.6, 0.35)][j], spec=0.5))
        jj = int(((t - a)*2.2)) % 3
        fx = -0.6 + jj*0.6
        I.append(it(r, 'rb', M(T(fx, 0.18 + 0.05*math.sin(t*20), 1.0), S(0.09, 0.07, 0.2)), (0.93, 0.75, 0.62), spec=0.2))
        I.append(it(r, 'cyl', M(T(fx, 0.2, 0.9), S(0.07, 0.6, 0.07)), (0.93, 0.75, 0.62)))
        return I
    machine(r, t, I)
    # people
    kid_on = bn not in ('fix', 'banned') or (bn == 'fix' and n == 'fix2')
    if bn != 'line' and kid_on:
        bob = 0.03*math.sin(t*9)
        I += person(r, (0, 0.14 + bob, 0.58), (0.25, 0.55, 0.85), sc_=0.82, lean=-0.18)
    if bn == 'line':
        for j, (x, z, c) in enumerate(QUEUE):
            hop = abs(math.sin(t*7 + j))*0.08
            I += person(r, (x, hop, z), c, sc_=0.78)
    if bn in ('hook', 'worst', 'leak', 'nope', 'burns', 'wait', 'notclose', 'end', 'line', 'fix', 'banned') and n != 'hook3':
        I += person(r, (0.78, 0, 0.05), (0.25, 0.27, 0.32), sc_=1.12, lean=-0.1, glow=seller_glow(t))
    if bn in ('hook', 'leak', 'notclose', 'end', 'worst', 'wait') and n != 'hook3':
        I += person(r, (-0.8, 0, 0.1), (0.7, 0.35, 0.55), sc_=1.05, lean=-0.1)
    if bn == 'nope' and n == 'nope2':
        # clock on the wall spinning = all day
        I.append(it(r, 'cyl', M(T(1.6, 2.2, -2.95), R((1, 0, 0), math.pi/2), S(0.35, 0.05, 0.35)), (0.97, 0.97, 0.95), spec=0.3))
        for (L_, w_, sp) in ((0.28, 0.025, 9.0), (0.2, 0.04, 0.8)):
            ang = (t - a)*sp
            I.append(it(r, 'box', M(T(1.6, 2.2, -2.88), R((0, 0, 1), -ang), T(0, L_/2, 0), S(w_, L_, 0.02)), (0.1, 0.1, 0.1)))
    if bn == 'banned':
        u = eob((t - T_BANNED + 0.05)/0.3)
        if t > T_BANNED - 0.05:
            sc2 = 1 + 2.5*(1 - u)
            for sgn in (-1, 1):
                I.append(it(r, 'box', M(T(0, 0.75, 0.75), R((0, 0, 1), sgn*0.785), S(1.7*sc2, 0.2*sc2, 0.12)), (0.9, 0.12, 0.1), emis=0.35, spec=0.5))
    return I

PS = RNG.random((400, 4))
def particles(t):
    amt = ray_amt(t)
    if amt <= 0.01: return np.zeros((0, 7), 'f4')
    out = []
    dy = machine_drop(t)
    c = np.array([0, 0.14 + dy, 0])
    nray = int(70*min(1.6, amt))
    for kk in range(nray):
        sd = PS[kk]
        th = math.acos(1 - 2*sd[0]*0.85); ph = 2*math.pi*sd[1]
        d = np.array([math.sin(th)*math.cos(ph), math.cos(th)*0.8 + 0.2, math.sin(th)*math.sin(ph)])
        d /= np.linalg.norm(d)
        Rmax = 2.2*amt
        for j in range(4):
            dist = ((t*2.6 + sd[2]*Rmax + j*0.12) % Rmax)
            if dist < 0.35: continue
            p = c + d*dist
            fade = 1 - dist/Rmax
            out.append([p[0], p[1], p[2], 0.014*(1 - j*0.15), 0.4 + 0.3*fade, 1.0, 0.45 + 0.2*fade])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    dy = machine_drop(t)
    return dict(tube=np.array([0.0, 0.14 + dy, 0.0]), machine=np.array([-0.3, 0.9 + dy, 0.3]), port=np.array([0.0, 1.36 + dy, 0.28]),
                seller=np.array([0.78, 1.55, 0.05]), kid=np.array([0, 1.25, 0.58]), toes=np.array([0.62, 1.4, 60.0]),
                slot=np.array([0.0, 0.22, 0.32]))

IMPACTS = sorted([(0.2, 1.0), (T_FUN, 0.8), (T_GUESS, 0.6), (T_BOX + 0.25, 1.0), (T_BONES, 0.6), (T_NOT, 0.9), (T_EVERY, 0.7),
                  (T_NOPE, 1.0), (T_SERIOUS, 0.8), (T_BANNED + 0.25, 1.0)])
GLITCH = [T_NOT, T_WAIT, T_SERIOUS - 0.05]

C = {
 'hook': [((1.7, 1.7, 3.0), (0, 0.75, 0.2), 46), ((1.4, 1.5, 2.6), (0, 0.7, 0.2), 44)],
 'hook3': [((0, 1.0, 64.2), (0, 0.8, 60), 42), ((0, 0.9, 63.6), (0, 0.75, 60), 40)],
 'hook2': [((-1.5, 1.3, 2.4), (0, 0.75, 0.1), 46), ((-1.3, 1.2, 2.1), (0, 0.75, 0.1), 44)],
 'worst': [((-1.6, 1.8, 3.2), (0.3, 0.8, 0), 46), ((-0.4, 1.6, 3.2), (0.5, 0.9, 0), 44)],
 'worst2': [((2.8, 1.5, 2.4), (0.6, 0.9, 0), 42), ((2.5, 1.5, 2.1), (0.65, 0.95, 0), 40)],
 'guess': [((0, 0.9, 2.6), (0, 0.15, 1.0), 40), ((0.3, 0.7, 2.2), (0, 0.15, 1.0), 40)],
 'guess2': [((-0.9, 0.5, 2.0), (0, 0.12, 1.0), 42), ((-0.6, 0.4, 1.8), (0, 0.12, 1.0), 40)],
 'fix': [((1.6, 1.4, 2.8), (0, 0.8, 0), 42), ((1.3, 1.3, 2.4), (0, 0.7, 0), 42)],
 'fix3': [((-1.5, 1.6, 2.6), (0, 0.8, 0), 44), ((-1.2, 1.4, 2.3), (0, 0.7, 0), 42)],
 'fix2': [((0.9, 0.5, 1.4), (0, 0.2, 0), 42), ((0.6, 0.45, 1.1), (0, 0.18, 0), 40)],
 'bones': [((0, 1.0, 64.5), (0, 0.6, 60), 40), ((0, 0.9, 63.7), (0, 0.7, 60), 40)],
 'bones2': [((0.5, 1.2, 63.0), (0.6, 1.0, 60), 40), ((0.6, 1.25, 62.6), (0.62, 1.1, 60), 38)],
 'line': [((2.4, 1.6, 4.2), (0, 0.7, 1.2), 42), ((2.0, 1.4, 3.6), (0, 0.7, 1.0), 42)],
 'line2': [((-2.0, 1.0, 3.6), (0.1, 0.7, 1.6), 40), ((-1.6, 0.9, 3.0), (0.1, 0.7, 1.4), 40)],
 'notclose': [((0, 2.6, 3.4), (0, 0.6, 0), 46), ((0, 2.2, 2.8), (0, 0.6, 0), 44)],
 'notclose3': [((-1.8, 0.8, 2.2), (0, 0.5, 0), 42), ((-1.5, 0.9, 1.9), (0, 0.5, 0), 40)],
 'leak': [((2.6, 1.3, 2.4), (0, 0.4, 0), 44), ((2.2, 1.2, 2.0), (0, 0.4, 0), 44)],
 'leak2': [((0, 4.2, 4.0), (0, 0.3, 0), 48), ((0, 3.5, 4.6), (0, 0.4, 0), 50)],
 'wait': [((0.9, 1.9, 2.6), (0, 0.9, 0.4), 44), ((0.7, 1.8, 2.3), (0, 0.9, 0.4), 42)],
 'wait2': [((-1.9, 1.4, 2.6), (0.1, 0.8, 0.3), 44), ((-1.6, 1.4, 2.3), (0.1, 0.8, 0.3), 42)],
 'nope': [((2.9, 1.6, 2.2), (0.6, 0.9, 0), 44), ((2.6, 1.6, 1.9), (0.65, 0.95, 0), 42)],
 'nope2': [((1.8, 1.8, 2.6), (1.1, 1.4, -1.0), 44), ((1.6, 1.8, 2.2), (1.1, 1.5, -1.2), 42)],
 'burns': [((2.6, 1.5, 2.2), (0.7, 0.9, 0.05), 44), ((2.3, 1.5, 1.9), (0.72, 1.0, 0.05), 42)],
 'burns2': [((-0.3, 1.9, 2.8), (0.6, 0.9, 0), 44), ((-0.1, 1.9, 2.5), (0.65, 0.95, 0), 42)],
 'banned': [((1.4, 1.5, 3.0), (0, 0.7, 0), 44), ((1.2, 1.4, 2.7), (0, 0.7, 0), 44)],
 'banned3': [((-1.6, 1.0, 2.6), (0, 0.7, 0.3), 42), ((-1.3, 1.0, 2.3), (0, 0.7, 0.3), 42)],
 'banned2': [((0, 1.2, 3.4), (0, 0.75, 0.5), 44), ((0, 1.1, 3.0), (0, 0.75, 0.5), 42)],
 'end': [((1.2, 1.4, 2.3), (0, 0.7, 0.2), 44), ((1.7, 1.7, 3.0), (0, 0.75, 0.2), 46)],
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
