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

SENT_NAMES = ['hook', 'fof', 'name', 'never', 'tunnel', 'crowd', 'spew', 'gross', 'wait', 'novel', 'stuck', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'throwing') - 0.06), ('fof2', wt(1, 'truth') - 0.06), ('name2', wt(2, 'vomitorium') - 0.06),
         ('never2', wt(3, 'puking') - 0.06), ('tunnel2', wt(4, 'stadium') - 0.06), ('crowd2', wt(5, 'crowds') - 0.06),
         ('spew2', wt(6, 'spewed') - 0.06), ('gross2', wt(7, 'totally') - 0.06), ('wait2', wt(8, 'puke') - 0.06),
         ('novel2', wt(9, 'novel') - 0.06), ('end2', wt(12, 'be') - 0.06)]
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

T_ROMANS = wt(0, 'romans'); T_THROW = wt(0, 'throwing'); T_FACT = wt(1, 'fact'); T_TRUTH = wt(1, 'truth'); T_WEIRD = wt(1, 'weirder')
T_NAME = wt(2, 'name'); T_VOM = wt(2, 'vomitorium'); T_NEVER = wt(3, 'never'); T_PUKING = wt(3, 'puking')
T_TUNNEL = wt(4, 'tunnel'); T_SEATS = wt(4, 'seats'); T_ENDED = wt(5, 'ended'); T_CROWDS = wt(5, 'crowds'); T_POURED = wt(5, 'poured')
T_SPEW = wt(6, 'spewed'); T_GROSS = wt(7, 'gross'); T_INNOC = wt(7, 'innocent'); T_WAIT = wt(8, 'wait'); T_PUKE = wt(8, 'puke')
T_1923 = wt(9, '1923'); T_NOVEL = wt(9, 'novel'); T_MYTH = wt(10, 'myth'); T_STUCK = wt(10, 'stuck'); T_FAKE = wt(11, 'fake')
T_BELIEVE = wt(12, 'believe'); T_HONEST = wt(12, 'honest')
T_BALL = T_TUNNEL   # reveal (music drop)

XR, XB = -80.0, 80.0
SKY = (0.62, 0.78, 0.95); ROOMBG = (0.10, 0.06, 0.05); BOOKBG = (0.07, 0.06, 0.10)
STONE = (0.86, 0.76, 0.6); STONE2 = (0.78, 0.67, 0.52); DARKM = (0.05, 0.035, 0.03); SANDC = (0.88, 0.74, 0.5)
SKIN = (0.85, 0.62, 0.45); TOGA = (0.96, 0.94, 0.88); HAIR = (0.15, 0.1, 0.06)
REDW = (0.55, 0.12, 0.1); GOLD = (1.0, 0.8, 0.3); PUKE = (0.55, 0.75, 0.2)

ROOM_SH = ('hook', 'fof', 'never', 'wait', 'verdict', 'end')
def BG_FOR(t):
    b = base(shot_of(t)[1])
    if b in ROOM_SH: return ROOMBG
    if b in ('novel', 'stuck'): return BOOKBG
    return SKY
def SHADOW_FOR(n, t):
    b = base(n)
    if b in ROOM_SH: return ((XR, 1.0, 0), 4.5)
    if b in ('novel', 'stuck'): return ((XB, 0.5, 0), 4.0)
    return ((0, 2.0, 0), 22.0)

# ---- amphitheatre geometry (baked into 3 meshes for speed) ----
NSEG = 36; NT = 7
def ell(k): return 7.5 + k*0.9, 5.5 + k*0.9
def top(k): return 0.6 + k*0.5
MOUTH_I = (0, 9, 18, 27)
def seg_m(a, rx, rz, y0, y1, depth, frac=1.0):
    da = 2*math.pi/NSEG
    p = np.array([rx*math.cos(a), 0, rz*math.sin(a)])
    d = np.array([-rx*math.sin(a), 0, rz*math.cos(a)]); L = np.linalg.norm(d)*da*1.04*frac; d /= np.linalg.norm(d)
    th = math.atan2(-d[2], d[0])
    return M(T(p[0], (y0 + y1)/2, p[2]), R((0, 1, 0), th), S(L, y1 - y0, depth))
def bake(mats, src):
    P = src[:, :3]; N = src[:, 3:]; out = []
    for m in mats:
        A = m[:3, :3]; p = (A @ P.T).T + m[:3, 3]; n = (np.linalg.inv(A).T @ N.T).T
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
        out.append(np.hstack([p, n]))
    return np.vstack(out).astype('f4')
def mouth_pos(i, k=3):
    a = i*2*math.pi/NSEG; rx, rz = ell(k)
    return np.array([rx*math.cos(a), top(k) - 0.55, rz*math.sin(a)])
OUT_RX, OUT_RZ = ell(NT - 1)[0] + 0.9, ell(NT - 1)[1] + 0.9
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere())
    B = g.box()
    tiers, mouths, wall, dark = [], [], [], []
    for k in range(NT):
        rx, rz = ell(k)
        for i in range(NSEG):
            a = i*2*math.pi/NSEG
            if i in MOUTH_I and k in (2, 3):
                mouths.append(seg_m(a, rx, rz, 0, top(k) - 0.05, 0.96, 0.55))
                tiers.append(seg_m(a + 0.09, rx, rz, 0, top(k), 0.95, 0.25)); tiers.append(seg_m(a - 0.09, rx, rz, 0, top(k), 0.95, 0.25))
            else:
                tiers.append(seg_m(a, rx, rz, 0, top(k), 0.95))
    for i in range(NSEG):
        a = (i + 0.5)*2*math.pi/NSEG
        wall.append(seg_m(a, OUT_RX, OUT_RZ, 0, 7.2, 0.7, 0.32))          # pillars
        dark.append(seg_m(a + math.pi/NSEG, OUT_RX - 0.35, OUT_RZ - 0.35, 0, 7.0, 0.3))
        for y in (2.3, 4.6, 7.0):
            wall.append(seg_m(i*2*math.pi/NSEG, OUT_RX, OUT_RZ, y - 0.35, y + 0.05, 0.75))
    r.mesh('tiers', bake(tiers, B)); r.mesh('mouths', bake(mouths, B)); r.mesh('dark', bake(dark, B)); r.mesh('wall', bake(wall, B))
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

def amph(r, I, t, cut=False):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(400, 0.1, 400)), (0.55, 0.62, 0.38), spec=0.05))
    I.append(it(r, 'cyl', M(T(0, 0.0, 0), S(7.6, 0.06, 5.6)), SANDC, spec=0.05))
    I.append(it(r, 'tiers', np.eye(4, dtype='f4'), STONE, spec=0.15))
    I.append(it(r, 'mouths', np.eye(4, dtype='f4'), DARKM, spec=0.0))
    I.append(it(r, 'wall', np.eye(4, dtype='f4'), STONE2, spec=0.15))
    I.append(it(r, 'dark', np.eye(4, dtype='f4'), (0.3, 0.24, 0.18), spec=0.0))
    I.append(it(r, 'sph', M(T(60, 70, -200), S(10)), (1.0, 0.95, 0.8), emis=1.0, noshadow=True))
    # flags on top of the wall
    for k in range(8):
        a = k*2*math.pi/8 + 0.2
        p = np.array([OUT_RX*math.cos(a), 7.2, OUT_RZ*math.sin(a)])
        I.append(it(r, 'cyl', M(T(*p), S(0.05, 1.3, 0.05)), (0.4, 0.3, 0.2)))
        I.append(it(r, 'box', M(T(*(p + [0.35, 1.1, 0])), R((0, 1, 0), 0.4*math.sin(t*4 + k)), S(0.7, 0.4, 0.03)), (0.75, 0.12, 0.1)))

def roman(r, I, p, yaw, t, lean=0.0, rock=0.0, ph=0.0, sc_=1.0, arms='side'):
    Pm = M(T(*p), R((0, 1, 0), yaw), S(sc_), R((0, 0, 1), rock*math.sin(t*9 + ph)), R((1, 0, 0), lean))
    for sx in (-1, 1):
        hip = wp(Pm, (sx*0.1, 0.75, 0)); foot = wp(Pm, (sx*0.12, 0.02, 0.05))
        I.append(it(r, 'cyl', seg(foot, hip, 0.06*sc_), SKIN))
    I.append(it(r, 'cyl', M(Pm, T(0, 0.35, 0), S(0.26, 0.75, 0.22)), TOGA, spec=0.2))
    I.append(it(r, 'rb', M(Pm, T(0, 1.1, 0), S(0.26, 0.32, 0.18)), TOGA, spec=0.2))
    I.append(it(r, 'box', M(Pm, T(0.05, 1.12, 0.0), R((0, 0, 1), 0.7), S(0.08, 0.7, 0.2)), (0.7, 0.15, 0.25)))
    H = M(Pm, T(0, 1.58, 0.02))
    I.append(it(r, 'sph', M(H, S(0.16)), SKIN, spec=0.3))
    I.append(it(r, 'sph', M(H, T(0, 0.07, -0.03), S(0.17, 0.11, 0.16)), HAIR))
    for k in range(5):  # laurel
        a = -1.2 + k*0.6
        I.append(it(r, 'sph', M(H, T(0.17*math.sin(a), 0.07, 0.17*math.cos(a)), S(0.04, 0.025, 0.05)), (0.3, 0.6, 0.2)))
    shL = wp(Pm, (-0.26, 1.33, 0)); shR = wp(Pm, (0.26, 1.33, 0))
    if arms == 'belly':
        hL = wp(Pm, (-0.12, 0.95, 0.25)); hR = wp(Pm, (0.12, 0.95, 0.25))
    elif arms == 'up':
        hL = wp(Pm, (-0.45, 1.9 + 0.08*math.sin(t*8), 0.1)); hR = wp(Pm, (0.45, 1.9 + 0.08*math.sin(t*8 + 1), 0.1))
    else:
        hL = wp(Pm, (-0.32, 0.8, 0.12*math.sin(t*6 + ph))); hR = wp(Pm, (0.32, 0.8, -0.12*math.sin(t*6 + ph)))
    for s0, h in ((shL, hL), (shR, hR)):
        I.append(it(r, 'cyl', seg(s0, h, 0.05*sc_), SKIN))
        I.append(it(r, 'sph', M(T(*h), S(0.06*sc_)), SKIN))
    return wp(Pm, (0, 1.55, 0.16))

def room(r, I, t, x_amt=0.0, crumble=0.0):
    X = XR
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(12, 0.1, 12)), (0.6, 0.55, 0.5), spec=0.4, shin=60))
    for k in range(8):  # floor mosaic tiles
        I.append(it(r, 'box', M(T(X - 1.75 + k*0.5, 0.003, 1.2), S(0.4, 0.01, 0.4)), (0.85, 0.6, 0.2) if k % 2 else (0.15, 0.2, 0.4)))
    I.append(it(r, 'box', M(T(X, 1.7, -1.6), S(7, 3.4, 0.2)), REDW))
    I.append(it(r, 'box', M(T(X, 0.25, -1.48), S(7, 0.5, 0.05)), (0.15, 0.08, 0.06)))
    for sx in (-1.8, 1.8):
        I.append(it(r, 'cyl', M(T(X + sx, 0, -1.2), S(0.22, 3.4, 0.22)), (0.93, 0.9, 0.85), spec=0.3))
    # couch + table
    I.append(it(r, 'box', M(T(X - 1.2, 0.3, -0.6), S(1.8, 0.35, 0.8)), (0.45, 0.25, 0.12)))
    I.append(it(r, 'box', M(T(X - 1.2, 0.55, -0.6), S(1.7, 0.15, 0.7)), (0.75, 0.15, 0.15)))
    I.append(it(r, 'cyl', M(T(X - 0.6, 0, 0.3), S(0.35, 0.5, 0.35)), (0.5, 0.32, 0.18)))
    for k in range(7):
        I.append(it(r, 'sph', M(T(X - 0.65 + 0.07*(k % 3), 0.55 + 0.06*(k//3), 0.3 + 0.05*(k % 2)), S(0.05)), (0.45, 0.15, 0.45), spec=0.6))
    I.append(it(r, 'rb', M(T(X - 0.45, 0.68, 0.25), S(0.09, 0.18, 0.09)), (0.7, 0.4, 0.2), spec=0.4))
    # basin
    bx = np.array([X + 0.75, 0, 0.45])
    I.append(it(r, 'cyl', M(T(*bx), S(0.42, 0.4, 0.42)), (0.75, 0.5, 0.2), spec=1.0, shin=80))
    I.append(it(r, 'cyl', M(T(*(bx + [0, 0.395, 0])), S(0.36, 0.01, 0.36)), PUKE, spec=0.5))
    lean = 0.55 + 0.12*math.sin(t*7) if crumble == 0 else 0.3
    head = roman(r, I, (X + 0.05, 0, 0.35), math.pi/2, t, lean=lean, rock=0.06, arms='belly')
    # red X
    if x_amt > 0:
        u = eob(x_amt)
        for sg in (-1, 1):
            I.append(it(r, 'box', M(T(X + 0.3, 1.3, 1.2), R((0, 0, 1), sg*0.785), S(2.6*u + 0.01, 0.22, 0.1)), (0.92, 0.1, 0.08), emis=0.4))
    return head

def book(r, I, t, open_u, X=XB, z=0.0, s_=1.0, yaw=0.0, col=(0.2, 0.35, 0.3), flip=True):
    Bm = M(T(X, 0, z), R((0, 1, 0), yaw), S(s_))
    I.append(it(r, 'box', M(Bm, T(0, 0.03, 0), S(1.2, 0.06, 1.6)), col, spec=0.3))
    I.append(it(r, 'box', M(Bm, T(0, 0.12, 0), S(1.12, 0.14, 1.52)), (0.95, 0.92, 0.82)))
    a = math.pi*0.92*open_u
    I.append(it(r, 'box', M(Bm, T(-0.6, 0.21, 0), R((0, 0, 1), a), T(0.6, 0, 0), S(1.2, 0.05, 1.6)), col, spec=0.3))
    I.append(it(r, 'box', M(Bm, T(-0.6, 0.215, 0), R((0, 0, 1), a), T(0.6, 0.03, 0), S(0.3, 0.01, 0.5)), GOLD, emis=0.2))
    if flip and open_u > 0.9:
        for k in range(3):
            ph = (t*1.6 + k/3) % 1.0
            I.append(it(r, 'box', M(Bm, T(-0.0, 0.2, 0), R((0, 0, 1), math.pi*ph*0.9), T(0.55, 0, 0), S(1.1, 0.005, 1.5)), (0.98, 0.96, 0.9)))

def book_scene(r, I, t, many=0.0):
    X = XB
    I.append(it(r, 'box', M(T(X, -0.3, 0), S(8, 0.6, 6)), (0.35, 0.22, 0.12), spec=0.3))
    I.append(it(r, 'cyl', M(T(X + 1.6, 0, -1.2), S(0.08, 0.8, 0.08)), (0.9, 0.85, 0.7)))
    fl = 0.85 + 0.15*math.sin(t*21)
    I.append(it(r, 'sph', M(T(X + 1.6, 0.9, -1.2), S(0.06, 0.12*fl, 0.06)), (1.0, 0.65, 0.2), emis=1.0, noshadow=True))
    ou = ease(ss(T_1923 - 0.1, T_1923 + 0.5, t)) if base(shot_of(t)[1]) == 'novel' else 1.0
    book(r, I, t, ou)
    if many > 0:
        rng = np.random.default_rng(5)
        for k in range(14):
            u = eob(ss(T_MYTH + k*0.07, T_MYTH + k*0.07 + 0.3, t))
            if u <= 0.001: continue
            ang = k*2.4; rad = 1.8 + 0.25*k
            book(r, I, t, 0.0, X=X + rad*math.cos(ang), z=-0.5 + rad*math.sin(ang)*0.6, s_=0.55*u, yaw=ang,
                 col=tuple(rng.uniform(0.15, 0.6, 3)), flip=False)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    if bn in ('hook', 'fof', 'end', 'wait'):
        room(r, I, t); return I
    if bn == 'never':
        room(r, I, t, x_amt=ss(T_NEVER - 0.1, T_NEVER + 0.25, t)); return I
    if bn == 'verdict':
        room(r, I, t, x_amt=ss(T_FAKE - 0.1, T_FAKE + 0.25, t)); return I
    if bn in ('novel', 'stuck'):
        book_scene(r, I, t, many=1.0 if bn == 'stuck' else 0.0); return I
    amph(r, I, t)
    if bn == 'gross':
        # glowing check over the tunnel mouth
        u = eob(ss(T_INNOC - 0.1, T_INNOC + 0.3, t))
        p = mouth_pos(0) + np.array([-0.3, 1.6, 0])
        pass
    return I

# ---- crowd particles ----
RNG = np.random.default_rng(11)
NSEAT = 1400
SEAT_K = RNG.integers(1, NT, NSEAT); SEAT_A = RNG.random(NSEAT)*2*math.pi; SEAT_TH = RNG.random(NSEAT)
SEAT_C = np.array([(0.95, 0.93, 0.86), (0.75, 0.2, 0.15), (0.3, 0.4, 0.75), (0.85, 0.65, 0.3), (0.5, 0.6, 0.3)])[RNG.integers(0, 5, NSEAT)]
MOUTH_A = np.array([i*2*math.pi/NSEG for i in MOUTH_I])
def leave_u(t):  # 0 = full stadium, 1 = empty
    return ss(T_ENDED - 0.2, en(7), t)
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    if bn in ('name', 'tunnel', 'crowd', 'spew', 'gross'):
        lu = leave_u(t)
        for j in range(NSEAT):
            kk = SEAT_K[j]; rx, rz = ell(kk); ang = SEAT_A[j]
            # nearest mouth
            dm = (MOUTH_A - ang + math.pi) % (2*math.pi) - math.pi; m = np.argmin(np.abs(dm))
            th = SEAT_TH[j]
            w = cl((lu - th*0.85)/0.15)   # this person's walk progress
            if w >= 1: continue
            ang2 = ang + dm[m]*ease(w)
            kf = kk + (3 - kk)*ease(w)
            rx2, rz2 = 7.5 + kf*0.9, 5.5 + kf*0.9
            y = top(kk)*(1 - ease(w)) + (top(3) - 0.5)*ease(w) + 0.1 + 0.04*math.sin(t*12 + j)
            out.append([rx2*math.cos(ang2) - 0.2*math.cos(ang2), y, rz2*math.sin(ang2) - 0.2*math.sin(ang2), 0.11, *SEAT_C[j]])
    if bn in ('spew', 'name') or (bn == 'gross'):
        # people gushing out of the ground arches (exaggerated in 'spew')
        boost = 1.0 + 2.5*ss(T_SPEW - 0.1, T_SPEW + 0.2, t)*(1 - ss(T_SPEW + 0.9, T_SPEW + 1.6, t)) if bn == 'spew' else 0.6
        if bn == 'name': boost = 0.0
        if boost > 0:
            for j in range(900):
                sd = RNG_P[j]
                ai = (j % 12 + 0.5)*2*math.pi/12
                u = (t*0.45 + sd[0]) % 1.0
                dirv = np.array([math.cos(ai), 0, math.sin(ai)])
                base_p = np.array([OUT_RX*math.cos(ai), 0, OUT_RZ*math.sin(ai)])
                dist = u*9*(0.7 + 0.6*sd[1])*(0.6 + 0.4*boost)
                hgt = 0.15 + (boost - 1)*1.6*u*(1 - u)*4*sd[2]
                side = (sd[3] - 0.5)*1.4*(1 + u)
                perp = np.array([-dirv[2], 0, dirv[0]])
                p = base_p + dirv*dist + perp*side + np.array([0, hgt, 0])
                c = SEAT_C[j]
                out.append([p[0], p[1], p[2], 0.2, *c])
    if bn in ('hook', 'end') or (bn == 'wait' and t > T_PUKE):
        # cartoon puke arc (exaggerated, comic)
        head = np.array([XR + 0.87, 1.3, 0.37])
        for j in range(160):
            sd = RNG_P[1000 + j]
            u = (t*1.8 + sd[0]) % 1.0
            v0 = np.array([0.15 + 0.45*sd[1], 0.3 + 0.8*sd[2], (sd[3] - 0.5)*0.7])
            s6 = u*0.65
            p = head + v0*s6 + np.array([0, -4.0*s6**2, 0])
            p[1] = max(p[1], 0.41)
            out.append([p[0], p[1], p[2], 0.03 + 0.03*sd[4], 0.55, 0.78, 0.18])
    if bn == 'verdict':
        for j in range(120):
            sd = RNG_P[1300 + j]
            u = cl((t - T_FAKE)*1.2)
            p = np.array([XR - 3 + sd[0]*6, 3.2 - u*u*4*sd[1] - 0.2, -1.3 + sd[2]*0.4])
            if p[1] > 0: out.append([p[0], p[1], p[2], 0.05 + 0.05*sd[3], 0.85, 0.3, 0.25])
    if bn in ('novel', 'stuck'):
        for j in range(60):
            sd = RNG_P[1500 + j]
            x = XB + (sd[0] - 0.5)*4 + 0.1*math.sin(t*0.5 + sd[3]*6); y = 0.3 + sd[1]*2.0; z = (sd[2] - 0.5)*2
            out.append([x, y, z, 0.012, 1.0, 0.85, 0.6])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')
RNG_P = np.random.default_rng(13).random((2000, 5))

def arrows(t): return []

def anchors(t):
    return dict(mouth=mouth_pos(0) + np.array([-0.4, 0.2, 0]), book=np.array([XB, 0.3, 0.0]), basin=np.array([XR + 0.75, 0.45, 0.45]),
                arch=np.array([OUT_RX*math.cos(0.26), 1.2, OUT_RZ*math.sin(0.26)]))

IMPACTS = sorted([(0.2, 1.0), (T_THROW, 0.8), (T_FACT, 0.9), (T_VOM, 1.0), (T_NEVER, 0.9), (T_TUNNEL, 1.0), (T_SEATS, 0.6),
                  (T_CROWDS, 0.8), (T_SPEW, 1.0), (T_GROSS, 0.6), (T_INNOC, 0.8), (T_PUKE, 0.7), (T_1923, 1.0), (T_MYTH, 0.7),
                  (T_FAKE, 1.0), (T_BELIEVE, 0.6)])
GLITCH = [T_NEVER, T_WAIT, T_STUCK]

C = {
 'hook': [((XR + 2.5, 1.5, 3.2), (XR + 0.5, 0.95, 0.35), 52), ((XR + 2.2, 1.45, 2.8), (XR + 0.5, 0.95, 0.35), 48)],
 'hook2': [((XR + 0.9, 0.7, 2.1), (XR + 0.6, 0.8, 0.4), 44), ((XR + 0.8, 0.65, 1.8), (XR + 0.6, 0.8, 0.4), 40)],
 'fof': [((XR - 1.0, 1.9, 4.6), (XR - 0.2, 1.0, 0), 50), ((XR - 0.6, 1.8, 4.0), (XR - 0.1, 1.0, 0), 48)],
 'fof2': [((XR + 2.6, 1.1, 2.4), (XR + 0.3, 1.0, 0.2), 46), ((XR + 2.3, 1.0, 2.1), (XR + 0.3, 1.0, 0.2), 42)],
 'name': [((30, 14, 30), (0, 3, 0), 52), ((24, 10, 25), (0, 3, 0), 50)],
 'name2': [((OUT_RX*math.cos(0.26) + 6, 2.5, OUT_RZ*math.sin(0.26) + 5), (OUT_RX*math.cos(0.26), 2.5, OUT_RZ*math.sin(0.26)), 50),
           ((OUT_RX*math.cos(0.26) + 4.5, 2.0, OUT_RZ*math.sin(0.26) + 3.8), (OUT_RX*math.cos(0.26), 2.4, OUT_RZ*math.sin(0.26)), 46)],
 'never': [((XR + 0.3, 1.6, 4.8), (XR + 0.2, 1.1, 0), 50), ((XR + 0.3, 1.5, 4.3), (XR + 0.2, 1.1, 0), 46)],
 'never2': [((XR + 1.8, 1.2, 3.2), (XR + 0.4, 1.0, 0.3), 46), ((XR + 1.6, 1.1, 2.9), (XR + 0.4, 1.0, 0.3), 42)],
 'tunnel': [((-4.0, 3.0, 0.6), (9.6, 1.3, 0), 38), ((-1.0, 2.6, 0.4), (9.6, 1.3, 0), 30)],
 'tunnel2': [((0, 26, 17), (0, 0, 0), 50), ((4, 22, 15), (0, 0, 0), 50)],
 'crowd': [((-8.0, 9.0, 9.0), (4, 1.5, -1), 48), ((-6.5, 8.0, 7.5), (5, 1.5, -1), 46)],
 'crowd2': [((3.0, 3.6, 3.0), (9.6, 1.4, 0), 44), ((4.0, 3.0, 2.2), (9.6, 1.4, 0), 38)],
 'spew': [((25, 4.5, 27), (9, 1.8, 9), 48), ((22, 4, 24), (9, 1.8, 9), 46)],
 'spew2': [((34, 12, 14), (10, 2, 2), 50), ((30, 9, 12), (10, 2, 2), 54)],
 'gross': [((1.5, 3.2, 3.5), (9.6, 1.4, 0), 42), ((2.5, 2.9, 2.8), (9.6, 1.4, 0), 38)],
 'gross2': [((5.0, 2.3, 1.6), (9.6, 1.6, 0), 40), ((5.6, 2.2, 1.2), (9.6, 1.6, 0), 36)],
 'wait': [((XR + 3.2, 1.2, 2.0), (XR + 0.3, 1.0, 0.2), 44), ((XR + 2.8, 1.1, 1.8), (XR + 0.3, 1.0, 0.2), 40)],
 'wait2': [((XR + 2.2, 0.9, 2.4), (XR + 0.7, 0.7, 0.4), 46), ((XR + 2.0, 0.85, 2.1), (XR + 0.7, 0.7, 0.4), 42)],
 'novel': [((XB + 0.6, 4.6, 3.6), (XB, 0.2, 0), 46), ((XB + 0.5, 4.2, 3.2), (XB, 0.2, 0), 44)],
 'novel2': [((XB - 2.8, 2.4, 3.0), (XB, 0.3, 0), 44), ((XB - 2.4, 2.1, 2.6), (XB, 0.3, 0), 42)],
 'stuck': [((XB + 0.5, 3.0, 4.5), (XB, 0.2, -0.5), 46), ((XB + 0.5, 5.5, 7.0), (XB, 0.2, -0.5), 52)],
 'verdict': [((XR - 0.2, 1.7, 5.0), (XR + 0.1, 1.2, 0), 50), ((XR - 0.1, 1.6, 4.4), (XR + 0.1, 1.2, 0), 46)],
 'end': [((XR + 3.0, 1.6, 3.8), (XR + 0.4, 1.0, 0.3), 52), ((XR + 2.5, 1.5, 3.3), (XR + 0.5, 0.95, 0.35), 52)],
 'end2': [((XR + 2.4, 1.5, 3.1), (XR + 0.5, 0.95, 0.35), 52), ((XR + 2.5, 1.5, 3.2), (XR + 0.5, 0.95, 0.35), 52)],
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
