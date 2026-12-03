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
def lerp(a, b, t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def st(i): return SENTS[i]['t0']
def en(i): return SENTS[i]['t1']

SENT_NAMES = ['hook', 'tease', 'squeeze', 'stretch', 'bend', 'bars', 'notclose', 'rain', 'wait', 'nope', 'pops', 'deep', 'shout', 'end']
EXTRA = [('hook2', wt(0, 'snapped') - 0.06), ('tease2', wt(1, 'hiding') - 0.06), ('squeeze2', wt(2, 'squeeze') - 0.06),
         ('stretch2', wt(3, 'snaps') - 0.06), ('bend2', wt(4, 'bottom') - 0.06), ('bars2', wt(5, 'steel') - 0.06),
         ('notclose2', wt(6, 'not') - 0.06), ('rain2', wt(7, 'rusts') - 0.06), ('wait2', wt(8, 'little') - 0.06),
         ('nope2', wt(9, 'way') - 0.06), ('pops2', wt(10, 'pops') - 0.06), ('deep2', wt(11, 'under') - 0.06),
         ('shout2', wt(12, 'basti') - 0.06), ('end2', wt(13, 'bridge') - 0.06)]
_SH = [(n, 0.0 if i == 0 else st(i) - 0.08) for i, n in enumerate(SENT_NAMES)] + EXTRA
_SH.sort(key=lambda x: x[1])
NAMES = [n for n, _ in _SH]
SHOT_T = [t for _, t in _SH] + [DUR]
def shot_of(t):
    k = 0
    for i in range(len(NAMES)):
        if t >= SHOT_T[i]: k = i
    return k, NAMES[k], SHOT_T[k], SHOT_T[k+1]
def base(n): return n[:-1] if n[-1] == '2' else n

T_SNAP = wt(0, 'snapped'); T_HALF = wt(0, 'half'); T_FIX = wt(1, 'fix'); T_INSIDE = wt(1, 'inside')
T_STRONG = wt(2, 'strong'); T_SQUEEZE = wt(2, 'squeeze')
T_STRETCH = wt(3, 'stretch'); T_SNAPS = wt(3, 'snaps'); T_COOKIE = wt(3, 'cookie')
T_BENDS = wt(4, 'bends'); T_BOTTOM = wt(4, 'bottom'); T_STRETCHED = wt(4, 'stretched')
T_HIDE = wt(5, 'hide'); T_STEEL = wt(5, 'steel'); T_BOTTOM5 = wt(5, 'bottom')
T_SOLVED = wt(6, 'solved'); T_NOT = wt(6, 'not'); T_CLOSE = wt(6, 'close')
T_RAIN = wt(7, 'rain'); T_CRACKS = wt(7, 'cracks'); T_RUSTS = wt(7, 'rusts')
T_WAIT = wt(8, 'wait'); T_LITTLE = wt(8, 'little'); T_HURT = wt(8, 'hurt')
T_NOPE = wt(9, 'nope'); T_ROOM = wt(9, 'room'); T_WAY = wt(9, 'way')
T_SWELLS = wt(10, 'swells'); T_POPS = wt(10, 'pops'); T_OFF = wt(10, 'off')
T_BURY = wt(11, 'bury'); T_DEEP = wt(11, 'deep'); T_THICK = wt(11, 'thick')
T_SHOUT = wt(12, 'shoutout'); T_BASTI = wt(12, 'basti'); T_SEMIH = wt(12, 'semih')
T_WITHOUT = wt(13, 'without'); T_BRIDGE = wt(13, 'bridge'); T_THIS = wt(13, 'this')
T_BALL = st(5) + 0.1            # breakdown drops into the reveal ("So engineers hide steel bars")

# ---------------- geometry ----------------
BL = 8.0; BH = 0.9; BD = 0.9; YB = 1.5; SUPX = 3.6; NS = 40
CONC = (0.70, 0.70, 0.68); STEEL = (0.55, 0.58, 0.63); RUST = (0.62, 0.26, 0.08); YEL = (1.0, 0.8, 0.2)
REDC = (1.0, 0.3, 0.25); GRN = (0.3, 0.85, 0.45); BLU = (0.3, 0.6, 1.0); DARK = (0.18, 0.18, 0.2); WEIGHTC = (0.25, 0.27, 0.32)
BAR_Z = (-0.28, 0.0, 0.28)

def build(r):
    r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(28)); r.mesh('sph', g.sphere(12, 18)); r.mesh('ico', g.icosphere())
def it(r, key, model, col, **kw):
    d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d

def mode(n):
    bn = base(n)
    if n in ('hook', 'hook2', 'end2'): return 'snap'
    if bn == 'end': return 'plain'
    if bn in ('squeeze', 'stretch'): return 'cube'
    if bn == 'bend': return 'bend'
    if n == 'tease': return 'plain'
    if bn in ('deep', 'shout'): return 'deep'
    return 'xray'     # tease2, bars, notclose, rain, wait, nope, pops

def snap_angle(t):
    k, n, a, b = shot_of(t)
    if n == 'hook': return 0.16 + 0.12*ss(a, b, t)
    if n == 'hook2': return 0.28 + 0.12*ease((t - a)/0.5) + 0.02*(t - a)
    if n == 'end2': return 0.11*ease((t - T_THIS + 0.15)/0.5)
    return 0.0
def sag_amt(t):
    n = shot_of(t)[1]
    if n == 'bend': return 0.05 + 0.25*ss(T_BENDS - 0.1, T_BENDS + 0.4, t)
    if n == 'bend2': return 0.30
    return 0.0
def weight_drop(t):
    """weight height above the beam top (falls in at the start of snap/bend shots)"""
    k, n, a, b = shot_of(t)
    if n in ('end', 'bend', 'shout'): return 2.5*(1 - ease((t - a)/0.35))
    return 0.0
def has_weight(n): return mode(n) in ('snap', 'bend', 'deep', 'plain') and n not in ('tease', 'deep')

def slice_pose(x, t, n):
    """returns (centre, rot_z) for a beam slice at x"""
    md = mode(n)
    c = np.array([x, YB + BH/2, 0.0]); rz = 0.0
    if md == 'snap':
        a = snap_angle(t); sg = -1 if x < 0 else 1
        piv = np.array([sg*SUPX, YB, 0.0]); rel = c - piv
        ang = sg*a      # left half rotates clockwise (negative)
        ang = -ang if sg < 0 else ang
        ang = -a if sg < 0 else a
        ca, sa = math.cos(ang), math.sin(ang)
        c = piv + np.array([rel[0]*ca - rel[1]*sa, rel[0]*sa + rel[1]*ca, 0]) + np.array([sg*0.04*ss(0, 0.05, a), 0, 0])
        rz = ang
    elif md == 'bend':
        s = sag_amt(t); u = x/(BL/2)
        c[1] -= s*(1 - u*u); rz = math.atan(s*2*u/(BL/2))
    return c, rz

def rust_amt(t):
    n = shot_of(t)[1]; bn = base(n)
    if n == 'rain': return 0.0
    if n == 'rain2': return 0.6*ss(T_RUSTS - 0.1, en(7), t)
    if bn == 'wait': return 0.6
    if n == 'nope': return 0.6 + 0.2*ss(T_NOPE, T_WAY, t)
    if bn in ('nope', 'pops'): return 1.0
    return 0.0
def swell(t):
    k, n, a, b = shot_of(t)
    if n == 'nope2': return ss(T_WAY - 0.1, T_ROOM + 0.3, t)
    if base(n) == 'pops': return 1.0
    return 0.0
def spall_t(t):
    if shot_of(t)[1] == 'pops2': return t - T_POPS + 0.05
    return -1.0
def cracks_amt(t):
    n = shot_of(t)[1]; bn = base(n)
    if n == 'rain': return ss(T_CRACKS - 0.15, T_CRACKS + 0.25, t)
    if bn in ('rain', 'wait', 'nope', 'pops', 'notclose') and n != 'notclose': return 1.0
    if n == 'notclose2': return ss(T_NOT, T_CLOSE + 0.2, t)
    if n == 'bend2': return ss(T_BOTTOM - 0.05, T_STRETCHED + 0.3, t)
    return 0.0
def xray(t):
    k, n, a, b = shot_of(t)
    if n == 'tease2': return ss(T_INSIDE - 0.2, T_INSIDE + 0.25, t)
    return 1.0
def bars_in(t):
    k, n, a, b = shot_of(t)
    if n == 'tease2': return 1.0
    if n == 'bars': return 0.0
    if n == 'bars2': return ease((t - T_STEEL + 0.1)/0.5)
    return 1.0
CRACK_X = (-1.6, -0.9, -0.3, 0.35, 1.0, 1.7)
CH_X = np.linspace(-3.8, 3.8, 20)

def weight_items(r, I, t, n, top_y, x=0.0, rz=0.0):
    wy = top_y + 0.35 + weight_drop(t)
    I.append(it(r, 'box', M(T(x, wy, 0), R((0, 0, 1), rz), S(0.8, 0.7, 0.8)), WEIGHTC, spec=0.4))
    I.append(it(r, 'box', M(T(x, wy + 0.38, 0), R((0, 0, 1), rz), S(0.35, 0.08, 0.2)), (0.9, 0.75, 0.15), spec=0.5))

def scene_items(r, t, opts):
    k, n, a, b = shot_of(t); e = opts['eye']; bn = base(n); md = mode(n)
    I = [it(r, 'sph', M(T(*e), S(600)), (1, 1, 1), mat=4, noshadow=True)]
    I.append(it(r, 'box', M(T(0, -0.5, 0), S(900, 1.0, 900)), (0.45, 0.58, 0.38), spec=0.03))
    if md == 'cube':
        I.append(it(r, 'box', M(T(0, 0.5, 0), S(1.6, 1.0, 1.3)), (0.42, 0.3, 0.22), spec=0.1))   # bench
        cy = 1.6; sz = 1.1
        if bn == 'squeeze':
            sq = 0.12*ss(T_STRONG - 0.2, T_SQUEEZE + 0.2, t) + 0.03*math.sin(t*30)*ss(T_SQUEEZE - 0.1, T_SQUEEZE, t)
            I.append(it(r, 'box', M(T(0, 1.0 + sz/2, 0), S(sz + sq*0.3, sz - sq, sz + sq*0.3)), CONC, spec=0.1,
                        emis=0.25*ss(T_STRONG, T_STRONG + 0.3, t)))
            ptop = 1.0 + sz - sq
            I.append(it(r, 'box', M(T(0, ptop + 0.15, 0), S(1.6, 0.3, 1.4)), DARK, spec=0.6))
            I.append(it(r, 'cyl', M(T(0, ptop + 0.3, 0), S(0.18, 3.0, 0.18)), STEEL, spec=0.8))
        else:
            pull = 0.25*ss(T_STRETCH - 0.15, T_STRETCH + 0.3, t)
            br = t - T_SNAPS + 0.05 if n == 'stretch2' else -1
            for sg in (-1, 1):
                off = pull*0.3 if br < 0 else pull*0.3 + 2.2*br + 0.3*ss(0, 0.1, br)
                rot = 0 if br < 0 else sg*-1.2*br
                yy = 1.0 + sz/2 + (0 if br < 0 else -0.0)
                I.append(it(r, 'box', M(T(sg*(sz/4 + off), yy, 0), R((0, 0, 1), rot), S(sz/2, sz, sz)), CONC, spec=0.1))
                I.append(it(r, 'box', M(T(sg*(sz/2 + 0.25 + off + pull*0.5), yy, 0), S(0.5, 0.8, 0.8)), DARK, spec=0.6))
                I.append(it(r, 'cyl', M(T(sg*(sz/2 + 0.5 + off + pull*0.5), yy, 0), R((0, 0, 1), -sg*math.pi/2), S(0.12, 3.0, 0.12)), STEEL, spec=0.8))
        return I
    # supports (two concrete piers)
    for sg in (-1, 1):
        I.append(it(r, 'box', M(T(sg*SUPX, YB/2, 0), S(0.7, YB, 1.3)), (0.6, 0.6, 0.58), spec=0.08))
    if md in ('snap', 'bend', 'plain'):
        sw = BL/NS
        for i in range(NS):
            x = -BL/2 + (i + 0.5)*sw
            c, rz = slice_pose(x, t, n)
            I.append(it(r, 'box', M(T(*c), R((0, 0, 1), rz), S(sw*1.02, BH, BD)), CONC, spec=0.08))
        if md == 'bend':
            ca = cracks_amt(t)
            if ca > 0.01:
                for j, cx in enumerate(CRACK_X):
                    c, rz = slice_pose(cx, t, n)
                    h = BH*0.45*ca*(0.6 + 0.4*((j*7) % 3)/2)
                    p = c + np.array([math.sin(rz)*(BH/2 - h/2), -(BH/2 - h/2)*math.cos(rz), BD/2 + 0.005])
                    I.append(it(r, 'box', M(T(*p), R((0, 0, 1), rz), S(0.045, h, 0.02)), (0.08, 0.08, 0.09)))
                    p2 = p.copy(); p2[2] = -p2[2]
                    I.append(it(r, 'box', M(T(*p2), R((0, 0, 1), rz), S(0.045, h, 0.02)), (0.08, 0.08, 0.09)))
        if has_weight(n):
            c, rz = slice_pose(-0.1, t, n); c2, rz2 = slice_pose(0.1, t, n)
            top = max(c[1], c2[1]) + BH/2
            weight_items(r, I, t, n, top)
        return I
    # x-ray / deep beam (straight)
    deep = md == 'deep'
    cov = 0.62 if deep else 0.26
    bar_y = YB + (0.42 if deep else 0.14)
    xa = xray(t)
    br = 0.05*(1 + 1.2*swell(t))
    ru = rust_amt(t); bcol = tuple(lerp(STEEL, RUST, ru))
    bi = bars_in(t)
    hl = 0.0
    if n == 'bars2': hl = 0.6*ss(T_STEEL - 0.1, T_STEEL + 0.2, t)
    if deep: hl = 0.25
    if bi > 0.01 and xa > 0.01:
        L_ = BL*0.97*bi
        for z in BAR_Z:
            I.append(it(r, 'cyl', M(T(BL*0.485 - L_ + 0.001 if n == 'bars2' else -BL*0.485, bar_y, z), R((0, 0, 1), -math.pi/2), S(br, L_ if n == 'bars2' else BL*0.97, br)),
                        bcol if not deep else YEL if hl > 0 and False else bcol, spec=0.7, shin=60, emis=hl))
            if ru > 0.05:
                for q in range(14):
                    xq = -3.6 + q*0.55 + 0.17*((q*5) % 3)
                    I.append(it(r, 'sph', M(T(xq, bar_y + 0.02*((q % 3) - 1), z + 0.02), S(br*(0.8 + 0.9*ru))), (0.55, 0.2, 0.05), spec=0.05))
    # concrete: upper body + cover chunks
    a_c = 1.0 - 0.62*xa
    body_h = BH - cov
    I.append(it(r, 'box', M(T(0, YB + cov + body_h/2, 0), S(BL, body_h, BD)), CONC, spec=0.08, alpha=a_c if a_c < 0.99 else 1.0, order=1))
    sp = spall_t(t)
    cw = BL/len(CH_X)
    for j, cx in enumerate(CH_X):
        p = np.array([cx, YB + cov/2, 0.0]); rot = 0.0; sc_ = 1.0
        if sp >= 0 and 1 <= j <= 18:
            rnd = ((j*37) % 11)/10.0
            v = np.array([(cx)*0.25 + (rnd - 0.5)*1.2, -0.6 - rnd*1.5, 1.2 + rnd*1.5])
            p = p + v*sp + np.array([0, -4.9*sp*sp, 0])
            p[1] = max(p[1], cov/2*0.6)
            rot = (rnd - 0.5)*7*sp
        elif sw_ := swell(t):
            p = p + np.array([0, -0.03*sw_, 0.03*sw_]);
        I.append(it(r, 'box', M(T(*p), R((1, 0.4, 0.2), rot), S(cw*1.003, cov, BD*1.002)), CONC, spec=0.08,
                    alpha=a_c if a_c < 0.99 else 1.0, order=1))
    ca = cracks_amt(t)
    if ca > 0.01:
        for j, cx in enumerate(CRACK_X):
            if sp >= 0: break
            h = cov*0.9*ca
            I.append(it(r, 'box', M(T(cx, YB + h/2, BD/2 + 0.01), S(0.025, h, 0.02)), (0.06, 0.06, 0.07)))
    if deep:
        weight_items(r, I, t, n, YB + BH) if base(n) == 'shout' else None
    return I

# ---------------- particles ----------------
RNG = np.random.default_rng(11)
PS = RNG.random((9000, 7))
def pk(p, s, c): return np.hstack([p, np.asarray(s).reshape(-1, 1), np.asarray(c)])
def burst(t, t0, src, n0, cnt, spd=4.0, col=(0.75, 0.74, 0.7), size=0.018, life=0.9):
    age = t - t0
    if age < 0 or age > life: return None
    sd = PS[n0:n0 + cnt]
    v = (sd[:, 0:3] - np.array([0.5, 0.2, 0.3]))*spd
    p = np.asarray(src) + v*age + np.stack([np.zeros(cnt), -6*age*age*np.ones(cnt), np.zeros(cnt)], 1)
    fade = 1 - age/life
    return pk(p, (size*(0.5 + sd[:, 3]))*fade + 0.003, np.tile(col, (cnt, 1)))
def rain(t, n0=2000, cnt=900, bounce=False):
    sd = PS[n0:n0 + cnt]
    y = 9.0 - ((t*7.0 + sd[:, 1]*9.0) % 9.0)
    x = (sd[:, 0] - 0.5)*12 + (9.0 - y)*0.25
    z = (sd[:, 2] - 0.5)*7
    out = []
    for j in range(3):
        p = np.stack([x - j*0.02, y + j*0.07, z], 1)
        out.append(pk(p, np.full(cnt, 0.011), np.tile((0.6, 0.75, 1.0), (cnt, 1))))
    return np.vstack(out)
def particles(t):
    k, n, a, b = shot_of(t); out = []; bn = base(n)
    if mode(n) == 'snap':
        ang = snap_angle(t)
        if ang > 0.05:
            for j in range(4):
                bb = burst(t, a + j*0.25 - (0.3 if n == 'hook' else 0), (0, YB + 0.1, 0), 3000 + j*200, 200, spd=5.0)
                if bb is not None: out.append(bb)
            sd = PS[4000:4300]; age = ((t*1.5 + sd[:, 0]) % 1.0)
            p = np.stack([(sd[:, 1] - 0.5)*0.8, YB - age*3, (sd[:, 2] - 0.5)*BD], 1)
            out.append(pk(p, 0.02*(1 - age) + 0.004, np.tile((0.7, 0.7, 0.66), (300, 1))))
    if n == 'stretch2':
        bb = burst(t, T_SNAPS - 0.05, (0, 1.55, 0), 5000, 260, spd=4.5, col=(0.72, 0.71, 0.66), size=0.02)
        if bb is not None: out.append(bb)
    if bn in ('notclose', 'rain', 'wait', 'nope', 'pops', 'deep'):
        if not (n == 'notclose' and t < T_SOLVED): out.append(rain(t))
    if n in ('rain', 'rain2'):
        # water creeping up the cracks to the bars
        ca = cracks_amt(t)
        cnt = 30; sd = PS[6000:6000 + cnt*6]
        for j, cx in enumerate(CRACK_X):
            s_ = sd[j*cnt:(j+1)*cnt]; u = (t*1.2 + s_[:, 0]) % 1.0
            p = np.stack([np.full(cnt, cx) + (s_[:, 1] - 0.5)*0.03, YB + u*0.3*ca, np.full(cnt, BD/2 + 0.03)], 1)
            out.append(pk(p, np.full(cnt, 0.012*ca), np.tile((0.25, 0.55, 1.0), (cnt, 1))))
    if n == 'pops2':
        for j in range(3):
            bb = burst(t, T_POPS - 0.05 + j*0.2, (-1.5 + j*1.5, YB + 0.1, BD/2), 7000 + j*300, 300, spd=5.0, col=(0.72, 0.68, 0.6))
            if bb is not None: out.append(bb)
    if n == 'shout2':
        cnt = 400; sd = PS[8000:8400]; age = (t - T_BASTI + 0.1 + sd[:, 0]*0.3)
        p = np.stack([(sd[:, 1] - 0.5)*6 + (sd[:, 4] - 0.5)*2*age, YB + BH + 1.2 + 3.5*age - 4*age*age, (sd[:, 2] - 0.5)*3], 1)
        cols = np.array([(1, 0.8, 0.2), (0.3, 0.6, 1), (1, 0.3, 0.3), (0.3, 0.9, 0.45)])[(sd[:, 3]*4).astype(int)]
        out.append(pk(p, np.full(cnt, 0.035), cols))
    if not out: return np.zeros((0, 7), 'f4')
    return np.vstack(out).astype('f4')
def glows(t): return []
def night(t): return 0.0

def arrows(t):
    k, n, a, b = shot_of(t); A = []; bn = base(n)
    if n == 'squeeze2' or (n == 'squeeze' and t > T_STRONG):
        for sg in (-1, 1):
            p0 = np.array([0, 1.55 + sg*1.6, 0.0]); A.append((p0, p0 - np.array([0, sg*0.7, 0]), (80, 200, 110), 0.95))
    if n == 'stretch' and t > T_STRETCH - 0.1:
        for sg in (-1, 1):
            p0 = np.array([sg*1.5, 2.3, 0.0]); A.append((p0, p0 + np.array([sg*0.8, 0, 0]), (235, 80, 70), 0.95))
    if n == 'bend2':
        c, rz = slice_pose(0, t, n)
        for sg in (-1, 1):
            pb = c + np.array([sg*0.3, -BH/2 + 0.14, BD/2 + 0.02]); A.append((pb, pb + np.array([sg*0.85, -0.02, 0]), (235, 80, 70), 0.95))
            pt = c + np.array([sg*1.4, BH/2 + 0.2, BD/2]); A.append((pt, pt - np.array([sg*0.6, 0, 0]), (80, 200, 110), 0.8))
    return A

def anchors(t):
    k, n, a, b = shot_of(t)
    deep = mode(n) == 'deep'
    bar_y = YB + (0.42 if deep else 0.14)
    c, rz = slice_pose(0, t, n)
    return dict(bar=np.array([0.3, bar_y, BAR_Z[2]]), barL=np.array([-1.0, bar_y, BAR_Z[2]]),
                bottom=c + np.array([0, -BH/2, BD/2]),
                cover=np.array([0.6, YB + 0.2, BD/2]),
                crack=np.array([CRACK_X[3], YB + 0.12, BD/2]),
                cube=np.array([0, 1.55, 0.55]))

IMPACTS = sorted([(0.15, 0.9), (T_HALF, 0.8), (T_FIX, 0.5), (T_SQUEEZE, 0.6), (T_SNAPS, 0.9), (T_COOKIE, 0.5),
                  (T_STRETCHED, 0.7), (T_STEEL, 0.9), (T_NOT, 0.9), (T_RUSTS, 0.6), (T_WAIT, 0.8), (T_NOPE, 0.8),
                  (T_ROOM, 0.6), (T_POPS, 1.0), (T_DEEP, 0.6), (T_BASTI, 0.6), (T_THIS, 0.9)])
GLITCH = [T_NOT, T_WAIT, T_POPS]

# world-space camera keys: (eye, target, fov)
BC = (0.0, 1.9, 0.0)
C = {
 'hook': [((3.8, 3.0, 7.6), (0.0, 2.0, 0.0), 44), ((3.3, 2.8, 6.8), (0.0, 1.9, 0.0), 42)],
 'hook2': [((-2.8, 1.6, 5.8), (0.0, 1.7, 0.0), 42), ((-2.4, 1.5, 5.0), (0.0, 1.6, 0.0), 40)],
 'tease': [((6.5, 3.2, 6.5), (0.0, 1.9, 0.0), 40), ((5.2, 2.8, 5.4), (0.0, 1.9, 0.0), 38)],
 'tease2': [((3.2, 2.4, 4.6), (0.3, 1.8, 0.0), 40), ((2.6, 2.2, 3.8), (0.3, 1.75, 0.0), 36)],
 'squeeze': [((3.2, 2.8, 5.6), (0.0, 1.9, 0.0), 42), ((2.8, 2.6, 5.0), (0.0, 1.9, 0.0), 40)],
 'squeeze2': [((-1.8, 2.0, 4.8), (0.0, 1.9, 0.0), 42), ((-1.5, 1.9, 4.2), (0.0, 1.9, 0.0), 40)],
 'stretch': [((0.0, 2.4, 6.4), (0.0, 1.9, 0.0), 44), ((0.5, 2.3, 5.8), (0.0, 1.9, 0.0), 42)],
 'stretch2': [((-1.8, 2.8, 6.0), (0.0, 1.8, 0.0), 46), ((-1.6, 2.6, 5.4), (0.0, 1.7, 0.0), 44)],
 'bend': [((6.0, 4.0, 7.5), (0.0, 1.8, 0.0), 42), ((5.0, 3.5, 6.8), (0.0, 1.8, 0.0), 40)],
 'bend2': [((1.4, 1.9, 7.6), (0.0, 1.75, 0.0), 44), ((1.2, 1.8, 6.8), (0.0, 1.7, 0.0), 42)],
 'bars': [((5.5, 3.0, 6.0), (0.0, 1.8, 0.0), 40), ((4.8, 2.7, 5.4), (0.0, 1.8, 0.0), 38)],
 'bars2': [((2.4, 1.2, 3.6), (0.4, 1.65, 0.0), 42), ((2.0, 1.15, 3.1), (0.4, 1.65, 0.0), 38)],
 'notclose': [((5.0, 2.6, 5.8), (0.0, 1.9, 0.0), 42), ((4.4, 2.4, 5.2), (0.0, 1.9, 0.0), 40)],
 'notclose2': [((-4.0, 3.5, 5.0), (0.0, 1.8, 0.0), 44), ((-3.4, 3.1, 4.4), (0.0, 1.8, 0.0), 40)],
 'rain': [((1.4, 1.3, 3.6), (0.3, 1.65, 0.0), 42), ((1.2, 1.25, 3.1), (0.3, 1.62, 0.0), 38)],
 'rain2': [((-1.6, 1.1, 2.6), (0.2, 1.62, 0.0), 40), ((-1.3, 1.1, 2.2), (0.2, 1.62, 0.0), 36)],
 'wait': [((0.9, 1.3, 1.6), (0.6, 1.62, 0.1), 38), ((0.8, 1.3, 1.3), (0.6, 1.62, 0.1), 32)],
 'wait2': [((2.6, 1.0, 2.8), (0.5, 1.65, 0.0), 42), ((2.3, 1.0, 2.4), (0.5, 1.65, 0.0), 38)],
 'nope': [((1.6, 0.9, 2.4), (0.4, 1.62, 0.0), 40), ((1.3, 0.95, 2.0), (0.4, 1.62, 0.0), 34)],
 'nope2': [((-1.4, 1.0, 2.0), (0.2, 1.62, 0.0), 40), ((-1.2, 1.0, 1.7), (0.2, 1.62, 0.0), 36)],
 'pops': [((2.6, 1.0, 3.6), (0.2, 1.6, 0.0), 42), ((2.2, 1.0, 3.2), (0.2, 1.6, 0.0), 40)],
 'pops2': [((0.5, 0.9, 5.6), (0.0, 1.35, 0.0), 46), ((0.4, 0.9, 5.2), (0.0, 1.3, 0.0), 46)],
 'deep': [((5.5, 2.8, 6.4), (0.0, 1.85, 0.0), 40), ((4.6, 2.5, 5.6), (0.0, 1.85, 0.0), 38)],
 'deep2': [((1.6, 1.3, 3.0), (0.3, 1.85, 0.0), 40), ((1.3, 1.3, 2.6), (0.3, 1.85, 0.0), 36)],
 'shout': [((-5.0, 3.2, 6.5), (0.0, 2.1, 0.0), 42), ((-4.2, 3.0, 5.8), (0.0, 2.1, 0.0), 40)],
 'shout2': [((4.5, 3.6, 6.5), (0.0, 2.3, 0.0), 44), ((4.0, 3.3, 6.0), (0.0, 2.3, 0.0), 42)],
 'end': [((-4.5, 3.0, 6.5), (0.0, 1.9, 0.0), 42), ((-3.8, 2.8, 6.0), (0.0, 1.9, 0.0), 40)],
 'end2': [((3.4, 2.8, 7.0), (0.0, 1.7, 0.0), 44), ((3.0, 2.6, 6.2), (0.0, 1.6, 0.0), 44)],
}
def SHADOW_FOR(n, t):
    if mode(n) == 'cube': return ((0.0, 1.5, 0.0), 2.5)
    return ((0.0, 1.5, 0.0), 6.0)
SHADOW = {}
SHOTS = [dict(name=n, t0=SHOT_T[i], t1=SHOT_T[i+1]) for i, n in enumerate(NAMES)]
def camera(t):
    k, n, a, b = shot_of(t)
    (e0, t0_, f0), (e1, t1_, f1) = C[n]
    u = ease((t - a)/(b - a))
    e = lerp(e0, e1, u); tg = lerp(t0_, t1_, u); f = f0*(1-u) + f1*u
    f *= 1 + 0.14*(1 - ease((t - a)/0.28))
    sh = 0.0; kick = 0.0
    for (ti, s_) in IMPACTS:
        d = t - ti
        if 0 <= d < 0.45: sh = max(sh, 0.12*s_*(1 - d/0.45)); kick = max(kick, 0.07*s_*math.exp(-d*9))
    if mode(n) == 'snap': sh = max(sh, 0.08)
    if n == 'pops2': sh = max(sh, 0.1)
    f *= 1 - kick
    scale = 0.06*float(np.linalg.norm(e - tg))
    e = e + np.array([math.sin(t*0.7)*0.05*scale + sh*scale*math.sin(t*73), math.sin(t*0.9+1)*0.04*scale + sh*scale*math.sin(t*57), 0])
    return e, tg, f, n
