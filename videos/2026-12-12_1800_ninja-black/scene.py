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

SENT_NAMES = ['hook', 'origin', 'fof', 'real', 'stand', 'disg', 'blue', 'wait', 'right', 'nope', 'hands', 'plays', 'bro', 'end']
EXTRA = [('hook2', wt(0, 'never') - 0.06), ('origin2', wt(1, 'weird') - 0.06), ('fof2', wt(2, 'ninjas') - 0.06),
         ('real2', wt(3, 'spies') - 0.06), ('stand2', wt(4, 'even') - 0.06), ('disg2', wt(5, 'monks') - 0.06), ('disg3', wt(5, 'merchants') - 0.06),
         ('blue2', wt(6, 'dark') - 0.06), ('wait2', wt(7, 'movies') - 0.06), ('nope2', wt(9, 'old') - 0.06),
         ('hands2', wt(10, 'so') - 0.06), ('plays2', wt(11, 'surprise') - 0.06), ('bro2', wt(12, 'came') - 0.06),
         ('end2', wt(13, 'did') - 0.06)]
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

T_BLACK = wt(0, 'black'); T_WEIRD = wt(1, 'weird'); T_FACT = wt(2, 'fact'); T_HIDE = wt(2, 'hide'); T_SPIES = wt(3, 'spies')
T_REAL = wt(3, 'real'); T_STANDS = wt(4, 'stands'); T_NIGHT = wt(4, 'night'); T_FARM = wt(5, 'farmers'); T_MONK = wt(5, 'monks')
T_MERCH = wt(5, 'merchants'); T_DARK = wt(6, 'dark'); T_WAIT = wt(7, 'wait'); T_MOVIES = wt(7, 'movies'); T_RIGHT = wt(8, 'right')
T_NOPE = wt(9, 'nope'); T_THEATER = wt(9, 'theater'); T_STAGEH = wt(10, 'stagehands'); T_IGN = wt(10, 'ignored'); T_PLAYS = wt(11, 'plays')
T_SURP = wt(11, 'surprise'); T_BRO = wt(12, 'bro'); T_STAGE = wt(12, 'stage'); T_FAKE = wt(13, 'fake'); T_FOOL = wt(13, 'fool')
T_BALL = T_NOPE

XV, XD, XT, XS = 40.0, 80.0, -40.0, -80.0
NIGHTBG = (0.1, 0.12, 0.3); DAYBG = (0.72, 0.82, 0.9); THEABG = (0.08, 0.06, 0.05); SETBG = (0.15, 0.15, 0.18); DUSKBG = (0.14, 0.16, 0.38)
WOOD = (0.45, 0.3, 0.18); DKWOOD = (0.28, 0.18, 0.1); ROOF = (0.25, 0.27, 0.3); PLASTER = (0.9, 0.88, 0.8); SKIN = (0.9, 0.74, 0.6)
BLACK = (0.06, 0.06, 0.07); NAVY = (0.12, 0.16, 0.38); STRAW = (0.85, 0.72, 0.4); RED = (0.75, 0.1, 0.1)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('real', 'disg'): return 'village'
    if b in ('stand', 'blue'): return 'dusk'
    if b in ('wait', 'right'): return 'set'
    if b in ('nope', 'hands', 'plays', 'bro'): return 'theater'
    return 'night'
def BG_FOR(t): return {'night': NIGHTBG, 'village': DAYBG, 'dusk': DUSKBG, 'set': SETBG, 'theater': THEABG}[loc(t)]
def SHADOW_FOR(n, t):
    l = loc(t)
    c = {'night': 0.0, 'village': XV, 'dusk': XD, 'set': XS, 'theater': XT}[l]
    return ((c, 1.2, 0), 7.0)
FOG = (60.0, 260.0)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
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
def wp(Mx, p): v = Mx @ np.array([*p, 1.0], 'f4'); return v[:3]

def person(r, I, Pm, t, coat=(0.3, 0.3, 0.35), kind='plain', arms=0.0, jaw=0.0, crouch=0.0, pose=None, hat=None, pack=False, bowl=False):
    """kind: 'ninja' (hood + mask, coat colour = suit), 'plain'"""
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw + 0.35*crouch))
    legc = coat if kind == 'ninja' else (0.25, 0.22, 0.2)
    for sx in (-1, 1):
        knee = wp(Pm, (sx*0.12, 0.42 - 0.12*crouch, 0.18*crouch))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), knee, 0.07), legc))
        I.append(it(r, 'cyl', seg(knee, wp(Pm, (sx*0.1, 0.8 - 0.15*crouch, 0)), 0.07), legc))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05 - 0.15*crouch, 0), S(0.27, 0.4, 0.17)), coat, spec=0.25))
    hy = 1.64 - 0.15*crouch
    if kind == 'ninja':
        I.append(it(r, 'sph', M(Pm, T(0, hy, 0.0), S(0.17, 0.18, 0.17)), coat))
        I.append(it(r, 'box', M(Pm, T(0, hy + 0.03, 0.14), S(0.2, 0.06, 0.04)), SKIN))   # eye slit
        for ex in (-0.05, 0.05):
            I.append(it(r, 'sph', M(Pm, T(ex, hy + 0.03, 0.165), S(0.022)), (0.05, 0.05, 0.05)))
    else:
        I.append(it(r, 'sph', M(Pm, T(0, hy, 0.02), S(0.15)), SKIN))
        I.append(it(r, 'sph', M(Pm, T(0, hy + 0.06, -0.04), S(0.16, 0.12, 0.16)), (0.12, 0.1, 0.08)))
        for ex in (-0.05, 0.05):
            I.append(it(r, 'sph', M(Pm, T(ex, hy + 0.03, 0.15), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
        if jaw > 0.3:
            I.append(it(r, 'sph', M(Pm, T(0, hy - 0.07, 0.14), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    if hat == 'straw':   # wide straw hat (amigasa-like)
        I.append(it(r, 'cyl', M(Pm, T(0, hy + 0.14, 0), S(0.42, 0.03, 0.42)), STRAW))
        I.append(it(r, 'sph', M(Pm, T(0, hy + 0.16, 0), S(0.3, 0.14, 0.3)), STRAW))
    for sx in (-1, 1):
        if pose == 'star':
            hd = wp(Pm, (sx*0.75, 1.75, 0.1))
        elif pose == 'carry':
            hd = wp(Pm, (sx*0.15, 1.1, 0.35))
        elif bowl:
            hd = wp(Pm, (sx*0.12, 1.1, 0.33))
        else:
            up = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*up - 0.15*crouch, 0.15 + 0.2*crouch))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4 - 0.15*crouch, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), coat if kind == 'ninja' else SKIN))
    if pack:
        I.append(it(r, 'box', M(Pm, T(0, 1.15, -0.3), S(0.5, 0.6, 0.3)), (0.6, 0.45, 0.25)))
    if bowl:
        I.append(it(r, 'sph', M(Pm, T(0, 1.12, 0.38), S(0.14, 0.07, 0.14)), DKWOOD))

def house(r, I, X, Z, w=3.0, d=2.4, h=2.0, yaw=0.0):
    H_ = M(T(X, 0, Z), R((0, 1, 0), yaw))
    I.append(it(r, 'box', M(H_, T(0, h/2, 0), S(w, h, d)), PLASTER))
    for k in range(4):
        I.append(it(r, 'box', M(H_, T(-w/2 + w*k/3, h/2, d/2 + 0.02), S(0.1, h, 0.04)), DKWOOD))
    for sgn in (-1, 1):   # sloped roof
        I.append(it(r, 'box', M(H_, T(0, h + 0.45, sgn*d*0.28), R((1, 0, 0), -sgn*0.55), S(w + 0.6, 0.12, d*0.68)), ROOF))
    I.append(it(r, 'box', M(H_, T(0, h + 0.82, 0), S(w + 0.7, 0.14, 0.18)), ROOF))
def roof_top(X, Z, d=2.4, h=2.0): return (X, h + 0.88, Z)

def night(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(40, 0.1, 30)), (0.25, 0.27, 0.35), mat=5))
    house(r, I, -1.2, -2.5); house(r, I, 2.6, -3.2, w=3.4); house(r, I, -5.0, -5.0); house(r, I, 6.0, -6.5)
    I.append(it(r, 'sph', M(T(3.5, 8.0, -18), S(1.4)), (1.0, 0.97, 0.85), emis=1.0, noshadow=True))   # moon
    # the "movie" ninja runs along the roof ridge and leaps
    run = (t*1.2) % 1.0 if bn in ('hook', 'end') else 0.5
    x = -2.4 + 4.6*run
    jump = max(0.0, math.sin(math.pi*cl((run - 0.55)/0.4)))*0.9
    zr = -2.5 + (-0.7)*cl((run - 0.55)/0.4)
    lean = 0.9 if bn in ('hook', 'end') else 0.0
    P = M(T(x, 2.9 + jump, zr), R((0, 1, 0), 1.5708), R((1, 0, 0), 0.0))
    if bn in ('fof',):
        P = M(T(0.0, 2.9, -2.5))
    person(r, I, P, t*2, coat=BLACK, kind='ninja', crouch=0.6 if bn in ('hook', 'end') else 0.2, arms=lean, pose='star' if bn == 'origin' and t > T_WEIRD else None)

def village(r, I, t, bn):
    X = XV
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(40, 0.1, 30)), (0.55, 0.5, 0.38), mat=5))
    for k in range(6):   # rice paddies
        I.append(it(r, 'box', M(T(X - 7 + 2.8*k, 0.02, -6), S(2.5, 0.05, 3.0)), (0.35, 0.6, 0.3)))
    house(r, I, X - 3.0, -2.8); house(r, I, X + 3.2, -3.6, w=3.4)
    I.append(it(r, 'sph', M(T(X + 4, 9.0, -20), S(1.5)), (1.0, 0.95, 0.7), emis=1.0, noshadow=True))
    reveal = lambda tt: eob(ss(tt - 0.15, tt + 0.25, t))
    if bn == 'real':
        u = reveal(T_SPIES)
        person(r, I, M(T(X, 0, 0.5), S(max(0.01, u))), t, coat=NAVY, kind='ninja', crouch=0.3)
        return
    s1 = reveal(T_FARM); s2 = reveal(T_MONK); s3 = reveal(T_MERCH)
    if s1 > 0.01: person(r, I, M(T(X - 1.3, 0, 0.6), R((0, 1, 0), 0.3), S(s1)), t, coat=(0.45, 0.5, 0.35), hat='straw', arms=0.15)
    if s2 > 0.01: person(r, I, M(T(X, 0, 0.2), S(s2)), t, coat=(0.75, 0.45, 0.15), bowl=True)
    if s3 > 0.01: person(r, I, M(T(X + 1.3, 0, 0.6), R((0, 1, 0), -0.3), S(s3)), t, coat=(0.35, 0.3, 0.45), pack=True)
    # little hint: the farmer's hidden dark sleeve
    if s1 > 0.5: I.append(it(r, 'box', M(T(X - 1.3, 0.55, 0.95), R((0, 1, 0), 0.3), S(0.3, 0.05, 0.05)), NAVY))

def dusk(r, I, t, bn):
    X = XD
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(40, 0.1, 30)), (0.18, 0.2, 0.35), mat=5))
    I.append(it(r, 'box', M(T(X, 1.5, -1.5), S(8, 3.0, 0.4)), (0.17, 0.2, 0.42)))   # wall in moonlight
    I.append(it(r, 'sph', M(T(X - 2.5, 7.5, -15), S(1.0)), (1.0, 0.97, 0.85), emis=1.0, noshadow=True))
    bl = 1.0 if bn == 'stand' else 0.0
    if bn == 'stand':
        person(r, I, M(T(X - 0.6, 0, -0.9)), t, coat=BLACK, kind='ninja', arms=0.0)
        person(r, I, M(T(X + 0.6, 0, -0.9)), t, coat=NAVY, kind='ninja', arms=0.0)
    else:
        u = ease(ss(T_DARK - 0.2, T_DARK + 0.3, t))
        person(r, I, M(T(X + 0.6*(1 - u), 0, -0.9)), t, coat=NAVY, kind='ninja', crouch=0.3*u)

def movieset(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 20)), (0.25, 0.25, 0.27)))
    I.append(it(r, 'box', M(T(X, 3, -3.5), S(14, 6, 0.2)), (0.2, 0.2, 0.24)))
    # film camera on tripod, aimed at the actor
    CX, CZ = X + 1.4, 0.8
    for a in range(3):
        ang = a*2.1
        I.append(it(r, 'cyl', seg((CX + 0.5*math.cos(ang), 0, CZ + 0.5*math.sin(ang)), (CX, 1.3, CZ), 0.03), (0.15, 0.15, 0.15)))
    Cm = M(T(CX, 1.55, CZ), R((0, 1, 0), -2.4))
    I.append(it(r, 'box', M(Cm, S(0.45, 0.4, 0.7)), (0.1, 0.1, 0.12), spec=0.6))
    for dz in (-0.2, 0.2):
        I.append(it(r, 'cyl', M(Cm, T(0, 0.38, dz), R((0, 0, 1), 1.5708), S(0.2, 0.05, 0.2)), (0.12, 0.12, 0.14)))
    I.append(it(r, 'cyl', M(Cm, T(0, 0, 0.45), R((1, 0, 0), 1.5708), S(0.1, 0.22, 0.1)), (0.2, 0.2, 0.25), spec=1.0))
    # spotlight + ninja actor posing
    I.append(it(r, 'cyl', M(T(X - 0.8, 0.01, -1.2), S(1.2, 0.02, 1.2)), (0.95, 0.92, 0.7), emis=0.6))
    person(r, I, M(T(X - 0.8, 0, -1.2), R((0, 1, 0), 0.6)), t, coat=BLACK, kind='ninja', pose='star')
    jaw = 1.0 if bn == 'right' else 0.3
    person(r, I, M(T(X + 2.2, 0, 2.0), R((0, 1, 0), -2.39)), t, coat=(0.6, 0.3, 0.25), jaw=jaw)

def theater(r, I, t, bn):
    X = XT
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(30, 0.1, 20)), (0.12, 0.1, 0.08)))
    I.append(it(r, 'box', M(T(X, 0.5, -1.5), S(8, 1.0, 4)), (0.6, 0.45, 0.28), spec=0.4))   # stage
    I.append(it(r, 'box', M(T(X, 3.0, -3.4), S(8, 4.0, 0.15)), (0.85, 0.8, 0.65)))          # painted backdrop
    for k in range(3):   # painted pine trees / mountains
        I.append(it(r, 'sph', M(T(X - 2.5 + 2.5*k, 2.6, -3.3), S(0.9, 1.2, 0.05)), (0.25, 0.45, 0.3)))
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(X + sx*3.6, 2.8, -1.5), S(0.8, 4.6, 0.3)), RED))
    I.append(it(r, 'box', M(T(X, 5.0, -1.5), S(8, 0.6, 0.3)), RED))
    # actor (samurai-ish hero, plain clothes)
    person(r, I, M(T(X - 1.2, 1.0, -1.2), R((0, 1, 0), 0.4)), t, coat=(0.75, 0.6, 0.2), jaw=1.0 if bn == 'plays' and t > T_SURP else 0.0)
    # stagehand in black carrying a prop tree; in 'plays' he IS the ninja and pops up
    pop = eob(ss(T_SURP - 0.1, T_SURP + 0.25, t)) if bn in ('plays', 'bro') else 0.0
    if bn == 'bro': pop = 1.0
    slide = (t*0.4) % 1.0 if bn in ('hands', 'nope') else 0.0
    x = X + 1.8 - 1.0*slide - 0.8*pop
    if pop < 0.5:
        person(r, I, M(T(x, 1.0, -1.6), R((0, 1, 0), -1.2)), t, coat=BLACK, kind='ninja', crouch=0.5, pose='carry')
        I.append(it(r, 'cyl', M(T(x + 0.5, 1.9, -1.9), S(0.05, 1.0, 0.05)), DKWOOD))
        I.append(it(r, 'sph', M(T(x + 0.5, 2.6, -1.9), S(0.4, 0.55, 0.4)), (0.25, 0.5, 0.3)))
    else:
        person(r, I, M(T(x, 1.0 + 0.4*math.sin(math.pi*cl((t - T_SURP)/0.5)), -1.2), R((0, 1, 0), -0.6)), t, coat=BLACK, kind='ninja',
               pose='star')
    # audience heads in front
    for k in range(14):
        row = k // 7; col = k % 7
        bob = 0.04*math.sin(t*3 + k) + (0.08 if pop > 0.5 and t - T_SURP < 0.6 else 0)
        I.append(it(r, 'sph', M(T(X - 3.0 + col, 0.9 + 0.2*row + bob, 2.0 + 1.0*row), S(0.22)), (0.15, 0.12, 0.1)))
        I.append(it(r, 'rb', M(T(X - 3.0 + col, 0.45 + 0.2*row, 2.05 + 1.0*row), S(0.3, 0.45, 0.2)), (0.35 + 0.1*(k % 3), 0.25, 0.3)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'village': village(r, I, t, bn)
    elif l == 'dusk': dusk(r, I, t, bn)
    elif l == 'set': movieset(r, I, t, bn)
    elif l == 'theater': theater(r, I, t, bn)
    else: night(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((3000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l in ('night', 'dusk'):
        X = 0.0 if l == 'night' else XD
        for j in range(120):
            sd = RNG[j]; tw = 0.6 + 0.4*math.sin(t*5 + sd[3]*20)
            out.append([X - 25 + 50*sd[0], 5 + 14*sd[1], -20 - 3*sd[2], 0.06, tw, tw, tw*0.9])
    if l == 'theater' and bn in ('plays', 'bro') and t > T_SURP - 0.05:
        for j in range(50):   # confetti burst on the surprise
            sd = RNG[500 + j]; d = t - T_SURP
            p = (XT + 0.8 + (sd[0] - 0.5)*4*min(1, d*2), 2.0 + 2.5*sd[1]*min(1, d*2) - 1.2*d*d, -1.0 + sd[2])
            out.append([*p, 0.05, 1.0, 0.8*sd[3] + 0.2, 0.2 + 0.6*sd[4]])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(farmer=np.array([XV - 1.3, 2.0, 0.6]), monk=np.array([XV, 1.9, 0.2]), merchant=np.array([XV + 1.3, 2.0, 0.6]),
                hand=np.array([XT + 1.4, 2.2, -1.6]), black=np.array([XD - 0.6, 1.9, -0.9]))

IMPACTS = sorted([(0.2, 1.0), (T_BLACK, 0.9), (T_WEIRD, 0.8), (T_FACT, 0.7), (T_HIDE, 0.8), (T_SPIES, 0.9), (T_STANDS, 0.9),
                  (T_FARM, 0.6), (T_MONK, 0.6), (T_MERCH, 0.6), (T_DARK, 0.8), (T_MOVIES, 0.7), (T_RIGHT, 1.0), (T_NOPE, 1.0),
                  (T_THEATER, 0.8), (T_IGN, 0.7), (T_SURP, 1.0), (T_STAGE, 0.7), (T_FAKE, 1.0)])
GLITCH = [T_WEIRD, T_STANDS, T_WAIT, T_FAKE]

C = {
 'hook': [((1.5, 3.6, 4.6), (0.2, 3.2, -2.5), 56), ((1.3, 3.5, 4.0), (0.2, 3.3, -2.5), 52)],
 'hook2': [((-1.0, 3.0, 1.8), (0.8, 3.4, -2.6), 50), ((-0.8, 3.0, 1.5), (1.0, 3.4, -2.6), 46)],
 'origin': [((0.6, 2.6, 5.5), (0.2, 3.4, -2.5), 54), ((0.5, 2.6, 5.0), (0.2, 3.5, -2.5), 52)],
 'origin2': [((0.8, 3.6, 1.4), (0.2, 3.5, -2.5), 44), ((0.7, 3.6, 1.1), (0.2, 3.5, -2.5), 40)],
 'fof': [((0.0, 3.4, 3.2), (0.0, 3.6, -2.5), 50), ((0.0, 3.4, 2.8), (0.0, 3.6, -2.5), 48)],
 'fof2': [((1.2, 3.0, 1.6), (0.0, 3.6, -2.5), 46), ((1.1, 3.0, 1.3), (0.0, 3.6, -2.5), 42)],
 'real': [((XV + 0.3, 2.0, 5.5), (XV, 1.4, -1.0), 54), ((XV + 0.25, 1.9, 5.0), (XV, 1.4, -1.0), 52)],
 'real2': [((XV + 1.2, 1.3, 2.6), (XV, 1.2, 0.5), 48), ((XV + 1.1, 1.25, 2.3), (XV, 1.2, 0.5), 44)],
 'stand': [((XD, 1.6, 4.6), (XD, 1.3, -1.0), 52), ((XD, 1.55, 4.2), (XD, 1.3, -1.0), 50)],
 'stand2': [((XD - 1.6, 1.6, 2.6), (XD - 0.6, 1.4, -0.9), 46), ((XD - 1.5, 1.6, 2.3), (XD - 0.6, 1.4, -0.9), 42)],
 'disg': [((XV - 1.3, 1.9, 3.2), (XV - 1.3, 1.4, 0.6), 48), ((XV - 1.2, 1.85, 2.9), (XV - 1.3, 1.4, 0.6), 44)],
 'disg2': [((XV, 1.9, 3.0), (XV, 1.3, 0.2), 48), ((XV + 0.1, 1.85, 2.7), (XV, 1.3, 0.2), 44)],
 'disg3': [((XV + 0.2, 2.4, 6.0), (XV, 1.2, 0.4), 54), ((XV + 0.2, 2.3, 5.5), (XV, 1.2, 0.4), 52)],
 'blue': [((XD + 0.8, 1.7, 4.0), (XD + 0.4, 1.3, -1.0), 50), ((XD + 0.7, 1.65, 3.6), (XD + 0.4, 1.3, -1.0), 48)],
 'blue2': [((XD + 1.6, 1.4, 2.4), (XD + 0.2, 1.2, -0.9), 46), ((XD + 1.5, 1.35, 2.1), (XD + 0.1, 1.1, -0.9), 42)],
 'wait': [((XS - 2.8, 2.4, 5.6), (XS + 0.2, 1.2, -0.4), 56), ((XS - 2.6, 2.3, 5.1), (XS + 0.2, 1.2, -0.4), 54)],
 'wait2': [((XS + 0.0, 1.8, 2.8), (XS + 1.4, 1.5, 0.8), 46), ((XS + 0.1, 1.75, 2.5), (XS + 1.4, 1.5, 0.8), 42)],
 'right': [((XS + 1.5, 1.62, 1.25), (XS + 2.2, 1.55, 2.0), 44), ((XS + 1.55, 1.6, 1.3), (XS + 2.2, 1.55, 2.0), 40)],
 'nope': [((XT, 2.6, 7.5), (XT, 2.2, -1.5), 56), ((XT, 2.5, 6.8), (XT, 2.2, -1.5), 54)],
 'nope2': [((XT - 2.0, 2.0, 4.8), (XT, 2.4, -2.0), 54), ((XT - 1.8, 2.0, 4.4), (XT, 2.4, -2.0), 50)],
 'hands': [((XT + 2.6, 2.3, 3.4), (XT + 1.2, 1.8, -1.5), 50), ((XT + 2.4, 2.2, 3.1), (XT + 1.1, 1.8, -1.5), 46)],
 'hands2': [((XT + 0.2, 1.5, 5.6), (XT + 0.2, 1.8, -1.5), 54), ((XT + 0.2, 1.4, 5.1), (XT + 0.2, 1.8, -1.5), 52)],
 'plays': [((XT + 0.6, 2.4, 4.6), (XT + 0.4, 2.0, -1.4), 54), ((XT + 0.5, 2.3, 4.2), (XT + 0.4, 2.0, -1.4), 52)],
 'plays2': [((XT + 1.4, 2.4, 2.6), (XT + 1.0, 2.3, -1.2), 46), ((XT + 1.3, 2.4, 2.3), (XT + 1.0, 2.3, -1.2), 42)],
 'bro': [((XT + 0.2, 2.2, 3.4), (XT + 0.9, 2.2, -1.2), 50), ((XT + 0.25, 2.2, 3.0), (XT + 0.9, 2.2, -1.2), 46)],
 'bro2': [((XT + 2.4, 1.6, 1.8), (XT + 1.0, 2.0, -1.2), 46), ((XT + 2.3, 1.6, 1.5), (XT + 1.0, 2.0, -1.2), 42)],
 'end': [((1.5, 3.6, 4.6), (0.2, 3.2, -2.5), 56), ((1.5, 3.6, 4.4), (0.2, 3.2, -2.5), 56)],
 'end2': [((1.5, 3.6, 4.4), (0.2, 3.2, -2.5), 56), ((1.5, 3.6, 4.6), (0.2, 3.2, -2.5), 56)],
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
