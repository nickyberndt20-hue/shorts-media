"""School lied to you about July 4th: Congress adopted the Declaration's text on July 4, 1776, but most delegates signed the engrossed
parchment on August 2, 1776 (National Archives: "a majority of U.S. historians agree"); several signed later (Gerry, Wolcott, Morris, McKean,
Thornton), Dickinson and Robert R. Livingston never signed (History.com). Founders' own notes reported a July 4 signing (NARA).
Sets: hall (assembly room: green table, big parchment, quill + inkwell, windows with July 4th fireworks), vote (delegates raising hands),
book (a founder's notebook with the July 4th line), cal (wall calendar flipping JULY 4 -> AUG 2), later (two empty chairs, late signers).
Hidden loop detail: in the first shot the parchment's signature area is still empty while fireworks go off outside."""
import kit
from kit import *
K0 = ((0.0, 1.75, 2.6), (0.0, 0.95, 0.0), 46)
K1 = ((0.0, 1.7, 2.35), (0.0, 0.95, 0.0), 44)
SPEC = [
 (0, None, 'hall', K0, K1),
 (0, 'about', 'hall', ((0.6, 1.6, 1.6), (0.9, 1.9, -1.6), 50), ((0.6, 1.6, 1.4), (0.9, 1.95, -1.6), 46)),
 (1, None, 'hall', ((0.0, 1.55, 0.9), (0.0, 0.8, 0.0), 46), ((0.0, 1.5, 0.8), (0.0, 0.8, 0.0), 44)),
 (1, 'declaration', 'hall', ((0.45, 1.2, 0.75), (0.05, 0.8, 0.12), 44), ((0.42, 1.18, 0.68), (0.05, 0.8, 0.12), 40)),
 (2, None, 'book', ((0.0, 2.2, 2.2), (0.0, 0.8, 0.0), 48), ((0.0, 2.1, 2.0), (0.0, 0.8, 0.0), 46)),
 (2, 'notes', 'book', ((0.45, 1.6, 1.3), (0.3, 0.78, 0.15), 44), ((0.43, 1.55, 1.2), (0.3, 0.78, 0.15), 42)),
 (3, None, 'vote', ((0.0, 2.2, 3.6), (0.0, 1.2, 0.0), 50), ((0.0, 2.1, 3.3), (0.0, 1.2, 0.0), 48)),
 (3, 'approved', 'vote', ((1.2, 1.5, 2.2), (0.0, 1.3, 0.0), 48), ((1.1, 1.5, 2.0), (0.0, 1.35, 0.0), 46)),
 (4, None, 'hall', ((0.0, 1.55, 0.95), (0.0, 0.8, 0.0), 46), ((0.0, 1.5, 0.85), (0.0, 0.8, 0.0), 44)),
 (4, 'august', 'cal', ((0.0, 1.9, 2.6), (0.0, 1.9, -1.5), 48), ((0.0, 1.9, 2.3), (0.0, 1.9, -1.5), 46)),
 (5, None, 'hall', ((-0.9, 1.5, 1.6), (0.0, 0.9, 0.0), 46), ((-0.8, 1.45, 1.45), (0.0, 0.9, 0.0), 44)),
 (6, None, 'hall', ((0.2, 1.05, 0.55), (0.1, 0.82, 0.1), 42), ((0.19, 1.03, 0.5), (0.1, 0.82, 0.1), 38)),
 (7, None, 'later', ((0.0, 2.0, 3.9), (0.0, 0.9, 0.3), 50), ((0.0, 1.95, 3.6), (0.0, 0.9, 0.3), 48)),
 (7, 'two', 'later', ((0.9, 1.6, 2.6), (0.47, 0.8, 0.75), 48), ((0.85, 1.55, 2.4), (0.47, 0.8, 0.75), 46)),
 (8, None, 'hall', ((-1.2, 2.0, 2.8), (0.0, 1.0, 0.0), 50), ((-1.1, 1.95, 2.6), (0.0, 1.0, 0.0), 48)),
 (9, None, 'hall', ((1.2, 2.0, 3.0), (0.0, 0.95, 0.0), 48), K1),
 (9, 'hoped', 'hall', K1, K0),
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
BGS = dict(hall=(0.2, 0.16, 0.12), vote=(0.2, 0.16, 0.12), book=(0.2, 0.15, 0.1), cal=(0.3, 0.25, 0.2), later=(0.2, 0.16, 0.12))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.16, 0.12))
def SHADOW_FOR(n, t): return ((0.4, 1.0, 0.5), 5.0)
FOG = (20.0, 80.0)
T_NOBODY = wt(1, 'nobody'); T_NOTES = wt(2, 'notes'); T_APPROVED = wt(3, 'approved'); T_AUG = wt(4, 'august'); T_FANCY = wt(4, 'fancy')
T_RIGHT = wt(6, 0); T_NOPE = wt(7, 'nope'); T_LATER = wt(7, 'later'); T_NEVER = wt(7, 'never')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(0.5*u + .01, 0.07, 0.02)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + 0.3*q*u*abs(math.sin(th)) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .5)*q*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)
PARCH = (0.93, 0.85, 0.65); CLOTH = (0.15, 0.4, 0.22); WALL = (0.72, 0.68, 0.6); INK = (0.08, 0.06, 0.05); COAT = (0.35, 0.22, 0.14)
def walls(r, I):
    room(r, I, WALL, (0.45, 0.3, 0.18), w=10, z=-1.6)
    for x in (-0.9, 0.9):     # tall windows
        box(r, I, (x, 1.9, -1.55), (0.9, 1.7, 0.04), (0.05, 0.06, 0.15), emis=0.2)
        box(r, I, (x, 1.9, -1.52), (0.06, 1.7, 0.02), WHITE); box(r, I, (x, 1.9, -1.52), (0.9, 0.06, 0.02), WHITE)
def sigs(r, I, n, c=(0.0, 0.775, 0.08)):
    for k in range(n):
        a = RNG[40 + k]; x = c[0] - 0.22 + 0.44*((k % 6)/5.0); z = c[2] + 0.02 + 0.045*(k // 6)
        box(r, I, (x + 0.02*a[0], c[1] + 0.003, z), (0.06 + 0.03*a[1], 0.002, 0.008), INK)
def table(r, I, t, s, nsig):
    box(r, I, (0, 0.72, 0), (2.4, 0.06, 1.1), CLOTH, spec=0.2)
    for sx in (-1, 1):
        for sz in (-1, 1): box(r, I, (sx*1.1, 0.35, sz*0.45), (0.08, 0.7, 0.08), DKWOOD)
    box(r, I, (0, 0.76, 0.0), (0.62, 0.012, 0.78), PARCH, emis=0.15)       # parchment
    for k in range(9): box(r, I, (0.0, 0.768, -0.32 + 0.05*k), (0.5 - 0.06*(k % 3), 0.002, 0.01), (0.35, 0.28, 0.2))   # text
    box(r, I, (0.0, 0.768, -0.35), (0.34, 0.002, 0.03), (0.2, 0.15, 0.1))  # heading
    sigs(r, I, nsig)
    sph(r, I, (0.45, 0.8, 0.15), (0.06, 0.06, 0.06), (0.15, 0.15, 0.2), spec=1.4)   # inkwell
    wob = 0.05*math.sin(t*9) if nsig > 0 else 0.0
    cyl(r, I, (0.1 + wob, 0.775, 0.16), (0.32 + wob, 1.05, 0.0), 0.006, WHITE)       # quill
    spike(r, I, (0.3 + wob, 1.02, 0.01), (0.42 + wob, 1.2, -0.08), 0.04, WHITE, emis=0.2)
def fireworks(out, t, base=0):
    for k in range(3):
        per = 1.1; u = ((t + k*0.37) % per)/per; a = RNG[2000 + k + 7*int((t + k*0.37)/per) % 50]
        c = (-0.9 if k % 2 == 0 else 0.9, 2.0 + 0.3*a[0], -1.49); col = [(1.0, 0.3, 0.3), (0.4, 0.6, 1.0), (1.0, 0.9, 0.4)][k]
        for j in range(24):
            th = j*0.2618; q = 0.38*u
            out.append([c[0] + q*math.cos(th), c[1] + q*math.sin(th) - 0.15*u*u, c[2], 0.06*(1 - u) + 0.012, *col])
def nsig_at(t, s):
    if s in (0, 1, 2, 3, 9): return 0
    if s == 4: return int(40*ss(st(4), T_AUG, t))
    return 40
def hall(r, I, t, s):
    walls(r, I)
    for x in (-0.8, 0.8): chair(r, I, (x, 0, -0.85))
    table(r, I, t, s, nsig_at(t, s))
    if s == 1: redx(r, I, (0.0, 0.88, 0.2), pop(t, vis(T_NOBODY)), 0.5)
def chair(r, I, p, col=DKWOOD, empty=False):
    box(r, I, (p[0], 0.45, p[2]), (0.45, 0.05, 0.45), col); box(r, I, (p[0], 0.85, p[2] - 0.22), (0.45, 0.8, 0.05), col)
    for sx in (-1, 1):
        for sz in (-1, 1): box(r, I, (p[0] + sx*0.19, 0.22, p[2] + sz*0.19), (0.05, 0.45, 0.05), col)
def delegate(r, I, p, t, k, up=0.0, coat=COAT, jaw=0.2):
    Pm = M(T(*p), RY(math.atan2(-p[0], -p[2])))
    hands = None
    if up > 0: hands = (wp(Pm, (0.3, 1.3 + 0.75*up + 0.03*math.sin(t*8 + k), 0.15)), None)
    person(r, I, Pm, t, coat=coat, legs=(0.85, 0.82, 0.75), hair=WHITE, hat='bowler' if k % 3 == 0 else None, hatcol=BLACK,
           hands=hands, jaw=jaw, seed=k)
def vote(r, I, t, s):
    walls(r, I)
    table(r, I, t, s, 0)
    cols = [COAT, NAVY, (0.45, 0.1, 0.1), (0.2, 0.3, 0.2), (0.4, 0.35, 0.3)]
    up = ss(T_APPROVED - 0.2, T_APPROVED + 0.3, t)
    for k, p in enumerate([(-1.0, 0, -0.9), (-0.35, 0, -1.0), (0.35, 0, -1.0), (1.0, 0, -0.9), (1.4, 0, 0.3)]):
        delegate(r, I, p, t, k, up=up, coat=cols[k])
    # gavel
    cyl(r, I, (-0.8, 0.78, 0.35), (-0.55, 0.78, 0.35), 0.03, DKWOOD)
    I.append(it(r, 'cyl', M(T(-0.5, 0.78 + 0.08*max(0, math.sin((t - T_APPROVED)*12)) * (1 if t > T_APPROVED else 0), 0.35), RX(math.pi/2), S(0.06, 0.16, 0.06)), DKWOOD))
def book(r, I, t, s):
    walls(r, I)
    box(r, I, (0, 0.72, 0), (1.6, 0.06, 1.0), DKWOOD)
    for sx in (-1, 1): box(r, I, (sx*0.3, 0.765, 0.0), (0.58, 0.02, 0.75), CREAM, rot=RZ(sx*0.05), emis=0.15)
    box(r, I, (0, 0.76, 0.0), (1.24, 0.02, 0.82), (0.4, 0.15, 0.1))
    n = int(12*ss(st(2), T_NOTES + 0.3, t))
    for k in range(n): box(r, I, (-0.3 + (0.6 if k >= 6 else 0.0), 0.78, -0.28 + 0.1*(k % 6)), (0.42 - 0.08*(k % 2), 0.003, 0.012), INK)
    hi = ss(T_NOTES, T_NOTES + 0.3, t)
    box(r, I, (0.3, 0.781, 0.22), (0.44, 0.002, 0.07), (1.0, 0.85, 0.2), emis=0.8*hi, alpha=0.6*hi + 0.001, order=4)
    cyl(r, I, (0.55, 0.78, 0.2), (0.75, 1.05, 0.05), 0.006, WHITE); spike(r, I, (0.73, 1.02, 0.06), (0.83, 1.2, -0.03), 0.04, WHITE)
    sph(r, I, (-0.62, 0.81, 0.3), 0.06, (0.15, 0.15, 0.2), spec=1.4)
def cal(r, I, t, s):
    walls(r, I)
    flip = ss(T_AUG + 0.2, T_AUG + 0.5, t)
    box(r, I, (0, 1.9, -1.5), (1.1, 1.3, 0.04), WHITE, emis=0.25)             # back page (AUG 2)
    box(r, I, (0, 2.45, -1.47), (1.1, 0.22, 0.02), (0.2, 0.35, 0.75), emis=0.3)
    # front page (JULY 4) flips up and away
    P = M(T(0, 2.55, -1.44), RX(-math.pi*0.95*flip), T(0, -0.65, 0))
    I.append(it(r, 'box', M(P, S(1.1, 1.3, 0.02)), CREAM, emis=0.25))
    I.append(it(r, 'box', M(P, T(0, 0.55, 0.015), S(1.1, 0.22, 0.01)), RED, emis=0.3))
    for k in range(3): box(r, I, (-0.4 + 0.4*k, 2.6, -1.42), (0.06, 0.12, 0.06), GREY, spec=1.2)
def later(r, I, t, s):
    walls(r, I)
    table(r, I, t, s, 40)
    # late signers walking in, one after another
    for k in range(3):
        u = cl((t - T_LATER + 0.2*k)/1.2)
        delegate(r, I, (-1.2 + 0.5*u + 0.3*k, 0, 0.95 - 0.1*k), t, k + 5, coat=[NAVY, COAT, (0.4, 0.35, 0.3)][k])
    # two empty chairs: never signed
    for k, x in enumerate((0.3, 0.65)):
        chair(r, I, (x, 0, 0.8), col=(0.35, 0.2, 0.1))
        redx(r, I, (x, 1.35, 0.8), pop(t, vis(T_NEVER) + 0.15*k), 0.5)
SETF = dict(hall=hall, vote=vote, book=book, cal=cal, later=later)
def arrows(t): return []
def particles(t):
    out = []
    n = shot_of(t)[1]; S_ = SETOF[n]
    if S_ in ('hall', 'vote', 'later'): fireworks(out, t)
    burst(out, t, T_NOPE, (0.0, 1.6, 0), 3800, 80, (1.0, 0.85, 0.4), 0.6, 2.0, 0.04)
    burst(out, t, vis(T_APPROVED), (0.0, 2.1, 0), 2400, 60, (1.0, 0.9, 0.5), 0.6, 1.8, 0.03)
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(sig=np.array([0.0, 0.78, 0.18]), fire=np.array([-1.6, 2.2, -1.6]), note=np.array([0.3, 0.79, 0.22]),
                gavel=np.array([-0.5, 0.85, 0.35]), chairs=np.array([0.47, 1.25, 0.8]), late=np.array([-0.6, 1.75, 0.9]), calf=np.array([0.0, 1.9, -1.4]),
                quill=np.array([0.3, 1.05, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(0, 'july'), 0.9), (T_NOBODY, 0.9), (wt(1, 'declaration'), 0.6), (T_NOTES, 0.8), (wt(2, 'july'), 0.6),
           (T_APPROVED, 0.9), (T_AUG, 0.9), (T_FANCY, 0.6), (T_RIGHT, 0.8), (T_NOPE, 1.0), (T_LATER, 0.6), (T_NEVER, 0.9),
           (wt(8, 'chad'), 0.7), (wt(8, 'soyjak'), 0.7)]
GLITCH = [T_NOPE, T_AUG]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; SETF[SETOF[n]](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
