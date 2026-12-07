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

SENT_NAMES = ['hook', 'wrong', 'death', 'french', 'longer', 'convert', 'average', 'why', 'cartoon', 'guards', 'end']
EXTRA = [('hook2', wt(0, 'everyone') - 0.06), ('wrong2', wt(1, 'proof') - 0.06), ('death2', wt(2, 'five') - 0.06),
         ('longer2', wt(4, 'longer') - 0.06), ('convert2', wt(5, 'around') - 0.06), ('average2', wt(6, 'frenchman') - 0.06),
         ('cartoon2', wt(8, 'tiny') - 0.06), ('guards2', wt(9, 'small') - 0.06), ('french2', wt(3, 'french') - 0.06)]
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

T_TINY = wt(0, 'tiny'); T_EVERY = wt(0, 'everyone'); T_WRONG = wt(1, 'wrong'); T_PROOF = wt(1, 'proof'); T_DEATH = wt(2, 'death')
T_FIVE = wt(2, 'five'); T_FRENCH = wt(3, 'french'); T_LONGER = wt(4, 'longer'); T_CONV = wt(5, 'convert'); T_SIX = wt(5, 'six')
T_AVG = wt(6, 'average'); T_FR = wt(6, 'frenchman'); T_WHY = wt(7, 'why'); T_MYTH = wt(7, 'myth'); T_CART = wt(8, 'cartoonists')
T_TINY2 = wt(8, 'tiny'); T_PURP = wt(8, 'purpose'); T_GIANT = wt(9, 'giant'); T_SMALL = wt(9, 'small'); T_DID = wt(10, 'did')
T_BALL = T_SIX

COAT = (0.12, 0.17, 0.38); WHITE = (0.93, 0.92, 0.88); HAT = (0.06, 0.06, 0.07); SKIN = (0.93, 0.78, 0.65); GOLD = (0.88, 0.72, 0.3)
WALL = (0.86, 0.80, 0.68); FLOOR = (0.52, 0.38, 0.25); REDC = (0.82, 0.18, 0.16); BLUEC = (0.2, 0.45, 0.9)
BG = (0.80, 0.76, 0.70)
def BG_FOR(t):
    n = base(shot_of(t)[1])
    if n in ('why',): return (0.15, 0.12, 0.2)
    return BG
def SHADOW_FOR(n, t):
    b = base(n)
    if b in ('french', 'longer'): return ((0, 1, 40), 3)
    if b == 'cartoon': return ((0, 1, -40), 3)
    return ((0, 1.0, 0), 3.5)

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

BODY_H = 1.51           # head top of a person at scale 1
NAP_SC = 1.69/BODY_H    # ~169 cm
def nap_scale(t):
    n = base(shot_of(t)[1])
    if n == 'hook': return NAP_SC*0.42
    if n == 'wrong': return NAP_SC*(0.42 + 0.58*eob((t - T_WRONG + 0.05)/0.45))
    if n == 'end': return NAP_SC*(1 - 0.58*ss(T_DID + 0.3, en(10), t))
    return NAP_SC

def person(r, I, p, t, sc_=1.0, col=COAT, legs=WHITE, hat='bicorne', stomp=0.0, face_dir=0.0):
    hop = stomp*0.06*abs(math.sin(t*14))
    Pm = M(T(p[0], p[1] + hop*sc_, p[2]), R((0, 1, 0), face_dir), S(sc_))
    for sx in (-0.09, 0.09):
        I.append(it(r, 'cyl', M(Pm, T(sx, 0, 0), S(0.07, 0.5, 0.07)), legs))
        I.append(it(r, 'rb', M(Pm, T(sx, 0.03, 0.04), S(0.08, 0.05, 0.13)), (0.08, 0.06, 0.05), spec=0.6))
    I.append(it(r, 'rb', M(Pm, T(0, 0.82, 0), S(0.22, 0.33, 0.16)), col, spec=0.3))
    I.append(it(r, 'box', M(Pm, T(0, 0.82, 0.16), S(0.12, 0.5, 0.02)), WHITE))
    for y in (0.65, 0.78, 0.91, 1.04):
        I.append(it(r, 'sph', M(Pm, T(0.075, y, 0.165), S(0.018)), GOLD, spec=0.9))
    for sx in (-1, 1):
        I.append(it(r, 'box', M(Pm, T(sx*0.22, 1.12, 0), S(0.12, 0.04, 0.14)), GOLD, spec=0.8))
        ang = stomp*0.8*math.sin(t*14 + sx)
        sh = np.array([sx*0.24, 1.08, 0])
        hand = sh + np.array([sx*0.08, -0.42*math.cos(ang), 0.42*math.sin(ang)*0.5 + 0.05])
        I.append(it(r, 'cyl', M(Pm, seg(sh, hand, 0.055)), col))
        I.append(it(r, 'sph', M(Pm, T(*hand), S(0.05)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.16, 0.18, 0.16)), SKIN, spec=0.2))
    for sx in (-0.055, 0.055):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.35, 0.145), S(0.022)), (0.06, 0.06, 0.06)))
    I.append(it(r, 'box', M(Pm, T(0, 1.25, 0.15), S(0.07 - 0.03*stomp, 0.015 + 0.03*stomp, 0.02)), (0.5, 0.2, 0.2)))
    if hat == 'bicorne':
        I.append(it(r, 'sph', M(Pm, T(0, 1.5, 0), S(0.33, 0.13, 0.08)), HAT, spec=0.4))
        I.append(it(r, 'box', M(Pm, T(0, 1.42, 0), S(0.6, 0.05, 0.13)), HAT))
        I.append(it(r, 'sph', M(Pm, T(-0.1, 1.5, 0.07), S(0.05)), (0.85, 0.2, 0.2)))
    elif hat == 'bearskin':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.38, 0), S(0.2, 0.62, 0.2)), (0.05, 0.05, 0.05), spec=0.1))
        I.append(it(r, 'sph', M(Pm, T(0, 2.0, 0), S(0.2, 0.08, 0.2)), (0.05, 0.05, 0.05)))
        I.append(it(r, 'box', M(Pm, T(0.12, 1.8, 0.1), S(0.03, 0.3, 0.03)), (0.85, 0.15, 0.15)))
    elif hat == 'cap':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.42, 0), S(0.17, 0.1, 0.17)), col))

def height_wall(r, I, t, marker=None, mcol=(0.9, 0.2, 0.15)):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(30, 0.1, 30)), FLOOR, spec=0.2))
    I.append(it(r, 'box', M(T(0, 2.5, -0.6), S(24, 5, 0.1)), WALL))
    # big ruler on the wall from 0 to 2.2 m
    X = -0.55
    I.append(it(r, 'box', M(T(X, 1.15, -0.53), S(0.32, 2.3, 0.04)), (0.97, 0.94, 0.8), spec=0.3))
    for k in range(0, 23):
        y = k*0.1; L_ = 0.24 if k % 5 == 0 else 0.12
        I.append(it(r, 'box', M(T(X - 0.16 + L_/2, y, -0.5), S(L_, 0.015, 0.02)), (0.1, 0.1, 0.1)))
    if marker is not None:
        I.append(it(r, 'box', M(T(0.0, marker, -0.48), S(1.6, 0.025, 0.02)), mcol, emis=0.6))
        I.append(it(r, 'box', M(T(X - 0.2, marker, -0.47), R((0, 0, 1), math.pi/4), S(0.08, 0.08, 0.03)), mcol, emis=0.6))

def inch_rulers(r, I, t):
    Z = 40.0
    I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.36, 0.28, 0.2)))
    I.append(it(r, 'box', M(T(0, 2.5, Z - 1.5), S(24, 5, 0.1)), (0.25, 0.22, 0.28)))
    n = shot_of(t)[1]
    grow = ss(st(3) + 0.2, T_FRENCH + 0.6, t) if base(n) == 'french' else 1.0
    gap = ss(T_LONGER - 0.2, T_LONGER + 0.5, t) if base(n) == 'longer' else (1.0 if base(n) != 'french' else 0.0)
    eng, fr = 0.254, 0.271      # inch sizes scaled x10 so they read on screen; 12 of each = one "foot"
    for col_i, (w_, col, x) in enumerate(((fr, BLUEC, -0.4), (eng, REDC, 0.4))):
        for k in range(12):
            if k/12 > grow: break
            y = 0.05 + k*w_ + w_/2
            I.append(it(r, 'box', M(T(x, y, Z), S(0.6, w_*0.94, 0.3)), col if k % 2 == 0 else mix(col, (1, 1, 1), 0.3), spec=0.4))
    if gap > 0:
        y0 = 0.05 + 12*eng; y1 = 0.05 + 12*fr
        I.append(it(r, 'box', M(T(0.4, (y0 + y1)/2, Z + 0.05), S(0.64, (y1 - y0)*gap + 0.001, 0.34)), (1.0, 0.85, 0.2), emis=0.8*gap))
        I.append(it(r, 'box', M(T(0, y1, Z + 0.2), S(1.6*gap + 0.001, 0.02, 0.02)), (1.0, 0.85, 0.2), emis=1.0))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('french', 'longer'): inch_rulers(r, I, t); return I
    if bn == 'cartoon':
        Z = -40.0
        I.append(it(r, 'box', M(T(0, -0.05, Z), S(30, 0.1, 30)), (0.4, 0.33, 0.25)))
        I.append(it(r, 'box', M(T(0, 2.5, Z - 1.0), S(24, 5, 0.1)), (0.55, 0.42, 0.3)))
        I.append(it(r, 'box', M(T(0, 1.4, Z - 0.9), S(2.6, 2.4, 0.04)), (0.97, 0.95, 0.88)))
        I.append(it(r, 'box', M(T(0, 1.4, Z - 0.93), S(2.8, 2.6, 0.03)), (0.45, 0.3, 0.15)))
        # cartoon: giant soldiers around a tiny stomping emperor
        for sx in (-0.75, 0.75):
            person(r, I, (sx, 0.25, Z - 0.8), t, sc_=1.2, col=(0.7, 0.15, 0.15), hat='cap')
        tiny = 0.55 - 0.25*ss(T_TINY2 - 0.1, T_TINY2 + 0.3, t)
        person(r, I, (0, 0.25, Z - 0.75), t, sc_=tiny, stomp=1.0)
        return I
    marker = None
    if bn == 'death': marker = 1.575*ss(T_FIVE - 0.2, T_FIVE + 0.4, t)       # 5 ft 2 read the English way = 157.5 cm
    if bn == 'convert': marker = 1.575 + (1.69 - 1.575)*ss(T_CONV, T_SIX, t)
    if bn == 'hook': marker = None
    height_wall(r, I, t, marker=marker, mcol=(0.2, 0.75, 0.35) if bn == 'convert' else (0.9, 0.2, 0.15))
    if bn == 'average':
        cols = [(0.55, 0.3, 0.2), (0.3, 0.45, 0.3), (0.45, 0.4, 0.55), (0.6, 0.5, 0.3)]
        hs = [1.66, 1.70, 1.64, 1.71]
        for j, x in enumerate((-1.6, -0.9, 0.9, 1.6)):
            pop = eob((t - a - 0.1 - j*0.08)/0.3)
            person(r, I, (x, 0, -0.1), t, sc_=hs[j]/BODY_H*max(0.01, pop), col=cols[j], legs=(0.4, 0.35, 0.3), hat='cap')
    if bn == 'guards':
        for x in (-0.75, 0.75):
            person(r, I, (x, 0, -0.15), t, sc_=1.95/BODY_H, col=(0.12, 0.17, 0.38), hat='bearskin')
    stomp = 1.0 if bn in ('hook',) else 0.0
    person(r, I, (0.15 if bn not in ('average', 'guards') else 0.0, 0, 0.0), t, sc_=nap_scale(t), stomp=stomp)
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((600, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn == 'wrong' and t > T_WRONG - 0.05:
        d = t - T_WRONG
        for kk in range(120):
            sd = PS[kk]
            v = (sd[:3] - 0.5)*np.array([4, 3, 4]) + np.array([0, 2.0, 0])
            p = np.array([0.15, 1.0, 0.0]) + v*d - np.array([0, 2.5*d*d, 0])
            if d < 1.2: out.append([p[0], p[1], p[2], 0.03, *[(1.0, 0.8, 0.2), (0.3, 0.6, 1.0), (1, 1, 1)][kk % 3]])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(head=np.array([0.15, nap_scale(t)*BODY_H + 0.15, 0.0]), ruler=np.array([-0.55, 1.7, -0.5]),
                guard=np.array([0.75, 2.6, -0.15]), frinch=np.array([-0.4, 2.0, 40.15]), einch=np.array([0.4, 1.4, 40.15]),
                gap=np.array([-1.6 + 12*0.262, 0.95, 40.0]), mark=np.array([-0.75, 1.69, -0.47]))

IMPACTS = sorted([(0.2, 1.0), (T_TINY, 0.8), (T_WRONG, 1.0), (T_PROOF, 0.6), (T_FIVE, 0.8), (T_FRENCH, 0.7), (T_LONGER, 0.8),
                  (T_SIX, 1.0), (T_AVG, 0.7), (T_WHY, 0.8), (T_TINY2, 0.8), (T_GIANT, 0.7), (T_SMALL, 0.6)])
GLITCH = [T_WRONG - 0.05, T_MYTH, T_DID]

C = {
 'hook': [((0.4, 0.9, 2.6), (0.0, 0.7, -0.2), 46), ((0.3, 0.8, 2.2), (0.0, 0.6, -0.2), 44)],
 'hook2': [((-0.6, 0.5, 1.4), (0.1, 0.45, 0), 42), ((-0.5, 0.45, 1.2), (0.1, 0.45, 0), 40)],
 'wrong': [((0.2, 1.2, 3.6), (0, 1.1, -0.2), 46), ((0.2, 1.2, 3.8), (0, 1.1, -0.2), 48)],
 'wrong2': [((1.2, 1.5, 2.4), (0, 1.4, -0.2), 44), ((1.0, 1.5, 2.2), (0, 1.4, -0.2), 42)],
 'death': [((0.3, 1.2, 3.4), (-0.3, 1.1, -0.3), 46), ((0.1, 1.3, 3.0), (-0.4, 1.3, -0.3), 44)],
 'death2': [((-0.1, 1.6, 1.8), (-0.5, 1.55, -0.4), 40), ((-0.1, 1.6, 1.6), (-0.5, 1.58, -0.4), 38)],
 'french': [((0, 1.7, 46.2), (0, 1.6, 40), 44), ((0, 1.7, 45.8), (0, 1.6, 40), 42)],
 'french2': [((-1.0, 1.9, 45.4), (0, 1.6, 40), 44), ((-0.7, 1.9, 45.0), (0, 1.6, 40), 42)],
 'longer': [((0.8, 2.0, 45.6), (0, 1.7, 40), 44), ((0.6, 2.1, 45.2), (0, 1.8, 40), 42)],
 'longer2': [((0.4, 3.2, 43.2), (0.3, 3.0, 40), 40), ((0.4, 3.2, 42.9), (0.3, 3.05, 40), 38)],
 'convert': [((0.3, 1.3, 3.4), (-0.2, 1.2, -0.3), 46), ((0.2, 1.4, 3.1), (-0.3, 1.4, -0.3), 44)],
 'convert2': [((0.6, 1.7, 2.0), (-0.3, 1.62, -0.3), 40), ((0.5, 1.7, 1.8), (-0.3, 1.65, -0.3), 38)],
 'average': [((0, 1.4, 5.2), (0, 1.0, 0), 50), ((0, 1.3, 4.8), (0, 1.0, 0), 48)],
 'average2': [((-2.4, 1.6, 3.4), (0, 1.6, -0.1), 44), ((-2.2, 1.6, 3.2), (0, 1.6, -0.1), 42)],
 'why': [((1.4, 1.6, 3.4), (0.3, 1.6, 0), 46), ((1.0, 1.7, 3.0), (0.4, 1.8, 0), 44)],
 'cartoon': [((0, 1.4, -36.6), (0, 1.3, -40.8), 46), ((0, 1.3, -37.2), (0, 1.1, -40.8), 44)],
 'cartoon2': [((0.3, 0.8, -38.8), (0, 0.6, -40.75), 42), ((0.2, 0.75, -39.0), (0, 0.55, -40.75), 40)],
 'guards': [((0, 1.4, 4.4), (0, 1.4, 0), 50), ((0.4, 1.3, 4.0), (0, 1.4, 0), 48)],
 'guards2': [((0.0, 0.5, 2.6), (0, 1.4, 0), 52), ((0.0, 0.45, 2.4), (0, 1.5, 0), 52)],
 'end': [((0.2, 1.2, 3.4), (0, 1.0, -0.2), 46), ((0.4, 0.9, 2.6), (0.0, 0.7, -0.2), 46)],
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
