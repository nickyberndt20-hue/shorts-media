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

# Boston Tea Party (fact-or-fake). One shot per sentence + mid-sentence cuts (2c / 2g.9)
SENT_NAMES = ['hook', 'hint', 'tax', 'smug', 'law', 'wait', 'right', 'nope', 'buy', 'prot', 'bro', 'dump', 'verd', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'because') - 0.06), ('hint2', wt(1, 'hint') - 0.06), ('tax2', wt(2, 'taxed') - 0.06),
         ('smug2', wt(3, 'smuggled') - 0.06), ('law2', wt(4, 'legal') - 0.06), ('wait2', wt(5, 'everyone') - 0.06),
         ('nope2', wt(7, 'hiding') - 0.06), ('buy2', wt(8, 'accept') - 0.06), ('prot2', wt(9, 'smuggled') - 0.06),
         ('bro2', wt(10, 'chose') - 0.06), ('dump2', wt(11, '342') - 0.06), ('dump3', wt(11, 'harbor') - 0.06),
         ('verd2', wt(12, 'it') - 0.06), ('verdict2', wt(13, 'chad') - 0.06), ('verdict3', wt(13, 'soyjak') - 0.06), ('end2', wt(14, 'true') - 0.06)]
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

T_DUMP0 = wt(0, 'dumped'); T_CHEAP0 = wt(0, 'cheaper'); T_FACT = wt(1, 'fact'); T_HINT = wt(1, 'hint')
T_TAXED = wt(2, 'taxed'); T_LOCALS = wt(3, 'locals'); T_SMUG = wt(3, 'smuggled'); T_LAW = wt(4, 'law'); T_LEGAL = wt(4, 'legal')
T_CHEAP = wt(4, 'cheaper'); T_WAIT = wt(5, 'wait'); T_HAPPY = wt(5, 'happy'); T_RIGHT = wt(6, 'right'); T_NOPE = wt(7, 'nope')
T_HIDE = wt(7, 'hiding'); T_BUY = wt(8, 'buy'); T_ACCEPT = wt(8, 'accept'); T_PROT = wt(9, 'protesters'); T_SMUG2 = wt(9, 'smuggled')
T_BRO = wt(10, 'bro'); T_CHAOS = wt(10, 'chaos'); T_DUMP = wt(11, 'dumped'); T_342 = wt(11, '342'); T_HARB = wt(11, 'harbor')
T_VFACT = wt(12, 'fact'); T_WHO = wt(12, 'who'); T_VERD = wt(13, 'dumping'); T_TRUE = wt(14, 'true')
T_BALL = T_NOPE   # the big reveal (audio breakdown drops into it)

XS, XM = 40.0, 80.0
NIGHT = (0.05, 0.07, 0.14); SHOPBG = (0.2, 0.14, 0.09); SMUGBG = (0.04, 0.06, 0.1)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.26, 0.15, 0.07); SKIN = (0.9, 0.72, 0.6); RED = (0.85, 0.12, 0.1)
SEA = (0.05, 0.16, 0.26); GOLD = (0.95, 0.75, 0.2); CREAM = (0.95, 0.9, 0.78); CHEST = (0.5, 0.3, 0.14); TEAL = (0.2, 0.5, 0.45)
COIN = (0.85, 0.7, 0.3); LANT = (1.0, 0.75, 0.35)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('tax', 'law', 'wait', 'right', 'nope', 'buy'): return 'shop'
    if b in ('hint', 'smug', 'prot'): return 'smug'
    return 'harbor'
def BG_FOR(t): return {'harbor': NIGHT, 'shop': SHOPBG, 'smug': SMUGBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'harbor': 0.0, 'shop': XS, 'smug': XM}[loc(t)]
    return ((c, 1.2, 0), 6.0)
FOG = (40.0, 160.0)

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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), arms=0.0, jaw=0.0, lean=0.0, hair=(0.3, 0.2, 0.12), hands=None, hat=None, cheer=False):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.27, 0.38, 0.17)), coat, spec=0.3))
    hs = 0.15
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(hs)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(hs + 0.01, hs*0.8, hs + 0.01)), hair))
    if hat is not None:   # tricorn-ish hat
        I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0), S(0.24, 0.03, 0.24)), hat))
        I.append(it(r, 'cyl', M(Pm, T(0, 1.78, 0), S(0.13, 0.12, 0.13)), hat))
    if jaw > 0.3:
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, hs - 0.01), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex, 1.67, hs), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        if hands is not None:
            hd = np.asarray(hands[0 if sx < 0 else 1], float)
        elif cheer:
            hd = wp(Pm, (sx*0.35, 2.05 + 0.08*math.sin(t*14 + sx), 0.05))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))

def chest(r, I, p, rot=0.0, s=1.0, ax=(1, 0, 0)):
    m = M(T(*p), R(ax, rot), S(s))
    I.append(it(r, 'box', M(m, S(0.55, 0.45, 0.45)), CHEST, spec=0.2))
    I.append(it(r, 'box', M(m, T(0, 0.12, 0), S(0.57, 0.06, 0.47)), DKWOOD))
    I.append(it(r, 'box', M(m, T(0, 0, 0.226), S(0.3, 0.2, 0.01)), CREAM))

def sea(r, I, X, t):
    I.append(it(r, 'box', M(T(X, -0.5, 0), S(60, 1.0, 60)), SEA, spec=1.4, shin=60.0))
    for k in range(14):   # moving wave glints
        x = X - 12 + ((k*3.7 + t*0.6) % 26); z = -6 + (k*2.3) % 12
        I.append(it(r, 'box', M(T(x, 0.01, z), S(1.6, 0.01, 0.06)), (0.3, 0.45, 0.6), emis=0.3))

def ship(r, I, X, Z, t, rock=1.0):
    a = 0.03*rock*math.sin(t*1.3)
    Sm = M(T(X, 0, Z), R((1, 0, 0), a))
    I.append(it(r, 'rb', M(Sm, T(0, 0.55, 0), S(3.6, 0.85, 1.25)), DKWOOD, spec=0.2))
    I.append(it(r, 'box', M(Sm, T(0, 1.32, 0), S(6.6, 0.12, 2.0)), WOOD))
    for mx, h in ((-1.6, 5.5), (1.2, 6.2)):
        I.append(it(r, 'cyl', M(Sm, T(mx, 1.3, 0), S(0.09, h, 0.09)), DKWOOD))
        I.append(it(r, 'box', M(Sm, T(mx, 1.3 + h*0.72, 0), S(0.08, 0.08, 2.6)), DKWOOD))
        I.append(it(r, 'box', M(Sm, T(mx, 1.3 + h*0.5, 0.05), S(0.03, h*0.4, 2.2)), CREAM))   # furled-ish sail
    for k in range(5):   # railing posts
        I.append(it(r, 'box', M(Sm, T(-2.8 + 1.4*k, 1.6, 0.95), S(0.06, 0.5, 0.06)), DKWOOD))
    I.append(it(r, 'box', M(Sm, T(0, 1.85, 0.95), S(6.0, 0.06, 0.06)), DKWOOD))
    for lx in (-2.9, 2.9):
        I.append(it(r, 'sph', M(Sm, T(lx, 2.1, 0.9), S(0.12)), LANT, emis=1.0))
    return Sm

THROW = 1.1   # one chest every THROW seconds
def flying_chests(r, I, X, t, n=3, fast=1.0):
    # chests arc from the deck rail (z ~ 1.0, y ~ 1.9) down into the water in front
    for k in range(n):
        ph = ((t*fast + k*THROW/n) % THROW)/THROW
        x = X - 1.5 + 1.5*k
        y = 2.0 + 1.6*ph - 3.6*ph*ph
        z = 1.1 + 1.8*ph
        if y > -0.2: chest(r, I, (x, y, z), rot=ph*4.0 + k, s=1.0)

def harbor(r, I, t, bn):
    X = 0.0
    sea(r, I, X, t)
    Sm = ship(r, I, X, -0.4, t, rock=2.5 if bn in ('bro', 'dump') else 1.0)
    # dock + crowd on the left
    I.append(it(r, 'box', M(T(X - 6.5, 0.4, 1.5), S(4.0, 0.2, 3.0)), WOOD))
    for k in range(4):
        person(r, I, M(T(X - 7.6 + 0.8*k, 0.5, 1.2 + 0.3*(k % 2)), R((0, 1, 0), 0.9), S(0.8)), t, coat=(0.25, 0.22, 0.2),
               cheer=bn in ('dump', 'verd', 'bro'), hat=(0.12, 0.1, 0.1))
    # men on deck throwing chests
    for k, x in enumerate((-1.6, 0.0, 1.6)):
        ph = ((t + k*THROW/3) % THROW)/THROW
        lift = 1.0 - min(1, ph*4)
        hd = [wp(M(T(X + x, 1.38, -0.1)), (-0.3, 1.3 + 0.9*lift, 0.3)), wp(M(T(X + x, 1.38, -0.1)), (0.3, 1.3 + 0.9*lift, 0.3))]
        lean = 0.0
        if bn == 'bro' and k == 1 and t > T_CHAOS - 0.05: lean = 0.4*abs(math.sin(t*8))
        person(r, I, M(T(X + x, 1.38, -0.1)), t, coat=(0.3, 0.25, 0.22) if k != 1 else (0.55, 0.2, 0.15), hands=hd if lean == 0 else None,
               arms=1.0, hat=(0.1, 0.08, 0.08), lean=lean, jaw=1.0 if (bn == 'bro' and k == 1) else 0.0)
    n = 3
    if bn in ('dump', 'verd'): n = 5
    flying_chests(r, I, X, t, n=n, fast=1.0 if bn not in ('dump',) else 1.3)
    # floating / sinking chests
    nf = 4 if bn in ('hook', 'end', 'bro') else (6 + int(8*ss(T_DUMP, T_HARB + 0.5, t)) if bn == 'dump' else 14 if bn in ('verd', 'verdict') else 4)
    for k in range(nf):
        x = X - 3.5 + (k*1.37) % 7.0; z = 2.4 + (k*0.83) % 2.6
        chest(r, I, (x, 0.05 + 0.05*math.sin(t*2 + k), z), rot=0.3*math.sin(t + k), ax=(0, 0, 1), s=0.9)
    # tea leaves slick on the water (green patches)
    for k in range(nf):
        x = X - 3.5 + (k*1.37) % 7.0 + 0.4; z = 2.4 + (k*0.83) % 2.6 + 0.3
        I.append(it(r, 'cyl', M(T(x, 0.015, z), S(0.5, 0.01, 0.4)), (0.2, 0.3, 0.12)))

def shop(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.35, 0.24, 0.14), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3), S(14, 6, 0.2)), (0.42, 0.3, 0.2)))
    for k in range(3):   # shelves with tea chests
        I.append(it(r, 'box', M(T(X, 1.6 + 0.9*k, -2.7), S(5.0, 0.06, 0.5)), DKWOOD))
        for j in range(6):
            chest(r, I, (X - 2.0 + 0.8*j, 1.85 + 0.9*k, -2.7), s=0.7)
    I.append(it(r, 'box', M(T(X, 0.55, -0.6), S(4.0, 1.1, 1.2)), WOOD))   # counter
    # tea cup + saucer + pot
    I.append(it(r, 'cyl', M(T(X - 0.6, 1.11, -0.4), S(0.35, 0.02, 0.35)), CREAM, spec=0.8))
    I.append(it(r, 'cyl', M(T(X - 0.6, 1.12, -0.4), S(0.2, 0.28, 0.2)), CREAM, spec=0.8))
    I.append(it(r, 'cyl', M(T(X - 0.6, 1.38, -0.4), S(0.17, 0.02, 0.17)), (0.45, 0.25, 0.1)))
    for k in range(5):   # steam
        u = (t*0.8 + k*0.2) % 1.0
        I.append(it(r, 'sph', M(T(X - 0.6 + 0.08*math.sin(t*3 + k), 1.45 + u*0.8, -0.4), S(0.06 + 0.06*u)), (0.9, 0.9, 0.92), alpha=0.35*(1 - u), order=5))
    I.append(it(r, 'sph', M(T(X - 1.5, 1.35, -0.6), S(0.3, 0.25, 0.3)), TEAL, spec=1.0))
    # coin stack = the price. Shrinks when the new law makes tea cheaper; one red coin is the hidden tax.
    full = 14; low = 8
    h = full
    if bn in ('law',) : h = full - (full - low)*eob(ss(T_CHEAP - 0.1, T_CHEAP + 0.3, t))
    if bn in ('wait', 'right', 'nope', 'buy'): h = low
    nC = int(round(h))
    cx = X + 0.9
    redk = 2   # tax coin stays in the stack
    glow = 0.0
    if bn == 'nope' and t > T_HIDE - 0.1: glow = 0.6 + 0.4*math.sin(t*12)
    if bn == 'tax': glow = 0.5*ss(T_TAXED, T_TAXED + 0.2, t)
    for k in range(nC):
        y = 1.11 + 0.075*k
        col = COIN
        if k == redk and (bn in ('tax', 'nope', 'buy') or (bn == 'law')): col = RED
        if k == redk and bn == 'tax': col = mix(COIN, RED, ss(T_TAXED - 0.1, T_TAXED + 0.2, t))
        jit = 0.02*math.sin(k*1.7)
        if bn == 'buy' and t > T_ACCEPT and k == redk:
            continue
        I.append(it(r, 'cyl', M(T(cx + jit, y, -0.4), S(0.28, 0.06, 0.28)), col, spec=1.2, shin=70.0, emis=glow if (k == redk and col == RED) else 0.0))
    # the red tax coin flies to the crown when you buy
    if bn == 'buy' and t > T_ACCEPT:
        u = ease((t - T_ACCEPT)/0.5)
        p = lerp((cx, 1.26, -0.4), (X + 2.2, 2.4, -1.2), u)
        I.append(it(r, 'cyl', M(T(*p), R((1, 0, 0), u*6), S(0.28, 0.06, 0.28)), RED, spec=1.2, emis=0.5))
    # crown (Britain) slams onto the chest on "taxed"; stays on a stand on the right
    if bn == 'tax':
        u = ss(T_TAXED - 0.25, T_TAXED + 0.02, t); cy = 1.4 + 2.5*(1 - u)
        crown(r, I, (cx, 1.2 + 0.075*full + 0.15 + 2.5*(1 - u), -0.4), 1.0)
    else:
        I.append(it(r, 'box', M(T(X + 2.2, 1.6, -1.2), S(0.5, 0.8, 0.5)), DKWOOD))
        crown(r, I, (X + 2.2, 2.05, -1.2), 0.9)
    # law scroll unrolls on "law"
    if bn == 'law':
        u = eob(ss(T_LAW - 0.15, T_LAW + 0.25, t))
        I.append(it(r, 'box', M(T(X - 1.3, 2.3, 0.1), S(1.3*u + 0.01, 1.5*u + 0.01, 0.02)), CREAM))
        for k in range(5):
            I.append(it(r, 'box', M(T(X - 1.3, 2.7 - 0.2*k, 0.12), S(1.0*u + 0.01, 0.04, 0.01)), (0.3, 0.25, 0.2)))
        I.append(it(r, 'cyl', M(T(X - 1.3, 1.65, 0.14), S(0.12, 0.02, 0.12)), RED, emis=0.3))
    # customer
    happy = bn in ('wait',) or (bn == 'law' and t > T_CHEAP)
    jaw = 1.0 if bn in ('right', 'nope') else 0.0
    hands = None
    if bn == 'buy': hands = [wp(M(T(X - 0.9, 0, 0.6)), (-0.35, 1.0, 0.1)), (X - 0.6, 1.3, -0.25)]
    person(r, I, M(T(X - 0.9, 0, 0.6), R((0, 1, 0), 0.25)), t, coat=(0.25, 0.35, 0.55), cheer=happy, jaw=jaw, hands=hands,
           hat=(0.12, 0.1, 0.1), lean=0.3*ss(T_RIGHT, T_RIGHT + 0.15, t) if bn == 'right' else 0.0)
    # shopkeeper
    person(r, I, M(T(X + 0.3, 0, -1.6), R((0, 1, 0), 0.0)), t, coat=(0.4, 0.36, 0.3), hair=(0.6, 0.58, 0.55))

def crown(r, I, p, s):
    m = M(T(*p), S(s))
    I.append(it(r, 'cyl', M(m, S(0.3, 0.22, 0.3)), GOLD, spec=1.4, shin=80.0))
    for k in range(5):
        a = k*2*math.pi/5
        I.append(it(r, 'sph', M(m, T(0.27*math.cos(a), 0.3, 0.27*math.sin(a)), S(0.06)), GOLD, spec=1.4))
    I.append(it(r, 'sph', M(m, T(0, 0.12, 0.29), S(0.05)), RED, emis=0.4))

def smug(r, I, t, bn):
    X = XM
    sea(r, I, X, t)
    I.append(it(r, 'box', M(T(X - 2.2, 0.35, -0.2), S(3.4, 0.2, 3.0)), WOOD))   # dock
    for k in range(4): I.append(it(r, 'cyl', M(T(X - 3.8 + 1.1*k, -0.5, 1.2), S(0.1, 1.0, 0.1)), DKWOOD))
    # far ship silhouette with lantern
    I.append(it(r, 'rb', M(T(X + 4.0, 0.5, -9.0), S(3.0, 0.7, 1.0)), (0.06, 0.06, 0.08)))
    I.append(it(r, 'cyl', M(T(X + 4.0, 1.0, -9.0), S(0.07, 4.0, 0.07)), (0.06, 0.06, 0.08)))
    # small rowing boat sliding in
    bx = X + 1.4
    if bn == 'hint': bx = X + 4.5 - 3.1*ease((t - st(1) + 0.1)/1.4)
    bob = 0.05*math.sin(t*2.2)
    I.append(it(r, 'rb', M(T(bx, 0.1 + bob, 0.6), S(1.4, 0.3, 0.55)), DKWOOD))
    for k in range(3): chest(r, I, (bx - 0.5 + 0.5*k, 0.55 + bob, 0.6), s=0.75)
    I.append(it(r, 'sph', M(T(bx + 1.0, 0.9 + bob, 0.6), S(0.1)), LANT, emis=1.0))
    # smuggler in the boat (hooded)
    person(r, I, M(T(bx + 0.9, 0.2 + bob, 0.7), R((0, 1, 0), -0.8), S(0.85)), t, coat=(0.12, 0.12, 0.14), hair=(0.1, 0.1, 0.1),
           hat=(0.08, 0.08, 0.08))
    # locals / protesters on the dock
    if bn in ('smug', 'prot'):
        for k in range(2 if bn == 'smug' else 3):
            carry = (bn == 'prot') or (bn == 'smug' and t > T_SMUG)
            px = X - 1.2 - 0.9*k
            Pm = M(T(px, 0.45, 0.2 + 0.4*k), R((0, 1, 0), 0.9))
            if carry:
                hd = [wp(Pm, (-0.25, 1.25, 0.35)), wp(Pm, (0.25, 1.25, 0.35))]
                person(r, I, Pm, t, coat=(0.35, 0.3, 0.25) if k else (0.55, 0.2, 0.15), hands=hd, hat=(0.12, 0.1, 0.1))
                chest(r, I, wp(Pm, (0, 1.3, 0.45)), s=0.7)
            else:
                person(r, I, Pm, t, coat=(0.35, 0.3, 0.25), hat=(0.12, 0.1, 0.1))
        if bn == 'smug' and t > T_CHEAP0:
            for k in range(3):   # coins pass hands
                u = ((t*1.5 + k*0.33) % 1.0)
                p = lerp((X - 1.0, 1.5, 0.4), (bx + 0.6, 1.0, 0.6), u)
                I.append(it(r, 'cyl', M(T(p[0], p[1] + 0.4*math.sin(u*math.pi), p[2]), R((1, 0, 0), u*8), S(0.12, 0.03, 0.12)), COIN, spec=1.2, emis=0.3))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'shop': shop(r, I, t, bn)
    elif l == 'smug': smug(r, I, t, bn)
    else: harbor(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l == 'harbor':
        nn = 5 if bn in ('dump', 'verd') else 3
        fast = 1.3 if bn == 'dump' else 1.0
        for k2 in range(nn):   # splash where each chest lands
            ph = ((t*fast + k2*THROW/nn) % THROW)/THROW
            # landing phase when y crosses 0: 1.6p - 3.6p^2 = -2.0 -> p ~ 1.0
            d = ph if ph < 0.35 else None
            if d is None: continue
            x = -1.5 + 1.5*k2; z = 1.1 + 1.8*1.0
            for j in range(30):
                sd = RNG[k2*40 + j]
                ang = sd[0]*2*math.pi; v = 1.0 + 1.5*sd[1]
                tt = d*THROW
                p = (x + math.cos(ang)*v*tt*1.2, 0.05 + (3.0*sd[2] + 1.0)*tt - 4.9*tt*tt, z + math.sin(ang)*v*tt*0.8)
                if p[1] > -0.05: out.append([*p, 0.05 + 0.04*sd[3], 0.8, 0.9, 1.0])
        if bn in ('hook', 'end', 'verdict'):
            for j in range(20):   # lantern sparks / embers
                sd = RNG[2000 + j]; u = (t*0.4 + sd[0]) % 1.0
                out.append([-3 + 6*sd[1], 2.0 + 3*u, -0.4 + 2*sd[2], 0.02, 1.0, 0.8, 0.4])
    if l == 'shop' and bn == 'tax' and 0 <= t - T_TAXED < 0.5:
        d = t - T_TAXED
        for j in range(40):
            sd = RNG[1500 + j]
            p = (XS + 0.9 + (sd[0] - 0.5)*3*d, 2.3 + sd[1]*1.2*d, -0.4 + (sd[2] - 0.5)*2*d)
            out.append([*p, 0.04 + 0.05*d, 1.0, 0.85, 0.3])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(redcoin=np.array([XS + 0.9, 1.11 + 0.075*2, -0.4]), crown=np.array([XS + 2.2, 2.3, -1.2]),
                boat=np.array([XM + 1.4, 0.6, 0.6]))

IMPACTS = sorted([(0.2, 1.0), (T_DUMP0, 0.8), (T_CHEAP0, 0.9), (T_FACT, 0.7), (T_HINT, 0.6), (T_TAXED, 1.0), (T_SMUG, 0.7),
                  (T_LAW, 0.8), (T_CHEAP, 0.9), (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_HIDE, 0.8), (T_ACCEPT, 0.8),
                  (T_SMUG2, 0.8), (T_CHAOS, 0.9), (T_DUMP, 1.0), (T_342, 0.9), (T_VFACT, 1.0)])
GLITCH = [T_FACT, T_LAW, T_WAIT, T_CHAOS]

H0 = ((-0.6, 2.1, 7.4), (0.0, 1.6, 0.6), 54)   # hook framing (end shot copies it for the loop)
C = {
 'hook': [((-0.9, 2.3, 7.9), (0.0, 1.7, 0.6), 56), H0],
 'hook2': [((2.6, 0.6, 5.4), (0.4, 0.9, 1.8), 50), ((2.4, 0.55, 5.0), (0.4, 0.9, 1.8), 46)],
 'hint': [((XM - 1.0, 1.9, 6.0), (XM + 0.6, 0.7, 0.4), 54), ((XM - 0.8, 1.8, 5.4), (XM + 0.8, 0.7, 0.4), 50)],
 'hint2': [((XM + 0.4, 1.3, 3.6), (XM + 1.6, 0.8, 0.6), 48), ((XM + 0.5, 1.2, 3.2), (XM + 1.7, 0.8, 0.6), 44)],
 'tax': [((XS + 0.2, 2.2, 4.4), (XS + 0.6, 1.6, -0.6), 54), ((XS + 0.3, 2.1, 4.0), (XS + 0.7, 1.7, -0.6), 52)],
 'tax2': [((XS + 1.6, 2.4, 2.4), (XS + 0.9, 1.8, -0.4), 46), ((XS + 1.5, 2.3, 2.1), (XS + 0.9, 1.8, -0.4), 42)],
 'smug': [((XM - 3.0, 1.8, 5.2), (XM - 0.6, 1.0, 0.4), 54), ((XM - 2.8, 1.7, 4.7), (XM - 0.5, 1.0, 0.4), 50)],
 'smug2': [((XM - 0.2, 1.2, 3.4), (XM - 0.2, 1.1, 0.5), 48), ((XM - 0.1, 1.15, 3.0), (XM - 0.2, 1.1, 0.5), 44)],
 'law': [((XS - 1.0, 2.3, 3.8), (XS - 0.6, 1.9, -0.3), 54), ((XS - 0.9, 2.2, 3.4), (XS - 0.5, 1.8, -0.3), 52)],
 'law2': [((XS + 1.3, 1.9, 2.6), (XS + 0.8, 1.5, -0.4), 46), ((XS + 1.2, 1.85, 2.3), (XS + 0.8, 1.45, -0.4), 42)],
 'wait': [((XS - 0.4, 1.9, 3.8), (XS - 0.6, 1.4, 0.2), 54), ((XS - 0.4, 1.8, 3.4), (XS - 0.6, 1.4, 0.2), 50)],
 'wait2': [((XS - 2.2, 1.6, 2.6), (XS - 0.8, 1.5, 0.4), 50), ((XS - 2.0, 1.6, 2.3), (XS - 0.8, 1.5, 0.4), 46)],
 'right': [((XS - 0.75, 1.75, 2.3), (XS - 0.88, 1.65, 0.6), 40), ((XS - 0.78, 1.72, 2.1), (XS - 0.88, 1.65, 0.6), 36)],
 'nope': [((XS + 0.2, 2.0, 4.2), (XS + 0.6, 1.5, -0.4), 54), ((XS + 0.3, 1.9, 3.8), (XS + 0.7, 1.5, -0.4), 52)],
 'nope2': [((XS + 1.5, 1.6, 1.9), (XS + 0.9, 1.4, -0.4), 44), ((XS + 1.45, 1.55, 1.7), (XS + 0.9, 1.35, -0.4), 40)],
 'buy': [((XS - 1.6, 2.0, 3.6), (XS - 0.3, 1.4, -0.4), 54), ((XS - 1.4, 1.9, 3.2), (XS - 0.2, 1.4, -0.4), 50)],
 'buy2': [((XS + 0.3, 2.4, 4.4), (XS + 1.4, 1.9, -0.8), 54), ((XS + 0.4, 2.3, 4.0), (XS + 1.5, 1.9, -0.8), 52)],
 'prot': [((XM - 4.0, 1.7, 4.6), (XM - 1.6, 1.2, 0.4), 52), ((XM - 3.7, 1.6, 4.2), (XM - 1.5, 1.2, 0.4), 48)],
 'prot2': [((XM - 1.0, 1.4, 3.0), (XM - 1.6, 1.3, 0.4), 48), ((XM - 1.1, 1.35, 2.7), (XM - 1.6, 1.3, 0.4), 44)],
 'bro': [((1.0, 2.6, 5.0), (0.0, 2.4, -0.1), 50), ((0.9, 2.5, 4.6), (0.0, 2.4, -0.1), 46)],
 'bro2': [((0.4, 2.9, 3.4), (0.0, 2.8, -0.1), 44), ((0.35, 2.85, 3.1), (0.0, 2.8, -0.1), 40)],
 'dump': [((-3.0, 4.4, 9.5), (0.0, 1.2, 0.8), 56), ((-2.6, 4.0, 8.8), (0.0, 1.2, 0.8), 54)],
 'dump2': [((3.2, 1.0, 6.4), (0.0, 0.6, 2.4), 52), ((3.0, 0.9, 6.0), (0.0, 0.6, 2.4), 48)],
 'dump3': [((0.0, 5.5, 8.0), (0.0, 0.3, 2.6), 56), ((0.0, 5.0, 7.4), (0.0, 0.3, 2.6), 54)],
 'verd': [((-4.5, 2.4, 8.0), (-1.0, 1.4, 0.8), 56), ((-4.2, 2.3, 7.4), (-1.0, 1.4, 0.8), 54)],
 'verd2': [((1.8, 3.4, 8.6), (0.0, 1.5, 0.4), 56), ((1.6, 3.2, 8.0), (0.0, 1.5, 0.4), 54)],
 'verdict': [((0.6, 2.4, 9.0), (0.0, 1.6, 0.4), 56), ((0.5, 2.3, 8.6), (0.0, 1.6, 0.4), 54)],
 'verdict2': [((-0.6, 2.4, 8.6), (0.0, 1.6, 0.4), 54), ((-0.5, 2.3, 8.2), (0.0, 1.6, 0.4), 54)],
 'verdict3': [((0.2, 2.6, 9.4), (0.0, 1.6, 0.4), 56), ((0.1, 2.5, 9.0), (0.0, 1.6, 0.4), 56)],
 'end': [((1.6, 0.7, 5.2), (0.4, 0.9, 1.8), 50), ((1.5, 0.75, 5.0), (0.4, 0.9, 1.8), 48)],
 'end2': [H0, ((-0.9, 2.3, 7.9), (0.0, 1.7, 0.6), 56)],
}
SHADOW = {n: ((0, 1.2, 0), 6.0) for n in NAMES}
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
