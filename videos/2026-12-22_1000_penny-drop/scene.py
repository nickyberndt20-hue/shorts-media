"""Penny from a skyscraper can't kill you (physics myth, brand TLTY 2i). Sets: street, bullet, flat, air, towers, speed, flick.
The pedestrian is a generic figure, no likeness. No real buildings or logos (generic glass tower)."""
import kit
from kit import *
HERO0 = ((1.1, 0.9, 3.4), (0.1, 3.0, 0.0), 58)
HERO = ((0.8, 0.9, 3.8), (0.1, 2.9, 0.0), 58)
SPEC = [
 (0, None, 'street', HERO0, HERO),
 (0, 'falling', 'street', ((-0.9, 2.4, 2.6), (0.2, 2.6, 0.0), 54), ((-0.8, 2.3, 2.3), (0.2, 2.4, 0.0), 52)),
 (1, None, 'street', ((2.2, 1.6, 4.6), (0.0, 1.8, 0.0), 56), ((1.9, 1.6, 4.1), (0.0, 1.7, 0.0), 56)),
 (1, 'kill', 'street', ((1.0, 2.0, 3.0), (0.3, 2.0, 0.0), 54), ((0.9, 2.0, 2.7), (0.35, 2.05, 0.0), 54)),
 (2, None, 'bullet', ((0.0, 1.8, 6.0), (0.0, 1.9, 0.0), 56), ((0.0, 1.8, 5.4), (0.0, 1.9, 0.0), 56)),
 (2, 'hits', 'bullet', ((1.2, 1.3, 4.4), (0.3, 1.7, 0.3), 56), ((1.0, 1.3, 4.0), (0.4, 1.7, 0.3), 56)),
 (3, None, 'flat', ((0.0, 1.9, 4.2), (0.0, 1.5, 0.0), 56), ((0.0, 1.8, 3.7), (0.0, 1.5, 0.0), 56)),
 (3, 'flat', 'flat', ((2.8, 1.5, 1.6), (0.0, 1.5, 0.0), 52), ((2.5, 1.5, 1.4), (0.0, 1.5, 0.0), 50)),
 (3, 'super', 'flat', ((0.0, 1.4, 4.4), (0.0, 1.9, 0.0), 56), ((0.0, 1.4, 4.0), (0.0, 2.0, 0.0), 56)),
 (4, None, 'air', ((0.0, 0.6, 5.0), (0.0, 1.6, 0.0), 56), ((0.0, 0.7, 4.5), (0.0, 1.6, 0.0), 56)),
 (4, 'pushes', 'air', ((1.6, 1.2, 3.6), (0.0, 1.7, 0.0), 56), ((1.4, 1.2, 3.2), (0.0, 1.7, 0.0), 56)),
 (4, 'tumbles', 'air', ((-1.2, 2.2, 3.2), (0.0, 1.8, 0.0), 56), ((-1.0, 2.1, 2.8), (0.0, 1.8, 0.0), 54)),
 (5, None, 'towers', ((0.0, 3.0, 16.0), (0.0, 5.5, 0.0), 58), ((0.0, 3.2, 14.5), (0.0, 6.0, 0.0), 58)),
 (5, 'deadlier', 'towers', ((2.0, 1.0, 6.0), (0.0, 7.5, 0.0), 62), ((1.8, 1.0, 5.4), (0.0, 8.0, 0.0), 62)),
 (6, None, 'towers', ((0.35, 1.7, 1.6), (0.0, 1.65, 0.0), 50), ((0.3, 1.7, 1.35), (0.0, 1.65, 0.0), 46)),
 (7, None, 'speed', ((0.0, 3.0, 12.0), (0.0, 3.8, 0.0), 58), ((0.0, 3.0, 11.0), (0.0, 3.8, 0.0), 58)),
 (7, 'stops', 'speed', ((2.6, 2.0, 7.5), (0.5, 3.2, 0.0), 58), ((2.3, 2.0, 6.8), (0.5, 3.2, 0.0), 58)),
 (8, None, 'flick', ((1.4, 1.9, 3.4), (0.0, 1.7, 0.0), 54), ((1.2, 1.9, 3.0), (0.0, 1.7, 0.0), 52)),
 (8, 'flick', 'flick', ((0.5, 1.75, 1.8), (0.0, 1.7, 0.0), 50), ((0.45, 1.75, 1.6), (0.0, 1.7, 0.0), 48)),
 (9, None, 'street', ((2.2, 1.6, 5.0), (0.0, 2.2, 0.0), 56), ((2.0, 1.6, 4.6), (0.0, 2.2, 0.0), 56)),
 (9, 'chad', 'street', ((-1.6, 1.4, 4.4), (0.0, 2.0, 0.0), 56), ((-1.4, 1.4, 4.0), (0.0, 2.0, 0.0), 56)),
 (10, None, 'street', ((1.4, 1.1, 4.4), (0.1, 2.8, 0.0), 58), HERO),
 (10, 'hoped', 'street', HERO, HERO0),
]
NAMES, SHOT_T, JWIN, C, SETOF, SOF = build_shots(SPEC)
def vis(t):
    for a, b in JWIN:
        if a <= t < b: return b
    return t
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
COPPER = (0.86, 0.48, 0.24); GLASS = (0.45, 0.6, 0.75); ASPH = (0.22, 0.22, 0.25); WALK = (0.6, 0.6, 0.62); SUIT = (0.25, 0.3, 0.55)
BGS = dict(street=(0.62, 0.8, 0.95), bullet=(0.12, 0.08, 0.14), flat=(0.35, 0.22, 0.45), air=(0.55, 0.78, 0.95), towers=(0.62, 0.8, 0.95), speed=(0.3, 0.25, 0.5), flick=(0.62, 0.8, 0.95))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.2, 0.25))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (30.0, 120.0)
T_BALL = wt(7, 'nope'); T_KILL = wt(1, 'kill'); T_FLICK = wt(8, 'flick')
HEAD = (0.0, 1.86, 0.05)
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
def penny(r, I, p, t, s=0.16, spin=1.0, rot=None):
    m = M(T(*p), rot if rot is not None else M(RX(t*9*spin), RZ(t*5*spin)))
    I.append(it(r, 'cyl', M(m, S(s, s*0.14, s)), COPPER, spec=1.8, emis=0.12))
    I.append(it(r, 'cyl', M(m, S(s*0.72, s*0.16, s*0.72)), mix(COPPER, (1, 0.8, 0.5), 0.3), spec=1.8))
def walker(r, I, P, t, **kw):
    person(r, I, P, t, coat=SUIT, legs=(0.2, 0.2, 0.24), hair=(0.25, 0.15, 0.08), **kw)
def tower(r, I, x, z, h, w=2.6, col=GLASS):
    box(r, I, (x, h/2, z), (w, h, w), col, mat=6, spec=1.2)
    box(r, I, (x, h + 0.15, z), (w*1.04, 0.3, w*1.04), GREY)
def street_bg(r, I):
    box(r, I, (0, -0.06, 0), (40, 0.1, 40), ASPH, spec=0.3); box(r, I, (0, 0.02, -1.2), (40, 0.08, 4.0), WALK, spec=0.2)
    for q in range(8): box(r, I, (-14 + 4*q, 0.0, 2.4), (1.8, 0.03, 0.18), (0.95, 0.9, 0.5), emis=0.2)
    tower(r, I, -2.6, -4.2, 28.0, 3.6); tower(r, I, 3.4, -6.5, 20.0, 3.0, (0.55, 0.62, 0.7)); tower(r, I, -8.0, -9.0, 16.0, 3.0, (0.6, 0.55, 0.5))
def street(r, I, t, s):
    street_bg(r, I)
    if s in (0, 10):
        if s == 0: y = max(HEAD[1] + 0.25, 4.6 - 1.4*t)
        else: y = HEAD[1] + 0.25 + (4.6 - HEAD[1] - 0.25)*ease((t - st(10))/max(0.3, DUR - st(10)))
        walker(r, I, M(T(0, 0, 0)), t, hands=None, jaw=0.6 + 0.6*cl((t - 0.8)/0.6) if s == 0 else 0.6, lean=-0.25)
        penny(r, I, (0.3, y, 0.9), t, 0.3)
    elif s == 1:
        u = t - T_KILL
        if u < 0: y = HEAD[1] + 0.12 + 1.6*cl(-u/1.2); p = (0.05, y, 0.1)
        else: p = (0.05 + 1.4*u, HEAD[1] + 0.12 + 2.2*u - 4.9*u*u, 0.1 + 0.4*u)
        walker(r, I, M(T(0, 0, 0)), t, jaw=0.3 if u < 0 else 0.1, lean=-0.2, arms=0.0)
        penny(r, I, p, t, 0.16, 1.5)
    else:   # verdict shots
        walker(r, I, M(T(0, 0, 0)), t, cheer=True)
        penny(r, I, (0.6, 2.6 + 0.15*math.sin(t*3), 0.3), t, 0.2, 0.5)
def bullet(r, I, t, s):
    room(r, I, (0.12, 0.08, 0.14), (0.15, 0.12, 0.14))
    box(r, I, (0, 2.2, -2.7), (2.2, 3.8, 0.12), BLACK, spec=1.0); box(r, I, (0, 2.2, -2.62), (1.95, 3.45, 0.04), (0.35, 0.65, 1.0), emis=0.7)
    for q in range(4): box(r, I, (0, 3.4 - 0.6*q, -2.58), (1.4 - 0.3*(q % 2), 0.16, 0.02), WHITE, emis=0.6)
    walker(r, I, M(T(1.1, 0, 0.6), RY(-0.5)), t, jaw=1.3, wide=1.1, hands=None, lean=0.2)
    u = cl((t - st(2))/1.6); px = -2.2 + 3.0*u
    penny(r, I, (px, 1.75, 0.6), t, 0.22, 3.0)
    if t >= wt(2, 'bullet') - 0.05:
        b = M(T(px - 0.7, 1.75, 0.6), RZ(math.pi/2)); I.append(it(r, 'cyl', M(b, S(0.09, 0.4, 0.09)), (0.8, 0.65, 0.25), spec=1.6))
        spike(r, I, wp(b, (0, 0.2, 0)), wp(b, (0, 0.5, 0)), 0.09, (0.75, 0.5, 0.3), spec=1.6)
def flat(r, I, t, s):
    room(r, I, (0.35, 0.22, 0.45), (0.28, 0.2, 0.32))
    cyl(r, I, (0, 0, 0), (0, 0.6, 0), 0.5, GREY, spec=0.8)
    lift = 0.35*ease((t - wt(3, 'light'))/0.5) + 0.05*math.sin(t*4)
    if s == 3 and t < wt(3, 'flat') - 0.06: rot = M(RY(t*2.5), RX(math.pi/2 + 0.3*math.sin(t*3)))
    else: rot = M(RY(0.4*math.sin(t*1.5)), RX(math.pi/2 - 0.05))
    penny(r, I, (0, 1.6 + lift, 0), t, 0.9, rot=rot)
    if t >= wt(3, 'light') - 0.1:   # a feather floats next to it: just as light-looking
        f = M(T(1.5, 1.6 + 0.3*math.sin(t*2), 0), RZ(0.6 + 0.2*math.sin(t*3)))
        I.append(it(r, 'rb', M(f, S(0.12, 0.55, 0.03)), WHITE, spec=0.4)); cyl(r, I, wp(f, (0, -0.7, 0)), wp(f, (0, 0.6, 0)), 0.015, (0.7, 0.7, 0.6))
def air(r, I, t, s):
    for q in range(18):
        a = RNG[1200 + q]; y = ((a[0]*8 + t*9) % 8) - 2.5
        box(r, I, ((a[1] - .5)*7, y, -2.5 - 2*a[2]), (0.05, 0.9, 0.05), WHITE, emis=0.5, alpha=0.6, order=1)
    tw = 0.0 if t < wt(4, 'tumbles') - 0.06 else (t - wt(4, 'tumbles'))
    rot = M(RX(0.35*math.sin(t*3) + 7.0*tw), RZ(0.2 + 4.0*tw))
    penny(r, I, (0, 1.7 + 0.08*math.sin(t*5), 0), t, 0.6, rot=rot)
def arrows(t):
    n = shot_of(t)[1]
    if SETOF[n] == 'air':
        a = cl((t - wt(4, 'air') - 0.05)/0.25)
        return [((x, 0.1, 0.3), (x, 1.1, 0.3), (80, 200, 110), a) for x in (-0.5, 0.0, 0.5)]
    return []
def towers(r, I, t, s):
    box(r, I, (0, -0.06, 0), (60, 0.1, 60), ASPH, spec=0.3)
    if s == 6:
        street_bg(r, I); walker(r, I, M(T(0, 0, 0)), t, jaw=1.5, wide=1.15, lean=-0.15)
        for q in range(4):
            a = RNG[700 + q]; u = (t*1.4 + a[0]) % 1; sx = 1 if q % 2 else -1
            sph(r, I, (sx*(0.16 + 0.1*u), 1.8 - 0.35*u, 0.15), 0.035*(1 - 0.4*u), (0.5, 0.8, 1.0), emis=0.7)
        return
    hs = (6.0, 10.0, 15.0)
    for j, (x, h) in enumerate(zip((-3.2, 0.0, 3.2), hs)):
        g_ = ease((t - (st(5) + 0.15 + 0.3*j))/0.45); hh = 1.0 + (h - 1.0)*g_
        tower(r, I, x, -1.0, hh, 2.4, mix(GLASS, (0.7, 0.4, 0.4), 0.3*j))
        if j == 2: penny(r, I, (x, hh + 0.6, -1.0), t, 0.35, 0.8)
    walker(r, I, M(T(1.6, 0, 1.6), S(0.9)), t, jaw=0.8)
def speed(r, I, t, s):
    box(r, I, (0, -0.06, 0), (60, 0.1, 60), ASPH, spec=0.3)
    tower(r, I, -2.2, -1.5, 9.0, 2.6)
    mark = 4.2   # "50 feet" line
    box(r, I, (0.6, mark, 0), (3.6, 0.06, 0.06), (1.0, 0.85, 0.2), emis=0.8)
    u = cl((t - st(7) - 0.1)/1.6); y = 8.0 - 7.2*u
    penny(r, I, (0.0, y, 0.3), t, 0.3, 2.0)
    v = min(1.0, (8.0 - y)/(8.0 - mark))   # speed grows until the line, then stays flat
    box(r, I, (1.8, 0.05 + 1.6*v, 0.3), (0.5, 3.2*v + 0.02, 0.5), mix((0.3, 0.9, 0.4), (1.0, 0.8, 0.2), v), emis=0.3)
    box(r, I, (1.8, 1.65, 0.3), (0.62, 3.3, 0.06), WHITE, alpha=0.25, order=1)
def flick(r, I, t, s):
    street_bg(r, I)
    u = t - T_FLICK
    if u < 0: p = (0.0, HEAD[1] + 0.15 + 1.5*cl(-u/0.9), 0.25)
    else: p = (0.8*u, HEAD[1] + 0.15 + 1.6*u - 4.9*u*u, 0.25 + 0.6*u)
    sh = 0.25*math.exp(-max(0, u)*8) if u > 0 else 0.0
    walker(r, I, M(T(0, 0, 0), RX(-sh)), t, jaw=0.9 if 0 < u < 0.4 else 0.15, hands=None)
    penny(r, I, p, t, 0.14, 1.5)
    if u > 0.05:
        for q in range(3): a = q*2.09 + t*6; sph(r, I, (0.25*math.cos(a), 2.05, 0.25*math.sin(a)), 0.04, (1, 0.9, 0.3), emis=1.0)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'bullet':
        u = cl((t - st(2))/1.6); px = -2.2 + 3.0*u
        for j in range(70): a = RNG[3100 + j]; q = (t*3 + a[0]) % 1; out.append([px - 0.3 - 1.4*q, 1.75 + (a[1] - .5)*0.3*q, 0.6 + (a[2] - .5)*0.3*q, 0.05*(1 - q), 1.0, 0.5 + 0.4*a[3], 0.1])
    if s_ in ('street', 'flick'):
        for j in range(30): a = RNG[3300 + j]; u = (t*0.15 + a[0]) % 1; out.append([(a[1] - .5)*8, 5.0*(1 - u), -1 + 3*a[2], 0.012, 1.0, 0.95, 0.8])
    burst(out, t, T_BALL, (0, 4.2, 0.3), 3600, 130, (0.3, 1.0, 0.5))
    burst(out, t, T_KILL, (0.05, 1.95, 0.2), 3500, 90, (1.0, 0.85, 0.3), 0.5, 1.6, 0.04)
    burst(out, t, T_FLICK, (0.0, 1.95, 0.25), 3800, 90, (1.0, 0.85, 0.3), 0.5, 1.6, 0.04)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(head=np.array([0.0, 1.95, 0.15]), coin=np.array([0.0, 1.7, 0.0]))
IMPACTS = [(0.05, 1.0), (T_KILL, 1.0), (wt(2, 'bullet'), 1.0), (wt(3, 'flat'), 0.8), (wt(4, 'tumbles'), 0.8),
           (wt(5, 'deadlier'), 0.9), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'stops'), 0.9), (T_FLICK, 1.0), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [wt(2, 'bullet'), wt(5, 'deadlier'), T_BALL]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()[f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
