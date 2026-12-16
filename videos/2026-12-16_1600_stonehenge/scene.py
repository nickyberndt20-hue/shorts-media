"""Who built Stonehenge? (guess-first, brand TLTY 2i). Sets: magic, druids, abc, scribe, survey, timeline, haul, map, sunset."""
import kit
from kit import *
HERO0 = ((0.0, 1.3, 4.4), (0.0, 1.75, 0.0), 52)
HERO = ((0.35, 1.4, 5.3), (0.0, 1.75, 0.0), 54)
SPEC = [
 (0, None, 'magic', HERO0, HERO),
 (1, None, 'magic', ((-1.6, 1.2, 4.3), (0.0, 1.7, 0.0), 52), ((-1.4, 1.2, 3.8), (0.0, 1.7, 0.0), 50)),
 (1, 'wizard', 'magic', ((0.5, 1.5, 2.9), (0.05, 1.6, 0.6), 48), ((0.4, 1.5, 2.5), (0.05, 1.6, 0.6), 46)),
 (2, None, 'druids', ((0.8, 1.6, 5.2), (0.0, 1.45, 0.0), 52), ((0.6, 1.5, 4.5), (0.0, 1.45, 0.0), 50)),
 (3, None, 'abc', ((-0.95, 1.6, 3.4), (-0.95, 1.55, 0.0), 48), ((-0.95, 1.6, 3.2), (-0.95, 1.55, 0.0), 48)),
 (3, 'b', 'abc', ((0.0, 1.6, 3.4), (0.0, 1.55, 0.0), 48), ((0.0, 1.6, 3.2), (0.0, 1.55, 0.0), 48)),
 (3, 'c', 'abc', ((0.95, 1.6, 3.4), (0.95, 1.55, 0.0), 48), ((0.95, 1.6, 3.2), (0.95, 1.55, 0.0), 48)),
 (3, 'guess', 'abc', ((0.0, 1.9, 5.9), (0.0, 1.45, 0.0), 52), ((0.0, 1.8, 5.2), (0.0, 1.45, 0.0), 50)),
 (4, None, 'scribe', ((0.8, 1.7, 3.9), (0.0, 1.35, 0.0), 50), ((0.6, 1.65, 3.5), (0.0, 1.35, 0.0), 48)),
 (4, 'writer', 'scribe', ((-0.9, 1.9, 2.8), (0.0, 1.25, 0.2), 48), ((-0.8, 1.8, 2.5), (0.0, 1.25, 0.2), 46)),
 (4, 'merlin', 'magic', ((0.0, 0.9, 3.9), (0.0, 1.9, 0.0), 54), ((0.0, 0.9, 3.5), (0.0, 1.9, 0.0), 54)),
 (5, None, 'scribe', ((-0.7, 1.5, 3.6), (0.0, 1.5, 0.0), 52), ((-0.5, 1.5, 3.1), (0.0, 1.5, 0.0), 50)),
 (5, 'called', 'scribe', ((0.5, 1.4, 2.5), (0.0, 1.5, 0.0), 48), ((0.4, 1.4, 2.2), (0.0, 1.5, 0.0), 46)),
 (6, None, 'survey', ((1.0, 1.7, 5.0), (0.0, 1.45, 0.0), 52), ((0.8, 1.6, 4.4), (0.0, 1.45, 0.0), 50)),
 (6, 'scholars', 'survey', ((-0.8, 1.5, 3.6), (0.0, 1.4, 0.4), 48), ((-0.7, 1.5, 3.2), (0.0, 1.4, 0.4), 46)),
 (7, None, 'druids', ((-0.8, 1.5, 3.9), (0.0, 1.45, 0.3), 50), ((-0.7, 1.5, 3.4), (0.0, 1.45, 0.3), 48)),
 (7, 'old', 'druids', ((0.0, 0.8, 5.0), (0.0, 1.9, 0.0), 54), ((0.0, 0.8, 4.5), (0.0, 1.9, 0.0), 54)),
 (8, None, 'druids', ((0.15, 1.5, 2.6), (0.0, 1.5, 0.8), 44), ((0.15, 1.5, 2.2), (0.0, 1.5, 0.8), 40)),
 (9, None, 'timeline', ((-1.35, 1.3, 3.2), (-1.35, 1.2, 0.0), 50), ((-1.2, 1.3, 3.4), (-1.2, 1.2, 0.0), 50)),
 (9, 'two', 'timeline', ((0.3, 1.8, 6.6), (0.0, 1.3, 0.0), 52), ((0.1, 1.7, 5.9), (0.0, 1.3, 0.0), 52)),
 (10, None, 'abc', ((0.95, 1.5, 3.6), (0.95, 1.6, 0.0), 50), ((0.95, 1.5, 3.0), (0.95, 1.6, 0.0), 48)),
 (10, 'stone', 'haul', ((4.4, 1.9, 3.6), (0.4, 1.05, 0.1), 52), ((4.1, 1.8, 3.2), (0.4, 1.05, 0.1), 50)),
 (10, 'dragged', 'haul', ((3.2, 1.0, 5.6), (0.35, 1.15, 0.0), 54), ((2.8, 1.0, 5.0), (0.35, 1.15, 0.0), 54)),
 (11, None, 'map', ((0.0, 5.6, 4.6), (0.0, 0.0, 0.1), 50), ((0.0, 5.4, 4.2), (0.0, 0.0, 0.0), 50)),
 (12, None, 'sunset', ((0.5, 1.2, 5.4), (0.0, 1.6, 0.0), 52), ((0.3, 1.2, 4.6), (0.0, 1.6, 0.0), 50)),
 (12, 'sunset', 'sunset', ((0.0, 1.3, 3.9), (0.0, 1.6, 0.0), 50), ((0.0, 1.35, 3.2), (0.0, 1.6, 0.0), 48)),
 (13, None, 'magic', ((0.0, 1.5, 5.5), (0.0, 1.6, 0.0), 54), ((0.0, 1.5, 5.1), (0.0, 1.6, 0.0), 54)),
 (13, 'chad', 'magic', ((1.6, 1.5, 4.9), (0.0, 1.6, 0.0), 54), ((1.5, 1.5, 4.6), (0.0, 1.6, 0.0), 54)),
 (13, 'soyjak', 'magic', ((-1.6, 1.5, 4.9), (0.0, 1.6, 0.0), 54), ((-1.5, 1.5, 4.6), (0.0, 1.6, 0.0), 54)),
 (14, None, 'magic', ((-0.3, 1.4, 5.5), (0.0, 1.75, 0.0), 54), ((-0.1, 1.4, 5.4), (0.0, 1.75, 0.0), 54)),
 (14, 'hoped', 'magic', HERO, HERO0),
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
T_BALL = wt(9, 'nope'); T_C = wt(10, 'c')
BGS = dict(magic=(0.2, 0.12, 0.36), druids=(0.75, 0.5, 0.42), abc=(0.12, 0.14, 0.26), scribe=(0.2, 0.13, 0.09), survey=(0.5, 0.68, 0.86), timeline=(0.16, 0.2, 0.34), haul=(0.52, 0.7, 0.86), map=(0.2, 0.42, 0.62), sunset=(0.98, 0.5, 0.22))
SH = dict(timeline=10.0, haul=8.0, magic=8.0, druids=8.0, survey=8.0, sunset=8.0)
FOG = (18.0, 70.0)
STONE = (0.58, 0.58, 0.56); ROBE = (0.94, 0.93, 0.88); PURP = (0.36, 0.16, 0.6); GRASS = (0.34, 0.5, 0.24); FUR = (0.5, 0.33, 0.18)
def build(r): kit.build(r)
def stone(r, I, m, s, j=0, **kw):
    c = mix(STONE, (0.45, 0.46, 0.44), RNG[j][0]*0.8); I.append(it(r, 'rb', M(m, S(s[0]/2, s[1]/2, s[2]/2)), c, spec=0.12, **kw))
def tril(r, I, m, w=1.5, h=2.2, j=0, lift=0.0, wob=0.0):
    for sx in (-1, 1): stone(r, I, M(m, T(sx*w/2, h/2 - 0.05, 0), RZ(sx*0.02)), (0.62, h, 0.5), j + (sx > 0))
    stone(r, I, M(m, T(0, h + 0.18 + lift, 0), RZ(wob)), (w + 0.75, 0.44, 0.56), j + 2)
def henge(r, I, t, R_=3.4, cz=-1.6, n=9, centre=True, col=GRASS, skip=()):
    I.append(it(r, 'box', M(T(0, -0.1, 0), S(60, 0.2, 60)), col, spec=0.02))
    for q in range(n):
        a = math.pi*(q + 0.5)/n + math.pi; x, z = R_*math.cos(a), cz + R_*0.75*math.sin(a) + 1.0
        if q in skip: continue
        if q in (6,): stone(r, I, M(T(x, 0.2, z + .4), RY(0.6)), (1.6, 0.45, 0.6), q); continue
        stone(r, I, M(T(x, 0.95, z), RY(-a + math.pi/2)), (0.62, 2.0, 0.42), q*3)
        if q < n - 1 and q not in (3, 5) and q + 1 not in skip: a2 = a + math.pi/n/1; am = (a + a2)/2; stone(r, I, M(T(R_*math.cos(am), 2.1, cz + R_*0.75*math.sin(am) + 1.0), RY(-am + math.pi/2)), (1.45, 0.34, 0.46), q*3 + 1)
    if centre: tril(r, I, T(0, 0, cz + 0.3), j=40)
def staff(r, I, p, gl=None):
    cyl(r, I, p - np.array([0, 1.25, 0]), p + np.array([0, 0.75, 0]), 0.035, WOOD)
    if gl is not None: sph(r, I, p + np.array([0, 0.85, 0]), 0.12, gl, emis=1.0)
def wizard(r, I, Pm, t, up=True, s=1.0):
    P = M(Pm, S(s)); hd = wp(P, (0.5, 1.75 + 0.1*math.sin(t*5), 0.3)) if up else wp(P, (0.48, 1.25, 0.3))
    person(r, I, P, t, coat=PURP, hair=WHITE, beard=WHITE, skirt=True, jaw=0.6, lean=-0.15, hands=[wp(P, (-0.6, 1.9 + 0.12*math.sin(t*7), 0.25)) if up else None, hd])
    I.append(it(r, 'cyl', M(P, T(0, 1.76, 0), S(0.32, 0.03, 0.32)), PURP)); tip = wp(P, (0.1, 2.45, -0.08)); I.append(it(r, 'cone', M(seg(tip, wp(P, (0, 1.78, 0)), 1.0), S(0.2*s, 1, 0.2*s)), PURP))
    for q in range(3): sph(r, I, wp(P, (0.1*math.cos(q*2.1), 1.88 + 0.13*q, 0.17 - 0.045*q)), 0.03, GOLD, emis=0.8)
    staff(r, I, hd, (0.7, 0.5, 1.0))
def druid(r, I, Pm, t, s=1.0, seed=0, jaw=0.0, up=False):
    P = M(Pm, S(s)); hd = wp(P, (0.45, 1.5 if up else 1.2, 0.3)); person(r, I, P, t, coat=ROBE, hair=ROBE, beard=(0.7, 0.68, 0.64), skirt=True, jaw=jaw, lean=-0.25*jaw, hands=[wp(P, (-0.5, 1.95, 0.2)) if up else None, hd], seed=seed)
    I.append(it(r, 'sph', M(P, T(0, 1.7, -0.06), S(0.215, 0.23, 0.2)), ROBE)); staff(r, I, hd)
    for q in range(5): sph(r, I, wp(P, (0.19*math.cos(q*.63 + .3), 1.82, 0.02 + 0.17*math.sin(q*.63 + .3))), 0.04, GREEN)
def farmer(r, I, Pm, t, s=1.0, seed=0, hands=None, **kw):
    person(r, I, M(Pm, S(s)), t, coat=[FUR, (0.62, 0.45, 0.28), (0.4, 0.3, 0.22)][seed % 3], legs=(0.66, 0.5, 0.36), hair=[(0.25, 0.14, 0.08), (0.5, 0.28, 0.12)][seed % 2], beard=[(0.3, 0.17, 0.09), (0.5, 0.28, 0.12), None][seed % 3], hands=hands, seed=seed, **kw)
def magic(r, I, t, s):
    henge(r, I, t, centre=False, col=(0.24, 0.34, 0.3)); sph(r, I, (-2.6, 6.0, -12), 1.1, (0.95, 0.93, 1.0), emis=1.0, noshadow=True)
    b = 0.16*math.sin(t*3.2)
    for q, (x, y, z, w, h, rz) in enumerate([(-1.45, 2.15, -0.5, 0.6, 1.9, 0.35), (1.5, 2.35, -0.6, 0.6, 1.9, -0.3), (0.0, 3.35, -0.5, 2.2, 0.5, 0.08), (-2.3, 3.4, -2.4, 0.6, 1.6, 0.8), (2.4, 3.7, -2.6, 1.6, 0.45, -0.5)]):
        m = M(T(x, y + b*(1 if q % 2 else -1) , z), RZ(rz + 0.15*math.sin(t*2.4 + q)), RY(0.4*math.sin(t*1.5 + q))); stone(r, I, m, (w, h, 0.5), 60 + q)
        for k in range(3): a = t*3 + k*2.1 + q; sph(r, I, (x + 0.75*math.cos(a), y + 0.5*math.sin(a*1.3), z + 0.5*math.sin(a)), 0.05, (0.75, 0.5, 1.0), emis=1.0)
    wizard(r, I, T(0.0, 0, 0.45), t)
def druids(r, I, t, s):
    henge(r, I, t); sph(r, I, (2.5, 3.4, -14), 1.5, (1, 0.75, 0.4), emis=1.0, noshadow=True)
    for q, (x, z, a) in enumerate([(0.0, 0.6, 0.0), (-1.05, 0.1, 0.4), (1.1, 0.0, -0.4), (-1.9, -0.6, 0.7), (1.95, -0.7, -0.7)]): druid(r, I, M(T(x, 0.04*abs(math.sin(t*5 + q)), z), RY(a)), t, seed=q, up=q == 0, jaw=1.0 if s == 8 else 0.5*abs(math.sin(t*6 + q)))
def abc(r, I, t, s):
    room(r, I, (0.2, 0.22, 0.42), (0.18, 0.18, 0.3)); cols = [PURP, (0.8, 0.76, 0.62), (0.55, 0.36, 0.18)]
    tp = en(3); act = None
    if s == 10: act = 2
    elif t > wt(3, 'guess'): act = int((t - wt(3, 'guess'))/0.2) % 3
    else: act = 0 if t < wt(3, 'b') - 0.06 else (1 if t < wt(3, 'c') - 0.06 else 2)
    for q, x in enumerate((-0.95, 0.0, 0.95)):
        on = q == act; I.append(it(r, 'cyl', M(T(x, 0, 0), S(0.44, 0.5, 0.44)), GOLD if on else cols[q], emis=0.35 if on else 0.0, spec=0.8)); box(r, I, (x, 2.6, -2.95), (0.86, 4.2, 0.05), mix(cols[q], (1, 1, 1), 0.25 if on else 0.0), emis=0.4 if on else 0.05)
        if on: I.append(it(r, 'cone', M(T(x, 4.6, 0), S(0.6, -4.2, 0.6)), (1, 0.95, 0.7), alpha=0.16, emis=1.0, order=2))
        Pm = M(T(x, 0.5 + (0.1*abs(math.sin(t*9)) if on else 0), 0), S(0.82))
        if q == 0: wizard(r, I, Pm, t, up=False)
        if q == 1: druid(r, I, Pm, t)
        if q == 2:
            hd = [wp(Pm, (-0.35, 1.2, 0.35)), wp(Pm, (0.35, 1.2 + (0.8 if s == 10 else 0), 0.35))]; farmer(r, I, Pm, t, hands=hd, jaw=0.8*(s == 10))
            for k in range(3): I.append(it(r, 'ring', M(T(*(hd[0] + np.array([0, -0.12 - 0.02*k, 0.05*k]))), S(0.2, 0.25, 1.0)), (0.8, 0.65, 0.38)))
def scribe(r, I, t, s):
    room(r, I, (0.42, 0.32, 0.24), (0.3, 0.2, 0.13)); box(r, I, (0, 2.9, -2.95), (1.2, 1.9, 0.05), (0.95, 0.85, 0.5), emis=0.7)
    for x in (-0.3, 0.3): box(r, I, (x, 2.9, -2.9), (0.05, 1.9, 0.05), DKWOOD)
    box(r, I, (0, 0.5, 0.45), (2.4, 1.0, 1.0), DKWOOD); P0 = M(T(0, 0.1, -0.45)); q_ = np.array([0.28 + 0.1*math.sin(t*13), 1.32 + 0.03*math.sin(t*29), 0.42])
    person(r, I, P0, t, coat=(0.36, 0.24, 0.15), hair=(0.4, 0.25, 0.14), hands=[wp(P0, (-0.45, 1.05, 0.8)), q_], jaw=0.7 if s == 5 else 0.2, lean=0.12); I.append(it(r, 'sph', M(P0, T(0, 1.79, -0.02), S(0.09, 0.05, 0.09)), SKIN))
    cyl(r, I, q_ - np.array([0.06, 0.22, 0]), q_ + np.array([0.12, 0.5, 0.0]), 0.02, WHITE); box(r, I, q_ + np.array([0.14, 0.5, 0]), (0.14, 0.42, 0.02), WHITE, rot=RZ(-0.25))
    for sx in (-1, 1): box(r, I, (sx*0.42, 1.07, 0.5), (0.82, 0.08, 0.72), (0.96, 0.92, 0.8), rot=RZ(sx*0.1)); [box(r, I, (sx*0.42, 1.125 + 0.0, 0.3 + 0.1*k), (0.6, 0.012, 0.03), (0.3, 0.2, 0.15), rot=RZ(sx*0.1)) for k in range(5)]
    cyl(r, I, (-1.0, 1.0, 0.3), (-1.0, 1.4, 0.3), 0.07, CREAM); sph(r, I, (-1.0, 1.48 + 0.02*math.sin(t*20), 0.3), (0.05, 0.09, 0.05), (1, 0.7, 0.2), emis=1.0)
    if s == 5:    # mini stones + stars fly out of the book
        for j in range(16):
            a = RNG[100 + j]; u = (t*0.6 + a[0]) % 1; th = a[1]*6.283; m = M(T(0.2 + 1.7*u*math.cos(th), 1.1 + 2.4*u, 0.5 + 0.5*u*math.sin(th)), RZ(t*3 + j), S(0.25 + u*0.6))
            if j % 2: stone(r, I, m, (0.3, 0.75, 0.25), j)
            else: I.append(it(r, 'sph', M(m, S(0.16)), (0.75, 0.5, 1.0), emis=0.7)) if j % 4 else box(r, I, (0.2 + 1.7*u*math.cos(th), 1.1 + 2.4*u, 0.5), (0.22, 0.3, 0.02), (0.96, 0.92, 0.8), rot=RZ(t*2 + j))
def survey(r, I, t, s):
    henge(r, I, t); 
    for q in range(5): sph(r, I, (-6 + 3*q + 0.2*t, 6 + (q % 2), -14), (1.6, 0.5, 0.6), WHITE, emis=0.8, noshadow=True)
    for q, (x, z, a) in enumerate([(-0.75, 0.6, 0.6), (0.8, 0.4, -0.6)]):
        P = M(T(x, 0, z), RY(a)); hd = wp(P, (0.45, 1.5 + 0.1*math.sin(t*6 + q), 0.4)); person(r, I, P, t, coat=[(0.16, 0.2, 0.36), (0.45, 0.12, 0.14)][q], legs=(0.85, 0.82, 0.75), hair=(0.45, 0.28, 0.15), hands=[None, hd], jaw=0.7*abs(math.sin(t*8 + q)), hat='bowler', hatcol=(0.1, 0.1, 0.1)); box(r, I, wp(P, (0, 1.42, 0.14)), (0.34, 0.12, 0.2), WHITE, rot=RY(a))
        if q == 0: cyl(r, I, hd - np.array([0, 1.4, 0]), hd + np.array([0, 0.9, 0]), 0.04, GOLD); [box(r, I, hd + np.array([0, -1.2 + 0.35*k, 0]), (0.1, 0.05, 0.1), RED) for k in range(6)]
        else: box(r, I, hd + np.array([-0.1, -0.4, 0.1]), (0.6, 0.45, 0.03), (0.96, 0.92, 0.8), rot=RY(a*.5)); box(r, I, hd + np.array([-0.1, -0.33, 0.13]), (0.4, 0.08, 0.03), STONE, rot=RY(a*.5)); [box(r, I, hd + np.array([-0.1 + k, -0.46, 0.13 + (-k)*0.3]), (0.08, 0.2, 0.03), STONE) for k in (-0.13, 0.13)]
def timeline(r, I, t, s):
    room(r, I, (0.24, 0.3, 0.5), (0.2, 0.24, 0.36), w=24, z=-3.0); u = ss(wt(9, 'two') - 0.1, wt(9, 'years') + 0.2, t)
    box(r, I, (0, 0.06, 0.9), (3.6, 0.1, 0.22), WHITE); box(r, I, (-1.35 + 1.35*u, 0.1, 0.9), (2.7*u + 0.02, 0.12, 0.3), RED, emis=0.5)
    for k in range(11): box(r, I, (-1.35 + 0.27*k, 0.16, 0.9), (0.05, 0.2, 0.34), GOLD)
    I.append(it(r, 'cyl', M(T(-1.35, 0, -0.3), S(0.85, 0.15, 0.9)), GRASS)); tril(r, I, M(T(-1.35, 0.15, -0.3), S(0.62)), j=40)
    I.append(it(r, 'cyl', M(T(1.35, 0, -0.3), S(0.65, 0.15, 0.9)), GRASS)); druid(r, I, M(T(1.35, 0.15 + 0.06*abs(math.sin(t*8)), -0.1), RY(-0.5)), t, s=1.0, jaw=0.9)
    for k in range(5): x = -1.0 + 0.5*k; I.append(it(r, 'cyl', M(T(x, 2.3 + 0.12*math.sin(t*5 + k), -2.7), RX(math.pi/2), S(0.2, 0.06, 0.2)), WHITE, emis=0.3)); a = -t*(9 + k); cyl(r, I, (x, 2.3 + 0.12*math.sin(t*5 + k), -2.6), (x + 0.15*math.cos(a), 2.3 + 0.12*math.sin(t*5 + k) + 0.15*math.sin(a), -2.6), 0.015, BLACK)
def haul(r, I, t, s):
    I.append(it(r, 'box', M(T(0, -0.1, 0), S(60, 0.2, 60)), GRASS, spec=0.02)); box(r, I, (0, 0.01, 0.1), (30, 0.04, 1.7), (0.55, 0.42, 0.28)); mv = (t*0.9) % 0.6; jk = 0.03*math.sin(t*12)
    for q in range(6): x = -7 + 2.8*q; sph(r, I, (x, -0.6, -8), (2.6, 2.2, 1.5), (0.28, 0.44, 0.22))
    stone(r, I, M(T(-0.75 + jk, 0.95, 0.1), RZ(0.03*math.sin(t*9))), (2.5, 1.05, 1.0), 70)
    for z in (-0.3, 0.5): box(r, I, (-0.7 + jk, 0.36, z), (3.0, 0.14, 0.16), WOOD)
    for q in range(8): x = -2.4 + 0.6*q + (0.6 - mv); I.append(it(r, 'cyl', M(T(x, 0.16, -0.65), RX(math.pi/2), RY(t*6), S(0.14, 1.5, 0.14)), DKWOOD))
    for q in range(6):
        x = 1.15 + 0.5*(q//2) ; z = -0.4 + 0.95*(q % 2); P = M(T(x, 0.06*abs(math.sin(t*6 + q)), z), RY(math.pi/2), RX(0.28)); h0 = np.array([x - 0.12, 0.95, z + 0.12]); h1 = np.array([x + 0.28, 1.0, z + 0.12])
        farmer(r, I, P, t, s=0.85, seed=q, hands=[h0, h1], jaw=0.8*abs(math.sin(t*6 + q)))
    for z in (-0.28, 0.67): cyl(r, I, (0.4, 0.75, z*0.8), (2.9, 1.0, z), 0.035, (0.8, 0.65, 0.38))
    for q in range(2): P = M(T(-2.35, 0, -0.2 + 0.7*q), RY(math.pi/2), RX(0.35)); farmer(r, I, P, t, s=0.85, seed=q + 4, hands=[np.array([-1.95, 1.1, -0.35 + 0.7*q]), np.array([-1.95, 1.1, -0.05 + 0.7*q])], jaw=0.5)
def map_(r, I, t, s):
    box(r, I, (0, -0.2, 0), (30, 0.2, 30), (0.16, 0.42, 0.66), spec=1.2, shin=60.0)
    P = [(-0.25, -2.35, 0.75, 0.6), (-0.05, -1.85, 0.8, 0.6), (-0.2, -1.4, 0.95, 0.6), (-0.1, -0.95, 0.75, 0.6), (0.1, -0.5, 0.75, 0.6), (0.2, -0.05, 0.9, 0.6), (0.25, 0.4, 1.05, 0.6), (-0.55, 0.65, 0.8, 0.5), (0.35, 0.85, 1.5, 0.6), (-0.5, 1.05, 0.85, 0.45), (0.25, 1.3, 1.65, 0.55), (-0.55, 1.65, 0.95, 0.35), (-1.0, 1.85, 0.5, 0.25)]
    for q, (x, z, w, d) in enumerate(P): I.append(it(r, 'rb', M(T(x, 0.0, z), RY(0.15*math.sin(q*2)), S(w*0.62, 0.13, d*0.62)), mix((0.36, 0.58, 0.28), (0.5, 0.62, 0.3), RNG[q][2]), spec=0.1))
    a, b = np.array([0.0, 0.2, -2.4]), np.array([0.25, 0.2, 1.25]); u = ease((t - SHOT_T[NAMES.index('s11a')] - 0.1)/1.35)
    for k in range(18):
        v = k/17
        if v <= u: p = lerp(a, b, v) + np.array([0.25*math.sin(v*3.14), 0, 0]); box(r, I, p, (0.09, 0.03, 0.12), RED, emis=0.7)
    p = lerp(a, b, u) + np.array([0.25*math.sin(u*3.14), 0.3 + 0.12*abs(math.sin(t*9)), 0]); stone(r, I, M(T(*p), RY(0.4), RX(0.3)), (0.75, 0.32, 0.36), 71)
    for q in range(5): x = 0.25 + 0.34*math.cos(q*1.256); z = 1.3 + 0.34*math.sin(q*1.256); stone(r, I, T(x, 0.35, z), (0.14, 0.42, 0.12), q)
    cyl(r, I, (0.0, 0.1, -2.5), (0.0, 1.1, -2.6), 0.025, WHITE); box(r, I, (0.32, 0.92, -2.6), (0.62, 0.38, 0.03), (0.1, 0.3, 0.75)); [box(r, I, (0.32, 0.92, -2.58), (0.7, 0.07, 0.02), WHITE, rot=RZ(sx*0.55)) for sx in (-1, 1)]
def sunset(r, I, t, s):
    henge(r, I, t, centre=False, n=9, col=(0.5, 0.42, 0.36), skip=(3, 4, 5)); tril(r, I, T(0, 0, -0.6), w=1.6, h=2.4, j=40)
    u = ss(SHOT_T[NAMES.index('s12a')], en(12), t); sph(r, I, (0, 2.5 - 1.1*u, -16), 2.3, (1.0, 0.86, 0.35), emis=1.0, noshadow=True)
    for q in range(40): a = RNG[300 + q]; sph(r, I, ((a[0] - .5)*7, 0.02, 2 - 5*a[1]), (0.25, 0.03, 0.18), (0.95, 0.9, 0.9))
    for q, x in enumerate((-1.5, 1.5)): farmer(r, I, M(T(x, 0, 0.5), RY(math.pi - 0.5*(1 if x > 0 else -1))), t, s=0.9, seed=q, cheer=True)
globals()['map'] = map_
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; globals()[SETOF[n]](r, I, t, SOF[n]); return I
def particles(t):
    n = shot_of(t)[1]; s = SOF[n]; out = []; st_ = SETOF[n]
    if st_ == 'magic':
        for j in range(110): a = RNG[1500 + j]; u = (t*(0.5 + 0.4*a[0]) + a[1]) % 1; th = a[2]*6.283 + t*2; R_ = 0.7 + 1.6*a[3]; out.append([R_*math.cos(th), 0.1 + 3.8*u, -0.3 + 0.8*R_*math.sin(th), 0.035*math.sin(math.pi*u) + .003, 0.8, 0.6 + 0.3*a[4], 1.0])
    if st_ == 'haul':
        for j in range(60): a = RNG[1600 + j]; u = (t*1.1 + a[0]) % 1; out.append([-2.4 + 4*a[1] - u, 0.1 + 0.5*u, 0.9*(a[2] - .3), 0.07*math.sin(math.pi*u) + .004, 0.75, 0.62, 0.45])
    if st_ == 'sunset':
        for j in range(80): a = RNG[1700 + j]; u = (t*0.22 + a[0]) % 1; out.append([(a[1] - .5)*6 + 0.2*math.sin(t + j), 4*(1 - u), -2 + 4*a[2], 0.022, 1, 1, 1])
    if st_ == 'druids':
        for j in range(50): a = RNG[1800 + j]; u = (t*0.3 + a[0]) % 1; out.append([(a[1] - .5)*6, 0.1 + 1.0*u, -2 + 3*a[2], 0.05*math.sin(math.pi*u) + .004, 0.95, 0.88, 0.8])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(hat=np.array([0.05, 2.1, 0.5]), robe=np.array([0.0, 1.0, 0.8]))
IMPACTS = [(0.05, 1.0), (wt(1, 'wizard'), 1.0), (wt(2, 'druids'), 0.8), (wt(3, 'a'), 0.6), (wt(3, 'b'), 0.6), (wt(3, 'c'), 0.6), (wt(3, 'guess'), 0.8), (wt(4, 'writer'), 0.6), (wt(4, 'merlin'), 1.0), (wt(5, 'bro'), 0.8),
  (wt(6, 'scholars'), 0.7), (wt(7, 'old'), 0.6), (wt(8, 0), 1.0), (T_BALL, 1.0), (wt(9, 'two'), 0.9), (T_C, 1.0), (wt(10, 'dragged'), 0.9), (wt(11, 'scotland'), 0.9), (wt(12, 'sunset'), 0.7)]
GLITCH = [wt(1, 'wizard'), wt(4, 'merlin'), T_BALL, T_C]
def arrows(t): return []
GLITCH = sorted(GLITCH); IMPACTS = sorted(IMPACTS)
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
