"""Plane doors: movies lied, nobody can open one at cruising height (physics myth, brand TLTY 2i). Sets: cabin, film, cut, plug, tug.
Hero = generic low-poly action guy. Hidden loop detail: a tiny toy elephant already sits on the seat in the first shot (the ending: two elephants)."""
import kit
from kit import *
HERO0 = ((1.5, 1.5, 3.4), (-0.85, 1.1, 0.1), 56)
HERO = ((1.3, 1.45, 3.0), (-0.85, 1.1, 0.1), 54)
CUT0 = ((0.0, 1.3, 4.3), (0.0, 1.25, 0.0), 52)
SPEC = [
 (0, None, 'cabin', HERO0, HERO),
 (0, 'plane', 'cabin', ((-0.1, 1.5, 1.9), (-1.1, 1.2, 0.0), 50), ((-0.15, 1.45, 1.6), (-1.1, 1.2, 0.0), 48)),
 (1, None, 'cabin', ((1.9, 1.9, 3.8), (-0.85, 1.1, 0.1), 58), ((1.7, 1.8, 3.4), (-0.85, 1.1, 0.1), 56)),
 (1, 'open', 'cabin', ((0.2, 1.35, 1.2), (-1.1, 1.2, 0.2), 48), ((0.1, 1.3, 1.0), (-1.1, 1.2, 0.2), 46)),
 (2, None, 'film', ((1.6, 1.6, 3.5), (-0.9, 1.2, 0.0), 58), ((1.4, 1.5, 3.1), (-0.9, 1.2, 0.0), 56)),
 (2, 'sucked', 'film', ((1.0, 2.1, 3.6), (-1.1, 1.1, 0.0), 60), ((0.7, 2.0, 3.2), (-1.1, 1.1, 0.0), 58)),
 (3, None, 'cut', CUT0, ((0.0, 1.3, 3.9), (0.0, 1.25, 0.0), 52)),
 (3, 'hard', 'cut', ((-0.6, 1.25, 2.6), (0.0, 1.2, 0.0), 50), ((-0.5, 1.25, 2.3), (0.0, 1.2, 0.0), 48)),
 (4, None, 'cut', ((0.9, 1.4, 3.6), (0.0, 1.2, 0.0), 52), ((0.8, 1.4, 3.3), (0.0, 1.2, 0.0), 52)),
 (4, 'like', 'plug', ((0.0, 1.25, 1.9), (0.0, 0.3, 0.0), 50), ((0.0, 1.15, 1.7), (0.0, 0.3, 0.0), 48)),
 (5, None, 'cut', ((0.6, 1.4, 3.8), (0.2, 1.2, 0.0), 52), ((0.5, 1.4, 3.4), (0.2, 1.2, 0.0), 52)),
 (5, 'inward', 'cut', ((1.2, 1.6, 3.0), (0.3, 1.2, 0.0), 50), ((1.1, 1.6, 2.7), (0.3, 1.2, 0.0), 48)),
 (6, None, 'cabin', ((1.2, 1.4, 3.4), (-0.5, 1.2, 0.4), 54), ((1.0, 1.4, 3.0), (-0.5, 1.25, 0.4), 52)),
 (6, 'hero', 'cabin', ((0.2, 1.0, 2.4), (-0.45, 1.35, 0.4), 50), ((0.15, 1.0, 2.2), (-0.45, 1.4, 0.4), 48)),
 (7, None, 'cabin', ((-0.15, 1.7, 1.6), (-0.45, 1.62, 0.4), 44), ((-0.2, 1.7, 1.45), (-0.45, 1.62, 0.4), 40)),
 (8, None, 'tug', ((-0.3, 2.8, 12.5), (-0.3, 1.1, 0.0), 58), ((-0.3, 2.6, 11.5), (-0.3, 1.1, 0.0), 58)),
 (8, 'two', 'tug', ((-0.6, 1.4, 4.4), (-1.4, 1.0, 0.0), 54), ((-0.6, 1.3, 4.0), (-1.4, 1.0, 0.0), 52)),
 (9, None, 'cabin', ((1.9, 1.8, 3.9), (-0.85, 1.15, 0.1), 58), ((1.7, 1.7, 3.5), (-0.85, 1.15, 0.1), 56)),
 (10, None, 'cabin', ((1.7, 1.6, 3.6), (-0.85, 1.15, 0.1), 56), HERO),
 (10, 'hoped', 'cabin', HERO, HERO0),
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
HULL = (0.86, 0.86, 0.84); DOOR = (0.78, 0.8, 0.82); SEAT = (0.15, 0.25, 0.55); CARPET = (0.3, 0.32, 0.4); SKYC = (0.45, 0.72, 1.0)
ELE = (0.55, 0.56, 0.6); TANK = (0.12, 0.12, 0.13); AIR = (0.35, 0.75, 1.0)
BGS = dict(cabin=(0.1, 0.11, 0.15), film=(0.22, 0.06, 0.04), cut=(0.06, 0.1, 0.2), plug=(0.08, 0.12, 0.16), tug=(0.42, 0.66, 0.92))
def BG_FOR(t): return BGS.get(SETOF[shot_of(t)[1]], (0.1, 0.1, 0.15))
def SHADOW_FOR(n, t): return ((0, 1.0, 0), 5.0)
FOG = (14.0, 50.0)
T_NOPE = wt(8, 'nope'); T_YANK = wt(2, 'yank'); T_HARD = wt(3, 'hard')
def pop(t, t0, d=0.25): return max(0.0, eob((t - t0)/d)) if t > t0 else 0.0
def redx(r, I, p, u, s=1.0):
    if u <= 0.01: return
    for a in (0.785, -0.785): I.append(it(r, 'box', M(T(*p), S(s*(2 - u)), RZ(a), S(1.5*u + .01, 0.2, 0.06)), (0.95, 0.08, 0.08), emis=0.5))
def burst(out, t, t0, c, base, n=110, col=(1.0, 0.7, 0.2), d=0.7, sp=2.4, r=0.06):
    u = t - t0
    if not 0 < u < d: return
    for j in range(n): a = RNG[base + j]; th = a[1]*6.283; q = sp*(0.4 + a[2]); out.append([c[0] + q*u*math.cos(th), c[1] + q*u*math.sin(th) + 0.8*u - 2.5*u*u, c[2] + (a[3] - .3)*1.5*u, r*(1 - u/d) + .002, *col])
def build(r): kit.build(r)

def elephant(r, I, P, t, s=1.0, sway=0.0, toy=False):
    Q = M(P, S(s)); col = (0.72, 0.62, 0.78) if toy else ELE
    I.append(it(r, 'sph', M(Q, T(0, 1.15, 0), S(0.95, 0.62, 0.58)), col, spec=0.3))
    for (x, z) in ((-0.55, -0.3), (-0.55, 0.3), (0.55, -0.3), (0.55, 0.3)):
        ph = math.sin(t*9 + x*3 + z)*sway
        cyl(r, I, wp(Q, (x, 1.0, z)), wp(Q, (x + 0.12*ph, 0.0, z)), 0.17, col)
    h = wp(Q, (1.05, 1.45, 0)); sph(r, I, h, 0.42*s, col)
    for sz in (-1, 1): I.append(it(r, 'sph', M(Q, T(0.95, 1.5, sz*0.42), S(0.12, 0.38, 0.32)), mix(col, (0.9, 0.6, 0.6), 0.25)))
    p0 = (1.35, 1.35, 0)
    for k in range(5):
        a = 0.35*k + 0.25*math.sin(t*5 + k)*sway; p1 = (p0[0] + 0.14*math.cos(-1.2 - a), p0[1] + 0.16*math.sin(-1.2 - a), 0)
        cyl(r, I, wp(Q, p0), wp(Q, p1), 0.075*(1 - 0.1*k), col); p0 = p1
    for sz in (-1, 1): sph(r, I, wp(Q, (1.32, 1.58, sz*0.2)), 0.05*s, BLACK)
    if not toy:
        for sz in (-1, 1): spike(r, I, wp(Q, (1.3, 1.25, sz*0.14)), wp(Q, (1.6, 1.15, sz*0.2)), 0.04*s, WHITE)
def hero(r, I, t, pull=0.0, jaw=0.0, x=-0.5, flex=False, lean=None, flail=False, face=-math.pi/2, z=-0.8):
    P = M(T(x, 0.0, z), RY(face))
    hd = None if (flex or flail) else [(-1.08, 1.2, -0.3 + 0.02*math.sin(t*40)*pull), (-1.08, 1.05, -0.38)]
    person(r, I, P, t, coat=TANK, legs=(0.2, 0.25, 0.18), hair=(0.12, 0.08, 0.05), wide=1.3, jaw=jaw, lean=(0.22*pull if lean is None else lean),
           hands=hd, cheer=flex or flail, arms=0.0)
    box(r, I, wp(P, (0, 1.74, 0)), (0.36, 0.05, 0.36), RED, rot=RY(face))   # bandana
def cabin_shell(r, I, t, hole=False, door_out=0.0):
    box(r, I, (0.2, -0.05, 0), (3.4, 0.1, 9), CARPET, spec=0.15)
    box(r, I, (0.2, 2.55, 0), (3.4, 0.1, 9), HULL, spec=0.3)
    box(r, I, (0.2, 2.35, -0.9), (2.6, 0.12, 0.25), (1, 1, 0.9), emis=0.6)
    box(r, I, (0.2, 1.25, -4.4), (3.4, 2.6, 0.1), (0.7, 0.7, 0.72))
    for (z0, z1) in ((-4.4, -0.6), (0.6, 4.4)): box(r, I, (-1.2, 1.25, (z0 + z1)/2), (0.1, 2.6, z1 - z0), HULL, spec=0.4)
    box(r, I, (-1.2, 2.3, 0), (0.1, 0.5, 1.2), HULL, spec=0.4)
    for z in (-1.6, -2.5, -3.4, 1.4, 2.3):
        box(r, I, (-1.14, 1.45, z), (0.03, 0.42, 0.3), SKYC, emis=0.9)
        box(r, I, (-1.13, 1.45 + 0.12*math.sin(t*3 + z), z + 0.02), (0.02, 0.06, 0.26), (1, 1, 1), emis=0.7)
    box(r, I, (-1.12, 2.18, 0), (0.04, 0.14, 0.4), (0.95, 0.1, 0.1), emis=0.9)                          # EXIT sign
    for z in (-1.6, -2.5, -3.4):
        box(r, I, (-0.65, 0.45, z), (0.9, 0.12, 0.55), SEAT); box(r, I, (-0.65, 0.95, z - 0.27), (0.9, 1.0, 0.12), SEAT)
    if hole:
        box(r, I, (-1.4, 1.0, 0), (0.04, 2.0, 1.2), SKYC, emis=1.0)
        for k in range(3): box(r, I, (-1.35, 0.4 + 0.6*k, ((t*2.5 + 0.4*k) % 1.6) - 0.8), (0.03, 0.15, 0.4), (1, 1, 1), emis=1.0)
    else:
        P = M(T(-1.17 - door_out, 1.0, 0.0), RY(door_out*2.5))
        I.append(it(r, 'box', M(P, T(0.01, 0, 0), S(0.08, 2.1, 1.3)), (0.2, 0.22, 0.26), spec=0.4))
        I.append(it(r, 'box', M(P, T(0.03, 0, 0), S(0.08, 1.92, 1.12)), (0.93, 0.95, 1.0), spec=0.9))
        I.append(it(r, 'box', M(P, T(0.08, 0.15, -0.38), S(0.08, 0.5, 0.09)), RED, emis=0.4))
        I.append(it(r, 'box', M(P, T(0.08, -0.35, 0.0), S(0.03, 0.06, 0.9)), (0.95, 0.75, 0.1), emis=0.4))
        I.append(it(r, 'box', M(P, T(0.05, 0.5, -0.2), S(0.03, 0.2, 0.2)), SKYC, emis=0.8))
def cabin(r, I, t, s):
    cabin_shell(r, I, t)
    elephant(r, I, M(T(-0.75, 0.52, -1.55), RY(-0.4)), t, s=0.13, toy=True)    # hidden loop detail
    if s in (0, 10): hero(r, I, t, pull=1.0 + 0.3*math.sin(t*12), jaw=1.2)
    elif s == 1:
        hero(r, I, t, pull=1.2 + 0.3*math.sin(t*14), jaw=1.4)
        if t > wt(1, 'nobody') - 0.05: redx(r, I, (-1.0, 1.4, 0.55), pop(t, wt(1, 'nobody')), 0.5)
    elif s == 6: hero(r, I, t, flex=True, jaw=0.3 + 0.5*pop(t, wt(6, 'hero')), x=-0.45, face=0.35, z=0.4)
    elif s == 7: hero(r, I, t, flex=True, jaw=1.6, x=-0.45, face=0.35, z=0.4)
    elif s == 9: hero(r, I, t, pull=0.6, jaw=0.6)
def film(r, I, t, s):
    tY = T_YANK; u = cl((t - tY)/0.5) if t > tY else 0.0
    cabin_shell(r, I, t, hole=u > 0.15, door_out=1.8*u*u)
    if u <= 0.15 or True:
        pass
    sh = 0.08*math.sin(t*37) if t > tY else 0.0
    hero(r, I, t, flail=t > tY, jaw=1.6 if t > tY else 0.8, x=-0.5 - 0.35*u + sh, lean=-0.35*u, z=-0.8 + 0.6*u)
    if t > tY:   # flying seats + luggage toward the hole
        for k in range(4):
            q = ((t - tY)*0.9 + 0.25*k) % 1.0
            box(r, I, (0.9 - 2.1*q, 0.6 + 0.9*k*0.3 + 0.3*math.sin(t*6 + k), -1.2 + 0.8*k), (0.35, 0.25, 0.25), (0.6, 0.4, 0.2), rot=RZ(t*5 + k))
def wall_section(r, I, t, door_dx=0.0, door_rot=0.0, air=True):
    """Side cutaway: wall = vertical slab at x=0 (inside = +x right, outside = -x left). Stepped plug door."""
    box(r, I, (0.0, -0.05, 0), (6, 0.1, 2.5), (0.12, 0.14, 0.2))
    box(r, I, (0.06, 2.7, 0), (0.12, 1.2, 1.0), HULL, spec=0.4); box(r, I, (-0.06, 2.64, 0), (0.12, 1.32, 1.0), HULL, spec=0.4)
    box(r, I, (0.06, 0.15, 0), (0.12, 0.3, 1.0), HULL, spec=0.4); box(r, I, (-0.06, 0.21, 0), (0.12, 0.42, 1.0), HULL, spec=0.4)
    P = M(T(door_dx, 1.2, 0), RZ(door_rot))
    I.append(it(r, 'box', M(P, T(0.06, 0, 0), S(0.12, 1.8, 0.9)), DOOR, spec=0.9))
    I.append(it(r, 'box', M(P, T(-0.06, 0, 0), S(0.12, 1.56, 0.9)), mix(DOOR, (0.5, 0.55, 0.6), 0.4), spec=0.9))
    I.append(it(r, 'box', M(P, T(0.14, 0, 0.0), S(0.04, 0.3, 0.06)), RED, emis=0.3))
    box(r, I, (-1.3, 1.3, -0.6), (2.4, 2.6, 0.05), (0.05, 0.08, 0.2))      # outside: thin dark sky
    box(r, I, (1.3, 1.3, -0.6), (2.4, 2.6, 0.05), (0.22, 0.25, 0.32))      # inside: cabin
def cut(r, I, t, s):
    if s == 5:
        a = wt(5, 'pull'); b = wt(5, 'inward')
        dx = 0.4*ease((t - a)/0.5); rot = 0.6*ease((t - b - 0.2)/0.6)
        wall_section(r, I, t, door_dx=dx, door_rot=rot)
        if t > a: arrow_side(r, I, (0.25, 1.2, 0.5), 0.7*pop(t, a) + 0.01, (0.2, 0.9, 0.35), right=True)
    else:
        wall_section(r, I, t)
        for k, y in enumerate((0.6, 1.2, 1.8)):
            u = pop(t, st(3) + 0.15 + 0.1*k)
            arrow_side(r, I, (1.1, y, 0.5), 0.8*u + 0.01, (0.95, 0.25, 0.15), right=False, w=0.13 + (0.06 if t > T_HARD else 0))
        if s == 4:
            u = pop(t, wt(4, 'bigger'))
            for y in (2.1, 0.3): box(r, I, (0.14, y, 0.48), (0.04, 0.06 + 0.08*math.sin(t*12)*u, 0.04), (1, 0.85, 0.1), emis=0.9*u)
def arrow_side(r, I, base, L, col, right=True, w=0.12):
    d = np.array([1.0 if right else -1.0, 0, 0]); b = np.asarray(base, float); tip = b + d*L
    cyl(r, I, b, tip - d*0.2, w*0.45, col, emis=0.5); spike(r, I, tip - d*0.2, tip, w*1.4, col, emis=0.5)
def plug(r, I, t, s):
    box(r, I, (0, -0.05, 0), (4, 0.1, 3), (0.85, 0.85, 0.88), spec=1.0)
    box(r, I, (0, 0.0, 0), (1.6, 0.04, 1.2), (0.92, 0.94, 0.97), spec=1.6)
    I.append(it(r, 'cyl', M(T(0, 0.02, 0), S(0.12, 0.05, 0.12)), BLACK))
    I.append(it(r, 'cyl', M(T(0, 0.04 + 0.01*math.sin(t*20), 0), S(0.2, 0.06, 0.2)), (0.2, 0.2, 0.22), spec=1.2))
    box(r, I, (0, 0.45, 0), (1.5, 0.8, 1.1), (0.3, 0.6, 0.95), alpha=0.45, order=1)
    for k in range(3): arrow_side_y(r, I, (-0.3 + 0.3*k, 0.85, 0.2), 0.55*pop(t, wt(4, 'like') + 0.1*k) + 0.01)
def arrow_side_y(r, I, base, L, col=(0.95, 0.25, 0.15), w=0.1):
    b = np.asarray(base, float); d = np.array([0, -1.0, 0]); tip = b + d*L
    cyl(r, I, b, tip - d*0.15, w*0.45, col, emis=0.5); spike(r, I, tip - d*0.15, tip, w*1.4, col, emis=0.5)
def tug(r, I, t, s):
    box(r, I, (0, -0.05, 0), (14, 0.1, 6), (0.45, 0.6, 0.3), spec=0.1)
    a = T_NOPE; slide = 0.5*ease((t - wt(8, 'pulling'))/1.2)
    hx = 1.5 - slide
    P = M(T(hx, 0.0, 0.3), RY(-math.pi/2))
    hand = (hx - 0.5, 1.05, 0.3)
    person(r, I, P, t, coat=TANK, legs=(0.2, 0.25, 0.18), hair=(0.12, 0.08, 0.05), wide=1.3, jaw=1.5, lean=0.45, hands=[hand, (hand[0] + 0.05, 1.0, 0.25)])
    box(r, I, wp(P, (0, 1.74, 0)), (0.36, 0.05, 0.36), RED, rot=RY(-math.pi/2))
    dx = hx - 0.5 - 0.6; box(r, I, (dx, 1.0, 0.3), (0.08, 1.6, 0.9), DOOR, spec=0.9)            # the door, held by the rope
    cyl(r, I, (dx + 0.04, 1.05, 0.3), hand, 0.03, (0.8, 0.65, 0.4))
    e1 = dx - 1.7; e2 = e1 - 1.6
    cyl(r, I, (dx - 0.04, 1.05, 0.3), (e1 + 0.6, 1.05, 0.3), 0.035, (0.8, 0.65, 0.4))
    cyl(r, I, (e1 - 0.8, 1.05, 0.3), (e2 + 0.6, 1.05, 0.3), 0.035, (0.8, 0.65, 0.4))
    for e in (e1, e2): elephant(r, I, M(T(e, 0, 0.3), RY(math.pi)), t, s=0.85, sway=1.0)
def arrows(t): return []
def particles(t):
    n = shot_of(t)[1]; out = []; s_ = SETOF[n]
    if s_ == 'film' and t > T_YANK:
        for j in range(160):
            a = RNG[3300 + j]; u = ((t - T_YANK)*1.4 + a[0]) % 1
            out.append([1.2 - 2.6*u, 0.3 + 1.8*a[1], -1.5 + 3.0*a[2]*(1 - u), 0.025, 1.0, 1.0, 1.0])
    if s_ in ('cut',):
        for j in range(90):
            a = RNG[1200 + j]; out.append([0.3 + 1.8*a[0] + 0.04*math.sin(t*9 + j), 0.4 + 1.6*a[1] + 0.04*math.cos(t*7 + j), 0.2 + 0.3*a[2], 0.03, *AIR])
        for j in range(12):
            a = RNG[1400 + j]; out.append([-0.4 - 1.6*a[0], 0.4 + 1.6*a[1], 0.2, 0.03, *AIR])
    burst(out, t, wt(1, 'nobody'), (-1.0, 1.4, 0.5), 3600, 100, (0.95, 0.2, 0.15))
    burst(out, t, T_NOPE, (0.0, 1.8, 0.3), 3700, 130, (0.3, 1.0, 0.5))
    if s_ == 'tug':
        for j in range(40):
            a = RNG[2000 + j]; u = (t*1.5 + a[0]) % 1
            out.append([1.6 + 0.4*u, 0.05 + 0.3*u*a[1], 0.1 + 0.4*a[2], 0.03*(1 - u), 0.6, 0.5, 0.35])
    return np.array(out, 'f4') if out else np.zeros((0, 7), 'f4')
def anchors(t):
    return dict(door=np.array([-1.15, 1.6, 0.3]), handle=np.array([-1.1, 1.15, -0.38]), toy=np.array([-0.75, 0.75, -1.55]),
                inner=np.array([0.12, 2.1, 0.45]), outside=np.array([-1.0, 1.5, 0.0]), inside=np.array([1.0, 1.5, 0.0]),
                plug=np.array([0.0, 0.08, 0.0]), elephants=np.array([-2.5, 2.0, 0.3]), hero=np.array([0.0, 1.9, 0.0]))
IMPACTS = [(0.05, 1.0), (wt(1, 'nobody'), 1.0), (T_YANK, 1.0), (wt(2, 'sucked'), 0.8), (T_HARD, 1.0), (wt(4, 'bigger'), 0.7),
           (wt(4, 'plug'), 0.7), (wt(5, 'inward'), 0.7), (wt(6, 'hero'), 0.8), (wt(7, 0), 1.0), (T_NOPE, 1.0), (wt(8, 'elephants'), 1.0),
           (wt(9, 'chad'), 0.7), (wt(9, 'soyjak'), 0.7)]
GLITCH = [T_YANK, T_HARD, T_NOPE]
IMPACTS = sorted(IMPACTS); GLITCH = sorted(GLITCH)
def scene_items(r, t, opts):
    n = shot_of(t)[1]; I = []; f = SETOF[n]; globals()[f](r, I, t, SOF[n]); return I
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
camera = make_camera(shot_of, C, IMPACTS, vis)
