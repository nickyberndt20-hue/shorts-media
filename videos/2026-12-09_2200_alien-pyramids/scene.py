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

SENT_NAMES = ['hook', 'weird', 'found', 'diary', 'boat', 'wait', 'water', 'half', 'early', 'bent', 'aliens', 'humans', 'end']
EXTRA = [('hook2', wt(0, 'diary') - 0.06), ('found2', wt(2, 'scrolls') - 0.06), ('diary2', wt(3, 'diary') - 0.06),
         ('boat2', wt(4, 'giza') - 0.06), ('wait2', wt(5, 'impossible') - 0.06), ('water2', wt(6, 'poured') - 0.06),
         ('half2', wt(7, 'half') - 0.06), ('early2', wt(8, 'wrong') - 0.06), ('bent2', wt(9, 'bent') - 0.06),
         ('aliens2', wt(10, 'practice') - 0.06), ('end2', wt(12, 'aliens') - 0.06)]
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

T_ALIENS = wt(0, 'aliens'); T_DIARY0 = wt(0, 'diary'); T_NO = wt(0, 'no'); T_WEIRD = wt(1, 'weirder')
T_2013 = wt(2, '2013'); T_SCROLLS = wt(2, 'scrolls'); T_SEA = wt(2, 'sea'); T_MERER = wt(3, 'merer'); T_DIARY = wt(3, 'diary')
T_STONES = wt(4, 'stones'); T_GIZA = wt(4, 'giza'); T_BOAT = wt(4, 'boat')
T_WAIT = wt(5, 'wait'); T_DRAG = wt(5, 'dragging'); T_IMPOSS = wt(5, 'impossible')
T_NOPE = wt(6, 'nope'); T_POURED = wt(6, 'poured'); T_WATER = wt(6, 'water')
T_FIRM = wt(7, 'firm'); T_HALF = wt(7, 'half'); T_EARLY = wt(8, 'early'); T_WRONG = wt(8, 'wrong')
T_STEEP = wt(9, 'steep'); T_BENT = wt(9, 'bent'); T_ALIENS10 = wt(10, 'aliens'); T_PRACT = wt(10, 'practice')
T_HUMANS = wt(11, 'humans'); T_STILL = wt(12, 'still'); T_ALIENS12 = wt(12, 'aliens')
T_BALL = T_NOPE   # music drop / reveal

SKY = (0.93, 0.72, 0.45); DARK = (0.05, 0.04, 0.05); TOMBBG = (0.09, 0.06, 0.04); NIGHT = (0.10, 0.10, 0.22)
SAND = (0.86, 0.68, 0.42); STONE = (0.93, 0.84, 0.64); MUD = (0.55, 0.4, 0.27)
SKIN = (0.55, 0.36, 0.22); KILT = (0.95, 0.93, 0.86); HAIR = (0.08, 0.06, 0.05)
PAPY = (0.90, 0.80, 0.58); INK = (0.18, 0.12, 0.08); WATERC = (0.18, 0.45, 0.62); BEAM = (0.45, 1.0, 0.55)
XSEA, XDIA, XRIV, XBENT = 80.0, -80.0, -40.0, 40.0
PYR = (0.0, 0.0, -16.0)
UFO = np.array([0.0, 7.2, -5.0])
SLEDGE_SHOTS = ('weird', 'wait', 'water', 'half')

def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b == 'diary': return TOMBBG
    if b in ('hook', 'end', 'aliens'): return mix(NIGHT, SKY, 0.35)
    return SKY
def SHADOW_FOR(n, t):
    b = base(n)
    if b == 'diary': return ((XDIA, 1.0, 0), 4.0)
    if b == 'found': return ((XSEA, 1.0, 0), 6.0)
    if b == 'boat': return ((XRIV, 1.0, 0), 7.0)
    if b in ('early', 'bent'): return ((XBENT, 4.0, -14), 16.0)
    if b in SLEDGE_SHOTS: P = sledge_pos(t); return ((P[0], 1.0, P[2] - 1.5), 5.0)
    if b in ('hook', 'end', 'aliens'): return ((0, 1.0, -4), 7.0)
    return ((0, 1.0, 0), 6.0)

def tcone(n=40, rot=0.0):
    a = np.linspace(0, 2*np.pi, n+1) + rot; V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]
        am = (a0 + a1)/2
        for ang, y in [(a0, 0), (a1, 0), (a1, 1), (a0, 0), (a1, 1), (a0, 1)]:
            r = 1 - y
            na = am if n < 8 else ang
            nn = np.array([math.cos(na), 0.75 if n < 8 else 0.8, math.sin(na)]); nn /= np.linalg.norm(nn)
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))
def wp(Mx, p): v = Mx @ np.array([*p, 1.0], 'f4'); return v[:3]

def worker(r, I, p, yaw, t, ph=0.0, walk=1.0, pull=True, sway=0.0, jar=False, sc_=1.0):
    Pm = M(T(*p), R((0, 1, 0), yaw), S(sc_), R((0, 0, 1), sway), R((1, 0, 0), 0.25 if pull else 0.0))
    sw = math.sin(t*7 + ph)*0.45*walk
    for sx, s2 in ((-1, sw), (1, -sw)):
        hip = wp(Pm, (sx*0.1, 0.75, 0)); foot = wp(Pm, (sx*0.1, 0.02, 0.0 + 0.35*s2))
        I.append(it(r, 'cyl', seg(foot, hip, 0.06*sc_), SKIN))
    I.append(it(r, 'cyl', M(Pm, T(0, 0.55, 0), S(0.2, 0.32, 0.17)), KILT, spec=0.2))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.22, 0.3, 0.15)), SKIN, spec=0.3))
    H = M(Pm, T(0, 1.5, 0.02))
    I.append(it(r, 'sph', M(H, S(0.16)), SKIN, spec=0.3))
    I.append(it(r, 'sph', M(H, T(0, 0.06, -0.02), S(0.165, 0.12, 0.16)), HAIR))
    shL = wp(Pm, (-0.24, 1.28, 0)); shR = wp(Pm, (0.24, 1.28, 0))
    if jar:
        hL = wp(Pm, (-0.3, 0.8, 0.1)); hR = wp(Pm, (0.25, 1.75 + 0.05*math.sin(t*6 + ph), 0.15))
        I.append(it(r, 'rb', M(T(*hR), T(0, 0.12, 0), R((0, 0, 1), 0.3*math.sin(t*5 + ph)), S(0.1, 0.16, 0.1)), (0.7, 0.42, 0.25), spec=0.4))
    elif pull:
        hL = wp(Pm, (-0.12, 1.05, 0.45)); hR = wp(Pm, (0.12, 1.1, 0.45))
    else:
        hL = wp(Pm, (-0.3, 0.75, 0.1*sw)); hR = wp(Pm, (0.3, 0.75, -0.1*sw))
    for s0, h in ((shL, hL), (shR, hR)):
        I.append(it(r, 'cyl', seg(s0, h, 0.05*sc_), SKIN))
        I.append(it(r, 'sph', M(T(*h), S(0.06*sc_)), SKIN))


def frustum(top, n=4, rot=math.pi/4):
    a = np.linspace(0, 2*np.pi, n+1) + rot; V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]; am = (a0 + a1)/2
        nn = np.array([math.cos(am), 0.75, math.sin(am)]); nn /= np.linalg.norm(nn)
        P = lambda ang, y: [(1 - y*(1 - top))*math.cos(ang), y, (1 - y*(1 - top))*math.sin(ang)]
        for ang, y in [(a0, 0), (a1, 0), (a1, 1), (a0, 0), (a1, 1), (a0, 1)]:
            V.append([*P(ang, y), *nn])
        if top > 0:   # top cap
            for ang in (a0, a1):
                pass
    for i in range(n):  # flat top cap
        a0, a1 = a[i], a[i+1]
        for ang in (a0, a1, None):
            if ang is None: V.append([0, 1, 0, 0, 1, 0])
            else: V.append([top*math.cos(ang), 1, top*math.sin(ang), 0, 1, 0])
    return np.array(V, 'f4')

R0 = 12.0; KS = 1.0277; KL = 1.5166; YB = 6.5
RB = R0 - KS*YB; APEX = YB + RB/KL
STEEP = [(i*0.85, (i+1)*0.85) for i in range(10)]          # up to 8.5 m on the steep slope
SHALLOW = [(YB + i*(APEX - YB)/5, YB + (i+1)*(APEX - YB)/5) for i in range(5)]
BS = 0.5   # bent pyramid display scale
def slab_r(y, steep=True): return R0 - KS*y if (steep or y <= YB) else RB - KL*(y - YB)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('pyr', tcone(4, math.pi/4))
    r.mesh('cone', tcone(40))
    ring = [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2*np.pi, 32, endpoint=False)]
    r.mesh('ring', g.tube(ring, 0.22, n=10, closed=True))
    for k, (y0, y1) in enumerate(STEEP):
        r.mesh(f'st{k}', frustum(slab_r(y1)/slab_r(y0)))
    for k, (y0, y1) in enumerate(SHALLOW):
        r.mesh(f'sh{k}', frustum(max(0.0, slab_r(y1, False))/slab_r(y0, False)))

def pyramid(r, I, c=PYR, s=9.0, glow=0.0):
    I.append(it(r, 'pyr', M(T(*c), S(s, s*0.95, s)), mix(STONE, (1.0, 0.9, 0.55), glow), spec=0.2, emis=0.05 + 0.4*glow))
    I.append(it(r, 'pyr', M(T(c[0], c[1] + s*0.95*0.88, c[2]), S(s*0.12, s*0.95*0.12, s*0.12)), (1.0, 0.82, 0.35), spec=1.0, shin=90, emis=0.2))

def ground(r, I, x0=0.0, z0=0.0, col=SAND):
    I.append(it(r, 'box', M(T(x0, -0.05, z0), S(400, 0.1, 400)), col, spec=0.1))
def sun(r, I, x0=0.0, z0=0.0):
    I.append(it(r, 'sph', M(T(x0 + 30, 40, z0 - 150), S(8)), (1.0, 0.95, 0.75), emis=1.0, noshadow=True))
def desert(r, I, t):
    ground(r, I)
    pyramid(r, I, PYR); pyramid(r, I, (-22, 0, -40), 7.0); pyramid(r, I, (26, 0, -55), 6.0)
    sun(r, I)

def sledge_pos(t): return np.array([0.0, 0.0, 1.2 - 0.25*t])

def sledge(r, I, t, jolt=0.0, nwork=6, pour=False, wet=0.0):
    P = sledge_pos(t) + np.array([0, 0, -0.25*jolt])
    I.append(it(r, 'box', M(T(*(P + [0, 0.68, 0])), R((1, 0, 0), 0.03*jolt), S(1.3, 1.1, 1.6)), STONE, spec=0.2))
    for sx in (-0.5, 0.5):
        I.append(it(r, 'box', M(T(*(P + [sx, 0.07, 0])), S(0.14, 0.14, 2.0)), (0.45, 0.3, 0.18)))
    for sx in (-0.4, 0.4):
        I.append(it(r, 'cyl', seg(P + [sx, 0.15, -0.95], P + [sx*1.6, 1.0, -4.6], 0.035), (0.6, 0.48, 0.3)))
    # wet patch in front (grows when water is poured)
    if wet > 0:
        I.append(it(r, 'box', M(T(*(P + [0, 0.006, -1.6])), S(1.5*wet + 0.01, 0.01, 1.2*wet + 0.01)), (0.55, 0.40, 0.25), spec=0.7, shin=60))
    for k in range(nwork):
        row = k//2; sx = -1 if k % 2 else 1
        q = P + np.array([sx*(0.55 + 0.1*row), 0, -1.9 - row*1.0])
        worker(r, I, q, math.pi, t, ph=k*1.1, walk=0.8 if jolt == 0 else 0.2)
    if pour:   # man standing on the front of the sledge, pouring from a jar (tomb painting of Djehutihotep)
        worker(r, I, P + np.array([0, 0.14, -1.0]), math.pi, t, ph=0.4, walk=0.0, pull=False, jar=True)

def ufo(r, I, c, t, beam=1.0, wob=0.0, s=1.0):
    c = np.asarray(c, float)
    Rw = R((0, 0, 1), wob)
    I.append(it(r, 'sph', M(T(*c), Rw, S(2.3*s, 0.38*s, 2.3*s)), (0.62, 0.65, 0.72), spec=1.0, shin=90))
    I.append(it(r, 'sph', M(T(*c), Rw, T(0, -0.12*s, 0), S(1.3*s, 0.28*s, 1.3*s)), (0.3, 0.32, 0.38), spec=0.6))
    I.append(it(r, 'sph', M(T(*c), Rw, T(0, 0.28*s, 0), S(0.95*s, 0.62*s, 0.95*s)), (0.55, 0.95, 0.75), alpha=0.75, emis=0.35, fres=0.6, order=2))
    for k in range(10):
        a = t*2.5 + k*2*math.pi/10
        on = 0.5 + 0.5*math.sin(t*12 + k*1.7)
        col = (1.0, 0.85, 0.3) if k % 2 else (0.4, 1.0, 0.6)
        I.append(it(r, 'sph', M(T(*c), Rw, T(2.05*s*math.cos(a), -0.02, 2.05*s*math.sin(a)), S(0.13*s)), col, emis=0.4 + 0.6*on, noshadow=True))
    if beam > 0.01:
        h = c[1] - 0.25*s
        I.append(it(r, 'cone', M(T(c[0], 0.0, c[2]), S(1.9*s*beam, h, 1.9*s*beam)), BEAM, alpha=0.22*beam, emis=0.9, noshadow=True, order=1))

def alien_lift(r, I, t, block_y, fall=False):
    # block floating in the beam (or falling when the beam dies)
    ry = 0.6*t
    I.append(it(r, 'box', M(T(UFO[0], 0.55 + block_y, UFO[2]), R((0, 1, 0), ry), R((1, 0, 0), 0.25*math.sin(t*1.3)), S(1.3, 1.1, 1.6)), STONE, spec=0.2))

def hook_scene(r, I, t, end=False):
    desert(r, I, t)
    if not end:
        if t < T_NO - 0.05:
            beam = 1.0 if t < T_DIARY0 else max(0.0, 1 - (t - T_DIARY0)*3)*(0.5 + 0.5*(math.sin(t*60) > 0))
            y = 1.4 + 1.6*ss(0, T_DIARY0, t) + 0.1*math.sin(t*3)
            ufo(r, I, UFO + np.array([0, 0.08*math.sin(t*2), 0]), t, beam=beam)
            alien_lift(r, I, t, y)
        else:   # beam dead, block slammed down, UFO wobbles away
            d = t - (T_NO - 0.05)
            y = max(0.0, 3.0 - 9.8*0.5*(d*2.2)**2)
            ufo(r, I, UFO + np.array([-3.0*d*d, 1.2*d*d, 0]), t, beam=0.0, wob=0.25*math.sin(d*12)*math.exp(-d*2))
            alien_lift(r, I, 0.0 if y == 0 else t, y)
    else:
        y = 1.4 + 1.2*ss(st(12), en(12), t)
        ufo(r, I, UFO + np.array([0, 0.08*math.sin(t*2), 0]), t, beam=ss(st(12) - 0.1, st(12) + 0.3, t))
        alien_lift(r, I, t, y)

def coast(r, I, t):
    X = XSEA
    ground(r, I, X)
    I.append(it(r, 'box', M(T(X, -0.02, -14), S(200, 0.06, 16)), WATERC, spec=0.9, shin=80))
    for k in range(5):   # waves
        z = -6.5 - k*1.6 + 0.3*math.sin(t*2 + k)
        I.append(it(r, 'box', M(T(X, 0.02, z), S(200, 0.02, 0.12)), (0.8, 0.9, 0.95), emis=0.2))
    # limestone cliff with boat caves
    I.append(it(r, 'box', M(T(X - 2, 1.6, -3.2), S(16, 3.2, 1.6)), (0.85, 0.74, 0.55), spec=0.1))
    for k in range(4):
        I.append(it(r, 'box', M(T(X - 6.5 + k*2.6, 0.75, -2.38), S(1.0, 1.5, 0.02)), (0.07, 0.05, 0.04)))
    # scrolls rising out of the sand
    for k in range(5):
        u = eob(ss(T_SCROLLS + k*0.1 - 0.15, T_SCROLLS + k*0.1 + 0.35, t))
        y = -0.4 + 0.55*u + (0.25*math.sin(t*2 + k)*u if t > T_SEA else 0)
        x = X - 1.6 + k*0.8; z = 0.2 + 0.4*(k % 2)
        I.append(it(r, 'cyl', M(T(x - 0.3, y, z), R((0, 0, 1), -math.pi/2), R((0, 1, 0), 0.3*k), S(0.11, 0.6, 0.11)), PAPY, spec=0.25))
    sun(r, I, X)

def diary_scene(r, I, t):
    X = XDIA
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(12, 0.1, 12)), (0.35, 0.26, 0.17)))
    I.append(it(r, 'box', M(T(X, 2.0, -1.2), S(8, 4, 0.2)), (0.42, 0.31, 0.2)))
    fl = 0.8 + 0.2*math.sin(t*23)
    for sx in (-1, 1):
        I.append(it(r, 'cyl', M(T(X + sx*2.2, 1.4, -1.0), S(0.05, 0.5, 0.05)), (0.3, 0.2, 0.1)))
        I.append(it(r, 'sph', M(T(X + sx*2.2, 2.0, -1.0), S(0.1, 0.18*fl, 0.1)), (1.0, 0.6, 0.15), emis=1.0))
    # unrolling papyrus sheet on a stand
    u = ease(ss(st(3) - 0.1, st(3) + 0.6, t))
    w = 2.6*u + 0.05
    P0 = np.array([X - 0.2, 1.7, 0.0])
    I.append(it(r, 'box', M(T(*P0), S(w, 1.5, 0.03)), PAPY, spec=0.15))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', M(T(*(P0 + [sx*w/2, -0.8, 0])), S(0.06, 1.6, 0.06)), (0.75, 0.62, 0.42)))
    # columns of "writing" appear (day-by-day log, read right to left)
    nl = int(18*ss(st(3) + 0.3, en(3) + 0.3, t))
    for c in range(nl):
        x = P0[0] + 1.18 - c*0.135
        if abs(x - P0[0]) > w/2 - 0.08: continue
        for k in range(9):
            if (c*7 + k*3) % 5 == 0: continue
            I.append(it(r, 'box', M(T(x, P0[1] + 0.6 - k*0.15, 0.025), S(0.07 - 0.02*((c*k) % 2), 0.08 + 0.03*((c + k) % 2), 0.01)), INK))
    # little boat glyph that pops at "diary" -> hint of the next shot
    if t > T_DIARY:
        g_ = eob(ss(T_DIARY, T_DIARY + 0.3, t))
        I.append(it(r, 'rb', M(T(P0[0] - 0.6, P0[1] - 0.45, 0.04), S(0.35*g_ + 0.01, 0.07*g_ + 0.01, 0.01)), (0.75, 0.2, 0.12)))
    worker(r, I, (X + 1.9, 0, 0.6), -0.9, t, walk=0.0, pull=False)

def boat_scene(r, I, t):
    X = XRIV
    ground(r, I, X)
    I.append(it(r, 'box', M(T(X, -0.01, 0), S(400, 0.06, 7)), WATERC, spec=0.9, shin=80))
    for k in range(8):
        x = X - 12 + ((k*3.1 + t*1.5) % 24)
        I.append(it(r, 'box', M(T(x, 0.03, -2 + (k % 4)*1.2), S(1.2, 0.01, 0.06)), (0.8, 0.9, 0.95), emis=0.2))
    pyramid(r, I, (X + 8, 0, -26), 9.0); pyramid(r, I, (X - 8, 0, -38), 7.0)
    for k in range(2):
        bx = X - 4.5 + 1.3*(t - st(4)) - k*5.5
        bob = 0.05*math.sin(t*3 + k); roll = 0.04*math.sin(t*2.2 + k)
        B = M(T(bx, 0.15 + bob, 0.3 - k*1.5), R((1, 0, 0), roll))
        I.append(it(r, 'rb', M(B, S(2.4, 0.32, 0.75)), (0.5, 0.32, 0.18), spec=0.3))
        for j in range(2):
            I.append(it(r, 'box', M(B, T(-0.7 + j*1.3, 0.55, 0), S(1.0, 0.75, 0.9)), STONE, spec=0.2))
        I.append(it(r, 'cyl', M(B, T(0.3, 0.2, 0), S(0.05, 3.0, 0.05)), (0.4, 0.28, 0.15)))
        I.append(it(r, 'box', M(B, T(0.3, 2.0, 0.04), R((0, 1, 0), 0.15*math.sin(t)), S(1.6, 1.6, 0.03)), (0.97, 0.94, 0.86), spec=0.1))
        worker(r, I, wp(B, (1.7, 0.2, 0)), -math.pi/2, t, walk=0.0, pull=False, sc_=0.9)
    sun(r, I, X)

def slabs(r, I, c, t, nsteep, nshallow, shake=0.0, cr=0.0):
    for k in range(nsteep):
        y0, y1 = STEEP[k]
        r0 = slab_r(y0)
        jit = shake*(k >= 8)*np.array([math.sin(t*41 + k), 0, math.cos(t*37 + k)])*0.12
        col = mix(STONE, (0.95, 0.45, 0.35), cr*(k >= 8))
        I.append(it(r, f'st{k}', M(T(*(np.array(c) + [0, y0*BS, 0] + jit)), S(r0*BS, (y1 - y0)*BS, r0*BS)), col, spec=0.2, emis=0.12))
    for k in range(nshallow):
        y0, y1 = SHALLOW[k]
        r0 = slab_r(y0, False)
        I.append(it(r, f'sh{k}', M(T(*(np.array(c) + [0, y0*BS, 0])), S(r0*BS, (y1 - y0)*BS, r0*BS)), mix(STONE, (1.0, 0.92, 0.6), 0.45), spec=0.2, emis=0.2))

def bent_scene(r, I, t):
    X = XBENT; c = (X, 0, -14)
    ground(r, I, X); sun(r, I, X)
    pyramid(r, I, (X - 24, 0, -40), 6.0)
    bn = base(shot_of(t)[1])
    if bn == 'early':
        n = 4 + int(6*ss(st(8), T_WRONG, t))
        shake = 1.0 if t > T_WRONG else 0.0
        slabs(r, I, c, t, n, 0, shake=shake, cr=ss(T_WRONG, T_WRONG + 0.3, t))
    else:
        if t < T_BENT - 0.05:
            slabs(r, I, c, t, 10, 0, shake=1.0, cr=1.0)
        else:
            n = 1 + int(4*ss(T_BENT, T_BENT + 0.9, t))
            slabs(r, I, c, t, 8, n)   # steep part stays, top restarts at a gentler angle
    # tiny workers at the base for scale
    for k in range(6):
        worker(r, I, (X - 6 + k*1.0, 0, -7.0 + 0.3*(k % 2)), math.pi, t, ph=k, walk=0.6)

def crew(r, I, t):
    desert(r, I, t)
    P = np.array([0.0, 0.0, 1.0 - 0.3*(t - st(11))])
    I.append(it(r, 'box', M(T(*(P + [0, 0.68, -0.6])), S(1.3, 1.1, 1.6)), STONE, spec=0.2))
    for k in range(8):
        row = k//2; sx = -1 if k % 2 else 1
        q = P + np.array([sx*(0.6 + 0.08*row), 0, -2.4 - row*0.9])
        worker(r, I, q, math.pi, t, ph=k*0.8, walk=0.9)
    B0 = P + np.array([1.6, 0, -3.0])
    I.append(it(r, 'cyl', M(T(*B0), S(0.04, 2.9, 0.04)), (0.4, 0.28, 0.15)))
    I.append(it(r, 'box', M(T(*(B0 + [-0.55, 2.55, 0])), R((0, 1, 0), 0.15*math.sin(t*5)), S(1.1, 0.6, 0.03)), (0.8, 0.2, 0.15), spec=0.3))
    I.append(it(r, 'ico', M(T(*(B0 + [-0.55, 2.55, 0.03])), S(0.16)), (1.0, 0.85, 0.3), emis=0.5))

def cross(r, I, c, u, s=1.8):
    for sg in (-1, 1):
        I.append(it(r, 'box', M(T(*c), R((0, 0, 1), sg*0.785), S(s*u + 0.01, 0.2, 0.1)), (0.9, 0.12, 0.1), emis=0.35))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn == 'hook': hook_scene(r, I, t); return I
    if bn == 'end': hook_scene(r, I, t, end=True); return I
    if bn == 'found': coast(r, I, t); return I
    if bn == 'diary': diary_scene(r, I, t); return I
    if bn == 'boat': boat_scene(r, I, t); return I
    if bn in ('early', 'bent'): bent_scene(r, I, t); return I
    if bn == 'humans': crew(r, I, t); return I
    if bn == 'aliens':
        desert(r, I, t)
        U = np.array([0.0, 9.0 + 0.1*math.sin(t*2), -10.0])
        ufo(r, I, U, t, beam=0.0, wob=0.3*math.sin(t*9) if n == 'aliens2' else 0.0)
        if n == 'aliens2': cross(r, I, U + np.array([0, 0, 2.6]), eob(ss(T_PRACT - 0.1, T_PRACT + 0.25, t)), s=4.0)
        return I
    desert(r, I, t)
    jolt = 0.0
    if bn == 'wait' and t > T_DRAG: jolt = math.exp(-(t - T_DRAG)*4)*math.sin((t - T_DRAG)*30) + (0.6 if t > T_IMPOSS else 0)*math.exp(-(t - T_IMPOSS)*5)*math.sin((t - T_IMPOSS)*34)
    if bn == 'water':
        sledge(r, I, t, pour=True, wet=ss(T_POURED, T_WATER + 0.6, t))
    elif bn == 'half':
        sledge(r, I, t, nwork=6 if t < T_HALF else 3, wet=1.0, pour=True)
    else:
        sledge(r, I, t, jolt=jolt)
    return I

PS = np.random.default_rng(7).random((2000, 5))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('weird', 'wait', 'half', 'humans', 'water'):
        P = sledge_pos(t) if bn != 'humans' else np.array([0.0, 0, 1.0 - 0.3*(t - st(11))])
        nd = 40 if bn == 'half' else 120
        for kk in range(nd):
            sd = PS[kk]
            u = (t*0.8 + sd[0]) % 1.0
            p = P + np.array([(sd[1] - 0.5)*2.5, 0.05 + u*0.8, -1 + (sd[2] - 0.5)*5 + u*0.5])
            out.append([p[0], p[1], p[2], 0.02 + 0.02*sd[3], 0.9, 0.76, 0.52])
    if bn in ('water', 'half') and t > T_POURED - 0.2:
        P = sledge_pos(t) + np.array([-0.25, 1.98, -1.2])
        for kk in range(160):
            sd = PS[400 + kk]
            u = (t*1.6 + sd[0]) % 1.0
            p = P + np.array([(sd[1] - 0.5)*0.15 + 0.1*u, -1.95*u*u - 0.3*u, -0.55*u + (sd[2] - 0.5)*0.15])
            out.append([p[0], p[1], p[2], 0.025, 0.45, 0.75, 1.0])
    if bn in ('hook', 'end'):
        for kk in range(220):
            sd = PS[800 + kk]
            u = (t*0.5 + sd[0]) % 1.0
            ang = sd[1]*6.283 + t
            rr = 1.6*(1 - u)*sd[2]
            p = UFO + np.array([rr*math.cos(ang), -UFO[1] + 0.1 + u*(UFO[1] - 0.5), rr*math.sin(ang)])
            if bn == 'hook' and t > T_NO: continue
            out.append([p[0], p[1], p[2], 0.03, 0.6, 1.0, 0.7])
        if bn == 'hook' and t > T_NO:
            for kk in range(200):
                sd = PS[1100 + kk]
                d = t - T_NO; u = min(1, d*1.2)
                ang = sd[0]*6.283; sp = 1.5 + 2*sd[1]
                p = np.array([UFO[0] + math.cos(ang)*sp*u, 0.1 + 1.2*sd[2]*u - 0.8*u*u, UFO[2] + math.sin(ang)*sp*u])
                out.append([p[0], max(0.02, p[1]), p[2], 0.04, 0.9, 0.76, 0.52])
    if bn == 'found' and t > T_SCROLLS - 0.3:
        for kk in range(160):
            sd = PS[1400 + kk]
            u = ((t - T_SCROLLS)*0.9 + sd[0]) % 1.0
            p = np.array([XSEA - 1.6 + sd[3]*3.2 + (sd[1] - 0.5)*0.8*u, 0.1 + 1.4*u - 1.8*u*u, 0.4 + (sd[2] - 0.5)*1.2*u])
            out.append([p[0], p[1], p[2], 0.025, 0.85, 0.68, 0.42])
    if bn == 'diary':
        for kk in range(60):
            sd = PS[1700 + kk]
            x = XDIA + (sd[0] - 0.5)*4 + 0.1*math.sin(t*0.4 + sd[3]*6); y = 0.3 + sd[1]*2.6; z = (sd[2] - 0.5)*2 + 0.6
            out.append([x, y, z, 0.01, 1.0, 0.8, 0.5])
    if bn == 'early' and t > T_WRONG:
        for kk in range(140):
            sd = PS[1800 + kk]
            u = ((t - T_WRONG)*1.0 + sd[0]) % 1.0
            ang = sd[1]*6.283; rr = slab_r(7.5)*0.75*BS
            p = np.array([XBENT + rr*math.cos(ang), 3.9 - 3.5*u*u, -14 + rr*math.sin(ang)])
            out.append([p[0], p[1], p[2], 0.06, 0.88, 0.76, 0.55])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    P = sledge_pos(t)
    return dict(block=P + np.array([0, 1.25, 0]), wet=P + np.array([0, 0.02, -1.7]), bend=np.array([XBENT, YB*BS, -14.0]))

IMPACTS = sorted([(0.15, 1.0), (T_NO, 1.0), (T_WEIRD, 0.6), (T_2013, 0.8), (T_SCROLLS, 0.7), (T_MERER, 0.6), (T_GIZA, 0.8),
                  (T_BOAT, 0.6), (T_IMPOSS, 0.9), (T_NOPE, 1.0), (T_WATER, 0.7), (T_HALF, 0.9), (T_WRONG, 1.0), (T_BENT, 0.9),
                  (T_PRACT, 0.8), (T_HUMANS, 1.0), (T_STILL, 0.6)])
GLITCH = [T_DIARY0, T_WAIT, T_WRONG, T_ALIENS12]

C = {
 'hook': [((4.6, 1.0, 7.5), (0, 5.4, -5.0), 56), ((3.8, 1.2, 6.6), (0, 5.6, -5.0), 52)],
 'hook2': [((2.6, 0.7, 3.0), (0, 1.8, -5.0), 54), ((2.2, 0.6, 2.6), (0, 1.4, -5.0), 50)],
 'weird': [((1.8, 0.5, 3.6), (0, 1.0, -2.0), 52), ((1.4, 0.6, 3.0), (0, 1.0, -2.0), 48)],
 'found': [((XSEA + 4, 3.2, 8), (XSEA - 1, 1.0, -2), 52), ((XSEA + 3.4, 2.8, 7), (XSEA - 1, 0.9, -2), 50)],
 'found2': [((XSEA + 2.6, 1.8, 4.6), (XSEA - 0.2, 0.4, 0.0), 48), ((XSEA + 2.2, 1.6, 4.0), (XSEA - 0.2, 0.4, 0.0), 46)],
 'diary': [((XDIA + 0.6, 1.7, 4.6), (XDIA + 0.2, 1.5, 0), 48), ((XDIA + 0.4, 1.7, 4.0), (XDIA + 0.1, 1.6, 0), 46)],
 'diary2': [((XDIA - 0.4, 1.4, 2.0), (XDIA - 0.6, 1.3, 0), 40), ((XDIA - 0.5, 1.35, 1.7), (XDIA - 0.6, 1.3, 0), 36)],
 'boat': [((XRIV - 3.0, 2.2, 10.0), (XRIV - 3.0, 1.6, 0), 50), ((XRIV - 1.5, 2.2, 9.0), (XRIV - 1.8, 1.6, 0), 48)],
 'boat2': [((XRIV + 1.0, 3.0, 10.0), (XRIV + 4.0, 3.5, -18), 52), ((XRIV + 1.2, 3.2, 9.0), (XRIV + 5.0, 4.0, -20), 50)],
 'wait': [((2.8, 1.2, 3.6), (0, 0.9, -1.5), 50), ((2.4, 1.1, 3.2), (0, 0.9, -1.5), 46)],
 'wait2': [((-2.6, 0.5, 0.4), (0, 0.7, -2.0), 48), ((-2.3, 0.5, 0.2), (0, 0.7, -2.0), 44)],
 'water': [((2.4, 3.4, 0.8), (0, 0.6, -1.7), 52), ((2.0, 3.2, 0.4), (0, 0.6, -1.7), 48)],
 'water2': [((1.6, 0.45, -0.9), (0, 0.35, -1.9), 50), ((1.4, 0.4, -1.0), (0, 0.3, -1.9), 46)],
 'half': [((0.4, 3.4, 5.5), (0, 0.6, -2.0), 52), ((0.3, 3.2, 5.0), (0, 0.6, -2.2), 50)],
 'half2': [((-3.8, 2.8, 0.8), (0, 0.6, -2.6), 52), ((-3.5, 2.7, 0.5), (0, 0.6, -2.6), 50)],
 'early': [((XBENT - 16, 1.6, 12), (XBENT, 3.0, -14), 40), ((XBENT - 14, 1.7, 10), (XBENT, 3.2, -14), 38)],
 'early2': [((XBENT - 4, 3.2, -6), (XBENT, 3.9, -14), 40), ((XBENT - 3.6, 3.3, -6.6), (XBENT, 4.0, -14), 38)],
 'bent': [((XBENT - 18, 1.6, 10), (XBENT, 3.0, -14), 40), ((XBENT - 17, 1.6, 9), (XBENT, 3.0, -14), 38)],
 'bent2': [((XBENT - 24, 1.2, 0), (XBENT, 3.0, -14), 34), ((XBENT - 24, 1.2, -3), (XBENT, 3.0, -14), 33)],
 'aliens': [((2.0, 1.4, 7.0), (0, 6.5, -10), 52), ((1.6, 1.5, 6.0), (0, 7.0, -10), 48)],
 'aliens2': [((1.2, 4.0, 2.5), (0, 8.5, -10), 50), ((1.0, 4.2, 2.0), (0, 8.7, -10), 46)],
 'humans': [((2.5, 1.4, 1.6), (0, 1.2, -3.0), 50), ((2.2, 1.4, 1.0), (0, 1.2, -3.2), 46)],
 'end': [((2.4, 0.6, 2.6), (0, 1.6, -5.0), 50), ((4.0, 1.0, 7.0), (0, 5.0, -5.0), 54)],
 'end2': [((4.2, 1.0, 7.2), (0, 5.2, -5.0), 54), ((4.6, 1.0, 7.5), (0, 5.4, -5.0), 56)],
}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/max(0.1, b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    if base(n) in SLEDGE_SHOTS:
        P = sledge_pos(t); e = e + P; tg = tg + P
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if base(n) == 'early' and t > T_WRONG: sh = max(sh, 0.05)
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
