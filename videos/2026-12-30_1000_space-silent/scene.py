"""Movies lied to you about space explosions: space is silent (no air to carry sound), but the space station inside is loud (physics myth, brand TLTY 2i).
Sets: space (starfield, low-poly ship blowing up, silent: sound rings die instantly), cinema (screen + huge speakers, audience),
air (speaker cone pushing a row of air balls = sound wave; vacuum version: only 3 lonely balls, wave dies),
station (space station corridor: fans spinning, astronaut with ear muffs).
Hidden loop detail: in the first shot a red ✕ sits on the little sound rings around the blast; sentence 4 explains why they die."""
import kit
from kit import *
K0 = ((3.2, 2.2, 6.4), (0.0, 1.6, 0.0), 54)
K1 = ((2.8, 2.0, 5.6), (0.0, 1.6, 0.0), 52)
SPEC = [
 (0, None, 'space', K0, K1),
 (0, 'about', 'space', ((-1.6, 2.4, 4.2), (0.0, 1.7, 0.0), 50), ((-1.4, 2.3, 3.7), (0.0, 1.7, 0.0), 48)),
 (1, None, 'space', ((4.2, 1.2, 4.6), (0.0, 1.6, 0.0), 54), ((3.8, 1.3, 4.1), (0.0, 1.6, 0.0), 52)),
 (1, 'silent', 'space', ((2.2, 2.0, 4.4), (0.0, 1.6, 0.0), 50), ((2.0, 1.9, 4.0), (0.0, 1.6, 0.0), 48)),
 (2, None, 'cinema', ((0.0, 1.8, 4.6), (0.0, 1.9, -2.0), 56), ((0.0, 1.7, 4.0), (0.0, 1.9, -2.0), 54)),
 (2, 'booms', 'cinema', ((-2.2, 1.5, 1.2), (-2.0, 1.6, -2.0), 50), ((-2.1, 1.5, 0.9), (-2.0, 1.6, -2.0), 46)),
 (3, None, 'air', ((0.3, 1.9, 5.4), (0.3, 1.3, 0.0), 58), ((0.3, 1.85, 4.9), (0.3, 1.3, 0.0), 56)),
 (3, 'waves', 'water', ((2.4, 2.6, 3.4), (0.0, 0.4, 0.0), 54), ((2.1, 2.4, 3.0), (0.0, 0.4, 0.0), 52)),
 (4, None, 'vacuum', ((0.3, 1.9, 5.4), (0.3, 1.3, 0.0), 58), ((0.3, 1.85, 4.9), (0.3, 1.3, 0.0), 56)),
 (4, 'boom', 'space', ((-3.6, 1.8, 4.6), (0.0, 1.6, 0.0), 56), ((-3.2, 1.8, 4.0), (0.0, 1.6, 0.0), 54)),
 (5, None, 'space', ((1.6, 2.2, 3.2), (-1.4, 1.6, 1.2), 52), ((1.4, 2.1, 2.8), (-1.4, 1.6, 1.2), 50)),
 (6, None, 'space', ((-0.6, 2.0, 2.6), (-1.4, 2.1, 1.2), 44), ((-0.7, 2.05, 2.4), (-1.4, 2.1, 1.2), 40)),
 (7, None, 'station', ((0.0, 1.7, 4.2), (0.0, 1.6, -1.0), 56), ((0.0, 1.65, 3.6), (0.0, 1.6, -1.0), 54)),
 (7, 'crews', 'station', ((1.4, 2.0, 2.8), (0.0, 1.8, 0.0), 50), ((1.2, 2.0, 2.4), (0.0, 1.8, 0.0), 48)),
 (8, None, 'space', ((-2.6, 2.6, 5.4), (0.0, 1.6, 0.0), 54), ((-2.3, 2.5, 4.9), (0.0, 1.6, 0.0), 52)),
 (9, None, 'space', ((3.6, 2.4, 7.0), (0.0, 1.6, 0.0), 55), K1),
 (9, 'hoped', 'space', K1, K0),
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
HULL = (0.62, 0.66, 0.72); FIRE = (1.0, 0.55, 0.1); YEL = (1.0, 0.9, 0.35); BLUE = (0.25, 0.5, 0.95); SUIT = (0.92, 0.92, 0.9)
BGS = dict(space=(0.01, 0.01, 0.04), cinema=(0.05, 0.03, 0.05), air=(0.55, 0.72, 0.95), water=(0.55, 0.72, 0.95), vacuum=(0.02, 0.02, 0.06), station=(0.2, 0.22, 0.26))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.02, 0.02, 0.05))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 8.0)
FOG = (30.0, 140.0)
T_SILENT = wt(1, 'silent'); T_BOOMS = wt(2, 'booms'); T_NOPE = wt(7, 'nope'); T_PLUGS = wt(7, 'earplugs'); T_RIGHT = wt(6, 0)
# blast times: the first frame is already mid-explosion (age 0.35); the last frame matches it for the loop
BLASTS = [-0.35, wt(1, 'blast') - 0.1, wt(4, 'boom') - 0.1, st(8) - 0.2, DUR - 0.35 - 0.05]
def age(t):
    a = [t - b for b in BLASTS if t >= b]; return min(a) if a else 9.0
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th), c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def ship(r, I, P, col=HULL, split=0.0, t=0.0):
    """low-poly fighter, nose along +x. split > 0 = blown into two halves that tumble apart."""
    for k, sx in enumerate((-1, 1)):
        Q = M(P, T(sx*split*0.9, split*0.3*sx, split*0.4), RZ(sx*split*0.9), RY(split*0.6*sx))
        if sx < 0:
            I.append(it(r, 'box', M(Q, T(-0.45, 0, 0), S(0.9, 0.32, 0.4)), col, spec=1.2))
            I.append(it(r, 'box', M(Q, T(-0.5, 0, 0), S(0.5, 0.06, 1.8)), mix(col, (0.3, 0.3, 0.35), 0.4), spec=1.0))
            I.append(it(r, 'cyl', M(Q, T(-0.95, 0, 0), RZ(math.pi/2), S(0.16, 0.12, 0.16)), FIRE if split < 0.1 else (0.2, 0.2, 0.2), emis=1.0 if split < 0.1 else 0.0))
        else:
            I.append(it(r, 'box', M(Q, T(0.25, 0, 0), S(0.5, 0.3, 0.38)), col, spec=1.2))
            I.append(it(r, 'cone', M(Q, T(0.95, 0, 0), RZ(math.pi/2), S(0.18, 0.45, 0.18)), col, spec=1.2))
            I.append(it(r, 'sph', M(Q, T(0.2, 0.17, 0), S(0.18, 0.09, 0.14)), (0.3, 0.7, 0.9), spec=2.0, emis=0.3))

def fireball(r, I, c, a):
    if not 0 <= a < 2.2: return
    for k, (col, s0, sp) in enumerate(((YEL, 0.3, 0.5), (FIRE, 0.4, 0.7), ((0.9, 0.25, 0.08), 0.45, 0.9))):
        s = s0 + sp*ease(min(1, a/0.5)) + 0.15*a
        al = max(0.0, 1 - a/1.8)*(0.85 - 0.25*k)
        if al > 0.02: I.append(it(r, 'ico', M(T(*c), RY(a*0.8 + k), S(s)), col, emis=1.0, alpha=al, order=2 + k))

def rings_dead(r, I, c, a, n=3):
    """sound rings that try to spread and die right away (no air)."""
    for k in range(n):
        u = a - 0.12*k
        if 0 < u < 0.5:
            I.append(it(r, 'ring', M(T(*c), RY(0.5), S(0.6 + 0.5*u)), (0.6, 0.85, 1.0), emis=0.8, alpha=max(0.0, 0.8 - 1.8*u), order=3))

def space(r, I, t, s):
    a = age(t)
    c = np.array([0.0, 1.6, 0.0])
    if a < 2.2:
        ship(r, I, M(T(*c), RY(0.3)), split=0.15 + 1.6*ease(min(1, a/1.2)), t=t)
        fireball(r, I, c, a)
        rings_dead(r, I, c + [0, 0, 0.9], a)
        for j in range(14):     # tumbling debris
            q = RNG[700 + j]; d = np.array([q[0] - .5, q[1] - .5, q[2] - .5]); d /= np.linalg.norm(d) + 1e-6
            p = c + d*(0.3 + 2.4*a*(0.5 + q[3]))
            I.append(it(r, 'box', M(T(*p), RX(a*4*q[4] + j), RZ(a*3), S(0.05 + 0.06*q[5])), HULL, spec=1.0))
    else:
        ship(r, I, M(T(*c), RY(0.3)), t=t)
    # a second fighter flies by
    ship(r, I, M(T(-2.2 + 0.6*math.sin(t*0.6), 2.5, -2.0), RY(0.2), RZ(0.15)), col=(0.75, 0.3, 0.25))
    if s in (0, 1, 8, 9):
        u = pop(t, max(0.0, t - a) + 0.05, 0.25) if a < 1.6 else 0.0
        if s == 1: u = pop(t, T_SILENT - 0.05, 0.25)
        redx(r, I, c + [0.0, 0.0, 1.0], u, 0.45)
    if s in (5, 6):     # an astronaut floats outside, calm
        A = M(T(-1.4, 0.4 + 0.08*math.sin(t*1.4), 1.2), RY(0.9), RZ(0.12*math.sin(t*0.8)))
        person(r, I, A, t, coat=SUIT, legs=SUIT, hair=None, hands=(wp(A, (-0.4, 1.3, 0.2)), wp(A, (0.45, 1.5 + 0.1*math.sin(t*2), 0.2))))
        I.append(it(r, 'sph', M(A, T(0, 1.66, 0.02), S(0.27)), (0.6, 0.8, 0.95), alpha=0.35, spec=2.2, shin=90.0, order=1))
        I.append(it(r, 'box', M(A, T(0, 1.15, -0.25), S(0.4, 0.5, 0.18)), SUIT))
        if s == 6:   # the "?" over the helmet
            sph(r, I, wp(A, (0, 2.25, 0)), 0.06, YEL, emis=1.0); I.append(it(r, 'ring', M(T(*wp(A, (0, 2.5, 0))), S(0.14, 0.14, 0.14)), YEL, emis=1.0))

def speaker(r, I, p, t, pump=1.0, s=1.0):
    box(r, I, p, (0.9*s, 1.3*s, 0.6*s), (0.12, 0.12, 0.13))
    for dy, rr in ((0.25, 0.32), (-0.35, 0.18)):
        q = 0.04*pump*math.sin(t*38)
        I.append(it(r, 'cone', M(T(p[0], p[1] + dy*s, p[2] + 0.2*s + q), RX(math.pi/2), S(rr*s, 0.12*s, rr*s)), (0.25, 0.25, 0.28), spec=1.0))
        sph(r, I, (p[0], p[1] + dy*s, p[2] + 0.33*s + q), 0.07*s, (0.4, 0.4, 0.45))

def cinema(r, I, t, s):
    room(r, I, (0.15, 0.06, 0.08), (0.2, 0.08, 0.08), z=-2.6)
    fl = 0.5 + 0.5*abs(math.sin(t*5))
    box(r, I, (0, 2.1, -2.45), (3.4, 1.9, 0.05), mix((0.4, 0.2, 0.05), FIRE, fl), emis=1.0)
    I.append(it(r, 'ico', M(T(0.3, 2.1, -2.4), S(0.5 + 0.3*fl, 0.5 + 0.3*fl, 0.02)), YEL, emis=1.0))
    for x in (-2.0, 2.0):
        speaker(r, I, (x, 1.5, -2.0), t, 1.0 + (2.0 if t > T_BOOMS else 0.0))
        for k in range(3):      # sound rings flying out of the speakers: here there IS air
            u = (t*1.6 + k/3) % 1
            I.append(it(r, 'ring', M(T(x, 1.75, -1.6 + 1.6*u), S(0.35 + 0.8*u)), (0.6, 0.85, 1.0), emis=0.8, alpha=0.7*(1 - u), order=3))
    for j, x in enumerate((-1.3, -0.45, 0.45, 1.3)):
        Pm = M(T(x, 0, 0.6 + 0.1*(j % 2)), RY(math.pi))
        box(r, I, (x, 0.45, 0.85), (0.7, 0.9, 0.2), (0.5, 0.08, 0.1))
        person(r, I, Pm, t, coat=((0.2, 0.3, 0.5), (0.5, 0.3, 0.2), (0.3, 0.5, 0.3), (0.4, 0.2, 0.4))[j], jaw=0.8 if t > T_BOOMS else 0.2, lean=0.15 if t > T_BOOMS else 0.0)

def chain(r, I, t, gaps, amp, col=BLUE):
    """speaker cone at x=-1.2 pushes a row of air balls; amp per ball (wave dies when amp falls)."""
    speaker(r, I, (-1.15, 1.3, 0.0), t, 2.0, 0.65)
    for k, (x, a) in enumerate(zip(gaps, amp)):
        dx = 0.12*a*math.sin(t*9 - k*0.9)
        for j in range(3):
            sph(r, I, (x + dx, 0.75 + 0.45*j, 0.2*math.sin(k*1.7 + j)), 0.12, col, spec=1.4, emis=0.25)

def air(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.4, 0.6, 0.35))
    xs = [-0.55 + 0.3*k for k in range(10)]
    chain(r, I, t, xs, [1.0]*10)
    sph(r, I, (3.25, 1.3, 0), (0.12, 0.28, 0.2), SKIN)

def water(r, I, t, s):
    I.append(it(r, 'box', M(T(0, 0, 0), S(12, 0.2, 10)), (0.15, 0.4, 0.7), spec=1.8, shin=80.0, alpha=0.9, order=1))
    for k in range(5):
        u = (t*0.8 + k/5) % 1
        I.append(it(r, 'ring', M(T(0, 0.12, 0), RX(math.pi/2), S(0.2 + 2.2*u, 0.2 + 2.2*u, 1.0)), (0.8, 0.95, 1.0), emis=0.5, alpha=0.9*(1 - u), order=2))
    sph(r, I, (0, 0.15 + 0.05*math.sin(t*6), 0), 0.12, (0.6, 0.6, 0.6))

def vacuum(r, I, t, s):
    xs = [-0.55, 0.9, 2.2]
    chain(r, I, t, xs, [1.0, 0.0, 0.0], col=(0.5, 0.6, 0.8))
    redx(r, I, (0.9, 1.3, 0.3), pop(t, wt(4, 'nothing') - 0.05), 0.5)

def fan(r, I, p, t, sp=14.0):
    I.append(it(r, 'cyl', M(T(*p), RX(math.pi/2), S(0.42, 0.06, 0.42)), (0.3, 0.32, 0.36), spec=1.0))
    for k in range(4):
        I.append(it(r, 'box', M(T(p[0], p[1], p[2] + 0.06), RZ(t*sp + k*math.pi/2), T(0.18, 0, 0), RX(0.5), S(0.34, 0.1, 0.02)), (0.8, 0.8, 0.82), spec=1.4))

def station(r, I, t, s):
    room(r, I, (0.75, 0.76, 0.72), (0.6, 0.6, 0.58), z=-2.0)
    for x in (-2.0, 2.0): box(r, I, (x, 1.8, -0.5), (0.1, 3.6, 4.0), (0.7, 0.7, 0.66))
    box(r, I, (0, 3.5, -0.5), (4.2, 0.1, 4.0), (0.8, 0.8, 0.78))
    for k, x in enumerate((-1.3, -0.4, 0.5, 1.4)):
        box(r, I, (x, 2.7, -1.88), (0.7, 0.5, 0.05), ((0.3, 0.4, 0.6), (0.8, 0.6, 0.2), (0.4, 0.6, 0.4), (0.6, 0.3, 0.3))[k], emis=0.3)
        box(r, I, (x, 0.8, -1.88), (0.6, 0.8, 0.05), (0.55, 0.56, 0.6))
    for p in ((-1.0, 1.7, -1.85), (1.0, 1.7, -1.85)): fan(r, I, p, t, 30.0)
    for k in range(4):      # noise rings coming off the fans
        u = (t*2.2 + k/4) % 1
        for x in (-1.0, 1.0):
            I.append(it(r, 'ring', M(T(x, 1.7, -1.75 + 1.4*u), S(0.4 + 0.6*u)), (1.0, 0.45, 0.3), emis=0.8, alpha=0.6*(1 - u), order=3))
    A = M(T(0.0, 0.35 + 0.06*math.sin(t*1.5), 0.0), RY(-0.15), RZ(0.05*math.sin(t)))
    sq = 0.6 if t > T_NOPE else 0.0
    person(r, I, A, t, coat=(0.25, 0.3, 0.45), legs=(0.2, 0.22, 0.3), hair=(0.25, 0.15, 0.08), jaw=sq,
           hands=(wp(A, (-0.24, 1.66, 0.05)), wp(A, (0.24, 1.66, 0.05))) if T_NOPE < t < T_PLUGS else None)
    u = pop(t, T_PLUGS - 0.05, 0.3)
    if u > 0:   # big orange ear protection pops on
        for sx in (-1, 1): I.append(it(r, 'sph', M(A, T(sx*0.19, 1.65, 0.0), S(0.05*u + 0.01, 0.075*u + 0.01, 0.075*u + 0.01)), ORANGE, spec=1.2, emis=0.2))
        I.append(it(r, 'box', M(A, T(0, 1.86, 0.0), S(0.38*u + 0.01, 0.03, 0.05)), ORANGE))
SETF = dict(space=space, cinema=cinema, air=air, water=water, vacuum=vacuum, station=station)
def arrows(t):
    n = shot_of(t)[1]
    if SETOF[n] == 'air': return [((2.2, 1.3, 0), (3.0, 1.3, 0), (255, 210, 63), 1.0)]
    return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('space', 'vacuum'):     # stars
        for j in range(260):
            a = RNG[1200 + j]; th = a[0]*6.283; ph = (a[1] - 0.5)*3.0
            rr = 25.0; out.append([rr*math.cos(th)*math.cos(ph), 1.6 + rr*math.sin(ph), rr*math.sin(th)*math.cos(ph) - 6, 0.04 + 0.05*a[2], 1.0, 1.0, 0.9 + 0.1*a[3]])
    if s_ == 'space':
        a = age(t)
        if a < 1.5:
            for j in range(120):
                q = RNG[2000 + j]; d = np.array([q[0] - .5, q[1] - .5, q[2] - .5]); d /= np.linalg.norm(d) + 1e-6
                p = np.array([0.0, 1.6, 0.0]) + d*(0.4 + 3.2*a*(0.4 + q[3]))
                out.append([*p, 0.04*(1 - a/1.5) + 0.004, 1.0, 0.55 + 0.4*q[4], 0.15])
    if s_ == 'station':   # dust shaking in the noisy air
        for j in range(60):
            a = RNG[2600 + j]; out.append([-1.8 + 3.6*a[0] + 0.02*math.sin(t*40 + j), 0.3 + 3.0*a[1], -1.5 + 2.5*a[2], 0.01, 0.9, 0.9, 0.85])
    burst(out, t, T_NOPE, (0.0, 1.8, 0.2), 3600, 80, (1.0, 0.5, 0.3), 0.6, 1.6, 0.02)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(ship=np.array([0.0, 1.6, 0.0]), rings=np.array([0.0, 1.6, 0.6]), speaker=np.array([-2.0, 2.1, -1.7]), ball=np.array([0.65, 1.65, 0.0]),
                water=np.array([0.0, 0.15, 0.0]), lonely=np.array([0.9, 1.65, 0.0]), astro=np.array([-1.4, 2.2, 1.2]), fan=np.array([1.0, 1.7, -1.8]),
                ears=np.array([0.2, 2.05, 0.0]), screen=np.array([0.0, 2.9, -2.4]))
IMPACTS = [(0.05, 1.0), (wt(0, 'space'), 0.8), (wt(1, 'blast'), 0.9), (T_SILENT, 0.8), (T_BOOMS, 1.0), (wt(3, 'air'), 0.6),
           (wt(4, 'no'), 0.7), (wt(4, 'boom'), 0.9), (T_RIGHT, 0.8), (T_NOPE, 1.0), (wt(7, 'noisy'), 0.9), (T_PLUGS, 1.0),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_SILENT, T_NOPE, wt(4, 'nothing')]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
