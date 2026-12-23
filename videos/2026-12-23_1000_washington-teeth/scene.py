"""Washington's teeth were never wood (history myth, brand TLTY 2i). Sets: desk, wood, mouth, parts, ledger, myth, stain.
The man at the desk is a generic low-poly 1700s figure (no likeness). Hidden loop detail: a glass of dark wine on the desk (explained in s8)."""
import kit
from kit import *
HERO0 = ((0.0, 1.9, 3.3), (0.0, 1.35, 0.0), 52)
HERO = ((0.25, 1.85, 2.9), (0.0, 1.35, 0.0), 50)
SPEC = [
 (0, None, 'desk', HERO0, HERO),
 (0, 'washington', 'desk', ((1.2, 1.6, 1.6), (0.0, 1.25, 0.3), 46), ((1.0, 1.6, 1.4), (0.0, 1.25, 0.3), 44)),
 (1, None, 'wood', ((0.0, 1.9, 3.0), (0.0, 1.1, 0.0), 52), ((0.0, 1.8, 2.6), (0.0, 1.1, 0.0), 50)),
 (1, 'wood', 'wood', ((1.4, 1.5, 1.8), (0.0, 1.1, 0.0), 48), ((1.2, 1.5, 1.5), (0.0, 1.1, 0.0), 46)),
 (2, None, 'mouth', ((0.0, 2.6, 3.2), (0.0, 1.0, 0.0), 54), ((0.0, 2.4, 2.8), (0.0, 1.0, 0.0), 52)),
 (2, 'one', 'mouth', ((0.7, 1.6, 1.5), (0.3, 1.2, 0.35), 44), ((0.6, 1.55, 1.3), (0.3, 1.2, 0.35), 40)),
 (3, None, 'parts', ((0.0, 2.2, 4.4), (0.0, 1.2, 0.0), 56), ((0.0, 2.1, 4.0), (0.0, 1.2, 0.0), 56)),
 (3, 'cow', 'parts', ((-1.4, 1.8, 3.2), (0.2, 1.2, 0.0), 54), ((-1.2, 1.8, 2.9), (0.2, 1.2, 0.0), 52)),
 (4, None, 'parts', ((0.9, 1.7, 2.0), (0.0, 1.25, 0.0), 48), ((0.8, 1.65, 1.7), (0.0, 1.25, 0.0), 46)),
 (5, None, 'ledger', ((0.0, 2.6, 2.6), (0.0, 0.95, 0.0), 54), ((0.0, 2.4, 2.3), (0.0, 0.95, 0.0), 52)),
 (5, 'teeth', 'ledger', ((1.2, 1.7, 1.4), (0.2, 1.0, 0.0), 48), ((1.05, 1.65, 1.25), (0.2, 1.0, 0.0), 46)),
 (6, None, 'myth', ((0.0, 2.0, 4.2), (0.0, 1.4, 0.0), 56), ((0.0, 1.9, 3.8), (0.0, 1.4, 0.0), 56)),
 (6, 'wood', 'myth', ((1.3, 1.6, 2.4), (0.4, 1.3, 0.0), 50), ((1.15, 1.6, 2.1), (0.4, 1.3, 0.0), 48)),
 (7, None, 'myth', ((0.8, 1.45, 1.2), (0.8, 1.3, 0.0), 44), ((0.8, 1.45, 1.05), (0.8, 1.3, 0.0), 40)),
 (8, None, 'stain', ((0.0, 2.1, 3.0), (0.0, 1.15, 0.0), 52), ((0.0, 2.0, 2.7), (0.0, 1.15, 0.0), 52)),
 (8, 'ivory', 'stain', ((-1.0, 1.55, 1.6), (0.0, 1.15, 0.0), 46), ((-0.9, 1.5, 1.4), (0.0, 1.15, 0.0), 44)),
 (8, 'wood', 'stain', ((0.6, 1.45, 1.1), (0.0, 1.15, 0.1), 42), ((0.55, 1.4, 0.95), (0.0, 1.15, 0.1), 40)),
 (9, None, 'myth', ((0.0, 2.2, 4.4), (0.0, 1.4, 0.0), 56), ((0.0, 2.1, 4.0), (0.0, 1.4, 0.0), 56)),
 (9, 'soyjak', 'myth', ((1.4, 1.7, 2.6), (0.4, 1.3, 0.0), 52), ((1.25, 1.7, 2.3), (0.4, 1.3, 0.0), 50)),
 (10, None, 'desk', ((0.6, 1.9, 3.6), (0.0, 1.35, 0.0), 54), HERO),
 (10, 'hoped', 'desk', HERO, HERO0),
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
IVORY = (0.95, 0.9, 0.76); GUM = (0.88, 0.45, 0.5); LEAD = (0.5, 0.52, 0.56); WINE = (0.42, 0.04, 0.1); HIPPO = (0.55, 0.5, 0.58)
PAPER = (0.93, 0.88, 0.75); WALL = (0.32, 0.36, 0.48); FLOOR = (0.36, 0.24, 0.14)
BGS = dict(desk=(0.2, 0.24, 0.36), wood=(0.5, 0.36, 0.22), mouth=(0.25, 0.08, 0.1), parts=(0.2, 0.32, 0.42), ledger=(0.12, 0.1, 0.09),
           myth=(0.42, 0.3, 0.18), stain=(0.18, 0.08, 0.12))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.2, 0.2, 0.25))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (20.0, 80.0)
T_BALL = wt(8, 'nope'); T_NEVER = wt(1, 'never')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def tooth_col(style, j, row, grain):
    if style == 'wood': return WOOD if (j + row) % 2 else DKWOOD
    if style == 'stain': return mix(IVORY, (0.55, 0.36, 0.18), grain*(0.6 + 0.4*((j*3 + row) % 2)))
    if style == 'mixed': return (IVORY, (0.98, 0.96, 0.9), (0.86, 0.84, 0.74))[(j + 2*row) % 3]
    return IVORY
def dentures(r, I, P, t, style='ivory', opn=0.0, s=1.0, n=10, grain=0.0, base=GUM, springs=True, only=None, fly=0.0):
    """Horseshoe denture set, back hinge at -z. P = placement, opn = upper jaw opening (rad)."""
    Q = M(P, S(s))
    for row, (Y, sg) in enumerate(((0.0, 1), (0.0, -1))):
        R_ = M(Q, T(0, 0, -0.45), RX(-opn if sg > 0 else 0.0), T(0, 0, 0.45)) if sg > 0 else Q
        for j in range(n):
            a = -1.25 + 2.5*j/(n - 1); x = 0.55*math.sin(a); z = 0.42*math.cos(a) - 0.1
            if only is not None and (row, j) not in only: continue
            fy = fly*(0.6 + RNG[40 + j + 11*row][0])*sg
            tb = M(R_, T(x, 0.05*sg + 0.11*sg + fy, z), RY(a))
            I.append(it(r, 'rb', M(tb, S(0.075, 0.1, 0.06)), tooth_col(style, j, row, grain), spec=0.9))
            if style == 'stain' and grain > 0.05:
                for q in range(2): I.append(it(r, 'box', M(tb, T(0, -0.03 + 0.06*q, 0.061), S(0.075, 0.006 + 0.006*grain, 0.004)), (0.3, 0.15, 0.06)))
            if base is not None:
                bc = base if style != 'wood' else DKWOOD
                I.append(it(r, 'box', M(R_, T(x, 0.03*sg, z - 0.02), RY(a), S(0.17, 0.07, 0.17)), bc, spec=0.5))
    if springs and base is not None:
        for sx in (-1, 1):
            p0 = wp(Q, (0.55*sx, -0.06, -0.25)); p1 = wp(Q, (0.55*sx, 0.06 + 0.35*opn, -0.25 - 0.1*opn))
            for k in range(5): sph(r, I, lerp(p0, p1, k/4), 0.035*s, GOLD, spec=1.4)
def table(r, I, w=3.2, h=0.9, d=1.6, col=DKWOOD):
    box(r, I, (0, h - 0.04, 0), (w, 0.08, d), col, spec=0.4)
    for sx in (-1, 1):
        for sz in (-1, 1): box(r, I, (sx*(w/2 - 0.12), h/2 - 0.04, sz*(d/2 - 0.12)), (0.1, h - 0.08, 0.1), col)
def candle(r, I, p, t):
    box(r, I, p, (0.08, 0.3, 0.08), CREAM); sph(r, I, (p[0], p[1] + 0.2 + 0.01*math.sin(t*20), p[2]), (0.03, 0.06, 0.03), (1.0, 0.75, 0.3), emis=1.0)
def wineglass(r, I, p, tip=0.0, full=1.0):
    P = M(T(*p), RZ(tip))
    I.append(it(r, 'cyl', M(P, S(0.07, 0.01, 0.07)), WHITE, alpha=0.6, order=1)); I.append(it(r, 'cyl', M(P, S(0.012, 0.14, 0.012)), WHITE, alpha=0.6, order=1))
    I.append(it(r, 'cyl', M(P, T(0, 0.14, 0), S(0.06, 0.09*full + 0.005, 0.06)), WINE, spec=1.2))
    I.append(it(r, 'cyl', M(P, T(0, 0.14, 0), S(0.07, 0.14, 0.07)), WHITE, alpha=0.25, order=2, spec=1.5))
def wigman(r, I, P, t, jaw=0.0, lean=0.0, cheer=False, hands=None):
    person(r, I, P, t, coat=NAVY, legs=(0.85, 0.82, 0.72), hair=WHITE, jaw=jaw, lean=lean, cheer=cheer, hands=hands)
    Pm = M(P, RX(-0.25*jaw - lean))
    for sx in (-1, 1): I.append(it(r, 'sph', M(Pm, T(sx*0.16, 1.62, -0.03), S(0.06, 0.07, 0.08)), WHITE))   # wig curls
    I.append(it(r, 'sph', M(Pm, T(0, 1.6, -0.2), S(0.06, 0.08, 0.05)), WHITE))
    I.append(it(r, 'box', M(Pm, T(0, 1.33, 0.19), S(0.12, 0.12, 0.03)), WHITE))   # cravat
def room_bg(r, I, wall=WALL):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), FLOOR, spec=0.2); box(r, I, (0, 3.0, -2.6), (14, 6, 0.2), wall)
    for q in range(2): box(r, I, (-2.2 + 4.4*q, 2.3, -2.48), (1.1, 1.5, 0.04), (0.55, 0.42, 0.25)); box(r, I, (-2.2 + 4.4*q, 2.3, -2.45), (0.9, 1.3, 0.03), (0.75, 0.68, 0.5))
def desk(r, I, t, s):
    room_bg(r, I); table(r, I)
    wigman(r, I, M(T(0, 0, -1.25)), t, jaw=1.3 if s == 0 else 0.6, lean=-0.05, hands=[(-0.7, 1.0, -0.5), (0.7, 1.0, -0.5)])
    ch = 0.35 + 0.3*abs(math.sin(t*13)) if s == 0 else 0.15 + 0.15*abs(math.sin(t*9))
    dentures(r, I, M(T(0, 1.05 + 0.05*abs(math.sin(t*13)), 0.15), RY(0.15*math.sin(t*5))), t, style='wood', opn=ch, s=0.55)
    wineglass(r, I, (0.95, 0.86, 0.25)); candle(r, I, (-1.1, 1.01, -0.2), t)
def wood(r, I, t, s):
    room_bg(r, I, (0.45, 0.32, 0.2)); table(r, I, col=WOOD)
    box(r, I, (-0.9, 1.0, -0.2), (0.6, 0.2, 0.35), DKWOOD)
    dentures(r, I, M(T(0, 1.05, 0.1), RY(-0.2)), t, style='wood', opn=0.25 + 0.15*abs(math.sin(t*8)), s=0.6)
    for q in range(10):
        a = RNG[300 + q]; u = (t*0.7 + a[0]) % 1
        I.append(it(r, 'box', M(T(-0.9 + (a[1] - .5)*0.8, 0.9 + 0.2*u, (a[2] - .5)*0.6), RZ(a[3]*6), S(0.06, 0.01, 0.02)), CREAM))
    if t >= T_NEVER - 0.05: redx(r, I, (0, 1.15, 0.6), pop(t, T_NEVER), 0.55)
def mouth(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.3, 0.1, 0.12))
    th = np.linspace(-1.3, 1.3, 14)
    for a in th: I.append(it(r, 'rb', M(T(0.75*math.sin(a), 0.9, 0.55*math.cos(a) - 0.1), RY(a), S(0.17, 0.1, 0.2)), GUM, spec=0.6))
    u = pop(t, wt(2, 'one'), 0.35) if t > wt(2, 'one') - 0.3 else 0.0
    wob = 0.15*math.sin(t*16)
    I.append(it(r, 'rb', M(T(0.3, 1.05, 0.38), RZ(wob), T(0, 0.12, 0), S(0.08, 0.13 + 0.03*u, 0.07)), IVORY, spec=1.0))
    I.append(it(r, 'cone', M(T(0.3, 4.0, 0.38), S(0.8, 3.0, 0.8)), (1, 0.9, 0.7), emis=0.6, alpha=0.1*(0.4 + u), order=1))
def hippo(r, I, P, t, jaw=0.0):
    I.append(it(r, 'rb', M(P, T(0, 0.55, 0), S(0.75, 0.42, 0.42)), HIPPO, spec=0.5))
    H = M(P, T(0.75, 0.68, 0), RZ(0.15*math.sin(t*6)))
    I.append(it(r, 'rb', M(H, S(0.35, 0.22, 0.3)), HIPPO, spec=0.5))
    I.append(it(r, 'rb', M(H, T(0.08, -0.16 - 0.1*jaw, 0), RZ(-0.3*jaw), S(0.32, 0.08, 0.26)), (0.8, 0.45, 0.5)))
    for sz in (-1, 1):
        I.append(it(r, 'cone', M(H, T(0.25, -0.07, 0.15*sz), S(0.035, 0.14, 0.035)), IVORY, spec=1.0))
        sph(r, I, wp(H, (-0.05, 0.2, 0.14*sz)), 0.04, WHITE); sph(r, I, wp(H, (-0.03, 0.2, 0.16*sz)), 0.02, BLACK)
        sph(r, I, wp(H, (-0.2, 0.24, 0.17*sz)), 0.05, HIPPO)
    for x in (-0.45, 0.45):
        for sz in (-1, 1): cyl(r, I, wp(P, (x, 0.3, 0.25*sz)), wp(P, (x, 0.0, 0.25*sz)), 0.11, HIPPO)
def cowhead(r, I, P, t):
    I.append(it(r, 'rb', M(P, S(0.3, 0.26, 0.24)), WHITE, spec=0.4)); I.append(it(r, 'rb', M(P, T(0.25, -0.1, 0), S(0.14, 0.13, 0.17)), (0.9, 0.65, 0.65)))
    sph(r, I, wp(P, (-0.05, 0.12, 0.12)), (0.12, 0.1, 0.06), BLACK)
    for sz in (-1, 1):
        sph(r, I, wp(P, (0.12, 0.1, 0.2*sz)), 0.035, BLACK); I.append(it(r, 'cone', M(P, T(-0.1, 0.25, 0.18*sz), RX(0.5*sz), S(0.04, 0.16, 0.04)), CREAM))
def parts(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.25, 0.35, 0.45), spec=0.2); table(r, I, 2.6, 0.85, 1.4, (0.6, 0.62, 0.66))
    a3 = ease((t - st(3))/0.8)
    dentures(r, I, M(T(0, 1.0, 0.1)), t, style='mixed', opn=0.2, s=0.55, base=LEAD, fly=0.25*(1 - a3) if s == 3 else 0.0)
    if s == 3:
        hippo(r, I, M(T(-1.15 + 0.3*ease((t - st(3))/0.5), 0.85, -0.25), RY(0.35), S(0.48)), t, jaw=0.6 + 0.4*math.sin(t*7))
        if t > wt(3, 'cow') - 0.1: cowhead(r, I, M(T(0.85, 1.55, -0.5), RY(-0.9), S(1.0 + 0.3*(1 - pop(t, wt(3, 'cow'))))), t)
        if t > wt(3, 'lead') - 0.1:
            u = pop(t, wt(3, 'lead')); box(r, I, (0.55, 0.96 + 0.3*(1 - u), 0.55), (0.35, 0.12, 0.22), LEAD, spec=1.2)
    if s == 4:
        for j in range(3):
            u = ease((t - st(4) - 0.12*j)/0.4); y = 1.9 - 0.75*u
            I.append(it(r, 'rb', M(T(-0.25 + 0.25*j, y, 0.35), S(0.06, 0.085, 0.05)), (0.98, 0.96, 0.9), spec=1.0, emis=0.25))
def ledger(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.1, 0.08, 0.07)); table(r, I, 2.8, 0.85, 1.6)
    for sx in (-1, 1):
        I.append(it(r, 'box', M(T(0.55*sx, 0.9, 0), RZ(-0.06*sx), S(1.0, 0.04, 1.2)), PAPER, emis=0.15))
        for q in range(7): box(r, I, (0.55*sx, 0.925, -0.45 + 0.15*q), (0.75 - 0.25*((q + (sx > 0)) % 2), 0.005, 0.03), (0.25, 0.2, 0.15))
    if t > wt(5, 'teeth') - 0.1:
        u = ease((t - wt(5, 'teeth'))/0.4); box(r, I, (0.55, 0.93, 0.0), (0.8*u + 0.01, 0.006, 0.05), RED, emis=0.6)
    for q in range(5): I.append(it(r, 'cyl', M(T(-0.9 + 0.08*q, 0.88 + 0.02*q, 0.65), S(0.09, 0.012, 0.09)), GOLD, spec=1.5))
    I.append(it(r, 'cone', M(T(0.9, 1.25, 0.3), RZ(-0.5), S(0.04, -0.6, 0.04)), WHITE, spec=0.6)); candle(r, I, (-1.1, 0.96, -0.5), t)
def myth(r, I, t, s):
    room_bg(r, I, (0.55, 0.42, 0.28)); table(r, I)
    I.append(it(r, 'box', M(T(-0.6, 1.0, 0), RY(0.2), RZ(-0.3), S(0.9, 0.08, 1.2)), (0.6, 0.12, 0.1), spec=0.4))   # big old book
    I.append(it(r, 'box', M(T(-0.6, 1.0, 0), RY(0.2), RZ(-0.3), T(0, 0.045, 0), S(0.6, 0.01, 0.4)), GOLD, emis=0.3))
    dentures(r, I, M(T(0.8, 1.05, 0.0), RY(-0.3), S(1.0 + 0.25*(s == 7))), t, style='wood', opn=0.2 + 0.25*abs(math.sin(t*10)), s=0.5)
    wigman(r, I, M(T(-1.0, 0, -1.3)), t, jaw=1.4 if s in (7, 9) else 0.5, cheer=s == 9)
def stain(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 10), (0.2, 0.1, 0.12)); table(r, I, 2.6, 0.85, 1.4)
    g = ease((t - wt(8, 'stains'))/1.2) if s == 8 else 1.0
    dentures(r, I, M(T(0, 1.0, 0.1), RY(0.25*math.sin(t*1.5))), t, style='stain', grain=g, opn=0.22, s=0.6)
    tip = 1.3*ease((t - st(8))/0.4); wineglass(r, I, (-0.75, 0.86, 0.15), tip=tip, full=1.0 - 0.6*ease((t - st(8))/0.6))
    if t > st(8) + 0.15:
        u = ease((t - st(8) - 0.15)/0.6); box(r, I, (-0.45 + 0.25*u, 0.865, 0.15), (0.6*u + 0.02, 0.01, 0.35*u + 0.02), WINE, spec=1.3)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ in ('desk', 'ledger', 'myth'):
        for j in range(30): a = RNG[3300 + j]; u = (t*0.15 + a[0]) % 1; out.append([(a[1] - .5)*5, 0.5 + 2.5*u, -1 + 2*a[2], 0.012, 1.0, 0.9, 0.7])   # dust in candle light
    burst(out, t, T_NEVER, (0, 1.2, 0.5), 3600, 110, (0.6, 0.38, 0.2))
    burst(out, t, T_BALL, (0, 1.2, 0.3), 3700, 130, (0.95, 0.25, 0.2))
    burst(out, t, wt(4, 'human'), (0, 1.3, 0.4), 3500, 80, (1.0, 0.95, 0.8), sp=1.6, r=0.04)
    if SETOF[n] == 'stain' and t > st(8) + 0.1:
        for j in range(40): a = RNG[3900 + j]; u = ((t - st(8))*1.5 + a[0]) % 1; out.append([-0.6 + 0.3*u, 1.05 - 0.2*u, 0.15 + (a[1] - .5)*0.1, 0.02, *WINE])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t): return dict(glass=np.array([0.95, 1.05, 0.25]), teeth=np.array([0.0, 1.15, 0.35]), tooth=np.array([0.3, 1.25, 0.38]),
                            hippo=np.array([-0.62, 1.32, -0.1]), lead=np.array([0.55, 1.02, 0.55]), ledger=np.array([0.55, 0.95, 0.0]),
                            book=np.array([-0.6, 1.1, 0.0]), grain=np.array([0.0, 1.12, 0.35]), wtooth=np.array([0.8, 1.1, 0.2]))
IMPACTS = [(0.05, 1.0), (T_NEVER, 1.0), (wt(1, 'wood'), 0.7), (wt(2, 'one'), 0.9), (wt(3, 'hippo'), 0.8), (wt(3, 'cow'), 0.7), (wt(3, 'lead'), 0.7),
           (wt(4, 'human'), 0.9), (wt(6, 'wood'), 0.6), (wt(7, 0), 1.0), (T_BALL, 1.0), (wt(8, 'wood'), 0.9), (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [T_NEVER, wt(4, 'human'), T_BALL]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()[f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
