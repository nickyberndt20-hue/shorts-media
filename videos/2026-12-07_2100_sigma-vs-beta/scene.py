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

# one shot per sentence + mid-sentence cuts (2c: new framing every ~1.2 s)
SENT_NAMES = ['b1', 's1', 'uv', 'b2', 's2', 'astro', 'b3', 's3', 'tl', 'moon', 'load', 'end']
EXTRA = [('b1b', wt(0, 'always') - 0.06), ('s1b', wt(1, 'painted') - 0.06), ('uv2', wt(2, 'paint') - 0.06),
         ('b2b', wt(3, 'great') - 0.06), ('s2b', wt(4, 'too') - 0.06), ('astro2', wt(5, "couldn't") - 0.06),
         ('b3b', wt(6, 'pyramids') - 0.06), ('s3b', wt(7, 'already') - 0.06), ('tl2', wt(8, 'when') - 0.06),
         ('moon2', wt(9, 'moon') - 0.06), ('end2', wt(11, 'be') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n):
    if len(n) > 2 and n[-1] == 'b': return n[:-1]
    if len(n) > 2 and n[-1] == '2': return n[:-1]
    return n
SIGMA_SHOTS = ('s1', 's2', 's3', 'end')   # black & white "sigma edit" grade (red kept)

T_PAINT = wt(1, 'painted'); T_BRIGHT = wt(1, 'bright'); T_TRACE = wt(2, 'traces'); T_WALL = wt(3, 'wall'); T_SPACE = wt(3, 'space')
T_THIN = wt(4, 'thin'); T_ASTRO = wt(5, 'astronaut'); T_CANT = wt(5, "couldn't"); T_CLEO = wt(6, 'cleopatra'); T_BUILT = wt(6, 'built')
T_ANC = wt(7, 'ancient'); T_TWO = wt(8, 'two'); T_BORN = wt(8, 'born'); T_CLOSER = wt(9, 'closer'); T_MOON = wt(9, 'moon')
T_LOAD = wt(10, 'loading'); T_WHICH = wt(11, 'which'); T_HONEST = wt(11, 'honest')
T_BALL = T_MOON   # music drop = the mind-blow reveal

MARBLE = (0.93, 0.92, 0.88); SKIN = (0.93, 0.78, 0.65)
SUIT = (0.07, 0.07, 0.08); SHIRT = (0.95, 0.95, 0.95); TIE = (0.85, 0.06, 0.06)
HOOD = (0.55, 0.72, 0.9); SAND = (0.82, 0.68, 0.45)
BG_DARK = (0.07, 0.07, 0.09); BG_UV = (0.10, 0.03, 0.20); BG_SPACE = (0.01, 0.01, 0.03); BG_SKY = (0.55, 0.65, 0.78); BG_DESERT = (0.85, 0.62, 0.38)
def ZR(n):
    b = base(n)
    if b in ('b2', 's2', 'astro'): return 40.0
    if b in ('b3', 's3'): return 80.0
    return 0.0
def BG_FOR(t):
    n = shot_of(t)[1]; b = base(n)
    if b == 'uv': return BG_UV
    if b == 'astro' or n == 'b2b': return BG_SPACE
    if n == 's2b': return BG_SKY
    if b == 'b3' or n == 's3b': return BG_DESERT
    return BG_DARK
def SHADOW_FOR(n, t):
    b = base(n)
    if n == 's2b': return ((30, 0, 40), 6)
    if b in ('tl', 'moon'): return ((-30, 3, 80), 5)
    if b == 'astro' or n == 'b2b': return ((0, 1.9, 38.8), 2)
    return ((0, 0.8, ZR(n)), 3.5)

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
def wp(Pm, v): return (Pm @ np.array([*v, 1.0]))[:3]

# ---------------- the two guys (generic, faceless-simple figures) ----------------
def guy(r, I, p, t, kind, yaw=0.0, point=None, sc_=1.0, spin_head=0.0):
    slouch = 0.12 if kind == 'beta' else -0.03
    Pm = M(T(*p), R((0, 1, 0), yaw), S(sc_), R((1, 0, 0), slouch))
    breathe = 0.01*math.sin(t*3)
    if kind == 'sigma':
        I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.27, 0.55 + breathe, 0.17)), SUIT, spec=0.5, shin=60))
        I.append(it(r, 'box', M(Pm, T(0, 0.92, 0.155), R((0, 0, 1), 0.0), S(0.12, 0.26, 0.02)), SHIRT))
        I.append(it(r, 'box', M(Pm, T(0, 0.86, 0.17), S(0.045, 0.24, 0.02)), TIE, spec=0.4))
        for sx in (-1, 1):   # lapels
            I.append(it(r, 'box', M(Pm, T(sx*0.08, 0.92, 0.165), R((0, 0, 1), sx*0.35), S(0.05, 0.28, 0.02)), (0.12, 0.12, 0.13), spec=0.5))
    else:
        I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.25, 0.53 + breathe, 0.18)), HOOD, spec=0.15))
        I.append(it(r, 'rb', M(Pm, T(0, 1.08, -0.1), S(0.2, 0.09, 0.1)), mix(HOOD, (0, 0, 0), 0.15)))  # hood
        I.append(it(r, 'box', M(Pm, T(0, 0.62, 0.17), S(0.22, 0.1, 0.02)), mix(HOOD, (0, 0, 0), 0.2)))   # pocket
    H = M(Pm, T(0, 1.32, 0), R((0, 1, 0), spin_head))
    I.append(it(r, 'sph', M(H, S(0.19)), SKIN, spec=0.2))
    if kind == 'sigma':
        I.append(it(r, 'sph', M(H, T(0, 0.1, -0.03), S(0.19, 0.1, 0.18)), (0.08, 0.06, 0.05), spec=0.9, shin=90))  # slick hair
        for sx in (-0.075, 0.075):
            I.append(it(r, 'box', M(H, T(sx, 0.03, 0.165), S(0.11, 0.05, 0.03)), (0.02, 0.02, 0.02), spec=1.0, shin=120))
        I.append(it(r, 'box', M(H, T(0, 0.04, 0.17), S(0.06, 0.015, 0.02)), (0.02, 0.02, 0.02)))
        I.append(it(r, 'box', M(H, T(0.01, -0.09, 0.175), R((0, 0, 1), 0.08), S(0.07, 0.012, 0.02)), (0.45, 0.2, 0.2)))  # smirk
    else:
        for k in range(6):   # messy hair
            a = k/6*2*math.pi
            I.append(it(r, 'sph', M(H, T(0.1*math.cos(a), 0.15, -0.02 + 0.08*math.sin(a)), S(0.08)), (0.55, 0.38, 0.2)))
        for sx in (-0.07, 0.07):
            I.append(it(r, 'sph', M(H, T(sx, 0.03, 0.16), S(0.05)), (1, 1, 1)))
            I.append(it(r, 'sph', M(H, T(sx + 0.01*math.sin(t*5), 0.03, 0.2), S(0.022)), (0.05, 0.05, 0.05)))
        I.append(it(r, 'sph', M(H, T(0, -0.09, 0.17), S(0.04, 0.035, 0.02)), (0.35, 0.1, 0.1)))  # open mouth
    col = SUIT if kind == 'sigma' else HOOD
    shL = wp(Pm, (-0.25, 1.02, 0)); shR = wp(Pm, (0.25, 1.02, 0))
    if kind == 'sigma':   # arms crossed
        hL = wp(Pm, (0.14, 0.82, 0.2)); hR = wp(Pm, (-0.14, 0.86, 0.22))
    else:
        hL = wp(Pm, (-0.3, 0.45, 0.05))
        hR = point if point is not None else wp(Pm, (0.3, 0.45, 0.05))
    for s0, h in ((shL, hL), (shR, hR)):
        I.append(it(r, 'cyl', seg(s0, h, 0.05*sc_), col, spec=0.3))
        I.append(it(r, 'sph', M(T(*h), S(0.06*sc_)), SKIN))

def floor(r, I, Zr, col=(0.16, 0.16, 0.18)):
    I.append(it(r, 'box', M(T(0, -0.05, Zr), S(30, 0.1, 30)), col, spec=0.2))
    I.append(it(r, 'box', M(T(0, 3, Zr - 4), S(30, 6, 0.2)), mix(col, (0, 0, 0), 0.3)))

# ---------------- round 1: statue ----------------
STAT = np.array([0, 0, -0.6])
def statue(r, I, t, paint=0.0, uv=False):
    P = STAT
    def col(cp, y):
        if uv: return (0.55, 0.5, 0.82)
        u = ss(y*0.5 - 0.1, y*0.5 + 0.25, paint*1.3)
        return mix(MARBLE, cp, u)
    em = 0.25 if uv else 0.0
    I.append(it(r, 'box', M(T(*(P + [0, 0.25, 0])), S(0.75, 0.5, 0.75)), (0.8, 0.79, 0.76) if not uv else (0.4, 0.35, 0.6), spec=0.3))
    I.append(it(r, 'rb', M(T(*(P + [0, 1.0, 0])), S(0.24, 0.5, 0.17)), col((0.78, 0.12, 0.1), 0.9), spec=0.35, emis=em))
    I.append(it(r, 'box', M(T(*(P + [0, 0.55, 0.01])), S(0.46, 0.08, 0.34)), col((0.12, 0.28, 0.75), 0.5), spec=0.35, emis=em))   # hem border
    I.append(it(r, 'box', M(T(*(P + [0, 1.12, 0.12])), R((0, 0, 1), 0.5), S(0.06, 0.7, 0.05)), col((0.95, 0.75, 0.15), 1.1), spec=0.6, emis=em))  # sash
    I.append(it(r, 'sph', M(T(*(P + [0, 1.66, 0])), S(0.16)), col((0.86, 0.66, 0.5), 1.6), spec=0.3, emis=em))
    I.append(it(r, 'sph', M(T(*(P + [0, 1.75, -0.03])), S(0.16, 0.09, 0.15)), col((0.3, 0.18, 0.08), 1.7), spec=0.3, emis=em))
    for sx in (-0.055, 0.055):
        I.append(it(r, 'sph', M(T(*(P + [sx, 1.68, 0.14])), S(0.025)), col((0.1, 0.25, 0.6), 1.7), emis=em))
    sh = P + np.array([0.24, 1.38, 0]); hd = P + np.array([0.45, 1.85, 0.05])
    I.append(it(r, 'cyl', seg(sh, hd, 0.05), col((0.86, 0.66, 0.5), 1.6), emis=em))
    I.append(it(r, 'cyl', seg(P + [-0.24, 1.38, 0], P + [-0.3, 0.95, 0.08], 0.05), col((0.86, 0.66, 0.5), 1.2), emis=em))

# ---------------- round 2: globe + wall ----------------
GL = np.array([0, 1.9, 38.8]); GR = 0.85
CONT = [(0.3, 0.5), (-0.4, 0.2), (1.2, 0.8), (2.2, -0.2), (3.0, 0.6), (4.2, -0.5), (5.0, 0.3), (0.9, -0.6)]
def globe(r, I, t, beta_wall=0.0, capsule=False):
    spin = t*0.35
    I.append(it(r, 'sph', M(T(*GL), S(GR)), (0.15, 0.4, 0.8), spec=0.6, shin=50))
    for (lo, la) in CONT:
        a = lo + spin
        p = GL + np.array([math.cos(la)*math.sin(a), math.sin(la), math.cos(la)*math.cos(a)])*GR*0.93
        I.append(it(r, 'sph', M(T(*p), S(0.28*GR, 0.22*GR, 0.28*GR)), (0.25, 0.6, 0.3), spec=0.2))
    if beta_wall > 0:   # beta's imagination: a giant glowing wall across the planet
        for k in range(22):
            a = -0.7 + k*0.065; la = 0.35 + 0.08*math.sin(k*0.9)
            if math.cos(a - 0) < -0.2: pass
            p = GL + np.array([math.cos(la)*math.sin(a), math.sin(la), math.cos(la)*math.cos(a)])*GR*1.02
            I.append(it(r, 'sph', M(T(*p), S(0.07*beta_wall)), (1.0, 0.2, 0.15), emis=1.5))
    if capsule:
        p = capsule_pos(t)
        I.append(it(r, 'sph', M(T(*p), S(0.11, 0.11, 0.11)), (0.88, 0.88, 0.9), spec=0.9))
        I.append(it(r, 'cyl', M(T(*p), R((0, 0, 1), math.pi/2), S(0.07, 0.25, 0.07), T(0, -0.5, 0)), (0.75, 0.75, 0.8), spec=0.9))
        for sx in (-1, 1):
            I.append(it(r, 'box', M(T(*(p + [0, 0, sx*0.25])), S(0.12, 0.01, 0.3)), (0.15, 0.25, 0.6), spec=1.0))
def capsule_pos(t):
    a = (t - 12.0)*0.25
    return GL + np.array([0.35 + 0.5*a, 0.95 - 0.1*a, 0.75])

WX = 30.0
def wall_land(r, I, t):
    Z = 40.0
    I.append(it(r, 'box', M(T(WX, -0.05, Z), S(40, 0.1, 40)), (0.42, 0.5, 0.3)))
    rng = np.random.default_rng(5)
    for k in range(14):
        x = WX + (rng.random() - 0.5)*16; z = Z + (rng.random() - 0.5)*16
        if abs(z - Z - 0.6*math.sin((x - WX)*0.6)) < 2.2: continue
        h = 0.6 + rng.random()*1.4
        I.append(it(r, 'sph', M(T(x, 0, z), S(1.2 + rng.random(), h, 1.2 + rng.random())), (0.38, 0.46, 0.28)))
    xs = np.arange(-8, 8, 0.25)
    for k in range(len(xs) - 1):
        p0 = np.array([WX + xs[k], 0.07, Z + 0.6*math.sin(xs[k]*0.6)]); p1 = np.array([WX + xs[k+1], 0.07, Z + 0.6*math.sin(xs[k+1]*0.6)])
        d = p1 - p0; ang = math.atan2(-d[2], d[0]); c = (p0 + p1)/2
        I.append(it(r, 'box', M(T(*c), R((0, 1, 0), ang), S(np.linalg.norm(d) + 0.02, 0.14, 0.09)), (0.85, 0.8, 0.7)))
        if k % 6 == 0:
            I.append(it(r, 'box', M(T(*(c + [0, 0.06, 0])), S(0.16, 0.26, 0.16)), (0.66, 0.62, 0.54)))
    I.append(it(r, 'box', M(T(WX + 0.3, 0.01, Z + 1.6), S(16, 0.02, 0.08)), (0.3, 0.3, 0.32)))   # a road for comparison

# ---------------- round 3: pyramid, Cleopatra, timeline ----------------
PY = np.array([0, 0, 78.4])
def pyramid(r, I, P, size=2.4, layers=10, built=1.0, old=False):
    nl = max(1, int(round(layers*built)))
    hstep = size*0.42/layers
    for k in range(nl):
        s_ = size*(1 - k/layers)
        c = mix(SAND, (0.95, 0.88, 0.7), 0.0 if old else 0.6)
        if old: c = mix(c, (0.6, 0.5, 0.35), 0.25*((k*7) % 3)/2)
        I.append(it(r, 'box', M(T(*(P + [0, hstep*(k + 0.5), 0])), S(s_, hstep, s_)), c, spec=0.1))
    return hstep*nl
def cleo(r, I, p, t, sc_=1.0):
    Pm = M(T(*p), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.22, 0.56, 0.16)), (0.96, 0.95, 0.9), spec=0.2))
    I.append(it(r, 'cyl', M(Pm, T(0, 1.0, 0), S(0.2, 0.06, 0.15)), (0.95, 0.75, 0.15), spec=0.9))   # collar
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.18)), (0.82, 0.62, 0.45)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.3, -0.07), S(0.2, 0.2, 0.15)), (0.05, 0.05, 0.06), spec=0.6))   # black bob
    I.append(it(r, 'sph', M(Pm, T(0, 1.44, 0.0), S(0.19, 0.08, 0.18)), (0.05, 0.05, 0.06), spec=0.6))
    I.append(it(r, 'cyl', M(Pm, T(0, 1.46, -0.02), S(0.2, 0.03, 0.19)), (0.95, 0.75, 0.15), spec=1.0, emis=0.2))   # gold band
    for sx in (-0.06, 0.06):
        I.append(it(r, 'sph', M(Pm, T(sx, 1.36, 0.17), S(0.022)), (0.05, 0.05, 0.05)))

TLX = -30.0; TLZ = 80.0; YEAR0 = -2560; YEAR1 = 1969; TLH = 6.0
def ty(year): return TLH*(year - YEAR0)/(YEAR1 - YEAR0)
def timeline(r, I, t):
    I.append(it(r, 'box', M(T(TLX, -0.05, TLZ), S(30, 0.1, 30)), (0.13, 0.12, 0.12)))
    I.append(it(r, 'box', M(T(TLX, 4, TLZ - 3), S(30, 9, 0.2)), (0.08, 0.08, 0.09)))
    up = ss(st(8) - 0.1, st(8) + 0.5, t)
    I.append(it(r, 'cyl', M(T(TLX, 0, TLZ), S(0.06, TLH*up + 0.01, 0.06)), (0.9, 0.9, 0.9), spec=0.6))
    pyramid(r, I, np.array([TLX - 0.9, 0, TLZ]), size=1.2, layers=6, old=True)
    # Cleopatra rides up the timeline to her own time
    cy = ty(-30)*ss(T_TWO - 0.2, T_BORN + 0.2, t)
    I.append(it(r, 'box', M(T(TLX + 0.55, cy - 0.03, TLZ), S(0.8, 0.06, 0.6)), (0.95, 0.75, 0.15), spec=0.8))
    cleo(r, I, (TLX + 0.55, cy, TLZ), t, sc_=0.55)
    # moon + tiny rocket at the top
    mu = ss(st(9) - 0.2, st(9) + 0.3, t)
    if mu > 0:
        Mp = np.array([TLX + 0.7, TLH + 0.1, TLZ])
        I.append(it(r, 'sph', M(T(*Mp), S(0.45*mu)), (0.75, 0.75, 0.78), spec=0.2))
        for (dx, dy, rr) in ((0.15, 0.12, 0.1), (-0.18, -0.05, 0.13), (0.05, -0.22, 0.08)):
            I.append(it(r, 'sph', M(T(*(Mp + np.array([dx, dy, 0.38])*mu)), S(rr*mu, rr*mu, 0.05*mu)), (0.55, 0.55, 0.58)))
        I.append(it(r, 'cyl', M(T(TLX - 0.4, TLH - 0.35, TLZ), S(0.07*mu, 0.4*mu, 0.07*mu)), (0.95, 0.95, 0.95), spec=0.8))
        I.append(it(r, 'sph', M(T(TLX - 0.4, TLH + 0.06, TLZ), S(0.07*mu, 0.12*mu, 0.07*mu)), (0.85, 0.1, 0.1)))
    # distance bars: pyramid->Cleopatra (long, red) vs Cleopatra->Moon (short, green)
    bu = ss(T_CLOSER - 0.1, T_CLOSER + 0.4, t)
    if bu > 0:
        y0, y1, y2 = 0.0, ty(-30), TLH
        I.append(it(r, 'box', M(T(TLX - 0.28, (y0 + y1)/2*bu + 0.0, TLZ + 0.1), S(0.14, (y1 - y0)*bu, 0.14)), (0.95, 0.15, 0.12), emis=0.5))
        I.append(it(r, 'box', M(T(TLX - 0.28, y1 + (y2 - y1)/2*bu, TLZ + 0.1), S(0.14, (y2 - y1)*bu, 0.14)), (0.2, 0.9, 0.35), emis=0.5))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'b1' or n in ('s1', 'end2') or bn == 'end':
        floor(r, I, 0.0); statue(r, I, t, paint=0.0)
        guy(r, I, (-1.15, 0, 0.3), t, 'beta', yaw=0.35, point=np.array([-0.62, 1.3, 0.1]))
        guy(r, I, (1.15, 0, 0.3), t, 'sigma', yaw=-0.15)
        return I
    if n == 's1b':
        floor(r, I, 0.0); statue(r, I, t, paint=ss(T_PAINT - 0.1, T_BRIGHT + 0.5, t))
        guy(r, I, (1.15, 0, 0.3), t, 'sigma', yaw=-0.15)
        return I
    if bn == 'uv':
        floor(r, I, 0.0, col=(0.08, 0.04, 0.12)); statue(r, I, t, uv=True)
        return I
    if n == 'b2':
        floor(r, I, 40.0); globe(r, I, t)
        guy(r, I, (-1.15, 0, 40.3), t, 'beta', yaw=0.35, point=np.array([-0.6, 1.55, 40.1]))
        guy(r, I, (1.15, 0, 40.3), t, 'sigma', yaw=-0.15)
        return I
    if n == 'b2b':
        globe(r, I, t, beta_wall=eob((t - T_WALL + 0.1)/0.4)); return I
    if n == 's2':
        floor(r, I, 40.0); globe(r, I, t)
        guy(r, I, (-1.15, 0, 40.3), t, 'beta', yaw=0.35)
        guy(r, I, (1.15, 0, 40.3), t, 'sigma', yaw=-0.15)
        return I
    if n == 's2b':
        wall_land(r, I, t); return I
    if bn == 'astro':
        globe(r, I, t, capsule=True)
        if n == 'astro2' and t > T_CANT - 0.05:
            u = eob((t - T_CANT + 0.05)/0.3); sc2 = 1 + 1.5*(1 - u)
            for sgn in (-1, 1):
                I.append(it(r, 'box', M(T(*(GL + [0, 0, GR + 0.3])), R((0, 0, 1), sgn*0.785), S(1.1*sc2, 0.12*sc2, 0.06)), (0.9, 0.12, 0.1), emis=0.4))
        return I
    if bn == 'b3':
        floor(r, I, 80.0, col=(0.78, 0.6, 0.38))
        built = 0.5 + 0.2*math.sin(t*2) if n == 'b3b' else 0.6
        h = pyramid(r, I, PY, built=0.6)
        if n == 'b3b':   # a block being hauled up
            u = ((t - SHOT_T[k])*0.9) % 1.0
            I.append(it(r, 'box', M(T(-0.9 + 0.6*u, h*u + 0.1, 78.9 + 0.4), S(0.25, 0.2, 0.25)), mix(SAND, (1, 1, 1), 0.5)))
        cleo(r, I, (0.55, 0, 79.6), t)
        guy(r, I, (-1.15, 0, 80.3), t, 'beta', yaw=0.35, point=np.array([-0.6, 1.3, 80.1]))
        return I
    if n == 's3':
        floor(r, I, 80.0, col=(0.62, 0.5, 0.34)); pyramid(r, I, PY, old=True)
        guy(r, I, (1.15, 0, 80.3), t, 'sigma', yaw=-0.15)
        guy(r, I, (-1.15, 0, 80.3), t, 'beta', yaw=0.35)
        return I
    if n == 's3b':
        floor(r, I, 80.0, col=(0.78, 0.6, 0.38)); pyramid(r, I, PY, old=True)
        return I
    if bn in ('tl', 'moon'):
        timeline(r, I, t); return I
    if bn == 'load':
        floor(r, I, 0.0)
        guy(r, I, (-1.15, 0, 0.3), t, 'beta', yaw=0.35, spin_head=0.25*math.sin(t*9))
        C0 = np.array([-1.08, 1.95, 0.35])
        for j in range(10):
            a = -t*7 + j*2*math.pi/10
            br = 0.25 + 0.75*j/9
            I.append(it(r, 'sph', M(T(*(C0 + [0.22*math.cos(a), 0.22*math.sin(a), 0])), S(0.035 + 0.02*j/9)), (br, br, br), emis=0.6*br))
        return I
    return I

RNG = np.random.default_rng(7)
PS = RNG.random((1500, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn == 'uv':   # glowing paint traces under UV light
        for kk in range(90):
            sd = PS[kk]
            y = 0.6 + sd[0]*1.2; ang = (sd[1] - 0.5)*2.2
            rr = 0.25 if y < 1.5 else 0.17
            p = STAT + np.array([rr*math.sin(ang), y, rr*math.cos(ang)*0.75 + 0.02])
            on = ss(T_TRACE - 0.6 + sd[2]*0.5, T_TRACE + sd[2]*0.5, t) if n == 'uv2' else 0.35*ss(st(2), st(2) + 0.6 + sd[2], t)
            if on <= 0.01: continue
            c = [(0.3, 1.0, 0.9), (1.0, 0.9, 0.3), (1.0, 0.4, 0.8)][kk % 3]
            out.append([p[0], p[1], p[2], 0.006 + 0.004*on, *(np.array(c)*(0.5 + on))])
    elif bn == 'astro' or n == 'b2b':
        for kk in range(300):
            sd = PS[400 + kk]
            th = sd[0]*2*math.pi; ph = (sd[1] - 0.5)*math.pi
            p = GL + 30*np.array([math.cos(ph)*math.sin(th), math.sin(ph), -abs(math.cos(ph)*math.cos(th))])
            out.append([p[0], p[1], p[2], 0.05 + 0.05*sd[2], 0.9, 0.9, 1.0])
    elif bn == 'b3' or n == 's3b':
        for kk in range(120):
            sd = PS[800 + kk]
            u = (t*0.3 + sd[0]) % 1.0
            p = np.array([-3 + 6*u, 0.05 + sd[1]*0.8, 77 + sd[2]*4])
            out.append([p[0], p[1], p[2], 0.015, 0.9, 0.75, 0.5])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    return dict(beta=np.array([-1.15, 1.6, 0.3]), sigma=np.array([1.15, 1.6, 0.3]), statue=STAT + [0, 1.7, 0],
                capsule=capsule_pos(t), wall=np.array([WX + 1.0, 0.12, 40 + 0.6*math.sin(0.6)]), road=np.array([WX + 1.4, 0.02, 41.6]),
                cleo=np.array([TLX + 0.55, ty(-30)*ss(T_TWO - 0.2, T_BORN + 0.2, t) + 0.8, TLZ]),
                pyr=np.array([TLX - 0.9, 0.55, TLZ]), moon=np.array([TLX + 0.7, TLH + 0.1, TLZ]),
                redbar=np.array([TLX - 0.28, ty(-30)/2, TLZ + 0.15]), greenbar=np.array([TLX - 0.28, (ty(-30) + TLH)/2, TLZ + 0.15]),
                cleo3=np.array([0.55, 1.5, 79.6]))

IMPACTS = sorted([(0.15, 1.0), (st(1), 0.9), (T_PAINT, 0.8), (T_TRACE, 0.6), (st(3), 0.5), (T_WALL, 0.7), (st(4), 0.9), (T_THIN, 0.8),
                  (T_CANT, 0.9), (st(6), 0.5), (st(7), 0.9), (T_ANC, 0.7), (T_TWO, 0.6), (T_BORN, 0.6), (T_MOON + 0.0, 1.0),
                  (T_LOAD, 0.6), (st(11), 0.9)])
GLITCH = [st(1) - 0.02, st(4) - 0.02, st(7) - 0.02, st(11) - 0.02, T_LOAD]

# camera: (eye, target, fov) start -> end per shot
C = {
 'b1': [((-0.7, 1.5, 2.6), (-0.55, 1.2, -0.1), 50), ((-0.75, 1.45, 2.1), (-0.5, 1.25, -0.1), 44)],
 'b1b': [((0.3, 1.5, 1.4), (0, 1.35, -0.6), 44), ((0.2, 1.55, 1.1), (0, 1.45, -0.6), 40)],
 's1': [((0.95, 0.8, 2.2), (1.15, 1.2, 0.3), 38), ((1.0, 0.85, 1.9), (1.15, 1.25, 0.3), 33)],
 's1b': [((0.8, 1.6, 2.8), (0.35, 1.05, -0.4), 48), ((0.4, 1.55, 2.2), (0.1, 1.15, -0.6), 44)],
 'uv': [((0.9, 1.4, 1.6), (0, 1.15, -0.6), 44), ((0.6, 1.3, 1.3), (0, 1.2, -0.6), 40)],
 'uv2': [((-0.4, 1.25, 0.6), (0, 1.0, -0.6), 40), ((-0.3, 1.3, 0.45), (0, 1.1, -0.6), 36)],
 'b2': [((-0.6, 1.6, 43.0), (-0.4, 1.4, 39.6), 52), ((-0.7, 1.55, 42.6), (-0.4, 1.45, 39.6), 48)],
 'b2b': [((0.4, 2.2, 41.6), (0, 1.95, 38.8), 44), ((0.3, 2.1, 41.0), (0, 1.95, 38.8), 40)],
 's2': [((0.95, 0.8, 42.2), (1.15, 1.2, 40.3), 38), ((1.0, 0.85, 41.9), (1.15, 1.25, 40.3), 33)],
 's2b': [((WX + 0.2, 7.5, 44.5), (WX + 0.4, 0, 40.4), 46), ((WX + 0.6, 3.2, 42.4), (WX + 0.8, 0, 40.5), 40)],
 'astro': [((1.4, 2.6, 41.8), (0.3, 2.0, 38.8), 46), ((1.0, 2.4, 41.2), (0.2, 2.0, 38.8), 42)],
 'astro2': [((0, 2.0, 42.2), (0, 1.9, 38.8), 40), ((0, 1.95, 41.8), (0, 1.9, 38.8), 38)],
 'b3': [((-0.6, 1.6, 83.4), (-0.2, 1.0, 79.0), 54), ((-0.7, 1.5, 82.9), (-0.2, 1.0, 79.0), 50)],
 'b3b': [((1.4, 1.5, 83.0), (0.1, 0.95, 79.0), 48), ((1.2, 1.45, 82.6), (0.2, 1.0, 79.1), 44)],
 's3': [((0.95, 0.8, 82.2), (1.15, 1.2, 80.3), 38), ((1.0, 0.85, 81.9), (1.15, 1.25, 80.3), 33)],
 's3b': [((2.6, 0.4, 82.6), (0, 0.8, 78.4), 50), ((2.0, 0.5, 82.0), (0, 0.9, 78.4), 46)],
 'tl': [((TLX + 1.2, 1.2, TLZ + 5.5), (TLX, 1.4, TLZ), 46), ((TLX + 1.0, 2.6, TLZ + 6.0), (TLX, 2.4, TLZ), 46)],
 'tl2': [((TLX + 0.9, 3.4, TLZ + 4.2), (TLX + 0.3, 3.0, TLZ), 46), ((TLX + 0.7, 3.5, TLZ + 3.8), (TLX + 0.4, 3.2, TLZ), 44)],
 'moon': [((TLX + 1.0, 3.2, TLZ + 8.6), (TLX, 3.1, TLZ), 46), ((TLX + 0.8, 3.2, TLZ + 8.2), (TLX, 3.1, TLZ), 46)],
 'moon2': [((TLX + 0.4, 3.2, TLZ + 8.4), (TLX, 3.1, TLZ), 48), ((TLX + 0.3, 3.2, TLZ + 8.8), (TLX, 3.1, TLZ), 48)],
 'load': [((-1.1, 1.7, 2.4), (-1.1, 1.55, 0.3), 42), ((-1.1, 1.75, 2.0), (-1.1, 1.6, 0.3), 36)],
 'end': [((1.05, 0.95, 1.8), (1.15, 1.3, 0.3), 32), ((1.1, 1.05, 1.45), (1.15, 1.32, 0.3), 24)],
 'end2': [((-0.75, 1.45, 2.3), (-0.5, 1.25, -0.1), 46), ((-0.7, 1.5, 2.6), (-0.55, 1.2, -0.1), 50)],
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
