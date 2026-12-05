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

SENT_NAMES = ['hook', 'dig', 'nohorns', 'iron', 'wait', 'opera', 'costume', 'stuck', 'verdict', 'fight', 'end']
EXTRA = [('hook2', wt(0, 'fact') - 0.06), ('dig2', wt(1, 'ships') - 0.06), ('nohorns2', wt(2, 'helmet') - 0.06),
         ('iron2', wt(3, 'a', occ=0) - 0.06), ('wait2', wt(4, 'where') - 0.06), ('opera2', wt(5, 'in') - 0.06),
         ('costume2', wt(6, 'put') - 0.06), ('stuck2', wt(7, 'for') - 0.06), ('fight2', wt(9, 'horns') - 0.06),
         ('end2', wt(10, 'someone') - 0.06)]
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

T_FACT = wt(0, 'fact'); T_FAKE0 = wt(0, 'fake'); T_SWORD = wt(1, 'swords'); T_SHIP = wt(1, 'ships'); T_SHIELD = wt(1, 'shields')
T_NOT = wt(2, 'not'); T_HORNS2 = wt(2, 'horns'); T_ONLY = wt(3, 'only'); T_PLAIN = wt(3, 'plain'); T_CAP = wt(3, 'cap')
T_WAIT = wt(4, 'wait'); T_WHERE = wt(4, 'where'); T_OPERA = wt(5, 'opera'); T_1870 = wt(5, '1870s'); T_COST = wt(6, 'costume')
T_PUT = wt(6, 'put'); T_HEROES = wt(6, 'heroes'); T_STUCK = wt(7, 'stuck'); T_150 = wt(7, '150'); T_VERDICT = wt(8, 'verdict')
T_FAKE = wt(8, 'fake'); T_FIGHT = wt(9, 'fight'); T_WAY = wt(9, 'way'); T_SEND = wt(10, 'send')
T_BALL = T_FAKE                     # breakdown drops into the verdict

IRON = (0.42, 0.43, 0.46); HORN = (0.93, 0.88, 0.74); SKIN = (0.93, 0.78, 0.65); WOODC = (0.45, 0.28, 0.15)
BG = (0.80, 0.86, 0.93)
SETS = dict(ship=0.0, dig=30.0, museum=60.0, stage=90.0, fight=-40.0)
def set_of(n):
    b = base(n)
    return {'hook': 'ship', 'end': 'ship', 'dig': 'dig', 'nohorns': 'museum', 'iron': 'museum', 'wait': 'museum', 'verdict': 'museum',
            'opera': 'stage', 'costume': 'stage', 'stuck': 'stage', 'fight': 'fight'}[b]
def BG_FOR(t):
    s_ = set_of(shot_of(t)[1])
    return {'stage': (0.10, 0.06, 0.08), 'museum': (0.20, 0.22, 0.28)}.get(s_, BG)
def SHADOW_FOR(n, t): return ((SETS[set_of(n)], 1.0, 0), 6)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(32)); r.mesh('sph', g.sphere(18, 28)); r.mesh('ico', g.icosphere())
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ell', g.superellipsoid(1, 1, 16, 28))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def align(u):
    u = np.asarray(u, float); u = u/(np.linalg.norm(u) + 1e-9)
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax)
    ang = math.atan2(s_, np.dot(y, u))
    return R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float); L = np.linalg.norm(p1 - p0) + 1e-9
    return M(T(*p0), align(p1 - p0), S(r, L, r))

def helmet(r, I, c, sc_=1.0, horns=0.0, horn_off=None, glow=0.0, tilt=0.0):
    """c = head centre. horns 0..1 grows the horns; horn_off = per-side offset vector (falling horns)"""
    c = np.asarray(c, float)
    Hm = M(T(*c), R((0, 0, 1), tilt), S(sc_))
    I.append(it(r, 'sph', M(Hm, T(0, 0.05, 0), S(0.215, 0.19, 0.215)), IRON, spec=0.9, shin=60, emis=glow))
    I.append(it(r, 'box', M(Hm, T(0, -0.02, 0.205), S(0.035, 0.2, 0.03)), IRON, spec=0.9, shin=60))
    I.append(it(r, 'cyl', M(Hm, T(0, 0.0, 0), S(0.222, 0.035, 0.222)), (0.35, 0.36, 0.38), spec=0.8))
    if horns > 0.01:
        for side in (-1, 1):
            off = np.zeros(3) if horn_off is None else np.asarray(horn_off[side], float)
            pts = []
            for k in range(7):
                a = k/6*1.3*horns
                p = np.array([side*(0.2 + 0.32*math.sin(a)*0.9), 0.08 + 0.32*(1 - math.cos(a))*1.0 + 0.25*a*0.4, 0.0])
                pts.append(p)
            for k in range(6):
                p0 = (Hm @ np.append(pts[k], 1))[:3] + off; p1 = (Hm @ np.append(pts[k+1], 1))[:3] + off
                rr = sc_*(0.055 - k*0.007)
                I.append(it(r, 'cyl', seg(p0, p1, max(0.012, rr)), HORN, spec=0.5, shin=40))
                I.append(it(r, 'sph', M(T(*p1), S(max(0.012, rr))), HORN, spec=0.5))

def person(r, I, p, col, sc_=1.0, lean=0.0, helm=None, beard=True):
    Pm = M(T(*p), R((1, 0, 0), lean), S(sc_))
    I.append(it(r, 'rb', M(Pm, T(0, 0.55, 0), S(0.24, 0.55, 0.17)), col, spec=0.2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.19)), SKIN, spec=0.2))
    if beard: I.append(it(r, 'ell', M(Pm, T(0, 1.2, 0.1), S(0.15, 0.14, 0.1)), (0.75, 0.45, 0.2), spec=0.1))
    head = (Pm @ np.array([0, 1.36, 0, 1.0]))[:3]
    if helm is not None: helmet(r, I, head, sc_=sc_, **helm)
    return head

RNG = np.random.default_rng(11)
WAVES = [(RNG.uniform(-12, 12), RNG.uniform(-14, 6), RNG.uniform(0, 6)) for _ in range(60)]

def ship_set(r, I, t):
    X = SETS['ship']
    I.append(it(r, 'box', M(T(X, -0.3, 0), S(60, 0.6, 60)), (0.16, 0.38, 0.55), spec=0.6, shin=60))
    for (wx, wz, ph) in WAVES:
        I.append(it(r, 'ell', M(T(X + wx, 0.02 + 0.05*math.sin(t*2 + ph), wz), S(0.8, 0.06, 0.25)), (0.75, 0.88, 0.95), spec=0.6))
    rock = 0.04*math.sin(t*1.6)
    Sm = M(T(X, 0.15 + 0.06*math.sin(t*1.3), 0), R((0, 0, 1), rock))
    I.append(it(r, 'rb', M(Sm, S(0.9, 0.35, 3.2)), WOODC, spec=0.3))
    I.append(it(r, 'box', M(Sm, T(0, 0.3, 0), S(1.5, 0.08, 5.6)), (0.55, 0.36, 0.2)))
    for sgn in (-1, 1):   # curled prow + stern
        I.append(it(r, 'cyl', M(Sm, T(0, 0.3, sgn*2.9), R((1, 0, 0), sgn*0.5), S(0.12, 1.3, 0.12)), WOODC))
    for k in range(-3, 4):   # shields on the rail
        I.append(it(r, 'cyl', M(Sm, T(0.78, 0.45, k*0.6), R((0, 0, 1), math.pi/2), S(0.22, 0.04, 0.22)), [(0.85, 0.2, 0.15), (0.95, 0.85, 0.3)][k % 2]))
    I.append(it(r, 'cyl', M(Sm, T(0, 0.3, -0.6), S(0.07, 3.4, 0.07)), WOODC))
    for k in range(5):
        I.append(it(r, 'box', M(Sm, T(0, 1.6 + k*0.35, -0.65), R((0, 1, 0), 0.25), S(2.3, 0.35, 0.04)), [(0.85, 0.2, 0.18), (0.95, 0.93, 0.88)][k % 2], spec=0.1))
    return Sm

def dig_set(r, I, t):
    X = SETS['dig']
    I.append(it(r, 'box', M(T(X, -0.5, 0), S(40, 1.0, 40)), (0.55, 0.42, 0.28), spec=0.05))
    I.append(it(r, 'box', M(T(X, -0.02, 0), S(5.0, 0.06, 3.0)), (0.30, 0.22, 0.14)))
    for k in range(8):   # string grid
        I.append(it(r, 'box', M(T(X - 2.5 + k*0.7, 0.03, 0), S(0.02, 0.02, 3.0)), (0.95, 0.95, 0.9)))
    def rise(tk): return -0.6 + 0.65*eob((t - tk + 0.45)/0.4)
    k, n, a, b = shot_of(t)
    # sword
    y = rise(T_SWORD); I.append(it(r, 'box', M(T(X - 0.75, 0.12 + y, 0.3), R((0, 1, 0), 0.4), S(0.09, 0.03, 1.3)), (0.75, 0.76, 0.8), spec=1.0, shin=80))
    I.append(it(r, 'box', M(T(X - 0.75 + 0.25*math.sin(0.4), 0.13 + y, 0.3 + 0.62), R((0, 1, 0), 0.4), S(0.35, 0.05, 0.06)), (0.6, 0.45, 0.2), spec=0.6))
    # ship (mini model)
    y = rise(T_SHIP); I.append(it(r, 'rb', M(T(X + 0.05, 0.18 + y, -0.7), S(0.3, 0.14, 0.9)), WOODC, spec=0.3))
    I.append(it(r, 'cyl', M(T(X + 0.05, 0.2 + y, -0.7), S(0.03, 0.9, 0.03)), WOODC))
    I.append(it(r, 'box', M(T(X + 0.05, 0.7 + y, -0.7), S(0.7, 0.4, 0.03)), (0.85, 0.2, 0.18)))
    # shield
    y = rise(T_SHIELD); I.append(it(r, 'cyl', M(T(X + 0.8, 0.4 + y, 0.4), R((1, 0, 0), 1.1), S(0.34, 0.05, 0.34)), (0.9, 0.75, 0.3), spec=0.3))
    I.append(it(r, 'sph', M(T(X + 0.8, 0.45 + y, 0.43), S(0.1)), IRON, spec=0.9))
    # a few excavated stones
    for kk in range(10):
        I.append(it(r, 'ico', M(T(X - 2.2 + kk*0.5, 0.0, -1.2 + (kk % 3)*0.9), S(0.08 + 0.03*(kk % 2))), (0.6, 0.58, 0.55)))

def museum_set(r, I, t):
    X = SETS['museum']
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.25, 0.25, 0.28), spec=0.4, shin=60))
    I.append(it(r, 'box', M(T(X, 3, -2.5), S(30, 6, 0.2)), (0.32, 0.30, 0.36)))
    # three pedestals; the centre one holds the real helmet
    for j, dx in enumerate((-1.6, 0.0, 1.6)):
        I.append(it(r, 'box', M(T(X + dx, 0.5, 0), S(0.7, 1.0, 0.7)), (0.85, 0.84, 0.8), spec=0.2))
        I.append(it(r, 'box', M(T(X + dx, 1.38, 0), S(0.66, 0.75, 0.66)), (0.85, 0.92, 1.0), alpha=0.18, fres=0.4, order=2, center=(X + dx, 1.4, 0)))
        I.append(it(r, 'cone' if False else 'cyl', M(T(X + dx, 2.9, 0), S(0.25, 0.05, 0.25)), (1.0, 0.95, 0.8), emis=1.0))
    # side cases: horned helmets that vanish ("not one")
    van = 1 - ss(T_NOT, T_NOT + 0.35, t) if bn == 'nohorns' else (0.0 if bn in ('iron', 'wait', 'verdict') else 1.0)
    if van > 0.02:
        for dx in (-1.6, 1.6):
            helmet(r, I, (X + dx, 1.2 + 0.1*(1 - van), 0), sc_=1.2*van, horns=1.0)
    # centre: real plain helmet (Gjermundbu-like rounded iron cap with eye guard)
    hc = np.array([X, 1.2, 0])
    horns = 0.0; hoff = None; glow = 0.0; tilt = 0.0
    if bn == 'wait':
        horns = eob((t - T_WHERE)/0.35) if n == 'wait2' else 0.0
        tilt = 0.12*math.sin((t - a)*10)*ss(a, a + 0.3, t)
    if bn == 'verdict':
        horns = 1.0
        u = ss(T_FAKE, T_FAKE + 0.5, t)
        hoff = {-1: np.array([-0.6*u, -1.2*u*u, 0.3*u]), 1: np.array([0.6*u, -1.2*u*u, 0.3*u])}
    if bn == 'iron' and n == 'iron2': glow = 0.15*ss(T_PLAIN, T_PLAIN + 0.3, t)
    # spectacle eye guard
    helmet(r, I, hc, sc_=1.25, horns=horns, horn_off=hoff, glow=glow, tilt=tilt)
    for sgn in (-1, 1):
        I.append(it(r, 'cyl', M(T(X + sgn*0.1, 1.17, 0.24), R((1, 0, 0), math.pi/2), S(0.085, 0.02, 0.07)), (0.3, 0.3, 0.32), spec=0.9))
    I.append(it(r, 'ell', M(T(X, 0.97, 0), S(0.17, 0.12, 0.17)), (0.6, 0.6, 0.62)))  # stand

def stage_set(r, I, t):
    X = SETS['stage']
    k, n, a, b = shot_of(t); bn = base(n)
    I.append(it(r, 'box', M(T(X, -0.05, 2), S(30, 0.1, 30)), (0.15, 0.08, 0.06)))
    I.append(it(r, 'box', M(T(X, 0.3, 0), S(7, 0.6, 4)), (0.55, 0.36, 0.2), spec=0.3))
    for sgn in (-1, 1):
        for k_ in range(6):
            I.append(it(r, 'cyl', M(T(X + sgn*(3.0 - k_*0.18), 0.6, -1.6 + k_*0.05), S(0.16, 4.5, 0.16)), (0.65, 0.07, 0.1), spec=0.3))
    I.append(it(r, 'box', M(T(X, 4.6, -1.5), S(7, 0.9, 0.3)), (0.65, 0.07, 0.1)))
    I.append(it(r, 'box', M(T(X, 2.5, -2.0), S(7, 4.5, 0.1)), (0.22, 0.28, 0.4)))   # painted backdrop
    for k_ in range(4):
        I.append(it(r, 'ico', M(T(X - 2 + k_*1.3, 3.6 - (k_ % 2)*0.4, -1.9), S(0.25)), (0.9, 0.9, 0.8), emis=0.6))
    # spotlight pool
    I.append(it(r, 'cyl', M(T(X, 0.61, 0.2), S(1.3, 0.01, 1.3)), (1.0, 0.9, 0.6), emis=0.6, alpha=0.5, order=1, center=(X, 0.6, 0.2)))
    hn = 1.0
    if bn == 'opera': hn = 0.0
    if bn == 'costume': hn = eob((t - T_PUT)/0.35) if n == 'costume2' else 0.0
    if bn == 'stuck':
        # copies multiply across the years
        nn = 3 + int(cl((t - T_STUCK)/0.25, 0, 6))
        for j in range(nn):
            px = X - 3.0 + j*0.75 if j >= 3 else X + (j - 1)*1.0
            pz = 0.7 if j < 3 else 1.6
            sc0 = eob((t - (T_STUCK + (j - 3)*0.25))/0.25) if j >= 3 else 1.0
            if sc0 > 0.02:
                person(r, I, (px, 0.6 if j < 3 else 0.0, pz), [(0.3, 0.35, 0.6), (0.55, 0.25, 0.2), (0.25, 0.45, 0.3)][j % 3], sc_=0.9*sc0, helm=dict(horns=1.0))
        return
    for j, dx in enumerate((-1.0, 0.0, 1.0)):
        sway = 0.05*math.sin(t*3 + j)
        person(r, I, (X + dx, 0.6, 0.3), [(0.3, 0.35, 0.6), (0.55, 0.25, 0.2), (0.25, 0.45, 0.3)][j], sc_=1.0, lean=sway, helm=dict(horns=hn if j == 1 or bn != 'costume' else hn))
    if bn == 'opera':
        # music notes floating
        for k_ in range(5):
            y = 1.9 + ((t*0.8 + k_*0.4) % 1.8)
            I.append(it(r, 'sph', M(T(X - 0.5 + k_*0.25, y, 0.4), S(0.06, 0.05, 0.03)), (1, 0.95, 0.6), emis=0.7))

def fight_set(r, I, t):
    X = SETS['fight']
    k, n, a, b = shot_of(t)
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 30)), (0.45, 0.55, 0.3)))
    for kk in range(14):
        I.append(it(r, 'cone' if False else 'ico', M(T(X - 6 + kk*0.9, 0.2, -3 - (kk % 3)), S(0.4)), (0.35, 0.48, 0.25)))
    u = ss(T_WAY - 0.4, T_WAY + 0.1, t) if n == 'fight2' else 0.0
    # attacker grabs the horn and yanks
    p2 = np.array([X + 0.75, 0, 0.1])
    person(r, I, p2, (0.3, 0.45, 0.6), helm=dict(horns=0.0))
    tilt = 0.55*u
    head = person(r, I, (X - 0.35 + 0.25*u, 0, 0), (0.6, 0.25, 0.2), lean=0.0, helm=dict(horns=1.0, tilt=-tilt))
    # arm reaching to the horn tip
    horn_tip = head + np.array([0.5 - 0.05*u, 0.55 - 0.25*u, 0])
    sh_ = p2 + np.array([-0.15, 1.0, 0.05])
    reach = ss(T_FIGHT - 0.2, T_FIGHT + 0.4, t) if n == 'fight' else 1.0
    tip = sh_ + (horn_tip - sh_)*reach
    I.append(it(r, 'cyl', seg(sh_, tip, 0.06), (0.3, 0.45, 0.6)))
    I.append(it(r, 'sph', M(T(*tip), S(0.08)), SKIN))
    # shield + sword for the horned one
    I.append(it(r, 'cyl', M(T(X - 0.65 + 0.25*u, 0.75, 0.25), R((0, 0, 1), math.pi/2), R((0, 0, 1), 0), S(0.38, 0.04, 0.38)), (0.9, 0.75, 0.3)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t)
    I = []
    s_ = set_of(n)
    if s_ == 'ship':
        Sm = ship_set(r, I, t)
        p = (Sm @ np.array([0, 0.34, 1.6, 1.0]))[:3]
        person(r, I, p, (0.55, 0.25, 0.2), sc_=1.0, helm=dict(horns=1.0))
        p = (Sm @ np.array([0.3, 0.34, 0.6, 1.0]))[:3]
        person(r, I, p, (0.3, 0.35, 0.6), sc_=0.95, helm=dict(horns=1.0))
    elif s_ == 'dig': dig_set(r, I, t)
    elif s_ == 'museum': museum_set(r, I, t)
    elif s_ == 'stage': stage_set(r, I, t)
    else: fight_set(r, I, t)
    return I

PS = RNG.random((600, 5))
def particles(t):
    k, n, a, b = shot_of(t); out = []
    s_ = set_of(n)
    if s_ == 'ship':   # sea spray
        for kk in range(120):
            sd = PS[kk]; u = (t*0.9 + sd[0]) % 1
            out.append([SETS['ship'] + (sd[1] - 0.5)*2.4, 0.1 + u*0.9*sd[2], 3.0 - u*1.2 + (sd[3] - 0.5), 0.015, 0.9, 0.95, 1.0])
    if s_ == 'dig':     # dust puffs when objects rise
        for tk, x0 in ((T_SWORD, -0.75), (T_SHIP, 0.05), (T_SHIELD, 0.8)):
            d = t - tk
            if 0 < d < 0.8:
                for kk in range(50):
                    sd = PS[kk]; ang = sd[0]*6.28; rr = d*(0.6 + sd[1])
                    out.append([SETS['dig'] + x0 + math.cos(ang)*rr, 0.05 + d*sd[2]*0.8, math.sin(ang)*rr, 0.03*(1 - d/0.8), 0.7, 0.6, 0.45])
    if s_ == 'stage':   # dust in the spotlight
        for kk in range(80):
            sd = PS[kk]
            out.append([SETS['stage'] + (sd[0] - 0.5)*2.5, 0.7 + ((sd[1]*3 + t*0.15) % 3), (sd[2] - 0.3)*1.5, 0.01, 1.0, 0.95, 0.75])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []

def anchors(t):
    X = SETS
    return dict(helm=np.array([X['museum'], 1.45, 0.2]), horn=np.array([X['museum'] + 0.5, 1.8, 0]), sword=np.array([X['dig'] - 0.75, 0.15, 0.3]),
                ship=np.array([X['dig'] + 0.05, 0.7, -0.7]), shield=np.array([X['dig'] + 0.8, 0.45, 0.45]), singer=np.array([X['stage'], 2.2, 0.3]),
                hornf=np.array([X['fight'] + 0.2, 1.9, 0]))

IMPACTS = sorted([(0.2, 1.0), (T_FACT, 0.6), (T_SWORD, 0.5), (T_SHIP, 0.5), (T_SHIELD, 0.5), (T_NOT, 0.9), (T_PLAIN, 0.6), (T_WAIT, 0.8),
                  (T_1870, 0.6), (T_PUT + 0.1, 0.7), (T_150, 0.6), (T_FAKE, 1.0), (T_WAY, 0.8), (T_SEND, 0.5)])
GLITCH = [T_WAIT, T_NOT - 0.05, T_FAKE]

Xs, Xd, Xm, Xt, Xf = SETS['ship'], SETS['dig'], SETS['museum'], SETS['stage'], SETS['fight']
C = {
 'hook': [((Xs + 1.6, 2.0, 4.2), (Xs, 1.7, 1.4), 44), ((Xs + 1.0, 1.95, 3.4), (Xs, 1.75, 1.5), 40)],
 'hook2': [((Xs - 0.6, 2.0, 2.9), (Xs, 1.85, 1.6), 38), ((Xs - 0.5, 2.0, 2.6), (Xs, 1.9, 1.6), 36)],
 'dig': [((Xd - 0.4, 2.0, 2.6), (Xd - 0.6, 0.15, 0.3), 42), ((Xd - 0.5, 1.8, 2.3), (Xd - 0.6, 0.15, 0.3), 40)],
 'dig2': [((Xd + 0.2, 2.6, 3.4), (Xd + 0.1, 0.25, 0.0), 44), ((Xd + 0.3, 2.3, 3.0), (Xd + 0.2, 0.25, 0.0), 42)],
 'nohorns': [((Xm, 1.9, 5.2), (Xm, 1.3, 0), 44), ((Xm, 1.8, 4.6), (Xm, 1.3, 0), 42)],
 'nohorns2': [((Xm + 0.9, 1.6, 3.4), (Xm, 1.3, 0), 42), ((Xm + 0.7, 1.55, 3.0), (Xm, 1.3, 0), 40)],
 'iron': [((Xm - 0.8, 1.7, 2.6), (Xm, 1.25, 0), 42), ((Xm - 0.6, 1.6, 2.2), (Xm, 1.25, 0), 40)],
 'iron2': [((Xm + 0.4, 1.45, 2.2), (Xm, 1.2, 0), 42), ((Xm + 0.3, 1.4, 1.9), (Xm, 1.2, 0), 40)],
 'wait': [((Xm, 1.5, 2.2), (Xm, 1.3, 0), 44), ((Xm, 1.5, 2.0), (Xm, 1.3, 0), 42)],
 'wait2': [((Xm - 0.5, 1.7, 2.4), (Xm, 1.45, 0), 42), ((Xm - 0.4, 1.7, 2.2), (Xm, 1.45, 0), 40)],
 'opera': [((Xt, 2.2, 7.5), (Xt, 1.8, 0), 46), ((Xt, 2.0, 6.5), (Xt, 1.8, 0), 44)],
 'opera2': [((Xt + 2.0, 1.4, 4.4), (Xt, 1.9, 0), 44), ((Xt + 1.7, 1.4, 4.0), (Xt, 1.9, 0), 42)],
 'costume': [((Xt, 2.3, 3.4), (Xt, 1.9, 0.3), 40), ((Xt, 2.3, 3.0), (Xt, 1.95, 0.3), 38)],
 'costume2': [((Xt - 1.0, 2.2, 2.6), (Xt, 2.0, 0.3), 40), ((Xt - 0.8, 2.2, 2.3), (Xt, 2.0, 0.3), 38)],
 'stuck': [((Xt, 2.4, 6.5), (Xt, 1.4, 0.8), 46), ((Xt, 2.6, 7.5), (Xt, 1.4, 0.8), 50)],
 'stuck2': [((Xt + 3.0, 1.6, 5.6), (Xt - 0.5, 1.3, 1.0), 46), ((Xt + 2.6, 1.6, 5.0), (Xt - 0.5, 1.3, 1.0), 44)],
 'verdict': [((Xm, 1.5, 2.6), (Xm, 1.35, 0), 42), ((Xm, 1.5, 2.2), (Xm, 1.35, 0), 40)],
 'fight': [((Xf + 0.2, 1.8, 4.2), (Xf, 1.3, 0), 44), ((Xf + 0.2, 1.8, 3.6), (Xf, 1.4, 0), 42)],
 'fight2': [((Xf - 1.4, 1.9, 2.8), (Xf, 1.5, 0), 42), ((Xf - 1.2, 1.9, 2.5), (Xf, 1.55, 0), 40)],
 'end': [((Xs + 2.4, 2.4, 5.4), (Xs, 1.5, 1.0), 46), ((Xs + 2.0, 2.2, 4.8), (Xs, 1.6, 1.2), 46)],
 'end2': [((Xs + 1.8, 2.1, 4.6), (Xs, 1.65, 1.3), 44), ((Xs + 1.6, 2.0, 4.2), (Xs, 1.7, 1.4), 44)],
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
        if 0 <= d < 0.45: sh = max(sh, 0.04*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.015 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.015 + sh*math.sin(t*57), 0])
    return e, tg, f, n
