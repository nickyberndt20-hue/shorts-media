"""Diamonds aren't rare (history chain, brand TLTY 2i). Sets: vault, couple, mine, market, shop, carpet, board, brides, scale."""
import kit
from kit import *
HERO0 = ((0.0, 1.5, 3.6), (0.0, 1.45, 0.0), 50)
HERO = ((0.35, 1.6, 4.5), (0.0, 1.45, 0.0), 52)
SPEC = [
 (0, None, 'vault', HERO0, HERO),
 (1, None, 'vault', ((-1.3, 1.5, 3.6), (0.1, 1.5, 0.0), 50), ((-1.1, 1.5, 3.2), (0.1, 1.5, 0.0), 48)),
 (1, 'one', 'door', ((1.6, 2.2, 6.6), (0.0, 1.7, 0.0), 52), ((1.2, 2.0, 5.8), (0.0, 1.6, 0.0), 50)),
 (2, None, 'couple', ((0.3, 1.5, 3.9), (0.0, 1.2, 0.0), 50), ((0.2, 1.4, 3.3), (0.0, 1.2, 0.0), 48)),
 (3, None, 'mine', ((2.2, 3.4, 6.6), (0.0, 1.0, 0.0), 54), ((1.8, 2.9, 5.6), (0.0, 1.0, 0.0), 52)),
 (3, 'miners', 'mine', ((-0.8, 1.6, 3.9), (0.0, 1.1, 0.2), 50), ((-0.6, 1.5, 3.4), (0.0, 1.2, 0.2), 48)),
 (3, 'loads', 'mine', ((0.9, 1.3, 4.0), (0.0, 1.5, 0.0), 54), ((0.8, 1.2, 3.6), (0.0, 1.6, 0.0), 54)),
 (4, None, 'market', ((0.6, 1.7, 4.5), (0.0, 1.35, 0.0), 52), ((0.5, 1.6, 4.0), (0.0, 1.35, 0.0), 50)),
 (4, 'common', 'market', ((-0.8, 1.9, 3.3), (0.3, 1.75, 0.0), 48), ((-0.7, 1.9, 2.9), (0.35, 1.7, 0.0), 46)),
 (5, None, 'door', ((-1.5, 2.0, 6.4), (0.0, 1.6, 0.0), 52), ((-1.2, 1.9, 5.8), (0.0, 1.6, 0.0), 50)),
 (5, 'locked', 'door', ((0.4, 1.8, 4.6), (0.0, 1.6, 0.0), 50), ((0.3, 1.75, 4.0), (0.0, 1.6, 0.0), 48)),
 (6, None, 'door', ((1.4, 2.2, 5.6), (0.0, 1.6, 0.0), 50), ((1.2, 2.1, 5.2), (0.0, 1.6, 0.0), 50)),
 (6, 'not', 'shop', ((0.0, 1.7, 4.6), (0.0, 1.35, 0.0), 54), ((0.0, 1.6, 4.0), (0.0, 1.35, 0.0), 52)),
 (7, None, 'shop', ((-1.2, 1.7, 3.9), (0.0, 1.35, 0.0), 52), ((-1.0, 1.7, 3.5), (0.0, 1.35, 0.0), 50)),
 (7, 'couples', 'shop', ((0.8, 1.6, 3.5), (0.1, 1.45, 0.0), 50), ((0.7, 1.6, 3.2), (0.1, 1.45, 0.0), 48)),
 (7, 'cheaper', 'shop', ((0.55, 1.55, 2.6), (0.38, 1.38, 0.5), 44), ((0.5, 1.5, 2.3), (0.4, 1.38, 0.5), 42)),
 (8, None, 'carpet', ((0.9, 1.4, 5.0), (0.0, 1.45, 0.0), 52), ((0.7, 1.4, 4.4), (0.0, 1.45, 0.0), 50)),
 (8, 'movie', 'carpet', ((-0.4, 1.5, 3.1), (0.0, 1.5, 0.0), 48), ((-0.3, 1.5, 2.6), (0.0, 1.5, 0.0), 46)),
 (9, None, 'board', ((0.8, 1.2, 5.4), (0.0, 2.0, 0.0), 54), ((0.7, 1.2, 4.9), (0.0, 2.0, 0.0), 52)),
 (9, 'ad', 'board', ((-0.5, 1.5, 4.4), (0.0, 2.1, 0.0), 50), ((-0.4, 1.5, 4.0), (0.0, 2.1, 0.0), 48)),
 (10, None, 'couple', ((-1.0, 1.6, 3.6), (0.0, 1.3, 0.0), 50), ((-0.9, 1.5, 3.2), (0.0, 1.3, 0.0), 48)),
 (11, None, 'couple', ((0.1, 1.3, 2.4), (0.05, 1.35, 0.1), 44), ((0.1, 1.3, 2.0), (0.05, 1.35, 0.1), 40)),
 (12, None, 'brides', ((0.0, 2.1, 7.0), (0.0, 1.5, 0.0), 52), ((0.0, 2.0, 6.5), (0.0, 1.5, 0.0), 52)),
 (12, 'became', 'brides', ((1.0, 2.4, 6.6), (0.0, 1.6, 0.0), 54), ((0.6, 2.2, 6.0), (0.0, 1.6, 0.0), 54)),
 (13, None, 'scale', ((0.5, 1.7, 4.8), (0.0, 1.45, 0.0), 52), ((0.4, 1.6, 4.3), (0.0, 1.45, 0.0), 50)),
 (13, 'also', 'board', ((0.4, 1.4, 4.6), (0.0, 2.1, 0.0), 50), ((0.3, 1.4, 4.1), (0.0, 2.1, 0.0), 48)),
 (14, None, 'vault', ((0.0, 1.8, 4.9), (0.0, 1.3, 0.0), 54), ((0.0, 1.7, 4.5), (0.0, 1.3, 0.0), 52)),
 (14, 'chad', 'vault', ((1.5, 1.8, 4.3), (0.0, 1.3, 0.0), 54), ((1.4, 1.7, 4.0), (0.0, 1.3, 0.0), 52)),
 (14, 'soyjak', 'vault', ((-1.5, 1.8, 4.3), (0.0, 1.3, 0.0), 54), ((-1.4, 1.7, 4.0), (0.0, 1.3, 0.0), 52)),
 (15, None, 'vault', ((-0.3, 1.7, 4.8), (0.0, 1.45, 0.0), 52), ((-0.1, 1.65, 4.6), (0.0, 1.45, 0.0), 52)),
 (15, 'hoped', 'vault', HERO, HERO0),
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
def BG_FOR(t): return BGS[SETOF[shot_of(t)[1]]]
def SHADOW_FOR(n, t): return ((0, 1.2, 0), SH.get(SETOF[n], 7.0))
def redx(r, I, p, u, s=1.0):
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
T_BALL = wt(12, 'nope'); T_LOCK = wt(5, 'locked'); T_8 = wt(12, 'eight')
BGS = dict(vault=(0.1, 0.12, 0.2), door=(0.14, 0.16, 0.22), couple=(0.3, 0.2, 0.3), mine=(0.8, 0.6, 0.42), market=(0.5, 0.68, 0.85), shop=(0.25, 0.16, 0.16), carpet=(0.06, 0.05, 0.12), board=(0.45, 0.65, 0.85), brides=(0.55, 0.5, 0.65), scale=(0.2, 0.16, 0.3))
SH = dict(brides=9.0, mine=9.0)
FOG = (18.0, 70.0)
ICE = (0.72, 0.93, 1.0)
def build(r):
    kit.build(r); V = []; n = 8; a = np.linspace(0, 2*math.pi, n+1)
    def tri(*p):
        p = np.array(p, float); c = p.mean(0); nn = np.cross(p[1]-p[0], p[2]-p[0]); nn /= np.linalg.norm(nn) + 1e-9
        if np.dot(nn, c) < 0: nn = -nn; p = p[[0, 2, 1]]
        for q in p: V.append([*q, *nn])
    for i in range(n):
        P = lambda k, R_, y: (R_*math.cos(a[k]), y, R_*math.sin(a[k]))
        tri((0, -1.0, 0), P(i, 1, 0), P(i+1, 1, 0)); tri(P(i, 1, 0), P(i, .6, .36), P(i+1, 1, 0)); tri(P(i+1, 1, 0), P(i, .6, .36), P(i+1, .6, .36)); tri((0, .36, 0), P(i, .6, .36), P(i+1, .6, .36))
    r.mesh('gem', np.array(V, 'f4'))
def gem(r, I, p, s, ay=0.0, tilt=0.0, col=ICE, em=0.22): I.append(it(r, 'gem', M(T(*p), RZ(tilt), RY(ay), S(s)), col, spec=2.2, shin=40.0, emis=em))
def heap(r, I, c, R_, H_, n, t, seed=0, s=0.17):
    for j in range(n):
        a = RNG[seed + j]; th = a[0]*6.283; q = math.sqrt(a[1]); h = H_*(1 - q)
        gem(r, I, (c[0] + R_*q*math.cos(th), c[1] + h*(0.75 + 0.3*a[2]) + 0.08, c[2] + R_*0.7*q*math.sin(th)), s*(0.7 + 0.7*a[3]), a[4]*6, (a[5] - .5)*2, mix(ICE, (0.55, 0.75, 1.0), a[2]), 0.2 + 0.25*(math.sin(t*5 + j) > 0.85))
def rain(r, I, t, n, w, top, z0=-0.8, seed=900):
    for j in range(n):
        a = RNG[seed + j]; u = (t*(0.5 + 0.3*a[0]) + a[1]) % 1
        gem(r, I, ((a[2] - .5)*w, top*(1 - u*u), z0 + 1.6*(a[3] - .5)), 0.09 + 0.09*a[4], t*4 + j, t*3 + j)
def ring(r, I, m, s=1.0, g_=1.0):
    Q = M(m, S(s)); I.append(it(r, 'ring', M(Q, S(0.3, 0.3, 1.4)), GOLD, spec=1.6)); I.append(it(r, 'gem', M(Q, T(0, 0.3 + 0.17*g_, 0), S(0.17*g_)), ICE, spec=2.2, shin=40.0, emis=0.3))
def boss(r, I, Pm, t, **kw): person(r, I, Pm, t, coat=(0.16, 0.16, 0.22), hat='bowler', hatcol=(0.1, 0.1, 0.12), beard=(0.4, 0.22, 0.1), wide=1.25, **kw)
def vault(r, I, t, s):
    room(r, I, (0.22, 0.26, 0.36), (0.3, 0.3, 0.34), z=-3.2)
    for q in range(7): cyl(r, I, (-3 + q, 0, -3.0), (-3 + q, 6, -3.0), 0.09, (0.45, 0.48, 0.55), spec=1.2)
    heap(r, I, (0, 0, -1.1), 2.7, 1.5, 120, t); rain(r, I, t, 26, 5, 5.5, -1.2)
    boss(r, I, M(T(0.95, 0.35 + 0.05*abs(math.sin(t*8)), -0.55), RY(-0.35)), t, jaw=0.8, cheer=True)
    box(r, I, (-0.35, 0.3, 0.3), (0.9, 0.6, 0.9), (0.5, 0.1, 0.14), spec=0.5); box(r, I, (-0.35, 0.62, 0.3), (1.0, 0.07, 1.0), GOLD, spec=1.2)
    gem(r, I, (-0.35, 1.72 + 0.06*math.sin(t*4), 0.3), 0.78, t*1.6, 0.1*math.sin(t*2), em=0.18)
def door(r, I, t, s):
    room(r, I, (0.34, 0.36, 0.42), (0.28, 0.28, 0.32), z=-3.4, mat=0)
    box(r, I, (0, 1.6, -3.2), (2.9, 3.0, 0.1), (0.05, 0.06, 0.09)); heap(r, I, (0, 0, -2.1), 1.5, 2.4, 90, t, 200)
    for sx in (-1, 1): box(r, I, (sx*2.35, 2.2, -1.1), (1.9, 4.4, 1.0), (0.4, 0.43, 0.5), spec=0.8)
    box(r, I, (0, 3.75, -1.1), (3.2, 1.3, 1.0), (0.4, 0.43, 0.5), spec=0.8)
    tc = wt(1, 'hoarded') if s == 1 else T_LOCK
    cl_ = 1.0 if s == 6 else ss(tc - 0.35, tc + 0.05, t); ang = -1.75*(1 - cl_)
    m = M(T(-1.45, 1.6, -0.55), RY(ang), T(1.45, 0, 0)); J = []
    J.append(it(r, 'cyl', M(RX(math.pi/2), T(0, -0.15, 0), S(1.55, 0.36, 1.55)), (0.62, 0.65, 0.72), spec=1.5, shin=50.0)); J.append(it(r, 'cyl', M(RX(math.pi/2), T(0, 0.18, 0), S(1.2, 0.08, 1.2)), (0.45, 0.48, 0.55), spec=1.4))
    w = t*7*(cl_ > 0.9)
    for q in range(3): J.append(it(r, 'box', M(T(0, 0, 0.36), RZ(w + q*math.pi/3), S(1.25, 0.1, 0.1)), GOLD, spec=1.6))
    J.append(it(r, 'cyl', M(RX(math.pi/2), T(0, 0.3, 0), S(0.2, 0.16, 0.2)), GOLD, spec=1.6))
    for q in range(8): J.append(it(r, 'sph', M(T(1.36*math.cos(q*.785), 1.36*math.sin(q*.785), 0.22), S(0.09)), GOLD))
    for x in J: x['model'] = m @ x['model']
    I.extend(J)
    for q, x in enumerate((1.75, 2.35)): boss(r, I, M(T(x, 0, 0.5 - 0.5*q), RY(-0.7)), t, jaw=0.6*(q == 0), cheer=cl_ > 0.95 and s != 6, hands=None, arms=0.4)
    if s == 6:
        for q in range(8): sph(r, I, (-1.2 + 0.33*q, 0.15, 0.35), 0.03, GOLD)
def couple(r, I, t, s):
    room(r, I, (0.55, 0.36, 0.45), (0.45, 0.28, 0.2))
    box(r, I, (-1.5, 2.6, -2.95), (1.1, 1.3, 0.06), GOLD); box(r, I, (-1.5, 2.6, -2.9), (0.95, 1.15, 0.06), (0.35, 0.5, 0.45)); box(r, I, (1.7, 0.5, -2.3), (1.4, 1.0, 0.8), DKWOOD); cyl(r, I, (1.7, 1.0, -2.3), (1.7, 1.7, -2.3), 0.05, GOLD); I.append(it(r, 'cone', M(T(1.7, 2.2, -2.3), S(0.45, -0.6, 0.45)), CREAM, emis=0.6))
    Pa = M(T(-0.5, -0.32, 0.15), RY(1.15)); rp = np.array([0.02, 1.18 + 0.04*math.sin(t*9), 0.35])
    person(r, I, Pa, t, coat=(0.3, 0.36, 0.5), hair=(0.85, 0.85, 0.86), beard=(0.9, 0.9, 0.9), hands=[None, rp - np.array([0.12, 0.12, 0])], jaw=0.3)
    person(r, I, M(T(0.58, 0, -0.1), RY(-0.9)), t, coat=(0.85, 0.35, 0.45), hair=(0.4, 0.2, 0.1), skirt=True, cheer=s != 11, jaw=1.0)
    ring(r, I, M(T(*rp), RY(t*2)), 0.75 if s != 11 else 0.95, 1.25)
    for q in range(6):
        u = (t*0.5 + q/6) % 1; x = -1.1 + 0.45*q; y = 0.8 + 2.4*u; sz = 0.12*math.sin(math.pi*u) + .005
        for sx in (-1, 1): sph(r, I, (x + sx*sz*0.5, y, -0.8), sz*0.75, (1, 0.25, 0.4), emis=0.5)
        I.append(it(r, 'box', M(T(x, y - sz*0.35, -0.8), RZ(0.785), S(sz*1.35, sz*1.35, sz)), (1, 0.25, 0.4), emis=0.5))
def mine(r, I, t, s):
    for q in range(5):
        R_ = 2.6 + 1.3*q; h = 0.55*q
        for j in range(16):
            a = j*math.pi/8 + 0.1*q
            if math.sin(a) > 0.55: continue
            box(r, I, (R_*math.cos(a), h/2 - 0.05, R_*math.sin(a)*0.9 - 0.4), (1.5 + 0.35*q, h + 0.3 + 0.2*RNG[j + 20*q][0], 1.0), mix((0.78, 0.5, 0.28), (0.6, 0.36, 0.2), RNG[j + 20*q][1]), rot=RY(math.pi/2 - a))
    box(r, I, (0, -0.1, 0), (30, 0.2, 30), (0.7, 0.46, 0.27)); heap(r, I, (0.0, 0, 0.1), 1.35, 0.85, 60, t, 300)
    for q, (x, z, a) in enumerate([(-1.15, 0.2, 1.1), (1.2, 0.1, -1.1), (-0.1, -1.4, 0.0), (2.2, -1.2, -0.6), (-2.2, -1.0, 0.7)]):
        sw = abs(math.sin(t*6 + q*1.3)); Pm = M(T(x, 0, z), RY(a)); hd = wp(Pm, (0.15, 1.15 + 0.8*sw, 0.5 - 0.2*sw))
        person(r, I, Pm, t, coat=[(0.8, 0.75, 0.6), (0.4, 0.45, 0.55), (0.6, 0.35, 0.25)][q % 3], legs=(0.3, 0.24, 0.2), hat='bowler', hatcol=(0.45, 0.3, 0.16), hands=[hd - np.array([0.05, 0.12, 0]), hd], jaw=0.7, lean=0.15*(1 - sw))
        tip = wp(Pm, (0.15, 1.0 + 1.5*sw, 1.15 - 0.6*sw)); cyl(r, I, hd, tip, 0.03, WOOD); d = wp(Pm, (0.15, 0.7 + 1.5*sw, 1.2 - 0.5*sw)); cyl(r, I, tip + (tip - d)*0.6, d, 0.045, GREY, spec=1.2)
    if s == 3 and t > wt(3, 'loads') - 0.1:
        u = t - wt(3, 'loads') + 0.1
        for j in range(60):
            a = RNG[500 + j]; th = a[0]*6.283; v = 0.6 + 1.6*a[1]; y = 0.8 + (3 + 4.5*a[2])*u - 4.9*u*u
            if y > 0: gem(r, I, (v*u*math.cos(th), y, 0.1 + v*u*math.sin(th)), 0.1 + 0.16*a[3], t*6 + j, t*5 + j)
def market(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.62, 0.55, 0.45), mat=1)
    for q in range(5): box(r, I, (-5 + 2.6*q, 2, -5), (2.3, 4 + (q % 2), 2), [(0.75, 0.5, 0.4), (0.8, 0.72, 0.55), (0.55, 0.6, 0.65)][q % 3])
    box(r, I, (0, 0.45, 0.1), (2.6, 0.9, 1.0), WOOD); heap(r, I, (-0.15, 0.9, 0.1), 1.1, 0.75, 70, t, 600, 0.15)
    for sx in (-1, 1): cyl(r, I, (sx*1.35, 0, -0.5), (sx*1.35, 2.9, -0.5), 0.05, DKWOOD)
    for q in range(8): box(r, I, (-1.31 + 0.375*q, 2.95, -0.1), (0.375, 0.08, 1.5), RED if q % 2 else WHITE, rot=RX(0.25))
    person(r, I, M(T(-0.5, 0, -0.8)), t, coat=(0.35, 0.5, 0.35), hair=None, hat='bowler', jaw=0.9, cheer=True)
    u = ss(wt(4, 'common') - 0.1, wt(4, 'common') + 0.35, t); sw = 0.35*math.sin(t*9)*(1 - 0.6*u)   # price tag + falling arrow
    m = M(T(0.35, 2.75 - 0.45*u, 0.75), RZ(sw)); I.append(it(r, 'box', M(m, T(0, -0.3, 0), S(0.95, 0.6, 0.05)), (1, 0.85, 0.25), emis=0.25)); cyl(r, I, wp(m, (0, 0, 0)), (0.35, 2.95, 0.5), 0.015, BLACK)
    for dx, w, h in ((-0.26, 0.1, 0.3),): I.append(it(r, 'box', M(m, T(dx, -0.3, 0.04), S(w, h, 0.03)), BLACK))
    for a in np.linspace(0.7, 5.6, 7): I.append(it(r, 'box', M(m, T(0.12 + 0.14*math.cos(a), -0.3 + 0.14*math.sin(a), 0.04), RZ(a), S(0.06, 0.1, 0.03)), BLACK))
    I.append(it(r, 'box', M(m, T(0.14, -0.3, 0.04), S(0.045, 0.44, 0.03)), BLACK))
def shop(r, I, t, s):
    room(r, I, (0.5, 0.3, 0.3), (0.35, 0.22, 0.16))
    for row in range(3):
        box(r, I, (0, 1.6 + 0.75*row, -2.7), (6, 0.06, 0.5), DKWOOD)
        for q in range(9): gem(r, I, (-2.6 + 0.65*q, 1.84 + 0.75*row, -2.65), 0.19, t + q)
    box(r, I, (0, 0.5, 0.35), (3.0, 1.0, 0.8), DKWOOD); box(r, I, (0, 1.03, 0.35), (3.1, 0.06, 0.9), (0.6, 0.85, 0.95), spec=1.8)
    J0 = M(T(0.0, 0, -0.5)); person(r, I, J0, t, coat=(0.14, 0.14, 0.18), hair=(0.5, 0.5, 0.52), jaw=0.8, hands=[wp(J0, (-0.5, 1.15, 0.7)), wp(J0, (0.45, 1.3, 0.75))], lean=0.05*math.sin(t*9))
    gem(r, I, (-0.75, 1.55, 0.4), 0.42, t*1.4); redx(r, I, (-0.75, 1.5, 0.95), eob(ss(wt(7, 'couples'), wt(7, 'couples') + .25, t)) if s == 7 else 0.0, 0.45)
    ring(r, I, M(T(0.45, 1.36, 0.62), RY(t*2)), 0.55, 0.3)
    for q, x in enumerate((-1.45, 1.4)): person(r, I, M(T(x, 0, 0.5), RY(1.0 if q == 0 else -1.0)), t, coat=[(0.3, 0.4, 0.55), (0.7, 0.4, 0.5)][q], skirt=q == 1, hat='bowler' if q == 0 else None, arms=0.5, jaw=0.3)
def carpet(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 12), (0.2, 0.18, 0.25)); box(r, I, (0, 0.01, 1), (1.9, 0.05, 9), (0.75, 0.05, 0.1)); box(r, I, (0, 3.5, -3), (14, 7, 0.2), (0.14, 0.08, 0.22))
    for q in range(11): sph(r, I, (-2.5 + 0.5*q, 3.6, -2.8), 0.1, (1, 0.85, 0.4), emis=1.0 if (int(t*8) + q) % 2 else 0.3)
    for sx in (-1, 1): I.append(it(r, 'cone', M(T(sx*2.4, 0.2, -2.6), RZ(-sx*0.25 + 0.15*math.sin(t*2 + sx)), S(0.8, 6.0, 0.8)), (1, 0.95, 0.7), alpha=0.18, emis=1.0, order=2))
    P0 = M(T(0, 0.04, 0.1), RY(0.25*math.sin(t*3))); person(r, I, P0, t, coat=(0.9, 0.8, 0.35), hair=(0.95, 0.8, 0.35), skirt=True, jaw=0.4, hands=[wp(P0, (-0.4, 1.95, 0.15)), wp(P0, (0.42, 0.95, 0.2))])
    for q in range(5): gem(r, I, wp(P0, (-0.15 + 0.075*q, 1.4 - 0.05*(2 - abs(q - 2)), 0.2)), 0.05 + 0.03*(q == 2), t)
    gem(r, I, wp(P0, (0, 1.14, 0.3)), 0.2, t*2, em=0.35)
    for sx in (-1, 1): gem(r, I, wp(P0, (sx*0.19, 1.53, 0.05)), 0.06, t*3); gem(r, I, wp(P0, (-0.4, 2.12, 0.15)), 0.13, t*2)
    boss(r, I, M(T(0.95, 0, -0.5), RY(-0.4)), t, jaw=0.9, cheer=True)
    for q, (x, z) in enumerate([(-1.5, 0.5), (1.65, 0.7), (-1.35, -0.8)]):
        Pm = M(T(x, 0, z), RY(-math.copysign(1.25, x))); hd = wp(Pm, (0.1, 1.6, 0.4)); person(r, I, Pm, t, coat=(0.3, 0.3, 0.35), hat='cap', hatcol=GREY, hands=[hd, hd]); box(r, I, hd, (0.2, 0.2, 0.2), BLACK)
        if (int(t*9) + q*2) % 5 == 0: sph(r, I, hd + np.array([0, 0.2, 0]), 0.2, (1, 1, 1), emis=1.0)
def board(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.42, 0.42, 0.46)); sph(r, I, (4, 8, -14), 1.3, (1, 0.9, 0.5), emis=1.0, noshadow=True)
    for q in range(6): box(r, I, (-7 + 2.8*q, 2.5, -7), (2.3, 5 + 2*(q % 3), 2), [(0.5, 0.45, 0.5), (0.6, 0.5, 0.42)][q % 2], mat=6)
    for x in (-1.2, 1.2): cyl(r, I, (x, 0, -0.1), (x, 3.6, -0.1), 0.08, GREY)
    box(r, I, (0, 2.45, 0), (3.3, 2.6, 0.12), GOLD, spec=1.2); box(r, I, (0, 2.45, 0.07), (3.1, 2.4, 0.05), (0.18, 0.1, 0.3))
    p = 1 + 0.08*math.sin(t*9); m = M(T(0, 2.5, 0.16), S(p)); c = (0.95, 0.15, 0.3)
    for sx in (-1, 1): I.append(it(r, 'cyl', M(m, T(sx*0.36, 0.2, 0), RX(math.pi/2), S(0.5, 0.08, 0.5)), c, emis=0.25))
    I.append(it(r, 'box', M(m, T(0, -0.12, 0.04), RZ(0.785), S(0.96, 0.96, 0.08)), c, emis=0.25)); gem(r, I, (0, 2.6, 0.5), 0.42*p, t*2)
    for q in range(12): sph(r, I, (-1.6 + 0.29*q, 3.78, 0.05), 0.07, (1, 0.9, 0.5), emis=1.0 if (int(t*7) + q) % 2 else 0.3)
    for q, x in enumerate((-0.95, 0.95)): person(r, I, M(T(x, 0, 1.2), RY(math.pi + 0.4*(1 if q == 0 else -1))), t, coat=[(0.3, 0.45, 0.6), (0.75, 0.35, 0.45)][q], skirt=q == 1, cheer=True, seed=q)
def brides(r, I, t, s):
    room(r, I, (0.62, 0.55, 0.72), (0.75, 0.68, 0.6), w=20, z=-3.5)
    for q in range(5): box(r, I, (-4 + 2*q, 2.8, -3.35), (0.8, 2.6, 0.08), [(0.9, 0.5, 0.6), (0.5, 0.75, 0.9), (0.95, 0.8, 0.4)][q % 3], emis=0.35)
    for q in range(10):
        c, w = q % 5, q//5; x = -1.5 + 0.75*c; z = 0.6 - 1.2*w; y = 0.75*w
        if w: box(r, I, (x, y/2, z), (0.76, y, 1.0), (0.7, 0.62, 0.55))
        tn = (0.0 if q == 2 else (T_8 - 0.25 + 0.05*q if q not in (9, 5) else 1e9)); on = t >= tn; u = eob((t - tn)/0.25) if on else 0
        Pm = M(T(x, y + (0.08*abs(math.sin(t*9 + q)) if on else 0), z)); hd = wp(Pm, (0.2, 1.95, 0.25)) if on else None
        person(r, I, Pm, t, coat=WHITE, hair=[(0.4, 0.2, 0.1), (0.9, 0.75, 0.35), (0.15, 0.1, 0.1)][q % 3], skirt=True, hands=[None, hd], jaw=0.8 if on else 0.0, seed=q)
        I.append(it(r, 'cone', M(Pm, T(0, 1.9, -0.12), S(0.26, -0.95, 0.15)), (0.97, 0.97, 1.0), alpha=0.7, order=1))
        if on: gem(r, I, hd + np.array([0, 0.24, 0.02]), 0.2*u, t*3 + q, em=0.35)
def scale(r, I, t, s):
    room(r, I, (0.36, 0.28, 0.5), (0.3, 0.22, 0.3)); a = 0.18*math.sin(t*4); cyl(r, I, (0, 0, 0), (0, 2.5, 0), 0.08, GOLD, spec=1.4); I.append(it(r, 'cyl', M(S(0.7, 0.12, 0.7)), GOLD, spec=1.2))
    e = [np.array([sx*0.82*math.cos(a), 2.45 + sx*0.82*math.sin(a), 0]) for sx in (-1, 1)]; cyl(r, I, e[0], e[1], 0.05, GOLD, spec=1.4)
    for q, p in enumerate(e):
        b = p - np.array([0, 1.2, 0])
        for dx in (-0.38, 0.38): cyl(r, I, p, b + np.array([dx, 0, 0]), 0.015, GOLD)
        I.append(it(r, 'cyl', M(T(*b), S(0.46, 0.08, 0.46)), GOLD, spec=1.4))
        if q == 0:
            for k in range(9): box(r, I, b + np.array([0.02*math.sin(k*3), 0.13 + 0.085*k, 0]), (0.62, 0.07, 0.34), (0.25, 0.6, 0.3) if k % 2 else (0.35, 0.72, 0.4), rot=RY(0.1*math.sin(k*2)))
        else: ring(r, I, M(T(*(b + np.array([0, 0.45, 0]))), RY(0.4*math.sin(t*2))), 1.1, 0.8)
    boss(r, I, M(T(0.0, 0, -1.3)), t, jaw=0.7, arms=0.7)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ in ('vault', 'door', 'couple', 'shop', 'carpet', 'brides', 'board'):     # sparkles
        for j in range(70):
            a = RNG[1500 + j]; u = (t*(0.8 + a[0]) + a[1]) % 1; out.append([(a[2] - .5)*5, 0.3 + 3.2*a[3], -1.2 + 2.2*a[4], 0.018*math.sin(math.pi*u), 1, 1, 1])
    if st_ == 'mine':
        for j in range(70):
            a = RNG[1600 + j]; u = (t*0.7 + a[0]) % 1; out.append([(a[1] - .5)*5, 0.1 + 1.4*u, (a[2] - .5)*3, 0.07*math.sin(math.pi*u) + .004, 0.86, 0.66, 0.45])
    for tc in (wt(1, 'hoarded'), T_LOCK):
        if st_ == 'door' and 0 < t - tc < 0.8:
            u = t - tc
            for j in range(90): a = RNG[1700 + j]; th = a[0]*6.283; out.append([(1.6 + 2*u*a[1])*math.cos(th), 1.6 + (1.6 + 2*u*a[1])*math.sin(th), -0.2 + u*a[2], 0.06*(1 - u/0.8), 0.8, 0.8, 0.85])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(ring=np.array([0.45, 1.5, 0.65]), gem=np.array([-0.35, 1.8, 0.5]))
IMPACTS = [(0.05, 1.0), (wt(1, 0), 0.8), (wt(1, 'hoarded'), 1.0), (wt(2, 'grandpa'), 0.8), (wt(3, 'miners'), 0.7), (wt(3, 'loads'), 1.0), (wt(4, 'huge'), 0.8), (wt(4, 'cheap'), 0.8), (T_LOCK, 1.0), (wt(6, 'not'), 1.0),
  (wt(7, 'cheaper'), 0.7), (wt(8, 'diamonds'), 0.8), (wt(8, 'movie'), 0.8), (wt(9, 'ad'), 0.9), (wt(10, 'falls'), 0.6), (wt(11, 0), 1.0), (wt(12, 'nope'), 1.0), (T_8, 1.0), (wt(13, 'also'), 0.9)]
GLITCH = [wt(1, 'one'), wt(6, 'not'), wt(12, 'nope'), wt(13, 'also')]
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
