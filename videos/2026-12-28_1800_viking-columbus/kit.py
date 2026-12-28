"""Scene kit for the 2026-12-15 batch: timing helpers, shot/J-cut framework (PIPELINE 2h), low-poly people + props."""
import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M
TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']
DUR = min(TM['total'], WORDS[-1]['t0'] + 0.75)      # cut on "wouldn't" + ~0.4 s (2i)
def wt(sent, word, which='t0', occ=0):
    ws = [w for w in WORDS if w['s'] == sent]
    if isinstance(word, int): return ws[word][which]
    k = 0
    for w in ws:
        x = w['w'].strip(".,?!:'").lower()
        if x == word.lower() or (len(word) > 2 and x.startswith(word.lower())):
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
JCUT = 0.28; JCUT_HARD = ('nope', 'wait', 'exactly', 'bro', 'nah', 'fake'); JCUT_MIN_SHOT = 0.45
def apply_jcuts(names, times, skip=()):
    times = list(times); win = []
    for k in range(1, len(names)):
        t = times[k]
        i = next((i for i in range(1, len(SENTS)) if abs(t - st(i)) < 0.15), None)
        if i is None or i in skip: continue
        first = next((w['w'] for w in WORDS if w['s'] == i), '').strip(".,?!:'\"…").lower()
        if first in JCUT_HARD: continue
        new = min(st(i) + JCUT, times[k+1] - JCUT_MIN_SHOT)
        if new <= t + 0.05: continue
        win.append((t, new)); times[k] = new
    return times, win
def build_shots(spec, skip=()):
    """spec = [(sentence, word or None, set name, cam0, cam1)], cam = (eye, target, fov). -> names, times, jwin, cams, sets, sents"""
    names, times, C, SET, SN = [], [], {}, {}, {}
    for (s, w, st_, c0, c1) in spec:
        k = sum(1 for n in names if n.startswith(f's{s:02d}')); n = f's{s:02d}' + 'abcdef'[k]
        names.append(n); times.append(0.0 if not times else (st(s) - 0.08 if w is None else wt(s, w) - 0.06))
        C[n] = (c0, c1); SET[n] = st_; SN[n] = s
    assert times == sorted(times), list(zip(names, times))
    times, win = apply_jcuts(names, times + [DUR], skip)
    return names, times, win, C, SET, SN

WOOD = (0.5, 0.3, 0.15); DKWOOD = (0.28, 0.16, 0.08); SKIN = (0.93, 0.72, 0.58); RED = (0.86, 0.1, 0.08); WHITE = (0.93, 0.93, 0.93)
GOLD = (0.95, 0.72, 0.2); CREAM = (0.93, 0.86, 0.7); NAVY = (0.1, 0.16, 0.42); GREY = (0.45, 0.47, 0.5); BLACK = (0.07, 0.07, 0.08)
ORANGE = (1.0, 0.42, 0.06); GREEN = (0.2, 0.55, 0.2)
def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(14, 22)); r.mesh('cone', g.cone())
    r.mesh('rb', g.superellipsoid(0.25, 0.25, 16, 32)); r.mesh('ico', g.icosphere())
    th = np.linspace(0, 2*math.pi, 25)[:-1]
    r.mesh('ring', g.tube(np.stack([np.cos(th), np.sin(th), 0*th], -1), 0.05, closed=True))
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def seg(p0, p1, r):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d) + 1e-9; u = d/L
    y = np.array([0, 1.0, 0]); ax = np.cross(y, u); s_ = np.linalg.norm(ax); ang = math.atan2(s_, np.dot(y, u))
    Rm = R(ax/s_, ang) if s_ > 1e-6 else (np.eye(4, dtype='f4') if u[1] > 0 else R((1, 0, 0), math.pi))
    return M(T(*p0), Rm, S(r, L, r))
def wp(Mx, p): v = Mx @ np.array([*p, 1.0], 'f4'); return v[:3]
def RY(a): return R((0, 1, 0), a)
def RX(a): return R((1, 0, 0), a)
def RZ(a): return R((0, 0, 1), a)
def box(r, I, c, s, col, rot=None, **kw):
    I.append(it(r, 'box', M(T(*c), rot, S(*s)) if rot is not None else M(T(*c), S(*s)), col, **kw))
def cyl(r, I, p0, p1, rad, col, **kw): I.append(it(r, 'cyl', seg(p0, p1, rad), col, **kw))
def sph(r, I, c, s, col, **kw): I.append(it(r, 'sph', M(T(*c), S(*(s if hasattr(s, '__len__') else (s, s, s)))), col, **kw))
def spike(r, I, base, tip, rad, col, **kw):   # cone with its apex at tip
    L = np.linalg.norm(np.asarray(tip, float) - np.asarray(base, float)); m = seg(tip, base, 1.0)
    I.append(it(r, 'cone', M(m, S(rad, 1, rad)), col, **kw))

def person(r, I, Pm, t, coat=(0.2, 0.2, 0.3), legs=(0.15, 0.15, 0.17), hair=(0.3, 0.2, 0.12), hands=None, hat=None, hatcol=BLACK,
           beard=None, jaw=0.0, lean=0.0, wide=1.0, arms=0.0, cheer=False, skirt=False, flag=0.0, goggles=False, eyes=None, seed=0):
    Pm = M(Pm, RX(-0.25*jaw - lean))
    k = wide
    for sx in (-1, 1):
        if flag > 0.5:
            for j in range(6): cyl(r, I, wp(Pm, (sx*0.12*k, 0.13*j, 0)), wp(Pm, (sx*0.12*k, 0.13*j + 0.13, 0)), 0.1*k, RED if j % 2 == 0 else WHITE)
        elif not skirt: cyl(r, I, wp(Pm, (sx*0.1*k, 0, 0)), wp(Pm, (sx*0.1*k, 0.8, 0)), 0.085*k, legs)
        I.append(it(r, 'rb', M(Pm, T(sx*0.11*k, 0.05, 0.06), S(0.09*k, 0.07, 0.16)), BLACK, spec=0.6))
    if skirt: I.append(it(r, 'cone', M(Pm, T(0, 1.15, 0), S(0.36, -1.05, 0.32)), coat))
    I.append(it(r, 'rb', M(Pm, T(0, 1.08, 0), S(0.28*k, 0.38, 0.19*k)), coat, spec=0.3))
    if flag > 0.5:
        for j, (x, y) in enumerate([(-0.15, 1.3), (0.15, 1.3), (0.0, 1.18), (-0.17, 1.05), (0.17, 1.05), (0.0, 0.92)]):
            for q in (0, math.pi/4): I.append(it(r, 'box', M(Pm, T(x*k, y, 0.2*k), RZ(q), S(0.085, 0.085, 0.03)), WHITE, emis=0.35))
    hs = 0.17
    I.append(it(r, 'sph', M(Pm, T(0, 1.64, 0.02), S(hs, hs*1.1, hs)), SKIN))
    if hair is not None: I.append(it(r, 'sph', M(Pm, T(0, 1.71, -0.045), S(hs + 0.015, hs*0.9, hs)), hair))
    I.append(it(r, 'sph', M(Pm, T(0, 1.63, hs + 0.02), S(0.03, 0.035, 0.04)), mix(SKIN, RED, 0.15)))
    if beard is not None:
        I.append(it(r, 'sph', M(Pm, T(0, 1.48, 0.1), S(0.17, 0.2, 0.12)), beard))
        for sx in (-1, 1): I.append(it(r, 'sph', M(Pm, T(sx*0.06, 1.585, hs + 0.01), RZ(-0.4*sx), S(0.07, 0.028, 0.04)), beard))
    if jaw > 0.3: I.append(it(r, 'sph', M(Pm, T(0, 1.545, hs + (0.06 if beard is not None else -0.01)), S(0.05, 0.07*jaw, 0.03)), (0.25, 0.04, 0.04)))
    for ex in (-0.06, 0.06):
        I.append(it(r, 'sph', M(Pm, T(ex, 1.68, hs - 0.005), S(0.032 + 0.012*jaw, 0.038 + 0.016*jaw, 0.02)), WHITE if eyes is None else eyes, emis=0.2 if eyes is None else 1.0))
        if eyes is None: I.append(it(r, 'sph', M(Pm, T(ex, 1.68, hs + 0.013), S(0.017)), BLACK))
        if goggles: I.append(it(r, 'cyl', M(Pm, T(ex*1.15, 1.69, hs), RX(math.pi/2), S(0.062, 0.04, 0.062)), (0.35, 0.75, 0.8) if eyes is None else eyes, spec=1.6, emis=0.3 if eyes is None else 1.0))
    if hat == 'santa':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.76, 0), S(0.2, 0.07, 0.2)), WHITE))
        tip = wp(Pm, (0.13, 2.1, -0.06)); I.append(it(r, 'cone', M(seg(tip, wp(Pm, (0, 1.8, 0)), 1.0), S(0.18, 1, 0.18)), hatcol))
        sph(r, I, tip, 0.065, WHITE)
    elif hat == 'cap':     # flat soldier cap with brim
        I.append(it(r, 'cyl', M(Pm, T(0, 1.75, 0), S(0.17, 0.13, 0.17)), hatcol)); I.append(it(r, 'box', M(Pm, T(0, 1.77, 0.18), S(0.24, 0.025, 0.14)), BLACK))
    elif hat == 'pilot':
        I.append(it(r, 'sph', M(Pm, T(0, 1.69, -0.03), S(0.2, 0.21, 0.18)), (0.36, 0.2, 0.1)))
        for sx in (-1, 1): I.append(it(r, 'sph', M(Pm, T(sx*0.18, 1.62, 0), S(0.05, 0.08, 0.07)), (0.25, 0.14, 0.07)))
    elif hat == 'bowler':
        I.append(it(r, 'cyl', M(Pm, T(0, 1.77, 0), S(0.25, 0.025, 0.25)), hatcol)); I.append(it(r, 'sph', M(Pm, T(0, 1.8, 0), S(0.17, 0.15, 0.17)), hatcol))
    for j, sx in enumerate((-1, 1)):
        if hands is not None and hands[j] is not None: hd = np.asarray(hands[j], float)
        elif cheer: hd = wp(Pm, (sx*0.42*k, 2.0 + 0.1*math.sin(t*14 + sx + seed), 0.1))
        else: hd = wp(Pm, (sx*0.42*k, 0.92 + arms*(0.5 + 0.5*math.sin(t*10 + sx + seed)), 0.18))
        cyl(r, I, wp(Pm, (sx*0.26*k, 1.38, 0)), hd, 0.065*min(k, 1.25), coat); sph(r, I, hd, 0.075, WHITE if hat == 'santa' else SKIN)
def santa(r, I, Pm, t, flag=0.0, red=1.0, **kw):
    coat = NAVY if flag > 0.5 else mix((0.7, 0.55, 0.38), RED, red)
    person(r, I, Pm, t, coat=coat, legs=coat, hair=WHITE, beard=WHITE, hat='santa', hatcol=coat, wide=1.45, flag=flag, **kw)
    for y, w in ((0.74, 0.42),): I.append(it(r, 'rb', M(Pm, T(0, y, 0), S(w, 0.06, 0.3)), WHITE))
    if flag < 0.5:
        I.append(it(r, 'rb', M(Pm, T(0, 0.98, 0), S(0.42, 0.05, 0.295)), BLACK)); I.append(it(r, 'box', M(Pm, T(0, 0.98, 0.3), S(0.16, 0.13, 0.04)), GOLD, spec=1.2))
        I.append(it(r, 'box', M(Pm, T(0, 1.22, 0.26), S(0.1, 0.4, 0.06)), WHITE))
def kid(r, I, Pm, t, s=0.62, **kw): person(r, I, M(Pm, S(s)), t, **kw)
def carrot(r, I, Pm, s=1.0, col=ORANGE, **kw):   # tip down, 1 unit long, top at y=0
    Q = M(Pm, S(s)); I.append(it(r, 'cone', M(Q, T(0, -1, 0), S(0.24, 1, 0.24)), col, spec=0.4, **kw)); I.append(it(r, 'sph', M(Q, S(0.24, 0.08, 0.24)), col, **kw))
    for j in range(5):
        a = j*1.257; I.append(it(r, 'cone', M(Q, T(0.05*math.cos(a), 0, 0.05*math.sin(a)), RY(-a), RZ(-0.35), T(0, 0.5, 0), S(0.07, -0.5, 0.07)), GREEN))
def can(r, I, Pm, s=1.0, col=WHITE, drip=0.0, band=RED):   # paint can, height 0.8
    Q = M(Pm, S(s)); I.append(it(r, 'cyl', M(Q, S(0.34, 0.8, 0.34)), (0.62, 0.64, 0.68), spec=1.4, shin=60.0)); I.append(it(r, 'cyl', M(Q, T(0, 0.2, 0), S(0.35, 0.4, 0.35)), band))
    I.append(it(r, 'cyl', M(Q, T(0, 0.78, 0), S(0.31, 0.04, 0.31)), col, emis=0.3))
    for j in range(5):
        a = 0.3 + j*0.62; L = drip*(0.25 + 0.14*((j*37) % 5)); p = (0.35*math.cos(a), 0.8, 0.35*math.sin(a))
        if L > 0.01: I.append(it(r, 'rb', M(Q, T(p[0], 0.8 - L/2, p[2]), S(0.05, L/2 + 0.03, 0.04)), col, emis=0.3))
def room(r, I, wall, floor, w=14, z=-3.0, mat=0):
    box(r, I, (0, -0.05, 0), (w, 0.1, 12), floor, spec=0.2, mat=mat); box(r, I, (0, 3.5, z - 0.1), (w, 7, 0.2), wall)
RNG = np.random.default_rng(9).random((4000, 6))
def make_camera(shot_of, C, IMPACTS, vis):
    def camera(t):
        k, n, a, b = shot_of(t); (e0, t0_, f0), (e1, t1_, f1) = C[n]
        u = ease((t - a)/max(0.1, b - a)); e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
        f *= 1 + 0.14*(1 - ease((t - a)/0.28)); sh = kick = 0.0
        for (ti, s_) in IMPACTS:
            d = t - vis(ti)
            if 0 <= d < 0.45: sh = max(sh, 0.03*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
        f *= 1 - kick
        return e + np.array([math.sin(t*0.7)*0.01 + sh*math.sin(t*73), math.sin(t*0.9+1)*0.01 + sh*math.sin(t*57), 0]), tg, f, n
    return camera
