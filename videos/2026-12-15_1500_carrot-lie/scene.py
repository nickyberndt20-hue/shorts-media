"""The carrot lie (guess-first, brand TLTY 2i). Sets: night (night fighter), kitchen, stage (A/B/C), press, street (blackout)."""
from kit import *
HERO = ((0.9, 1.0, 3.9), (0.1, 0.98, 0.0), 50)
HERO0 = ((0.75, 1.0, 3.4), (0.1, 1.02, 0.0), 48)
SPEC = [
 (0, None, 'night', HERO0, HERO),
 (1, None, 'kitchen', ((0.2, 1.5, 3.9), (0.0, 1.25, 0.0), 52), ((0.1, 1.5, 3.5), (0.0, 1.25, 0.0), 50)),
 (1, 'war', 'kitchen', ((-0.9, 1.6, 2.4), (-0.45, 1.5, 0.0), 48), ((-0.8, 1.6, 2.1), (-0.45, 1.5, 0.0), 46)),
 (2, None, 'night', ((-4.5, 1.8, 6.5), (0.8, 0.4, 0.0), 54), ((-3.6, 1.5, 5.8), (0.8, 0.4, 0.0), 52)),
 (2, 'bombers', 'night', ((-3.6, 1.3, 1.9), (2.0, 0.7, -0.4), 54), ((-3.2, 1.25, 1.7), (2.5, 0.8, -0.5), 50)),
 (3, None, 'night', ((0.5, 1.35, 2.4), (-0.15, 1.0, 0.0), 44), ((0.4, 1.3, 2.1), (-0.15, 1.0, 0.0), 42)),
 (4, None, 'stage', ((-1.6, 1.6, 3.2), (-1.6, 1.35, 0.0), 48), ((-1.6, 1.6, 2.9), (-1.6, 1.35, 0.0), 48)),
 (4, 'b', 'stage', ((0.0, 1.6, 3.2), (0.0, 1.35, 0.0), 48), ((0.0, 1.6, 2.9), (0.0, 1.35, 0.0), 48)),
 (4, 'c', 'stage', ((1.6, 1.6, 3.2), (1.6, 1.35, 0.0), 48), ((1.6, 1.6, 2.9), (1.6, 1.35, 0.0), 48)),
 (4, 99, 'stage', ((0.0, 1.9, 7.4), (0.0, 1.3, 0.0), 54), ((0.0, 1.8, 6.6), (0.0, 1.3, 0.0), 54)),
 (5, None, 'press', ((0.6, 1.8, 4.6), (0.0, 1.35, 0.0), 54), ((0.5, 1.7, 4.2), (0.0, 1.35, 0.0), 52)),
 (5, 'carrots', 'press', ((-0.5, 1.3, 2.9), (0.15, 1.65, 0.0), 52), ((-0.4, 1.3, 2.6), (0.15, 1.65, 0.0), 50)),
 (6, None, 'press', ((1.9, 1.9, 3.4), (0.3, 1.5, 0.2), 50), ((1.7, 1.85, 3.1), (0.3, 1.5, 0.2), 48)),
 (6, 'vegetable', 'press', ((0.95, 1.5, 2.7), (0.95, 1.33, 0.5), 48), ((0.95, 1.5, 2.5), (0.95, 1.33, 0.5), 46)),
 (7, None, 'street', ((0.2, 1.7, 5.0), (0.0, 1.35, 0.0), 54), ((0.1, 1.7, 4.6), (0.0, 1.35, 0.0), 52)),
 (7, 'see', 'street', ((1.5, 1.5, 3.0), (0.65, 1.4, 0.3), 50), ((1.4, 1.5, 2.7), (0.65, 1.4, 0.3), 48)),
 (8, None, 'night', ((1.8, 1.4, 3.6), (0.0, 0.85, 0.0), 50), ((1.6, 1.35, 3.2), (0.0, 0.85, 0.0), 48)),
 (8, 'super', 'night', ((1.3, 1.25, 1.35), (-0.2, 1.1, 0.0), 44), ((1.2, 1.25, 1.2), (-0.2, 1.1, 0.0), 42)),
 (9, None, 'night', ((0.75, 1.15, 1.2), (-0.2, 1.08, 0.0), 42), ((0.7, 1.15, 1.0), (-0.2, 1.08, 0.0), 38)),
 (10, None, 'stage', ((1.6, 1.4, 2.7), (1.6, 1.4, 0.0), 48), ((1.6, 1.4, 2.4), (1.6, 1.4, 0.0), 46)),
 (10, 'secret', 'night', ((3.9, 1.0, 1.5), (1.2, 0.35, 0.0), 46), ((3.6, 0.9, 1.4), (1.2, 0.35, 0.0), 44)),
 (10, 'plane', 'night', ((-2.2, 2.4, 6.4), (1.4, 0.5, 0.0), 54), ((-1.8, 2.2, 5.9), (1.6, 0.5, 0.0), 54)),
 (11, None, 'press', ((-1.3, 1.7, 3.6), (0.0, 1.4, 0.0), 52), ((-1.1, 1.65, 3.2), (0.0, 1.4, 0.0), 50)),
 (11, 'fell', 'press', ((0.0, 1.7, 2.6), (0.0, 1.55, 0.0), 46), ((0.0, 1.68, 2.3), (0.0, 1.55, 0.0), 44)),
 (12, None, 'kitchen', ((0.9, 1.5, 3.0), (-0.1, 1.3, 0.1), 50), ((0.8, 1.45, 2.7), (-0.1, 1.3, 0.1), 48)),
 (13, None, 'kitchen', ((0.3, 1.5, 3.1), (0.33, 1.4, 0.5), 48), ((0.3, 1.45, 2.8), (0.33, 1.4, 0.5), 48)),
 (13, 'night', 'kitchen', ((0.2, 1.5, 2.8), (0.35, 1.4, 0.5), 46), ((0.25, 1.45, 2.5), (0.35, 1.4, 0.5), 46)),
 (14, None, 'night', ((0.3, 1.5, 5.2), (0.2, 0.4, 0.0), 54), ((0.3, 1.4, 4.8), (0.2, 0.4, 0.0), 52)),
 (14, 'chad', 'night', ((2.6, 1.5, 4.8), (0.2, 0.4, 0.0), 54), ((2.4, 1.4, 4.5), (0.2, 0.4, 0.0), 52)),
 (14, 'soyjak', 'night', ((-2.4, 1.5, 4.8), (0.2, 0.4, 0.0), 54), ((-2.2, 1.4, 4.5), (0.2, 0.4, 0.0), 52)),
 (15, None, 'night', ((-0.6, 1.1, 4.4), (0.1, 0.6, 0.0), 52), ((-0.4, 1.05, 4.1), (0.1, 0.6, 0.0), 50)),
 (15, 'hoped', 'night', HERO, HERO0),
]
import kit as _k
_wt = _k.wt
def _w2(s, w, *a, **k): return en(4) + 0.06 if w == 99 else _wt(s, w, *a, **k)   # 99 = the "guess" pause after "machine"
_k.wt = _w2
NAMES, SHOT_T, JWIN, C, SETOF, SOF = build_shots(SPEC)
_k.wt = _wt
def vis(t):
    for a, b in JWIN:
        if a <= t < b: return b
    return t
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
T_BALL = wt(10, 'nope'); T_SECRET = wt(10, 'secret'); T_PAUSE = en(4); T_C = wt(10, 'c')
BGS = dict(night=(0.11, 0.17, 0.4), kitchen=(0.4, 0.35, 0.28), stage=(0.1, 0.06, 0.2), press=(0.2, 0.22, 0.28), street=(0.03, 0.05, 0.12))
def BG_FOR(t): return BGS[SETOF[shot_of(t)[1]]]
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (18.0, 70.0)
DRAB = (0.4, 0.5, 0.62)
def plane(r, I, t, s):
    P = M(T(0, 0.12*math.sin(t*2.3), 0), RX(0.1*math.sin(t*1.7)), RZ(0.04*math.sin(t*2.9)))
    def a(k, m, c, **kw): I.append(it(r, k, M(P, m), c, **kw))
    xray = s == 10
    a('rb', M(T(-0.35, 0.2, 0), S(1.75, 0.42, 0.42)), DRAB, spec=0.5); a('sph', M(T(1.35, 0.2, 0), S(0.75, 0.38, 0.38)), DRAB, spec=0.5, **(dict(alpha=0.22, order=2) if xray else {}))
    a('box', M(T(0.35, 0.05, 0), S(0.95, 0.09, 6.4)), (0.33, 0.42, 0.53)); a('box', M(T(-1.95, 0.35, 0), S(0.5, 0.07, 2.0)), (0.33, 0.42, 0.53)); a('box', M(T(-2.0, 0.8, 0), RZ(0.2), S(0.5, 0.9, 0.08)), (0.24, 0.32, 0.45))
    for z in (-1.35, 1.35):   # engines + props
        a('cyl', M(T(0.1, 0.05, z), RZ(-math.pi/2), S(0.24, 1.05, 0.24)), (0.3, 0.37, 0.46), spec=0.7); a('sph', M(T(1.2, 0.05, z), S(0.14)), (0.85, 0.7, 0.2))
        for q in range(3): a('box', M(T(1.24, 0.05, z), RX(t*31 + q*2.094), T(0, 0.38, 0), S(0.04, 0.76, 0.11)), (0.1, 0.1, 0.11))
    a('cyl', M(T(-0.2, 0.55, 0), S(0.36, 0.1, 0.36)), BLACK)
    if xray:   # radar box in the nose, sweeping dish
        a('box', M(T(1.52, 0.2, 0), S(0.3, 0.4, 0.4)), (0.15, 0.85, 0.35), emis=0.7); a('cone', M(T(1.75, 0.2, 0), RY(0.6*math.sin(t*9)), RZ(-math.pi/2), S(0.28, 0.2, 0.28)), (0.6, 1.0, 0.7), spec=1.2, emis=0.7)
    Pp = M(P, T(-0.2, 0.05, 0), RY(1.0), S(0.66)); big = s in (0, 14, 15)
    chew = 0.5 + 0.5*math.sin(t*9); shock = s == 9
    ch = wp(Pp, (0.34, 1.5, 0.42))
    glow = (1.0, 0.75, 0.1) if s in (8,) else None
    person(r, I, Pp, t, coat=(0.42, 0.27, 0.14), hat='pilot', goggles=s != 9, eyes=glow, jaw=1.0 if shock else 0.8*chew, hands=[None, ch], hair=None)
    carrot(r, I, M(T(*ch), RY(0.4), RZ(-0.5 if big else -0.9), T(0, 0.25, 0)), 1.15 if big else 0.6)
def night(r, I, t, s):
    sph(r, I, (-7, 9, -22), 1.6, (0.95, 0.93, 0.8), emis=1.0, noshadow=True)
    for q in range(7):   # clouds sliding by
        x = ((q*5.1 - t*7) % 34) - 17; y = -2.4 - 0.5*(q % 3); z = -3 - 2.2*(q % 4)
        for k in range(3): sph(r, I, (x + k*0.9, y + 0.2*(k % 2), z), (1.1, 0.5, 0.8), (0.3, 0.36, 0.52))
    plane(r, I, t, s)
    for q in range(3):   # searchlights
        a = 0.35*math.sin(t*1.3 + q*2); I.append(it(r, 'cone', M(T(-5 + 5*q, -7, -9), RZ(a), S(1.7, 18, 1.7)), (0.95, 0.95, 0.7), alpha=0.13, emis=1.0, order=1))
    if s in (2, 10, 14):  # far shapes in the dark
        for q in range(2):
            x, y, z = 6.2 + 1.6*q, 1.5 + 0.7*q, -2.5 - 1.5*q; c = (0.3, 0.2, 0.26)
            box(r, I, (x, y, z), (2.0, 0.32, 0.32), c); box(r, I, (x + 0.1, y, z), (0.5, 0.06, 3.6), c); box(r, I, (x - 0.9, y + 0.25, z), (0.3, 0.5, 0.06), c)
    if s == 10 and t > T_SECRET - 0.1:
        for q in range(4):
            u = ((t*1.1 + q/4) % 1.0); rad = 0.3 + 1.5*u
            I.append(it(r, 'ring', M(T(2.0 + 4.0*u, 0.35 + 0.6*u, -0.9*u), RY(math.pi/2), S(rad, rad, 0.6*rad)), (0.2, 1.0, 0.35), emis=1.0, alpha=0.9*(1 - u), order=3))
def kitchen(r, I, t, s):
    room(r, I, (0.62, 0.7, 0.6), (0.55, 0.4, 0.26), mat=1)
    box(r, I, (1.5, 2.5, -2.95), (1.3, 1.3, 0.05), (0.15, 0.2, 0.4), emis=0.5); box(r, I, (1.5, 2.5, -2.9), (0.07, 1.3, 0.05), WHITE); box(r, I, (1.5, 2.5, -2.9), (1.3, 0.07, 0.05), WHITE)
    box(r, I, (-2.0, 0.8, -2.4), (2.4, 1.6, 0.9), (0.85, 0.8, 0.7)); cyl(r, I, (-1.8, 1.6, -2.3), (-1.8, 2.0, -2.3), 0.3, GREY, spec=1.2)
    box(r, I, (0.25, 0.85, 0.5), (2.3, 0.1, 1.1), WOOD)
    for x in (-0.75, 1.25):
        for z in (0.1, 0.9): cyl(r, I, (x, 0, z), (x, 0.82, z), 0.05, DKWOOD)
    old = s in (12, 13); hc = (0.75, 0.75, 0.78) if old else (0.4, 0.2, 0.08)
    push = 0.12*math.sin(t*8)
    Pm = M(T(-0.75, 0, -0.1), RY(0.5)); hd = np.array([0.05 + push, 1.45, 0.35])
    person(r, I, Pm, t, coat=(0.55, 0.3, 0.6) if old else (0.75, 0.25, 0.3), hair=hc, skirt=True, hands=[None, hd], jaw=0.7*(0.5 + 0.5*math.sin(t*11)))
    sph(r, I, wp(Pm, (0, 1.9, -0.06)), 0.11, hc)
    carrot(r, I, M(T(*hd), RZ(1.35 if s != 13 else 0.9)), 0.62)
    kid(r, I, M(T(0.95, 0.2, 0.05), RY(-0.6)), t, s=0.72, coat=(0.25, 0.45, 0.75), hair=(0.6, 0.4, 0.15), jaw=0.2, eyes=None, lean=0.15*math.sin(t*4))
    if s != 13:
        for q in range(9): carrot(r, I, M(T(0.0 + 0.16*q, 0.98 + 0.06*(q % 2), 0.6), RY(0.3*q), RZ(1.5)), 0.4)
    else:   # one big carrot wearing night goggles on the table; goggles fall off on "no"
        carrot(r, I, M(T(0.35, 0.9 + 0.9, 0.55), RZ(0.05*math.sin(t*9))), 0.88)
        d = ss(wt(13, 'no'), wt(13, 'no') + 0.35, t) if len([w for w in WORDS if w['s'] == 13]) else 0
        if t > wt(13, 'night') - 0.1:
            y = 1.58 - 0.6*d; box(r, I, (0.35, y, 0.72 + 0.1*d), (0.5, 0.07, 0.06), BLACK)
            for x in (-0.12, 0.12): I.append(it(r, 'cyl', M(T(0.35 + x, y, 0.72 + 0.1*d), RX(math.pi/2), S(0.1, 0.14, 0.1)), (0.2, 1.0, 0.4), emis=0.9))
def stage(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 9), (0.2, 0.12, 0.35), spec=0.6); box(r, I, (0, 3.5, -3), (14, 7.4, 0.2), (0.22, 0.1, 0.4))
    for q in range(9): box(r, I, (-5 + 1.25*q, 3.5, -2.85), (0.5, 7, 0.1), (0.32, 0.14, 0.5))
    ts = [wt(4, 0), wt(4, 'b'), wt(4, 'c')]
    for q, x in enumerate((-1.6, 0.0, 1.6)):
        on = s == 4 and (ts[q] - 0.1 <= t < (ts[q+1] - 0.1 if q < 2 else T_PAUSE)); win = s == 10 and q == 2
        c = (0.95, 0.7, 0.15) if on or win else (0.5, 0.45, 0.6)
        I.append(it(r, 'cyl', M(T(x, 0, 0), S(0.6, 0.8, 0.6)), c, spec=0.8)); I.append(it(r, 'cone', M(T(x, 6.5, 0), S(0.9, -5.7, 0.9)), (1, 0.95, 0.7), alpha=0.16 if on or win or t > T_PAUSE else 0.04, emis=1.0, order=1))
        bob = 0.08*math.sin(t*5 + q)
        if q == 0: carrot(r, I, M(T(x, 2.0 + bob, 0), RY(t*2)), 1.05)
        if q == 1:
            m = M(T(x, 1.45 + bob, 0)); fur = (0.95, 0.6, 0.25); I.append(it(r, 'sph', M(m, S(0.46, 0.42, 0.4)), fur))
            for sx in (-1, 1):
                spike(r, I, wp(m, (sx*0.28, 0.28, 0)), wp(m, (sx*0.36, 0.68, 0)), 0.16, fur); sph(r, I, wp(m, (sx*0.18, 0.06, 0.33)), (0.12, 0.13, 0.08), (0.4, 1.0, 0.3), emis=1.0); sph(r, I, wp(m, (sx*0.18, 0.06, 0.41)), (0.03, 0.1, 0.03), BLACK)
                for k in (-1, 0, 1): cyl(r, I, wp(m, (sx*0.1, -0.12, 0.38)), wp(m, (sx*0.55, -0.12 + 0.09*k, 0.4)), 0.012, WHITE)
            sph(r, I, wp(m, (0, -0.09, 0.4)), 0.05, (0.9, 0.4, 0.45))
        if q == 2:
            up = ease((t - wt(10, 'it'))/0.4) if s == 10 else 0.0
            box(r, I, (x, 1.2, 0), (0.75, 0.7, 0.6), (0.16, 0.4, 0.22), spec=0.6); I.append(it(r, 'cyl', M(T(x, 1.22, 0.28), RX(math.pi/2), S(0.24, 0.05, 0.24)), (0.1, 0.95, 0.35), emis=1.0))
            box(r, I, (x + 0.1*math.cos(t*5), 1.22 + 0.1*math.sin(t*5), 0.35), (0.2, 0.025, 0.02), WHITE, rot=RZ(t*5), emis=1.0)
            cyl(r, I, (x, 1.5, 0), (x, 1.85, 0), 0.04, GREY); I.append(it(r, 'cone', M(T(x, 1.9, 0), RY(t*3), RX(math.pi/2), S(0.35, 0.22, 0.35)), (0.85, 0.88, 0.92), spec=1.0))
            if up < 0.98:
                y = 1.35 + 3.2*up + bob*0.3; box(r, I, (x, y, 0), (1.0, 1.15, 0.95), BLACK, alpha=1.0)
                for dx, dy, w, h in ((0, 0.3, 0.3, 0.09), (0.12, 0.19, 0.09, 0.2), (0, 0.06, 0.2, 0.09), (-0.0, -0.05, 0.09, 0.16), (0, -0.28, 0.1, 0.1)): box(r, I, (x + dx, y + dy, 0.49), (w, h, 0.04), RED, emis=0.6)
def press(r, I, t, s):
    enemy = s == 11
    room(r, I, (0.36, 0.38, 0.34) if enemy else (0.32, 0.42, 0.58), (0.36, 0.26, 0.2))
    if enemy:   # officers at a map table, shrugging at a carrot
        box(r, I, (0, 2.6, -2.9), (3.6, 1.9, 0.06), (0.8, 0.74, 0.56)); [box(r, I, (-1.1 + 0.75*q, 2.5 + 0.25*math.sin(q*2), -2.85), (0.6, 0.5, 0.04), (0.4, 0.55, 0.38)) for q in range(4)]
        sh = 0.35*ss(wt(11, 'doubt'), wt(11, 'doubt') + 0.25, t)
        for q, x in enumerate((-0.85, 0.0, 0.85)):
            Pm = M(T(x, 0.05*math.sin(t*6 + q), -0.4 + 0.3*(q != 1)), RY(-0.35*(q - 1)))
            person(r, I, Pm, t, coat=(0.4, 0.43, 0.42), hat='cap', hatcol=(0.3, 0.32, 0.32), hands=[wp(Pm, (-0.55, 1.0 + sh, 0.3)), wp(Pm, (0.55, 1.0 + sh, 0.3))], lean=0.0)
        box(r, I, (0, 0.5, 0.6), (2.6, 1.0, 0.9), DKWOOD); carrot(r, I, M(T(0.35, 1.12, 0.65), RY(t*2), RZ(1.5), T(0, .35, 0)), 0.7); return
    for q in range(7): box(r, I, (-3 + q, 3, -2.95), (0.12, 6, 0.05), (0.25, 0.34, 0.48))
    box(r, I, (0, 0.6, 0.35), (1.0, 1.2, 0.5), WOOD); box(r, I, (0, 1.22, 0.35), (1.2, 0.08, 0.65), DKWOOD)
    for x in (-0.25, 0.25): cyl(r, I, (x, 1.25, 0.5), (x, 1.5, 0.62), 0.02, BLACK); sph(r, I, (x, 1.52, 0.63), 0.06, GREY)
    Pm = M(T(0, 0.15, -0.15)); hit = eob(ss(wt(5, 'carrots') - 0.15, wt(5, 'carrots') + 0.2, t)) if s == 5 else 1.0
    hd = wp(Pm, (0.55, 1.0 + 1.0*hit, 0.35)) if s == 5 else wp(Pm, (0.75, 1.35, 0.45))
    person(r, I, Pm, t, coat=(0.15, 0.15, 0.2), hat='bowler', beard=None, hands=[wp(Pm, (-0.5, 1.0, 0.45)), hd], jaw=0.8*abs(math.sin(t*9)))
    if s == 5: carrot(r, I, M(T(*hd), RZ(0.12*math.sin(t*12)), T(0, 0.55, 0)), 0.95)
    else:      # the carrot gets a medal
        I.append(it(r, 'cyl', M(T(0.95, 0, 0.5), S(0.42, 0.75, 0.42)), GOLD, spec=1.0)); hop = 0.06*abs(math.sin(t*8))
        carrot(r, I, M(T(0.95, 1.85 + hop, 0.5)), 1.1)
        for sx in (-1, 1): sph(r, I, (0.95 + sx*0.08, 1.62 + hop, 0.72), 0.045, WHITE); sph(r, I, (0.95 + sx*0.08, 1.62 + hop, 0.76), 0.022, BLACK); cyl(r, I, (0.95 + sx*0.14, 1.5 + hop, 0.72), (0.95, 1.25 + hop, 0.74), 0.02, (0.2, 0.3, 0.9))
        I.append(it(r, 'cyl', M(T(0.95, 1.22 + hop, 0.7), RX(math.pi/2), S(0.12, 0.05, 0.12)), GOLD, spec=1.4, emis=0.4))
    for q in range(5):  # reporters' hats in front
        if q > 2 and shot_of(t)[1] == 's06b': continue
        x = -1.6 + 0.8*q; Pr = M(T(x, -0.55 + 0.04*math.sin(t*7 + q), 1.35 + 0.15*(q % 2)), RY(math.pi)); person(r, I, Pr, t, coat=[(0.4, 0.3, 0.2), (0.25, 0.3, 0.35)][q % 2], hat='bowler', hatcol=(0.3, 0.25, 0.2), cheer=s == 6 and q % 2 == 0)
def street(r, I, t, s):
    box(r, I, (0, -0.05, 0), (20, 0.1, 14), (0.16, 0.17, 0.22)); box(r, I, (0, 0.06, -1.6), (20, 0.16, 1.6), (0.26, 0.27, 0.33))
    for q in range(5):
        x = -5.6 + 2.8*q; h = 5 + (q % 2); box(r, I, (x, h/2, -3.2), (2.7, h, 1.4), [(0.28, 0.16, 0.15), (0.2, 0.18, 0.24)][q % 2])
        for y in (1.9, 3.6):
            for dx in (-0.6, 0.6): box(r, I, (x + dx, y, -2.48), (0.6, 0.85, 0.04), (0.04, 0.04, 0.06)); box(r, I, (x + dx, y - 0.5, -2.45), (0.75, 0.07, 0.1), (0.4, 0.38, 0.4))
    cyl(r, I, (1.1, 0, 0.1), (1.1, 3.4, 0.1), 0.07, BLACK); box(r, I, (1.1, 3.55, 0.1), (0.36, 0.4, 0.36), (0.1, 0.1, 0.12))
    walk = [(-1.1, 0.3, 0.6), (0.35, 0.4, 1.35), (-0.2, -0.9, 0.9)]
    bonk = math.exp(-((t*1.6) % 1.0)*6)
    for q, (x, z, a) in enumerate(walk):
        Pm = M(T(x + (0.12*bonk if q == 1 else 0.1*math.sin(t*3 + q)), 0.05*abs(math.sin(t*8 + q)), z), RY(a)); hd = wp(Pm, (0.2, 1.45, 0.5))
        person(r, I, Pm, t, coat=[(0.45, 0.2, 0.22), (0.3, 0.35, 0.5), (0.35, 0.3, 0.2)][q], hat='bowler' if q else None, skirt=q == 0, hair=(0.5, 0.25, 0.1), hands=[wp(Pm, (-0.35, 1.25, 0.6)), hd], lean=-0.15 if q != 1 else 0.25*bonk, jaw=0.8 if q == 1 else 0.3)
        carrot(r, I, M(T(*hd), RY(a), RX(1.2)), 0.5)
    if s == 7:
        for q in range(5):
            a = t*7 + q*1.257; sph(r, I, (0.5 + 0.35*math.cos(a), 2.05, 0.4 + 0.35*math.sin(a)), 0.05, (1, 0.9, 0.2), emis=1.0)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []
    dict(night=night, kitchen=kitchen, stage=stage, press=press, street=street)[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ == 'night':
        for j in range(160):
            a = RNG[j]; out.append([(a[0] - .5)*46, a[1]*22 - 6, -20 - 6*a[2], 0.05 + 0.05*a[3], 1, 1, 0.92])
        for j in range(50):
            a = RNG[300 + j]; out.append([((a[0]*14 - t*(16 + 6*a[3])) % 14) - 7, (a[1] - .4)*5, (a[2] - .5)*4, 0.014, 0.7, 0.8, 1.0])
        if s in (0, 14, 15, 8):
            for j in range(16):
                a = RNG[600 + j]; u = (t*2 + a[0]) % 1; out.append([0.0 - 2.0*u, 1.0 + (a[1] - .5)*.3 - u*u*.4, 0.3, 0.025, *ORANGE])
    if st_ == 'stage' and s == 10:
        u = t - wt(10, 'it') - 0.15
        if u > 0:
            for j in range(120):
                a = RNG[900 + j]; th = a[0]*6.283; v = 1 + 2.4*a[1]; out.append([1.6 + v*u*math.cos(th), 1.5 + v*u*math.sin(th) - 2*u*u, 0.4 + a[2]*u, 0.04, *[GOLD, (0.2, 1, 0.4), WHITE][j % 3]])
    if st_ == 'press' and s == 6:
        for j in range(90):
            a = RNG[1200 + j]; y = (a[1]*5 - t*1.6) % 5; out.append([(a[0] - .5)*6, y, (a[2] - .3)*2, 0.03, *[GOLD, ORANGE, WHITE][j % 3]])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def arrows(t): return []
def anchors(t): return dict(radar=np.array([1.55, 0.42, 0.2]), medal=np.array([0.95, 1.25, 0.75]), gog=np.array([0.35, 1.58, 0.8]))
IMPACTS = sorted([(0.05, 1.0), (wt(1, 'carrot'), 0.8), (wt(1, 'war'), 0.9), (wt(2, 'bombers'), 0.8), (wt(3, 'guess'), 0.8), (wt(4, 0), 0.7), (wt(4, 'b'), 0.7), (wt(4, 'c'), 0.8),
  (wt(5, 'carrots'), 1.0), (wt(6, 'vegetable'), 0.8), (wt(7, 'see'), 0.8), (wt(8, 'super'), 0.7), (wt(9, 'right'), 1.0), (wt(10, 'nope'), 1.0), (T_C, 1.0), (T_SECRET, 1.0),
  (wt(11, 'doubt'), 0.7), (wt(12, 'grandma'), 0.9), (wt(13, 'yes'), 0.7), (wt(13, 'no'), 0.9)])
GLITCH = [wt(1, 'your'), wt(5, 'the'), T_SECRET, wt(13, 'night')]
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
