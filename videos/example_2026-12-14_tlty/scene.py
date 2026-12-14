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


# Heroin cough medicine (fix-chain, history chain). One shot per sentence + mid-sentence cuts (2c / 2g.9)
SENT_NAMES = ['hook', 'name', 'ward', 'bayer', 'test', 'named', 'notclose', 'bro', 'wait', 'right', 'nope', 'quit', 'verdict', 'end']
EXTRA = [('hook2', wt(1, 'sold') - 0.06), ('ward2', wt(3, 'terrible') - 0.06), ('bayer2', wt(4, 'cough') - 0.06),
         ('test2', wt(5, 'feel') - 0.06), ('notclose2', wt(7, 'not') - 0.06), ('bro2', wt(8, 'after') - 0.06),
         ('wait2', wt(9, 'safer') - 0.06), ('nope2', wt(11, 'turns') - 0.06), ('quit2', wt(12, '1913') - 0.06),
         ('quit3', wt(12, 'today') - 0.06), ('quit4', wt(12, 'bans') - 0.06), ('verdict2', wt(13, 'chad') - 0.06),
         ('verdict3', wt(13, 'soyjak') - 0.06), ('name2', wt(2, 'sales') - 0.06), ('end2', wt(14, 'hoped') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i + 1) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA   # sentence 0 = brand line, shares the hook shot
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]

# --- J-cuts (owner request 2026-12-14, PIPELINE.md 2h) ---------------------------------------------
# The voice of the next sentence starts BEFORE the picture cuts to its shot, so every cut feels "pulled"
# by the story instead of a hard reset. Only cuts at sentence starts move; mid-sentence cuts stay as they are.
JCUT = 0.28            # how long the next sentence's audio leads the picture (s); 0 = J-cuts off
JCUT_HARD = ('nope', 'wait', 'exactly', 'bro', 'nah')   # sentences starting with a punch word keep a hard cut ON the word
JCUT_SKIP = set()      # extra sentence indices that should keep a hard cut
JCUT_MIN_SHOT = 0.45   # never make a shot shorter than this
def apply_jcuts(names, times):
    """times = shot start times + [DUR] (sorted). Returns (new times, J windows [(voice start, picture cut)])."""
    times = list(times); win = []
    if JCUT <= 0: return times, win
    for k in range(1, len(names)):
        t = times[k]
        i = next((i for i in range(1, len(SENTS)) if abs(t - st(i)) < 0.15), None)
        if i is None or i in JCUT_SKIP: continue
        first = next((w['w'] for w in WORDS if w['s'] == i), '').strip(".,?!:'\"…").lower()
        if first in JCUT_HARD: continue
        new = min(st(i) + JCUT, times[k+1] - JCUT_MIN_SHOT)
        if new <= t + 0.05: continue
        win.append((t, new)); times[k] = new
    return times, win
SHOT_T, JWIN = apply_jcuts(NAMES, SHOT_T)
def vis(t):
    """Map a word time to the moment its picture is on screen (inside a J window -> the cut). Use for things
    that belong to the NEW shot: anchored labels, impacts/shake, flashes. Captions + SFX stay on the voice."""
    for a, b in JWIN:
        if a <= t < b: return b
    return t

def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] in '234' else n

T_SOLD0 = wt(1, 'sold'); T_MED0 = wt(1, 'medicine'); T_NAME = wt(2, 'name'); T_PITCH = wt(2, 'pitch'); T_MILL = wt(3, 'millions')
T_COUGHS = wt(3, 'coughs'); T_BAYER = wt(4, 'bayer'); T_DRUG = wt(4, 'drug'); T_TEST = wt(5, 'testers'); T_HERO = wt(5, 'heroic')
T_NAMED = wt(6, 'named'); T_HEROIN = wt(6, 'heroin'); T_NOT = wt(7, 'not'); T_BRO = wt(8, 'bro'); T_VIBE = wt(8, 'vibe')
T_WAIT = wt(9, 'wait'); T_SAFER = wt(9, 'safer'); T_RIGHT = wt(10, 'right'); T_NOPE = wt(11, 'nope'); T_BODY = wt(11, 'body')
T_TURNS = wt(11, 'turns'); T_MORPH = wt(11, 'morphine'); T_QUIT = wt(12, 'quit'); T_1913 = wt(12, '1913'); T_TODAY = wt(12, 'today')
T_BANS = wt(12, 'bans'); T_VERD = wt(13, 'heroin'); T_FORGET = wt(14, 'know')
T_BALL = T_NOPE

XF, XP, XB = 40.0, 80.0, -40.0
ROOMBG = (0.12, 0.1, 0.12); FACBG = (0.18, 0.18, 0.2); SHOPBG = (0.2, 0.15, 0.1); BODYBG = (0.03, 0.04, 0.08)
WOOD = (0.45, 0.28, 0.14); DKWOOD = (0.26, 0.15, 0.07); SKIN = (0.9, 0.72, 0.6); RED = (0.85, 0.12, 0.1)
GLASS = (0.45, 0.25, 0.08); CREAM = (0.95, 0.9, 0.78); WHITE = (0.95, 0.95, 0.95); BLUE = (0.25, 0.5, 1.0); GOLD = (0.95, 0.75, 0.2)
CAPE = (0.85, 0.1, 0.12)

def loc(t):
    b = base(shot_of(t)[1])
    if b in ('name', 'bayer', 'test', 'named', 'bro', 'quit'): return 'fac'
    if b in ('notclose', 'wait', 'right'): return 'shop'
    if b == 'nope': return 'body'
    return 'room'
def BG_FOR(t): return {'room': ROOMBG, 'fac': FACBG, 'shop': SHOPBG, 'body': BODYBG}[loc(t)]
def SHADOW_FOR(n, t):
    c = {'room': 0.0, 'fac': XF, 'shop': XP, 'body': XB}[loc(t)]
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
        if hands is not None and hands[0 if sx < 0 else 1] is not None:
            hd = np.asarray(hands[0 if sx < 0 else 1], float)
        elif cheer:
            hd = wp(Pm, (sx*0.35, 2.05 + 0.08*math.sin(t*14 + sx), 0.05))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))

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
        if hands is not None and hands[0 if sx < 0 else 1] is not None:
            hd = np.asarray(hands[0 if sx < 0 else 1], float)
        elif cheer:
            hd = wp(Pm, (sx*0.35, 2.05 + 0.08*math.sin(t*14 + sx), 0.05))
        else:
            lift = arms*(0.5 + 0.5*math.sin(t*10 + sx))
            hd = wp(Pm, (sx*0.42, 0.95 + 0.9*lift, 0.15))
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.25, 1.4, 0)), hd, 0.055), coat))
        I.append(it(r, 'sph', M(T(*hd), S(0.06)), SKIN))


def bottle(r, I, p, s=1.0, rot=0.0, label=True, ax=(0, 0, 1)):
    m = M(T(*p), R(ax, rot), S(s))
    I.append(it(r, 'cyl', M(m, S(0.22, 0.6, 0.22)), GLASS, spec=1.6, shin=90.0))
    I.append(it(r, 'sph', M(m, T(0, 0.6, 0), S(0.22, 0.12, 0.22)), GLASS, spec=1.6, shin=90.0))
    I.append(it(r, 'cyl', M(m, T(0, 0.65, 0), S(0.08, 0.22, 0.08)), GLASS, spec=1.6))
    I.append(it(r, 'cyl', M(m, T(0, 0.85, 0), S(0.07, 0.1, 0.07)), (0.75, 0.6, 0.4)))
    if label: I.append(it(r, 'box', M(m, T(0, 0.3, 0.2), S(0.3, 0.26, 0.04)), CREAM))

def room(r, I, t, bn):
    I.append(it(r, 'box', M(T(0, -0.05, 0), S(14, 0.1, 10)), WOOD, spec=0.2))
    I.append(it(r, 'box', M(T(0, 3, -3.1), S(14, 6, 0.1)), (0.35, 0.3, 0.38)))
    for k in range(6): I.append(it(r, 'box', M(T(-5 + 2*k, 3, -3.04), S(0.2, 6, 0.02)), (0.42, 0.36, 0.45)))
    ward = bn == 'ward'
    beds = [(-2.4, -1.4), (0.0, -1.4), (2.4, -1.4), (-2.4, 1.6), (2.4, 1.6)] if ward else [(0.0, -1.0)]
    for k, (x, z) in enumerate(beds):
        I.append(it(r, 'box', M(T(x, 0.35, z), S(1.4, 0.3, 2.2)), (0.85, 0.85, 0.88)))
        I.append(it(r, 'box', M(T(x, 0.55, z - 0.9), S(1.0, 0.15, 0.4)), WHITE))
        I.append(it(r, 'box', M(T(x, 0.9, z - 1.1), S(1.4, 1.1, 0.08)), DKWOOD))
        # patient sitting up, coughing (jolt)
        ph = (t*1.7 + k*0.37) % 1.0
        jolt = 0.35*math.exp(-ph*8)
        person(r, I, M(T(x, 0.15, z - 0.55), R((1, 0, 0), jolt), S(0.85)), t, coat=(0.9, 0.9, 0.85), hair=(0.35, 0.25, 0.15),
               jaw=1.0 if ph < 0.15 else 0.0)
    if not ward:
        I.append(it(r, 'box', M(T(1.4, 0.45, -0.6), S(0.7, 0.9, 0.7)), DKWOOD))   # night table
        # the bottle slams down on the table in the hook, spoon on the side
        u = 1.0
        if bn == 'hook': u = ss(0.0, 0.25, t)
        y = 0.9 + 1.5*(1 - u)
        glow = 0.4 + 0.3*math.sin(t*8) if bn in ('hook', 'end', 'verdict') else 0.0
        bottle(r, I, (1.4, y, -0.6), s=1.0)
        I.append(it(r, 'sph', M(T(1.4, y + 0.4, -0.38), S(0.17, 0.17, 0.02)), (1.0, 0.85, 0.3), emis=glow))
        I.append(it(r, 'box', M(T(1.0, 0.92, -0.35), R((0, 1, 0), 0.6), S(0.45, 0.02, 0.06)), (0.8, 0.8, 0.85), spec=1.4))
        # doctor in a dark coat holding a spoon out
        person(r, I, M(T(1.9, 0, 0.5), R((0, 1, 0), -1.0)), t, coat=(0.12, 0.12, 0.15), hair=(0.5, 0.48, 0.45),
               hands=[(1.4, 1.25, 0.15), None], hat=(0.08, 0.08, 0.08) if bn == 'hook' else None)
        I.append(it(r, 'sph', M(T(1.35, 1.27, 0.08), S(0.09, 0.03, 0.06)), (0.8, 0.8, 0.85), spec=1.4))

def fac(r, I, t, bn):
    X = XF
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.4, 0.4, 0.42), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.2)), (0.32, 0.33, 0.36)))
    for k in range(4): I.append(it(r, 'box', M(T(X - 4.5 + 3*k, 3.5, -3.0), S(1.6, 1.2, 0.05)), (0.6, 0.7, 0.8), emis=0.35))
    # conveyor belt with bottles sliding by
    I.append(it(r, 'box', M(T(X, 0.7, -1.2), S(8.0, 0.15, 0.9)), (0.15, 0.15, 0.17)))
    for k in range(4): I.append(it(r, 'cyl', M(T(X - 3.5 + 2.3*k, 0, -1.2), S(0.1, 0.7, 0.1)), (0.3, 0.3, 0.33)))
    speed = 1.6 if bn in ('bayer', 'quit') and not (bn == 'quit' and t > T_QUIT) else 0.6
    if bn == 'quit' and t > T_QUIT: speed = 0.0
    for k in range(10):
        x = X - 4 + ((k*0.8 + t*speed) % 8.0)
        bottle(r, I, (x, 0.78, -1.2), s=0.7)
    # crates stamped shut when it quits
    if bn == 'quit':
        for k in range(3):
            I.append(it(r, 'box', M(T(X - 2.2 + 1.1*k, 0.4, 0.9), S(0.9, 0.8, 0.9)), WOOD))
        if t > T_QUIT - 0.05:
            v = eob(ss(T_QUIT - 0.05, T_QUIT + 0.25, t))
            for a in (0.785, -0.785):
                I.append(it(r, 'box', M(T(X, 1.5, -0.4), R((0, 0, 1), a), S(4.0*v + 0.01, 0.3, 0.05)), (0.95, 0.1, 0.1), emis=0.5))
        if t > T_TODAY - 0.1:   # judge's gavel = law
            u = ss(T_BANS - 0.2, T_BANS + 0.02, t)
            hp = (X + 1.8, 1.3 + 0.8*(1 - u), 0.6)
            I.append(it(r, 'box', M(T(X + 1.8, 0.45, 0.6), S(1.2, 0.9, 0.9)), DKWOOD))
            I.append(it(r, 'cyl', M(T(*hp), R((0, 0, 1), math.pi/2), T(0, -0.3, 0), S(0.15, 0.6, 0.15)), (0.4, 0.22, 0.1)))
            I.append(it(r, 'cyl', M(T(hp[0] + 0.35, hp[1], hp[2]), R((0, 0, 1), -0.3*(1 - u)), S(0.04, 0.6, 0.04)), (0.4, 0.22, 0.1)))
    # testers in lab coats; the hero pose + cape on "heroic"
    hero = (bn == 'test' and t > T_HERO - 0.1) or bn in ('named', 'bro')
    for k in range(2):
        px = X - 1.0 + 2.0*k
        Pm = M(T(px, 0, 0.6), R((0, 1, 0), 0.2 - 0.4*k))
        if hero and k == 0:
            hd = [wp(Pm, (-0.45, 1.85, 0.1)), wp(Pm, (0.45, 1.85, 0.1))]
            sw = 0.2*math.sin(t*6)
            I.append(it(r, 'box', M(Pm, T(0, 1.4, -0.22), R((1, 0, 0), 0.25 + sw), T(0, -0.6, 0), S(0.7, 1.2, 0.03)), CAPE))
            jaw = 1.0 if bn == 'bro' and t > T_VIBE else 0.0
            person(r, I, M(Pm, T(0, 0.1*abs(math.sin(t*4)), 0)), t, coat=WHITE, hands=hd, hair=(0.3, 0.2, 0.12), jaw=jaw,
                   lean=0.2*abs(math.sin(t*9)) if bn == 'bro' and t > T_VIBE else 0.0)
        else:
            sip = bn == 'test' and k == 0 and t < T_HERO - 0.1
            hd = [wp(Pm, (0.0, 1.55, 0.25)), None] if sip else None
            person(r, I, Pm, t, coat=WHITE, hands=hd, hair=(0.15, 0.12, 0.1), jaw=1.0 if bn == 'named' and t > T_HEROIN and k == 1 else 0.0)
            if sip: I.append(it(r, 'cyl', M(T(*wp(Pm, (0.0, 1.5, 0.28))), S(0.06, 0.12, 0.06)), (0.8, 0.9, 1.0), spec=1.5))
    # big name plate swings down on "named it heroin"
    if bn in ('named', 'name', 'bro'):
        tt = T_NAMED if bn == 'named' else (T_NAME if bn == 'name' else -9)
        u = eob(ss(tt - 0.1, tt + 0.35, t))
        I.append(it(r, 'box', M(T(X, 3.1 + 2.0*(1 - u), -2.4), S(3.4, 0.9, 0.12)), GOLD, spec=1.2, emis=0.15))
        I.append(it(r, 'box', M(T(X, 3.1 + 2.0*(1 - u), -2.33), S(3.1, 0.65, 0.05)), (0.15, 0.1, 0.08)))

def shop(r, I, t, bn):
    X = XP
    I.append(it(r, 'box', M(T(X, -0.05, 0), S(14, 0.1, 10)), (0.4, 0.3, 0.2), mat=1))
    I.append(it(r, 'box', M(T(X, 3, -3.1), S(14, 6, 0.2)), (0.38, 0.28, 0.2)))
    n_extra = int(14*ss(T_NOT - 0.1, T_NOT + 0.6, t)) if bn == 'notclose' else 0
    for row in range(4):
        y = 0.9 + 0.8*row
        I.append(it(r, 'box', M(T(X, y - 0.05, -2.6), S(5.4, 0.06, 0.6)), DKWOOD))
        for k in range(9):
            bottle(r, I, (X - 2.4 + 0.6*k, y, -2.6), s=0.55)
    I.append(it(r, 'box', M(T(X, 0.55, -0.5), S(4.0, 1.1, 1.0)), WOOD))   # counter
    for k in range(n_extra):   # more and more bottles pile onto the counter
        bottle(r, I, (X - 1.6 + 0.25*k, 1.1, -0.5 + 0.15*((k % 3) - 1)), s=0.45)
    # pharmacist hands a bottle to a mother; doctor's note
    person(r, I, M(T(X + 0.4, 0, -1.4)), t, coat=WHITE, hair=(0.55, 0.55, 0.55),
           hands=[(X + 0.1, 1.3, -0.5), None] if bn in ('wait', 'right') else None)
    if bn in ('wait', 'right'): bottle(r, I, (X + 0.0, 1.15, -0.35), s=0.6)
    jaw = 1.0 if bn == 'right' else 0.0
    person(r, I, M(T(X - 1.0, 0, 0.6), R((0, 1, 0), 0.3)), t, coat=(0.5, 0.3, 0.45), hair=(0.45, 0.25, 0.12), jaw=jaw,
           lean=0.3*ss(T_RIGHT, T_RIGHT + 0.15, t) if bn == 'right' else 0.0, cheer=bn == 'wait' and t > T_SAFER)

def body(r, I, t, bn):
    X = XB
    # big glass body outline with a glowing molecule stream: blue (heroin) enters, turns red (morphine) in the middle
    Pm = M(T(X, 0, -0.5), S(2.6))
    I.append(it(r, 'rb', M(Pm, T(0, 1.05, 0), S(0.3, 0.42, 0.18)), (0.5, 0.7, 0.9), alpha=0.25, order=2))
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(0.16)), (0.5, 0.7, 0.9), alpha=0.25, order=2))
    for sx in (-1, 1):
        I.append(it(r, 'cyl', seg(wp(Pm, (sx*0.1, 0, 0)), wp(Pm, (sx*0.1, 0.78, 0)), 0.18), (0.5, 0.7, 0.9), alpha=0.2, order=2))
    I.append(it(r, 'sph', M(T(X + 0.25, 2.9, -0.4), S(0.45, 0.3, 0.3)), (0.55, 0.2, 0.2), emis=0.3))   # liver-ish organ
    I.append(it(r, 'sph', M(T(X, 4.3, -0.4), S(0.32, 0.28, 0.3)), (0.85, 0.6, 0.65), emis=0.2))   # brain

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); bn = base(n)
    I = []
    l = loc(t)
    if l == 'fac': fac(r, I, t, bn)
    elif l == 'shop': shop(r, I, t, bn)
    elif l == 'body': body(r, I, t, bn)
    else: room(r, I, t, bn)
    return I

RNG = np.random.default_rng(9).random((4000, 6))
def particles(t):
    k, n, a, b = shot_of(t); bn = base(n)
    out = []
    l = loc(t)
    if l == 'room':
        beds = [(-2.4, -1.4), (0.0, -1.4), (2.4, -1.4), (-2.4, 1.6), (2.4, 1.6)] if bn == 'ward' else [(0.0, -1.0)]
        for k2, (x, z) in enumerate(beds):   # cough puffs
            ph = (t*1.7 + k2*0.37) % 1.0
            if ph < 0.5:
                for j in range(12):
                    sd = RNG[k2*20 + j]
                    out.append([x + (sd[0] - 0.5)*0.4*ph*4, 1.55 + (sd[1] - 0.3)*0.3*ph*4, z - 0.3 + ph*1.6 + sd[2]*0.3,
                                0.05 + 0.08*ph, 0.85, 0.85, 0.88])
    if l == 'body':
        # molecule stream: from mouth down to the organ (blue), then up to the brain (red)
        for j in range(60):
            sd = RNG[300 + j]; u = (t*0.45 + sd[0]) % 1.0
            if u < 0.5:
                v = u/0.5; p = lerp((XB, 4.0, -0.1), (XB + 0.25, 2.9, -0.4), v)
                col = (0.3, 0.55, 1.0)
            else:
                v = (u - 0.5)/0.5; p = lerp((XB + 0.25, 2.9, -0.4), (XB, 4.3, -0.4), v) + np.array([0.3*math.sin(v*math.pi), 0, 0])
                col = (1.0, 0.2, 0.15)
            p = p + (np.array(sd[1:4]) - 0.5)*0.25
            out.append([*p, 0.06, *col])
    if l == 'fac' and bn == 'test' and t > T_HERO - 0.1:
        for j in range(30):   # hero sparkles
            sd = RNG[1000 + j]; u = (t*1.5 + sd[0]) % 1.0
            out.append([XF - 1.0 + (sd[1] - 0.5)*1.6, 0.5 + sd[2]*2.0 + u*0.4, 0.8, 0.03*(1 - u) + 0.005, 1.0, 0.9, 0.4])
    if not out: return np.zeros((0, 7), 'f4')
    return np.array(out, 'f4')

def arrows(t): return []
def anchors(t):
    return dict(mol_in=np.array([XB, 3.6, -0.2]), mol_out=np.array([XB + 0.2, 3.8, -0.4]), bottle=np.array([1.4, 1.5, -0.6]), plate=np.array([XF, 3.1, -2.3]))

IMPACTS = sorted([(0.2, 1.0), (T_SOLD0, 0.8), (T_MED0, 0.8), (T_NAME, 0.7), (T_PITCH, 0.8), (T_MILL, 0.7), (T_COUGHS, 0.8),
                  (T_BAYER, 0.8), (T_DRUG, 0.7), (T_HERO, 1.0), (T_HEROIN, 1.0), (T_NOT, 0.9), (T_VIBE, 0.8), (T_SAFER, 0.7),
                  (T_RIGHT, 1.0), (T_NOPE, 1.0), (T_MORPH, 1.0), (T_QUIT, 0.9), (T_1913, 0.7), (T_BANS, 1.0)])
GLITCH = [T_NAME, T_NOT, T_WAIT, T_QUIT]

H0 = ((0.7, 1.4, 3.4), (1.2, 1.2, -0.6), 50)   # hook framing (last shot copies it for the loop)
C = {
 'hook': [((1.0, 1.2, 2.6), (1.3, 1.1, -0.6), 46), H0],
 'hook2': [((-0.6, 1.9, 4.6), (0.6, 1.2, -0.6), 54), ((-0.5, 1.85, 4.2), (0.6, 1.2, -0.6), 50)],
 'name': [((XF, 2.4, 4.6), (XF, 2.6, -2.0), 54), ((XF, 2.4, 4.2), (XF, 2.7, -2.0), 50)],
 'ward': [((0.0, 3.2, 6.5), (0.0, 0.9, 0.0), 56), ((0.0, 3.0, 6.0), (0.0, 0.9, 0.0), 54)],
 'ward2': [((-1.2, 1.5, 3.4), (-2.4, 1.2, 1.2), 48), ((-1.25, 1.45, 3.1), (-2.4, 1.2, 1.2), 44)],
 'bayer': [((XF - 2.6, 2.0, 3.8), (XF, 0.9, -1.2), 54), ((XF - 2.3, 1.9, 3.4), (XF, 0.9, -1.2), 50)],
 'bayer2': [((XF + 0.8, 1.2, 0.6), (XF, 0.95, -1.2), 46), ((XF + 0.7, 1.15, 0.45), (XF, 0.95, -1.2), 42)],
 'test': [((XF - 0.2, 1.7, 3.8), (XF - 0.4, 1.3, 0.4), 52), ((XF - 0.3, 1.65, 3.4), (XF - 0.5, 1.3, 0.4), 48)],
 'test2': [((XF - 1.4, 1.0, 2.8), (XF - 1.0, 1.4, 0.6), 50), ((XF - 1.35, 0.95, 2.5), (XF - 1.0, 1.4, 0.6), 46)],
 'named': [((XF + 0.5, 2.2, 5.0), (XF, 2.0, -1.0), 56), ((XF + 0.4, 2.1, 4.6), (XF, 2.1, -1.0), 54)],
 'notclose': [((XP, 2.0, 4.2), (XP, 1.5, -1.2), 54), ((XP, 1.9, 3.8), (XP, 1.4, -1.0), 52)],
 'notclose2': [((XP - 1.8, 1.8, 2.2), (XP - 0.6, 1.2, -0.5), 46), ((XP - 1.7, 1.75, 2.0), (XP - 0.6, 1.2, -0.5), 42)],
 'bro': [((XF - 0.6, 1.8, 3.6), (XF - 1.0, 1.4, 0.6), 52), ((XF - 0.6, 1.75, 3.2), (XF - 1.0, 1.4, 0.6), 48)],
 'bro2': [((XF - 0.9, 1.75, 2.1), (XF - 1.0, 1.65, 0.6), 42), ((XF - 0.92, 1.72, 1.9), (XF - 1.0, 1.65, 0.6), 38)],
 'wait': [((XP - 0.4, 1.9, 4.0), (XP - 0.4, 1.4, -0.4), 54), ((XP - 0.4, 1.85, 3.6), (XP - 0.4, 1.4, -0.4), 50)],
 'wait2': [((XP + 0.9, 1.6, 2.0), (XP + 0.0, 1.3, -0.35), 46), ((XP + 0.85, 1.55, 1.8), (XP + 0.0, 1.3, -0.35), 42)],
 'right': [((XP - 0.9, 1.75, 2.3), (XP - 1.05, 1.64, 0.6), 40), ((XP - 0.92, 1.72, 2.1), (XP - 1.05, 1.64, 0.6), 36)],
 'nope': [((XB + 1.8, 3.0, 7.6), (XB, 3.0, -0.4), 54), ((XB + 1.6, 3.0, 7.0), (XB, 3.0, -0.4), 52)],
 'nope2': [((XB + 0.8, 3.5, 4.2), (XB + 0.1, 3.5, -0.4), 50), ((XB + 0.7, 3.5, 3.8), (XB + 0.1, 3.6, -0.4), 46)],
 'quit': [((XF - 0.5, 2.2, 5.0), (XF, 1.1, -0.6), 54), ((XF - 0.4, 2.1, 4.6), (XF, 1.1, -0.6), 52)],
 'quit2': [((XF + 0.8, 1.5, 3.4), (XF, 1.3, -0.4), 48), ((XF + 0.7, 1.45, 3.1), (XF, 1.3, -0.4), 44)],
 'quit3': [((XF + 0.2, 2.0, 4.2), (XF + 1.4, 1.0, 0.4), 52), ((XF + 0.3, 1.95, 3.9), (XF + 1.5, 1.0, 0.4), 48)],
 'quit4': [((XF + 2.6, 1.4, 2.6), (XF + 1.8, 1.0, 0.6), 44), ((XF + 2.55, 1.35, 2.4), (XF + 1.8, 1.0, 0.6), 40)],
 'verdict': [((0.4, 2.4, 6.0), (0.6, 1.3, -0.6), 56), ((0.4, 2.3, 5.6), (0.6, 1.3, -0.6), 54)],
 'verdict2': [((2.2, 2.2, 5.4), (0.8, 1.3, -0.6), 54), ((2.0, 2.1, 5.0), (0.8, 1.3, -0.6), 52)],
 'verdict3': [((-1.2, 2.2, 5.4), (0.6, 1.3, -0.6), 54), ((-1.0, 2.1, 5.0), (0.6, 1.3, -0.6), 52)],
 'end': [((-0.2, 1.7, 4.0), (0.9, 1.2, -0.6), 52), ((-0.1, 1.65, 3.8), (0.9, 1.2, -0.6), 50)],
 'end2': [H0, ((1.0, 1.2, 2.6), (1.3, 1.1, -0.6), 46)],
 'name2': [((XF + 0.6, 3.0, 2.6), (XF, 3.1, -2.4), 46), ((XF + 0.5, 3.0, 2.3), (XF, 3.1, -2.4), 42)],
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
        d = t - vis(ti)   # J-cut
        if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    e = e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0])
    return e, tg, f, n
