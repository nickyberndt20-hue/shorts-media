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
POSES = ['idle', 'point', 'hold', 'shrug', 'wave', 'arms_up']
SKIN = (0.96, 0.96, 0.95)
OUT = 5.0                       # outline width (sprite px)
SW, SH = 700, 1330              # full-body sprite canvas (big head, short body = Wojak-comic proportions)
NECK_Y = 560                    # where the head sits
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


def _hand(c, x, y, ang=math.pi / 2, r=40):
    """Mitten hand with a thumb, pointing along ang."""
    c.save(); c.translate(x, y); c.rotate(ang - math.pi / 2)
    _gshape(c, SKIN, lambda: (c.new_path(), c.save(), c.scale(0.85, 1.1), c.arc(0, 8, r, 0, 2 * math.pi), c.restore()), (-r, -r, r, r * 1.6), 4)
    _gshape(c, SKIN, lambda: (c.new_path(), c.save(), c.translate(-r * 0.75, -2), c.rotate(-0.5), c.scale(0.45, 0.8), c.arc(0, 0, r, 0, 2 * math.pi), c.restore()), (-r, -r, 0, r), 4)
    c.set_source_rgba(0.1, 0.1, 0.1, 0.45); c.set_line_width(2.5)
    for k in (-1, 0, 1): c.move_to(k * r * 0.28, r * 0.9); c.line_to(k * r * 0.3, r * 1.25); c.stroke()
    c.restore()


def _arm_points(pose, side, sh):
    sx = 1 if side > 0 else -1; x0, y0 = sh
    if pose == 'point' and side > 0: return [(x0, y0), (x0 + 120, y0 + 60), (x0 + 250, y0 + 10)]
    if pose == 'hold' and side > 0: return [(x0, y0), (x0 + 25, y0 + 220), (x0 - 80, y0 + 170)]
    if pose == 'shrug': return [(x0, y0), (x0 + sx * 70, y0 + 190), (x0 + sx * 160, y0 + 90)]
    if pose == 'wave' and side > 0: return [(x0, y0), (x0 + 120, y0 + 50), (x0 + 140, y0 - 170)]
    if pose == 'arms_up': return [(x0, y0), (x0 + sx * 90, y0 - 140), (x0 + sx * 100, y0 - 310)]
    return [(x0, y0), (x0 + sx * 26, y0 + 170), (x0 + sx * 18, y0 + 320)]


def _prop(c, prop, x, y):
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
    """Draw the body (no head) into an RGBA canvas SWxSH (RGBA, straight alpha)."""
    o = ch.get('outfit', 'shirt'); col = ch.get('col', (0.35, 0.45, 0.6)); pants = ch.get('pants', (0.22, 0.24, 0.3)); pose = ch.get('pose', 'idle')
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(surf)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    cx = SW / 2; ny = NECK_Y
    long_coat = o in ('labcoat', 'coat', 'dress')
    hem = ny + (640 if long_coat else 450)
    sleeve = SKIN if o == 'tank' else col
    # legs (tapered, crease line) + shoes
    if o != 'dress':
        for sx in (-1, 1):
            top_o, top_i, bot_o, bot_i = cx + sx * 128, cx + sx * 6, cx + sx * 104, cx + sx * 26
            _gshape(c, pants, lambda: (c.new_path(), c.move_to(top_i, ny + 400), c.line_to(top_o, ny + 400), c.curve_to(top_o, SH - 300, bot_o + sx * 6, SH - 200, bot_o, SH - 78),
                                       c.line_to(bot_i, SH - 78), c.curve_to(bot_i, SH - 250, top_i, SH - 380, top_i, ny + 400), c.close_path()),
                    (cx - 130, ny + 400, cx + 130, SH))
            _fold(c, [(cx + sx * 66, ny + 520), (cx + sx * 64, ny + 600), (cx + sx * 64, SH - 220), (cx + sx * 64, SH - 120)], 0.25, 2.5)
            _gshape(c, (0.12, 0.11, 0.1), lambda: (c.new_path(), c.move_to(bot_i - sx * 6, SH - 80), c.curve_to(bot_i, SH - 30, bot_o + sx * 60, SH - 18, bot_o + sx * 52, SH - 52),
                                                   c.curve_to(bot_o + sx * 40, SH - 80, bot_o, SH - 92, bot_i - sx * 6, SH - 80), c.close_path()), (cx - 200, SH - 100, cx + 200, SH - 10), 4)
    else:
        _gshape(c, col, lambda: (c.new_path(), c.move_to(cx - 150, ny + 380), c.line_to(cx - 210, SH - 120), c.line_to(cx + 210, SH - 120), c.line_to(cx + 150, ny + 380), c.close_path()),
                (cx - 210, ny + 380, cx + 210, SH))
    shL, shR = (cx - 150, ny + 105), (cx + 150, ny + 105)
    arms = {s_: _arm_points(pose, s_, sh) for s_, sh in ((-1, shL), (1, shR))}
    up_arm = {s_: arms[s_][-1][1] < ny + 250 for s_ in arms}
    # arms raised / pointing go behind the torso, hanging arms in front
    for s_ in (-1, 1):
        if up_arm[s_] or (pose == 'hold' and s_ > 0): pass
        else: continue
        _sleeve(c, arms[s_], 92, 70, sleeve)
    # torso with sloped shoulders
    def torso():
        c.new_path(); c.move_to(cx - 70, ny - 8)
        c.curve_to(cx - 120, ny + 10, cx - 190, ny + 30, cx - 205, ny + 110)
        c.curve_to(cx - 210, ny + 200, cx - 190, ny + 300, cx - (178 if not long_coat else 200), hem)
        c.curve_to(cx - 60, hem + 14, cx + 60, hem + 14, cx + (178 if not long_coat else 200), hem)
        c.curve_to(cx + 190, ny + 300, cx + 210, ny + 200, cx + 205, ny + 110)
        c.curve_to(cx + 190, ny + 30, cx + 120, ny + 10, cx + 70, ny - 8); c.close_path()
    _gshape(c, col, torso, (cx - 210, ny - 10, cx + 210, hem))
    # neckline / outfit details
    _fold(c, [(cx - 150, ny + 150), (cx - 120, ny + 200), (cx - 130, ny + 260), (cx - 110, ny + 320)], 0.3)
    _fold(c, [(cx + 150, ny + 160), (cx + 125, ny + 210), (cx + 135, ny + 270), (cx + 112, ny + 330)], 0.3)
    c.set_source_rgb(*LINE); c.set_line_width(4)
    if o in ('shirt', 'rags', 'tank', 'dress'):           # round neckline: just the collar seam (the head's own neck shows above it)
        c.set_source_rgb(*LINE); c.set_line_width(5); c.move_to(cx - 78, ny - 2); c.curve_to(cx - 50, ny + 40, cx + 50, ny + 40, cx + 78, ny - 2); c.stroke()
        c.set_line_width(3); c.move_to(cx - 70, ny + 14); c.curve_to(cx - 45, ny + 50, cx + 45, ny + 50, cx + 70, ny + 14); c.stroke()
    if o == 'hoodie':
        _gshape(c, tuple(np.array(col) * 0.8), lambda: (c.new_path(), c.move_to(cx - 125, ny + 5), c.curve_to(cx - 70, ny + 85, cx + 70, ny + 85, cx + 125, ny + 5),
                                                          c.curve_to(cx + 70, ny - 30, cx - 70, ny - 30, cx - 125, ny + 5), c.close_path()), (cx - 125, ny - 30, cx + 125, ny + 85))
        c.set_source_rgb(0.95, 0.95, 0.93); c.set_line_width(7)
        for sx in (-1, 1): c.move_to(cx + sx * 34, ny + 62); c.curve_to(cx + sx * 36, ny + 110, cx + sx * 30, ny + 150, cx + sx * 36, ny + 190); c.stroke()
        _fold(c, [(cx - 110, ny + 330), (cx - 60, ny + 300), (cx + 60, ny + 300), (cx + 110, ny + 330)], 0.6, 4)
    elif o == 'suit':
        _shape(c, (0.97, 0.97, 0.96), lambda: (c.new_path(), c.move_to(cx - 75, ny - 4), c.line_to(cx, ny + 220), c.line_to(cx + 75, ny - 4), c.close_path()), 4)
        _gshape(c, ch.get('tie', (0.75, 0.12, 0.12)), lambda: (c.new_path(), c.move_to(cx - 18, ny + 10), c.line_to(cx + 18, ny + 10), c.line_to(cx + 26, ny + 180),
                                                               c.line_to(cx, ny + 215), c.line_to(cx - 26, ny + 180), c.close_path()), (cx - 26, ny, cx + 26, ny + 215), 4)
        for sx in (-1, 1):
            _gshape(c, tuple(np.array(col) * 0.92), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 75, ny - 4), c.line_to(cx + sx * 20, ny + 260), c.line_to(cx + sx * 55, ny + 120),
                                                                    c.line_to(cx + sx * 110, ny + 90), c.close_path()), (cx - 110, ny, cx + 110, ny + 260), 4)
        for k in range(2): c.arc(cx, ny + 300 + k * 70, 7, 0, 2 * math.pi); c.fill()
    elif o in ('labcoat', 'coat'):
        _shape(c, ch.get('inner', (0.55, 0.65, 0.8)) if o == 'labcoat' else (0.92, 0.9, 0.86), lambda: (c.new_path(), c.move_to(cx - 62, ny - 4), c.line_to(cx, ny + 180), c.line_to(cx + 62, ny - 4), c.close_path()), 4)
        for sx in (-1, 1):
            _gshape(c, tuple(np.array(col) * 0.95), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 64, ny - 6), c.line_to(cx + sx * 8, ny + 240), c.line_to(cx + sx * 60, ny + 150),
                                                                    c.line_to(cx + sx * 120, ny + 100), c.close_path()), (cx - 120, ny, cx + 120, ny + 240), 4)
        c.set_source_rgb(*LINE); c.set_line_width(4); c.move_to(cx + 6, ny + 240); c.line_to(cx + 6, hem); c.stroke()
        for k in range(3): c.arc(cx - 22, ny + 300 + k * 110, 8, 0, 2 * math.pi); c.fill()
        c.rectangle(cx + 50, ny + 400, 90, 75); c.stroke()
        if o == 'labcoat':                       # pen in the breast pocket
            c.rectangle(cx - 150, ny + 170, 80, 60); c.stroke(); c.set_source_rgb(0.2, 0.3, 0.7); c.rectangle(cx - 130, ny + 140, 10, 50); c.fill()
    elif o == 'apron':
        _gshape(c, ch.get('apron_col', (0.95, 0.95, 0.92)), lambda: (c.new_path(), c.move_to(cx - 100, ny + 130), c.line_to(cx + 100, ny + 130), c.line_to(cx + 125, hem + 10),
                                                                    c.line_to(cx - 125, hem + 10), c.close_path()), (cx - 125, ny + 130, cx + 125, hem))
        c.set_source_rgb(*LINE); c.move_to(cx - 80, ny + 130); c.line_to(cx - 62, ny); c.stroke(); c.move_to(cx + 80, ny + 130); c.line_to(cx + 62, ny); c.stroke()
    elif o == 'uniform':
        for sx in (-1, 1):
            _shape(c, tuple(np.array(col) * 0.9), lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 70, ny - 4), c.line_to(cx + sx * 4, ny + 70), c.line_to(cx + sx * 50, ny + 90), c.close_path()), 4)
            c.set_source_rgb(*LINE); c.rectangle(cx + sx * 85 - 38, ny + 150, 76, 60); c.stroke()
        _shape(c, (0.95, 0.8, 0.25), lambda: (c.new_path(), c.arc(cx - 85, ny + 120, 13, 0, 2 * math.pi)), 3)
        c.set_source_rgb(*LINE)
        for k in range(4): c.arc(cx, ny + 100 + k * 85, 7, 0, 2 * math.pi); c.fill()
    elif o == 'rags':
        c.set_source_rgb(*LINE); c.set_line_width(4)
        for k in range(5):
            x = cx - 150 + k * 70; c.move_to(x, hem + 8); c.line_to(x + 22, hem - 30); c.line_to(x + 44, hem + 8); c.stroke()
        _shape(c, tuple(np.array(col) * 0.75), lambda: (c.new_path(), c.rectangle(cx + 40, ny + 230, 70, 60)), 3)
        _shape(c, tuple(np.array(col) * 1.1), lambda: (c.new_path(), c.rectangle(cx - 120, ny + 140, 55, 50)), 3)
    elif o == 'tank':
        _shape(c, SKIN, lambda: (c.new_path(), c.move_to(cx - 90, ny - 5), c.curve_to(cx - 40, ny + 100, cx + 40, ny + 100, cx + 90, ny - 5), c.close_path()), 4)
    # hanging arms in front
    for s_ in (-1, 1):
        if up_arm[s_] or (pose == 'hold' and s_ > 0): continue
        _sleeve(c, arms[s_], 86, 64, sleeve)
    for s_ in (-1, 1):
        p = np.array(arms[s_][-1]); q = np.array(arms[s_][-2]); d = p - q
        _hand(c, *(p + d / (np.linalg.norm(d) + 1e-9) * 18), math.atan2(d[1], d[0]))
    prop = ch.get('prop')
    if prop: _prop(c, prop, *arms[1][-1])
    surf.flush()
    a = np.ndarray((SH, SW, 4), np.uint8, surf.get_data()).copy()           # BGRA premultiplied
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
    body = _body(ch)
    face = ch.get('face', 'feels'); neckless = memes.split(face)[0] in NECKLESS
    head = hires_head(face, 500 if neckless else 560, ch.get('look', 1), ch.get('gear'))
    out = np.zeros_like(body)
    if neckless:                                   # skin neck from under the chin into the collar
        nk = np.zeros_like(body); cv2.ellipse(nk, (SW // 2, NECK_Y - 5), (84, 95), 0, 0, 360, (*SKIN_RGB, 255), -1)
        cv2.ellipse(nk, (SW // 2, NECK_Y - 5), (84, 95), 0, 0, 360, (25, 25, 25, 255), 5)
        out = shade_rgba(nk, 0.3)
    hh, hw_ = head.shape[:2]; x0 = int(SW / 2 - hw_ / 2); y0 = (NECK_Y - 40 if neckless else NECK_Y + 55) - hh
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
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(surf); _hat(c, hat, cxh, top, hwid); surf.flush()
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
    s = hp / (SH * 0.98) * (1 + 0.015 * bob)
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
    s = (H * 0.66) / (SH * 0.66) * (1 + 0.10 * zoom)
    x = {'left': W * 0.33, 'center': W * 0.5, 'right': W * 0.67}[side]
    bob = 6 * talk * abs(math.sin(t * 9.0)) + 3 * math.sin(t * 1.7)
    ang = 1.2 * talk * math.sin(t * 5.3)
    return _blit(img, spr, x, H + SH * s * 0.26 - bob, s, ang)


def two_shot(bg, a, b, t, talk_a=0.0, talk_b=0.0, blur=True):
    """Two busts facing each other (left looks right, right looks left)."""
    img = blur_bg(bg) if blur else bg.copy(); H, W = img.shape[:2]
    a = dict(a, look=1); b = dict(b, look=-1)
    s = (H * 0.62) / (SH * 0.66)
    for ch, x, tk in ((a, W * 0.24, talk_a), (b, W * 0.76, talk_b)):
        bob = 5 * tk * abs(math.sin(t * 9.0))
        img = _blit(img, figure(ch), x, H + SH * s * 0.30 - bob, s)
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
