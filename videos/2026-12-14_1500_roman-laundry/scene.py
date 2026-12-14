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


# Roman laundry (fix-chain, history chain). One shot per sentence + mid-sentence cuts (2c / 2g.9)
SENT_NAMES = ['hook', 'emp', 'nosoap', 'amm', 'jars', 'notclose', 'stomp', 'bro', 'wait', 'right', 'nope', 'france', 'verdict', 'end']
EXTRA = [('hook2', wt(0, 'clothes') - 0.06), ('nosoap2', wt(2, 'no') - 0.06), ('amm2', wt(3, 'it') - 0.06),
         ('jars2', wt(4, 'pee') - 0.06), ('notclose2', wt(5, 'not') - 0.06), ('stomp2', wt(6, 'clothes') - 0.06),
         ('stomp3', wt(6, 'barefoot') - 0.06), ('bro2', wt(7, 'pee') - 0.06), ('wait2', wt(8, 'tax') - 0.06),
         ('nope3', wt(10, 'vespasian') - 0.06), ('amm3', wt(3, 'ammonia') - 0.06), ('nope2', wt(10, 'money') - 0.06), ('france2', wt(11, 'urinals') - 0.06),
         ('verdict2', wt(12, 'chad') - 0.06), ('verdict3', wt(12, 'soyjak') - 0.06), ('end2', wt(13, 'or') - 0.06)]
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

T_PEE0 = wt(0, 'pee'); T_EMP = wt(1, 'emperor'); T_TAX1 = wt(1, 'taxed'); T_NO = wt(2, 'no'); T_SOAP = wt(2, 'soap')
T_AMM = wt(3, 'ammonia'); T_EATS = wt(3, 'eats'); T_GREASE = wt(3, 'grease'); T_JARS = wt(4, 'jars'); T_STREET = wt(4, 'street')
T_NOT = wt(5, 'not'); T_STOMP = wt(6, 'stomp'); T_BARE = wt(6, 'barefoot'); T_BRO = wt(7, 'bro'); T_DANCE = wt(7, 'dance')
T_WAIT = wt(8, 'wait'); T_TAX = wt(8, 'tax'); T_RIGHT = wt(9, 'right'); T_NOPE = wt(10, 'nope'); T_VESP = wt(10, 'vespasian')
T_MONEY = wt(10, 'money'); T_STINK = wt(10, 'stink'); T_FRANCE = wt(11, 'france'); T_URIN = wt(11, 'urinals')
T_VERD = wt(12, 'taxing'); T_BEL = wt(13, 'believe')
T_BALL = T_NOPE

XS, XP, XF = 40.0, 80.0, -40.0
SHOPBG = (0.22, 0.15, 0.1); STREETBG = (0.55, 0.68, 0.85); PALBG = (0.16, 0.1, 0.14); PARBG = (0.12, 0.16, 0.28)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.26, 0.15, 0.07); SKIN = (0.9, 0.72, 0.6); RED = (0.8, 0.15, 0.12)
TERRA = (0.72, 0.4, 0.25); OCHRE = (0.85, 0.65, 0.35); STONE = (0.72, 0.68, 0.6); MARBLE = (0.92, 0.9, 0.86)
PEE = (0.95, 0.82, 0.15); WHITE = (0.95, 0.94, 0.9); PURPLE = (0.45, 0.12, 0.5); GOLD = (0.95, 0.75, 0.2); GRN = (0.15, 0.4, 0.25)
GREASE = (0.35, 0.25, 0.1)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('jars', 'notclose', 'wait', 'right'): return 'street'
    if b in ('emp', 'nope'): return 'palace'
    if b == 'france': return 'paris'
    return 'fullo'
def BG_FOR(t): return {'fullo': SHOPBG, 'street': STREETBG, 'palace': PALBG, 'paris': PARBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'fullo': 0.0, 'street': XS, 'palace': XP, 'paris': XF}[loc(t)]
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


def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), arms=0.0, jaw=0.0, lean=0.0, hair=(0.3, 0.2, 0.12), hands=None, laurel=False, nose=False,
           legs=None):
    Pm = M(Pm, R((1, 0, 0), -0.25*jaw - lean))
    for k, sx in enumerate((-1, 1)):
        lift = 0.0 if legs is None else legs[k]
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, lift, 0.12*lift)), wp(Pm, (sx*0.1, 0.78, 0)), 0.07), SKIN))
    I.append(it(r, 'rb', M(Pm, T(0, 1.0, 0), S(0.29, 0.42, 0.18)), coat, spec=0.2))   # tunic
    hs = 0.15
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(hs)), SKIN))
    I.append(it(r, 'sph', M(Pm, T(0, 1.7, -0.04), S(hs + 0.01, hs*0.8, hs + 0.01)), hair))
    if laurel:
        for k in range(10):
            a = k*2*math.pi/10
            I.append(it(r, 'sph', M(Pm, T(0.165*math.cos(a), 1.73, 0.165*math.sin(a)), S(0.045, 0.025, 0.045)), (0.85, 0.7, 0.2), spec=1.0))
    if jaw > 0.3:
        I.append(it(r, 'sph', M(Pm, T(0, 1.57, hs - 0.01), S(0.05, 0.06*jaw, 0.02)), (0.25, 0.05, 0.05)))
    for ex in (-0.05, 0.05):
        I.append(it(r, 'sph', M(Pm, T(ex, 1.67, hs), S(0.018 + 0.012*jaw)), (0.08, 0.08, 0.1)))
    for sx in (-1, 1):
        if hands is not None and hands[0 if sx < 0 else 1] is not None:
            hd = np.asarray(hands[0 if sx < 0 else 1], float)
        elif nose and sx == -1:
            hd = wp(Pm, (0.0, 1.6, hs + 0.06))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), SKIN))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))

def tub(r, I, x, z, t, liquid=PEE):
    I.append(it(r, 'cyl', M(T(x, 0, z), S(0.75, 0.75, 0.75)), STONE, spec=0.3))
    I.append(it(r, 'cyl', M(T(x, 0.62 + 0.02*math.sin(t*5 + x), z), S(0.68, 0.06, 0.68)), liquid, spec=1.6, shin=70.0))

def cloth(r, I, x, y, z, col, t, spots=0.0, w=0.9, h=1.1):
    sw = 0.08*math.sin(t*2 + x)
    I.append(it(r, 'box', M(T(x, y, z), R((1, 0, 0), sw), T(0, -h/2, 0), S(w, h, 0.03)), col, spec=0.1))
    if spots > 0.01:
        for k in range(5):
            I.append(it(r, 'sph', M(T(x, y, z), R((1, 0, 0), sw), T(-0.3 + 0.15*k, -0.25 - 0.17*(k % 3), 0.02), S(0.09*spots, 0.07*spots, 0.01)), GREASE))

def fullo(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(14, 0.1, 10)), (0.6, 0.55, 0.48), mat=1))
    I.append(it(r, 'box', M(T(0, 3, -3.2), S(14, 6, 0.2)), TERRA))
    I.append(it(r, 'box', M(T(0, 0.5, -3.08), S(14, 1.0, 0.05)), (0.55, 0.2, 0.15)))
    for k in range(4): I.append(it(r, 'cyl', M(T(-4.5 + 3*k, 0, -2.6), S(0.25, 4.0, 0.25)), MARBLE, spec=0.4))
    I.append(it(r, 'box', M(T(-0.95, 0.35, 0), S(0.15, 0.7, 1.8)), STONE)); I.append(it(r, 'box', M(T(0.95, 0.35, 0), S(0.15, 0.7, 1.8)), STONE))
    for x in (-1.9, 0.0, 1.9): tub(r, I, x, 0.0, t)
    # washing line with togas (grease spots vanish on "eats grease")
    I.append(it(r, 'box', M(T(0, 2.9, -1.6), S(6.0, 0.03, 0.03)), DKWOOD))
    spots = 1.0
    if bn == 'amm': spots = 1.0 - ss(T_EATS - 0.05, T_GREASE + 0.3, t)
    if bn in ('stomp', 'bro', 'verdict', 'end', 'hook'): spots = 0.0
    for k, c in enumerate((WHITE, RED, WHITE, (0.3, 0.45, 0.75))):
        cloth(r, I, -2.2 + 1.45*k, 2.88, -1.6, c, t, spots=spots)
    # clothes swirling in the tubs
    for k, x in enumerate((-1.9, 1.9)):
        I.append(it(r, 'box', M(T(x, 0.66, 0.0), R((0, 1, 0), t*1.5 + k), S(0.9, 0.03, 0.5)), WHITE if k else RED))
    # the fuller stomping in the middle tub (bigger + faster in bro / hook)
    fast = 1.8 if bn in ('bro', 'hook', 'end') else 1.0
    ph = t*7*fast
    hop = 0.12*abs(math.sin(ph))*(1.6 if bn == 'bro' else 1.0)
    legs = (0.25*max(0, math.sin(ph)), 0.25*max(0, -math.sin(ph)))
    arms = 1.0 if bn in ('bro', 'hook', 'end', 'stomp') else 0.3
    jaw = 1.0 if (bn == 'stomp' and t > T_BARE) or (bn == 'bro' and t > T_DANCE) else 0.0
    person(r, I, M(T(0, 0.35 + hop, 0.05), R((0, 1, 0), 0.15*math.sin(ph*0.5) if bn == 'bro' else 0.0)), t, coat=(0.75, 0.6, 0.4),
           arms=arms, jaw=jaw, legs=legs, lean=0.15*math.sin(ph) if bn == 'bro' else 0.0)
    I.append(it(r, 'box', M(T(0, 0.66, 0.05), R((0, 1, 0), t), S(0.7, 0.04, 0.5)), WHITE))
    # second worker wringing cloth on the right
    person(r, I, M(T(2.9, 0, 1.0), R((0, 1, 0), -0.8)), t, coat=(0.55, 0.45, 0.35), hair=(0.15, 0.1, 0.08),
           hands=[(2.7, 1.2, 1.35), (2.95, 1.25, 1.45)])
    I.append(it(r, 'cyl', seg((2.62, 1.2, 1.3), (3.05, 1.27, 1.5), 0.06), WHITE))
    if bn == 'nosoap':   # a soap bar that is crossed out
        u = eob(ss(T_NO - 0.1, T_NO + 0.2, t))
        I.append(it(r, 'rb', M(T(-1.0, 1.6, 1.0), S(0.4*u + 0.01, 0.2*u + 0.01, 0.25*u + 0.01)), (0.85, 0.85, 0.95), spec=1.0))
        if t > T_SOAP - 0.1:
            v = eob(ss(T_SOAP - 0.1, T_SOAP + 0.2, t))
            for a in (0.785, -0.785):
                I.append(it(r, 'box', M(T(-1.0, 1.6, 1.2), R((0, 0, 1), a), S(1.2*v + 0.01, 0.1, 0.05)), (0.95, 0.1, 0.1), emis=0.5))

def amphora(r, I, x, z, t, fill=0.5, s=1.0):
    m = M(T(x, 0, z), S(s))
    I.append(it(r, 'sph', M(m, T(0, 0.55, 0), S(0.38, 0.55, 0.38)), TERRA, spec=0.3))
    I.append(it(r, 'cyl', M(m, T(0, 0.95, 0), S(0.15, 0.35, 0.15)), TERRA))
    I.append(it(r, 'cyl', M(m, T(0, 1.28, 0), S(0.2, 0.05, 0.2)), (0.6, 0.32, 0.2)))
    I.append(it(r, 'cyl', M(m, T(0, 1.0 + 0.32*fill, 0), S(0.14, 0.02, 0.14)), PEE, emis=0.4))

def street(r, I, t, bn):
    X = XS
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(16, 0.1, 12)), STONE, mat=5))
    for k in range(3):
        I.append(it(r, 'box', M(T(X - 5 + 5*k, 2.5, -3.5), S(4.6, 5.0, 1.0)), [OCHRE, TERRA, (0.82, 0.75, 0.6)][k]))
        I.append(it(r, 'box', M(T(X - 5 + 5*k, 1.1, -2.98), S(1.2, 2.2, 0.05)), DKWOOD))
    I.append(it(r, 'box', M(T(X - 2.5, 3.6, -2.95), S(1.6, 0.6, 0.05)), WHITE))
    fill = 0.3
    if bn == 'jars': fill = 0.3 + 0.6*ss(T_JARS, T_STREET + 0.5, t)
    if bn in ('notclose', 'wait', 'right'): fill = 1.0
    for k, x in enumerate((-1.2, 0.0, 1.2)):
        amphora(r, I, X + x, -1.5, t, fill=fill if k == 1 else 0.6)
    # passerby: walks up and "fills" the jar (turned away, discreet), then reacts
    if bn == 'jars':
        u = ease((t - st(4) + 0.08)/1.0)
        person(r, I, M(T(X - 2.8 + 2.4*u, 0, -0.6), R((0, 1, 0), math.pi*0.9 if u > 0.95 else 1.2)), t, coat=(0.4, 0.5, 0.7))
    else:
        nose = bn == 'notclose'
        jaw = 1.0 if bn == 'right' or (bn == 'wait' and t > T_TAX) else 0.0
        person(r, I, M(T(X - 1.4, 0, 0.3), R((0, 1, 0), 0.6), R((1, 0, 0), -0.25 if nose else 0.0)), t, coat=(0.4, 0.5, 0.7), nose=nose,
               jaw=jaw, lean=0.3*ss(T_RIGHT, T_RIGHT + 0.15, t) if bn == 'right' else 0.0)
    if bn in ('wait', 'right'):   # tax collector with a wax tablet + coin bag
        person(r, I, M(T(X + 1.6, 0, 0.2), R((0, 1, 0), -0.7)), t, coat=(0.6, 0.6, 0.62), hair=(0.12, 0.1, 0.1),
               hands=[(X + 1.25, 1.25, 0.55), None])
        I.append(it(r, 'box', M(T(X + 1.25, 1.3, 0.6), R((0, 1, 0), -0.7), S(0.35, 0.45, 0.04)), DKWOOD))
        I.append(it(r, 'sph', M(T(X + 2.05, 0.8, 0.3), S(0.2, 0.25, 0.2)), (0.6, 0.45, 0.25)))

def coin(r, I, p, s=1.0, rot=0.0):
    I.append(it(r, 'cyl', M(T(*p), R((1, 0, 0), math.pi/2), R((0, 1, 0), rot), T(0, -0.02*s, 0), S(0.25*s, 0.04*s, 0.25*s)), GOLD, spec=1.6, shin=90.0))

def palace(r, I, t, bn):
    X = XP
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), MARBLE, mat=1, spec=0.6))
    I.append(it(r, 'box', M(T(X, 3, -3.2), S(14, 6, 0.2)), (0.5, 0.2, 0.22)))
    for k in range(5): I.append(it(r, 'cyl', M(T(X - 4 + 2*k, 0, -2.6), S(0.28, 5.0, 0.28)), MARBLE, spec=0.5))
    # throne
    I.append(it(r, 'box', M(T(X, 0.25, -1.4), S(2.2, 0.5, 1.4)), MARBLE))
    I.append(it(r, 'box', M(T(X, 1.6, -2.0), S(1.4, 2.2, 0.2)), GOLD, spec=1.0))
    # coin pile
    for k in range(18):
        a = k*2.4; rr = 0.1 + 0.05*k
        I.append(it(r, 'cyl', M(T(X + 1.6 + 0.4*math.cos(a)*rr*2, 0.03 + 0.04*(k % 5), -0.6 + 0.3*math.sin(a)*rr*2), S(0.2, 0.03, 0.2)), GOLD, spec=1.4))
    # emperor (purple, gold laurel)
    if bn == 'emp':
        u = ease((t - st(1) + 0.08)/0.9)
        hd = [None, (X + 0.55, 1.4 + 0.6*ss(T_TAX1 - 0.1, T_TAX1 + 0.1, t), -0.2)]
        person(r, I, M(T(X, 0.5, -1.2), S(1.05)), t, coat=PURPLE, hair=(0.2, 0.15, 0.1), laurel=True, hands=hd)
        if t > T_TAX1 - 0.1:   # stamps a seal
            I.append(it(r, 'cyl', M(T(X + 0.55, 1.2 + 0.5*ss(T_TAX1 - 0.1, T_TAX1 + 0.1, t), -0.2), S(0.12, 0.25, 0.12)), GOLD, spec=1.2))
    else:   # nope: holds a coin to his son's nose
        hd = [None, (X + 0.55, 1.75, 0.35)]
        person(r, I, M(T(X - 0.1, 0.0, -0.2), R((0, 1, 0), 0.5), S(1.05)), t, coat=PURPLE, hair=(0.2, 0.15, 0.1), laurel=True, hands=hd)
        coin(r, I, (X + 0.6, 1.75, 0.42), s=0.7, rot=t*2)
        sniff = 0.08*math.sin(t*9) if t > T_MONEY else 0.0
        person(r, I, M(T(X + 0.95, 0.0, 0.55), R((0, 1, 0), -2.2), R((1, 0, 0), -0.15 + sniff)), t, coat=(0.85, 0.85, 0.88),
               hair=(0.25, 0.18, 0.1), jaw=1.0 if t > T_STINK else 0.0)

def paris(r, I, t, bn):
    X = XF
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(16, 0.1, 12)), (0.4, 0.4, 0.42), mat=5))
    for k in range(3):
        I.append(it(r, 'box', M(T(X - 5 + 5*k, 3.5, -4.0), S(4.6, 7.0, 1.0)), (0.82, 0.78, 0.68)))
        for j in range(3):
            for i in range(3):
                I.append(it(r, 'box', M(T(X - 6.3 + 5*k + 1.3*i, 1.8 + 1.8*j, -3.48), S(0.6, 1.0, 0.04)), (0.25, 0.3, 0.4), emis=0.25))
    # green street urinal (round screen + little roof)
    u = eob(ss(T_FRANCE - 0.1, T_FRANCE + 0.3, t))
    m = M(T(X, 0, -0.8), S(1.0, u + 0.01, 1.0))
    for k in range(10):
        a = k*2*math.pi/10 + 0.6
        if 3 <= k <= 4: continue   # opening
        I.append(it(r, 'box', M(m, T(0.9*math.cos(a), 1.0, 0.9*math.sin(a)), R((0, 1, 0), -a), S(0.08, 1.6, 0.56)), (0.15, 0.38, 0.25), spec=0.6))
    I.append(it(r, 'cyl', M(m, T(0, 2.3, 0), S(1.15, 0.12, 1.15)), (0.12, 0.32, 0.2), spec=0.6))
    I.append(it(r, 'cyl', M(m, T(0, 2.4, 0), S(0.12, 0.7, 0.12)), (0.12, 0.32, 0.2)))
    I.append(it(r, 'sph', M(m, T(0, 3.15, 0), S(0.15)), (1.0, 0.85, 0.5), emis=1.0))
    # lamp post
    I.append(it(r, 'cyl', M(T(X + 2.4, 0, 0.2), S(0.07, 3.2, 0.07)), (0.1, 0.12, 0.1)))
    I.append(it(r, 'sph', M(T(X + 2.4, 3.3, 0.2), S(0.2)), (1.0, 0.85, 0.5), emis=1.0))
    person(r, I, M(T(X - 2.0, 0, 0.6), R((0, 1, 0), 0.9)), t, coat=(0.2, 0.22, 0.3), hair=(0.1, 0.08, 0.06),
           jaw=1.0 if t > T_URIN else 0.0)

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'street': street(r, I, t, bn)
    elif l == 'palace': palace(r, I, t, bn)
    elif l == 'paris': paris(r, I, t, bn)
    else: fullo(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l == 'fullo':
        fast = 1.8 if bn in ('bro', 'hook', 'end') else 1.0
        cnt = 70 if bn in ('bro', 'hook', 'end', 'stomp') else 25
        for j in range(cnt):   # yellow splashes from the stomping tub
            sd = RNG[j]; u = (t*1.6*fast + sd[0]) % 1.0
            ang = sd[1]*2*math.pi; v = 0.6 + 1.2*sd[2]
            p = (0.6*math.cos(ang)*(0.3 + v*u), 0.66 + 2.2*u*sd[3] + 0.4*u - 2.4*u*u, 0.05 + 0.6*math.sin(ang)*(0.3 + v*u))
            if p[1] > 0.6: out.append([*p, 0.035 + 0.02*sd[4], 0.98, 0.85, 0.2])
        if bn == 'amm':
            for j in range(40):   # ammonia fizz / bubbles
                sd = RNG[400 + j]; u = (t*0.9 + sd[0]) % 1.0
                out.append([-1.9 + (sd[1] - 0.5)*1.2, 0.7 + u*1.8, (sd[2] - 0.5)*1.2, 0.04 + 0.05*u, 0.9, 0.95, 1.0])
    if l == 'street' and bn in ('notclose', 'wait', 'right'):
        for j in range(50):   # green stink clouds
            sd = RNG[800 + j]; u = (t*0.5 + sd[0]) % 1.0
            out.append([XS + (sd[1] - 0.5)*1.4 + 0.3*math.sin(t*2 + j), 1.3 + u*2.0, -1.5 + (sd[2] - 0.5)*1.0, 0.08 + 0.12*u, 0.55, 0.75, 0.2])
    if l == 'palace' and bn == 'nope' and t > T_MONEY:
        for j in range(25):   # sparkles from the coin
            sd = RNG[1200 + j]; u = (t*1.2 + sd[0]) % 1.0
            out.append([XP + 0.6 + (sd[1] - 0.5)*0.6*u*2, 1.75 + (sd[2] - 0.5)*0.6*u*2, 0.45, 0.02*(1 - u) + 0.005, 1.0, 0.95, 0.6])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(urinal=np.array([XF, 1.6, -0.8]), jar=np.array([XS, 1.1, -1.5]))

IMPACTS = sorted([(0.2, 1.0), (T_PEE0, 0.9), (T_EMP, 0.7), (T_TAX1, 0.9), (T_NO, 0.8), (T_SOAP, 0.8), (T_AMM, 0.8), (T_EATS, 0.7),
                  (T_JARS, 0.8), (T_NOT, 0.9), (T_STOMP, 0.9), (T_BARE, 1.0), (T_DANCE, 0.8), (T_RIGHT, 1.0), (T_NOPE, 1.0),
                  (T_MONEY, 0.8), (T_FRANCE, 0.9), (T_URIN, 0.8)])
GLITCH = [T_EMP, T_NOT, T_WAIT, T_FRANCE]

H0 = ((0.5, 1.6, 3.6), (0.0, 1.1, 0.0), 52)   # hook framing (end shot copies it for the loop)
C = {
 'hook': [((0.8, 1.3, 3.0), (0.0, 1.0, 0.0), 50), H0],
 'hook2': [((-1.8, 2.3, 2.6), (0.0, 0.8, 0.0), 50), ((-1.6, 2.2, 2.3), (0.0, 0.8, 0.0), 46)],
 'emp': [((XP + 0.4, 1.8, 3.6), (XP + 0.2, 1.5, -1.2), 52), ((XP + 0.4, 1.9, 3.0), (XP + 0.3, 1.6, -1.2), 46)],
 'nosoap': [((-2.0, 1.9, 5.0), (-0.6, 1.6, 0.0), 54), ((-1.8, 1.8, 4.5), (-0.7, 1.6, 0.2), 52)],
 'nosoap2': [((-0.6, 2.0, 4.0), (-1.0, 1.5, 0.8), 50), ((-0.6, 1.95, 3.7), (-1.0, 1.5, 0.8), 46)],
 'amm': [((-1.9, 2.4, 3.2), (-1.9, 0.9, 0.0), 50), ((-1.8, 2.2, 2.8), (-1.9, 0.9, 0.0), 46)],
 'amm3': [((-2.6, 1.2, 1.6), (-1.9, 0.8, 0.0), 46), ((-2.5, 1.15, 1.45), (-1.9, 0.8, 0.0), 42)],
 'amm2': [((-0.8, 2.5, 2.4), (-0.8, 2.3, -1.6), 50), ((-0.75, 2.45, 2.1), (-0.8, 2.3, -1.6), 46)],
 'jars': [((XS - 0.6, 1.6, 4.6), (XS - 0.4, 1.0, -1.0), 54), ((XS - 0.5, 1.5, 4.2), (XS - 0.3, 1.0, -1.0), 50)],
 'jars2': [((XS + 0.6, 1.8, 1.4), (XS, 1.1, -1.5), 44), ((XS + 0.55, 1.7, 1.2), (XS, 1.1, -1.5), 40)],
 'notclose': [((XS - 0.2, 2.0, 4.4), (XS - 0.6, 1.4, -0.6), 54), ((XS - 0.1, 1.9, 4.0), (XS - 0.6, 1.4, -0.6), 52)],
 'notclose2': [((XS - 1.0, 1.8, 2.4), (XS - 1.3, 1.5, 0.3), 46), ((XS - 0.95, 1.75, 2.2), (XS - 1.3, 1.5, 0.3), 42)],
 'stomp': [((1.2, 1.3, 3.2), (0.0, 0.9, 0.0), 50), ((1.0, 1.25, 2.9), (0.0, 0.9, 0.0), 46)],
 'stomp2': [((-0.9, 1.1, 2.4), (0.0, 0.8, 0.0), 46), ((-0.8, 1.05, 2.2), (0.0, 0.8, 0.0), 42)],
 'stomp3': [((0.3, 0.9, 1.6), (0.0, 0.6, 0.0), 44), ((0.28, 0.85, 1.45), (0.0, 0.6, 0.0), 40)],
 'bro': [((0.0, 1.7, 4.2), (0.0, 1.2, 0.0), 52), ((0.0, 1.6, 3.8), (0.0, 1.2, 0.0), 48)],
 'bro2': [((0.6, 2.2, 2.0), (0.0, 1.9, 0.0), 44), ((0.55, 2.15, 1.8), (0.0, 1.9, 0.0), 40)],
 'wait': [((XS + 0.2, 1.9, 4.4), (XS, 1.3, -0.4), 54), ((XS + 0.2, 1.8, 4.0), (XS, 1.3, -0.4), 50)],
 'wait2': [((XS + 0.4, 1.8, 2.8), (XS + 1.4, 1.4, 0.3), 46), ((XS + 0.35, 1.75, 2.5), (XS + 1.4, 1.4, 0.3), 42)],
 'right': [((XS - 1.05, 1.75, 1.9), (XS - 1.35, 1.62, 0.3), 40), ((XS - 1.08, 1.72, 1.75), (XS - 1.35, 1.62, 0.3), 36)],
 'nope': [((XP + 0.4, 1.9, 4.4), (XP + 0.4, 1.4, -0.4), 54), ((XP + 0.4, 1.8, 4.0), (XP + 0.4, 1.4, -0.4), 50)],
 'nope3': [((XP - 1.6, 1.9, 2.6), (XP + 0.1, 1.6, -0.2), 48), ((XP - 1.5, 1.85, 2.3), (XP + 0.1, 1.6, -0.2), 44)],
 'nope2': [((XP + 0.3, 1.85, 1.9), (XP + 0.7, 1.7, 0.4), 44), ((XP + 0.32, 1.82, 1.7), (XP + 0.7, 1.7, 0.4), 40)],
 'france': [((XF - 1.0, 2.0, 5.5), (XF, 1.5, -0.8), 54), ((XF - 0.8, 1.9, 5.0), (XF, 1.5, -0.8), 52)],
 'france2': [((XF + 1.2, 1.6, 2.8), (XF, 1.4, -0.8), 48), ((XF + 1.1, 1.6, 2.5), (XF, 1.4, -0.8), 44)],
 'verdict': [((0.0, 2.4, 6.0), (0.0, 1.3, 0.0), 56), ((0.0, 2.3, 5.6), (0.0, 1.3, 0.0), 54)],
 'verdict2': [((1.6, 2.2, 5.4), (0.0, 1.3, 0.0), 54), ((1.4, 2.1, 5.0), (0.0, 1.3, 0.0), 52)],
 'verdict3': [((-1.6, 2.2, 5.4), (0.0, 1.3, 0.0), 54), ((-1.4, 2.1, 5.0), (0.0, 1.3, 0.0), 52)],
 'end': [((-1.4, 2.0, 3.4), (0.0, 1.0, 0.0), 50), ((-1.2, 1.9, 3.2), (0.0, 1.0, 0.0), 50)],
 'end2': [H0, ((0.8, 1.3, 3.0), (0.0, 1.0, 0.0), 50)],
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
