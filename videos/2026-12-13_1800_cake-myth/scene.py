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

# one shot per sentence + mid-sentence cuts (2c / 2g.9)
SENT_NAMES = ['hook', 'kid', 'myth', 'fof', 'book', 'princess', 'austria', 'pov', 'wait', 'right', 'nope', 'brioche', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'let') - 0.06), ('kid2', wt(1, 'she') - 0.06), ('myth2', wt(2, 'she') - 0.06),
         ('book2', wt(4, 'book') - 0.06), ('book3', wt(4, 'in') - 0.06), ('princess2', wt(5, 'no') - 0.06),
         ('austria2', wt(6, 'and') - 0.06), ('pov2', wt(7, 'quote') - 0.06), ('wait2', wt(8, 'revolutionaries') - 0.06),
         ('wait3', wt(8, 'against') - 0.06), ('nope2', wt(10, 'pamphlets') - 0.06), ('brioche2', wt(11, 'brioche') - 0.06),
         ('verdict2', wt(12, 'chad') - 0.06), ('hook3', wt(0, 'never') - 0.06), ('myth3', wt(2, 'no') - 0.06), ('book4', wt(4, 'comes') - 0.06),
         ('princess3', wt(5, 'great') - 0.06), ('austria3', wt(6, 'about') - 0.06), ('brioche3', wt(11, 'even') - 0.06), ('end2', wt(13, 'says') - 0.06)]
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

T_NEVER = wt(0, 'never'); T_CAKE0 = wt(0, 'cake'); T_KID = wt(1, 'kid'); T_BREAD = wt(2, 'bread'); T_EATC = wt(2, 'eat')
T_FACT = wt(3, 'fact'); T_FAKE = wt(3, 'fake'); T_BOOK = wt(4, 'book'); T_1760 = wt(4, '1760s'); T_PRIN = wt(5, 'princess')
T_NONAME = wt(5, 'no'); T_NINE = wt(6, 'nine'); T_AUS = wt(6, 'austria'); T_POV = wt(7, 'pov'); T_GRADE = wt(7, 'grade')
T_WAIT = wt(8, 'wait'); T_RIGHT = wt(9, 'right'); T_NOPE = wt(10, 'nope'); T_PAMPH = wt(10, 'pamphlets'); T_ALL = wt(10, 'all')
T_NOTC = wt(11, 'cake'); T_BRIO = wt(11, 'brioche'); T_FANCY = wt(11, 'fancy')
T_BALL = T_NOPE

XS, XB, XA, XP, XK = 40.0, 80.0, -40.0, -80.0, 20.0
PALBG = (0.25, 0.2, 0.25); STREETBG = (0.55, 0.6, 0.68); STUDYBG = (0.08, 0.06, 0.05); AUSBG = (0.6, 0.75, 0.92)
PAMBG = (0.2, 0.18, 0.16); BAKEBG = (0.3, 0.22, 0.15)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.28, 0.16, 0.08); SKIN = (0.9, 0.72, 0.6); RED = (0.85, 0.12, 0.1); GOLD = (0.95, 0.75, 0.25)
PINK = (0.95, 0.6, 0.72); CREAM = (0.97, 0.93, 0.85); PAPER = (0.93, 0.88, 0.75); WIG = (0.92, 0.92, 0.95); BRIO = (0.85, 0.55, 0.2)
BLUE = (0.3, 0.45, 0.85)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('myth',): return 'street'
    if b in ('book', 'princess'): return 'study'
    if b in ('austria', 'pov'): return 'austria'
    if b in ('wait', 'right', 'nope'): return 'pamph'
    if b == 'brioche': return 'bake'
    return 'palace'
def BG_FOR(t): return {'palace': PALBG, 'street': STREETBG, 'study': STUDYBG, 'austria': AUSBG, 'pamph': PAMBG, 'bake': BAKEBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'palace': 0.0, 'street': XS, 'study': XB, 'austria': XA, 'pamph': XP, 'bake': XK}[loc(t)]
    return ((c, 1.2, 0), 6.0)
FOG = (60.0, 260.0)
def tcone(n=40):   # apex up at y=1, base radius 1 at y=0, outward normals
    a = np.linspace(0, 2*np.pi, n+1); V = []
    k = 1/math.sqrt(2)
    for i in range(n):
        a0, a1 = a[i], a[i+1]; am = (a0 + a1)/2
        for ang, y in [(a0, 0), (a1, 0), (am, 1)]:
            r = 1 - y; aa = ang
            nn = np.array([math.cos(aa)*k, k, math.sin(aa)*k])
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22))
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere()); r.mesh('tcone', tcone())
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

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), arms=0.0, jaw=0.0, kid=False, lean=0.0, hair=(0.3, 0.2, 0.12), reach=None, mouth=False, bun=False):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), (0.15, 0.15, 0.17) if not kid else (0.25, 0.3, 0.5)))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.27, 0.38, 0.17)), coat, spec=0.3))
    hs = 0.18 if kid else 0.15
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(hs)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(hs + 0.01, hs*0.8, hs + 0.01)), hair))
    if bun: I.append(it(r, 'sph', M(Pm, T(0, 1.83, -0.08), S(0.09)), hair))
    if jaw > 0.3:
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, hs - 0.01), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex*(1.2 if kid else 1), 1.67, hs), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        if reach is not None and sx == 1:
            hd = np.asarray(reach, float)
        elif mouth and sx == -1:
            hd = wp(Pm, (0.0, 1.55, hs + 0.08))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))


def lady(r, I, Pm, t, dress=PINK, arms=0.0, jaw=0.0, kid=False, lean=0.0, shrug=0.0):
    """generic lady in a wide dress with a tall powdered wig (no real likeness)"""
    s_ = 0.62 if kid else 1.0
    Pm = M(Pm, S(s_), R((1, 0, 0), -lean))
    I.append(it(r, 'tcone', M(Pm, T(0, 0, 0), S(0.6, 1.1, 0.6)), dress, spec=0.3))
    I.append(it(r, 'rb', M(Pm, T(0, 1.1, 0), S(0.2, 0.3, 0.14)), dress, spec=0.3))
    I.append(it(r, 'sph', M(Pm, T(0, 1.55, 0.02), S(0.15)), SKIN))
    if kid:
        I.append(it(r, 'sph', M(Pm, T(0, 1.62, -0.03), S(0.165, 0.13, 0.165)), (0.85, 0.7, 0.35)))
        for sx in (-1, 1): I.append(it(r, 'sph', M(Pm, T(sx*0.15, 1.5, -0.02), S(0.06, 0.12, 0.06)), (0.85, 0.7, 0.35)))
    else:
        I.append(it(r, 'sph', M(Pm, T(0, 1.75, -0.03), S(0.17, 0.25, 0.16)), WIG))
        I.append(it(r, 'sph', M(Pm, T(0, 2.0, -0.04), S(0.12, 0.16, 0.12)), WIG))
        I.append(it(r, 'sph', M(Pm, T(0.06, 2.12, 0.02), S(0.05)), (0.4, 0.6, 0.95)))
    if jaw > 0.3: I.append(it(r, 'sph', M(Pm, T(0, 1.48, 0.14), S(0.045, 0.055*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05): I.append(it(r, 'sph', M(Pm, T(ex, 1.58, 0.14), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        lift = arms*(0.5 + 0.5*math.sin(t*9 + sx)) + shrug
        hd = wp(Pm, (sx*(0.38 + 0.1*shrug), 0.85 + 0.8*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.18, 1.3, 0)), hd, 0.045*s_), dress))
        I.append(it(r, 'sph', M(T(*hd), S(0.05*s_)), SKIN))

def cake(r, I, Pm, split=0.0):
    for k, (y, rad, h) in enumerate(((0.0, 0.7, 0.45), (0.45, 0.52, 0.4), (0.85, 0.35, 0.35))):
        for sx in ((-1, 1) if split > 0.01 else (0,)):
            m = M(Pm, T(sx*split*0.5, y + h/2, 0), R((0, 0, 1), -sx*split*0.3))
            I.append(it(r, 'cyl', M(m, S(rad, h, rad)), CREAM, spec=0.4))
            I.append(it(r, 'cyl', M(m, T(0, h*0.3, 0), S(rad + 0.02, 0.06, rad + 0.02)), PINK))
    I.append(it(r, 'sph', M(Pm, T(0, 1.32, 0), S(0.09)), RED, spec=0.8))

def bigx(r, I, P, u, w=3.0):
    if u <= 0.01: return
    for a in (0.785, -0.785):
        I.append(it(r, 'box', M(T(*P), R((0, 0, 1), a), S(w*eob(u) + 0.01, 0.3, 0.06)), (0.95, 0.1, 0.1), emis=0.5))

def palace(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(16, 0.1, 12)), (0.85, 0.82, 0.75), mat=1))
    I.append(it(r, 'box', M(T(0, 3.5, -3.2), S(16, 7, 0.1)), (0.75, 0.68, 0.82)))
    for k in range(6):
        x = -6 + 2.4*k
        I.append(it(r, 'box', M(T(x, 2.6, -3.12), S(1.3, 3.6, 0.05)), (0.65, 0.75, 0.9), spec=1.0))   # mirrors
        I.append(it(r, 'box', M(T(x, 2.6, -3.1), S(1.45, 3.75, 0.03)), GOLD, spec=0.9))
    # chandelier
    I.append(it(r, 'cyl', M(T(0, 5.2, -1.0), S(0.6, 0.12, 0.6)), GOLD, spec=1.0))
    for k in range(8):
        a = k*0.785
        I.append(it(r, 'sph', M(T(0.6*math.cos(a), 5.05, -1.0 + 0.6*math.sin(a)), S(0.07)), (1.0, 0.9, 0.6), emis=1.0))
    # table + cake
    I.append(it(r, 'box', M(T(0, 0.45, -0.6), S(2.6, 0.9, 1.2)), (0.95, 0.95, 0.97)))
    drop = 0.0; split = 0.0
    if bn in ('hook', 'end'):
        drop = 0.0
    if bn == 'hook': split = 0.25*ss(T_NEVER - 0.1, T_NEVER + 0.3, t)
    cake(r, I, M(T(0, 0.9 + drop, -0.6), S(0.9)), split=split)
    jaw = 1.0 if bn in ('hook', 'end', 'verdict') else 0.0
    lady(r, I, M(T(1.6, 0, 0.2), R((0, 1, 0), -0.6)), t, arms=0.8 if bn in ('hook', 'end') else 0.2, jaw=jaw, lean=0.15 if bn == 'hook' else 0.0)
    if bn == 'hook': bigx(r, I, (0, 1.7, 0.1), ss(T_NEVER - 0.05, T_NEVER + 0.25, t), 3.2)
    if bn == 'fof':   # fact or fake: two signs swing in
        u = eob(ss(T_FACT - 0.1, T_FACT + 0.25, t)); v = eob(ss(T_FAKE - 0.1, T_FAKE + 0.25, t))
        I.append(it(r, 'box', M(T(-1.6, 2.6, 0.4), S(1.3*u + 0.01, 0.8*u + 0.01, 0.05)), (0.2, 0.7, 0.3), emis=0.3))
        I.append(it(r, 'box', M(T(1.6, 2.6, 0.4), S(1.3*v + 0.01, 0.8*v + 0.01, 0.05)), RED, emis=0.3))
    if bn == 'kid':   # a small growing "1760s" timeline arrow
        u = ss(st(1), en(1), t)
        I.append(it(r, 'box', M(T(-3 + 3*u, 3.4, -2.9), S(6*u + 0.01, 0.12, 0.05)), GOLD, emis=0.4))

def street(r, I, t, bn):
    X = XS
    I.append(it(r, "box", M(T(X, -0.05, 0), S(26, 0.1, 20)), (0.55, 0.52, 0.48), mat=1))
    for k in range(7):
        x = X - 9 + 3*k
        I.append(it(r, 'box', M(T(x, 2.5, -5), S(2.8, 5, 2)), [(0.8, 0.75, 0.62), (0.7, 0.6, 0.5)][k % 2]))
        for j in range(2): I.append(it(r, 'box', M(T(x + (j - 0.5)*1.0, 3.2, -3.98), S(0.5, 0.8, 0.04)), (0.2, 0.25, 0.35)))
    # balcony with the queen
    I.append(it(r, 'box', M(T(X + 2.5, 2.4, -3.4), S(2.2, 0.15, 1.2)), (0.85, 0.8, 0.7)))
    lady(r, I, M(T(X + 2.5, 2.5, -3.3)), t, arms=0.0, shrug=0.6 if t > T_EATC - 0.1 else 0.0, jaw=0.6 if t > T_EATC else 0.0)
    # hungry crowd with empty baskets
    for k in range(6):
        x = X - 3 + 1.0*k; z = -0.2 + 0.4*(k % 2)
        person(r, I, M(T(x, 0, z), R((0, 1, 0), math.pi - 0.4 + 0.15*k)), t + k, coat=[(0.45, 0.35, 0.25), (0.35, 0.3, 0.3)][k % 2],
               arms=1.0 if t > T_EATC else 0.3, jaw=1.0 if t > T_EATC else 0.0)
        I.append(it(r, 'cyl', M(T(x + 0.3, 0.9, z + 0.3), S(0.22, 0.12, 0.22)), (0.6, 0.45, 0.25)))
    if t > T_EATC - 0.05:   # a giant cake drops from the balcony
        u = ss(T_EATC - 0.05, T_EATC + 0.4, t)
        cake(r, I, M(T(X + 1.0, 2.5 - 2.4*eob(u)*0 - 2.5*u*u, -1.4), S(0.7)))

def study(r, I, t, bn):
    X = XB
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.3, 0.2, 0.12)))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.1)), (0.3, 0.25, 0.2)))
    for k in range(10):   # bookshelf
        I.append(it(r, 'box', M(T(X - 3 + 0.3*k, 2.3, -2.9), S(0.25, 0.9 + 0.2*(k % 3), 0.4)), [(0.5, 0.15, 0.1), (0.15, 0.3, 0.5), (0.2, 0.4, 0.2)][k % 3]))
    I.append(it(r, 'box', M(T(X, 0.8, 0), S(3.2, 0.1, 1.8)), DKWOOD, spec=0.5))
    for x in (-1.4, 1.4): I.append(it(r, 'box', M(T(X + x, 0.4, 0), S(0.12, 0.8, 1.5)), DKWOOD))
    op = ease(ss(T_BOOK - 0.3, T_BOOK + 0.4, t)) if bn == 'book' else 1.0
    I.append(it(r, 'box', M(T(X + 0.5, 0.88, 0.1), S(1.0, 0.08, 1.3)), PAPER))
    cov = M(T(X, 0.9, 0.1), R((0, 0, 1), math.pi*op), T(0.5, 0, 0))
    I.append(it(r, 'box', M(cov, S(1.0, 0.05, 1.3)), (0.45, 0.12, 0.1)))
    for k in range(5):   # text lines
        I.append(it(r, 'box', M(T(X + 0.5, 0.93, -0.35 + 0.2*k), S(0.75, 0.005, 0.04)), (0.3, 0.25, 0.2)))
    I.append(it(r, 'cyl', M(T(X + 1.0, 1.1, -0.5), R((0, 0, 1), 0.5), S(0.02, 0.6, 0.02)), (0.95, 0.95, 0.95)))   # quill
    I.append(it(r, 'cyl', M(T(X - 1.0, 1.05, -0.4), S(0.06, 0.4, 0.06)), CREAM))
    I.append(it(r, 'sph', M(T(X - 1.0, 1.33, -0.4), S(0.045, 0.09, 0.045)), (1.0, 0.75, 0.3), emis=1.0))
    if bn == 'princess':   # a faceless "great princess" silhouette with a big question mark
        u = eob(ss(T_PRIN - 0.1, T_PRIN + 0.3, t))
        lady(r, I, M(T(X - 2.2, 0, -1.2), S(u + 0.01)), t, dress=(0.15, 0.15, 0.18))
        if t > T_NONAME - 0.05:
            v = eob(ss(T_NONAME - 0.05, T_NONAME + 0.25, t))
            I.append(it(r, 'sph', M(T(X - 2.2, 2.75, -1.1), S(0.18*v + 0.01, 0.3*v + 0.01, 0.05)), (0.95, 0.8, 0.2), emis=0.5))
            I.append(it(r, 'sph', M(T(X - 2.2, 2.25, -1.1), S(0.08*v + 0.01)), (0.95, 0.8, 0.2), emis=0.5))

def austria(r, I, t, bn):
    X = XA
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(60, 0.1, 40)), (0.45, 0.65, 0.35)))
    for k, (x, z, h) in enumerate(((-12, -20, 10), (-2, -24, 13), (9, -21, 11), (18, -26, 12))):
        I.append(it(r, 'tcone', M(T(X + x, 0, z), S(h*0.8, h, h*0.8)), (0.45, 0.48, 0.55)))
        I.append(it(r, 'tcone', M(T(X + x, h*0.7, z), S(h*0.24, h*0.3, h*0.24)), (0.97, 0.97, 1.0)))
    # little palace/house
    I.append(it(r, 'box', M(T(X + 2.5, 1.2, -5), S(4, 2.4, 2)), (0.95, 0.85, 0.5)))
    I.append(it(r, 'box', M(T(X + 2.5, 2.7, -5), R((0, 0, 1), 0.785), S(1.6, 1.6, 2.05)), (0.3, 0.45, 0.35)))
    for k in range(6):   # trees
        x = X - 5 + 1.6*k
        I.append(it(r, 'tcone', M(T(x, 0.2, -3 - (k % 2)), S(0.5, 1.6, 0.5)), (0.15, 0.4, 0.2)))
    # the kid, about nine
    hop = abs(math.sin(t*5))*0.12
    lady(r, I, M(T(X, hop, 0.0), R((0, 1, 0), 0.2)), t, dress=(0.6, 0.75, 0.95), kid=True, arms=0.6, jaw=0.8 if bn == 'pov' else 0.0,
         shrug=0.7 if bn == 'pov' and t > T_GRADE else 0.0)
    if bn == 'pov':   # blame arrow from the sky
        u = eob(ss(T_POV, T_POV + 0.3, t))
        I.append(it(r, 'cyl', seg((X - 2.5, 4.0, 0.0), (X - 2.5 + 2.1*u, 4.0 - 2.3*u, 0.0), 0.08), RED, emis=0.5))

def pamph(r, I, t, bn):
    X = XP
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.35, 0.28, 0.2)))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.1)), (0.4, 0.33, 0.25)))
    # posters/pamphlets on the wall
    for k in range(10):
        x = X - 4 + 0.9*k; y = 2.2 + 0.9*(k % 3)
        I.append(it(r, 'box', M(T(x, y, -3.0), R((0, 0, 1), 0.1*math.sin(k*3)), S(0.7, 0.9, 0.02)), PAPER))
        for j in range(3): I.append(it(r, 'box', M(T(x, y + 0.25 - 0.2*j, -2.98), S(0.5, 0.05, 0.01)), (0.2, 0.2, 0.2)))
        I.append(it(r, 'box', M(T(x, y - 0.32, -2.98), S(0.3, 0.12, 0.01)), [(0.2, 0.25, 0.7), RED][k % 2]))
    # table with a stack
    I.append(it(r, 'box', M(T(X, 0.45, -0.6), S(2.6, 0.9, 1.2)), DKWOOD))
    for k in range(6): I.append(it(r, 'box', M(T(X - 0.4, 0.92 + 0.03*k, -0.6), R((0, 1, 0), 0.1*k), S(0.7, 0.02, 0.9)), PAPER))
    # a revolutionary reading (red cap)
    person(r, I, M(T(X + 1.3, 0, -0.4), R((0, 1, 0), -0.7)), t, coat=(0.25, 0.3, 0.55), reach=(X + 0.4, 1.3, -0.4),
           jaw=1.0 if bn == 'right' else 0.0)
    I.append(it(r, 'sph', M(T(X + 1.3, 1.78, -0.42), S(0.17, 0.1, 0.17)), RED))
    # magnifying glass scanning the wall (nope: nothing found)
    if bn in ('nope',):
        sx = math.sin((t - T_NOPE)*3)*3
        P = (X + sx, 3.0, -2.6)
        I.append(it(r, 'cyl', M(T(*P), R((1, 0, 0), 1.5708), S(0.5, 0.05, 0.5)), (0.25, 0.25, 0.28), spec=1.0))
        I.append(it(r, 'cyl', M(T(*P), R((1, 0, 0), 1.5708), S(0.44, 0.06, 0.44)), (0.75, 0.9, 1.0), alpha=0.35))
        I.append(it(r, 'cyl', seg((P[0] + 0.35, P[1] - 0.35, P[2]), (P[0] + 0.9, P[1] - 0.95, P[2]), 0.07), DKWOOD))
        if t > T_ALL - 0.05: bigx(r, I, (X, 3.0, -2.5), ss(T_ALL - 0.05, T_ALL + 0.25, t), 3.0)

def bake(r, I, t, bn):
    X = XK
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.6, 0.45, 0.3), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.1)), (0.75, 0.6, 0.45)))
    I.append(it(r, 'box', M(T(X, 0.45, -0.6), S(3.0, 0.9, 1.2)), DKWOOD))
    # the cake slides away, the brioche pops in
    out_ = ss(T_NOTC, T_NOTC + 0.4, t)
    if out_ < 0.99: cake(r, I, M(T(X - 0.6 - 3*out_, 0.9, -0.6), S(0.7)))
    u = eob(ss(T_BRIO - 0.1, T_BRIO + 0.3, t))
    if u > 0.01:
        P = M(T(X + 0.4, 0.9, -0.6), S(u*1.3))
        I.append(it(r, 'sph', M(P, T(0, 0.28, 0), S(0.42, 0.3, 0.42)), BRIO, spec=0.9, shin=50.0))
        I.append(it(r, 'sph', M(P, T(0, 0.62, 0), S(0.2, 0.18, 0.2)), BRIO, spec=0.9, shin=50.0))
        for k in range(6):
            a = k*1.047
            I.append(it(r, 'sph', M(P, T(0.32*math.cos(a), 0.4, 0.32*math.sin(a)), S(0.14)), (0.8, 0.5, 0.18), spec=0.9))
    # baker
    person(r, I, M(T(X - 1.6, 0, -1.4), R((0, 1, 0), 0.5)), t, coat=(0.95, 0.95, 0.95), arms=0.6 if t > T_FANCY else 0.0)
    I.append(it(r, 'cyl', M(T(X - 1.6, 1.85, -1.4), S(0.17, 0.3, 0.17)), (0.97, 0.97, 0.97)))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    {'palace': palace, 'street': street, 'study': study, 'austria': austria, 'pamph': pamph, 'bake': bake}[l](r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l == 'palace' and bn in ('hook', 'end', 'verdict'):
        for j in range(70):   # crumbs + frosting bits flying
            sd = RNG[j]; u = (t*1.1 + sd[0]) % 1.0
            p = (0.0 + (sd[1] - 0.5)*3.0*u, 1.4 + 2.2*u*(1 - u)*sd[2]*2, -0.6 + (sd[3] - 0.5)*2*u)
            c = CREAM if j % 3 else PINK
            out.append([*p, 0.04 + 0.03*sd[4], *c])
    if l == 'pamph' and bn in ('wait', 'right', 'nope'):
        for j in range(40):   # flying pamphlets
            sd = RNG[300 + j]; u = (t*0.5 + sd[0]) % 1.0
            out.append([XP - 4 + 8*sd[1], 4.5 - 4.5*u, -1.5 + 2*sd[2] + 0.3*math.sin(t*3 + j), 0.09, *PAPER])
    if l == 'austria':
        for j in range(30):   # birds/petals
            sd = RNG[600 + j]; u = (t*0.3 + sd[0]) % 1.0
            out.append([XA - 8 + 16*u, 3 + 3*sd[1], -6 + 3*sd[2], 0.05, 1.0, 0.85, 0.9])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t): return dict()

IMPACTS = sorted([(0.2, 1.0), (T_NEVER, 1.0), (T_KID, 0.7), (T_EATC + 0.35, 0.9), (T_FACT, 0.6), (T_FAKE, 0.8), (T_BOOK, 0.7),
                  (T_1760, 0.6), (T_NONAME, 0.8), (T_NINE, 0.8), (T_AUS, 0.6), (T_GRADE, 0.7), (T_RIGHT, 1.0), (T_NOPE, 1.0),
                  (T_ALL, 0.9), (T_NOTC, 0.6), (T_BRIO, 0.9)])
GLITCH = [T_KID, T_FACT, T_POV, T_WAIT, T_BRIO]

H0 = ((0.6, 1.9, 4.6), (0.4, 1.4, -0.4), 54)
C = {
 'hook': [((0.7, 2.1, 5.2), (0.4, 1.4, -0.4), 56), H0],
 'hook3': [((-0.6, 2.6, 4.2), (0.1, 1.5, -0.5), 54), ((-0.5, 2.5, 3.8), (0.1, 1.5, -0.5), 50)],
 'myth3': [((XS - 2.0, 1.0, 2.5), (XS - 1.0, 0.9, 0.2), 50), ((XS - 1.9, 1.0, 2.3), (XS - 1.0, 0.9, 0.2), 46)],
 'book4': [((XB + 1.6, 1.5, 1.6), (XB + 0.6, 0.95, -0.2), 48), ((XB + 1.5, 1.45, 1.4), (XB + 0.6, 0.95, -0.2), 44)],
 'princess3': [((XB - 3.2, 1.6, 2.4), (XB - 2.2, 1.5, -1.2), 50), ((XB - 3.1, 1.6, 2.2), (XB - 2.2, 1.5, -1.2), 46)],
 'austria3': [((XA + 0.6, 1.1, 2.4), (XA, 0.9, 0.0), 50), ((XA + 0.55, 1.05, 2.2), (XA, 0.9, 0.0), 46)],
 'brioche3': [((XK - 1.2, 1.6, 2.6), (XK - 0.6, 1.2, -0.6), 50), ((XK - 1.1, 1.55, 2.4), (XK - 0.6, 1.2, -0.6), 46)],
 'hook2': [((1.9, 1.9, 2.6), (1.5, 1.6, 0.0), 46), ((1.85, 1.9, 2.4), (1.5, 1.65, 0.0), 42)],
 'kid': [((-1.5, 2.4, 5.2), (0.0, 2.0, -1.5), 56), ((-1.3, 2.3, 4.8), (0.0, 2.0, -1.5), 54)],
 'kid2': [((2.6, 1.6, 2.8), (1.6, 1.5, 0.2), 48), ((2.5, 1.6, 2.6), (1.6, 1.5, 0.2), 44)],
 'myth': [((XS - 0.5, 2.0, 6.5), (XS + 0.5, 1.8, -2.0), 56), ((XS - 0.4, 1.9, 6.0), (XS + 0.5, 1.8, -2.0), 54)],
 'myth2': [((XS + 0.8, 1.2, 3.5), (XS + 1.8, 2.4, -2.5), 52), ((XS + 0.9, 1.1, 3.2), (XS + 1.8, 2.2, -2.0), 50)],
 'fof': [((0.0, 2.6, 6.0), (0.0, 2.2, 0.0), 56), ((0.0, 2.5, 5.4), (0.0, 2.2, 0.0), 54)],
 'book': [((XB + 0.4, 2.6, 3.0), (XB + 0.3, 0.9, -0.2), 54), ((XB + 0.35, 2.4, 2.6), (XB + 0.3, 0.9, -0.2), 50)],
 'book2': [((XB + 0.6, 1.7, 2.2), (XB + 0.5, 0.95, -0.1), 48), ((XB + 0.65, 1.6, 2.0), (XB + 0.5, 0.95, -0.1), 44)],
 'book3': [((XB - 1.4, 1.9, 2.6), (XB - 0.4, 1.0, -0.3), 52), ((XB - 1.3, 1.8, 2.3), (XB - 0.4, 1.0, -0.3), 48)],
 'princess': [((XB - 1.0, 2.0, 3.6), (XB - 1.5, 1.4, -0.8), 54), ((XB - 1.1, 1.9, 3.2), (XB - 1.6, 1.5, -0.8), 50)],
 'princess2': [((XB - 2.0, 2.2, 1.6), (XB - 2.2, 2.2, -1.1), 46), ((XB - 2.0, 2.2, 1.4), (XB - 2.2, 2.3, -1.1), 42)],
 'austria': [((XA - 0.5, 1.6, 4.5), (XA, 1.6, -4.0), 56), ((XA - 0.4, 1.4, 4.0), (XA, 1.6, -4.0), 54)],
 'austria2': [((XA + 3.0, 2.5, 6.0), (XA + 1.0, 2.5, -10.0), 58), ((XA + 2.8, 2.4, 5.5), (XA + 1.0, 2.8, -10.0), 56)],
 'pov': [((XA + 0.3, 1.0, 2.2), (XA, 1.0, 0.0), 50), ((XA + 0.3, 1.0, 2.0), (XA, 1.0, 0.0), 46)],
 'pov2': [((XA - 1.6, 2.0, 3.2), (XA - 0.8, 1.8, 0.0), 54), ((XA - 1.5, 2.0, 2.9), (XA - 0.8, 1.8, 0.0), 52)],
 'wait': [((XP + 0.5, 2.4, 4.6), (XP, 2.2, -2.0), 56), ((XP + 0.4, 2.3, 4.2), (XP, 2.2, -2.0), 54)],
 'wait2': [((XP - 1.0, 2.6, 2.0), (XP - 1.0, 2.8, -3.0), 50), ((XP - 0.9, 2.6, 1.8), (XP - 1.0, 2.8, -3.0), 46)],
 'wait3': [((XP + 2.4, 1.7, 1.6), (XP + 1.2, 1.5, -0.4), 50), ((XP + 2.3, 1.7, 1.4), (XP + 1.2, 1.5, -0.4), 46)],
 'right': [((XP + 0.8, 1.75, 0.5), (XP + 1.3, 1.65, -0.4), 40), ((XP + 0.82, 1.75, 0.4), (XP + 1.3, 1.65, -0.4), 36)],
 'nope': [((XP, 2.8, 5.0), (XP, 2.8, -2.5), 56), ((XP, 2.8, 4.6), (XP, 2.8, -2.5), 54)],
 'nope2': [((XP + 1.0, 3.0, 2.6), (XP, 3.0, -2.5), 52), ((XP + 0.9, 3.0, 2.3), (XP, 3.0, -2.5), 48)],
 'brioche': [((XK, 2.2, 4.2), (XK, 1.2, -0.6), 54), ((XK, 2.1, 3.8), (XK, 1.2, -0.6), 52)],
 'brioche2': [((XK + 0.9, 1.7, 2.0), (XK + 0.4, 1.3, -0.6), 48), ((XK + 0.85, 1.65, 1.8), (XK + 0.4, 1.3, -0.6), 44)],
 'verdict': [((-0.8, 2.4, 5.6), (0.3, 1.6, -0.5), 56), ((-0.7, 2.3, 5.2), (0.3, 1.6, -0.5), 54)],
 'verdict2': [((1.8, 2.4, 5.4), (0.3, 1.6, -0.5), 56), ((1.6, 2.3, 5.0), (0.3, 1.6, -0.5), 54)],
 'end': [((1.2, 2.4, 6.4), (0.4, 1.5, -0.4), 56), ((1.0, 2.3, 6.0), (0.4, 1.5, -0.4), 56)],
 'end2': [((0.95, 2.25, 5.9), (0.4, 1.45, -0.4), 56), ((0.72, 2.12, 5.25), (0.4, 1.4, -0.4), 56)],
}
SHADOW = {n: ((0, 1.2, 0), 5.0) for n in NAMES}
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
