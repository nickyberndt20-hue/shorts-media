"""Aura edit: THE ATOMIC BOMB (owner one-off, 2026-12-03).
Abstract, historical/awe level only: primitives + particles, no real people/photos, no technical detail.
Usage: python3 aura.py still 2.0 6.0 ...   |   python3 aura.py part <i> <n>   (renders frames i::n range chunk)
"""
import sys, os, math, subprocess, time
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 38.0
DROP = 27.48
NF = int(round(DUR*FPS))
QW, QH = W//4, H//4
SH = 2; SC = 1 << SH          # cv2 subpixel shift

def smooth(x): x = min(1.0, max(0.0, x)); return x*x*(3-2*x)
def lerp(a, b, x): return np.asarray(a, float)*(1-x) + np.asarray(b, float)*x
def nz(x, s=0.0): return (math.sin(x*1.0+s)*0.5 + math.sin(x*2.31+s*1.7)*0.3 + math.sin(x*4.13+s*2.9)*0.2)

# ---------------- camera ----------------
class Cam:
    def __init__(s, eye, tgt, fov):
        s.eye = np.array(eye, float); f = np.array(tgt, float) - s.eye; f /= np.linalg.norm(f)
        r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
        s.f, s.r, s.u = f, r, u; s.F = (H/2)/math.tan(math.radians(fov)/2)
    def proj(s, P):
        d = np.atleast_2d(P) - s.eye
        x = d @ s.r; y = d @ s.u; z = d @ s.f
        zz = np.where(z > 1e-3, z, 1e-3)
        return W/2 + s.F*x/zz, H/2 - s.F*y/zz, z
    def pdir(s, D):
        x = D @ s.r; y = D @ s.u; z = D @ s.f
        zz = np.where(z > 1e-3, z, 1e-3)
        return W/2 + s.F*x/zz, H/2 - s.F*y/zz, z

# ---------------- drawing context ----------------
class Ctx:
    def __init__(s):
        s.base = np.zeros((H, W), np.uint8)
        s.glow = np.zeros((QH, QW), np.float32)
        s.hero = np.zeros((QH, QW), np.float32)   # glow not affected by exposure
_KC = {}
def _kern(sq):
    k = round(sq*2)/2
    if k not in _KC:
        r = int(3*k) + 1; a = np.arange(-r, r+1, dtype=np.float32)
        g = np.exp(-(a[:, None]**2 + a[None, :]**2)/(2*k*k)).astype(np.float32); _KC[k] = (r, g)
    return _KC[k]
def stamp(layer, x, y, sigma, amp):
    if amp <= 0.003 or not np.isfinite(x) or not np.isfinite(y): return
    sq = min(max(0.7, sigma/4), 160); r, g = _kern(sq)
    cx, cy = int(round(x/4)), int(round(y/4))
    x0, x1, y0, y1 = cx-r, cx+r+1, cy-r, cy+r+1
    if x1 <= 0 or y1 <= 0 or x0 >= QW or y0 >= QH: return
    gx0, gy0 = max(0, -x0), max(0, -y0); gx1 = g.shape[1] - max(0, x1-QW); gy1 = g.shape[0] - max(0, y1-QH)
    layer[max(0, y0):min(QH, y1), max(0, x0):min(QW, x1)] += amp*g[gy0:gy1, gx0:gx1]
def circ(img, x, y, r, v):
    if r > 3000 or not np.isfinite(x): return
    cv2.circle(img, (int(x*SC), int(y*SC)), max(1, int(r*SC)), int(max(0, min(255, v*255))), -1, cv2.LINE_AA, SH)
def ball(img, x, y, r, lum, hx=-0.25, hy=-0.32):
    if r < 1.2: circ(img, x, y, 1.2, lum); return
    circ(img, x, y, r, lum*0.42)
    circ(img, x+hx*r*0.9, y+hy*r*0.9, r*0.66, lum*0.75)
    circ(img, x+hx*1.4*r, y+hy*1.4*r, r*0.28, min(1, lum*1.05))
def puff(img, x, y, r, lum, hx=0.0, hy=-1.0):
    circ(img, x, y, r, lum*0.38)
    circ(img, x+hx*0.2*r, y+hy*0.2*r, r*0.8, lum*0.68)
    circ(img, x+hx*0.4*r, y+hy*0.4*r, r*0.45, lum)
def line3(ctx, cam, A, B, v, th=2, n=1):
    xs, ys, zs = cam.proj(np.array([A, B]))
    if zs.min() < 0.2: return
    t = max(1, int(round(th))) if th >= 1 else 1
    cv2.line(ctx.base, (int(xs[0]*SC), int(ys[0]*SC)), (int(xs[1]*SC), int(ys[1]*SC)), int(min(255, v*255)), t, cv2.LINE_AA, SH)

# ---------------- background: stars, dust ----------------
rs = np.random.default_rng(7)
_sd = rs.normal(size=(1400, 3)); _sd[:, 1] = np.abs(_sd[:, 1])*1.2 + 0.02
STARS = _sd/np.linalg.norm(_sd, axis=1, keepdims=True)
STAR_B = rs.uniform(0.2, 1.0, 1400)**2; STAR_PH = rs.uniform(0, 6.28, 1400)
def stars(ctx, cam, t, amt=1.0, horizon=None):
    x, y, z = cam.pdir(STARS)
    ok = (z > 0.05) & (x >= 0) & (x < W) & (y >= 0) & (y < H)
    if horizon is not None: ok &= y < horizon
    b = STAR_B*(0.75 + 0.25*np.sin(t*3 + STAR_PH))*amt
    xi, yi = x[ok].astype(int), y[ok].astype(int); bv = (np.clip(b[ok], 0, 1)*230).astype(np.uint8)
    np.maximum.at(ctx.base, (yi, xi), bv)
    for k in np.nonzero(ok & (STAR_B > 0.55))[0]:
        stamp(ctx.glow, x[k], y[k], 5, 0.25*b[k])
DUST = rs.uniform(-1, 1, (160, 3)); DUST_PH = rs.uniform(0, 6.28, (160, 3))
def dust(ctx, cam, t, center, size, amt=1.0):
    P = np.asarray(center) + DUST*size + 0.15*size*np.sin(t*0.3 + DUST_PH)
    x, y, z = cam.proj(P)
    for k in range(len(P)):
        if z[k] < 0.3: continue
        rr = cam.F*0.02*size/z[k]
        stamp(ctx.glow, x[k], y[k], 2 + min(rr, 14), 0.06*amt*(0.5+0.5*math.sin(t*2+k)))

# ---------------- atom ----------------
def _pack(n, R, dmin, seed):
    g = np.random.default_rng(seed); pts = [np.zeros(3)]
    while len(pts) < n:
        p = g.uniform(-R, R, 3)
        if np.linalg.norm(p) > R: continue
        if all(np.linalg.norm(p-q) > dmin for q in pts): pts.append(p)
    return np.array(pts)
NUC = _pack(34, 1.05, 0.42, 3)
NUC_L = np.where(np.arange(34) % 2 == 0, 0.95, 0.62)
ORB_N = [np.array(v, float)/np.linalg.norm(v) for v in ((0.3, 1, 0.2), (1, 0.3, -0.4), (-0.6, 0.4, 1))]
def rotm(ax, a):
    ax = np.asarray(ax, float); ax /= np.linalg.norm(ax); c, s = math.cos(a), math.sin(a); x, y, z = ax
    return np.array([[c+x*x*(1-c), x*y*(1-c)-z*s, x*z*(1-c)+y*s], [y*x*(1-c)+z*s, c+y*y*(1-c), y*z*(1-c)-x*s], [z*x*(1-c)-y*s, z*y*(1-c)+x*s, c+z*z*(1-c)]])
def orbit_basis(n):
    a = np.cross(n, [0, 0, 1.0]);
    if np.linalg.norm(a) < 1e-3: a = np.cross(n, [1.0, 0, 0])
    a /= np.linalg.norm(a); b = np.cross(n, a); return a, b

def draw_nucleons(ctx, cam, P, L, rad=0.38, glow=0.0):
    x, y, z = cam.proj(P); order = np.argsort(-z)
    for k in order:
        if z[k] < 0.3: continue
        r = cam.F*rad/z[k]; ball(ctx.base, x[k], y[k], r, L[k]*0.8)
        if glow > 0: stamp(ctx.glow, x[k], y[k], r*1.6, glow)

def draw_atom(ctx, cam, t, center=(0, 0, 0), spin=0.35, electrons=1.0, th=None, orbit_r=3.2):
    """th = time since neutron hit (None = calm atom)."""
    C = np.asarray(center, float)
    Rm = rotm((0.2, 1, 0.1), t*spin) @ rotm((1, 0, 0), 0.35)
    P = NUC @ Rm.T
    L = NUC_L.copy(); flash = 0.0
    if th is not None:
        if th < 0:   # incoming neutron
            q = C + np.array([-11*(-th)/1.0, 0.25*(-th), 0])
            if th > -1.6:
                for k in range(6):
                    qq = C + np.array([-11*(-th+0.03*k)/1.0, 0.25*(-th+0.03*k), 0])
                    x, y, z = cam.proj(qq); stamp(ctx.glow, x[0], y[0], 10, 0.5*(1-k/6))
                x, y, z = cam.proj(q); r = cam.F*0.36/max(z[0], .3); ball(ctx.base, x[0], y[0], r, 0.9); stamp(ctx.glow, x[0], y[0], r*2, 0.5)
        else:
            P = NUC.copy()
            if th < 0.4:
                w = math.sin(math.pi*th/0.4)
                P[:, 0] *= 1 + 0.45*w; P[:, 1] *= 1 - 0.18*w; P[:, 2] *= 1 - 0.18*w
                L = L + 0.25*w
            else:
                a = th - 0.4
                d = 1.1*(1-math.exp(-a*3.0)) + 0.12*a
                side = np.where(NUC[:, 0] >= 0, 1.0, -1.0)
                P[:, 0] = P[:, 0]*0.8 + side*(0.35 + d)
                P[:, 1] += side*0.15*d
                flash = math.exp(-a*5)
                L = L + 0.9*flash
                for j, dv in enumerate(((0.2, 1, 0.3), (-0.4, -1, 0.5), (0.1, 0.2, 1))):
                    dv = np.array(dv)/np.linalg.norm(dv)
                    for k in range(7):
                        q = C + dv*max(0, a-0.025*k)*7
                        x, y, z = cam.proj(q)
                        if z[0] > 0.3: stamp(ctx.glow, x[0], y[0], 9, 0.7*(1-k/7))
                    x, y, z = cam.proj(C + dv*a*7)
                    if z[0] > 0.3: circ(ctx.base, x[0], y[0], max(2, cam.F*0.13/z[0]), 1.0)
            P = P @ rotm((0, 1, 0), 0.5).T
        electrons = electrons*(1 - smooth((th-0.3)/0.3)) if th >= 0 else electrons
    P = P + C
    x0, y0, z0 = cam.proj(C)
    if z0[0] > 0.3:
        stamp(ctx.glow, x0[0], y0[0], cam.F*1.3/z0[0], 0.10 + 0.9*flash)
    # electrons + orbits
    if electrons > 0.01:
        for i, n in enumerate(ORB_N):
            a_, b_ = orbit_basis(n); ang = np.linspace(0, 2*np.pi, 140)
            ring = C + orbit_r*(np.outer(np.cos(ang), a_) + np.outer(np.sin(ang), b_))
            x, y, z = cam.proj(ring)
            if z.min() > 0.3:
                pts = (np.stack([x, y], 1)*SC).astype(np.int32)
                cv2.polylines(ctx.base, [pts], True, int(60*electrons), 2, cv2.LINE_AA, SH)
            ph = t*(2.2 + 0.4*i) + i*2.1
            for k in range(14):
                e = C + orbit_r*(math.cos(ph-0.045*k)*a_ + math.sin(ph-0.045*k)*b_)
                x, y, z = cam.proj(e)
                if z[0] < 0.3: continue
                if k == 0:
                    circ(ctx.base, x[0], y[0], max(3, cam.F*0.12/z[0]), electrons)
                stamp(ctx.glow, x[0], y[0], 12 if k == 0 else 7, electrons*(1.1 if k == 0 else 0.45*(1-k/14)))
    draw_nucleons(ctx, cam, P, np.clip(L*0.85, 0, 1.2), glow=0.15*flash)
    return flash

# ---------------- chain reaction ----------------
class Chain:
    def __init__(s, n, extent, speed, t0, seed, rad, seed_pos=None, kids=3, delay=0.12, fl=0.6):
        g = np.random.default_rng(seed)
        P = g.uniform(-1, 1, (n*3, 3)); P = P[np.linalg.norm(P, axis=1) < 1][:n]*np.asarray(extent)
        if seed_pos is not None: P[0] = seed_pos
        s.P, s.rad, s.n = P, rad, len(P); s.fl = fl
        s.T = np.full(s.n, np.inf); s.T[0] = t0
        s.paths = []    # (A, B, ts, te)
        s.dirs = g.normal(size=(s.n, 3)); s.dirs /= np.linalg.norm(s.dirs, axis=1, keepdims=True)
        done = np.zeros(s.n, bool); import heapq
        h = [(t0, 0)]
        while h:
            tt, i = heapq.heappop(h)
            if done[i]: continue
            done[i] = True
            d = np.linalg.norm(P - P[i], axis=1); d[done] = np.inf
            cand = np.argsort(d)[:kids + int(g.integers(0, 2))]
            for j in cand:
                if not np.isfinite(d[j]): continue
                te = tt + d[j]/speed
                if te + delay < s.T[j]:
                    s.T[j] = te + delay; heapq.heappush(h, (s.T[j], j)); s.paths.append((P[i], P[j], tt, te))
            lost = g.normal(size=3); lost /= np.linalg.norm(lost)
            s.paths.append((P[i], P[i] + lost*np.mean(extent)*0.8, tt, tt + np.mean(extent)*0.8/speed))
        s.paths_A = np.array([p[0] for p in s.paths]); s.paths_B = np.array([p[1] for p in s.paths])
        s.paths_t = np.array([[p[2], p[3]] for p in s.paths])
    def draw(s, ctx, cam, t):
        age = t - s.T
        x, y, z = cam.proj(s.P)
        order = np.argsort(-z); flash_total = 0.0
        for k in order:
            if z[k] < 0.4: continue
            r = cam.F*s.rad/z[k]
            if r > 900: continue
            a = age[k]
            if a < 0:
                ball(ctx.base, x[k], y[k], r, 0.62)
                pass
            else:
                sep = min(1, a*2.5)*r*1.3 + a*r*0.4
                dx, dy = s.dirs[k, 0], s.dirs[k, 1]
                lum = 0.45 + 0.6*math.exp(-a*3)
                ball(ctx.base, x[k]+dx*sep, y[k]+dy*sep, r*0.72, lum)
                ball(ctx.base, x[k]-dx*sep, y[k]-dy*sep, r*0.72, lum)
                f = math.exp(-a*4.5)
                if f > 0.02:
                    stamp(ctx.glow, x[k], y[k], r*1.8 + 6, s.fl*f); flash_total += f
        act = (s.paths_t[:, 0] <= t) & (t < s.paths_t[:, 1])
        for k in np.nonzero(act)[0]:
            u = (t - s.paths_t[k, 0])/(s.paths_t[k, 1] - s.paths_t[k, 0])
            for j in range(4):
                uu = max(0, u - 0.06*j)
                q = s.paths_A[k]*(1-uu) + s.paths_B[k]*uu
                xx, yy, zz = cam.proj(q)
                if zz[0] < 0.4: continue
                if j == 0: circ(ctx.base, xx[0], yy[0], max(1.5, cam.F*0.08/zz[0]), 1.0)
                stamp(ctx.glow, xx[0], yy[0], 7, 0.8*(1-j/4))
        return flash_total
CHAIN_C = Chain(70, (7.5, 5.0, 3.0), 5.0, 9.05, 11, 0.42, seed_pos=(-2.5, 0.5, 0), kids=2)
CHAIN_D = Chain(1000, (16, 16, 16), 9.0, 12.8, 5, 0.42, seed_pos=(0, 0, 0), kids=3, delay=0.05, fl=0.22)

# ---------------- desert + tower ----------------
MTN_A = np.linspace(0, 2*np.pi, 721)
_mh = np.zeros(721)
for k, (fq, am) in enumerate(((3, 9), (7, 6), (13, 3), (29, 1.5), (61, .7))):
    _mh += am*np.sin(MTN_A*fq + k*1.3)
MTN = np.stack([np.cos(MTN_A)*420, np.clip(_mh + 10, 1, None)*1.2, np.sin(MTN_A)*420], 1)
BRUSH = rs.uniform(-1, 1, (420, 2))*np.array([90, 90]); BRUSH_S = rs.uniform(0.15, 0.45, 420)
DUNES = []
for k in range(28):
    zz = -150 + k*11; xs = np.linspace(-260, 260, 90)
    DUNES.append(np.stack([xs, 0.15*np.sin(xs*0.05 + k) + 0.02, np.full_like(xs, zz) + 3*np.sin(xs*0.03 + k*2)], 1))

def horizon_y(cam):
    fwd = cam.f.copy(); fwd[1] = 0; fwd /= np.linalg.norm(fwd)
    x, y, z = cam.proj(cam.eye*np.array([1, 0, 1]) + fwd*5000)
    return y[0]
SKY_ROWS = np.arange(H, dtype=np.float32)
MOON = np.array([-0.38, 0.42, -1.0]); MOON /= np.linalg.norm(MOON)
def desert(ctx, cam, t, glowG=0.0, star_amt=1.0, brush=True):
    hy = horizon_y(cam)
    # sky gradient
    d = (hy - SKY_ROWS)/H                       # >0 above horizon
    sky = 0.02 + 0.13*np.exp(-np.clip(d, 0, None)*5.5) + glowG*0.18*np.exp(-np.clip(d, 0, None)*3)
    gnd = 0.075 + 0.05*np.clip(-d, 0, 0.6) + glowG*0.12
    col = np.where(d > 0, sky, gnd)
    ctx.base[:] = (np.clip(col, 0, 1)*255).astype(np.uint8)[:, None]
    stars(ctx, cam, t, 1.4*star_amt*(1 - min(1, glowG*1.5)), horizon=hy)
    mx, my, mz = cam.pdir(MOON[None])
    if mz[0] > 0.05 and my[0] < hy - 20:
        mr = cam.F*0.012
        circ(ctx.base, mx[0], my[0], mr, 0.75*(1 - min(1, glowG)))
        circ(ctx.base, mx[0] + mr*0.25, my[0] - mr*0.15, mr*0.8, 0.88*(1 - min(1, glowG)))
        stamp(ctx.glow, mx[0], my[0], mr*5, 0.18*(1 - min(1, glowG)))
    # mountains
    x, y, z = cam.proj(MTN); ok = z > 1
    if ok.sum() > 3:
        idx = np.nonzero(ok)[0]
        # split into contiguous runs
        runs = np.split(idx, np.nonzero(np.diff(idx) != 1)[0] + 1)
        for rn in runs:
            if len(rn) < 2: continue
            pts = np.stack([x[rn], y[rn]], 1)
            pts = np.vstack([pts, [pts[-1, 0], hy + 1], [pts[0, 0], hy + 1]])
            cv2.fillPoly(ctx.base, [(pts*SC).astype(np.int32)], int((0.03 + glowG*0.1)*255), cv2.LINE_AA, SH)
    # ground fill below horizon again (mountain base) and dune lines
    for dl in DUNES:
        x, y, z = cam.proj(dl); ok = z > 1
        if ok.sum() < 2: continue
        pts = (np.stack([x[ok], y[ok]], 1)*SC).astype(np.int32)
        cv2.polylines(ctx.base, [pts], False, int((0.13 + glowG*0.15)*255), 1, cv2.LINE_AA, SH)
    if brush:
        P = np.stack([BRUSH[:, 0], np.zeros(len(BRUSH)), BRUSH[:, 1]], 1)
        x, y, z = cam.proj(P)
        for k in np.argsort(-z):
            if z[k] < 0.5: continue
            r = cam.F*BRUSH_S[k]/z[k]
            if r < 0.6: continue
            cv2.ellipse(ctx.base, (int(x[k]*SC), int((y[k]-r*0.3)*SC)), (int(r*SC), int(r*0.55*SC)), 0, 0, 360, int((0.02 + glowG*0.2)*255), -1, cv2.LINE_AA, SH)

TOWER_H = 3.0
def tower_lines():
    L = []; lv = 7
    def sq(h):
        w = 0.62 - (0.62-0.26)*h/TOWER_H
        return [np.array(p) for p in ((-w, h, -w), (w, h, -w), (w, h, w), (-w, h, w))]
    levels = [sq(TOWER_H*i/lv) for i in range(lv+1)]
    for c in range(4):
        for i in range(lv): L.append((levels[i][c], levels[i+1][c], 1.0))
    for i in range(1, lv+1):
        for c in range(4): L.append((levels[i][c], levels[i][(c+1) % 4], 0.8))
    for i in range(lv):
        for c in range(4):
            L.append((levels[i][c], levels[i+1][(c+1) % 4], 0.6)); L.append((levels[i][(c+1) % 4], levels[i+1][c], 0.6))
    return L
TOWER = tower_lines()
def tower(ctx, cam, t, lum=0.5, top_light=0.0):
    for A, B, k in TOWER:
        x, y, z = cam.proj(np.array([A, B]))
        if z.min() < 0.2: continue
        th = max(1, min(6, cam.F*0.035/z.mean()))
        line3(ctx, cam, A, B, lum*k, th)
    # small abstract box on top
    c = np.array([0, TOWER_H + 0.22, 0]); s = np.array([0.28, 0.22, 0.28])
    corners = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)])*s + c
    x, y, z = cam.proj(corners)
    if z.min() > 0.2:
        hull = cv2.convexHull((np.stack([x, y], 1)*SC).astype(np.int32))
        cv2.fillConvexPoly(ctx.base, hull, int(lum*0.55*255), cv2.LINE_AA, SH)
        top = corners[[2, 3, 7, 6]]; xt, yt, zt = cam.proj(top)
        cv2.fillConvexPoly(ctx.base, (np.stack([xt, yt], 1)*SC).astype(np.int32), int(lum*0.85*255), cv2.LINE_AA, SH)
    if top_light > 0:
        x, y, z = cam.proj(c)
        stamp(ctx.hero, x[0], y[0], 6 + 10*top_light, 0.4 + 2.2*top_light)
        circ(ctx.base, x[0], y[0], 2 + 3*top_light, 1.0)

# ---------------- mushroom cloud ----------------
rc = np.random.default_rng(21)
CAP = dict(th=rc.uniform(0, 2*np.pi, 760), ph=rc.uniform(0, 2*np.pi, 760), u=np.sqrt(rc.uniform(0.05, 1, 760)), sz=rc.uniform(0.7, 1.3, 760))
STEM = dict(v=rc.uniform(0, 1, 340), ang=rc.uniform(0, 2*np.pi, 340), rr=rc.uniform(0, 1, 340), sz=rc.uniform(0.7, 1.3, 340))
SKIRT = dict(ang=rc.uniform(0, 2*np.pi, 300), rr=rc.uniform(0.25, 1, 300), hh=rc.uniform(0, 1, 300), sz=rc.uniform(0.7, 1.3, 300))
WALL = dict(ang=rc.uniform(0, 2*np.pi, 560), dr=rc.uniform(0, 1, 560), hh=rc.uniform(0, 1, 560)**2, sz=rc.uniform(0.7, 1.3, 560))
def cloud_params(a):
    G = 0.22 + 0.78*math.exp(-a/1.6)
    Rf = 9*(1-math.exp(-a*3.5))
    Hc = 0.6*Rf + 30*(1-math.exp(-a/5.5))
    Rm = 1.0 + 11*(1-math.exp(-a/3.0))
    rm = max(0.6*Rf, 3 + 5*(1-math.exp(-a/3)))
    Rs = 4 + 26*a**0.72
    return G, Rf, Hc, Rm, rm, Rs
def cloud(ctx, cam, a):
    G, Rf, Hc, Rm, rm, Rs = cloud_params(a)
    hot = math.exp(-a/0.35)
    P, R, Lm = [], [], []
    # cap (rolling torus)
    e = np.stack([np.cos(CAP['th']), np.zeros(760), np.sin(CAP['th'])], 1)
    ph = CAP['ph'] + 0.55*a; u = CAP['u']
    cp = e*(Rm + rm*u*np.cos(ph))[:, None]; cp[:, 1] = Hc + rm*u*np.sin(ph)*0.8
    P.append(cp); R.append(rm*0.33*CAP['sz'] + 0.5)
    Lm.append(0.24 + G*(0.25 + 0.95*(1-u)**2)*(0.75 - 0.25*np.sin(ph)) + 0.1*(np.sin(ph) > 0.3) + 1.4*hot)
    # stem
    gs = smooth((a-0.35)/1.4)
    if gs > 0:
        top = (Hc - rm*0.45)*gs; v = STEM['v']; h = v*top
        rr_ = (1.0 + 0.15*Rm)*(0.45 + 0.55*STEM['rr'])*(1 + 1.6*(1-v)**4)
        ang = STEM['ang'] + 0.35*a
        P.append(np.stack([rr_*np.cos(ang), h, rr_*np.sin(ang)], 1)); R.append((1.3 + 0.12*Rm)*STEM['sz']*(0.4 + 0.6*gs))
        Lm.append(0.12 + G*0.5*v + 0.03)
    # skirt
    Rd = 2 + 14*(1-math.exp(-a/2.2)); g2 = min(1, a/0.5)
    rr_ = Rd*SKIRT['rr']; ang = SKIRT['ang'] + 0.1*a
    P.append(np.stack([rr_*np.cos(ang), SKIRT['hh']*(1 + 3*(1-math.exp(-a/2))), rr_*np.sin(ang)], 1))
    R.append((1.4 + 1.6*SKIRT['hh'])*SKIRT['sz']*g2); Lm.append(0.1 + G*0.3*(1-SKIRT['rr']) + 0.6*hot)
    # dust wall riding the shockwave
    if a > 0.12:
        rr_ = Rs - 5*WALL['dr']*min(1, a); ang = WALL['ang']
        P.append(np.stack([rr_*np.cos(ang), WALL['hh']*(1.2 + 3.0*min(1, a/3)), rr_*np.sin(ang)], 1))
        R.append((0.7 + 1.3*WALL['sz'])*(1 + 0.08*a)); Lm.append(0.14 + 0.35*math.exp(-a/2)*(1-WALL['dr']) + 0.1*G)
    P = np.vstack(P); R = np.concatenate(R); Lm = np.concatenate(Lm)
    x, y, z = cam.proj(P)
    core = np.array([0, Hc, 0]); cx, cy, cz = cam.proj(core)
    # shockwave ring (behind/under)
    ang = np.linspace(0, 2*np.pi, 241)
    ring = np.stack([Rs*np.cos(ang), np.full(241, 0.3), Rs*np.sin(ang)], 1)
    rxs, rys, rzs = cam.proj(ring)
    ringv = 0.95*math.exp(-a/3.5)
    if ringv > 0.02:
        ok = rzs > 0.5
        idx = np.nonzero(ok)[0]
        for rn in np.split(idx, np.nonzero(np.diff(idx) != 1)[0] + 1):
            if len(rn) < 2: continue
            pts = (np.stack([rxs[rn], rys[rn]], 1)*SC).astype(np.int32)
            cv2.polylines(ctx.base, [pts], False, int(ringv*255), 3, cv2.LINE_AA, SH)
        for k in idx[::2]:
            stamp(ctx.glow, rxs[k], rys[k], max(10, cam.F*3.0/rzs[k]), 0.12*ringv)
    # puffs back to front
    order = np.argsort(-z)
    G_rel = min(1, G*1.3)
    for k in order:
        if z[k] < 0.6: continue
        r = cam.F*R[k]/z[k]
        if r < 0.5 or r > 300: continue
        if x[k] < -r or x[k] > W + r or y[k] < -r or y[k] > H + r: continue
        if cz[0] > 0.5:
            dx, dy = cx[0]-x[k], cy[0]-y[k]; n = math.hypot(dx, dy) + 1e-6
            hx = G_rel*dx/n; hy = G_rel*dy/n + (1-G_rel)*(-1)
        else: hx, hy = 0, -1
        puff(ctx.base, x[k], y[k], r, min(1.0, Lm[k]), hx, hy)
    # glow
    if cz[0] > 0.5:
        rr = cam.F*(Rm + rm)/cz[0]
        stamp(ctx.glow, cx[0], cy[0], rr*1.1, 2.0*hot + 0.18*G)
        stamp(ctx.glow, cx[0], cy[0], rr*0.45, 1.0*hot + 0.35*G)
    gx, gy, gz = cam.proj(np.array([0, 0.5, 0]))
    if gz[0] > 0.5: stamp(ctx.glow, gx[0], gy[0], cam.F*(14 + Rs*0.3)/gz[0], 0.18*G + 0.8*hot)
    sel = np.nonzero((z > 0.6))[0][:760:4]
    for k in sel:
        if Lm[k] > 0.5: stamp(ctx.glow, x[k], y[k], cam.F*R[k]/z[k], 0.1*G)
    return G

# ---------------- shots ----------------
def S(t0, t1, kind, eye0, tgt0, fov0, eye1=None, tgt1=None, fov1=None, **kw):
    return dict(t0=t0, t1=t1, kind=kind, e0=eye0, g0=tgt0, f0=fov0, e1=eye1 or eye0, g1=tgt1 or tgt0, f1=fov1 or fov0, **kw)
def orbit(r, ang, h): return (r*math.sin(ang), h, r*math.cos(ang))
SHOTS = [
    # 0-12.8 quiet intro
    S(0.00, 2.09, 'atom', (0, -0.5, 16), (0, -1.6, 0), 38, (0, -0.4, 13.5), (0, -1.6, 0), 38),
    S(2.09, 4.30, 'atom', (5, 1.5, 13), (0, -1.4, 0), 40, (4.0, 1.0, 11), (0, -1.4, 0), 40),
    S(4.30, 6.94, 'split', (0, 0.5, 15), (0, -1.6, 0), 40, (0, 0.4, 14), (0, -1.6, 0), 40, hit=5.32),
    S(6.94, 8.50, 'split', (-2.2, 1.6, 15), (0, -1.3, 0), 42, (-1.6, 1.2, 17.5), (0, -1.3, 0), 42, hit=5.32),
    S(8.50, 10.57, 'chainC', (0, 0, 22), (0, -2.6, 0), 40, (0, 0, 19), (0, -2.6, 0), 40),
    S(10.57, 12.80, 'chainC', (9, 4, 17), (0, -2.0, 0), 42, (7, 3, 15), (0, -2.0, 0), 42),
    # 12.8-16.5 swell
    S(12.80, 14.21, 'chainD', (0, 0, 30), (0, 0, 0), 50, (0, 0, 48), (0, 0, 0), 50),
    S(14.21, 15.42, 'chainD', (30, 12, 34), (0, 0, 0), 50, (36, 14, 40), (0, 0, 0), 50),
    S(15.42, 16.50, 'chainD', (-34, -6, 38), (0, 0, 0), 50, (-44, -8, 46), (0, 0, 0), 50),
    # 16.5-25 Trinity desert, calm
    S(16.50, 19.04, 'desert', (2.4, 1.7, 26), (0, 3.2, 0), 40, (2.0, 1.7, 22), (0, 3.2, 0), 40),
    S(19.04, 21.87, 'desert', (1.6, 0.35, 5.2), (0, 4.0, 0), 56, (1.2, 0.35, 4.6), (0, 4.2, 0), 56),
    S(21.87, 23.48, 'desert', (-10, 2.6, 9), (0, 2.6, 0), 34, (-9.4, 2.6, 8.4), (0, 2.6, 0), 34),
    S(23.48, 25.10, 'desert', (7, 9, 38), (0, 2.6, 0), 36, (6.5, 8.6, 36), (0, 2.6, 0), 36),
    # 25-27.48 build-up, cuts on beats
    S(25.10, 25.50, 'desert', (0.9, 2.9, 3.2), (0, 3.1, 0), 50, (0.8, 2.95, 2.8), (0, 3.15, 0), 50),
    S(25.50, 25.89, 'desert', (3, 1.6, 30), (0, 3.0, 0), 42, (2.6, 1.6, 27), (0, 3.0, 0), 42),
    S(25.89, 26.28, 'atom', (0, 0, 10.5), (0, -1.0, 0), 40, (0, 0, 9), (0, -1.0, 0), 40, spin=1.4),
    S(26.28, 26.68, 'desert', (1.4, 0.3, 4.6), (0, 4.0, 0), 58, (1.1, 0.3, 4.0), (0, 4.2, 0), 58),
    S(26.68, 27.10, 'split', (0, 0.4, 12), (0, -1.0, 0), 40, (0, 0.4, 10), (0, -1.0, 0), 40, hit=26.42),
    S(27.10, DROP, 'desert', (0.0, 2.4, 9), (0, 3.2, 0), 40, (0.0, 2.6, 6.5), (0, 3.25, 0), 40, toplight=True),
    # DROP
    S(DROP, 29.12, 'cloud', (0, 5, 150), (0, 13, 0), 42, (0, 6, 165), (0, 19, 0), 42),
    S(29.12, 29.93, 'cloud', (40, 1.5, 95), (0, 22, 0), 50, (36, 1.5, 90), (0, 24, 0), 50),
    S(29.93, 30.72, 'cloud', (0, 2.5, 96), (0, 16, 0), 48, (0, 2.5, 90), (0, 16, 0), 48),
    S(30.72, 31.14, 'split', (0, 0.4, 11), (0, 0, 0), 40, (0, 0.4, 9), (0, 0, 0), 40, hit=30.40),
    S(31.14, 31.95, 'cloud', (-50, 32, 70), (0, 24, 0), 40, (-45, 33, 64), (0, 25, 0), 40),
    S(31.95, 32.35, 'chainD', (0, 0, 26), (0, 0, 0), 50, (0, 0, 22), (0, 0, 0), 50, toff=-18.6),
    S(32.35, 33.13, 'cloud', (60, 60, 120), (0, 14, 0), 46, (55, 57, 114), (0, 15, 0), 46),
    S(33.13, 33.55, 'cloud', (0, 22, 95), (0, 26, 0), 32, (0, 23, 85), (0, 26, 0), 30),
    S(33.55, 33.95, 'cloud', (10, 1.2, 112), (0, 9, 0), 52, (9, 1.2, 108), (0, 9, 0), 52),
    S(33.95, 34.76, 'cloudorbit', None, (0, 22, 0), 48, r=92, h=3, a0=0.9, a1=1.15),
    S(34.76, 35.60, 'atom', (0, 0, 12), (0, 0, 0), 40, (0, 0, 8.5), (0, 0, 0), 40, spin=2.2),
    S(35.60, 36.40, 'cloud', (80, 20, 150), (0, 20, 0), 42, (74, 20, 142), (0, 20, 0), 42),
    S(36.40, DUR, 'cloud', (0, 8, 165), (0, 22, 0), 42, (0, 9, 145), (0, 23, 0), 42),
]
for i, s in enumerate(SHOTS): s['name'] = f'{i:02d}_{s["kind"]}'

def shot_at(t):
    for s in SHOTS:
        if s['t0'] <= t < s['t1']: return s
    return SHOTS[-1]
def cam_of(s, t):
    x = (t - s['t0'])/(s['t1'] - s['t0']); e = smooth(x)*0.6 + x*0.4
    if s['kind'] == 'cloudorbit':
        ang = s['a0'] + (s['a1']-s['a0'])*e
        return Cam(orbit(s['r'], ang, s['h']), s['g0'], s['f0'])
    return Cam(lerp(s['e0'], s['e1'], e), lerp(s['g0'], s['g1'], e), s['f0'] + (s['f1']-s['f0'])*e)

# ---------------- global effects ----------------
POST_BEATS = [27.91, 28.31, 28.7, 29.12, 29.51, 29.93, 30.33, 30.72, 31.14, 31.53, 31.95, 32.35, 32.74, 33.13, 33.55, 33.95, 34.37, 34.76,
              35.18, 35.6, 36.0, 36.4, 36.8, 37.2]
PRE_BEATS = [25.1, 25.5, 25.89, 26.28, 26.68, 27.1]
FLASHES = [(12.8, 0.9, 0.3), (23.48, 0.18, 0.35), (26.68, 0.45, 0.15), (29.12, 0.3, 0.1), (29.93, 0.3, 0.1), (30.72, 0.35, 0.12),
           (31.95, 0.35, 0.12), (32.35, 0.3, 0.1), (33.13, 0.6, 0.2), (34.76, 0.3, 0.12), (35.6, 0.25, 0.1), (36.4, 0.4, 0.2)]
GLITCH = [(12.8, 0.12), (25.89, 0.1), (26.68, 0.12), (DROP+0.1, 0.25), (30.72, 0.1), (31.95, 0.1), (33.13, 0.12), (34.76, 0.1)]
def flash_at(t):
    if DROP <= t < DROP + 0.1: return 1.0
    f = 0.0
    if t >= DROP + 0.1: f = max(f, 0.85*math.exp(-(t-DROP-0.1)/0.22))
    for t0, a, d in FLASHES:
        if t >= t0: f = max(f, a*math.exp(-(t-t0)/d*3) if t-t0 < d*3 else 0)
    return min(1, f)
def exposure_at(t):
    e = smooth(t/0.5)
    if 16.5 <= t < 25.1: e *= 1 - 0.32*smooth((t-16.5)/8.5)
    if 25.1 <= t < DROP: e *= 0.75
    if 27.1 <= t < DROP: e *= 1 - 0.93*smooth((t-27.1)/0.3)
    if t >= 37.5: e *= 1 - smooth((t-37.5)/0.5)
    return e
def shake_at(t):
    amp, zoom = 0.0, 0.0
    if 12.8 <= t < 14.5: amp += 18*math.exp(-(t-12.8)*3)
    if 25.0 <= t < DROP: amp += 3 + 14*((t-25)/2.48)**2
    if t >= DROP:
        a = t - DROP; amp += 42*math.exp(-a/0.9) + 4; zoom += 0.07*math.exp(-a*3)
        for b in POST_BEATS:
            if 0 <= t-b < 0.35: amp += 14*math.exp(-(t-b)*12); zoom += 0.045*math.exp(-(t-b)*10)
    for b in PRE_BEATS:
        if 0 <= t-b < 0.3: zoom += 0.03*math.exp(-(t-b)*10)
    return amp*nz(t*23, 1), amp*nz(t*19, 4), amp*0.0007*nz(t*13, 7), zoom
def glitch_at(t):
    for t0, d in GLITCH:
        if t0 <= t < t0 + d: return 1 - (t-t0)/d
    return 0.0

# ---------------- titles ----------------
FB = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
FI = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat-Italic[wght].ttf'
def _font(path, size, wght):
    f = ImageFont.truetype(path, size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
TITLES = [
    ('THE ATOM', '- aka smaller than you can imagine', 0.49, 4.11, 1430),
    ('THE SPLIT', '- aka fission', 4.50, 8.15, 1430),
    ('THE CHAIN', '- aka chain reaction', 8.54, 12.59, 1430),
    ('TRINITY', '- aka July 16, 1945', 17.02, 22.27, 1500),
    ('THE BOMB', '- aka the day the world changed', 27.62, 30.72, 1560),
]
_TC = {}
def title_layer(text, sub, sp_k):
    key = (text, round(sp_k, 2))
    if key in _TC: return _TC[key]
    size = 124
    while True:
        f = _font(FB, size, 800); sp = int(size*0.42*sp_k)
        ws = [f.getbbox(c)[2] - f.getbbox(c)[0] if c != ' ' else size*0.3 for c in text]
        tw = sum(ws) + sp*(len(text)-1)
        if tw <= 940 or size < 60: break
        size -= 6
    fs = _font(FI, 52, 400)
    while fs.getbbox(sub)[2] > 900: fs = _font(FI, fs.size - 2, 400)
    Wl, Hl = 1080, size + 140
    lay = Image.new('L', (Wl, Hl), 0); d = ImageDraw.Draw(lay)
    x = (Wl - tw)/2
    for c, w in zip(text, ws):
        if c != ' ': d.text((x - f.getbbox(c)[0], 20), c, font=f, fill=255)
        x += w + sp
    sb = fs.getbbox(sub); d.text(((Wl - (sb[2]-sb[0]))/2 - sb[0], size + 52), sub, font=fs, fill=200)
    a = np.asarray(lay, np.float32)/255
    glow = np.asarray(lay.filter(ImageFilter.GaussianBlur(14)), np.float32)/255
    shadow = np.asarray(lay.filter(ImageFilter.GaussianBlur(22)), np.float32)/255
    _TC[key] = (a, glow, shadow, Hl)
    if len(_TC) > 400: _TC.clear()
    return _TC[key]
def draw_titles(rgb, t):
    for text, sub, t0, t1, yc in TITLES:
        if not (t0 <= t < t1): continue
        fi = smooth((t - t0)/0.45); fo = 1 - smooth((t - (t1 - 0.3))/0.3); al = fi*fo
        sp_k = 0.7 + 0.3*smooth((t - t0)/1.2) + 0.06*(t - t0)/(t1 - t0)
        a, glow, shadow, Hl = title_layer(text, sub, sp_k)
        y0 = int(yc - Hl/2); y1 = y0 + Hl
        reg = rgb[y0:y1]
        reg *= (1 - 0.85*np.clip(shadow*1.6, 0, 1)*al)[..., None]
        reg += (0.35*glow*al)[..., None]
        reg[:] = reg*(1 - a*al)[..., None] + (a*al)[..., None]*np.array([1.0, 0.98, 0.95], np.float32)

# ---------------- frame ----------------
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.62*np.clip(((XX - W/2)/(W*0.62))**2 + ((YY - H/2)/(H*0.6))**2, 0, 1)**1.3).astype(np.float32)
_gr = np.random.default_rng(99)
GRAIN = [cv2.GaussianBlur(_gr.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.7)*0.05 for _ in range(6)]
TINT = np.array([1.0, 0.985, 0.955], np.float32)

def frame(t):
    ctx = Ctx(); s = shot_at(t); cam = cam_of(s, t); k = s['kind']
    if k in ('atom', 'split'):
        stars(ctx, cam, t, 0.35)
        dust(ctx, cam, t, cam.eye + cam.f*8, 6)
        if k == 'atom': draw_atom(ctx, cam, t, spin=s.get('spin', 0.35))
        else: draw_atom(ctx, cam, t, spin=0.2, th=t - s['hit'])
    elif k == 'chainC':
        stars(ctx, cam, t, 0.3); dust(ctx, cam, t, cam.eye + cam.f*10, 8)
        CHAIN_C.draw(ctx, cam, t)
        if 8.5 <= t < 9.05:   # incoming starter neutron
            u = (t - 8.5)/0.55; q = np.array(CHAIN_C.P[0]) + np.array([-9*(1-u), 2*(1-u), 0])
            x, y, z = cam.proj(q); circ(ctx.base, x[0], y[0], 4, 1); stamp(ctx.glow, x[0], y[0], 10, 1.0)
    elif k == 'chainD':
        stars(ctx, cam, t, 0.3)
        CHAIN_D.draw(ctx, cam, t + s.get('toff', 0.0))
    elif k == 'desert':
        desert(ctx, cam, t)
        tl = 0.0
        if s.get('toplight'): tl = smooth((t - 27.1)/0.36)
        tower(ctx, cam, t, 0.55, tl)
        dust(ctx, cam, t, cam.eye + cam.f*6, 5, 0.6)
    else:  # cloud
        a = t - DROP; G, *_ = cloud_params(a)
        desert(ctx, cam, t, glowG=G*0.6 + 0.6*math.exp(-a/0.3), star_amt=0.6)
        cloud(ctx, cam, a)
        ctx.base = cv2.GaussianBlur(ctx.base, (0, 0), 2.2)
    # ---- post ----
    img = ctx.base.astype(np.float32)*(1/255)
    g = cv2.GaussianBlur(ctx.glow, (0, 0), 1.6)
    img += cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
    sm = cv2.resize(img, (QW, QH), interpolation=cv2.INTER_AREA)
    b = np.maximum(sm - 0.68, 0)
    bl = cv2.GaussianBlur(b, (0, 0), 5)*0.55 + cv2.GaussianBlur(b, (0, 0), 22)*0.5
    img += cv2.resize(bl, (W, H), interpolation=cv2.INTER_LINEAR)
    img *= exposure_at(t)
    if ctx.hero.any():
        img += cv2.resize(cv2.GaussianBlur(ctx.hero, (0, 0), 1.5), (W, H), interpolation=cv2.INTER_LINEAR)
    img = np.clip((img - 0.02)*(1/0.98), 0, None)
    img = img*1.08/(1 + 0.12*img)
    img = np.power(np.clip(img, 0, 1), 1.18)
    dx, dy, rot, zoom = shake_at(t)
    if abs(dx) + abs(dy) + abs(rot) + zoom > 0.05:
        Mx = cv2.getRotationMatrix2D((W/2, H/2), math.degrees(rot), 1 + zoom + abs(rot)*2 + (0.02 if (abs(dx)+abs(dy)) > 1 else 0))
        Mx[0, 2] += dx; Mx[1, 2] += dy
        img = cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    img *= VIG
    f = flash_at(t)
    if f > 0: img = img*(1 - f) + f
    rgb = img[..., None]*TINT
    gl = glitch_at(t)
    if gl > 0:
        o = int(14*gl); rgb[..., 0] = np.roll(rgb[..., 0], o, 1); rgb[..., 2] = np.roll(rgb[..., 2], -o, 1)
        rg = np.random.default_rng(int(t*1000))
        for _ in range(7):
            y0 = int(rg.integers(0, H-60)); hh = int(rg.integers(10, 90)); sh = int(rg.integers(-60, 60)*gl)
            rgb[y0:y0+hh] = np.roll(rgb[y0:y0+hh], sh, 1)
    draw_titles(rgb, t)
    rgb += GRAIN[int(t*FPS) % 6][..., None]*(0.6 + 0.4*(f < 0.5))
    return (np.clip(rgb, 0, 1)*255 + 0.5).astype(np.uint8)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); t0 = time.time(); im = frame(t)
            cv2.imwrite(f'still_{t:05.2f}.jpg', im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); print(t, round(time.time()-t0, 2), 's', flush=True)
    elif sys.argv[1] == 'part':
        i, n = int(sys.argv[2]), int(sys.argv[3])
        f0, f1 = NF*i//n, NF*(i+1)//n
        os.makedirs('shots', exist_ok=True); out = f'shots/part{i}.mp4'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), out + '.tmp.mp4'], stdin=subprocess.PIPE)
        t0 = time.time()
        for fi in range(f0, f1):
            p.stdin.write(frame(fi/FPS).tobytes())
            if fi % 60 == 0: print(i, fi, round(time.time()-t0, 1), flush=True)
        p.stdin.close(); rc = p.wait()
        if rc == 0: os.replace(out + '.tmp.mp4', out)
        print('part', i, 'done rc', rc, round(time.time()-t0, 1), flush=True)
