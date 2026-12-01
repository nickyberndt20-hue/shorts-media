import numpy as np, math, json
import gl3d as g
from gl3d import T, S, R, M

TM = json.load(open('./timing.json'))
WORDS = TM['words']; SENTS = TM['sents']; DUR = TM['total']
def wt(sent, word, which='t0', occ=0):
    k = 0
    for w in WORDS:
        if w['s'] == sent and w['w'].strip('.,?!:').lower().startswith(word.lower()):
            if k == occ: return w[which]
            k += 1
    raise KeyError((sent, word))
def cl(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, x):
    if b == a: return 1.0 if x >= a else 0.0
    t = cl((x-a)/(b-a)); return t*t*(3-2*t)
def ease(t): t = cl(t); return t*t*t*(t*(6*t-15)+10)
def eob(t): t = cl(t); c = 1.7; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

NAMES = ['hook', 'pipes', 'pump', 'notclose', 'morning', 'dribble', 'giant', 'sneaky', 'lift',
         'gravity', 'taller', 'wait', 'nope', 'rush', 'power', 'end']
SHOT_T = [0.0] + [st(i) - 0.08 for i in range(1, len(NAMES))] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def SH(n): return SHOT_T[NAMES.index(n)], SHOT_T[NAMES.index(n)+1]

T_TANK = wt(0, 'tank'); T_LEGS = wt(0, 'legs'); T_SHOWER0 = wt(0, 'shower')
T_PIPES = wt(1, 'pipes'); T_EVERY = wt(1, 'every'); T_HOUSE = wt(1, 'house')
T_PUMP2 = wt(2, 'pump'); T_PUSHES = wt(2, 'pushes')
T_NOT = wt(3, 'not')
T_SEVEN = wt(4, 'seven'); T_SHOWERS4 = wt(4, 'showers'); T_ONCE = wt(4, 'once')
T_KEEP = wt(5, 'keep'); T_DRIBBLE = wt(5, 'dribble')
T_GIANT = wt(6, 'giant'); T_EXPENSIVE = wt(6, 'expensive')
T_SNEAKY = wt(7, 'sneaky')
T_LIFTED = wt(8, 'lifted'); T_HIGH = wt(8, 'high')
T_GRAVITY = wt(9, 'gravity'); T_PUSHES9 = wt(9, 'pushes'); T_PIPES9 = wt(9, 'pipes')
T_TALLER = wt(10, 'taller'); T_HARDER = wt(10, 'harder')
T_WAIT = wt(11, 'wait'); T_BREAK = wt(11, 'break')
T_NOPE = wt(12, 'nope'); T_SMALL = wt(12, 'small'); T_NIGHT = wt(12, 'night')
T_RUSH = wt(13, 'rush'); T_HEAVY = wt(13, 'heavy')
T_POWER = wt(14, 'power'); T_FLOWING = wt(14, 'flowing'); T_DAY = wt(14, 'day')
T_GRAV15 = wt(15, 'gravity')
T_BALL = T_LIFTED        # audio.py: breakdown drops into the reveal
WILD_I = 7

# ---------------- layout ----------------
PX = -7.0             # pump house
TX = -3.5             # tower
HXS = [1.5, 3.6, 5.7, 7.8]
PY, PZ = 0.25, 1.4    # main pipe height / z
TR, TH = 1.3, 2.2     # tank radius / height
XEND = 8.4

def leg_h(t):
    n = shot_of(t)[1]
    if n == 'lift': return 6.0*ease((t - T_LIFTED + 0.1)/(T_HIGH + 0.3 - T_LIFTED))
    if n == 'gravity': return 6.0
    if n == 'taller': return 6.0 + 2.5*eob((t - T_TALLER + 0.05)/0.6)
    if n in ('sneaky',): return 0.0
    return 8.5
def tower_vis(t):
    n = shot_of(t)[1]
    if n in ('pipes', 'pump', 'notclose', 'morning', 'dribble', 'giant'): return 0.0
    if n == 'sneaky': return eob((t - T_SNEAKY + 0.15)/0.35)
    return 1.0
def level(t):
    n = shot_of(t)[1]
    if n == 'nope': return 0.4 + 0.55*ease((t - T_SMALL)/(en(12) - T_SMALL))
    if n == 'rush': return 0.95 - 0.4*ease((t - st(13))/(en(13) - st(13)))
    if n == 'power': return 0.55 - 0.2*ease((t - T_FLOWING)/(en(14) + 0.3 - T_FLOWING))
    if n == 'wait': return 0.4
    if n == 'end': return 0.8
    return 0.85
def pump_scale(t):
    n = shot_of(t)[1]
    if n == 'giant': return 1.0 + 1.6*eob((t - T_GIANT + 0.05)/0.5)
    if n == 'sneaky': return 2.6 - 1.6*ease((t - st(7))/0.5)
    return 1.0
def pump_speed(t):
    n = shot_of(t)[1]
    return dict(hook=0.6, pipes=1.0, pump=1.2, notclose=1.0, morning=1.6, dribble=3.0, giant=1.5, sneaky=0.8, lift=0.6,
                gravity=0.5, taller=0.5, wait=0.0, nope=1.2, rush=0.6, power=0.0, end=0.6)[n]
def pump_heat(t):
    n = shot_of(t)[1]
    if n == 'dribble': return ss(T_KEEP - 0.4, T_KEEP, t)*(0.7 + 0.3*math.sin(t*20))
    if n == 'power': return ss(T_POWER - 0.2, T_POWER, t)*(0.5 + 0.5*(math.sin(t*14) > 0))
    return 0.0
def night(t):
    n = shot_of(t)[1]
    if n == 'nope': return ss(T_NOPE, T_SMALL, t)
    if n == 'rush': return 1 - ss(st(13) - 0.1, st(13) + 0.5, t)
    return 0.0
def jet(t):
    n = shot_of(t)[1]
    if n == 'hook': return 1.0
    if n == 'pipes': return 0.5*ss(T_HOUSE - 0.3, T_HOUSE, t)
    if n in ('pump', 'notclose'): return 0.55
    if n == 'morning': return 0.55 + 0.45*ss(T_SHOWERS4 - 0.2, T_ONCE, t)
    if n == 'dribble': return 1.0 - 0.9*ease((t - T_KEEP + 0.2)/0.5)
    if n in ('giant', 'sneaky'): return 0.1
    if n == 'lift': return 0.1 + 0.8*ease((t - T_LIFTED)/(T_HIGH + 0.3 - T_LIFTED))
    if n == 'gravity': return 0.9
    if n == 'taller': return 0.9 + 0.35*eob((t - T_TALLER + 0.05)/0.6)
    if n == 'wait': return 1.2
    if n == 'nope': return 1.2*(1 - ss(T_NOPE, T_SMALL, t))
    if n == 'rush': return 1.2*ss(st(13), T_RUSH, t)
    return 1.15
def sun(t):
    n = shot_of(t)[1]
    if n == 'notclose': return ss(st(3), en(3) + 0.3, t)*0.8
    if n == 'morning': return 0.8 + 0.2*ss(st(4), T_SEVEN, t)
    return 1.0

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(48)); r.mesh('sph', g.sphere(16, 24)); r.mesh('ico', g.icosphere())

def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col, cutx=1e5); d.update(kw); return d

GRASS = (0.42, 0.66, 0.36); PIPE = (0.78, 0.82, 0.86); WATER = (0.25, 0.55, 0.95); STEEL = (0.70, 0.73, 0.78)
HOUSE_C = [(0.95, 0.80, 0.55), (0.75, 0.85, 0.95), (0.95, 0.70, 0.65), (0.80, 0.92, 0.75)]
ROOF = (0.70, 0.25, 0.20); PUMPC = (0.55, 0.58, 0.64)

def cylY(x, y0, y1, z, rad): return M(T(x, y0, z), S(rad, max(1e-3, y1 - y0), rad))
def cylX(x0, x1, y, z, rad): return M(T(x0, y, z), R((0, 0, 1), -math.pi/2), S(rad, x1 - x0, rad))
def cylZ(x, y, z0, z1, rad): return M(T(x, y, z0), R((1, 0, 0), math.pi/2), S(rad, z1 - z0, rad))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']
    I = [it(r, 'sph', M(T(*e), S(500)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(400, 1.0, 400)), GRASS, spec=0.05))
    # road in front of houses
    I.append(it(r, 'box', M(T(2, 0.005, 3.2), S(40, 0.01, 1.6)), (0.35, 0.36, 0.38), spec=0.1))
    # sun
    sy = -2 + 14*sun(t)
    I.append(it(r, 'sph', M(T(30, sy, -60), S(4.5)), (1.0, 0.85, 0.4), emis=1.0, noshadow=True))
    nt = night(t)
    if nt > 0.01: I.append(it(r, 'sph', M(T(-25, 26, -60), S(3.0)), (0.95, 0.95, 1.0), emis=1.0, alpha=nt, order=0, noshadow=True))
    # houses
    for i, hx in enumerate(HXS):
        hc = HOUSE_C[i]
        I.append(it(r, 'box', M(T(hx, 0.6, 0), S(1.5, 1.2, 1.5)), hc, spec=0.15))
        I.append(it(r, 'box', M(T(hx, 1.2, 0), R((1, 0, 0), math.pi/4), S(1.7, 0.95, 0.95)), ROOF, spec=0.2))
        wc = tuple(lerp((0.35, 0.5, 0.65), (1.0, 0.85, 0.4), nt))
        for wx_ in (-0.38, 0.38):
            I.append(it(r, 'box', M(T(hx + wx_, 0.75, 0.755), S(0.36, 0.36, 0.02)), wc, emis=0.9*nt, spec=0.8))
        I.append(it(r, 'box', M(T(hx, 0.35, 0.755), S(0.3, 0.6, 0.02)), (0.45, 0.3, 0.2)))
        # shower head on the roof
        I.append(it(r, 'cyl', cylY(hx, 1.5, 1.95, 0, 0.05), PIPE, spec=0.8))
        I.append(it(r, 'cyl', cylY(hx, 1.92, 1.98, 0, 0.13), STEEL, spec=0.9))
        # branch pipe
        I.append(it(r, 'cyl', cylZ(hx, PY, 0.75, PZ, 0.09), PIPE, alpha=0.55, spec=1.0, order=1, noshadow=True))
    # main pipe (see-through)
    I.append(it(r, 'cyl', cylX(PX + 0.6, XEND, PY, PZ, 0.14), PIPE, alpha=0.42, spec=1.0, fres=0.3, order=1, noshadow=True))
    # pump house
    ps = pump_scale(t); ph = pump_heat(t)
    pc = tuple(lerp(PUMPC, (1.0, 0.25, 0.15), ph))
    I.append(it(r, 'box', M(T(PX, 0.7*ps, 0.4), S(1.4*ps, 1.4*ps, 1.4*ps)), pc, spec=0.4, emis=0.4*ph))
    I.append(it(r, 'box', M(T(PX, 1.4*ps + 0.05*ps, 0.4), S(1.6*ps, 0.1*ps, 1.6*ps)), (0.3, 0.32, 0.36)))
    ang = PUMP_ANG(t)
    wc = (0.2, 0.75, 1.0) if ph < 0.3 else (1.0, 0.85, 0.2)
    hubM = M(T(PX, 0.75*ps, 0.4 + 0.7*ps), R((0, 0, 1), ang))
    I.append(it(r, 'cyl', hubM @ M(R((1, 0, 0), math.pi/2), S(0.45*ps, 0.06*ps, 0.45*ps)), (0.25, 0.27, 0.3), spec=0.8))
    for kk in range(4):
        I.append(it(r, 'box', hubM @ M(R((0, 0, 1), kk*math.pi/4), T(0, 0, 0.09*ps), S(0.8*ps, 0.12*ps, 0.04*ps)), wc, emis=0.5, spec=0.6))
    I.append(it(r, 'cyl', cylZ(PX, PY, 0.4 + 0.7*ps, PZ, 0.12), PIPE, alpha=0.55, order=1, noshadow=True))
    # tower
    tv = tower_vis(t)
    if tv > 0.01:
        lh = leg_h(t); y0 = lh
        for (lx, lz) in [(-0.9, -0.9), (0.9, -0.9), (-0.9, 0.9), (0.9, 0.9)]:
            if lh > 0.05:
                I.append(it(r, 'cyl', cylY(TX + lx*tv, 0, lh, lz*tv, 0.1), STEEL, spec=0.7))
        if lh > 0.5:
            for frac in (0.33, 0.66):
                yy = lh*frac
                for (x0, z0, x1, z1) in [(-0.9, -0.9, 0.9, -0.9), (-0.9, 0.9, 0.9, 0.9)]:
                    I.append(it(r, 'cyl', cylX(TX + x0, TX + x1, yy, z0, 0.04), STEEL))
                for xx in (-0.9, 0.9):
                    I.append(it(r, 'cyl', cylZ(TX + xx, yy, -0.9, 0.9, 0.04), STEEL))
        # riser pipe (see-through)
        I.append(it(r, 'cyl', cylY(TX, PY, y0 + 0.05, 0, 0.15), PIPE, alpha=0.42, spec=1.0, fres=0.3, order=1, noshadow=True))
        I.append(it(r, 'cyl', cylZ(TX, PY, 0, PZ, 0.13), PIPE, alpha=0.42, order=1, noshadow=True))
        # tank: water inside + glassy shell + roof
        lv = level(t)
        I.append(it(r, 'cyl', M(T(TX, y0, 0), S(TR*tv, 0.06, TR*tv)), STEEL, spec=0.6))
        I.append(it(r, 'cyl', M(T(TX, y0 + 0.06, 0), S((TR - 0.07)*tv, max(0.02, (TH - 0.12)*lv*tv), (TR - 0.07)*tv)), WATER, spec=1.2, shin=90, emis=0.15))
        I.append(it(r, 'cyl', M(T(TX, y0, 0), S(TR*tv, TH*tv, TR*tv)), (0.85, 0.9, 0.95), alpha=0.28, spec=1.2, fres=0.5, order=2, noshadow=True))
        I.append(it(r, 'sph', M(T(TX, y0 + TH*tv, 0), S(TR*tv, 0.55*tv, TR*tv)), (0.82, 0.85, 0.9), spec=0.8))
        for ring in (0.0, 1.0):
            I.append(it(r, 'cyl', M(T(TX, y0 + TH*ring*tv - 0.04, 0), S((TR + 0.03)*tv, 0.08, (TR + 0.03)*tv)), (0.55, 0.58, 0.64), spec=0.8))
    return I

_TG = np.arange(0, DUR + 1, 1/240.0)
_AG = np.concatenate([[0], np.cumsum([pump_speed(x)*9.0 for x in _TG[:-1]])/240.0])
def PUMP_ANG(t): return float(np.interp(t, _TG, _AG))

def flows(t):
    """list of (p0, p1, speed, density) water streams inside pipes"""
    n = shot_of(t)[1]; F = []
    main0 = np.array([PX + 0.6, PY, PZ]); mid = np.array([TX, PY, PZ]); end_ = np.array([XEND, PY, PZ])
    sp = pump_speed(t)
    if tower_vis(t) < 0.5 or n == 'sneaky':
        if n in ('pipes',): F.append((main0, end_, 3.0*ss(T_PIPES - 0.3, T_PIPES, t), 1.0))
        elif n in ('pump', 'notclose', 'morning'): F.append((main0, end_, 2.5*sp, 1.0))
        elif n == 'dribble': F.append((main0, end_, 4.0*(1 - 0.85*ss(T_KEEP - 0.2, T_KEEP + 0.4, t)), 0.35 + 0.65*(1 - ss(T_KEEP, T_KEEP + 0.4, t))))
        elif n in ('giant', 'sneaky'): F.append((main0, end_, 0.6, 0.3))
        return F
    lh = leg_h(t); top = np.array([TX, lh, 0]); bot = np.array([TX, PY, 0])
    out_ = jet(t)
    if n == 'nope' and night(t) > 0.5:
        F.append((main0, mid, 3.0, 1.0)); F.append((bot, top, 3.0, 1.0)); return F
    if sp > 0.05: F.append((main0, mid, 1.5*sp, 0.8))
    if out_ > 0.05 and lh > 0.5:
        F.append((top, bot, 4.0*out_, 1.0)); F.append((bot, mid, 4.0*out_, 1.0)); F.append((mid, end_, 4.0*out_, 1.0))
    return F

RNG = np.random.default_rng(7)
PS = RNG.random((8000, 7))
def particles(t):
    k, n, a, b = shot_of(t); out = []
    off = 0
    for (p0, p1, spd, dens) in flows(t):
        L_ = float(np.linalg.norm(p1 - p0))
        if L_ < 0.05 or dens < 0.02: continue
        cnt = int(26*L_*dens)
        sd = PS[off:off + cnt]; off = (off + cnt) % 6000
        u = ((t*spd + sd[:, 0]*L_) % L_)/L_
        p = p0[None, :] + (p1 - p0)[None, :]*u[:, None]
        p = p + (sd[:, 1:4] - 0.5)*0.12
        out.append(np.hstack([p, np.full((cnt, 1), 0.045), np.tile([0.45, 0.75, 1.0], (cnt, 1))]))
    # roof showers / fountains
    jh = jet(t)
    if jh > 0.02:
        for i, hx in enumerate(HXS):
            cnt = 150
            sd = PS[6000 + i*200: 6000 + i*200 + cnt]
            h = 2.4*jh
            vy = math.sqrt(2*9.8*h)
            Tf = 2*vy/9.8 + 0.05
            life = ((t + sd[:, 0]*Tf) % Tf)
            if jh < 0.25:  # sad dribble: drops just fall off the head
                px = hx + (sd[:, 1] - 0.5)*0.12; pz = (sd[:, 2] - 0.5)*0.12
                life = (t*0.8 + sd[:, 0]) % 0.6
                py = 1.95 - 4.9*life*life*0.6
                m = (sd[:, 3] < 0.25) & (py > 1.25)
            else:
                spread = 0.55*(sd[:, 1:3] - 0.5)
                px = hx + spread[:, 0]*life*2.2; pz = spread[:, 1]*life*2.2
                py = 1.98 + vy*life - 4.9*life*life
                m = py > 1.3
            arr = np.stack([px, py, pz, np.full(cnt, 0.05), np.full(cnt, 0.55), np.full(cnt, 0.82), np.full(cnt, 1.0)], 1)[m]
            out.append(arr)
    # coins for the giant pump
    if n == 'giant' and t > T_EXPENSIVE - 0.1:
        u = t - T_EXPENSIVE + 0.1
        cnt = 200; sd = PS[7000:7000 + cnt]
        life = u*(0.6 + 0.6*sd[:, 0])
        c0 = np.array([PX, 4.0, 1.0])
        vv = np.stack([(sd[:, 1] - 0.5)*7, 2 + 4*sd[:, 2], (sd[:, 3] - 0.2)*4], 1)
        p = c0 + vv*life[:, None] + np.stack([np.zeros(cnt), -4.9*life*life, np.zeros(cnt)], 1)
        out.append(np.hstack([p, np.full((cnt, 1), 0.09), np.tile([1.0, 0.82, 0.15], (cnt, 1))]))
    # sparkles for the sneaky tank
    if n == 'sneaky':
        u = t - T_SNEAKY + 0.15
        if u > 0:
            cnt = 220; sd = PS[7300:7300 + cnt]
            life = u*(0.6 + 0.6*sd[:, 0])
            c0 = np.array([TX, 1.2, 0.5])
            vv = np.stack([(sd[:, 1] - 0.5)*5, 1 + 3*sd[:, 2], (sd[:, 3] - 0.3)*4], 1)
            p = c0 + vv*life[:, None] + np.stack([np.zeros(cnt), -3*life*life, np.zeros(cnt)], 1)
            cols = np.array([(0.3, 1.0, 0.5), (1.0, 0.85, 0.2), (0.4, 0.7, 1.0)])[(sd[:, 4]*3).astype(int)]
            m = life < 1.4
            out.append(np.hstack([p, np.full((cnt, 1), 0.05), cols])[m])
    # smoke from the struggling pump
    if pump_heat(t) > 0.05 and n == 'dribble':
        cnt = 160; sd = PS[7600:7600 + cnt]
        life = (t*0.7 + sd[:, 0]) % 1.0*1.6
        px = PX + (sd[:, 1] - 0.5)*0.6 + life*0.3; py = 1.5 + life*1.6; pz = 0.4 + (sd[:, 2] - 0.5)*0.6
        out.append(np.stack([px, py, pz, 0.08 + 0.12*life, np.full(cnt, 0.35), np.full(cnt, 0.35), np.full(cnt, 0.38)], 1))
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')

def glows(t): return []

def arrows(t):
    k, n, a, b = shot_of(t); A = []
    if n == 'gravity':
        g_ = ease((t - T_GRAVITY + 0.1)/0.3)
        p0 = np.array([TX + 1.9, 6.6, 0.3]); A.append((p0, p0 + np.array([0, -3.0*g_, 0]), (255, 196, 60), g_))
        g2 = ease((t - T_PUSHES9 + 0.1)/0.3)
        if g2 > 0: p0 = np.array([TX + 0.5, PY + 0.5, PZ]); A.append((p0, p0 + np.array([3.2*g2, 0, 0]), (90, 170, 255), g2))
    if n == 'taller':
        g_ = ease((t - T_TALLER + 0.05)/0.4)
        p0 = np.array([TX + 2.0, 5.0, 0.3]); A.append((p0, p0 + np.array([0, 3.0*g_, 0]), (80, 200, 110), g_))
    if n == 'pipes':
        g_ = ease((t - T_PIPES + 0.1)/0.3)
        p0 = np.array([PX + 1.5, PY + 0.55, PZ]); A.append((p0, p0 + np.array([4.5*g_, 0, 0]), (90, 170, 255), g_))
    if n == 'nope' and night(t) > 0.5:
        g_ = ease((t - T_NIGHT + 0.3)/0.3)
        p0 = np.array([TX + 0.6, 2.5, 0.3]); A.append((p0, p0 + np.array([0, 3.0*g_, 0]), (90, 170, 255), g_))
    return A

def anchors(t):
    lh = leg_h(t); ps = pump_scale(t)
    return dict(tank=np.array([TX + TR*0.7, lh + TH*0.6, TR*0.7]),
                legs=np.array([TX + 0.9, lh*0.45, 0.9]),
                pump=np.array([PX + 0.3, 0.9*ps, 0.4 + 0.7*ps]),
                pipe=np.array([1.5*(PX + XEND)/2, PY, PZ]),
                pipe2=np.array([TX + 2.5, PY, PZ]),
                house=np.array([HXS[1], 1.0, 0.75]),
                jet=np.array([HXS[1], 1.95 + 2.4*jet(t)*0.9, 0.0]),
                jet0=np.array([HXS[0], 2.1, 0.0]),
                riser=np.array([TX, lh*0.5, 0.15]),
                water=np.array([TX + TR*0.7, lh + TH*level(t)*0.5, TR*0.7]))

IMPACTS = sorted([(0.25, 0.9), (T_LEGS, 0.6), (T_SHOWER0, 0.7), (T_PIPES, 0.6), (T_PUMP2, 0.7), (T_PUSHES, 0.6), (T_NOT, 1.0),
                  (T_SEVEN, 0.7), (T_ONCE, 0.8), (T_KEEP, 0.8), (T_DRIBBLE, 0.7), (T_GIANT, 0.9), (T_EXPENSIVE, 0.8),
                  (T_SNEAKY, 0.8), (T_LIFTED, 1.0), (T_HIGH, 0.7), (T_GRAVITY, 0.8), (T_PUSHES9, 0.6), (T_TALLER, 0.9),
                  (T_HARDER, 0.8), (T_WAIT, 0.7), (T_BREAK, 0.6), (T_NOPE, 0.9), (T_NIGHT, 0.6), (T_RUSH, 0.7),
                  (T_HEAVY, 0.8), (T_POWER, 0.9), (T_DAY, 0.7), (T_GRAV15, 0.6)])
GLITCH = [T_NOT, T_WAIT]

TWR = (TX, 0, 0)
C = {
 'hook': [((5.0, 1.0, 13.0), (-1.2, 5.6, 0.0), 54), ((4.0, 1.4, 11.8), (-1.6, 5.8, 0.0), 52)],
 'pipes': [((13.0, 5.5, 8.5), (1.0, 0.4, 0.8), 46), ((12.0, 5.0, 7.8), (1.0, 0.4, 0.8), 44)],
 'pump': [((-3.5, 2.2, 5.5), (PX, 0.8, 0.8), 36), ((-4.0, 1.9, 5.0), (PX, 0.8, 0.8), 34)],
 'notclose': [((10.0, 2.0, 9.0), (3.5, 1.8, 0.0), 46), ((9.5, 2.2, 8.6), (3.5, 2.2, 0.0), 44)],
 'morning': [((8.5, 2.6, 8.5), (4.6, 2.2, 0.0), 46), ((8.0, 2.8, 8.0), (4.6, 2.4, 0.0), 44)],
 'dribble': [((9.0, 2.4, 8.2), (4.0, 1.8, 0.0), 42), ((8.4, 2.2, 7.4), (4.0, 1.7, 0.0), 38)],
 'giant': [((-1.0, 3.5, 11.0), (PX, 2.6, 0.5), 50), ((-0.5, 3.8, 11.5), (PX, 2.9, 0.5), 52)],
 'sneaky': [((0.0, 2.2, 7.0), (TX, 1.0, 0.0), 42), ((-0.5, 2.0, 6.4), (TX, 1.0, 0.0), 40)],
 'lift': [((2.5, 1.5, 12.0), (TX, 4.0, 0.0), 50), ((2.0, 1.2, 12.5), (TX, 4.8, 0.0), 52)],
 'gravity': [((6.0, 3.0, 13.0), (-0.5, 3.6, 0.5), 52), ((5.5, 3.0, 12.0), (-0.5, 3.4, 0.5), 50)],
 'taller': [((5.5, 2.0, 14.5), (-1.0, 5.0, 0.0), 54), ((5.5, 2.0, 15.5), (-1.0, 5.6, 0.0), 56)],
 'wait': [((-3.0, 2.0, 5.5), (PX, 1.0, 0.6), 38), ((-3.4, 1.8, 5.0), (PX, 1.0, 0.6), 36)],
 'nope': [((3.5, 2.5, 14.5), (-3.0, 5.5, 0.0), 54), ((3.0, 2.5, 14.0), (-3.2, 5.5, 0.0), 54)],
 'rush': [((6.0, 3.0, 14.5), (-1.0, 4.8, 0.0), 54), ((5.5, 3.0, 13.8), (-1.0, 4.8, 0.0), 54)],
 'power': [((1.0, 2.5, 14.0), (-4.5, 4.0, 0.4), 54), ((0.5, 2.5, 13.5), (-4.5, 4.0, 0.4), 54)],
 'end': [((3.0, 1.6, 12.0), (-2.0, 6.0, 0.0), 50), ((8.0, 4.0, 20.0), (0.0, 4.5, 0.0), 54)],
}
SHADOW = {n: ((0.0, 2.0, 0.3), 14) for n in NAMES}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    if n == 'end': u = ease((t - st(15))/max(0.5, (b - st(15) - 0.4)))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(np.asarray(e) - np.asarray(tg)))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
