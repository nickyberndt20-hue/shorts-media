"""The 1938 alien radio panic myth (what-if, brand TLTY 2i). Sets: invasion, sofa, newsroom, scream, studio, press, street, phones, houses, puppet, scared, money, monster."""
import kit
from kit import *
HERO0 = ((0.0, 1.0, 5.0), (0.0, 2.5, 0.0), 58)
HERO = ((0.5, 1.1, 5.8), (0.0, 2.5, 0.0), 58)
SPEC = [
 (0, None, 'invasion', HERO0, HERO),
 (1, None, 'invasion', ((-1.3, 0.8, 4.6), (0.0, 2.3, -0.5), 60), ((-1.0, 0.8, 4.0), (0.0, 2.2, -0.5), 60)),
 (1, 'live', 'invasion', ((1.4, 1.4, 3.6), (0.0, 2.4, -0.6), 56), ((1.2, 1.4, 3.2), (0.0, 2.45, -0.6), 54)),
 (1, 'almost', 'sofa', ((0.6, 1.6, 4.5), (0.0, 1.25, 0.0), 52), ((0.4, 1.5, 3.8), (0.0, 1.25, 0.0), 50)),
 (2, None, 'newsroom', ((0.8, 1.6, 4.2), (0.0, 1.4, 0.0), 52), ((0.6, 1.5, 3.5), (0.0, 1.45, 0.0), 50)),
 (3, None, 'scream', ((0.5, 1.5, 4.3), (0.0, 1.5, 0.0), 54), ((0.3, 1.4, 3.7), (0.0, 1.5, 0.0), 52)),
 (3, 'mars', 'scream', ((-0.4, 1.6, 4.6), (0.0, 2.0, 0.0), 54), ((-0.2, 1.6, 4.0), (0.0, 2.1, 0.0), 54)),
 (4, None, 'studio', ((-0.9, 1.7, 4.6), (0.0, 1.4, 0.0), 54), ((-0.7, 1.7, 4.0), (0.0, 1.4, 0.0), 52)),
 (4, 'halloween', 'studio', ((0.8, 1.6, 3.6), (0.0, 1.4, 0.0), 52), ((0.6, 1.5, 3.1), (0.0, 1.45, 0.0), 50)),
 (5, None, 'press', ((0.8, 1.6, 4.4), (0.0, 1.6, 0.0), 54), ((0.6, 1.5, 3.8), (0.0, 1.65, 0.0), 52)),
 (5, 'mass', 'press', ((-0.3, 1.6, 3.2), (0.0, 1.85, 0.4), 52), ((-0.2, 1.6, 2.8), (0.0, 1.9, 0.4), 50)),
 (6, None, 'street', ((0.8, 1.7, 5.2), (0.0, 1.2, 0.0), 54), ((0.6, 1.5, 4.5), (0.0, 1.2, 0.0), 54)),
 (6, 'not', 'street', ((-0.6, 1.6, 5.0), (0.0, 1.2, 0.0), 54), ((-0.4, 1.4, 4.2), (0.0, 1.1, 0.0), 52)),
 (7, None, 'phones', ((0.9, 1.7, 4.5), (0.0, 1.4, 0.0), 54), ((0.7, 1.6, 3.9), (0.0, 1.4, 0.0), 52)),
 (7, '5,000', 'phones', ((-0.6, 1.6, 3.4), (0.0, 1.45, 0.0), 52), ((-0.5, 1.6, 2.9), (0.0, 1.5, 0.0), 50)),
 (8, None, 'houses', ((0.0, 6.2, 6.6), (0.0, 0.0, 0.1), 50), ((0.0, 5.8, 6.0), (0.0, 0.1, 0.1), 48)),
 (8, 'had', 'houses', ((0.9, 3.4, 3.9), (0.15, 0.2, 0.25), 48), ((0.8, 3.0, 3.4), (0.15, 0.2, 0.25), 46)),
 (9, None, 'puppet', ((0.7, 1.6, 4.4), (0.0, 1.5, 0.0), 52), ((0.5, 1.5, 3.8), (0.0, 1.5, 0.0), 50)),
 (9, 'on', 'puppet', ((-0.3, 1.6, 3.0), (0.2, 1.65, 0.1), 50), ((-0.2, 1.6, 2.5), (0.2, 1.7, 0.1), 48)),
 (10, None, 'scared', ((0.6, 1.4, 4.2), (0.0, 1.1, 0.0), 52), ((0.4, 1.3, 3.5), (0.0, 1.1, 0.0), 50)),
 (11, None, 'newsroom', ((-0.8, 1.7, 4.4), (0.0, 1.45, 0.0), 52), ((-0.6, 1.6, 3.8), (0.0, 1.45, 0.0), 50)),
 (12, None, 'newsroom', ((0.1, 1.8, 2.5), (0.0, 1.68, -0.3), 44), ((0.1, 1.8, 2.1), (0.0, 1.7, -0.3), 40)),
 (13, None, 'money', ((0.8, 1.8, 4.9), (0.0, 1.5, 0.0), 54), ((0.6, 1.7, 4.3), (0.0, 1.5, 0.0), 52)),
 (13, 'ad', 'money', ((-0.7, 1.7, 5.0), (0.0, 1.5, 0.0), 54), ((-0.5, 1.6, 4.5), (0.0, 1.5, 0.0), 54)),
 (14, None, 'monster', ((0.7, 1.5, 4.5), (0.0, 1.45, 0.0), 54), ((0.5, 1.4, 3.9), (0.0, 1.45, 0.0), 52)),
 (14, 'dangerous', 'monster', ((-0.3, 1.2, 3.4), (0.0, 1.5, 0.0), 56), ((-0.2, 1.2, 2.9), (0.0, 1.55, 0.0), 56)),
 (15, None, 'invasion', ((0.0, 1.0, 5.8), (0.0, 2.3, 0.0), 57), ((0.0, 1.0, 5.4), (0.0, 2.3, 0.0), 57)),
 (15, 'chad', 'invasion', ((1.5, 1.0, 5.2), (0.0, 2.3, 0.0), 57), ((1.4, 1.0, 4.9), (0.0, 2.3, 0.0), 57)),
 (15, 'soyjak', 'invasion', ((-1.5, 1.0, 5.2), (0.0, 2.3, 0.0), 57), ((-1.4, 1.0, 4.9), (0.0, 2.3, 0.0), 57)),
 (16, None, 'invasion', ((-0.2, 1.1, 5.9), (0.0, 2.5, 0.0), 58), ((0.2, 1.1, 5.8), (0.0, 2.5, 0.0), 58)),
 (16, 'hoped', 'invasion', HERO, HERO0),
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
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
T_BALL = wt(13, 'nope'); T_NOT = wt(6, 'not'); T_TWO = wt(8, '2'); T_MASK = wt(14, 'look')
BGS = dict(invasion=(0.2, 0.06, 0.14), sofa=(0.35, 0.25, 0.18), newsroom=(0.22, 0.18, 0.15), scream=(0.3, 0.08, 0.1), studio=(0.2, 0.16, 0.26), press=(0.2, 0.2, 0.24), street=(0.14, 0.16, 0.3), phones=(0.22, 0.28, 0.32), houses=(0.04, 0.05, 0.12), puppet=(0.3, 0.06, 0.1), scared=(0.1, 0.1, 0.2), money=(0.18, 0.28, 0.26), monster=(0.14, 0.05, 0.1))
SH = dict(invasion=9.0, houses=8.0, street=9.0)
FOG = (18.0, 70.0)
ALIEN = (0.45, 0.85, 0.3); HULL = (0.5, 0.36, 0.68); HULL2 = (0.3, 0.2, 0.46); TUBE = (0.45, 0.26, 0.12)
def build(r): kit.build(r)
def ufo(r, I, p, s, t, q=0, legs=True, ray=None):   # original design: squat purple saucer with a green dome, orange ring lights, three jointed legs
    p = np.array(p, float); p = p + np.array([0.08*math.sin(t*1.9 + q), 0.07*math.sin(t*3.1 + q), 0])*s; m = M(T(*p), RZ(0.1*math.sin(t*1.7 + q)), S(s))
    I.append(it(r, 'sph', M(m, S(1.0, 0.3, 1.0)), HULL, spec=1.4)); I.append(it(r, 'cyl', M(m, T(0, -0.32, 0), S(0.5, 0.2, 0.5)), HULL2, spec=1.2)); I.append(it(r, 'sph', M(m, T(0, 0.24, 0), S(0.5, 0.45, 0.5)), (0.5, 1.0, 0.6), alpha=0.35, spec=2.0, order=3, emis=0.3))
    I.append(it(r, 'sph', M(m, T(0, 0.36, 0.0), S(0.24, 0.27, 0.22)), ALIEN, emis=0.25)); [I.append(it(r, 'sph', M(m, T(sx*0.1, 0.38, 0.19), RZ(sx*0.5), S(0.07, 0.11, 0.05)), BLACK, spec=2.0)) for sx in (-1, 1)]
    for k in range(9): a = k*0.698 + t*1.2; I.append(it(r, 'sph', M(m, T(0.88*math.cos(a), -0.06, 0.88*math.sin(a)), S(0.09)), (1.0, 0.65, 0.15), emis=1.0 if (int(t*9) + k) % 3 else 0.3))
    if legs:
        for k in range(3):
            a = 0.5 + k*2.094; st_ = 0.12*math.sin(t*4 + k*2.1); h = wp(m, (0.45*math.cos(a), -0.3, 0.45*math.sin(a))); kn = h + np.array([math.cos(a)*0.95*s, 0.25*s + st_, math.sin(a)*0.8*s]); f = np.array([p[0] + (1.5*math.cos(a))*s, 0.0 + max(0, st_), p[2] + (1.2*math.sin(a))*s]); cyl(r, I, h, kn, 0.07*s, HULL2, spec=1.3); cyl(r, I, kn, f, 0.055*s, HULL, spec=1.3); sph(r, I, kn, 0.12*s, (1.0, 0.65, 0.15), emis=0.4); sph(r, I, f, (0.16*s, 0.07*s, 0.16*s), HULL2)
    if ray is not None:
        b = wp(m, (0.0, -0.45, 0.1)); on = 0.75 + 0.25*math.sin(t*55 + q); cyl(r, I, b, ray, 0.1*s*on, (1.0, 0.25, 0.15), emis=1.0, alpha=0.55, order=3); cyl(r, I, b, ray, 0.045*s*on, (1.0, 0.95, 0.7), emis=1.0); sph(r, I, ray, 0.3*s*on, (1, 0.6, 0.15), emis=1.0)
def radio(r, I, m, s=1.0, t=0, face=0.0, glow=1.0):     # cathedral tube radio, 1.2 high
    Q = M(m, S(s)); I.append(it(r, 'box', M(Q, T(0, 0.45, 0), S(0.95, 0.9, 0.45)), TUBE, spec=0.8)); I.append(it(r, 'cyl', M(Q, T(0, 0.88, -0.225), RX(math.pi/2), S(0.475, 0.45, 0.4)), TUBE, spec=0.8)); I.append(it(r, 'box', M(Q, T(0, 0.02, 0), S(1.05, 0.08, 0.52)), DKWOOD))
    I.append(it(r, 'cyl', M(Q, T(0, 0.72, 0.2), RX(math.pi/2), S(0.33, 0.05, 0.33)), (0.8, 0.65, 0.4))); [I.append(it(r, 'box', M(Q, T(-0.2 + 0.1*k, 0.72, 0.26), S(0.035, 0.6 - 0.12*abs(k - 2), 0.03)), DKWOOD)) for k in range(5)]
    I.append(it(r, 'box', M(Q, T(0, 0.28, 0.23), S(0.42, 0.14, 0.03)), (1.0, 0.8, 0.35), emis=0.9*glow)); I.append(it(r, 'box', M(Q, T(0.12*math.sin(t*3), 0.28, 0.25), S(0.02, 0.14, 0.02)), RED)); [I.append(it(r, 'cyl', M(Q, T(sx*0.34, 0.28, 0.22), RX(math.pi/2), S(0.07, 0.07, 0.07)), GOLD, spec=1.5)) for sx in (-1, 1)]
def waves(r, I, c, t, n=3, col=(1, 0.8, 0.3), s=1.0):
    for k in range(n): u = (t*1.6 + k/n) % 1; I.append(it(r, 'ring', M(T(c[0], c[1], c[2] + 0.6*u), S((0.3 + 0.9*u)*s, (0.3 + 0.9*u)*s, 0.6*(1 - u) + .05)), col, emis=1.0, alpha=1 - u, order=2))
def bill(r, I, m, s=1.0): Q = M(m, S(s)); I.append(it(r, 'box', M(Q, S(0.42, 0.2, 0.015)), (0.45, 0.78, 0.45), emis=0.25)); I.append(it(r, 'box', M(Q, S(0.34, 0.13, 0.022)), (0.72, 0.92, 0.68), emis=0.2)); I.append(it(r, 'cyl', M(Q, T(0, 0, -0.015), RX(math.pi/2), S(0.05, 0.03, 0.05)), (0.25, 0.55, 0.28)))
def paper(r, I, m, s=1.0):   # front page with a screaming alien picture
    Q = M(m, S(s)); I.append(it(r, 'box', M(Q, S(1.0, 1.25, 0.03)), (0.93, 0.9, 0.82), emis=0.15)); I.append(it(r, 'box', M(Q, T(0, 0.46, 0.02), S(0.88, 0.2, 0.02)), BLACK)); I.append(it(r, 'box', M(Q, T(0, 0.04, 0.02), S(0.86, 0.5, 0.015)), (0.45, 0.45, 0.48)))
    I.append(it(r, 'sph', M(Q, T(0, 0.12, 0.04), S(0.28, 0.08, 0.02)), (0.15, 0.15, 0.18))); I.append(it(r, 'sph', M(Q, T(0, 0.18, 0.035), S(0.13, 0.12, 0.02)), (0.75, 0.75, 0.78))); [I.append(it(r, 'box', M(Q, T(x, -0.06, 0.035), RZ(x*1.2), S(0.02, 0.26, 0.015)), (0.15, 0.15, 0.18))) for x in (-0.2, 0, 0.2)]
    for k in range(4):
        for sx in (-1, 1): I.append(it(r, 'box', M(Q, T(sx*0.22, -0.3 - 0.075*k, 0.02), S(0.38, 0.028, 0.015)), (0.4, 0.4, 0.4)))
def boss(r, I, Pm, t, **kw): person(r, I, Pm, t, coat=(0.2, 0.28, 0.3), legs=(0.14, 0.18, 0.2), hat='cap', hatcol=(0.2, 0.55, 0.35), beard=(0.6, 0.58, 0.55), hair=(0.6, 0.58, 0.55), wide=1.3, **kw); I.append(it(r, 'cone', M(Pm, T(0, 1.18, 0.25), S(0.06, 0.26, 0.03)), RED)); cyl(r, I, wp(Pm, (0.05, 1.54, 0.2)), wp(Pm, (0.2, 1.56, 0.42)), 0.03, (0.4, 0.22, 0.1)); sph(r, I, wp(Pm, (0.2, 1.56, 0.43)), 0.032, (1, 0.4, 0.1), emis=1.0)
def town(r, I, t, z=-4.5, dark=0.0):
    for q in range(9): h = 2.2 + 1.5*RNG[q + 40][0]; x = -5.6 + 1.4*q; box(r, I, (x, h/2, z), (1.3, h, 1.5), mix([(0.6, 0.35, 0.28), (0.55, 0.48, 0.4), (0.42, 0.32, 0.36)][q % 3], BLACK, dark)); [box(r, I, (x - 0.3 + 0.6*(k % 2), 0.7 + 0.65*(k//2), z + 0.76), (0.28, 0.36, 0.04), (1, 0.8, 0.4), emis=0.9 if RNG[q*6 + k][1] > 0.4 else 0.05) for k in range(6)]
def invasion(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.26, 0.2, 0.24)); town(r, I, t, -5.0, 0.35); sph(r, I, (3.4, 8.2, -14), 1.5, (0.95, 0.4, 0.25), emis=0.9, noshadow=True)
    sw = math.sin(t*2.4); ufo(r, I, (0.0, 3.05, -0.7), 1.0, t, 0, ray=(0.7*sw - 0.1, 0.05, 1.3 + 0.2*math.cos(t*2))); ufo(r, I, (-3.0, 4.4, -5.6), 1.0, t, 2, ray=(-2.6 + 0.4*sw, 1.8, -4.4)); ufo(r, I, (3.0, 4.8, -6.4), 1.0, t, 4)
    for sx in (-1, 1): box(r, I, (sx*2.5, 0.9, -1.6), (1.4, 1.8, 1.4), [(0.62, 0.3, 0.25), (0.5, 0.42, 0.35)][sx > 0]); I.append(it(r, 'cone', M(T(sx*2.5, 2.5, -1.6), RY(0.785), S(1.15, -0.75, 1.15)), (0.3, 0.16, 0.14))); [box(r, I, (sx*2.5 + x, 1.0, -0.88), (0.3, 0.4, 0.04), (1, 0.8, 0.4), emis=0.9) for x in (-0.35, 0.35)]
    box(r, I, (-1.15, 0.36, 0.9), (0.62, 0.32, 1.2), (0.15, 0.3, 0.45), spec=1.2, rot=RY(0.3)); box(r, I, (-1.15, 0.64, 0.82), (0.52, 0.3, 0.6), (0.12, 0.2, 0.3), spec=1.2, rot=RY(0.3)); [sph(r, I, (-1.15 + a, 0.17, 0.9 + b), (0.07, 0.17, 0.17), BLACK) for a, b in ((-0.2, 0.5), (0.42, 0.35), (-0.42, -0.35), (0.2, -0.5))]
def sofa_set(r, I, t, col):
    room(r, I, col, mix(col, BLACK, 0.4)); box(r, I, (0, 0.02, 0.4), (3.2, 0.03, 2.2), (0.55, 0.2, 0.2)); box(r, I, (0, 0.35, -0.5), (2.3, 0.5, 0.9), (0.25, 0.42, 0.4)); box(r, I, (0, 0.85, -0.95), (2.3, 0.9, 0.25), (0.25, 0.42, 0.4)); [box(r, I, (sx*1.2, 0.55, -0.5), (0.22, 0.6, 0.9), (0.2, 0.35, 0.34)) for sx in (-1, 1)]
    cyl(r, I, (-1.75, 0, -1.2), (-1.75, 1.9, -1.2), 0.04, GOLD); I.append(it(r, 'cone', M(T(-1.75, 2.4, -1.2), S(0.45, -0.6, 0.45)), CREAM, emis=0.7))
def sofa(r, I, t, s):
    sofa_set(r, I, t, (0.62, 0.48, 0.36)); box(r, I, (0.9, 2.6, -2.95), (1.5, 1.4, 0.05), (0.2, 0.08, 0.18), emis=0.3); ufo(r, I, (0.95, 2.75, -2.8), 0.3, t); box(r, I, (0.9, 2.6, -2.72), (0.05, 1.4, 0.04), WHITE); box(r, I, (0.9, 2.6, -2.72), (1.5, 0.05, 0.04), WHITE)
    for q, x in enumerate((-0.62, 0.0, 0.62)):
        P = M(T(x, -0.12 - 0.15*(q == 1), -0.28), RZ(0.06*math.sin(t*2 + q)), S(0.8 if q == 1 else 1.0)); b = 0.5 + 0.5*math.sin(t*4 + q*2); h = wp(P, (0.2, 1.15 + 0.3*b, 0.4)); person(r, I, P, t, coat=[(0.35, 0.4, 0.55), (0.85, 0.55, 0.25), (0.7, 0.35, 0.45)][q], hair=[(0.25, 0.16, 0.1), (0.6, 0.35, 0.15), (0.5, 0.28, 0.12)][q], hands=[wp(P, (-0.25, 0.85, 0.4)), h], jaw=0.1); cyl(r, I, h, h + np.array([0, 0.16, 0]), 0.08, WHITE, spec=1.0)
    box(r, I, (1.5, 0.35, 0.5), (0.7, 0.7, 0.6), DKWOOD); radio(r, I, M(T(1.5, 0.7, 0.5), RY(-0.5)), 0.75, t); waves(r, I, (1.42, 1.25, 0.75), t, 3, s=0.5)
def scared(r, I, t, s):
    sofa_set(r, I, t, (0.24, 0.24, 0.4)); radio(r, I, M(T(1.45, 0.0, 0.5), RY(-0.5)), 0.9, t); waves(r, I, (1.35, 0.65, 0.8), t, 3, (1, 0.35, 0.2), 0.6)
    for q, x in enumerate((-0.7, 0.0, 0.7)): j = 0.025*math.sin(t*45 + q*2); P = M(T(x + j, -0.42 - 0.2*(q == 1), -1.35), S(0.8 if q == 1 else 1.0)); P = M(T(x + j, 0.05 - 0.1*(q == 1), -1.4)); person(r, I, P, t, coat=[(0.35, 0.4, 0.55), (0.85, 0.55, 0.25), (0.7, 0.35, 0.45)][q], hair=[(0.25, 0.16, 0.1), (0.6, 0.35, 0.15), (0.5, 0.28, 0.12)][q], hands=[wp(P, (-0.2, 1.35, 0.42)), wp(P, (0.2, 1.35, 0.42))], jaw=1.2)
    I.append(it(r, 'cyl', M(T(0, 1.64, -1.36), S(0.2, 0.14, 0.2)), GREY, spec=1.6)); cyl(r, I, (0.18, 1.69, -1.36), (0.55, 1.71, -1.36), 0.03, GREY)   # saucepan helmet
def newsroom(r, I, t, s):
    room(r, I, (0.42, 0.34, 0.28), (0.28, 0.2, 0.14)); [paper(r, I, M(T(-1.7 + 1.15*q, 2.75, -2.9), RZ(0.05*(q - 1))), 0.85) for q in range(4)]; I.append(it(r, 'cone', M(T(0, 4.2, -0.1), S(0.5, -0.5, 0.5)), (0.15, 0.4, 0.25), emis=0.4)); cyl(r, I, (0, 4.2, -0.1), (0, 6, -0.1), 0.02, BLACK)
    box(r, I, (0, 0.48, 0.45), (2.7, 0.96, 0.9), DKWOOD); box(r, I, (0, 1.0, 0.45), (2.8, 0.07, 1.0), WOOD); P = M(T(0, 0.12, -0.35)); k = math.sin(t*22); box(r, I, (0, 1.14, 0.45), (0.62, 0.22, 0.42), BLACK, spec=1.0); cyl(r, I, (-0.36, 1.3, 0.35), (0.36, 1.3, 0.35), 0.055, GREY); box(r, I, (0.0, 1.38, 0.33), (0.4, 0.2, 0.02), (0.8, 0.78, 0.7), rot=RX(-0.25))
    if s == 2: boss(r, I, P, t, hands=[wp(P, (-0.22, 1.2, 0.5 + 0.03*k)), wp(P, (0.22, 1.2, 0.5 - 0.03*k))], jaw=0.4 + 0.4*math.sin(t*18), lean=0.12)
    else: boss(r, I, P, t, hands=[wp(P, (-0.25, 1.15 + 0.06*k, 0.55)), wp(P, (0.25, 1.15 - 0.06*k, 0.55))] if s == 11 else [wp(P, (-0.75, 1.5, 0.3)), wp(P, (0.75, 1.5, 0.3))], jaw=0.4 if s == 11 else 0.1, lean=0.05)
    if s >= 11: I.append(it(r, 'ring', M(P, T(0, 2.12 + 0.03*math.sin(t*4), 0), RX(1.35), S(0.26, 0.26, 0.8)), GOLD, emis=1.0))
    for q in range(5): I.append(it(r, 'box', M(T(1.0, 1.06 + 0.035*q, 0.45), RY(0.15*q), S(0.5, 0.03, 0.6)), (0.93, 0.9, 0.82)))
    for q in range(7): a = RNG[q + 80]; u = (t*0.6 + a[0]) % 1; box(r, I, (-1.5 + 3*a[1], 3.6 - 3.2*u, -0.8 + a[2]), (0.3, 0.02, 0.4), WHITE, rot=M(RX(t*3 + q), RZ(t*2 + q)))
def scream(r, I, t, s):
    room(r, I, (0.4, 0.1, 0.12), (0.22, 0.1, 0.1)); [I.append(it(r, 'cone', M(T(0, 1.5, -2.85), RZ(q*math.pi/6 + t*0.8), S(0.5, 6, 0.02)), (0.65, 0.18, 0.12), emis=0.3)) for q in range(12)]; box(r, I, (0, 0.2, -0.1), (2.3, 0.4, 1.1), DKWOOD)
    j = 0.04*math.sin(t*61); k = 1 + 0.07*math.sin(t*19); m = M(T(j, 0.4, -0.1), RZ(0.07*math.sin(t*23)), S(1.65*k, 1.65/k, 1.65)); radio(r, I, m, 1.0, t); waves(r, I, (0, 1.6, 0.4), t, 4, (1, 0.7, 0.2), 1.3)
    for q in range(6): a = q*1.047 + 0.5; e = np.array([math.cos(a), math.sin(a), 0]); c = np.array([0, 1.7, 0.1]); f = 1.35 + 0.12*math.sin(t*25 + q); cyl(r, I, c + e*f, c + e*(f + 0.35), 0.05, (1, 0.9, 0.3), emis=1.0)
    if s == 3 and t > wt(3, 'mars') - 0.1: u = pop(t, wt(3, 'mars') - 0.1); ufo(r, I, (0.0, 2.6 + 0.25*u, 0.1), 0.62*max(0.01, u), t, legs=False)
def studio(r, I, t, s):
    room(r, I, (0.34, 0.28, 0.42), (0.3, 0.22, 0.2)); [box(r, I, (-2.6 + 0.65*(q % 9), 1.0 + 0.7*(q//9), -2.95), (0.5, 0.55, 0.12), mix((0.3, 0.24, 0.38), (0.42, 0.34, 0.5), (q % 2))) for q in range(27)]; on = int(t*3) % 4 != 0; box(r, I, (0, 3.5, -2.8), (1.3, 0.42, 0.14), RED, emis=0.9 if on else 0.2)
    for q, x in enumerate((-0.75, 0.0, 0.75)):
        P = M(T(x, 0, -0.35 - 0.25*(q == 1)), RY(-0.25*(q - 1))); hh = wp(P, (-0.3, 1.2, 0.45)); person(r, I, P, t, coat=[(0.3, 0.3, 0.42), (0.5, 0.2, 0.22), (0.3, 0.42, 0.34)][q], hair=[(0.2, 0.14, 0.1), (0.65, 0.4, 0.18), (0.35, 0.35, 0.36)][q], hands=[hh, wp(P, (0.45, 1.5 + 0.35*math.sin(t*9 + q*2), 0.3))], jaw=0.5 + 0.7*abs(math.sin(t*11 + q)), skirt=q == 1); box(r, I, hh + np.array([0, 0.1, 0.05]), (0.3, 0.4, 0.02), WHITE)
        cyl(r, I, (x + 0.1, 0, 0.45), (x + 0.1, 1.35, 0.45), 0.03, GREY); box(r, I, (x + 0.1, 1.46, 0.45), (0.17, 0.28, 0.1), CHROME_, spec=1.8); box(r, I, (x + 0.1, 1.46, 0.51), (0.19, 0.03, 0.03), BLACK)
    for q, x in enumerate((-1.15, 1.15)):     # pumpkins
        p = np.array([x, 0.32, 0.9]); sph(r, I, p, (0.36, 0.3, 0.34), ORANGE); cyl(r, I, p + np.array([0, 0.28, 0]), p + np.array([0.04, 0.42, 0]), 0.04, GREEN); [I.append(it(r, 'cone', M(T(*(p + np.array([sx*0.13, 0.12, 0.31]))), S(0.06, -0.1, 0.03)), (1, 0.9, 0.3), emis=1.0)) for sx in (-1, 1)]; box(r, I, p + np.array([0, -0.08, 0.33]), (0.28, 0.06, 0.03), (1, 0.9, 0.3), emis=1.0)
CHROME_ = (0.72, 0.76, 0.84)
def press(r, I, t, s):
    room(r, I, (0.32, 0.32, 0.38), (0.28, 0.26, 0.26))
    for k, (x, y) in enumerate([(-1.5, 2.6), (-0.4, 3.1), (0.8, 3.1), (1.8, 2.5)]):
        a = t*8*(1 if k % 2 else -1); I.append(it(r, 'cyl', M(T(x, y, -1.8), RX(math.pi/2), RY(a), S(0.55, 1.0, 0.55)), (0.5, 0.52, 0.58), spec=1.5)); [sph(r, I, (x + 0.35*math.cos(a + q*1.57), y + 0.35*math.sin(a + q*1.57), -0.78), 0.07, GOLD) for q in range(4)]
    for j in range(12): a = RNG[200 + j]; u = (t*0.8 + a[0]) % 1; paper(r, I, M(T(-2.4 + 4.8*a[1] + 0.3*math.sin(t*3 + j), 4.2 - 4.4*u, -1.0 + 0.6*a[2]), RY(t*3 + j), RX(0.5*math.sin(t*4 + j))), 0.42)
    P = M(T(0, 0.06*abs(math.sin(t*10)), 0.35), S(0.9)); c = wp(P, (0, 2.55, 0.2)); person(r, I, P, t, coat=(0.5, 0.42, 0.3), hat='cap', hatcol=(0.45, 0.38, 0.26), hands=[c + np.array([-0.45, -0.3, 0]), c + np.array([0.45, -0.3, 0])], jaw=1.2); paper(r, I, M(T(*(c + np.array([0, 0.1, 0.04]))), RZ(0.08*math.sin(t*8))), 1.0)
def street(r, I, t, s):
    box(r, I, (0, -0.1, 0), (40, 0.2, 40), (0.3, 0.3, 0.36)); town(r, I, t, -4.0); [box(r, I, (x, 0.01, 0.6), (0.7, 0.02, 0.12), CREAM) for x in (-3, -1.5, 0, 1.5, 3)]; sph(r, I, (-2.6, 6.5, -12), 0.9, (1, 0.95, 0.8), emis=1.0, noshadow=True)
    for sx in (-1, 1): cyl(r, I, (sx*1.7, 0, -1.6), (sx*1.7, 2.7, -1.6), 0.05, BLACK); sph(r, I, (sx*1.7, 2.8, -1.6), 0.17, (1, 0.9, 0.55), emis=1.0)
    if t < T_NOT - 0.02:
        for q in range(16): a = RNG[300 + q]; x = ((a[0]*6 + t*2.6) % 6) - 3; P = M(T(x, 0.15*abs(math.sin(t*12 + q)), -1.2 + 2.2*a[1]), RY(1.3), RX(0.2)); person(r, I, P, t, coat=[(0.3, 0.4, 0.6), (0.7, 0.35, 0.35), (0.4, 0.5, 0.35), (0.85, 0.65, 0.3)][q % 4], hair=[(0.2, 0.14, 0.1), (0.5, 0.3, 0.14), (0.8, 0.65, 0.35)][q % 3], hat='bowler' if q % 4 == 0 else None, cheer=True, jaw=1.2, seed=q)
    else:     # nobody: one man walking his dog, a tumbling newspaper
        u = t - T_NOT; P = M(T(-0.25 + 0.2*u, 0.03*abs(math.sin(t*6)), 0.1), RY(0.8)); h = wp(P, (0.35, 1.0, 0.35)); person(r, I, P, t, coat=(0.5, 0.4, 0.3), hat='bowler', hands=[None, h]); d = np.array([0.75 + 0.2*u, 0.32, 0.5]); cyl(r, I, h, d + np.array([0.15, 0.15, 0]), 0.012, RED); sph(r, I, d, (0.28, 0.15, 0.14), (0.7, 0.45, 0.2)); sph(r, I, d + np.array([0.3, 0.17, 0]), 0.13, (0.7, 0.45, 0.2)); sph(r, I, d + np.array([0.43, 0.14, 0]), 0.05, BLACK); [cyl(r, I, d + np.array([x, -0.3, z]), d + np.array([x, -0.05, z]), 0.04, (0.6, 0.38, 0.16)) for x in (-0.17, 0.17) for z in (-0.07, 0.07)]; cyl(r, I, d + np.array([-0.26, 0.05, 0]), d + np.array([-0.4, 0.22, 0.08*math.sin(t*25)]), 0.03, (0.6, 0.38, 0.16))
        paper(r, I, M(T(-1.6 + 1.2*u, 0.4 + 0.2*abs(math.sin(t*5)), 1.1), RZ(-t*5)), 0.35)
def phones(r, I, t, s):
    room(r, I, (0.36, 0.46, 0.5), (0.34, 0.28, 0.24)); box(r, I, (0, 2.2, -1.9), (3.8, 2.4, 0.3), (0.35, 0.22, 0.14)); 
    for q in range(40): x = -1.65 + 0.365*(q % 10); y = 1.5 + 0.45*(q//10); on = (int(t*7) + q*7) % 5 == 0; sph(r, I, (x, y, -1.72), 0.06, (1, 0.85, 0.3) if on else (0.4, 0.32, 0.15), emis=1.0 if on else 0.1)
    for q in range(7): x0 = -1.5 + 0.5*q; x1 = -1.5 + 0.5*((q*3 + 2) % 7); y1 = 1.6 + 0.4*(q % 4); cyl(r, I, (x0, 1.05, -1.2), (x1, y1, -1.7), 0.025, [RED, (0.2, 0.5, 0.8), GOLD][q % 3])
    box(r, I, (0, 0.5, 0.15), (3.2, 1.0, 0.7), WOOD)
    for q, x in enumerate((-0.95, 0.0, 0.95)):
        P = M(T(x, 0.1, -0.6)); e = wp(P, (0.22, 1.68, 0.08)); w = wp(P, (-0.2, 1.15, 0.6 + 0.05*math.sin(t*20 + q))); person(r, I, P, t, coat=[(0.75, 0.4, 0.45), (0.3, 0.5, 0.55), (0.85, 0.65, 0.35)][q], hair=[(0.5, 0.28, 0.12), (0.2, 0.14, 0.1), (0.85, 0.65, 0.3)][q], hands=[w, e], jaw=0.4 + 0.5*abs(math.sin(t*10 + q*2))); cyl(r, I, e + np.array([0.02, -0.14, 0.05]), e + np.array([0.02, 0.1, 0.0]), 0.05, BLACK)
        sph(r, I, (x + 0.35, 1.08 + 0.02*math.sin(t*50), 0.3), (0.16, 0.09, 0.13), BLACK, spec=1.0); I.append(it(r, 'cyl', M(T(x + 0.35, 1.13, 0.36), RX(0.8), S(0.1, 0.03, 0.1)), CREAM)); box(r, I, (x - 0.2, 1.02, 0.3), (0.35, 0.02, 0.4), WHITE)
def houses(r, I, t, s):
    box(r, I, (0, -0.1, 0), (30, 0.2, 30), (0.1, 0.2, 0.16)); lit = t > T_TWO - 0.05
    for q in range(100):
        i, j = q % 10, q//10; x = (i - 4.5)*0.46; z = (j - 4.5)*0.56; on = q in (46, 64); h = 0.26; u = pop(t, T_TWO - 0.05 + (0.15 if q == 64 else 0)) if on else 0; k = 1 + 0.5*u*(1 if on else 0)
        c = mix((0.2, 0.24, 0.36), (1.0, 0.75, 0.25), min(1, u)) if on else mix((0.2, 0.24, 0.36), (0.26, 0.28, 0.4), RNG[q][0]); box(r, I, (x, h*k/2, z), (0.27*k, h*k, 0.27*k), c, emis=0.9*min(1, u)); I.append(it(r, 'cone', M(T(x, (h + 0.17)*k, z), RY(0.785), S(0.235*k, -0.17*k, 0.235*k)), (0.95, 0.25, 0.15) if on and lit else (0.14, 0.15, 0.24), emis=0.5*min(1, u)))
        if on and u > 0.3: [I.append(it(r, 'ring', M(T(x, 0.75 + 0.35*((t*1.5 + w/3) % 1), z), RX(1.57), S(0.1 + 0.3*((t*1.5 + w/3) % 1), 0.1 + 0.3*((t*1.5 + w/3) % 1), 0.3)), (1, 0.85, 0.3), emis=1.0)) for w in range(3)]
def puppet(r, I, t, s):
    room(r, I, (0.4, 0.08, 0.12), (0.4, 0.25, 0.15)); [cyl(r, I, (-3 + 0.42*q, 0, -2.5), (-3 + 0.42*q, 6, -2.5), 0.22, (0.75, 0.08, 0.12) if q % 2 else (0.6, 0.05, 0.1)) for q in range(15)]; I.append(it(r, 'cone', M(T(0.1, 5, 0), S(1.5, -4.8, 1.5)), (1, 0.95, 0.75), alpha=0.13, emis=1.0, order=2))
    box(r, I, (-0.25, 0.4, -0.35), (0.8, 0.8, 0.7), DKWOOD); P = M(T(-0.35, 0.05, -0.15), RY(0.2)); person(r, I, P, t, coat=(0.16, 0.2, 0.36), hair=(0.3, 0.2, 0.12), hands=[wp(P, (-0.4, 1.0, 0.35)), wp(P, (0.45, 1.15, 0.05))], jaw=0.0)
    Q = M(T(0.4, 0.62 + 0.04*math.sin(t*9), 0.05), RY(-0.15), RZ(0.12*math.sin(t*7)), S(0.72)); j = abs(math.sin(t*13)); WD = (0.86, 0.6, 0.36)      # simple wooden puppet, red hair, green jacket
    for sx in (-1, 1): cyl(r, I, wp(Q, (sx*0.12, 0.75, 0.1)), wp(Q, (sx*0.18, 0.35, 0.45)), 0.07, (0.35, 0.22, 0.12)); cyl(r, I, wp(Q, (sx*0.28, 1.35, 0)), wp(Q, (sx*0.6, 1.5 + 0.35*math.sin(t*11 + sx), 0.2)), 0.06, (0.15, 0.5, 0.25)); sph(r, I, wp(Q, (sx*0.6, 1.5 + 0.35*math.sin(t*11 + sx), 0.2)), 0.07, WD)
    I.append(it(r, 'rb', M(Q, T(0, 1.05, 0), S(0.27, 0.36, 0.2)), (0.15, 0.5, 0.25))); I.append(it(r, 'sph', M(Q, T(0, 1.8, 0), S(0.36, 0.36, 0.32)), WD, spec=0.9)); I.append(it(r, 'sph', M(Q, T(0, 1.98, -0.06), S(0.37, 0.26, 0.33)), (0.8, 0.25, 0.06))); I.append(it(r, 'box', M(Q, T(0, 1.58 - 0.12*j, 0.24), S(0.26, 0.14, 0.16)), WD)); I.append(it(r, 'box', M(Q, T(0, 1.67 - 0.05*j, 0.27), S(0.24, 0.03 + 0.1*j, 0.06)), (0.25, 0.03, 0.03)))
    for sx in (-1, 1): I.append(it(r, 'sph', M(Q, T(sx*0.13, 1.86, 0.29), S(0.085, 0.1, 0.05)), WHITE, emis=0.3)); I.append(it(r, 'sph', M(Q, T(sx*0.13 + 0.03*math.sin(t*5), 1.86, 0.335), S(0.04)), BLACK)); I.append(it(r, 'sph', M(Q, T(sx*0.22, 1.72, 0.25), S(0.06, 0.05, 0.04)), (0.95, 0.4, 0.35)))
    I.append(it(r, 'sph', M(Q, T(0, 1.77, 0.35), S(0.06)), RED)); cyl(r, I, (1.05, 0, 0.45), (0.85, 1.7, 0.45), 0.03, GREY); box(r, I, (0.83, 1.82, 0.45), (0.18, 0.3, 0.12), CHROME_, spec=1.8)
    for q in range(6): person(r, I, M(T(-1.6 + 0.64*q, -0.85 + 0.05*abs(math.sin(t*9 + q)), 1.6), RY(math.pi)), t, coat=(0.12, 0.1, 0.16), hair=(0.1, 0.08, 0.1), seed=q)
def money(r, I, t, s):
    room(r, I, (0.28, 0.42, 0.4), (0.28, 0.24, 0.22)); j = 0.02*math.sin(t*50); radio(r, I, M(T(0.95 + j, 0, -0.5), RY(-0.35), RZ(0.04*math.sin(t*17))), 1.55, t); c = np.array([0.85, 1.12, 0.0])
    box(r, I, (-1.0, 0.3, -0.5), (0.9, 0.6, 0.7), WOOD); paper(r, I, M(T(-1.2, 2.5, -1.2), RZ(0.06*math.sin(t*5))), 1.1); P = M(T(-0.5, 0, 0.1), RY(0.7), RX(-0.12), S(0.9)); boss(r, I, P, t, hands=[wp(P, (-0.3, 1.5, 0.7)), wp(P, (0.3, 1.5 + 0.1*math.sin(t*15), 0.75))], jaw=1.2)
    for q in range(22): a = RNG[400 + q]; u = (t*(0.7 + 0.3*a[0]) + a[1]) % 1; p0 = np.array([-0.6 + 0.4*a[2], 0.9 + 0.7*a[3], 0.35]); p = p0*(1 - u) + c*u + np.array([0, 1.3*u*(1 - u)*(1 + a[4]), 0.5*u*(1 - u)]); bill(r, I, M(T(*p), RY(t*5 + q), RX(t*4 + q), RZ(q)), 0.75*(1 - 0.6*u))
    for q in range(4): bill(r, I, M(T(-1.0, 0.62 + 0.04*q, -0.4), RX(-1.57), RZ(0.2*q)), 1.2)
def monster(r, I, t, s):
    room(r, I, (0.26, 0.1, 0.16), (0.16, 0.1, 0.12)); [I.append(it(r, 'cone', M(T(0, 1.6, -2.85), RZ(q*math.pi/6 - t*0.6), S(0.45, 6, 0.02)), (0.42, 0.08, 0.14), emis=0.2)) for q in range(12)]
    u = pop(t, T_MASK - 0.1); k = 1 + 0.15*u; m = M(T(0.0, 0.25, -0.2), RZ(0.05*math.sin(t*9)), S(1.6*k)); box(r, I, (0, 0.12, -0.2), (2.4, 0.25, 1.3), DKWOOD); radio(r, I, m, 1.0, t)
    if u > 0.02:
        for sx in (-1, 1): I.append(it(r, 'sph', M(m, T(sx*0.2, 0.98, 0.24), S(0.13*u, 0.1*u, 0.07)), (1, 0.85, 0.1), emis=1.0)); I.append(it(r, 'sph', M(m, T(sx*0.18, 0.97, 0.31), S(0.035*u, 0.08*u, 0.03)), BLACK)); I.append(it(r, 'box', M(m, T(sx*0.2, 1.1, 0.28), RZ(sx*0.45), S(0.28*u, 0.05, 0.06)), BLACK)); spike(r, I, wp(m, (sx*0.35, 1.15, 0)), wp(m, (sx*0.62, 1.15 + 0.42*u, 0.0)), 0.16, RED, spec=0.8); spike(r, I, wp(m, (sx*0.5, 0.5, 0.1)), wp(m, (sx*(0.5 + 0.45*u), 0.75 + 0.15*math.sin(t*9 + sx), 0.35)), 0.12, TUBE)
        o = 0.5 + 0.5*abs(math.sin(t*8)); I.append(it(r, 'box', M(m, T(0, 0.5, 0.25), S(0.72*u, 0.34*o + 0.06, 0.06)), (0.3, 0.02, 0.05)))
        for q in range(6): x = -0.3 + 0.12*q; y0 = 0.5 + 0.17*o + 0.03; spike(r, I, wp(m, (x, y0, 0.3)), wp(m, (x, y0 - 0.15*u, 0.31)), 0.09*u + .001, WHITE); y1 = 0.5 - 0.17*o - 0.03; spike(r, I, wp(m, (x, y1, 0.3)), wp(m, (x, y1 + 0.13*u, 0.31)), 0.09*u + .001, WHITE)
    for q, x in enumerate((-1.25, 1.25)):
        P = M(T(x, 0, 0.45), RY(0.8 if x < 0 else -0.8)); h = wp(P, (0.3, 1.75 + 0.15*math.sin(t*12 + q), 0.5)); boss(r, I, P, t, hands=[wp(P, (-0.35, 1.2, 0.4)), h], jaw=0.8); cyl(r, I, h, wp(P, (0.3, 2.0 + 0.15*math.sin(t*12 + q), 0.75)), 0.03, WOOD); sph(r, I, wp(P, (0.3, 2.02 + 0.15*math.sin(t*12 + q), 0.78)), 0.07, RED)
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ == 'invasion':
        c = (0.7*math.sin(t*2.4) - 0.1, 0.05, 1.3 + 0.2*math.cos(t*2))
        for j in range(130): a = RNG[3000 + j]; u = (t*(1.5 + a[4]) + a[0]) % 1; th = a[1]*6.283; out.append([c[0] + 1.1*u*math.cos(th), 0.05 + (1.0 + 1.6*a[2])*u - 1.9*u*u, c[2] + 0.9*u*math.sin(th), 0.04*(1 - u) + .003, 1.0, 0.6, 0.15])
        for j in range(60): a = RNG[3200 + j]; u = (t*0.25 + a[0]) % 1; out.append([(a[1] - .5)*7, 5*u, -3 + 4*a[2], 0.02, 1.0, 0.45, 0.2])
    if st_ in ('puppet', 'studio', 'newsroom', 'sofa', 'monster'):
        for j in range(60): a = RNG[3300 + j]; u = (t*0.2 + a[0]) % 1; out.append([(a[1] - .5)*5, 4.2*(1 - u), -2 + 3*a[2], 0.014, 1.0, 0.85, 0.55])
    if st_ == 'street' and 0 < t - T_NOT < 0.7:
        u = t - T_NOT
        for j in range(150): a = RNG[3400 + j]; out.append([(a[0] - .5)*6 + (a[1] - .5)*u*2, 0.2 + 1.8*a[2] + 0.6*u, -1.2 + 2.2*a[3], 0.16*(1 - u/0.7) + .002, 0.85, 0.85, 0.9])
    if st_ == 'houses':
        for j in range(60): a = RNG[3500 + j]; out.append([(a[0] - .5)*12, 0.6 + 2*a[1], -6 - 3*a[2], 0.03, 0.9, 0.95, 1.0])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(puppet=np.array([0.4, 1.95, 0.3]), pan=np.array([0.0, 2.0, -1.3]))
IMPACTS = [(0.05, 1.0), (wt(1, 'aliens'), 1.0), (wt(1, 'live'), 0.8), (wt(1, 'almost'), 0.9), (wt(2, 'who'), 0.7), (wt(3, 'radio'), 0.8), (wt(3, 'mars'), 1.0), (wt(4, 'halloween'), 0.7), (wt(5, 'mass'), 1.0), (T_NOT, 1.0), (wt(7, '5,000'), 0.8), (T_TWO, 1.0), (wt(9, 'bro'), 0.8), (wt(9, 'on'), 0.7),
  (wt(10, 'really'), 0.7), (wt(11, 'just'), 0.6), (wt(12, 0), 1.0), (T_BALL, 1.0), (wt(13, 'ad'), 0.8), (T_MASK, 1.0)]
GLITCH = [wt(1, 'almost'), wt(3, 'mars'), T_NOT, T_BALL, T_MASK]
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
