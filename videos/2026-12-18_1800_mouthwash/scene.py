"""The mouthwash lie (history chain, brand TLTY 2i). Sets: breath, floor, scare, word, edna, friends, ghost, sales, sneeze, germs, virus, court, ads."""
import kit
from kit import *
HERO0 = ((0.1, 1.2, 5.7), (0.0, 1.65, 0.0), 58)
HERO = ((0.4, 1.25, 6.1), (0.0, 1.65, 0.0), 58)
SPEC = [
 (0, None, 'breath', HERO0, HERO),
 (1, None, 'floor', ((0.9, 1.8, 4.5), (0.0, 1.2, 0.0), 54), ((0.6, 1.7, 3.9), (0.0, 1.2, 0.0), 54)),
 (1, 'clean', 'floor', ((-0.9, 0.8, 3.2), (0.0, 0.8, 0.2), 56), ((-0.7, 0.8, 2.7), (0.0, 0.8, 0.2), 56)),
 (2, None, 'scare', ((0.6, 1.6, 4.6), (0.0, 1.7, 0.0), 54), ((0.4, 1.5, 3.9), (0.0, 1.75, 0.0), 54)),
 (2, 'own', 'scare', ((-0.5, 1.3, 3.1), (0.0, 1.8, -0.3), 58), ((-0.35, 1.3, 2.7), (0.0, 1.85, -0.3), 58)),
 (3, None, 'word', ((0.9, 1.7, 4.8), (0.0, 1.6, 0.0), 54), ((0.6, 1.6, 4.1), (0.0, 1.6, 0.0), 54)),
 (3, 'they', 'word', ((-1.5, 1.5, 3.6), (-0.6, 1.5, 0.0), 54), ((-1.3, 1.5, 3.1), (-0.6, 1.5, 0.0), 54)),
 (3, 'bad', 'friends', ((-0.4, 1.6, 5.2), (0.0, 1.4, 0.0), 54), ((-0.3, 1.5, 4.7), (0.0, 1.4, 0.0), 54)),
 (3, 'halitosis', 'word', ((0.0, 1.4, 4.4), (0.0, 1.95, -0.3), 54), ((0.0, 1.4, 3.6), (0.0, 2.0, -0.3), 54)),
 (4, None, 'edna', ((0.6, 1.6, 4.2), (0.0, 1.4, 0.0), 54), ((0.4, 1.5, 3.5), (0.0, 1.4, 0.0), 52)),
 (4, 'nobody', 'edna', ((-0.9, 1.9, 5.2), (0.2, 1.4, -0.2), 54), ((-0.7, 1.8, 4.6), (0.2, 1.4, -0.2), 54)),
 (5, None, 'friends', ((0.4, 1.6, 5.4), (0.0, 1.4, 0.0), 54), ((0.3, 1.6, 4.6), (0.0, 1.4, 0.0), 54)),
 (6, None, 'ghost', ((0.5, 1.4, 5.0), (0.0, 1.5, 0.0), 54), ((0.3, 1.3, 4.3), (0.0, 1.55, 0.0), 54)),
 (7, None, 'sales', ((0.7, 1.5, 4.6), (0.0, 1.4, 0.0), 54), ((0.5, 1.4, 4.0), (0.0, 1.5, 0.0), 54)),
 (7, 'exploded', 'sales', ((-0.6, 0.8, 4.8), (0.1, 2.0, 0.0), 60), ((-0.4, 0.7, 5.6), (0.1, 2.4, 0.0), 62)),
 (7, 'seventy', 'sales', ((0.4, 0.6, 5.0), (0.2, 2.6, 0.0), 62), ((0.3, 0.6, 4.4), (0.2, 2.7, 0.0), 62)),
 (8, None, 'sneeze', ((0.6, 1.6, 4.1), (0.0, 1.45, 0.0), 54), ((0.4, 1.5, 3.5), (0.0, 1.5, 0.0), 52)),
 (9, None, 'germs', ((0.7, 1.6, 4.6), (0.0, 1.4, 0.0), 54), ((0.5, 1.5, 4.0), (0.0, 1.4, 0.0), 54)),
 (9, 'must', 'germs', ((-0.5, 1.2, 3.8), (0.0, 1.5, 0.0), 56), ((-0.35, 1.2, 3.3), (0.0, 1.5, 0.0), 56)),
 (10, None, 'germs', ((0.2, 1.5, 3.5), (0.0, 1.5, 0.0), 54), ((0.15, 1.5, 3.2), (0.0, 1.5, 0.0), 52)),
 (11, None, 'virus', ((0.5, 1.4, 4.7), (0.0, 1.7, 0.0), 56), ((0.35, 1.3, 4.0), (0.0, 1.75, 0.0), 56)),
 (11, 'viruses', 'virus', ((0.1, 1.9, 3.4), (0.1, 1.95, 0.0), 56), ((0.1, 1.9, 2.9), (0.1, 1.95, 0.0), 56)),
 (11, 'it', 'virus', ((-0.8, 1.1, 4.1), (0.0, 1.8, 0.0), 58), ((-0.6, 1.1, 3.5), (0.0, 1.85, 0.0), 58)),
 (12, None, 'court', ((0.8, 1.5, 4.5), (0.0, 1.65, 0.0), 54), ((0.6, 1.4, 3.9), (0.0, 1.7, 0.0), 54)),
 (12, 'admit', 'court', ((-0.5, 1.5, 3.8), (0.0, 1.5, 0.2), 54), ((-0.35, 1.45, 3.3), (0.0, 1.5, 0.2), 54)),
 (12, 'ten', 'ads', ((0.6, 1.7, 4.8), (0.0, 1.6, 0.0), 54), ((0.4, 1.6, 4.1), (0.0, 1.6, 0.0), 54)),
 (13, None, 'breath', ((0.0, 1.2, 5.6), (0.0, 1.65, 0.0), 57), ((0.0, 1.2, 5.2), (0.0, 1.65, 0.0), 57)),
 (13, 'chad', 'breath', ((1.3, 1.2, 5.1), (0.0, 1.65, 0.0), 57), ((1.2, 1.2, 4.8), (0.0, 1.65, 0.0), 57)),
 (13, 'soyjak', 'breath', ((-1.3, 1.2, 5.1), (0.0, 1.65, 0.0), 57), ((-1.2, 1.2, 4.8), (0.0, 1.65, 0.0), 57)),
 (14, None, 'breath', ((0.0, 1.25, 6.1), (0.0, 1.65, 0.0), 58), ((0.4, 1.25, 6.1), (0.0, 1.65, 0.0), 58)),
 (14, 'hoped', 'breath', HERO, HERO0),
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
SH = dict()
T_BALL = wt(11, 'nope'); T_EX = wt(7, 'exploded'); T_GAV = wt(12, 'court')
BGS = dict(breath=(0.35, 0.16, 0.3), floor=(0.35, 0.5, 0.6), scare=(0.3, 0.08, 0.1), word=(0.2, 0.16, 0.3), edna=(0.55, 0.4, 0.5), friends=(0.3, 0.35, 0.5), ghost=(0.12, 0.1, 0.2), sales=(0.15, 0.35, 0.25), sneeze=(0.4, 0.5, 0.62), germs=(0.5, 0.2, 0.28), virus=(0.45, 0.14, 0.22), court=(0.28, 0.18, 0.12), ads=(0.2, 0.25, 0.4))
AMB = (0.95, 0.58, 0.1); STINK = (0.5, 0.75, 0.15); GUM = (0.85, 0.3, 0.36); LIP = (0.75, 0.15, 0.2); BILL = (0.4, 0.75, 0.42)
def build(r): kit.build(r)
def bottle(r, I, m, s=1.0, fill=1.0, al=0.55):    # generic amber bottle with a plain label, ~1.45 high
    Q = M(m, S(s)); I.append(it(r, 'cyl', M(Q, T(0, 0.03, 0), S(0.3, 0.92*fill, 0.3)), AMB, spec=1.6, emis=0.35)); I.append(it(r, 'cyl', M(Q, S(0.35, 1.0, 0.35)), (1.0, 0.8, 0.45), alpha=al*0.6, spec=2.0, order=2)); I.append(it(r, 'cone', M(Q, T(0, 1.2, 0), S(0.35, -0.2, 0.35)), (1.0, 0.75, 0.4), alpha=al, spec=2.0, order=2)); I.append(it(r, 'cyl', M(Q, T(0, 1.08, 0), S(0.14, 0.24, 0.14)), (1.0, 0.75, 0.4), spec=1.6)); I.append(it(r, 'cyl', M(Q, T(0, 1.28, 0), S(0.18, 0.18, 0.18)), BLACK, spec=1.0))
    I.append(it(r, 'cyl', M(Q, T(0, 0.28, 0), S(0.362, 0.45, 0.362)), CREAM, emis=0.15)); I.append(it(r, 'cyl', M(Q, T(0, 0.62, 0), S(0.368, 0.07, 0.368)), RED)); I.append(it(r, 'cyl', M(Q, T(0, 0.31, 0), S(0.368, 0.05, 0.368)), RED))
def adman(r, I, Pm, t, **kw):
    person(r, I, Pm, t, coat=(0.36, 0.1, 0.42), legs=(0.22, 0.07, 0.27), hat='bowler', hatcol=(0.22, 0.07, 0.27), beard=(0.16, 0.1, 0.08), **kw); I.append(it(r, 'cone', M(Pm, T(0, 1.15, 0.19), S(0.06, 0.28, 0.03)), GOLD, spec=1.0))
def cloud(r, I, c, s, t, col=STINK, face=False, n=9, a_=0.85):
    c = np.array(c, float)
    for q in range(n): a = q*6.283/n; e = np.array([math.cos(a)*0.62, math.sin(a)*0.42, 0.12*math.sin(q*2.3)]); I.append(it(r, 'sph', M(T(*(c + e*s)), S(s*(0.42 + 0.05*math.sin(t*6 + q*1.9)))), mix(col, (0.75, 0.95, 0.3), 0.3*(q % 2)), emis=0.25, alpha=a_, order=1))
    sph(r, I, c, (0.75*s, 0.55*s, 0.5*s), col, emis=0.25)
    if face:
        for sx in (-1, 1): sph(r, I, c + np.array([sx*0.28, 0.16, 0.55])*s, (0.16*s, 0.2*s, 0.08*s), (1, 0.95, 0.4), emis=0.8); sph(r, I, c + np.array([sx*0.24 + 0.03*math.sin(t*9), 0.13, 0.63])*s, 0.07*s, BLACK); box(r, I, c + np.array([sx*0.28, 0.4, 0.6])*s, (0.4*s, 0.07*s, 0.08*s), BLACK, rot=RZ(sx*0.45))
        o = 0.6 + 0.4*abs(math.sin(t*9)); sph(r, I, c + np.array([0, -0.22, 0.55])*s, (0.36*s, 0.18*s*o, 0.08*s), (0.15, 0.05, 0.08)); [spike(r, I, c + np.array([-0.24 + 0.16*k, -0.22 + 0.15*o, 0.62])*s, c + np.array([-0.24 + 0.16*k, -0.24, 0.63])*s, 0.06*s, WHITE) for k in range(4)]
def breath(r, I, t, s):
    room(r, I, (0.5, 0.2, 0.4), (0.34, 0.2, 0.26)); [I.append(it(r, 'cone', M(T(0.3, 1.8, -2.85), RZ(q*math.pi/6 + t*0.6), S(0.5, 6, 0.02)), (0.66, 0.3, 0.45), emis=0.2)) for q in range(12)]
    P = M(T(-1.05, 0.0, 0.1), RY(0.85), RX(-0.1)); m_ = wp(P, (0, 1.55, 0.28)); person(r, I, P, t, coat=(0.25, 0.4, 0.65), hair=(0.35, 0.2, 0.1), hands=[wp(P, (-0.45, 1.3 + 0.1*math.sin(t*12), 0.3)), wp(P, (0.45, 1.3 - 0.1*math.sin(t*12), 0.3))], jaw=2.4)
    for q in range(9): u = (t*1.3 + q/9) % 1; p = m_*(1 - u) + np.array([0.3, 1.9, 0.2])*u; sph(r, I, p + np.array([0, 0.06*math.sin(t*9 + q), 0]), 0.1 + 0.35*u, mix(STINK, (0.75, 0.95, 0.3), q % 2*0.4), emis=0.3)
    cloud(r, I, (0.5 + 0.06*math.sin(t*5), 1.95 + 0.05*math.sin(t*7), 0.25), 0.82, t, face=True)
    for q, (x, z, a) in enumerate(((0.95, 0.8, -0.35), (1.45, -0.3, -0.2))): P = M(T(x, 0, z), RY(-0.7), RZ(a + 0.07*math.sin(t*17 + q))); person(r, I, P, t, coat=[(0.8, 0.3, 0.35), (0.85, 0.65, 0.25)][q], skirt=q == 0, hair=[(0.85, 0.65, 0.3), (0.15, 0.1, 0.08)][q], hands=[wp(P, (-0.5, 1.7 + 0.2*math.sin(t*15 + q), 0.2)), wp(P, (0.5, 1.8 + 0.2*math.sin(t*14 + q), 0.2))], jaw=1.3)
    bottle(r, I, M(T(-0.35, 0.0, 1.15), RZ(0.05*math.sin(t*10))), 0.62); cyl(r, I, (-0.95, 0.35, 1.25), (-1.2, 1.5, 0.9), 0.03, WOOD); I.append(it(r, 'cyl', M(T(-0.95, 0.0, 1.3), S(0.17, 0.3, 0.17)), GREY, spec=1.4)); [sph(r, I, (-0.95 + 0.09*math.cos(a), 0.32, 1.3 + 0.09*math.sin(a)), 0.07, WHITE, emis=0.2) for a in (0, 2.1, 4.2)]
def tiles(r, I, a=(0.9, 0.92, 0.95), b=(0.3, 0.5, 0.6)):
    for i in range(10):
        for j in range(7): box(r, I, (-3.6 + 0.8*i, -0.0, -2.4 + 0.8*j), (0.8, 0.08, 0.8), a if (i + j) % 2 else b, spec=1.0)
def floor(r, I, t, s):
    room(r, I, (0.5, 0.66, 0.74), (0.5, 0.5, 0.5)); tiles(r, I); x = 0.55*math.sin(t*6.5); I.append(it(r, 'cyl', M(T(0.1, 0.05, 0.5), S(1.3, 0.015, 0.8)), AMB, spec=2.0, emis=0.35, alpha=0.8, order=1))
    P = M(T(-0.35 + 0.15*x, 0.04, -0.35), RY(0.25)); e = np.array([x, 0.12, 0.6]); a = wp(P, (0.05, 1.15, 0.4)); d = (a - e)/np.linalg.norm(a - e); person(r, I, P, t, coat=(0.4, 0.5, 0.62), legs=(0.4, 0.5, 0.62), hat='cap', hatcol=(0.3, 0.36, 0.45), hands=[a, a + d*0.4], lean=0.15); cyl(r, I, e, a + d*0.7, 0.03, WOOD)
    for q in range(11): b = -0.35 + 0.07*q; cyl(r, I, e, e + np.array([b, -0.06, 0.22 - 0.5*b*b]), 0.045, CREAM)
    Q = M(T(0.95, 1.75 + 0.03*math.sin(t*8), 0.35), RZ(2.1)); bottle(r, I, Q, 0.85); n = wp(Q, (0, 1.4*0.85, 0)); [cyl(r, I, n + np.array([0.02*math.sin(t*30 + k), -0.17*k - 0.01*k*k, 0]), n + np.array([0.02*math.sin(t*30 + k + 1), -0.17*(k + 1) - 0.01*(k + 1)**2, 0]), 0.06, AMB, spec=1.6, emis=0.4) for k in range(7) if n[1] - 0.17*k > 0.1]
    for q in range(16): a_ = RNG[q + 90]; sph(r, I, (-0.8 + 1.8*a_[0], 0.1, 0.1 + 0.9*a_[1]), 0.05 + 0.07*a_[2]*(1 + 0.2*math.sin(t*6 + q)), WHITE, spec=1.6, alpha=0.75, order=2)
def mouth(r, I, c, s, t, o):      # giant cartoon mouth with teeth
    c = np.array(c, float); I.append(it(r, 'sph', M(T(*c), S(1.15*s, (0.35 + 0.4*o)*s, 0.16)), LIP, spec=1.2)); I.append(it(r, 'sph', M(T(*(c + np.array([0, 0, 0.1]))), S(0.95*s, (0.2 + 0.38*o)*s, 0.14)), (0.2, 0.02, 0.05)))
    I.append(it(r, 'sph', M(T(*(c + np.array([0, -0.22*o*s, 0.2]))), S(0.5*s, 0.2*o*s + .02, 0.1)), GUM))
    for k in range(6): x = -0.6 + 0.24*k; h = (0.2 + 0.38*o)*s*math.sqrt(max(0, 1 - (x/0.95)**2)); [box(r, I, c + np.array([x*s, sy*(h - 0.11*s), 0.2]), (0.21*s, 0.24*s, 0.1), (0.95, 0.93, 0.8) if (k + sy) % 5 else (0.8, 0.75, 0.35), spec=1.0) for sy in (-1, 1)]
def scare(r, I, t, s):
    room(r, I, (0.42, 0.1, 0.14), (0.25, 0.1, 0.12)); w = 0.03*math.sin(t*9); m = M(T(0, 2.3, -1.0), RZ(w)); I.append(it(r, 'box', M(m, S(2.9, 3.0, 0.08)), (0.93, 0.89, 0.76), emis=0.15)); I.append(it(r, 'box', M(m, T(0, 1.25, 0.05), S(2.5, 0.28, 0.04)), BLACK)); [I.append(it(r, 'box', M(m, T(0, -1.1 - 0.12*k, 0.05), S(2.3 - 0.5*k, 0.05, 0.03)), (0.35, 0.33, 0.3))) for k in range(3)]
    mouth(r, I, (0, 2.35, -0.85), 1.05, t, 0.6 + 0.4*abs(math.sin(t*7))); [sph(r, I, (-0.9 + 0.3*q + 0.1*math.sin(t*5 + q), 2.4 + 0.2*math.sin(t*4 + q*1.7), -0.35 + 0.1*(q % 3)), 0.12 + 0.05*(q % 2), STINK, emis=0.4, alpha=0.8, order=1) for q in range(7)]
    j = 0.02*math.sin(t*47); P = M(T(0.0 + j, 0, 0.55), RY(0.1)); person(r, I, P, t, coat=(0.25, 0.4, 0.65), hair=(0.35, 0.2, 0.1), hands=[wp(P, (-0.06, 1.54, 0.28)), wp(P, (0.07, 1.54, 0.28))])
def word(r, I, t, s):
    room(r, I, (0.3, 0.2, 0.42), (0.26, 0.18, 0.22)); [cyl(r, I, (-3 + 0.42*q, 0, -2.6), (-3 + 0.42*q, 6, -2.6), 0.22, (0.5, 0.1, 0.3) if q % 2 else (0.4, 0.07, 0.24)) for q in range(15)]; big = t > wt(3, 'halitosis') - 0.1; u = pop(t, wt(3, 'halitosis') - 0.1) if big else 0
    box(r, I, (0, 2.45, -1.2), (2.7, 1.5, 0.12), GOLD, spec=1.4); box(r, I, (0, 2.45, -1.13), (2.5, 1.3, 0.1), (0.12, 0.05, 0.12))
    if not big: [box(r, I, (-1.12 + 0.28*q, 2.45 + 0.03*math.sin(t*6 + q), -0.98 + 0.05*(q % 2)), (0.29, 1.3, 0.1), (0.95, 0.75, 0.2) if q % 2 else (0.85, 0.6, 0.12), spec=0.6) for q in range(9)]
    else: cloud(r, I, (0, 2.35, -0.9), 0.85*max(.05, u), t, face=True)
    for q in range(14): a = q*0.4488; sph(r, I, (1.35*math.cos(a), 2.45 + 0.8*math.sin(a), -1.05), 0.07, (1, 0.9, 0.4), emis=1.0 if (int(t*8) + q) % 2 else 0.2)
    P = M(T(-0.95, 0, 0.1), RY(0.4)); adman(r, I, P, t, hands=[wp(P, (-0.45, 1.2, 0.3)), wp(P, (0.5, 1.95 + 0.1*math.sin(t*9), 0.1))], jaw=0.9); P = M(T(0.95, 0, 0.1), RY(-0.4)); adman(r, I, P, t, hands=[wp(P, (-0.5, 1.95 + 0.1*math.sin(t*8), 0.1)), wp(P, (0.45, 1.2, 0.3))], jaw=0.9)
def woman(r, I, P, t, col=WHITE, **kw): person(r, I, P, t, coat=col, skirt=True, hair=(0.4, 0.2, 0.1), **kw); [I.append(it(r, 'sph', M(P, T(sx*0.16, 1.6, -0.05), S(0.07, 0.16, 0.09)), (0.4, 0.2, 0.1))) for sx in (-1, 1)]
def edna(r, I, t, s):
    room(r, I, (0.75, 0.6, 0.7), (0.5, 0.3, 0.34)); box(r, I, (0, 0.01, 0.6), (1.2, 0.03, 6), (0.75, 0.12, 0.2)); [(cyl(r, I, (sx*1.25, 0, -1.2), (sx*1.25, 2.6, -1.2), 0.09, WHITE), [sph(r, I, (1.25*math.cos(a), 2.6 + 0.75*math.sin(a), -1.2), 0.17, [(0.95, 0.45, 0.6), WHITE, (0.95, 0.7, 0.75)][k % 3]) for k, a in enumerate(np.linspace(0, math.pi, 11))]) for sx in (-1, 1)]
    P = M(T(0, 0.0, -0.1)); h = wp(P, (0.0, 1.05, 0.42)); sob = 0.02*math.sin(t*19); woman(r, I, M(P, T(0, sob, 0)), t, hands=[h + np.array([-0.07, 0, 0]), h + np.array([0.07, 0, 0])], lean=0.1); I.append(it(r, 'cone', M(P, T(0, 1.95, -0.12), S(0.32, -1.1, 0.2)), WHITE, alpha=0.6, order=2)); [sph(r, I, h + np.array([0.12*math.cos(a), 0.12 + 0.05*math.sin(a*2), 0.1*math.sin(a)]), 0.08, [RED, WHITE, (0.95, 0.5, 0.6)][k % 3]) for k, a in enumerate(np.linspace(0, 5.3, 6))]
    for sx in (-1, 1): u = (t*1.6 + (sx > 0)*0.5) % 1; sph(r, I, wp(P, (sx*0.08, 1.62 - 0.5*u, 0.24)), 0.035, (0.5, 0.8, 1), emis=0.7)
    cloud(r, I, (0.3, 2.05 + 0.04*math.sin(t*4), 0.15), 0.22, t, n=6)
    if s == 4 and t > wt(4, 'nobody') - 0.3: u = t - wt(4, 'nobody'); x = 0.75 + 0.75*max(0, u); Q = M(T(x, 0.08*abs(math.sin(t*14)), 0.3), RY(1.5), RX(0.2)); person(r, I, Q, t, coat=BLACK, hair=(0.6, 0.4, 0.2), cheer=True, jaw=1.2); [cyl(r, I, (x - 0.3 - 0.1*k, 0.5 + 0.4*k, 0.3), (x - 0.75 - 0.1*k, 0.5 + 0.4*k, 0.3), 0.02, WHITE, emis=0.6) for k in range(3)]
def friends(r, I, t, s):
    room(r, I, (0.4, 0.45, 0.62), (0.4, 0.28, 0.2)); [box(r, I, (x, 2.7, -2.85), (0.9, 0.7, 0.06), c, emis=0.2) for x, c in ((-1.2, GOLD), (1.2, (0.8, 0.4, 0.35)))]; box(r, I, (0, 0.5, 0.55), (0.8, 0.06, 0.8), WOOD); cyl(r, I, (0, 0, 0.55), (0, 0.5, 0.55), 0.07, DKWOOD); [cyl(r, I, (x, 0.53, 0.55), (x, 0.7, 0.55), 0.06, WHITE) for x in (-0.2, 0.2)]
    P = M(T(0, 0, -0.25)); person(r, I, P, t, coat=(0.25, 0.4, 0.65), hair=(0.35, 0.2, 0.1), hands=[wp(P, (-0.5, 1.2 + 0.1*math.sin(t*9), 0.35)), wp(P, (0.5, 1.25 + 0.1*math.sin(t*10), 0.35))], jaw=0.5 + 0.8*abs(math.sin(t*11)))
    for q in range(8): u = (t*0.9 + q/8) % 1; sx = -1 if q % 2 else 1; sph(r, I, (sx*(0.2 + 0.4*u), 1.5 - 0.35*u, 0.15 + 0.35*u), 0.05 + 0.1*u, STINK, emis=0.4, alpha=0.85*(1 - 0.6*u), order=1)
    for q, x in enumerate((-0.72, 0.72)): sx = np.sign(x); P = M(T(x, 0, 0.2), RZ(-sx*(0.26 + 0.04*math.sin(t*13 + q))), RY(-sx*0.5)); n = wp(P, (0.02, 1.6, 0.27)); (woman(r, I, P, t, (0.85, 0.45, 0.5), hands=[n, wp(P, (0.45, 1.2, 0.3))]) if q else person(r, I, P, t, coat=(0.4, 0.55, 0.35), hair=(0.75, 0.55, 0.25), hands=[wp(P, (-0.45, 1.2, 0.3)), n]))
def ghost(r, I, t, s):
    room(r, I, (0.2, 0.15, 0.32), (0.16, 0.12, 0.18)); [I.append(it(r, 'cone', M(T(0, 1.6, -2.85), RZ(q*math.pi/6 + t*0.5), S(0.45, 6, 0.02)), (0.32, 0.2, 0.48), emis=0.2)) for q in range(12)]; box(r, I, (0, 0.2, -0.2), (1.8, 0.4, 1.2), DKWOOD)
    m = M(T(0, 0.4, -0.2), RZ(0.06*math.sin(t*11))); bottle(r, I, m, 1.7, 0.4, 0.4); c = np.array([0.0, 1.75 + 0.05*math.sin(t*6), 0.45]); sph(r, I, c, (0.36, 0.42, 0.12), WHITE, emis=0.5); [sph(r, I, c + np.array([-0.24 + 0.16*k, -0.4 + 0.05*math.sin(t*9 + k), 0]), (0.1, 0.15, 0.1), WHITE, emis=0.5) for k in range(4)]
    for sx in (-1, 1): sph(r, I, c + np.array([sx*0.13, 0.08, 0.12]), (0.06, 0.1, 0.04), BLACK); sph(r, I, c + np.array([sx*0.45, 0.05 + 0.08*math.sin(t*10), 0.08]), 0.1, WHITE, emis=0.5)
    sph(r, I, c + np.array([0, -0.15, 0.12]), (0.08, 0.11, 0.04), BLACK); P = M(T(-1.1, 0, 0.35), RY(0.5)); adman(r, I, P, t, hands=[wp(P, (-0.4, 1.2, 0.35)), wp(P, (0.5, 1.6 + 0.1*math.sin(t*9), 0.3))], jaw=0.8)
    P = M(T(1.1, 0, 0.35), RY(-0.6)); h = wp(P, (-0.45, 1.35, 0.5)); person(r, I, P, t, coat=(0.25, 0.4, 0.65), hair=(0.35, 0.2, 0.1), hands=[h, wp(P, (0.35, 1.75, 0.2))], jaw=1.1); [box(r, I, h + np.array([-0.06 + 0.04*k, 0.1, 0]), (0.2, 0.1, 0.015), BILL, rot=RZ(0.3*k), emis=0.3) for k in range(3)]
def stack(r, I, x, z, n, t, w=0.5, j=0.0):
    for k in range(n): a = 0.12*math.sin(k*2.1); c = np.array([x + 0.02*math.sin(k*1.7) + j*math.sin(t*20 + k*0.3)*k*0.0015, 0.06 + 0.115*k, z]); box(r, I, c, (w, 0.1, w*0.6), BILL if k % 2 else mix(BILL, BLACK, 0.2), rot=RY(a), emis=0.2); k % 2 == 0 and box(r, I, c, (0.12, 0.105, w*0.62), CREAM, rot=RY(a))
def sales(r, I, t, s):
    room(r, I, (0.2, 0.46, 0.34), (0.2, 0.28, 0.24)); u = cl((t - T_EX)/1.0); n = 2 + int(40*ease(u)) if t > T_EX else 2
    stack(r, I, -0.8, 0.3, 1, t); sph(r, I, (-0.95, 0.45, 0.2), 0.01, WHITE)
    [stack(r, I, 0.35 + 0.62*k, -0.5, max(1, n - 5*k), t, 0.58, u) for k in range(2)]
    y = 0.06 + 0.115*n; P = M(T(0.65, y, -0.5), S(0.6)); adman(r, I, P, t, cheer=True, jaw=1.1); P = M(T(-0.95, 0, 0.75 - 1.2), RY(0.5)); person(r, I, P, t, coat=(0.4, 0.5, 0.62), hair=(0.2, 0.14, 0.1), hands=[wp(P, (-0.25, 1.7, 0.1)), wp(P, (0.25, 1.7, 0.1))], jaw=1.3 if u > 0 else 0.1, lean=-0.15*(u > 0))
    if u > 0:
        for q in range(26): a = RNG[500 + q]; v = (t*0.6 + a[0]) % 1; box(r, I, (-1.6 + 3.2*a[1], 5.2*(1 - v), -1.4 + 2.2*a[2]), (0.3, 0.14, 0.012), BILL, rot=M(RY(t*4 + q), RX(t*3 + q)), emis=0.3)
def sneeze(r, I, t, s):
    room(r, I, (0.55, 0.66, 0.8), (0.4, 0.3, 0.24)); box(r, I, (0, 0.35, -0.9), (2.6, 0.7, 1.0), (0.5, 0.35, 0.55)); j = math.sin(t*23)*0.03; P = M(T(0.45 + j, 0.05, -0.2), RY(-0.45), RX(0.12*abs(math.sin(t*7)))); person(r, I, P, t, coat=(0.75, 0.6, 0.35), hair=(0.35, 0.2, 0.1), hands=[wp(P, (-0.3, 1.25, 0.4)), wp(P, (0.3, 1.35, 0.4))], jaw=1.4); sph(r, I, wp(P, (0, 1.63, 0.21)), 0.075, (1, 0.2, 0.15), emis=0.4); I.append(it(r, 'ring', M(P, T(0, 1.42, 0.02), RX(math.pi/2), S(0.2, 0.17, 2.2)), RED))
    m_ = wp(P, (0, 1.55, 0.3)); [sph(r, I, m_ + np.array([-0.9*u_, -0.25*u_ + (a[0] - .5)*u_, 0.7*u_*(a[1])]), 0.045*(1 - u_) + .01, (0.6, 0.9, 0.5), emis=0.5) for a, u_ in ((RNG[600 + q], (t*1.7 + RNG[600 + q][2]) % 1) for q in range(22))]
    Q = M(T(-0.95, 0, 0.0), RY(0.6)); h = wp(Q, (0.45, 1.35, 0.45)); adman(r, I, Q, t, hands=[wp(Q, (-0.45, 1.9, 0.2)), h], jaw=1.0); bottle(r, I, M(T(*(h - np.array([0, 0.25, 0])))), 0.55)
def germ(r, I, p, s, t, q, col, dead=False, angry=True):
    p = np.array(p, float); j = 1 + 0.08*math.sin(t*9 + q); sph(r, I, p, (s*j, s/j, s), col, spec=1.0, emis=0.15)
    for k in range(10): a, b = k*2.4 + q, math.acos(1 - 2*(k + 0.5)/10); e = np.array([math.sin(b)*math.cos(a), math.cos(b), math.sin(b)*math.sin(a)]); cyl(r, I, p + e*s*0.9, p + e*s*1.35, 0.06*s, col); sph(r, I, p + e*s*1.4, 0.13*s, mix(col, WHITE, 0.3))
    for sx in (-1, 1):
        if dead: [box(r, I, p + np.array([sx*0.35, 0.15, 0.95])*s, (0.35*s, 0.08*s, 0.06*s), BLACK, rot=RZ(a)) for a in (0.785, -0.785)]
        else: sph(r, I, p + np.array([sx*0.35, 0.18, 0.88])*s, (0.23*s, 0.25*s, 0.12*s), WHITE, emis=0.3); sph(r, I, p + np.array([sx*0.32, 0.15, 1.0])*s, 0.1*s, BLACK); box(r, I, p + np.array([sx*0.35, 0.5, 0.92])*s, (0.5*s, 0.1*s, 0.1*s), BLACK, rot=RZ(sx*0.4))
    sph(r, I, p + np.array([0, -0.35, 0.9])*s, (0.36*s, (0.08 if dead else 0.12 + 0.12*abs(math.sin(t*10 + q)))*s, 0.08*s), (0.15, 0.03, 0.05))
def mouthset(r, I, t):
    room(r, I, (0.62, 0.2, 0.28), (0.8, 0.36, 0.42)); [box(r, I, (-2.1 + 0.6*q, 0.28, 1.15 - 0.22*abs(q - 3.5)*0.5), (0.54, 0.55, 0.42), (0.96, 0.94, 0.86), spec=1.0) for q in range(8)]; [box(r, I, (-2.1 + 0.6*q, 4.2, -0.6), (0.54, 0.8, 0.4), (0.96, 0.94, 0.86), spec=1.0) for q in range(8)]; sph(r, I, (0, -0.1, -0.6), (1.9, 0.5, 1.5), GUM)
def germs(r, I, t, s):
    mouthset(r, I, t); Q = M(T(-0.95, 1.2 + 0.05*math.sin(t*9), 0.2), RZ(-1.15)); bottle(r, I, Q, 0.95); n = wp(Q, (0, 1.4, 0))
    for q in range(5): a = RNG[700 + q]; p = (0.35 + 0.42*(q % 3), 0.75 + 0.6*(q//3) + 0.03*math.sin(t*6 + q), -0.1 + 0.25*(q % 2)); germ(r, I, p, 0.22, t, q, STINK, dead=(t - st(9)) > 0.12*q + 0.2)
    for k in range(12): u = (t*1.8 + k/12) % 1; p = n*(1 - u) + np.array([0.9, 0.9, 0.1])*u + np.array([0, 0.5*u*(1 - u), 0]); sph(r, I, p, 0.09, AMB, emis=0.5)
    germ(r, I, (0.6 + 0.04*math.sin(t*3), 2.75 + 0.06*math.sin(t*4), -1.1), 0.5, t, 9, (0.6, 0.15, 0.65))
def virus(r, I, t, s):
    mouthset(r, I, t); k = 1 + 0.12*pop(t, T_BALL, 0.3) if t > T_BALL else 1; germ(r, I, (0.15, 2.0 + 0.06*math.sin(t*9), -0.4), 0.82*k, t, 9, (0.6, 0.15, 0.65)); Q = M(T(-1.15, 2.9 + 0.04*math.sin(t*9), 0.1), RZ(-2.0)); bottle(r, I, Q, 0.8); n = wp(Q, (0, 1.4, 0))
    for q in range(20): u = (t*1.6 + q/20) % 1; a = RNG[800 + q]; sph(r, I, n + np.array([0.55*u + (a[0] - .5)*0.9*max(0, u - .3), -0.3*u - 1.6*max(0, u - .35)**1.4, 0.3*u + (a[1] - .3)*0.9*max(0, u - .3)]), 0.08, AMB, emis=0.5)
    for q, x in enumerate((-0.95, 1.2)): germ(r, I, (x, 0.95 + 0.06*abs(math.sin(t*8 + q)), 0.35), 0.24, t, q, (0.6, 0.15, 0.65))
def court(r, I, t, s):
    room(r, I, (0.4, 0.26, 0.16), (0.3, 0.18, 0.1)); [cyl(r, I, (x, 0, -2.5), (x, 5, -2.5), 0.22, CREAM) for x in (-2.0, -1.2, 1.2, 2.0)]; box(r, I, (0, 0.8, -0.6), (2.6, 1.6, 0.8), WOOD); box(r, I, (0, 1.64, -0.6), (2.8, 0.1, 1.0), DKWOOD); box(r, I, (0, 0.85, -0.17), (1.0, 1.0, 0.05), DKWOOD); [box(r, I, (0, 0.85, -0.14), (0.75, 0.06, 0.04), GOLD, rot=RZ(0)), cyl(r, I, (0, 0.55, -0.12), (0, 1.15, -0.12), 0.025, GOLD)]; [sph(r, I, (sx*0.36, 0.7, -0.1), (0.13, 0.05, 0.08), GOLD, spec=1.5) for sx in (-1, 1)]
    u = t - T_GAV; k = abs(math.sin(max(0, u + 0.05)*8)); P = M(T(0, 1.0, -1.1)); h = wp(P, (0.5, 1.15 + 0.55*k, 0.55)); person(r, I, P, t, coat=BLACK, hair=WHITE, hands=[wp(P, (-0.45, 1.0, 0.5)), h], jaw=0.9, wide=1.15); [I.append(it(r, 'sph', M(P, T(sx*0.2, 1.58 - 0.13*q, 0.0), S(0.085)), WHITE)) for sx in (-1, 1) for q in range(3)]; cyl(r, I, h, h + np.array([0, 0.1, 0.35]), 0.03, WOOD); c = h + np.array([0, 0.1, 0.4]); cyl(r, I, c + np.array([-0.17, 0, 0]), c + np.array([0.17, 0, 0]), 0.1, DKWOOD)
    P = M(T(-0.55, 0, 0.55), RY(0.3)); m_ = wp(P, (0.3, 1.45, 0.4)); adman(r, I, P, t, hands=[wp(P, (-0.35, 1.75, 0.2)), m_], jaw=0.5 + 0.6*abs(math.sin(t*12)), lean=0.1); [sph(r, I, wp(P, (0.15*(-1)**q, 1.75 - 0.4*((t*1.5 + q*0.33) % 1), 0.25)), 0.03, (0.5, 0.8, 1), emis=0.7) for q in range(3)]; bottle(r, I, M(T(0.75, 0.0, 0.55), RZ(0.04*math.sin(t*13))), 0.95)
def ads(r, I, t, s):
    room(r, I, (0.28, 0.34, 0.52), (0.26, 0.22, 0.26)); 
    for q in range(6): x = -1.15 + 1.15*(q % 3); y = 1.1 + 1.35*(q//3); u = pop(t, wt(12, 'ten') - 0.1 + 0.09*q); s_ = max(.02, u); box(r, I, (x, y, -1.0), (1.02*s_, 0.95*s_, 0.4), WOOD); box(r, I, (x, y, -0.78), (0.82*s_, 0.74*s_, 0.05), (0.5, 0.8, 0.95), emis=0.7); bottle(r, I, M(T(x - 0.05, y - 0.3*s_, -0.7)), 0.42*s_); redx(r, I, (x + 0.1, y, -0.35), min(1, u), 0.36)
    P = M(T(0.0, -0.1, 0.65), RY(math.pi*0)); adman(r, I, P, t, hands=[wp(P, (-0.24, 1.66, 0.1)), wp(P, (0.24, 1.66, 0.1))], jaw=1.2)
    for q in range(20): a = RNG[900 + q]; v = (t*0.7 + a[0]) % 1; box(r, I, (-0.1 + (a[1] - .5)*3.4*v, 1.2 + 3.0*v, 0.6 - 0.5*a[2]), (0.28, 0.13, 0.012), BILL, rot=M(RY(t*5 + q), RX(t*4 + q)), emis=0.3)
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'breath':
        for j in range(130): a = RNG[3000 + j]; u = (t*(1.2 + a[4]) + a[0]) % 1; th = (a[1] - .5)*2.2; out.append([-0.8 + 2.4*u*math.cos(th), 1.65 + 0.4*u + 1.4*u*math.sin(th), 0.5 + a[2]*0.6, 0.045*(1 - u) + .003, 0.65, 0.95, 0.25])
    if s_ in ('word', 'ghost', 'court', 'scare', 'edna', 'friends', 'ads'): dust(out, t, 3300, 45)
    if s_ == 'floor':
        for j in range(50): a = RNG[3400 + j]; u = (t*0.6 + a[0]) % 1; out.append([(a[1] - .5)*2.6, 0.1 + 1.8*u, 0.2 + a[2], 0.03*(1 - u) + .004, 0.95, 1.0, 1.0])
    burst(out, t, T_BALL, (0.15, 2.0, 0.5), 3600, col=(0.8, 0.3, 0.9)); burst(out, t, T_EX, (0.6, 1.0, 0.2), 3800, col=(0.5, 1.0, 0.5)); burst(out, t, T_GAV, (0.5, 2.3, 0.1), 3500, 50, (1, 0.9, 0.5), 0.4)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(stack=np.array([-0.8, 0.12, 0.4]), mop=np.array([0.0, 0.15, 0.6]), virus=np.array([0.6, 2.75, -0.6]))
IMPACTS = [(0.05, 1.0), (wt(1, 'clean'), 1.0), (wt(2, 'scared'), 0.9), (wt(2, 'own'), 0.9), (wt(3, 'bad'), 0.8), (wt(3, 'halitosis'), 1.0), (wt(4, 0), 0.8), (wt(4, 'nobody'), 1.0), (wt(5, 'friends'), 0.8), (wt(6, 'bro'), 1.0), (wt(7, 'sales'), 0.7), (T_EX, 1.0), (wt(7, 'seventy'), 1.0), (wt(8, 'bigger'), 0.9), (wt(8, 'stops'), 0.8), (wt(9, 'kills'), 0.8), (wt(9, 'must'), 0.6), (wt(10, 0), 1.0), (T_BALL, 1.0), (wt(11, 'it'), 0.9), (T_GAV, 1.0), (wt(12, 'admit'), 0.8), (wt(12, 'ten'), 1.0)]
GLITCH = [wt(1, 'clean'), wt(3, 'halitosis'), T_EX, T_BALL, wt(12, 'ten')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def arrows(t): return []
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
