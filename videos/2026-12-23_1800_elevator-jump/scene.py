"""Falling elevator: jumping at the last second won't save you (physics myth, brand TLTY 2i). Sets: fall, speed, jump, timing, doomed, cables, brakes.
The rider is a generic low-poly figure. The car is drawn open at the front. Hidden loop detail: the orange safety brake shoes on the rails
are already in the first shot (they explain the ending in s8)."""
import kit
from kit import *
HERO0 = ((0.0, 1.5, 4.6), (0.0, 1.15, 0.0), 54)
HERO = ((0.35, 1.45, 4.1), (0.0, 1.15, 0.0), 52)
SPEC = [
 (0, None, 'fall', HERO0, HERO),
 (0, 'elevators', 'fall', ((1.6, 2.6, 2.6), (0.0, 1.4, 0.0), 52), ((1.4, 2.4, 2.3), (0.0, 1.3, 0.0), 50)),
 (1, None, 'fall', ((0.0, 3.4, 4.2), (0.0, 1.0, 0.0), 56), ((0.0, 3.1, 3.8), (0.0, 1.0, 0.0), 56)),
 (1, 'second', 'fall', ((-1.2, 1.4, 2.4), (0.0, 1.3, 0.0), 50), ((-1.05, 1.4, 2.1), (0.0, 1.3, 0.0), 48)),
 (2, None, 'speed', ((0.0, 1.4, 5.6), (0.0, 1.4, 0.0), 58), ((0.0, 1.5, 5.0), (0.0, 1.3, 0.0), 58)),
 (2, 'highway', 'speed', ((2.4, 0.4, 3.6), (0.0, 1.6, 0.0), 58), ((2.2, 0.3, 3.2), (0.0, 1.6, 0.0), 56)),
 (3, None, 'jump', ((0.0, 1.6, 4.4), (0.0, 1.3, 0.0), 56), ((0.0, 1.6, 4.0), (0.0, 1.3, 0.0), 56)),
 (3, 'jogging', 'jump', ((0.9, 1.7, 3.9), (0.0, 1.3, 0.3), 54), ((0.8, 1.7, 3.6), (0.0, 1.3, 0.3), 52)),
 (4, None, 'timing', ((0.0, 1.9, 3.4), (0.0, 1.6, 0.0), 52), ((0.0, 1.9, 3.1), (0.0, 1.7, 0.0), 50)),
 (4, 'late', 'timing', ((0.9, 0.8, 2.8), (0.0, 0.7, 0.0), 52), ((0.8, 0.75, 2.5), (0.0, 0.6, 0.0), 50)),
 (5, None, 'doomed', ((0.0, 1.5, 4.0), (0.0, 1.1, 0.0), 56), ((0.0, 1.4, 3.5), (0.0, 1.1, 0.0), 54)),
 (6, None, 'doomed', ((0.25, 1.7, 2.5), (0.05, 1.55, 0.0), 44), ((0.2, 1.7, 2.2), (0.05, 1.6, 0.0), 40)),
 (7, None, 'cables', ((0.0, 2.2, 6.2), (0.0, 2.4, 0.0), 58), ((0.0, 2.3, 5.6), (0.0, 2.6, 0.0), 58)),
 (7, 'several', 'cables', ((1.0, 2.3, 3.4), (0.0, 3.0, 0.0), 54), ((0.9, 2.3, 3.1), (0.0, 3.1, 0.0), 52)),
 (8, None, 'brakes', ((0.0, 2.0, 5.6), (0.0, 1.8, 0.0), 58), ((0.0, 2.0, 5.0), (0.0, 1.6, 0.0), 58)),
 (8, 'brakes', 'brakes', ((1.08, 1.9, 1.7), (0.86, 1.45, -0.2), 48), ((1.06, 1.85, 1.5), (0.86, 1.45, -0.2), 44)),
 (9, None, 'cables', ((0.0, 2.0, 6.0), (0.0, 2.0, 0.0), 58), ((0.0, 2.0, 5.4), (0.0, 2.0, 0.0), 58)),
 (9, 'soyjak', 'cables', ((1.3, 1.6, 3.4), (0.0, 1.6, 0.0), 54), ((1.15, 1.6, 3.0), (0.0, 1.6, 0.0), 52)),
 (10, None, 'fall', ((0.6, 1.6, 5.0), (0.0, 1.15, 0.0), 56), HERO),
 (10, 'hoped', 'fall', HERO, HERO0),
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
STEEL = (0.62, 0.64, 0.68); CAR = (0.75, 0.7, 0.6); WALLC = (0.36, 0.38, 0.42); RAIL = (0.5, 0.52, 0.56); BRAKE = (1.0, 0.5, 0.08)
SHIRT = (0.2, 0.55, 0.85); CONC = (0.45, 0.45, 0.47)
BGS = dict(fall=(0.08, 0.08, 0.12), speed=(0.06, 0.06, 0.1), jump=(0.1, 0.1, 0.16), timing=(0.1, 0.1, 0.16), doomed=(0.18, 0.04, 0.06),
           cables=(0.12, 0.16, 0.22), brakes=(0.12, 0.14, 0.2))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (14.0, 50.0)
T_BALL = wt(7, 'nope'); T_WONT = wt(1, "won't")
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def shaft(r, I, t, v=0.0, y0=0.0):
    """Shaft walls + rails; v = scroll speed (units/s) to fake falling."""
    box(r, I, (0, 3, -1.0), (2.6, 14, 0.1), WALLC, spec=0.2)
    for sx in (-1, 1): box(r, I, (sx*1.3, 3, 0), (0.1, 14, 2.2), WALLC, spec=0.2)
    for sx in (-1, 1): box(r, I, (sx*0.88, 3, -0.2), (0.08, 14, 0.12), RAIL, spec=1.2)
    off = (t*v) % 3.0
    for q in range(-2, 4):
        y = y0 - 1.5 + 3.0*q + off
        box(r, I, (0, y, -0.94), (2.4, 0.06, 0.02), (0.95, 0.8, 0.1), emis=0.5)       # floor mark
        box(r, I, (-0.95, y + 0.45, -0.94), (0.3, 0.3, 0.02), (0.9, 0.9, 0.9), emis=0.4)
def car(r, I, P, t, brake=0.0, light=1.0, cables=0, cable_len=8.0):
    box(r, I, wp(P, (0, 0.03, 0)), (1.5, 0.06, 1.3), (0.35, 0.3, 0.28), spec=0.5)
    box(r, I, wp(P, (0, 2.25, 0)), (1.5, 0.06, 1.3), STEEL, spec=0.8)
    box(r, I, wp(P, (0, 1.14, -0.62)), (1.5, 2.2, 0.05), CAR, spec=0.6)
    for sx in (-1, 1): box(r, I, wp(P, (sx*0.73, 1.14, 0)), (0.05, 2.2, 1.3), CAR, spec=0.6)
    box(r, I, wp(P, (0, 2.2, 0)), (0.5, 0.03, 0.3), (1, 1, 0.85), emis=light)
    box(r, I, wp(P, (0.5, 1.2, -0.58)), (0.12, 0.3, 0.02), (0.2, 0.2, 0.22)); box(r, I, wp(P, (-0.5, 0.95, -0.58)), (0.03, 0.03, 0.5), STEEL, spec=1.3)
    for sx in (-1, 1):
        for y in (0.2, 2.1):
            c = wp(P, (sx*0.86, y, -0.2)); box(r, I, c + np.array([0.0, 0, 0.12 - 0.05*brake]), (0.1, 0.22, 0.06), BRAKE, emis=0.25 + 0.6*brake)
            box(r, I, c - np.array([0.0, 0, 0.12 - 0.05*brake]), (0.1, 0.22, 0.06), BRAKE, emis=0.25 + 0.6*brake)
    for k in range(cables):
        x = -0.25 + 0.5*k/max(1, cables - 1); a = wp(P, (x, 2.28, -0.1)); b = a + np.array([0, cable_len, 0])
        cyl(r, I, a, b, 0.025, (0.75, 0.75, 0.78), spec=1.5)
def rider(r, I, P, t, jump=0.0, jaw=0.0, cheer=False, squash=0.0, lean=0.0, hands=None):
    Q = M(P, T(0, jump, 0), S(1.0 + 0.25*squash, 1.0 - 0.35*squash, 1.0 + 0.25*squash))
    person(r, I, Q, t, coat=SHIRT, legs=(0.2, 0.22, 0.3), hair=(0.25, 0.15, 0.08), jaw=jaw, cheer=cheer, lean=lean, hands=hands)
def arrow(r, I, base, L, col, up=True, w=0.12):
    tip = np.asarray(base) + np.array([0, L if up else -L, 0])
    cyl(r, I, base, tip - np.array([0, 0.3 if up else -0.3, 0]), w*0.45, col, emis=0.5)
    spike(r, I, tip - np.array([0, 0.3 if up else -0.3, 0]), tip, w*1.4, col, emis=0.5)
def snapped(r, I, P, t):
    for k in range(3):
        a = wp(P, (-0.25 + 0.25*k, 2.28, -0.1))
        for q in range(6):
            p0 = a + np.array([0.12*math.sin(t*9 + q + k)*q/6, 0.35*q, 0]); p1 = a + np.array([0.12*math.sin(t*9 + q + 1 + k)*(q + 1)/6, 0.35*(q + 1), 0])
            cyl(r, I, p0, p1, 0.025, (0.75, 0.75, 0.78), spec=1.5)
def fall(r, I, t, s):
    shaft(r, I, t, v=9.0); P = M(T(0, 0, 0)); car(r, I, P, t, light=0.6 + 0.4*abs(math.sin(t*23))); snapped(r, I, P, t)
    j = 0.35 + 0.1*math.sin(t*6) if s in (0, 10) else (0.15 + 0.3*ease((t - st(1))/0.6) if s == 1 else 0.3)
    rider(r, I, M(T(0, 0.06, 0)), t, jump=j, jaw=1.4, cheer=True)
    if s == 1 and t >= T_WONT - 0.05: redx(r, I, (0, 1.4, 0.7), pop(t, T_WONT), 0.6)
def speed(r, I, t, s):
    shaft(r, I, t, v=22.0); P = M(T(0, 0, 0)); car(r, I, P, t, light=0.5 + 0.5*abs(math.sin(t*31))); snapped(r, I, P, t)
    rider(r, I, M(T(0, 0.06, 0)), t, jump=0.25, jaw=1.6, cheer=True)
    if t > wt(2, 'highway') - 0.1:
        u = pop(t, wt(2, 'highway')); arrow(r, I, (0.5, 2.6, 0.9), 2.0*u + 0.01, (0.95, 0.15, 0.1), up=False, w=0.2)
def jump(r, I, t, s):
    shaft(r, I, t, v=12.0); P = M(T(0, 0, 0)); car(r, I, P, t); snapped(r, I, P, t)
    ph = cl((t - wt(3, 'jump'))/0.7)
    rider(r, I, M(T(0, 0.06, 0)), t, jump=0.35*math.sin(math.pi*ph), squash=0.4*max(0, 1 - ph*4), jaw=0.8)
    u = pop(t, st(3) + 0.1); arrow(r, I, (-0.5, 2.6, 0.9), 2.2*u + 0.01, (0.95, 0.15, 0.1), up=False, w=0.22)
    if t > wt(3, 'jogging') - 0.1:
        v = pop(t, wt(3, 'jogging')); arrow(r, I, (0.55, 0.9, 0.9), 0.55*v + 0.01, (0.2, 0.9, 0.35), up=True, w=0.16)
def timing(r, I, t, s):
    shaft(r, I, t, v=10.0); P = M(T(0, 0, 0)); car(r, I, P, t); snapped(r, I, P, t)
    tc = wt(4, 'ceiling'); tl = wt(4, 'late')
    if t < tl - 0.06:
        u = ease((t - st(4))/0.45); bonk = t > tc
        rider(r, I, M(T(0, 0.06, 0)), t, jump=0.4*u, jaw=1.5 if bonk else 0.6, squash=0.25*pop(t, tc, 0.15) if bonk else 0.0, cheer=True)
    else:
        rider(r, I, M(T(0, 0.06, 0)), t, squash=0.5*min(1, (t - wt(4, 'floor'))/0.12) if t > wt(4, 'floor') else 0.0, jaw=1.5)
def doomed(r, I, t, s):
    shaft(r, I, t, v=14.0); P = M(T(0, 0, 0)); car(r, I, P, t, light=0.4 + 0.6*abs(math.sin(t*17))); snapped(r, I, P, t)
    rider(r, I, M(T(0.05, 0.06, 0)), t, jaw=1.3 if s == 6 else 1.0, hands=[(-0.3, 1.75, 0.3), (0.4, 1.75, 0.3)])
def cables(r, I, t, s):
    shaft(r, I, t, v=0.0); P = M(T(0, 0, 0))
    n = 1 + int(5*ease((t - wt(7, 'several') + 0.1)/0.5)) if s == 7 else 6
    car(r, I, P, t, cables=n); rider(r, I, M(T(0, 0.06, 0)), t, jaw=0.4 if s == 7 else 1.2, cheer=s == 9)
    box(r, I, (0, 7.3, -0.2), (1.2, 0.4, 0.4), (0.3, 0.3, 0.32))
def brakes(r, I, t, s):
    shaft(r, I, t, v=0.0); tsn = wt(8, 'snap'); tg = wt(8, 'grab')
    drop = 0.0 if t < tsn else (0.6*ease((t - tsn)/(tg - tsn + 0.01)) if t < tg else 0.6 + 0.05*math.exp(-(t - tg)*8)*math.sin((t - tg)*40))
    P = M(T(0, -drop, 0)); b = ss(tg - 0.05, tg + 0.1, t)
    if t < tsn: car(r, I, P, t, cables=6)
    else: car(r, I, P, t, brake=b); snapped(r, I, P, t)
    rider(r, I, M(T(0, 0.06 - drop, 0)), t, jaw=1.4 if t > tsn else 0.4, squash=0.2*pop(t, tg, 0.15) if t > tg else 0.0)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('fall', 'speed', 'jump', 'timing', 'doomed'):
        v = 2.5 if s_ == 'speed' else 1.3
        for j in range(70): a = RNG[3300 + j]; u = (t*v + a[0]) % 1; out.append([(a[1] - .5)*2.4, -1.5 + 6*u, -0.6 + 1.6*a[2], 0.015, 0.8, 0.85, 1.0])   # streaks
    burst(out, t, T_WONT, (0, 1.4, 0.6), 3600, 110, (0.95, 0.2, 0.15))
    burst(out, t, wt(4, 'ceiling'), (0, 2.2, 0.2), 3500, 60, (1.0, 1.0, 0.6), sp=1.5, r=0.04)
    burst(out, t, wt(4, 'floor'), (0, 0.1, 0.2), 3550, 80, (1.0, 0.8, 0.4), sp=1.8, r=0.05)
    burst(out, t, T_BALL, (0, 2.6, 0.3), 3700, 130, (0.3, 1.0, 0.5))
    if s_ == 'brakes':
        tg = wt(8, 'grab'); u = t - tg
        if 0 < u < 0.9:
            for sx in (-1, 1):
                for j in range(60):
                    a = RNG[3100 + j + (sx > 0)*60]; q = (u*2.5 + a[0]) % 1
                    out.append([sx*0.86 + sx*0.8*q*a[1], 1.5 - 0.3 + 0.6*a[2] - 1.5*q*q, -0.05 + 0.6*q*(a[3] - .3), 0.025*(1 - q), 1.0, 0.7, 0.2])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(cables=np.array([0.0, 3.8, -0.1]), brake=np.array([0.86, 1.5, -0.1]), rider=np.array([0.0, 1.9, 0.0]),
                            ceiling=np.array([0.0, 2.25, 0.3]), rail=np.array([0.88, 2.4, -0.2]))
IMPACTS = [(0.05, 1.0), (T_WONT, 1.0), (wt(2, 'highway'), 1.0), (wt(3, 'jogging'), 0.7), (wt(4, 'ceiling'), 1.0), (wt(4, 'floor'), 1.0),
           (wt(5, 'doomed'), 0.8), (wt(6, 0), 1.0), (T_BALL, 1.0), (wt(8, 'snap'), 0.9), (wt(8, 'grab'), 1.0), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [T_WONT, wt(4, 'floor'), T_BALL]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()[f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
