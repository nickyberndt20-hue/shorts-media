"""Einstein never failed math (history myth, brand TLTY 2i). Sets: board, card, news, laugh, genius, exam, bars, sink, young. The student is a generic figure, no likeness."""
import kit
from kit import *
HERO0 = ((0.3, 1.5, 4.4), (0.0, 1.75, 0.0), 56)
HERO = ((-0.3, 1.45, 4.9), (0.0, 1.75, 0.0), 56)
SPEC = [
 (0, None, 'board', HERO0, HERO),
 (1, None, 'card', ((0.5, 1.6, 4.8), (0.0, 1.6, 0.0), 54), ((0.3, 1.6, 4.3), (0.0, 1.6, 0.0), 54)),
 (1, 'crushed', 'crush', ((-0.7, 1.0, 4.9), (0.0, 1.7, 0.0), 56), ((-0.5, 1.0, 4.4), (0.0, 1.75, 0.0), 56)),
 (2, None, 'news', ((0.7, 1.7, 5.4), (0.0, 1.45, 0.0), 54), ((0.5, 1.6, 4.9), (0.0, 1.45, 0.0), 54)),
 (2, 'column', 'news', ((-0.6, 1.5, 4.2), (0.1, 1.75, 0.0), 54), ((-0.4, 1.5, 3.7), (0.1, 1.8, 0.0), 54)),
 (3, None, 'laugh', ((0.6, 1.6, 4.5), (0.0, 1.35, 0.0), 54), ((0.4, 1.5, 4.0), (0.0, 1.35, 0.0), 54)),
 (3, 'knew', 'genius', ((0.6, 1.0, 5.4), (0.0, 1.9, 0.0), 56), ((0.4, 1.0, 5.0), (0.0, 1.9, 0.0), 56)),
 (3, 'before', 'genius', ((-0.7, 2.2, 4.2), (0.0, 2.15, 0.0), 56), ((-0.5, 2.2, 3.8), (0.0, 2.15, 0.0), 56)),
 (4, None, 'exam', ((0.8, 1.9, 5.4), (0.0, 1.35, 0.0), 54), ((0.6, 1.8, 4.9), (0.0, 1.35, 0.0), 54)),
 (4, 'failed', 'exam', ((-0.6, 1.8, 4.4), (0.0, 1.35, 0.1), 56), ((-0.4, 1.7, 3.9), (0.0, 1.35, 0.1), 56)),
 (5, None, 'sweat', ((0.4, 1.6, 4.4), (0.0, 1.5, 0.0), 54), ((0.25, 1.6, 3.8), (0.0, 1.5, 0.0), 54)),
 (6, None, 'sweat', ((0.1, 1.5, 3.4), (0.0, 1.55, 0.0), 56), ((0.1, 1.5, 3.1), (0.0, 1.55, 0.0), 54)),
 (7, None, 'bars', ((0.0, 1.6, 5.4), (0.0, 1.5, 0.0), 54), ((0.0, 1.6, 5.0), (0.0, 1.5, 0.0), 54)),
 (7, 'languages', 'sink', ((0.7, 1.8, 5.0), (0.0, 1.35, 0.0), 56), ((0.5, 1.6, 4.5), (0.0, 1.3, 0.0), 56)),
 (8, None, 'young', ((0.5, 1.2, 5.2), (0.0, 1.5, 0.0), 56), ((0.35, 1.1, 4.7), (0.0, 1.5, 0.0), 56)),
 (8, 'years', 'young', ((-0.5, 0.9, 4.0), (0.0, 1.15, 0.2), 56), ((-0.35, 0.9, 3.6), (0.0, 1.15, 0.2), 56)),
 (9, None, 'board', ((0.0, 1.5, 5.2), (0.0, 1.6, 0.0), 56), ((0.0, 1.5, 4.8), (0.0, 1.6, 0.0), 56)),
 (9, 'chad', 'board', ((1.2, 1.5, 4.9), (0.0, 1.6, 0.0), 56), ((1.1, 1.5, 4.6), (0.0, 1.6, 0.0), 56)),
 (9, 'soyjak', 'board', ((-1.2, 1.5, 4.9), (0.0, 1.6, 0.0), 56), ((-1.1, 1.5, 4.6), (0.0, 1.6, 0.0), 56)),
 (10, None, 'board', ((0.0, 1.5, 5.6), (0.0, 1.75, 0.0), 56), HERO),
 (10, 'hoped', 'board', HERO, HERO0),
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
BOARD = (0.08, 0.3, 0.22); CHALK = (0.92, 0.97, 0.92); NEON = (0.3, 0.95, 1.0); BROWN = (0.32, 0.18, 0.09); SUIT = (0.2, 0.24, 0.4); PAPER = (0.95, 0.93, 0.85)
BGS = dict(board=(0.12, 0.1, 0.16), genius=(0.14, 0.1, 0.34), sink=(0.35, 0.6, 0.85))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.16, 0.14, 0.2))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), 7.0)
FOG = (30.0, 120.0)
T_BALL = wt(7, 'nope'); T_STAMP = wt(4, 'failed')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def dust(out, t, base, n=60, col=(1.0, 0.85, 0.55), w=5.0, r=0.014, v=-0.2):
    for j in range(n): a = RNG[base + j]; u = (t*abs(v) + a[0]) % 1; out.append([(a[1] - .5)*w, 4.2*((1 - u) if v < 0 else u), -2 + 3*a[2], r, *col])
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
STROKES = {'+': [[(-.4, 0), (.4, 0)], [(0, -.4), (0, .4)]], '=': [[(-.4, .16), (.4, .16)], [(-.4, -.16), (.4, -.16)]], 'x': [[(-.32, -.36), (.32, .36)], [(-.32, .36), (.32, -.36)]],
 'int': [[(.3, .62), (.2, .74), (.08, .66), (0, .3), (0, -.3), (-.08, -.66), (-.2, -.74), (-.3, -.62)]], 'pi': [[(-.45, .3), (.45, .3)], [(-.2, .3), (-.25, -.4)], [(.2, .3), (.22, -.3), (.32, -.4)]],
 'sqrt': [[(-.5, -.05), (-.35, .05), (-.2, -.45), (.05, .5), (.55, .5)]], 'F': [[(-.3, -.6), (-.3, .6), (.35, .6)], [(-.3, .05), (.2, .05)]], '2': [[(-.22, .2), (-.1, .36), (.12, .34), (.2, .15), (-.24, -.36), (.26, -.36)]],
 '6': [[(.2, .4), (-.1, .3), (-.24, -.05), (-.15, -.36), (.12, -.38), (.24, -.15), (.1, .05), (-.2, -.02)]], 'ok': [[(-.35, 0), (-.1, -.28), (.42, .36)]]}
def sym(r, I, k, p, s, col, t=0.0, rad=0.07, emis=0.8, rot=0.0, m0=None):
    m = M(T(*p), RY(rot), RZ(0.12*math.sin(t*5 + p[0]*3)), S(s)); m = m if m0 is None else M(m0, m)
    for st_ in STROKES[k]:
        P_ = [wp(m, (x, y, 0)) for x, y in st_]
        for a, b in zip(P_, P_[1:]): cyl(r, I, a, b, rad*s, col, emis=emis)
        for a in P_: sph(r, I, a, rad*s, col, emis=emis)
def stud(r, I, P, t, coat=SUIT, **kw):   # generic 1890s student: brown messy hair, bow tie
    jaw = kw.get('jaw', 0.0); kw['lean'] = -0.25*jaw if 'lean' not in kw else kw['lean']; person(r, I, P, t, coat=coat, legs=(0.14, 0.15, 0.22), hair=BROWN, **kw); P2 = M(P, RX(-0.25*jaw - kw['lean']))
    for q in range(6): a = -1.1 + 0.44*q; I.append(it(r, 'sph', M(P2, T(0.17*math.sin(a), 1.79 + 0.06*math.cos(a), 0.0), S(0.075)), BROWN))
    I.append(it(r, 'box', M(P2, T(0, 1.22, 0.19), S(0.17, 0.4, 0.03)), WHITE)); [I.append(it(r, 'cone', M(P2, T(0, 1.42, 0.2), RZ(sx*math.pi/2), T(0, -0.1, 0), S(0.06, 0.12, 0.04)), RED)) for sx in (-1, 1)]
def classroom(r, I, t, wall=(0.62, 0.42, 0.22)):
    room(r, I, wall, (0.4, 0.25, 0.14)); [box(r, I, (-3 + 0.75*q, 0.005, 0), (0.03, 0.02, 10), (0.28, 0.17, 0.09)) for q in range(9)]
    box(r, I, (0, 2.3, -2.8), (4.6, 2.9, 0.1), WOOD, spec=0.8); box(r, I, (0, 2.3, -2.74), (4.3, 2.6, 0.1), BOARD)
    for q, (k, x, y, s_) in enumerate((('int', -1.5, 2.9, 0.6), ('x', -1.0, 2.8, 0.45), ('2', -0.65, 3.05, 0.35), ('+', -0.1, 2.85, 0.5), ('pi', 0.6, 2.85, 0.55), ('=', 1.15, 2.85, 0.5), ('6', 1.65, 2.85, 0.6), ('sqrt', -1.35, 1.85, 0.6), ('x', -0.5, 1.85, 0.4), ('=', 0.1, 1.85, 0.4), ('int', 0.7, 1.85, 0.45), ('pi', 1.3, 1.85, 0.5))): sym(r, I, k, (x, y, -2.66), s_, CHALK, 0, emis=0.35)
def orbit(r, I, t, c, R0=1.25, n=8, s=0.42):
    for q in range(n):
        k = ('int', '+', 'pi', 'x', 'sqrt', '=', '2', '6')[q % 8]; a = t*1.9 + q*2*math.pi/n; p = np.array([c[0] + R0*math.cos(a), c[1] + 0.45*math.sin(t*2.6 + q*1.7), c[2] + 0.75*math.sin(a)]); sym(r, I, k, p, s, (NEON, GOLD, (1.0, 0.4, 0.7))[q % 3], t)
def rays(r, I, col, t, y=1.7): [I.append(it(r, 'cone', M(T(0, y, -2.85), RZ(q*math.pi/6 + t*0.6), S(0.5, 6, 0.02)), col, emis=0.25)) for q in range(12)]
def board(r, I, t, s):
    classroom(r, I, t); P = M(T(0, 0.08 + 0.06*math.sin(t*6), 0), RY(0.15*math.sin(t*2.3))); stud(r, I, P, t, hands=[wp(P, (-0.55, 1.95 + 0.1*math.sin(t*11), 0.15)), wp(P, (0.55, 1.95 - 0.1*math.sin(t*11), 0.15))], jaw=1.1, wide=1.2)
    orbit(r, I, t, (0, 1.55, 0.0)); [I.append(it(r, 'cone', M(T(0, 1.5, -2.2), RZ(q*math.pi/5 + t*0.9), S(0.25, 3.2, 0.02)), GOLD, emis=0.6, alpha=0.18, order=1)) for q in range(10)]
def paper(r, I, m, w=1.5, h=2.0, n=7, hl=True):
    I.append(it(r, 'box', M(m, S(w, h, 0.04)), PAPER, emis=0.1)); [I.append(it(r, 'box', M(m, T(-0.08*w, h*(0.2 - 0.09*q), 0.03), S(w*(0.72 if q % 3 else 0.55), 0.04, 0.01)), (0.5, 0.48, 0.45))) for q in range(n)]
def card(r, I, t, s):
    room(r, I, (0.5, 0.16, 0.2), (0.28, 0.12, 0.14)); rays(r, I, (0.68, 0.24, 0.28), t); m = M(T(0, 1.75 + 0.04*math.sin(t*8), 0), RZ(0.08*math.sin(t*5)), RY(0.12*math.sin(t*4))); paper(r, I, m, 1.75, 2.3, 4); I.append(it(r, 'box', M(m, T(0, 0.95, 0.03), S(1.2, 0.14, 0.02)), NAVY)); sym(r, I, 'F', (0.0, -0.1, 0.1), 0.95, (0.9, 0.1, 0.1), 0, 0.11, 0.4, m0=m)
    redx(r, I, (0, 1.65, 0.35), pop(t, wt(1, 'never') + 0.05), 1.5)
    for sx in (-1, 1): hd = wp(m, (sx*0.88, -0.7, 0.05)); sph(r, I, hd, 0.15, SKIN); cyl(r, I, hd, (sx*1.5, 0.0, 0.5), 0.12, SUIT)
def crush(r, I, t, s):
    classroom(r, I, t, (0.2, 0.36, 0.5)); P = M(T(0, 0.75 + 0.1*abs(math.sin(t*9)), 0)); stud(r, I, P, t, hands=[wp(P, (-0.5, 1.75, 0.2)), wp(P, (0.5, 1.75, 0.2))], jaw=0.9, wide=1.55)
    for q in range(16): a = RNG[620 + q]; k = ('+', 'x', '=', 'pi', 'int', 'sqrt', '2')[q % 7]; sym(r, I, k, ((a[0] - .5)*2.8, 0.15 + 0.5*a[1]*(1 - abs(a[0] - .5)), 0.1 + 0.9*a[2]), 0.45 + 0.25*a[3], (GREY, (0.4, 0.5, 0.65), GOLD)[q % 3], 0, emis=0.1, rot=a[4] - .5)
    u = pop(t, wt(1, 'crushed')); sym(r, I, 'ok', (0, 3.15, -0.2), 1.1*max(.02, u), (0.1, 1, 0.3), t, 0.12)
def npage(r, I, m, t, big=False):
    I.append(it(r, 'box', M(m, S(1.6, 2.1, 0.05)), PAPER, emis=0.12)); I.append(it(r, 'box', M(m, T(0, 0.9, 0.03), S(1.35, 0.14, 0.02)), BLACK)); [I.append(it(r, 'box', M(m, T(-0.02 if q else 0, 0.66 - 0.17*q, 0.03), S(1.4 - 0.3*q, 0.11, 0.02)), BLACK)) for q in range(2)]
    I.append(it(r, 'box', M(m, T(-0.33, -0.1, 0.03), S(0.72, 0.85, 0.02)), (0.72, 0.7, 0.64))); [I.append(it(r, 'box', M(m, T(0.42, 0.25 - 0.11*q, 0.03), S(0.6, 0.045, 0.02)), (0.5, 0.48, 0.45))) for q in range(8)]; [I.append(it(r, 'box', M(m, T(0, -0.66 - 0.11*q, 0.03), S(1.35, 0.045, 0.02)), (0.5, 0.48, 0.45))) for q in range(3)]
    sym(r, I, 'F', (-0.33, -0.1, 0.1), 0.5, (0.9, 0.1, 0.1), t, 0.12, 0.4, m0=m)
def news(r, I, t, s):
    room(r, I, (0.4, 0.34, 0.28), (0.25, 0.2, 0.17)); rays(r, I, (0.5, 0.43, 0.34), t)
    for sy in (0.45, 0.95): cyl(r, I, (-1.5, sy, -0.9), (1.5, sy, -0.9), 0.3, GREY, spec=1.6)
    for sx in (-1, 1): box(r, I, (sx*1.55, 0.8, -0.9), (0.25, 1.6, 1.0), (0.15, 0.3, 0.25), spec=1.0); I.append(it(r, 'cyl', M(T(sx*1.7, 0.9, -0.5), RZ(math.pi/2), RY(t*7), S(0.35, 0.1, 0.35)), RED, spec=1.2))
    for q in range(9): a = RNG[640 + q]; u = (t*0.75 + q/9) % 1; npage(r, I, M(T((a[0] - .5)*3.6*u, 0.9 + 3.4*u - 1.6*u*u, -1.3 + 1.0*a[1]*u), RZ(t*3 + q), RX(t*2 + q), S(0.28)), t)
    u = pop(t, st(2) + 0.25, 0.4); npage(r, I, M(T(0.05, 1.85 + 0.05*math.sin(t*7), 0.1), RZ(0.07*math.sin(t*4) + 5*(1 - min(1, u))), S(max(.02, u))), t)
    for sx in (-1,): P = M(T(-0.95, 0, 0.75), RY(0.5), S(0.75)); person(r, I, P, t, coat=(0.5, 0.35, 0.2), hat='cap', hatcol=(0.35, 0.25, 0.15), hands=[wp(P, (-0.45, 1.9 + 0.12*math.sin(t*13), 0.1)), wp(P, (0.4, 1.0, 0.3))], jaw=1.3)
def laugh(r, I, t, s):
    room(r, I, (0.22, 0.4, 0.42), (0.35, 0.22, 0.13)); [box(r, I, (-2.2 + 0.28*q, 2.4 + 0.02*(q % 3), -2.75), (0.2, 0.75 + 0.12*(q % 4), 0.3), [RED, GOLD, NAVY, GREEN, CREAM][q % 5]) for q in range(17)]; box(r, I, (0, 1.95, -2.7), (5, 0.1, 0.5), WOOD)
    b = abs(math.sin(t*14)); P = M(T(0, 0.04*b, -0.1), RX(0.02*b)); stud(r, I, P, t, coat=(0.5, 0.36, 0.24), hands=[wp(P, (-0.14, 1.05 + 0.04*b, 0.35)), np.array([0.62, 1.5, 0.3])], jaw=1.0 + 0.8*b, wide=1.35)
    npage(r, I, M(T(0.85, 1.55, 0.35), RY(-0.35), RZ(-0.15 + 0.06*math.sin(t*14)), S(0.5)), t); box(r, I, (0, 0.62, 0.65), (2.4, 0.12, 0.8), DKWOOD, spec=0.8); [box(r, I, (sx*1.0, 0.3, 0.65), (0.12, 0.6, 0.6), DKWOOD) for sx in (-1, 1)]; I.append(it(r, 'cyl', M(T(-0.75, 0.68, 0.7), S(0.12, 0.2, 0.12)), WHITE, spec=1.4))
    for sx in (-1, 1): u = (t*1.8 + (sx > 0)*0.5) % 1; sph(r, I, wp(P, (sx*(0.14 + 0.35*u), 1.68 + 0.15*math.sin(math.pi*u) - 0.3*u, 0.22)), 0.045, (0.5, 0.8, 1), emis=0.7)
def genius(r, I, t, s):
    box(r, I, (0, -0.05, 0), (12, 0.1, 10), (0.2, 0.15, 0.4)); cols = [RED, (0.15, 0.45, 0.8), GOLD, GREEN, (0.6, 0.2, 0.6)]
    for q in range(5): m = M(T(0.05*math.sin(q*2.1), 0.13 + 0.25*q, 0), RY(0.3*math.sin(q*1.7))); I.append(it(r, 'box', M(m, S(1.7 - 0.1*q, 0.22, 1.1)), cols[q], spec=0.8)); I.append(it(r, 'box', M(m, T(0.03, 0, 0.04), S(1.66 - 0.1*q, 0.16, 1.08)), CREAM))
    P = M(T(0, 1.25, 0), RY(0.1*math.sin(t*3)), S(0.68)); stud(r, I, P, t, hands=[wp(P, (-0.5, 1.95 + 0.08*math.sin(t*9), 0.2)), wp(P, (0.5, 1.95 - 0.08*math.sin(t*9), 0.2))], jaw=0.5); sym(r, I, 'int', (0, 3.05 + 0.06*math.sin(t*4), -0.7), 1.0, GOLD, t, 0.09); orbit(r, I, t, (0, 2.05, 0), 1.2, 6, 0.36)
def desk(r, I, x, z, s=1.0): box(r, I, (x, 0.72*s, z), (0.95*s, 0.08, 0.55*s), WOOD, spec=0.6); [box(r, I, (x + sx*0.4*s, 0.35*s, z), (0.07, 0.7*s, 0.45*s), DKWOOD) for sx in (-1, 1)]
def exam(r, I, t, s):
    classroom(r, I, t, (0.45, 0.35, 0.4)); u = cl((t - T_STAMP + 0.14)/0.16); hit_ = t > T_STAMP; j = 0.05*math.sin(t*60)*math.exp(-max(0, t - T_STAMP)*5) if hit_ else 0
    for x in (-1.5, 1.5): desk(r, I, x, -1.2); P = M(T(x, 0, -1.6)); person(r, I, P, t, coat=GREY, hair=BLACK, hands=[wp(P, (-0.2, 0.85, 0.4)), wp(P, (0.2 + 0.05*math.sin(t*15), 0.88, 0.4))])
    P = M(T(0, 0, -0.45)); stud(r, I, P, t, hands=[wp(P, (-0.55, 1.5 if hit_ else 0.85, 0.3)), wp(P, (0.55, 1.5 if hit_ else 0.88 + 0.03*math.sin(t*22), 0.3))], jaw=1.5 if hit_ else 0.3); desk(r, I, 0, 0.2, 1.15)
    m = M(T(j, 0.9, 0.22), RX(-1.05)); paper(r, I, M(m, S(0.6)), 1.5, 1.6, 6)
    if hit_: sym(r, I, 'F', (0.0, 0.0, 0.08), 0.55, (0.95, 0.08, 0.08), 0, 0.14, 0.6, m0=m)
    y = 1.1 + 3.0*(1 - u) + (3.2*ease((t - T_STAMP - 0.12)/0.3) if hit_ else 0); c = np.array([0.25*(1 if hit_ else 0)*ease((t - T_STAMP - 0.12)/0.3), y, 0.35]); I.append(it(r, 'cyl', M(T(*c), S(0.34, 0.16, 0.34)), RED, spec=1.4)); I.append(it(r, 'cyl', M(T(*(c + [0, 0.15, 0])), S(0.1, 0.45, 0.1)), WOOD)); sph(r, I, c + [0, 0.65, 0], 0.17, WOOD, spec=1.0)
def sweat(r, I, t, s):
    room(r, I, (0.55, 0.12, 0.16), (0.28, 0.1, 0.12)); rays(r, I, (0.75, 0.2, 0.22), t); j = 0.02*math.sin(t*45); P = M(T(j, 0.1, 0)); stud(r, I, P, t, hands=[wp(P, (-0.2, 1.75, 0.24)), wp(P, (0.2, 1.75, 0.24))] if False else [wp(P, (-0.3, 1.72, 0.1)), wp(P, (0.3, 1.72, 0.1))], jaw=1.5, wide=1.3)
    for q in range(8): a = RNG[660 + q]; u = (t*1.6 + a[0]) % 1; sx = 1 if q % 2 else -1; sph(r, I, wp(P, (sx*(0.2 + 0.5*u), 1.8 + 0.3*math.sin(math.pi*u) - 0.4*u*a[1], 0.15)), 0.05*(1 - 0.5*u), (0.5, 0.8, 1), emis=0.7)
    for q in range(5): a = -0.9 + 0.45*q; c = np.array([1.12*math.sin(a), 1.6 + 1.1*math.cos(a), -0.5]); m = M(T(*c), RZ(-a + 0.15*math.sin(t*6 + q)), S(0.31)); paper(r, I, m, 1.5, 1.9, 0); sym(r, I, 'F', (0, 0, 0.1), 0.8, (0.95, 0.08, 0.08), 0, 0.13, 0.5, m0=m)
def bars(r, I, t, s):
    room(r, I, (0.16, 0.22, 0.45), (0.14, 0.14, 0.3)); rays(r, I, (0.24, 0.32, 0.6), t); u = eob((t - T_BALL)/0.5)
    for x, h, c, k in ((-0.7, 2.3, (0.2, 0.9, 0.4), 'int'), (0.7, 0.5, RED, 'x')): H = 0.05 + h*max(0, u); box(r, I, (x, H/2, -0.4), (0.85, H, 0.7), c, spec=1.2, emis=0.15); sym(r, I, k, (x, H + 0.6, -0.4), 0.7, GOLD if k == 'int' else WHITE, t, 0.1)
def book(r, I, p, rot, col, s=1.0):
    m = M(T(*p), RZ(rot), RY(0.4), S(s)); I.append(it(r, 'box', M(m, S(0.95, 0.24, 0.7)), col, spec=0.8)); I.append(it(r, 'box', M(m, T(0.03, 0, 0.03), S(0.92, 0.17, 0.69)), CREAM)); I.append(it(r, 'sph', M(m, T(0, 0.14, 0.0), S(0.2, 0.03, 0.16)), WHITE))
def sink(r, I, t, s):
    u = cl((t - wt(7, 'languages'))/(st(8) + JCUT - wt(7, 'languages'))); y = 0.55 - 0.75*ease(u); tilt = 0.05 + 0.35*ease(u)
    sph(r, I, (1.3, 4.1, -6), 0.8, (1, 0.9, 0.4), emis=0.8); [sph(r, I, (-2.5 + 1.1*q, 3.7 + 0.4*(q % 2), -6), (0.8, 0.35, 0.4), WHITE, emis=0.3) for q in range(5)]
    for q in range(13):
        for k in range(6): h = 0.1*math.sin(t*4 + q*0.9 + k*1.7); box(r, I, (-4.2 + 0.7*q, 0.15 + h - 0.02*k, 1.4 - 1.0*k), (0.72, 0.6, 1.02), mix((0.08, 0.36, 0.72), (0.2, 0.65, 0.9), 0.5 + 4*h), spec=1.4)
    Q = M(T(0, y, 0.0), RZ(tilt), RX(0.05*math.sin(t*5))); I.append(it(r, 'rb', M(Q, T(0, 0.25, 0), S(1.15, 0.3, 0.5)), WOOD, spec=0.5)); I.append(it(r, 'box', M(Q, T(0, 0.52, 0), S(2.1, 0.07, 0.85)), DKWOOD)); cyl(r, I, wp(Q, (-0.75, 0.5, 0)), wp(Q, (-0.75, 2.3, 0)), 0.04, WOOD); I.append(it(r, 'box', M(Q, T(-0.42, 2.0, 0), S(0.65, 0.5, 0.03)), (0.2, 0.9, 0.4), emis=0.2)); sym(r, I, 'int', (-0.42, 2.0, 0.05), 0.28, WHITE, 0, 0.1, m0=Q)
    P = M(Q, T(-0.1, 0.4, 0), S(0.8)); stud(r, I, P, t, hands=[wp(P, (-0.5, 1.95 + 0.1*math.sin(t*15), 0.1)), wp(P, (0.5, 1.95 - 0.1*math.sin(t*15), 0.1))], jaw=1.5)
    for q in range(5):
        t0 = wt(7, 'languages') - 0.2 + 0.2*q; v = (t - t0)/0.28; tg = np.array(wp(Q, (0.62 + 0.06*math.sin(q*3), 0.68 + 0.22*q, 0.05)))
        if v > 0: book(r, I, tg + np.array([0, 2.6*(1 - min(1, v)), 0]), tilt + 0.08*math.sin(q*5), [RED, GOLD, NAVY, (0.6, 0.2, 0.6), GREEN][q], 0.85)
def young(r, I, t, s):
    classroom(r, I, t, (0.5, 0.4, 0.28))
    for q, (x, z, c, h) in enumerate(((-1.05, -0.5, (0.35, 0.2, 0.2), BLACK), (1.05, -0.5, (0.2, 0.32, 0.25), (0.6, 0.4, 0.2)), (-0.45, -1.2, GREY, (0.5, 0.2, 0.1)), (0.5, -1.2, (0.3, 0.25, 0.4), BLACK))): P = M(T(x, 0, z), RY(-x*0.45), RX(0.08), S(1.42)); person(r, I, P, t, coat=c, hair=h, jaw=0.25, beard=h if q < 2 else None, hands=[wp(P, (-0.3, 0.85, 0.25)), wp(P, (0.3, 0.85, 0.25))])
    P = M(T(0, 0.05*abs(math.sin(t*9)), 0.45), S(0.88)); stud(r, I, P, t, hands=[wp(P, (-0.4, 0.95, 0.2)), wp(P, (0.45, 2.0 + 0.06*math.sin(t*12), 0.1))], jaw=0.8)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('board', 'genius', 'crush'):
        for j in range(90): a = RNG[3000 + j]; u = (t*(0.8 + a[4]) + a[0]) % 1; th = a[1]*6.283; q = 0.3 + 1.9*u; out.append([q*math.cos(th), 1.7 + q*math.sin(th), -0.5 + a[2], 0.035*(1 - u) + .004, *((1.0, 0.85, 0.3) if j % 2 else (0.4, 0.95, 1.0))])
    if s_ == 'genius':
        for j in range(120): a = RNG[3700 + j]; out.append([(a[0] - .5)*20, -2 + 14*a[1], -10, 0.04 + 0.03*a[2], 1, 1, 0.95])
    if s_ == 'sink':
        for j in range(70): a = RNG[3200 + j]; u = (t*1.8 + a[0]) % 1; out.append([(a[1] - .5)*2.6, 0.5 + 1.0*math.sin(math.pi*u)*a[2], 0.5 + 0.4*a[3], 0.05*(1 - 0.5*u), 0.8, 0.93, 1.0])
    if s_ not in ('sink', 'genius'): dust(out, t, 3300, 40)
    burst(out, t, T_BALL, (0, 1.6, 0.4), 3600, 130, (0.3, 1.0, 0.5)); burst(out, t, T_STAMP, (0, 1.0, 0.4), 3500, 120, (1, 0.2, 0.15), 0.6); burst(out, t, wt(1, 'crushed'), (0, 1.6, 0.4), 3800, 130, (1, 0.8, 0.2)); burst(out, t, wt(1, 'never') + 0.1, (0, 1.7, 0.5), 3850, 90, (1, 0.3, 0.2), 0.5)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(grade=np.array([-0.3, 1.75, 0.2]), kid=np.array([0.0, 1.5, 0.6]))
IMPACTS = [(0.05, 1.0), (wt(1, 'never'), 1.0), (wt(1, 'crushed'), 1.0), (wt(2, 0), 0.8), (wt(2, 'newspaper'), 0.8), (wt(2, 'flunked'), 1.0), (wt(3, 'laughed'), 0.7), (wt(3, 'calculus'), 1.0), (wt(3, 'fifteen'), 0.8), (wt(4, 'sixteen'), 0.7), (T_STAMP, 1.0), (wt(5, 0), 0.8), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(7, 'brilliant'), 0.8), (wt(7, 'languages'), 1.0), (wt(7, 'sank'), 0.9), (wt(8, 'two'), 0.9), (wt(8, 'young'), 0.8)]
GLITCH = [wt(1, 'he', occ=1), wt(2, 'flunked'), T_STAMP, T_BALL, wt(7, 'languages')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
