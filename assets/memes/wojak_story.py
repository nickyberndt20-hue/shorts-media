"""Wojak STORY style (owner request 2026-12-12, reference: "Low Budget Stories"-type TikToks the owner sent).

Look: hand-drawn Wojak characters (black outline, flat colours, big Wojak head, simple clothes) placed in our 3D sets,
big head-and-shoulder CLOSE-UPS for dialogue (shot / reverse shot), a white title bar on top ("Life of a 1950s doctor"),
deadpan dialogue with several voices. See PIPELINE.md 2g.

API (all images RGB uint8, 1080x1920):
    ch = dict(face='feels', outfit='labcoat', col=(0.9,0.9,0.9), pants=(0.2,0.2,0.25), hat=None, prop=None, pose='idle', look=1)
    sprite = figure(ch)                       -> RGBA full-body sprite (cached)
    img = place(img, r, ch, feet_xyz, height=1.8)   # full-body figure standing in the 3D set (call after r.render)
    img = closeup(bg_img, ch, t, side='left', talk=0..1, zoom=0)   # big bust over the blurred set
    img = two_shot(bg_img, ch_a, ch_b, t, talk_a, talk_b)          # two busts facing each other
    img = title_bar(img, "Life of a 1950s doctor")                 # white pill on top, whole video
Faces: wojak3d.HEAD_CROP keys + meme variants ('chad_gold', 'feels_sweat' ...). Outfits/hats/props: OUTFITS, HATS, PROPS below.
"""
import os, math, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
import memes, wojak3d

HERE = os.path.dirname(os.path.abspath(__file__))
OUTFITS = ['hoodie', 'shirt', 'suit', 'labcoat', 'apron', 'coat', 'uniform', 'dress', 'rags', 'tank']
HATS = [None, 'cap', 'beanie', 'tophat', 'bowler', 'hardhat', 'helmet', 'nurse', 'chef', 'flatcap', 'crown']
PROPS = [None, 'cigarette', 'phone', 'paper', 'money', 'bottle', 'hammer', 'sign', 'coffee', 'pill']
POSES = ['idle', 'point', 'hold', 'shrug', 'wave', 'arms_up', 'pockets']
SKIN = (0.96, 0.96, 0.95)
OUT = 5.0                       # outline width (sprite px)
SW, SH = 760, 1900              # full-body sprite canvas, realistic proportions (head ~14 % of the height, like the owner's reference drawings)
NECK_Y = 430                    # collar line (the head's neck goes into it)
_CACHE = {}


# ---------- head: clean hi-res line art from the small meme PNGs ----------
NECKLESS = {'stare', 'angry', 'smug'}           # crops end at the chin -> the body draws a neck
STORY_FACES = ['feels', 'smirk', 'stare', 'soy_cry', 'chad', 'angry', 'npc', 'mask', 'zoomer', 'printer', 'withered', 'thinking', 'smug']
SKIN_RGB = (243, 242, 239)


def shade_rgba(rgba, strength=0.22, light=(-0.6, -0.8)):
    """Soft grey 'Low Budget Stories' shading inside a sprite: darker towards the edges away from the light (rgba = BGRA or RGBA uint8)."""
    a = rgba[:, :, 3]; h, w = a.shape
    d = cv2.distanceTransform((a > 128).astype(np.uint8), cv2.DIST_L2, 5)
    rim = np.exp(-d / max(4.0, 0.07 * max(h, w)))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    side = np.clip(0.5 - (light[0] * (xx / w - 0.5) + light[1] * (yy / h - 0.5)) * 1.2, 0, 1)
    k = 1 - strength * rim * (0.35 + 0.65 * side) - 0.06 * side
    out = rgba.copy(); out[:, :, :3] = np.clip(rgba[:, :, :3] * k[:, :, None], 0, 255).astype(np.uint8)
    return out


def hires_head(face, height=420, look=1, gear=None):
    """Upscale a meme face and redraw it clean: thin crisp lines, skin fill + soft grey shading, thin outline."""
    key = ('head', face, height, look, str(gear))
    if key in _CACHE: return _CACHE[key]
    base, vs = memes.split(face)
    if base not in wojak3d.HEAD_CROP: raise SystemExit(f'wojak_story: {base} not usable as a head; use {STORY_FACES}')
    im = cv2.imread(os.path.join(HERE, base + '.png'), cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h, w = im.shape[:2]; x0, y0, x1, y1 = wojak3d.HEAD_CROP[base]
    im = im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]
    f = height / im.shape[0]
    up = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC)
    col = cv2.bilateralFilter(up[:, :, :3], 9, 50, 9)
    hsv = cv2.cvtColor(col, cv2.COLOR_BGR2HSV)
    g = cv2.cvtColor(up[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), max(0.8, f * 0.45))
    ink = 1 / (1 + np.exp((g - 92) / 9))                                     # thinner, crisp lines
    ink = ink * (hsv[:, :, 1] < 80)
    # flat skin where the drawing is near-white, keep real colours (beard, hair, glasses, tears)
    white = ((hsv[:, :, 1] < 40) & (hsv[:, :, 2] > 170)).astype(np.float32)
    white = cv2.GaussianBlur(white, (0, 0), 1.2)[:, :, None]
    fill = col.astype(np.float32) * (1 - white) + np.array(SKIN_RGB[::-1], np.float32) * white
    out = (fill * (1 - ink[:, :, None]) + 25 * ink[:, :, None]).astype(np.uint8)
    a = cv2.GaussianBlur(up[:, :, 3], (0, 0), max(0.6, f * 0.3)); a = np.where(a > 128, 255, 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(a // 255)
    if n > 2: a = np.where(lab == 1 + np.argmax(st[1:, 4]), a, 0).astype(np.uint8)
    ko = max(5, int(height * 0.03)) | 1
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ko, ko)))
    rgba = shade_rgba(np.dstack([out, a]), 0.24)
    k = max(3, int(height * 0.007)) | 1                                    # thin drawn outline
    edge = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    inner = cv2.GaussianBlur(a, (3, 3), 0)[:, :, None].astype(np.float32) / 255
    rgba[:, :, :3] = (rgba[:, :, :3] * inner + 25 * (1 - inner)).astype(np.uint8)
    rgba[:, :, 3] = cv2.GaussianBlur(edge, (3, 3), 0)
    for v in vs:
        if v in memes.LOOKS and v != '_flip': rgba = memes.look(rgba, v)
    if gear is not None: rgba = wojak3d._gear(rgba, gear)
    if look < 0: rgba = cv2.flip(rgba, 1)
    rgba = cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA)
    _CACHE[key] = rgba
    return rgba


# ---------- body drawing (cairo) ----------
LINE = (0.1, 0.1, 0.1)


def _shape(c, fill, path_fn, lw=OUT):
    path_fn(); c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(lw); c.stroke()


def _gshape(c, fill, path_fn, box, lw=OUT):
    """Fill with a soft light-to-shadow gradient (light from top-left), then outline."""
    x0, y0, x1, y1 = box; f = np.array(fill)
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgb(0.0, *np.clip(f * 1.10 + 0.02, 0, 1)); g.add_color_stop_rgb(0.55, *f); g.add_color_stop_rgb(1.0, *(f * 0.72))
    path_fn(); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(lw); c.stroke()


def _fold(c, pts, a=0.35, w=3.0):
    c.set_source_rgba(0.1, 0.1, 0.1, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.stroke()


def _sleeve(c, pts, w0, w1, fill):
    """Tapered sleeve along a polyline (shoulder -> elbow -> wrist), gradient + outline + elbow fold."""
    P = np.array(pts, float); L = []; R = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]); d /= np.linalg.norm(d) + 1e-9
        n = np.array([-d[1], d[0]]); ww = (w0 + (w1 - w0) * i / (len(P) - 1)) / 2
        L.append(p + n * ww); R.append(p - n * ww)
    def path():
        d0 = P[1] - P[0]; d0 /= np.linalg.norm(d0) + 1e-9
        c.new_path(); c.move_to(*R[0]); c.curve_to(*(R[0] - d0 * w0 * 0.45), *(L[0] - d0 * w0 * 0.45), *L[0])
        for q in L[1:]: c.line_to(*q)
        e = P[-1]; d = P[-1] - P[-2]; d /= np.linalg.norm(d) + 1e-9
        c.curve_to(*(L[-1] + d * w1 * 0.3), *(R[-1] + d * w1 * 0.3), *R[-1])
        for q in R[::-1][1:]: c.line_to(*q)
        c.close_path()
    xs = [q[0] for q in L + R]; ys = [q[1] for q in L + R]
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    _gshape(c, fill, path, (min(xs), min(ys), max(xs), max(ys)))
    if len(P) > 2:
        m = P[1]; _fold(c, [m + (-12, -8), m + (0, 4), m + (8, 6), m + (18, -4)], 0.4)


def _hand(c, x, y, ang=math.pi / 2, r=40, side=1):
    """Relaxed hand hanging from the wrist: palm, finger block, thumb on the inner side (towards the body)."""
    c.save(); c.translate(x, y); c.rotate(ang - math.pi / 2)
    if side < 0: c.scale(-1, 1)
    def palm():
        c.new_path(); c.move_to(-r * 0.55, -r * 0.35); c.curve_to(-r * 0.7, r * 0.5, -r * 0.55, r * 1.25, -r * 0.1, r * 1.3)
        c.curve_to(r * 0.35, r * 1.35, r * 0.62, r * 0.9, r * 0.55, r * 0.2); c.curve_to(r * 0.5, -r * 0.3, r * 0.2, -r * 0.45, -r * 0.55, -r * 0.35); c.close_path()
    _gshape(c, SKIN, palm, (-r, -r, r, r * 1.4), 3.5)
    _gshape(c, SKIN, lambda: (c.new_path(), c.save(), c.translate(-r * 0.62, r * 0.3), c.rotate(0.35), c.scale(0.24, 0.55),
                              c.arc(0, 0, r, 0, 2 * math.pi), c.restore()), (-r, 0, 0, r), 3.5)
    c.set_source_rgba(0.1, 0.1, 0.1, 0.5); c.set_line_width(2.2)
    for k in (-0.15, 0.12, 0.38): c.move_to(r * k, r * 0.75); c.line_to(r * (k + 0.02), r * 1.2); c.stroke()
    c.restore()


def _arm_points(pose, side, sh):
    sx = 1 if side > 0 else -1; x0, y0 = sh
    if pose == 'point' and side > 0: return [(x0, y0), (x0 + 170, y0 + 120), (x0 + 380, y0 + 60)]
    if pose == 'hold' and side > 0: return [(x0, y0), (x0 + 25, y0 + 240), (x0 - 110, y0 + 180)]
    if pose == 'shrug': return [(x0, y0), (x0 + sx * 70, y0 + 230), (x0 + sx * 200, y0 + 120)]
    if pose == 'wave' and side > 0: return [(x0, y0), (x0 + 170, y0 + 90), (x0 + 200, y0 - 160)]
    if pose == 'arms_up': return [(x0, y0), (x0 + sx * 110, y0 - 200), (x0 + sx * 130, y0 - 430)]
    if pose == 'pockets': return [(x0, y0), (x0 + sx * 30, y0 + 230), (x0 - sx * 25, y0 + 420)]
    return [(x0, y0), (x0 + sx * 22, y0 + 240), (x0 + sx * 8, y0 + 460)]


def _prop(c, prop, x, y):
    c.save(); c.translate(x, y); c.scale(0.75, 0.75); c.translate(-x, -y); _prop_(c, prop, x, y); c.restore()


def _prop_(c, prop, x, y):
    if prop == 'cigarette':
        c.save(); c.translate(x, y); c.rotate(-0.4)
        _shape(c, (0.98, 0.98, 0.96), lambda: (c.new_path(), c.rectangle(0, -9, 110, 18)), 4)
        _shape(c, (0.85, 0.55, 0.25), lambda: (c.new_path(), c.rectangle(0, -9, 28, 18)), 4)
        _shape(c, (1.0, 0.35, 0.1), lambda: (c.new_path(), c.rectangle(110, -9, 14, 18)), 4)
        c.set_source_rgba(0.8, 0.8, 0.8, 0.7); c.set_line_width(7)
        c.move_to(124, -10); c.curve_to(150, -60, 100, -90, 140, -150); c.stroke(); c.restore()
    elif prop == 'phone':
        _shape(c, (0.12, 0.12, 0.14), lambda: (c.new_path(), c.rectangle(x - 34, y - 80, 68, 130)))
        c.set_source_rgb(0.35, 0.6, 0.95); c.rectangle(x - 26, y - 70, 52, 105); c.fill()
    elif prop == 'paper':
        _shape(c, (0.98, 0.98, 0.95), lambda: (c.new_path(), c.rectangle(x - 70, y - 120, 140, 180)))
        c.set_source_rgb(0.5, 0.5, 0.5); c.set_line_width(4)
        for k in range(5): c.move_to(x - 50, y - 90 + k * 28); c.line_to(x + 50, y - 90 + k * 28); c.stroke()
    elif prop == 'money':
        for k in range(3):
            _shape(c, (0.45, 0.75, 0.4), lambda: (c.new_path(), c.rectangle(x - 80 + k * 12, y - 60 - k * 14, 150, 75)), 4)
        c.set_source_rgb(0.15, 0.4, 0.15); c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(48); c.move_to(x - 8, y - 70); c.show_text('$')
    elif prop == 'bottle':
        _shape(c, (0.45, 0.28, 0.12), lambda: (c.new_path(), c.rectangle(x - 26, y - 110, 52, 140)))
        _shape(c, (0.45, 0.28, 0.12), lambda: (c.new_path(), c.rectangle(x - 10, y - 160, 20, 55)))
        _shape(c, (0.95, 0.9, 0.75), lambda: (c.new_path(), c.rectangle(x - 26, y - 70, 52, 50)), 3)
    elif prop == 'hammer':
        _shape(c, (0.6, 0.42, 0.25), lambda: (c.new_path(), c.rectangle(x - 10, y - 160, 20, 190)))
        _shape(c, (0.45, 0.45, 0.5), lambda: (c.new_path(), c.rectangle(x - 55, y - 190, 110, 45)))
    elif prop == 'sign':
        _shape(c, (0.6, 0.42, 0.25), lambda: (c.new_path(), c.rectangle(x - 8, y - 260, 16, 300)))
        _shape(c, (0.98, 0.97, 0.9), lambda: (c.new_path(), c.rectangle(x - 120, y - 400, 240, 150)))
    elif prop == 'coffee':
        _shape(c, (0.95, 0.95, 0.95), lambda: (c.new_path(), c.rectangle(x - 35, y - 70, 70, 85)))
        c.set_source_rgba(0.8, 0.8, 0.8, 0.7); c.set_line_width(6); c.move_to(x, y - 80); c.curve_to(x + 25, y - 110, x - 20, y - 130, x + 5, y - 160); c.stroke()
    elif prop == 'pill':
        _shape(c, (0.95, 0.95, 0.95), lambda: (c.new_path(), c.rectangle(x - 40, y - 90, 80, 110)))
        _shape(c, (0.9, 0.3, 0.25), lambda: (c.new_path(), c.rectangle(x - 44, y - 110, 88, 28)))


def _body(ch):
    """Realistic-proportion body (no head) in an RGBA canvas SW x SH: neck goes into the collar, long legs, arms to mid-thigh."""
    o = ch.get('outfit', 'shirt'); col = tuple(ch.get('col', (0.35, 0.45, 0.6))); pose = ch.get('pose', 'idle')
    pants = tuple(ch.get('pants', col if o == 'suit' else (0.22, 0.24, 0.3)))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(surf)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = SW / 2; ny = NECK_Y; hip = ny + 530; knee = ny + 970; ank = SH - 110; sole = SH - 22
    hem = {'labcoat': ny + 930, 'coat': ny + 880, 'dress': SH - 260, 'hoodie': ny + 545}.get(o, ny + 530)
    long_coat = o in ('labcoat', 'coat', 'dress')
    sleeve = SKIN if o == 'tank' else col
    dk = lambda k: tuple(np.array(col) * k)
    # ---- legs + shoes ----
    if o != 'dress':
        for sx in (-1, 1):
            def leg(sx=sx):
                c.new_path(); c.move_to(cx + sx * 4, hip - 30); c.line_to(cx + sx * 150, hip - 30)
                c.curve_to(cx + sx * 150, hip + 200, cx + sx * 128, knee - 100, cx + sx * 122, knee)
                c.curve_to(cx + sx * 116, knee + 250, cx + sx * 106, ank - 120, cx + sx * 104, ank)
                c.line_to(cx + sx * 30, ank)
                c.curve_to(cx + sx * 28, ank - 200, cx + sx * 20, knee + 100, cx + sx * 18, knee)
                c.curve_to(cx + sx * 14, knee - 200, cx + sx * 4, hip + 120, cx + sx * 4, hip - 30); c.close_path()
            _gshape(c, pants, leg, (cx - 150, hip, cx + 150, ank))
            _fold(c, [(cx + sx * 70, hip + 120), (cx + sx * 68, knee - 150), (cx + sx * 68, knee + 150), (cx + sx * 66, ank - 40)], 0.22, 2.5)
            _fold(c, [(cx + sx * 40, knee - 10), (cx + sx * 70, knee + 15), (cx + sx * 95, knee - 5), (cx + sx * 115, knee + 10)], 0.3, 2.5)
            def shoe(sx=sx):
                c.new_path(); c.move_to(cx + sx * 26, ank - 6); c.line_to(cx + sx * 108, ank - 6)
                c.curve_to(cx + sx * 150, ank + 10, cx + sx * 200, ank + 40, cx + sx * 196, sole - 14)
                c.curve_to(cx + sx * 190, sole + 4, cx + sx * 40, sole + 4, cx + sx * 24, sole - 8); c.close_path()
            _gshape(c, (0.13, 0.12, 0.12), shoe, (cx - 200, ank, cx + 200, sole), 4)
            c.set_source_rgba(0.85, 0.85, 0.85, 0.8); c.set_line_width(3)
            for k in range(3): c.move_to(cx + sx * (60 + k * 16), ank + 6 + k * 4); c.line_to(cx + sx * (84 + k * 16), ank + 14 + k * 4); c.stroke()
    shL, shR = (cx - 160, ny + 75), (cx + 160, ny + 75)
    arms = {s_: _arm_points(pose, s_, sh) for s_, sh in ((-1, shL), (1, shR))}
    behind = {s_: False for s_ in arms}                 # all arms in front of the torso (reads like the reference drawings)
    for s_ in (-1, 1):
        if behind[s_]: _sleeve(c, arms[s_], 98, 76, sleeve)
    # ---- torso ----
    def torso():
        hw = 175 if long_coat else 152
        c.new_path(); c.move_to(cx - 58, ny - 6)
        c.curve_to(cx - 110, ny + 8, cx - 170, ny + 25, cx - 186, ny + 95)
        c.curve_to(cx - 196, ny + 220, cx - 160, ny + 380, cx - 150, ny + 470)
        c.curve_to(cx - 150, hem - 40, cx - hw, hem - 10, cx - hw, hem)
        c.curve_to(cx - 60, hem + 12, cx + 60, hem + 12, cx + hw, hem)
        c.curve_to(cx + hw, hem - 10, cx + 150, hem - 40, cx + 150, ny + 470)
        c.curve_to(cx + 160, ny + 380, cx + 196, ny + 220, cx + 186, ny + 95)
        c.curve_to(cx + 170, ny + 25, cx + 110, ny + 8, cx + 58, ny - 6); c.close_path()
    _gshape(c, col, torso, (cx - 200, ny, cx + 200, hem))
    _fold(c, [(cx - 120, ny + 150), (cx - 95, ny + 210), (cx - 110, ny + 280), (cx - 90, ny + 340)], 0.28)
    _fold(c, [(cx + 125, ny + 160), (cx + 100, ny + 220), (cx + 112, ny + 290), (cx + 92, ny + 350)], 0.28)
    _fold(c, [(cx - 60, ny + 420), (cx - 20, ny + 440), (cx + 30, ny + 430), (cx + 70, ny + 450)], 0.2)
    c.set_source_rgb(*LINE); c.set_line_width(4)
    if o in ('shirt', 'rags', 'tank', 'dress'):
        c.set_line_width(5); c.move_to(cx - 62, ny - 2); c.curve_to(cx - 40, ny + 34, cx + 40, ny + 34, cx + 62, ny - 2); c.stroke()
    if o in ('shirt', 'uniform'):
        _gshape(c, (0.15, 0.12, 0.1), lambda: (c.new_path(), c.rectangle(cx - 150, ny + 495, 300, 34)), (0, ny + 495, SW, ny + 530), 3)
        _shape(c, (0.75, 0.65, 0.3), lambda: (c.new_path(), c.rectangle(cx - 18, ny + 493, 36, 38)), 3)
    if o == 'hoodie':
        _gshape(c, dk(0.78), lambda: (c.new_path(), c.move_to(cx - 115, ny + 6), c.curve_to(cx - 70, ny + 80, cx + 70, ny + 80, cx + 115, ny + 6),
                                      c.curve_to(cx + 90, ny - 40, cx - 90, ny - 40, cx - 115, ny + 6), c.close_path()), (cx - 115, ny - 40, cx + 115, ny + 80))
        if ch.get('inner'):
            _shape(c, ch['inner'], lambda: (c.new_path(), c.move_to(cx - 62, ny + 2), c.curve_to(cx - 40, ny + 40, cx + 40, ny + 40, cx + 62, ny + 2),
                                            c.curve_to(cx + 40, ny + 20, cx - 40, ny + 20, cx - 62, ny + 2), c.close_path()), 3)
        c.set_source_rgb(0.92, 0.92, 0.9); c.set_line_width(6)
        for sx in (-1, 1): c.move_to(cx + sx * 30, ny + 60); c.curve_to(cx + sx * 32, ny + 110, cx + sx * 26, ny + 150, cx + sx * 32, ny + 200); c.stroke()
        _gshape(c, dk(0.92), lambda: (c.new_path(), c.move_to(cx - 115, ny + 330), c.line_to(cx + 115, ny + 330), c.line_to(cx + 135, ny + 470),
                                      c.line_to(cx - 135, ny + 470), c.close_path()), (cx - 135, ny + 330, cx + 135, ny + 470), 4)
        _gshape(c, dk(0.85), lambda: (c.new_path(), c.rectangle(cx - 150, hem - 40, 300, 40)), (0, hem - 40, SW, hem), 4)
    elif o == 'suit':
        _shape(c, (0.97, 0.97, 0.96), lambda: (c.new_path(), c.move_to(cx - 62, ny - 4), c.line_to(cx, ny + 220), c.line_to(cx + 62, ny - 4), c.close_path()), 4)
        _gshape(c, tuple(ch.get('tie', (0.6, 0.15, 0.12))), lambda: (c.new_path(), c.move_to(cx - 16, ny + 12), c.line_to(cx + 16, ny + 12), c.line_to(cx + 24, ny + 190),
                                                                    c.line_to(cx, ny + 225), c.line_to(cx - 24, ny + 190), c.close_path()), (cx - 24, ny, cx + 24, ny + 225), 4)
        for sx in (-1, 1):
            _gshape(c, dk(0.9), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 62, ny - 6), c.line_to(cx + sx * 6, ny + 300), c.line_to(cx + sx * 50, ny + 150),
                                               c.line_to(cx + sx * 110, ny + 110), c.close_path()), (cx - 110, ny, cx + 110, ny + 300), 4)
            c.set_source_rgb(*LINE); c.set_line_width(3); c.move_to(cx + sx * 60, ny + 400); c.line_to(cx + sx * 135, ny + 400); c.stroke()
        c.move_to(cx + 6, ny + 300); c.line_to(cx + 6, hem); c.stroke()
        for k in range(2): c.arc(cx - 14, ny + 330 + k * 90, 8, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(0.96, 0.96, 0.95); c.rectangle(cx - 140, ny + 190, 50, 14); c.fill()       # pocket square
    elif o in ('labcoat', 'coat'):
        _shape(c, tuple(ch.get('inner', (0.55, 0.65, 0.8) if o == 'labcoat' else (0.9, 0.88, 0.84))),
               lambda: (c.new_path(), c.move_to(cx - 58, ny - 4), c.line_to(cx, ny + 190), c.line_to(cx + 58, ny - 4), c.close_path()), 4)
        for sx in (-1, 1):
            _gshape(c, dk(0.94), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 60, ny - 6), c.line_to(cx + sx * 6, ny + 260), c.line_to(cx + sx * 55, ny + 150),
                                                c.line_to(cx + sx * 115, ny + 110), c.close_path()), (cx - 115, ny, cx + 115, ny + 260), 4)
            c.set_source_rgb(*LINE); c.set_line_width(3); c.rectangle(cx + sx * 95 - 45, ny + 560, 90, 90); c.stroke()
        c.set_line_width(4); c.move_to(cx + 6, ny + 260); c.line_to(cx + 6, hem); c.stroke()
        for k in range(4): c.arc(cx - 18, ny + 300 + k * 140, 8, 0, 2 * math.pi); c.fill()
        if o == 'labcoat':
            c.set_line_width(3); c.rectangle(cx - 140, ny + 200, 70, 55); c.stroke(); c.set_source_rgb(0.2, 0.3, 0.7); c.rectangle(cx - 122, ny + 170, 9, 50); c.fill()
    elif o == 'apron':
        _gshape(c, tuple(ch.get('apron_col', (0.95, 0.95, 0.92))), lambda: (c.new_path(), c.move_to(cx - 95, ny + 170), c.line_to(cx + 95, ny + 170), c.line_to(cx + 130, ny + 800),
                                                                          c.line_to(cx - 130, ny + 800), c.close_path()), (cx - 130, ny + 170, cx + 130, ny + 800))
        c.set_source_rgb(*LINE); c.set_line_width(4)
        for sx in (-1, 1): c.move_to(cx + sx * 80, ny + 170); c.line_to(cx + sx * 55, ny); c.stroke()
    elif o == 'uniform':
        for sx in (-1, 1):
            _shape(c, dk(0.9), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 60, ny - 4), c.line_to(cx + sx * 4, ny + 70), c.line_to(cx + sx * 46, ny + 90), c.close_path()), 4)
            c.set_source_rgb(*LINE); c.set_line_width(3); c.rectangle(cx + sx * 78 - 36, ny + 170, 72, 60); c.stroke()
        _shape(c, (0.95, 0.8, 0.25), lambda: (c.new_path(), c.arc(cx - 78, ny + 140, 13, 0, 2 * math.pi)), 3)
        c.set_source_rgb(*LINE)
        for k in range(4): c.arc(cx, ny + 110 + k * 95, 7, 0, 2 * math.pi); c.fill()
    elif o == 'rags':
        c.set_source_rgb(*LINE); c.set_line_width(4)
        for k in range(5):
            x = cx - 140 + k * 64; c.move_to(x, hem + 8); c.line_to(x + 20, hem - 34); c.line_to(x + 40, hem + 8); c.stroke()
        _shape(c, dk(0.75), lambda: (c.new_path(), c.rectangle(cx + 40, ny + 260, 70, 60)), 3)
        _shape(c, dk(1.1), lambda: (c.new_path(), c.rectangle(cx - 120, ny + 150, 55, 50)), 3)
    elif o == 'tank':
        _shape(c, SKIN, lambda: (c.new_path(), c.move_to(cx - 80, ny - 5), c.curve_to(cx - 40, ny + 110, cx + 40, ny + 110, cx + 80, ny - 5), c.close_path()), 4)
    # ---- hanging arms in front, then hands ----
    for s_ in (-1, 1):
        if not behind[s_]: _sleeve(c, arms[s_], 98, 76, sleeve)
        if o in ('hoodie', 'suit', 'labcoat', 'coat', 'uniform'):            # cuff
            p = np.array(arms[s_][-1]); q = np.array(arms[s_][-2]); d = (p - q) / (np.linalg.norm(p - q) + 1e-9); n = np.array([-d[1], d[0]])
            c.set_source_rgba(0.1, 0.1, 0.1, 0.5); c.set_line_width(3); c.move_to(*(p - d * 34 + n * 37)); c.line_to(*(p - d * 34 - n * 37)); c.stroke()
    for s_ in (-1, 1):
        p = np.array(arms[s_][-1]); q = np.array(arms[s_][-2]); d = p - q
        _hand(c, *(p + d / (np.linalg.norm(d) + 1e-9) * 8), math.atan2(d[1], d[0]), 40, -s_)
    prop = ch.get('prop')
    if prop: _prop(c, prop, *arms[1][-1])
    surf.flush()
    a = np.ndarray((SH, SW, 4), np.uint8, surf.get_data()).copy()
    al = a[:, :, 3:4].astype(np.float32) / 255
    rgb = np.where(al > 0, a[:, :, :3] / np.maximum(al, 1e-3), 0).clip(0, 255).astype(np.uint8)[:, :, ::-1]
    return np.dstack([rgb, a[:, :, 3]])


def _hat(c, hat, cx, top, hw):
    """hat on a head whose top is at y=top and half-width hw."""
    if hat == 'cap':
        _shape(c, (0.2, 0.25, 0.45), lambda: (c.new_path(), c.move_to(cx - hw, top + 70), c.curve_to(cx - hw, top - 40, cx + hw, top - 40, cx + hw, top + 70), c.close_path()))
        _shape(c, (0.2, 0.25, 0.45), lambda: (c.new_path(), c.move_to(cx + hw * 0.3, top + 60), c.line_to(cx + hw * 1.55, top + 80), c.line_to(cx + hw * 0.3, top + 90), c.close_path()))
    elif hat == 'beanie':
        _shape(c, (0.15, 0.15, 0.17), lambda: (c.new_path(), c.move_to(cx - hw * 1.02, top + 110), c.curve_to(cx - hw, top - 70, cx + hw, top - 70, cx + hw * 1.02, top + 110), c.close_path()))
        _shape(c, (0.22, 0.22, 0.25), lambda: (c.new_path(), c.rectangle(cx - hw * 1.05, top + 80, hw * 2.1, 50)))
    elif hat == 'tophat':
        _shape(c, (0.1, 0.1, 0.12), lambda: (c.new_path(), c.rectangle(cx - hw * 0.7, top - 230, hw * 1.4, 260)))
        _shape(c, (0.1, 0.1, 0.12), lambda: (c.new_path(), c.rectangle(cx - hw * 1.15, top + 20, hw * 2.3, 30)))
        c.set_source_rgb(0.55, 0.1, 0.1); c.rectangle(cx - hw * 0.7 + 4, top - 30, hw * 1.4 - 8, 30); c.fill()
    elif hat == 'bowler':
        _shape(c, (0.12, 0.1, 0.08), lambda: (c.new_path(), c.move_to(cx - hw * 0.85, top + 40), c.curve_to(cx - hw * 0.85, top - 120, cx + hw * 0.85, top - 120, cx + hw * 0.85, top + 40), c.close_path()))
        _shape(c, (0.12, 0.1, 0.08), lambda: (c.new_path(), c.save(), c.translate(cx, top + 40), c.scale(hw * 1.2, 22), c.arc(0, 0, 1, 0, 2 * math.pi), c.restore()))
    elif hat in ('hardhat', 'helmet'):
        colh = (0.98, 0.78, 0.1) if hat == 'hardhat' else (0.35, 0.4, 0.3)
        _shape(c, colh, lambda: (c.new_path(), c.move_to(cx - hw * 1.05, top + 80), c.curve_to(cx - hw, top - 90, cx + hw, top - 90, cx + hw * 1.05, top + 80), c.close_path()))
        _shape(c, colh, lambda: (c.new_path(), c.rectangle(cx - hw * 1.25, top + 65, hw * 2.5, 28)))
    elif hat == 'nurse':
        _shape(c, (0.98, 0.98, 0.98), lambda: (c.new_path(), c.move_to(cx - hw * 0.8, top + 30), c.line_to(cx - hw * 0.6, top - 50), c.line_to(cx + hw * 0.6, top - 50), c.line_to(cx + hw * 0.8, top + 30), c.close_path()))
        c.set_source_rgb(0.85, 0.15, 0.15); c.rectangle(cx - 10, top - 40, 20, 56); c.fill(); c.rectangle(cx - 28, top - 22, 56, 20); c.fill()
    elif hat == 'chef':
        _shape(c, (0.98, 0.98, 0.98), lambda: (c.new_path(), c.arc(cx - hw * 0.45, top - 60, hw * 0.5, 0, 2 * math.pi)))
        _shape(c, (0.98, 0.98, 0.98), lambda: (c.new_path(), c.arc(cx + hw * 0.45, top - 60, hw * 0.5, 0, 2 * math.pi)))
        _shape(c, (0.98, 0.98, 0.98), lambda: (c.new_path(), c.rectangle(cx - hw * 0.8, top - 40, hw * 1.6, 90)))
    elif hat == 'flatcap':
        _shape(c, (0.42, 0.36, 0.28), lambda: (c.new_path(), c.move_to(cx - hw, top + 70), c.curve_to(cx - hw, top - 30, cx + hw * 1.3, top - 20, cx + hw * 1.4, top + 75), c.close_path()))
    elif hat == 'straw':                       # wide conical straw hat (Asian farmer / amigasa)
        _gshape(c, (0.85, 0.72, 0.42), lambda: (c.new_path(), c.move_to(cx - hw * 1.9, top + 75), c.line_to(cx, top - 110), c.line_to(cx + hw * 1.9, top + 75),
                                                c.curve_to(cx + hw, top + 95, cx - hw, top + 95, cx - hw * 1.9, top + 75), c.close_path()), (cx - hw * 2, top - 110, cx + hw * 2, top + 95))
        c.set_source_rgba(0.1, 0.1, 0.1, 0.35); c.set_line_width(3)
        for k in (-2, -1, 1, 2): c.move_to(cx, top - 100); c.line_to(cx + k * hw * 0.85, top + 80); c.stroke()
    elif hat == 'crown':
        _shape(c, (0.98, 0.8, 0.2), lambda: (c.new_path(), c.move_to(cx - hw * 0.8, top + 40), c.line_to(cx - hw * 0.8, top - 70), c.line_to(cx - hw * 0.4, top - 10),
                                             c.line_to(cx, top - 90), c.line_to(cx + hw * 0.4, top - 10), c.line_to(cx + hw * 0.8, top - 70), c.line_to(cx + hw * 0.8, top + 40), c.close_path()))


def figure(ch):
    """Full-body RGBA sprite (SW x SH, feet at the bottom). Cached per character look."""
    key = ('fig', tuple(sorted((k, str(v)) for k, v in ch.items())))
    if key in _CACHE: return _CACHE[key]
    if ch.get('body'):                                     # hand-drawn body from the library (preferred look, PIPELINE 2f)
        import wojak_bodies
        spr = wojak_bodies.build(ch)
        ys, xs = np.nonzero(spr[:, :, 3] > 10); spr = spr[:ys.max() + 1]
        _CACHE[key] = spr
        return spr
    body = _body(ch)
    face = ch.get('face', 'feels'); neckless = memes.split(face)[0] in NECKLESS
    head = hires_head(face, 290 if neckless else 345, ch.get('look', 1), ch.get('gear'))
    out = np.zeros_like(body)
    if neckless:                                   # skin neck from under the chin into the collar
        nk = np.zeros_like(body); cv2.ellipse(nk, (SW // 2, NECK_Y - 10), (50, 62), 0, 0, 360, (*SKIN_RGB, 255), -1)
        cv2.ellipse(nk, (SW // 2, NECK_Y - 10), (50, 62), 0, 0, 360, (25, 25, 25, 255), 4)
        out = shade_rgba(nk, 0.3)
    hh, hw_ = head.shape[:2]; x0 = int(SW / 2 - hw_ / 2); y0 = (NECK_Y - 45 if neckless else NECK_Y + 22) - hh
    ys, xs = max(0, y0), max(0, x0)
    hy0, hx0 = ys - y0, xs - x0
    hd = head[hy0:, hx0:][:SH - ys, :SW - xs]
    reg = out[ys:ys + hd.shape[0], xs:xs + hd.shape[1]]; ha = hd[:, :, 3:4].astype(np.float32) / 255
    reg[:, :, :3] = (hd[:, :, :3] * ha + reg[:, :, :3] * (1 - ha)).astype(np.uint8); reg[:, :, 3] = np.maximum(reg[:, :, 3], hd[:, :, 3])
    a = body[:, :, 3:4].astype(np.float32) / 255            # body (collar) over the neck
    out[:, :, :3] = (body[:, :, :3] * a + out[:, :, :3] * (1 - a)).astype(np.uint8)
    out[:, :, 3] = np.maximum(out[:, :, 3], body[:, :, 3])
    hat = ch.get('hat')
    if hat:
        rows = np.nonzero(hd[:, :, 3].max(1) > 100)[0]; top_r = rows[0]
        band = hd[top_r:top_r + int(hd.shape[0] * 0.30), :, 3]       # skull width from the upper head only
        cols = np.nonzero(band.max(0) > 100)[0]
        hwid = (cols[-1] - cols[0]) / 2 * 0.92; cxh = xs + (cols[0] + cols[-1]) / 2
        top = ys + top_r + int(hd.shape[0] * 0.07)                    # hats sit ON the skull, not above it
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(surf); c.translate(cxh, top); k_ = hwid / 220; c.scale(k_, k_); _hat(c, hat, 0, 0, 220); surf.flush()
        hp = np.ndarray((SH, SW, 4), np.uint8, surf.get_data()).copy()
        ha = hp[:, :, 3:4].astype(np.float32) / 255
        hrgb = np.where(ha > 0, hp[:, :, :3] / np.maximum(ha, 1e-3), 0).clip(0, 255)[:, :, ::-1]
        out[:, :, :3] = (hrgb * ha + out[:, :, :3] * (1 - ha)).astype(np.uint8); out[:, :, 3] = np.maximum(out[:, :, 3], hp[:, :, 3])
    # extra top room so hats are never cut
    _CACHE[key] = out
    return out


# ---------- compositing ----------
def _blit(img, spr, x, y, scale, ang=0.0, alpha=1.0):
    """Paste RGBA sprite with its bottom-centre at (x, y)."""
    sh, sw = spr.shape[:2]
    M = cv2.getRotationMatrix2D((sw / 2, sh), ang, scale); M[0, 2] += x - sw / 2; M[1, 2] += y - sh
    H, W = img.shape[:2]; R = int(max(sw, sh) * scale) + 4
    x0, y0, x1, y1 = int(max(0, x - R)), int(max(0, y - R * 1.1)), int(min(W, x + R)), int(min(H, y + R * 0.3))
    if x1 <= x0 or y1 <= y0: return img
    M[0, 2] -= x0; M[1, 2] -= y0
    lay = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = lay[:, :, 3:4].astype(np.float32) / 255 * alpha
    img[y0:y1, x0:x1] = (lay[:, :, :3] * a + img[y0:y1, x0:x1] * (1 - a)).astype(np.uint8)
    return img


def place(img, r, ch, feet, height=1.8, bob=0.0, up=(0, 1, 0)):
    """Full-body figure standing in the 3D set (feet = world xyz). Call after r.render(). bob: 0..1 talking bounce. up: body axis (lean)."""
    up = np.asarray(up, float); up = up / (np.linalg.norm(up) + 1e-9)
    p0 = r.project(np.asarray(feet, float)); p1 = r.project(np.asarray(feet, float) + up * height)
    if p0 is None or p1 is None: return img
    hp = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if hp < 10: return img
    spr = figure(ch)
    # soft ground shadow
    sh = np.zeros_like(img[:, :, 0]); cv2.ellipse(sh, (int(p0[0]), int(p0[1])), (int(hp * 0.2), int(hp * 0.035) + 1), 0, 0, 360, 255, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), hp * 0.02 + 1)[:, :, None].astype(np.float32) / 255 * 0.35
    img = (img * (1 - sh)).astype(np.uint8)
    s = hp / (spr.shape[0] * 0.98) * (1 + 0.015 * bob)
    ang = -math.degrees(math.atan2(p1[0] - p0[0], -(p1[1] - p0[1])))
    return _blit(img, spr, p0[0], p0[1] + hp * 0.01, s, ang)


def blur_bg(img, k=0.0028):
    """Depth-of-field look behind close-ups (blur at quarter size = cheap)."""
    H, W = img.shape[:2]; sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), max(1, W * k))
    return cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)


def closeup(bg, ch, t, side='center', talk=0.0, zoom=0.0, blur=True):
    """Big head-and-shoulders shot (the signature look). side: 'left' | 'center' | 'right'. talk: 0..1 while speaking.
    zoom: 0..1 slow push-in. The figure is cut at the chest, filling ~75 % of the frame height."""
    img = blur_bg(bg) if blur else bg.copy(); H, W = img.shape[:2]
    spr = figure(ch)
    s = (H * 0.9) / (SH * 0.42) * (1 + 0.10 * zoom)
    x = {'left': W * 0.33, 'center': W * 0.5, 'right': W * 0.67}[side]
    bob = 6 * talk * abs(math.sin(t * 9.0)) + 3 * math.sin(t * 1.7)
    ang = 1.2 * talk * math.sin(t * 5.3)
    return _blit(img, spr, x, H + SH * s * 0.62 - bob, s, ang)


def two_shot(bg, a, b, t, talk_a=0.0, talk_b=0.0, blur=True):
    """Two busts facing each other (left looks right, right looks left)."""
    img = blur_bg(bg) if blur else bg.copy(); H, W = img.shape[:2]
    a = dict(a, look=1); b = dict(b, look=-1)
    s = (H * 0.7) / (SH * 0.42)
    for ch, x, tk in ((a, W * 0.24, talk_a), (b, W * 0.76, talk_b)):
        bob = 5 * tk * abs(math.sin(t * 9.0))
        img = _blit(img, figure(ch), x, H + SH * s * 0.6 - bob, s)
    return img


def grade(img, t=0.0, warm=0.06, grain=7.0, bloom=0.22):
    """Film look over the whole frame: soft bloom on bright parts, warm tone, gentle S-curve, vignette, moving grain."""
    H, W = img.shape[:2]
    sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = cv2.GaussianBlur(np.clip(sm.astype(np.int16) - 170, 0, 255).astype(np.uint8), (0, 0), 12)
    img = cv2.add(img, cv2.resize((br * (bloom * 2)).clip(0, 255).astype(np.uint8), (W, H)))
    lut = np.clip(255 * (0.5 + 0.5 * np.tanh((np.arange(256) / 255 - 0.5) * 2.2) / np.tanh(1.1)), 0, 255)
    rgb = [np.clip(lut * (1 + warm), 0, 255), lut, np.clip(lut * (1 - warm), 0, 255)]
    img = cv2.merge([cv2.LUT(img[:, :, i], rgb[i].astype(np.uint8)) for i in range(3)])
    global _VIG
    if '_VIG' not in globals() or _VIG.shape[:2] != (H, W):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _VIG = (1 - 0.38 * (((xx / W - 0.5) * 1.6) ** 2 + ((yy / H - 0.5) * 1.1) ** 2)).clip(0, 1)[:, :, None]
    img = (img * _VIG).astype(np.uint8)
    rng = np.random.default_rng(int(t * 30) + 1)
    n = rng.normal(0, grain, (H // 2, W // 2, 1)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)[:, :, None]
    return np.clip(img + n, 0, 255).astype(np.uint8)


_FONT = None
def title_bar(img, text):
    """White rounded pill with black bold text at the top (like 'Life of a warehouse employee')."""
    global _FONT
    if _FONT is None:
        for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',):
            if os.path.exists(f): _FONT = ImageFont.truetype(f, 50)
    pil = Image.fromarray(img); d = ImageDraw.Draw(pil)
    tw = d.textlength(text, font=_FONT); W = img.shape[1]
    x0, y0, x1, y1 = (W - tw) / 2 - 34, 150, (W + tw) / 2 + 34, 240
    d.rounded_rectangle((x0 + 5, y0 + 7, x1 + 5, y1 + 7), 22, fill=(0, 0, 0))
    d.rounded_rectangle((x0, y0, x1, y1), 22, fill=(255, 255, 255), outline=(20, 20, 20), width=4)
    d.text((W / 2, (y0 + y1) / 2 + 2), text, font=_FONT, fill=(15, 15, 15), anchor='mm')
    return np.asarray(pil).copy()
