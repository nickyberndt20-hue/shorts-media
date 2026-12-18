"""The medieval water myth (top-3, brand TLTY 2i). Sets: street, mud, tavern, barrel, pipe, school, fines, empty, lunch, wise."""
import kit
from kit import *
HERO0 = ((0.1, 1.2, 5.6), (0.1, 1.75, 0.0), 58)
HERO = ((0.4, 1.25, 6.0), (0.1, 1.75, 0.0), 58)
SPEC = [
 (0, None, 'street', HERO0, HERO),
 (1, None, 'street', ((-1.5, 1.1, 4.4), (0.0, 1.9, 0.0), 58), ((-1.2, 1.1, 3.9), (0.0, 1.9, 0.0), 58)),
 (1, 'water', 'street', ((1.5, 1.6, 3.4), (0.2, 1.4, 0.2), 56), ((1.2, 1.5, 2.9), (0.2, 1.4, 0.2), 56)),
 (1, 'street', 'street', ((0.3, 3.2, 5.6), (0.0, 1.4, 0.0), 56), ((0.2, 2.9, 5.0), (0.0, 1.5, 0.0), 56)),
 (2, None, 'mud', ((0.6, 1.8, 4.0), (0.0, 1.15, 0.0), 54), ((0.4, 1.7, 3.4), (0.0, 1.2, 0.0), 52)),
 (2, 'so', 'tavern', ((0.7, 1.7, 4.6), (0.0, 1.5, 0.0), 54), ((0.5, 1.6, 3.9), (0.0, 1.5, 0.0), 54)),
 (3, None, 'barrel', ((0.5, 1.4, 4.4), (0.0, 1.35, 0.0), 54), ((0.3, 1.3, 3.8), (0.0, 1.35, 0.0), 54)),
 (4, None, 'pipe', ((-0.9, 2.2, 6.2), (-0.2, 1.4, 0.0), 54), ((-0.7, 2.1, 5.6), (-0.1, 1.4, 0.0), 54)),
 (4, 'london', 'pipe', ((1.4, 2.0, 4.6), (0.6, 1.3, 0.0), 54), ((1.2, 1.9, 4.1), (0.6, 1.3, 0.0), 54)),
 (4, 'pipes', 'pipe', ((0.2, 0.5, 3.3), (0.0, 0.45, 0.6), 54), ((0.5, 0.5, 2.9), (0.2, 0.45, 0.6), 54)),
 (4, 'clean', 'pipe', ((-1.6, 2.3, 3.9), (-1.0, 1.9, 0.0), 54), ((-1.45, 2.2, 3.4), (-1.0, 1.95, 0.0), 54)),
 (5, None, 'school', ((0.8, 1.9, 4.2), (0.0, 1.4, 0.0), 54), ((0.6, 1.8, 3.6), (0.0, 1.4, 0.0), 54)),
 (5, 'thousand', 'school', ((-0.4, 2.2, 2.7), (0.0, 1.15, 0.2), 52), ((-0.3, 2.1, 2.3), (0.0, 1.15, 0.2), 50)),
 (6, None, 'monks', ((0.0, 1.6, 5.1), (0.0, 1.45, 0.0), 54), ((0.0, 1.6, 4.5), (0.0, 1.45, 0.0), 54)),
 (6, 'ale', 'monks', ((0.9, 1.6, 3.4), (0.75, 1.5, 0.0), 54), ((0.85, 1.6, 2.9), (0.75, 1.55, 0.0), 52)),
 (6, 'water', 'monks', ((0.6, 1.5, 3.3), (0.75, 1.5, 0.0), 54), ((0.65, 1.5, 2.8), (0.75, 1.5, 0.0), 54)),
 (7, None, 'fines', ((0.8, 1.7, 4.5), (0.0, 1.45, 0.0), 54), ((0.6, 1.6, 4.0), (0.0, 1.45, 0.0), 54)),
 (8, None, 'fines', ((-0.6, 1.7, 4.9), (0.0, 1.45, 0.0), 54), ((-0.5, 1.6, 4.3), (-0.05, 1.45, 0.0), 54)),
 (8, 'you', 'fines', ((0.5, 1.6, 4.9), (0.0, 1.5, 0.0), 54), ((0.4, 1.6, 4.3), (0.0, 1.5, 0.0), 54)),
 (9, None, 'empty', ((0.9, 1.7, 4.6), (0.0, 1.2, 0.0), 54), ((0.6, 1.5, 3.8), (0.0, 1.2, 0.0), 54)),
 (10, None, 'empty', ((0.2, 1.5, 3.0), (0.0, 1.3, -0.3), 52), ((0.15, 1.5, 2.7), (0.0, 1.35, -0.3), 50)),
 (11, None, 'tavern', ((-0.8, 1.6, 4.5), (0.0, 1.5, 0.0), 56), ((-0.6, 1.5, 3.9), (0.0, 1.55, 0.0), 56)),
 (11, 'beer', 'lunch', ((0.6, 2.0, 4.3), (0.0, 1.55, 0.0), 54), ((0.4, 1.9, 3.7), (0.0, 1.6, 0.0), 52)),
 (12, None, 'wise', ((0.0, 1.7, 4.8), (0.0, 1.45, 0.0), 54), ((0.0, 1.65, 4.2), (0.0, 1.45, 0.0), 54)),
 (12, 'they', 'wise', ((-0.5, 1.7, 4.6), (0.0, 1.5, 0.0), 52), ((-0.4, 1.65, 4.0), (0.0, 1.5, 0.0), 52)),
 (13, None, 'street', ((0.1, 1.2, 5.7), (0.0, 1.75, 0.0), 57), ((0.1, 1.2, 5.3), (0.0, 1.75, 0.0), 57)),
 (13, 'chad', 'street', ((1.4, 1.2, 5.1), (0.0, 1.75, 0.0), 57), ((1.3, 1.2, 4.8), (0.0, 1.75, 0.0), 57)),
 (13, 'soyjak', 'street', ((-1.4, 1.2, 5.1), (0.0, 1.75, 0.0), 57), ((-1.3, 1.2, 4.8), (0.0, 1.75, 0.0), 57)),
 (14, None, 'street', ((0.0, 1.25, 6.0), (0.1, 1.75, 0.0), 58), ((0.4, 1.25, 6.0), (0.1, 1.75, 0.0), 58)),
 (14, 'hoped', 'street', HERO, HERO0),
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
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.16, 0.16, 0.22))
def SHADOW_FOR(n, t): return ((0, 1.2, 0), SH.get(SETOF[n], 7.0))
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
FOG = (18.0, 70.0)
T_BALL = wt(11, 'nope'); T_PAY = wt(8, 'you')
BGS = dict(street=(0.45, 0.62, 0.85), mud=(0.4, 0.45, 0.32), tavern=(0.3, 0.17, 0.09), barrel=(0.45, 0.16, 0.12), pipe=(0.45, 0.68, 0.92), school=(0.26, 0.2, 0.16), monks=(0.26, 0.2, 0.16), fines=(0.42, 0.5, 0.65), empty=(0.14, 0.14, 0.22), lunch=(0.55, 0.3, 0.08), wise=(0.42, 0.6, 0.85))
SH = dict(street=9.0, pipe=9.0)
STONE = (0.62, 0.58, 0.52); DST = (0.45, 0.42, 0.4); WAT = (0.25, 0.65, 1.0); BEER = (1.0, 0.65, 0.1); FOAM = (1.0, 0.97, 0.88); LEAD = (0.45, 0.48, 0.55); SLIME = (0.4, 0.55, 0.12); GRASS = (0.3, 0.52, 0.2)
def build(r): kit.build(r)
def hood(r, I, Pm, col):    # medieval hood + shoulder cape
    I.append(it(r, 'sph', M(Pm, T(0, 1.71, -0.1), S(0.21, 0.23, 0.17)), col)); I.append(it(r, 'cone', M(Pm, T(0, 1.56, 0), S(0.36, -0.24, 0.28)), col)); I.append(it(r, 'cone', M(Pm, T(0, 2.06, -0.16), RX(-0.5), S(0.12, -0.3, 0.12)), col))
TUN = [(0.75, 0.3, 0.2), (0.25, 0.45, 0.6), (0.45, 0.55, 0.22), (0.8, 0.6, 0.2), (0.5, 0.28, 0.5), (0.6, 0.42, 0.28)]
def folk(r, I, Pm, t, q=0, hd=True, **kw):
    person(r, I, Pm, t, coat=TUN[q % 6], legs=(0.35, 0.26, 0.2), hair=[(0.35, 0.2, 0.1), (0.8, 0.6, 0.3), (0.15, 0.1, 0.08)][q % 3], skirt=q % 3 == 1, **kw); I.append(it(r, 'box', M(Pm, T(0, 0.95, 0), S(0.5, 0.07, 0.36)), DKWOOD))
    if hd: hood(r, I, Pm, mix(TUN[(q + 2) % 6], BLACK, 0.25))
def monk(r, I, Pm, t, **kw):
    person(r, I, Pm, t, coat=(0.36, 0.24, 0.15), skirt=True, hair=(0.3, 0.18, 0.1), **kw); I.append(it(r, 'sph', M(Pm, T(0, 1.77, -0.03), S(0.13, 0.1, 0.12)), SKIN)); I.append(it(r, 'cone', M(Pm, T(0, 1.52, 0), S(0.34, -0.2, 0.26)), (0.28, 0.18, 0.11))); cyl(r, I, wp(Pm, (0.0, 0.95, 0.24)), wp(Pm, (0.03, 0.5, 0.36)), 0.03, CREAM)
def mug(r, I, m, s=1.0, beer=True, t=0):
    Q = M(m, S(s)); I.append(it(r, 'cyl', M(Q, S(0.2, 0.42, 0.2)), WOOD)); [I.append(it(r, 'cyl', M(Q, T(0, y, 0), S(0.21, 0.045, 0.21)), GREY, spec=1.4)) for y in (0.05, 0.32)]; I.append(it(r, 'ring', M(Q, T(0.24, 0.21, 0), S(0.12, 0.14, 0.6)), DKWOOD))
    if beer: [I.append(it(r, 'sph', M(Q, T(0.11*math.cos(a), 0.44 + 0.015*math.sin(t*9 + a), 0.11*math.sin(a)), S(0.12, 0.08, 0.12)), FOAM, emis=0.2)) for a in (0.3, 1.9, 3.4, 5.0)]
    else: I.append(it(r, 'cyl', M(Q, T(0, 0.38, 0), S(0.17, 0.05, 0.17)), WAT, spec=1.8, emis=0.3))
def keg(r, I, m, s=1.0, ax=True):     # lying barrel along z if ax
    Q = M(m, RX(math.pi/2), S(s)) if ax else M(m, S(s)); [I.append(it(r, 'cyl', M(Q, T(0, y, 0), S(w, h, w)), WOOD)) for y, h, w in ((-0.5, 0.3, 0.38), (-0.22, 0.44, 0.43), (0.2, 0.3, 0.38))]; [I.append(it(r, 'cyl', M(Q, T(0, y, 0), S(w, 0.05, w)), GREY, spec=1.3)) for y, w in ((-0.42, 0.4), (-0.2, 0.445), (0.15, 0.445), (0.4, 0.4))]
def bucket(r, I, p, s, col, full=True, em=0.3):
    p = np.array(p, float); [I.append(it(r, 'cyl', M(T(*(p + np.array([0, (-0.3 + 0.22*k)*s, 0]))), S((0.2 + 0.035*k)*s, 0.23*s, (0.2 + 0.035*k)*s)), mix(WOOD, DKWOOD, 0.3*(k % 2)))) for k in range(3)]; I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.3*s, 0]))), S(0.29*s, 0.04*s, 0.29*s)), GREY, spec=1.2))
    if full: I.append(it(r, 'cyl', M(T(*(p + np.array([0, 0.37*s, 0]))), S(0.25*s, 0.05*s, 0.25*s)), col, spec=1.8, emis=em))
def jet(r, I, p0, v, t, n=13, rad=0.1, col=WAT, dt=0.055, g_=7.0):
    q = np.array(p0, float); v = np.array(v, float)
    for k in range(n):
        u = k*dt; a = p0 + v*u + np.array([0, -0.5*g_*u*u, 0]); w = u + dt; b = p0 + v*w + np.array([0, -0.5*g_*w*w, 0]); j = 0.02*math.sin(t*40 - k*1.9)
        cyl(r, I, a + np.array([j, 0, j]), b, rad*(1 + 0.25*math.sin(t*34 - k*1.6)), col, spec=1.6, emis=0.35)
        if b[1] < 0.03: break
    return b
def house(r, I, x, z, w, h, q, ry=0.0):
    m = M(T(x, 0, z), RY(ry)); I.append(it(r, 'box', M(m, T(0, h/2, 0), S(w, h, 1.4)), (0.92, 0.85, 0.7))); I.append(it(r, 'cone', M(m, T(0, h + 1.0, 0), RY(0.785), S(w*0.8, -1.05, 1.15)), [(0.6, 0.25, 0.15), (0.45, 0.3, 0.2), (0.35, 0.3, 0.36)][q % 3]))
    for a, b in (((-w/2 + .06, h/2), (0.12, h)), ((w/2 - .06, h/2), (0.12, h)), ((0, h*0.5), (w, 0.12)), ((0, h - .06), (w, 0.12)), ((0, h*0.75), (0.1, h*0.5))): I.append(it(r, 'box', M(m, T(a[0], a[1], 0.71), S(b[0], b[1], 0.05)), DKWOOD))
    for sx in (-1, 1): I.append(it(r, 'box', M(m, T(sx*w*0.25, h*0.75, 0.71), S(w*0.2, h*0.22, 0.05)), (1, 0.8, 0.4), emis=0.5))
def cobble(r, I):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.46, 0.43, 0.4)); [box(r, I, (-3 + 0.75*(q % 9) + 0.3*RNG[q][0], 0.0, -1.5 + 0.8*(q//9) + 0.2*RNG[q][1]), (0.5, 0.05, 0.42), mix((0.5, 0.47, 0.43), (0.36, 0.34, 0.33), RNG[q][2])) for q in range(45)]
def conduit(r, I, t, jets=True):   # stone water tower with spouts
    box(r, I, (0, 0.3, -0.9), (2.1, 0.6, 1.7), DST); box(r, I, (0, 1.55, -1.0), (1.35, 2.1, 1.2), STONE); box(r, I, (0, 2.65, -1.0), (1.6, 0.16, 1.4), DST); I.append(it(r, 'cone', M(T(0, 3.75, -1.0), RY(0.785), S(1.05, -1.05, 1.0)), LEAD, spec=1.0)); sph(r, I, (0, 3.85, -1.0), 0.14, GOLD, spec=1.5); box(r, I, (0, 1.0, -0.38), (0.6, 0.9, 0.05), DKWOOD) if False else None
    for k in range(4): box(r, I, (0, 0.85 + 0.48*k, -0.39), (1.36, 0.03, 0.03), DST)
    box(r, I, (0, 0.35, 0.05), (2.2, 0.5, 0.9), DST); box(r, I, (0, 0.56, 0.05), (1.9, 0.12, 0.66), WAT, spec=1.8, emis=0.35); E_ = []
    for x in (-0.48, 0.0, 0.48):
        cyl(r, I, (x, 1.62, -0.4), (x, 1.62, -0.12), 0.1, LEAD, spec=1.5); sph(r, I, (x, 1.64, -0.38), 0.17, GOLD, spec=1.3)
    return E_
def street(r, I, t, s):
    cobble(r, I); [house(r, I, x, z, w, h, q, ry) for q, (x, z, w, h, ry) in enumerate([(-3.0, -2.6, 2.0, 2.7, 0.35), (3.0, -2.6, 2.0, 2.4, -0.35), (-1.3, -5.2, 2.2, 3.4, 0), (1.3, -5.4, 2.2, 3.0, 0), (-4.6, -5.5, 2.4, 3.6, 0), (4.6, -5.5, 2.4, 3.3, 0)])]; conduit(r, I, t)
    jet(r, I, np.array([-0.48, 1.62, -0.12]), (-0.3, 0.6, 0.8), t, rad=0.11); jet(r, I, np.array([0.48, 1.62, -0.12]), (0.25, 0.5, 0.75), t + 1, rad=0.11)
    e = jet(r, I, np.array([0.0, 1.62, -0.1]), (1.35 + 0.15*math.sin(t*6), 1.5, 2.0), t, n=9, rad=0.17)     # the wild middle jet hits the beer keg
    K = M(T(0.95 + 0.05*math.sin(t*31), 1.55 + 0.06*math.sin(t*23), 0.95), RZ(t*5), RY(0.5)); keg(r, I, K, 0.62); P = M(T(1.35, 0.0, 0.3), RY(-0.6), RZ(-0.25 + 0.05*math.sin(t*19)), RX(-0.15)); folk(r, I, P, t, 0, hands=[wp(P, (-0.4, 1.9, 0.35)), wp(P, (0.45, 1.8 + 0.1*math.sin(t*17), 0.3))], jaw=1.3); mug(r, I, M(T(*wp(P, (-0.4, 1.95, 0.4))), RZ(0.9)), 0.8, True, t)
    for q, x in enumerate((-1.3, -0.6)): P = M(T(x, 0, 0.85 - 0.25*q), RY(1.9 - 0.5*q)); h = wp(P, (0, 1.2 + 0.12*math.sin(t*7 + q), 0.5)); folk(r, I, P, t, q + 1, hands=[h + np.array([-0.1, 0, 0.12]), h + np.array([0.1, 0, -0.12])], jaw=0.5); bucket(r, I, h, 0.85, WAT)
def mud(r, I, t, s):
    box(r, I, (0, -0.1, 0), (30, 0.2, 30), (0.34, 0.3, 0.16)); [house(r, I, x, -4.2, 2.0, 2.4, q) for q, x in enumerate((-2.6, 0, 2.6))]; I.append(it(r, 'cyl', M(T(0.1, 0.0, 0.4), S(1.7, 0.04, 1.2)), SLIME, spec=1.6, emis=0.1)); bucket(r, I, (0.35, 0.75, 0.7), 1.5, SLIME)
    for q in range(5): u = (t*0.7 + q/5) % 1; sph(r, I, (0.15 + 0.12*q, 1.25 + 0.1*math.sin(q), 0.7), 0.1*math.sin(math.pi*u) + .01, (0.6, 0.75, 0.2), spec=1.5)
    for q in range(3): x = 0.05 + 0.3*q; [cyl(r, I, (x + 0.07*math.sin(k*1.3 + t*5 + q), 1.5 + 0.12*k, 0.7), (x + 0.07*math.sin((k + 1)*1.3 + t*5 + q), 1.62 + 0.12*k, 0.7), 0.025, (0.6, 0.85, 0.2), emis=0.7, alpha=0.8, order=2) for k in range(6)]
    P = M(T(-0.75, 0, 0.0), RY(0.7), RX(-0.1)); folk(r, I, P, t, 3, hands=[wp(P, (-0.05, 1.6, 0.26)), wp(P, (0.5, 1.45 + 0.15*math.sin(t*12), 0.35))], eyes=None); [cyl(r, I, (0.7 + 0.2*k, 0.1, 0.1), (0.7 + 0.2*k, 0.2, 0.35), 0.04, CREAM) for k in range(3)]; sph(r, I, (-0.3, 0.1, 1.2), (0.2, 0.08, 0.12), (0.5, 0.5, 0.45))
def tavern_set(r, I, t, dark=0.0):
    c = lambda a: mix(a, (0.05, 0.06, 0.14), dark); room(r, I, c((0.45, 0.27, 0.15)), c((0.3, 0.18, 0.1))); [box(r, I, (-3 + 1.5*q, 2.5, -2.85), (0.18, 5, 0.2), c(DKWOOD)) for q in range(5)]; box(r, I, (0, 3.9, -2.8), (8, 0.2, 0.25), c(DKWOOD))
    for q in range(5): keg(r, I, M(T(-1.7 + 0.85*q if q < 5 else 0, 0.45, -2.3)), 0.9); 
    for q in range(4): keg(r, I, M(T(-1.28 + 0.85*q, 1.2, -2.3)), 0.9)
    for sx in (-1, 1): sph(r, I, (sx*1.9, 2.9, -2.5), 0.12 + 0.02*math.sin(t*20), (1, 0.7, 0.2), emis=1.0 - 0.8*dark)
def tavern(r, I, t, s):
    tavern_set(r, I, t); box(r, I, (0, 0.8, 0.45), (3.0, 0.1, 0.9), WOOD); [box(r, I, (sx*1.2, 0.4, 0.45), (0.14, 0.8, 0.7), DKWOOD) for sx in (-1, 1)]; b = s == 11
    for q, x in enumerate((-1.15, -0.4, 0.4, 1.15)):
        P = M(T(x, 0.1*abs(math.sin(t*8 + q)) if b else 0, -0.4 - 0.2*(q % 2)), RZ(0.09*math.sin(t*6 + q))); u = 0.5 + 0.5*math.sin(t*8 + q*1.7); h = wp(P, (0.25, 1.95 + 0.25*u, 0.35)) if b else wp(P, (0.08, 1.5 + 0.08*u, 0.42)); H = [wp(P, (-0.4, 1.1, 0.4)), h]
        monk(r, I, P, t, hands=H, jaw=0.9*b) if q == 1 else folk(r, I, P, t, q, hands=H, jaw=0.9*b, hd=q != 3); mug(r, I, M(T(*(h + np.array([0, -0.1, 0.1]))), RX(-0.9*(not b)), RZ(0.2)), 0.85, True, t)
    for q in range(4): mug(r, I, M(T(-1.1 + 0.7*q, 0.85 + 0.04*abs(math.sin(t*9 + q)), 0.6)), 0.75, True, t)
def arrow3(r, I, tip, d, u, col=RED):
    tip = np.array(tip, float); d = np.array(d, float); o = tip + d*(1 - u)*3.5; cyl(r, I, o, o + d*1.1, 0.035, WOOD); spike(r, I, o + d*0.05, o - d*0.2, 0.09, GREY, spec=1.5); [I.append(it(r, 'box', M(seg(o + d*0.85, o + d*1.15, 1.0), RY(a), T(0, 0.5, 0), S(0.22, 0.9, 0.02)), col)) for a in (0, 1.57)]
def barrel(r, I, t, s):
    room(r, I, (0.6, 0.2, 0.14), (0.35, 0.16, 0.1)); [I.append(it(r, 'cone', M(T(0, 1.5, -2.85), RZ(q*math.pi/6 + t*0.7), S(0.5, 6, 0.02)), (0.85, 0.38, 0.16), emis=0.2)) for q in range(12)]; box(r, I, (0, 0.2, 0), (1.6, 0.4, 1.2), DKWOOD)
    ts = [wt(3, 'three'), wt(3, 'things'), wt(3, 'kill')]; hit = sum(math.exp(-(t - a)*9) for a in ts if t > a); keg(r, I, M(T(0.06*hit*math.sin(t*60), 1.25, 0), RZ(0.1*hit*math.sin(t*50))), 1.55, False)
    for sx in (-1, 1): sph(r, I, (sx*0.24, 1.55, 0.6), (0.13, 0.16, 0.07), WHITE, emis=0.3); sph(r, I, (sx*0.24 + 0.03*math.sin(t*30), 1.55, 0.67), 0.06, BLACK)
    sph(r, I, (0, 1.16, 0.64), (0.14, 0.2, 0.05), (0.2, 0.05, 0.03))
    for a, p, d in zip(ts, ((-0.5, 1.95, 0.45), (0.55, 1.3, 0.45), (-0.45, 0.8, 0.5)), ((-0.8, 0.45, 0.4), (0.85, 0.3, 0.43), (-0.8, -0.1, 0.55))):
        u = cl((t - a + 0.12)/0.12)
        if u > 0: arrow3(r, I, p, np.array(d)/np.linalg.norm(d), u, [RED, GOLD, (0.3, 0.6, 1)][ts.index(a)]);
        if u >= 1: jet(r, I, np.array(p), np.array([d[0]*1.2, 0.6, 0.8]), t, rad=0.05, col=BEER)
def pipe(r, I, t, s):
    for x0, x1, h in ((-7, -0.4, 0.5), (-0.4, 7, 0.5)): box(r, I, ((x0 + x1)/2, h - 1.0 + 0.5, -1.6), (x1 - x0, 1.0, 4.0), GRASS)
    box(r, I, (0, 0.3, 0.42), (14, 0.9, 0.1), (0.48, 0.32, 0.18)); box(r, I, (0, -0.15, 2.0), (14, 0.1, 3.2), (0.4, 0.27, 0.15)); I.append(it(r, 'cone', M(T(-1.9, 2.6, -1.2), S(1.9, -2.0, 1.5)), mix(GRASS, STONE, 0.3)))
    sph(r, I, (-1.35, 1.65, 0.05), (0.5, 0.35, 0.3), DST); jet(r, I, np.array([-1.3, 1.75, 0.2]), (0.5, 0.9, 0.45), t, rad=0.1); cyl(r, I, (-0.95, 0.95, 0.35), (-0.95, 1.1, 0.35), 0.55, DST); cyl(r, I, (-0.95, 1.08, 0.35), (-0.95, 1.13, 0.35), 0.47, WAT, spec=1.8, emis=0.4)
    for q in range(7): x = -0.85 + 0.42*q; cyl(r, I, (x, 0.42, 0.62), (x + 0.42, 0.42, 0.62), 0.15, LEAD, spec=1.6); cyl(r, I, (x, 0.42, 0.62), (x + 0.06, 0.42, 0.62), 0.19, (0.6, 0.63, 0.7), spec=1.6)
    cyl(r, I, (-0.85, 0.95, 0.5), (-0.85, 0.42, 0.62), 0.15, LEAD, spec=1.6); cyl(r, I, (1.95, 0.42, 0.62), (1.95, 1.15, 0.5), 0.15, LEAD, spec=1.6)
    for k in range(9): u = (t*0.8 + k/9) % 1; sph(r, I, (-0.85 + 2.8*u, 0.42, 0.8), (0.12, 0.07, 0.04), WAT, emis=1.0)
    for q, x in enumerate((0.7, 1.75, 2.8)): house(r, I, x, -1.9, 1.0, 1.3 + 0.3*(q % 2), q)
    for k in range(6): box(r, I, (0.15 + 0.6*k, 1.1, -0.8), (0.58, 0.8, 0.25), STONE); box(r, I, (0.0 + 0.6*k, 1.58, -0.8), (0.22, 0.2, 0.27), STONE)
    box(r, I, (1.95, 1.3, 0.2), (0.5, 0.6, 0.45), STONE); I.append(it(r, 'cone', M(T(1.95, 2.0, 0.2), RY(0.785), S(0.42, -0.42, 0.4)), LEAD)); jet(r, I, np.array([1.95, 1.4, 0.45]), (0.1, 0.4, 0.9), t, n=7, rad=0.06); P = M(T(1.3, 0.98, 0.15), RY(0.8), S(0.5)); folk(r, I, P, t, 0, cheer=True, jaw=0.8)
def cloister(r, I):
    room(r, I, (0.46, 0.38, 0.3), (0.36, 0.28, 0.2)); [(box(r, I, (x, 2.5, -2.8), (0.9, 1.7, 0.06), (1, 0.85, 0.5), emis=0.6), box(r, I, (x, 2.5, -2.76), (0.06, 1.7, 0.05), DST), box(r, I, (x, 2.5, -2.76), (0.9, 0.06, 0.05), DST), cyl(r, I, (x, 3.35, -2.83), (x, 3.35, -2.77), 0.45, (1, 0.85, 0.5), emis=0.6) if False else None) for x in (-1.6, 1.6)]
def school(r, I, t, s):
    cloister(r, I); box(r, I, (0, 0.45, 0.2), (2.0, 0.9, 1.1), WOOD); P = M(T(0, 0.35, -0.75)); u = pop(t, wt(5, 0) - 0.1, 0.4); monk(r, I, P, t, hands=[wp(P, (-0.55, 1.15, 0.6)), wp(P, (0.55, 1.2 + 0.12*math.sin(t*7), 0.6))], jaw=0.8, lean=0.15)
    for sx in (-1, 1): m = M(T(0, 1.0, 0.25), RZ(sx*0.16), T(sx*0.52, 0, 0)); I.append(it(r, 'box', M(m, S(1.06, 0.05, 1.05)), (0.45, 0.1, 0.08))); I.append(it(r, 'box', M(m, T(0, 0.06, 0), S(0.98, 0.09, 0.97)), CREAM, emis=0.2)); [I.append(it(r, 'box', M(m, T(0.0, 0.12, -0.36 + 0.11*k), S(0.78 - 0.16*(k % 3 == 2), 0.015, 0.035)), (0.25, 0.15, 0.1))) for k in range(8)]; I.append(it(r, 'box', M(m, T(-0.3, 0.125, -0.3), S(0.22, 0.02, 0.24)), RED if sx < 0 else (0.15, 0.3, 0.8), emis=0.3))
    a = (t*0.9) % 1; I.append(it(r, 'box', M(T(0, 1.06, 0.25), RZ(math.pi*a), T(0.5, 0, 0), S(0.96, 0.015, 0.95)), CREAM, emis=0.25)); cyl(r, I, (1.0, 0.9, -0.1), (1.0, 1.2, -0.1), 0.07, CREAM); sph(r, I, (1.0, 1.28, -0.1), (0.05, 0.1, 0.05), (1, 0.7, 0.2), emis=1.0)
def monks(r, I, t, s):
    cloister(r, I); box(r, I, (0, 0.42, 0.5), (2.6, 0.84, 0.6), WOOD); P = M(T(-0.8, 0.0, -0.2), RY(0.55)); monk(r, I, P, t, hands=[None, wp(P, (0.5, 1.6 + 0.1*math.sin(t*8), 0.5))], jaw=(0.4 + 0.6*abs(math.sin(t*12)))*(t < wt(6, 'ale')))
    Q = M(T(0.75, 0.0, -0.2), RY(-0.35)); w = t >= wt(6, 'water') - 0.06; a = t >= wt(6, 'ale') - 0.06; h0 = wp(Q, (-0.35, 1.5 if not w else 1.0, 0.5)); h1 = wp(Q, (0.4, 1.0 if not w else 1.2, 0.6)); folk(r, I, Q, t, 2, hands=[h0, h1], jaw=0.4 + 0.5*abs(math.sin(t*11))*a, hd=False)
    mug(r, I, M(T(*(h0 + np.array([0, -0.1, 0.1]))), RZ(0.0 if not w else 2.6)), 1.1 if not w else 0.8, not w, t); mug(r, I, M(T(*(h1 + np.array([0, -0.1, 0.1])))), 1.1 if w else 0.7, False, t)
def fines(r, I, t, s):
    cobble(r, I); house(r, I, -2.4, -3.2, 2.2, 2.6, 0); house(r, I, 2.5, -3.2, 2.2, 2.8, 1); conduit(r, I, t); foul = cl((t - wt(8, 0))/0.8) if s == 8 else 0.0; box(r, I, (0, 0.6, 0.05), (1.92, 0.1, 0.68), mix(WAT, SLIME, foul), spec=1.5, emis=0.3); jet(r, I, np.array([0.48, 1.62, -0.12]), (0.0, 0.4, 0.6), t, rad=0.08)
    P = M(T(-0.85, 0.0, 0.55), RY(0.75)); h = wp(P, (0.1, 1.45, 0.55)); pay = t >= T_PAY - 0.05; person(r, I, P, t, coat=(0.7, 0.62, 0.5), legs=(0.35, 0.26, 0.2), hair=(0.15, 0.1, 0.08), beard=(0.2, 0.12, 0.08), wide=1.3, hands=[wp(P, (-0.45, 1.9, 0.2)), wp(P, (0.45, 1.9, 0.2))] if pay else [h + np.array([-0.15, 0, 0]), h + np.array([0.15, 0, 0])], jaw=1.3 if pay else 0.2); I.append(it(r, 'box', M(P, T(0, 0.95, 0.27), S(0.44, 0.7, 0.04)), (0.9, 0.3, 0.25)))
    if not pay: bucket(r, I, h, 1.0, SLIME); s == 8 and jet(r, I, h + np.array([0.25, 0.1, 0.0]), (1.0, 0.5, -0.5), t, rad=0.12, col=SLIME)
    Q = M(T(0.95, 0.0, 0.5), RY(-0.75)); g_ = wp(Q, (-0.45, 1.5, 0.6)); person(r, I, Q, t, coat=(0.6, 0.12, 0.12), legs=(0.3, 0.3, 0.34), hands=[g_, wp(Q, (0.45, 1.3, 0.2))], jaw=0.8, wide=1.15); I.append(it(r, 'sph', M(Q, T(0, 1.74, -0.02), S(0.21, 0.19, 0.2)), LEAD, spec=1.8)); I.append(it(r, 'cyl', M(Q, T(0, 1.72, 0), S(0.28, 0.03, 0.28)), LEAD, spec=1.8)); a = wp(Q, (0.45, 0, 0.2)); cyl(r, I, a, a + np.array([0, 2.4, 0]), 0.03, WOOD); spike(r, I, a + np.array([0, 2.35, 0]), a + np.array([0, 2.8, 0]), 0.08, GREY, spec=1.6)
    if pay:
        for q in range(26): a = RNG[400 + q]; u = (t*(1.1 + 0.4*a[0]) + a[1]) % 1; p = wp(P, (0.1, 1.0, 0.3))*(1 - u) + g_*u + np.array([0, 2.6*u*(1 - u)*(0.5 + a[2]), 0.3*a[3]]); I.append(it(r, 'cyl', M(T(*p), RX(t*9 + q), RZ(t*6 + q), S(0.085, 0.03, 0.085)), GOLD, spec=1.6, emis=0.4))
def empty(r, I, t, s):
    tavern_set(r, I, t, 0.55); box(r, I, (0, 0.8, 0.35), (2.6, 0.1, 0.9), WOOD); [box(r, I, (sx*1.05, 0.4, 0.35), (0.14, 0.8, 0.7), DKWOOD) for sx in (-1, 1)]; P = M(T(0, 0.05, -0.45)); person(r, I, P, t, coat=(0.7, 0.62, 0.5), legs=(0.3, 0.2, 0.15), hair=(0.5, 0.25, 0.1), beard=(0.5, 0.25, 0.1), wide=1.3, hands=[wp(P, (-0.22, 1.42, 0.3)), wp(P, (0.22, 1.42, 0.3))], lean=0.12)
    mug(r, I, M(T(-0.75, 1.0, 0.5), RZ(1.5), RY(0.4)), 0.9, False); mug(r, I, M(T(0.75, 0.86, 0.5)), 0.9, True, t); a = t*3; sph(r, I, (0.75 + 0.35*math.cos(a), 1.55 + 0.1*math.sin(t*9), 0.5 + 0.3*math.sin(a)), 0.035, BLACK); [I.append(it(r, 'sph', M(T(0.75 + 0.35*math.cos(a), 1.58 + 0.1*math.sin(t*9), 0.5 + 0.3*math.sin(a)), RZ(sx*0.6), S(0.07, 0.015, 0.03)), WHITE, alpha=0.6, order=2)) for sx in (-1, 1)]
    x = 1.6 - 0.9*((t - st(9))*0.5); q = np.array([x, 0.32, 1.2]); [cyl(r, I, q + np.array([0.3*math.cos(k*1.05 + t*4), 0.3*math.sin(k*1.05 + t*4), 0]), q - np.array([0.3*math.cos(k*1.05 + t*4), 0.3*math.sin(k*1.05 + t*4), 0]), 0.025, (0.75, 0.62, 0.3)) for k in range(6)]; [cyl(r, I, q + 0.28*np.array([math.cos(k*2.4 + t*4), math.sin(k*2.4 + t*4), 0.4*math.sin(k)]), q + 0.28*np.array([math.cos(k*2.4 + 2 + t*4), math.sin(k*2.4 + 2 + t*4), 0.4*math.cos(k)]), 0.018, (0.85, 0.7, 0.35)) for k in range(12)]
def lunch(r, I, t, s):
    room(r, I, (0.75, 0.42, 0.12), (0.4, 0.2, 0.08)); [I.append(it(r, 'cone', M(T(0, 1.6, -2.85), RZ(q*math.pi/6 + t*0.8), S(0.5, 6, 0.02)), (0.95, 0.62, 0.2), emis=0.3)) for q in range(12)]; b = 1 + 0.05*math.sin(t*12); m = M(T(0, 0.25, 0), RZ(0.05*math.sin(t*8)), S(1, b, 1)); mug(r, I, m, 3.0, True, t); box(r, I, (0, 0.12, 0), (2.4, 0.25, 1.6), DKWOOD)
    k = wp(m, (0, 1.35, 0)); u = pop(t, wt(11, 'lunch') - 0.1, 0.3); f = 0.25 + 0.9*u
    a = k + np.array([-0.38, 0.15*f + 0.1, 0.1]); I.append(it(r, 'rb', M(T(*a), RZ(0.5), S(0.2, 0.5*f, 0.18)), (0.82, 0.55, 0.25))); [box(r, I, a + np.array([-0.02, -0.15 + 0.18*q, 0.17]), (0.24, 0.04, 0.04), CREAM, rot=RZ(0.8)) for q in range(3)]
    c = k + np.array([0.05, 0.25*f, -0.1]); I.append(it(r, 'cone', M(T(*c), RX(1.3), RZ(0.1), T(0, -0.3, 0), S(0.42, 0.75*f, 0.2)), (1.0, 0.8, 0.2))); d = k + np.array([0.42, 0.3*f, 0.1]); cyl(r, I, d, d + np.array([0.14, 0.45*f, 0]), 0.05, WHITE); I.append(it(r, 'sph', M(T(*d), RZ(-0.3), S(0.24, 0.32, 0.22)), (0.62, 0.3, 0.12), spec=1.2)); sph(r, I, d + np.array([0.15, 0.48*f, 0]), 0.09, WHITE)
def wise(r, I, t, s):
    cobble(r, I); house(r, I, -2.3, -3.0, 2.2, 2.6, 0); house(r, I, 2.3, -3.0, 2.2, 2.8, 2); u = pop(t, wt(12, 'good') - 0.1); v = pop(t, wt(12, 'bad') - 0.1)
    P = M(T(0, 0, -0.5)); a = np.array([-0.66, 1.2 + 0.1*u, 0.2]); b = np.array([0.66, 1.1 - 0.1*v, 0.2]); person(r, I, P, t, coat=(0.25, 0.45, 0.6), skirt=True, hair=(0.6, 0.35, 0.15), hands=[a + np.array([0.15, 0.1, 0]), b + np.array([-0.15, 0.1, 0])], jaw=0.4); bucket(r, I, a, 1.1, WAT, em=0.6); bucket(r, I, b, 1.1, SLIME)
    if u > 0.02: c = a + np.array([-0.05, 0.95, 0.1]); cyl(r, I, c + np.array([-0.25, 0, 0])*u, c + np.array([-0.05, -0.22, 0])*u, 0.07, (0.2, 0.9, 0.3), emis=0.8); cyl(r, I, c + np.array([-0.05, -0.22, 0])*u, c + np.array([0.35, 0.3, 0])*u, 0.07, (0.2, 0.9, 0.3), emis=0.8)
    redx(r, I, b + np.array([0.05, 0.95, 0.1]), v, 0.4)
    for q in range(3): [cyl(r, I, (0.46 + 0.2*q + 0.05*math.sin(k*1.3 + t*5 + q), 1.55 + 0.1*k, 0.15), (0.46 + 0.2*q + 0.05*math.sin((k + 1)*1.3 + t*5 + q), 1.65 + 0.1*k, 0.15), 0.02, (0.6, 0.85, 0.2), emis=0.7, alpha=0.8, order=2) for k in range(4)]
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'street':
        for j in range(170): a = RNG[3000 + j]; u = (t*(1.6 + a[4]) + a[0]) % 1; th = a[1]*6.283; out.append([1.0 + 1.5*u*math.cos(th), 1.55 + 1.5*u*math.sin(th) + 0.8*u - 1.8*u*u, 0.95 + 0.8*(a[2] - .3)*u, 0.05*(1 - u) + .003, 0.6, 0.85, 1.0] if j % 4 else [1.0 + 1.3*u*math.cos(th), 1.6 + 1.4*u*math.sin(th) - u*u, 1.0, 0.05*(1 - u) + .003, 1.0, 0.8, 0.3])
        for j in range(60): a = RNG[3200 + j]; u = (t*2 + a[0]) % 1; x = -0.65 if j % 2 else 0.62; out.append([x + (a[1] - .5)*0.9*u, 0.65 + 0.9*u*a[2] - 0.9*u*u + 0.2*u, 0.3 + (a[3] - .5)*0.6, 0.03*(1 - u) + .002, 0.75, 0.92, 1.0])
    if s_ in ('tavern', 'school', 'monks', 'empty', 'lunch', 'barrel'): dust(out, t, 3300, 45)
    if s_ in ('tavern', 'lunch') :
        for j in range(60): a = RNG[3400 + j]; u = (t*1.1 + a[0]) % 1; out.append([(a[1] - .5)*3.2, 1.6 + 1.6*u - 1.2*u*u + a[2]*0.5, 0.4 + 0.4*a[3], 0.035*(1 - u) + .002, 1.0, 0.95, 0.8])
    if s_ == 'mud':
        for j in range(24): a = RNG[3500 + j]; out.append([0.35 + 0.8*math.sin(t*(3 + a[0]*3) + j), 1.6 + 0.5*math.sin(t*(4 + a[1]*3) + j*2), 0.7 + 0.4*math.cos(t*3 + j), 0.022, 0.05, 0.05, 0.05])
    burst(out, t, T_BALL, (0, 2.0, 0.6), 3600, col=(1.0, 0.9, 0.6)); [burst(out, t, wt(3, w), (0, 1.4, 0.7), 3800, 60, (1.0, 0.7, 0.2), 0.5) for w in ('three', 'things', 'kill')] if s_ == 'barrel' else None
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(pipe=np.array([0.5, 0.45, 0.78]), book=np.array([-0.5, 1.1, 0.25]), fly=np.array([0.75, 1.3, 0.5]), spout=np.array([0.0, 1.65, -0.2]))
IMPACTS = [(0.05, 1.0), (wt(1, 'water'), 1.0), (wt(1, 'street'), 0.8), (wt(2, 'dirty'), 0.9), (wt(2, 'so'), 0.9), (wt(3, 'three'), 1.0), (wt(3, 'things'), 1.0), (wt(3, 'kill'), 1.0), (wt(4, 0), 0.9), (wt(4, 'london'), 0.6), (wt(4, 'pipes'), 0.9), (wt(4, 'clean'), 0.8), (wt(5, 0), 0.9), (wt(5, 'thousand'), 0.8), (wt(6, 'ale'), 0.9), (wt(6, 'water'), 0.9), (wt(7, 0), 0.9), (wt(8, 0), 1.0), (T_PAY, 0.9), (wt(10, 0), 1.0), (T_BALL, 1.0), (wt(11, 'beer'), 0.9), (wt(11, 'lunch'), 1.0), (wt(12, 'good'), 0.8), (wt(12, 'bad'), 0.8)]
GLITCH = [wt(1, 'water'), wt(3, 'kill'), T_PAY, T_BALL, wt(11, 'lunch')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
