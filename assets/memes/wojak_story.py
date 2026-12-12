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
OUT = 7.0                       # outline width (sprite px)
SW, SH = 700, 1330              # full-body sprite canvas (big head, short body = Wojak-comic proportions)
NECK_Y = 560                    # where the head sits
_CACHE = {}


# ---------- head: clean hi-res line art from the small meme PNGs ----------
def hires_head(face, height=420, look=1):
    """Upscale a meme face and redraw crisp black lines (sources are only 130-900 px tall)."""
    key = ('head', face, height, look)
    if key in _CACHE: return _CACHE[key]
    base, vs = memes.split(face)
    if base not in wojak3d.HEAD_CROP: raise SystemExit(f'wojak_story: {base} not usable as a head; use {list(wojak3d.HEAD_CROP)}')
    im = cv2.imread(os.path.join(HERE, base + '.png'), cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h, w = im.shape[:2]; x0, y0, x1, y1 = wojak3d.HEAD_CROP[base]
    im = im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]
    f = height / im.shape[0]
    up = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC)
    col = cv2.bilateralFilter(up[:, :, :3], 9, 40, 9)
    g = cv2.cvtColor(up[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), max(0.8, f * 0.35))
    ink = 1 / (1 + np.exp((g - 110) / 10))                   # sigmoid -> crisp lines
    ink = ink * (cv2.cvtColor(col, cv2.COLOR_BGR2HSV)[:, :, 1] < 90)   # coloured areas (beard, hair) keep their colour
    out = (col.astype(np.float32) * (1 - ink[:, :, None]) + 20 * ink[:, :, None]).astype(np.uint8)
    a = cv2.GaussianBlur(up[:, :, 3], (0, 0), max(0.6, f * 0.25)); a = np.where(a > 128, 255, 0).astype(np.uint8)
    a = cv2.GaussianBlur(a, (3, 3), 0)
    # keep the biggest blob only (drops stray hands/props cut by the crop), then a drawn black outline all around
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 128).astype(np.uint8))
    if n > 2: a = np.where(lab == 1 + np.argmax(st[1:, 4]), a, 0).astype(np.uint8)
    k = max(5, int(height * 0.016)) | 1
    edge = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    inner = a[:, :, None].astype(np.float32) / 255
    out = (out * inner + 20 * (1 - inner)).astype(np.uint8)
    a = edge
    rgba = np.dstack([out, a])
    for v in vs:
        if v in memes.LOOKS and v != '_flip': rgba = memes.look(rgba, v)
    if look < 0: rgba = cv2.flip(rgba, 1)
    rgba = cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA)
    _CACHE[key] = rgba
    return rgba


# ---------- body drawing (cairo) ----------
def _shape(c, fill, path_fn, lw=OUT):
    path_fn(); c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(0.08, 0.08, 0.08); c.set_line_width(lw); c.stroke()


def _limb(c, pts, w, fill):
    for col, ww in (((0.08, 0.08, 0.08), w + OUT * 2), (fill, w)):
        c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()


def _hand(c, x, y, r=30):
    _shape(c, SKIN, lambda: (c.new_path(), c.arc(x, y, r, 0, 2 * math.pi)))


def _arm_points(pose, side, sh):
    sx = 1 if side > 0 else -1; x0, y0 = sh
    if pose == 'point' and side > 0: return [(x0, y0), (x0 + 120, y0 + 40), (x0 + 250, y0 - 10)]
    if pose == 'hold' and side > 0: return [(x0, y0), (x0 + 20, y0 + 230), (x0 - 90, y0 + 170)]
    if pose == 'shrug': return [(x0, y0), (x0 + sx * 90, y0 + 170), (x0 + sx * 170, y0 + 60)]
    if pose == 'wave' and side > 0: return [(x0, y0), (x0 + 120, y0 + 30), (x0 + 150, y0 - 190)]
    if pose == 'arms_up': return [(x0, y0), (x0 + sx * 90, y0 - 150), (x0 + sx * 110, y0 - 330)]
    return [(x0, y0), (x0 + sx * 30, y0 + 200), (x0 + sx * 20, y0 + 380)]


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
    """Draw the body (no head) into an RGBA canvas SWxSH. Returns (rgba, hand_right_xy)."""
    o = ch.get('outfit', 'shirt'); col = ch.get('col', (0.35, 0.45, 0.6)); pants = ch.get('pants', (0.22, 0.24, 0.3)); pose = ch.get('pose', 'idle')
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(surf)
    cx = SW / 2; ny = NECK_Y
    shL, shR = (cx - 150, ny + 40), (cx + 150, ny + 40)
    sleeve = col if o not in ('tank', 'apron') else (SKIN if o == 'tank' else col)
    if o == 'apron': sleeve = col
    long_coat = o in ('labcoat', 'coat', 'dress')
    # legs
    if o != 'dress':
        for sx in (-1, 1):
            _shape(c, pants, lambda sx=sx: (c.new_path(), c.move_to(cx + sx * 8, ny + 400), c.line_to(cx + sx * 118, ny + 400),
                                            c.line_to(cx + sx * 108, SH - 70), c.line_to(cx + sx * 14, SH - 70), c.close_path()))
            _shape(c, (0.1, 0.1, 0.1), lambda sx=sx: (c.new_path(), c.save(), c.translate(cx + sx * 70, SH - 55), c.scale(1.3, 0.55),
                                                       c.arc(0, 0, 55, 0, 2 * math.pi), c.restore()))
    # back arms first for some poses
    hands = {}
    for side, sh in ((-1, shL), (1, shR)):
        pts = _arm_points(pose, side, sh); hands[side] = pts[-1]
        _limb(c, pts, 74, sleeve)
    # torso
    hem = ny + (640 if long_coat else 440)
    def torso():
        c.new_path(); c.move_to(cx - 85, ny - 5); c.curve_to(cx - 170, ny + 10, cx - 175, ny + 60, cx - 168, ny + 120)
        c.line_to(cx - (150 if not long_coat else 175), hem); c.line_to(cx + (150 if not long_coat else 175), hem)
        c.line_to(cx + 168, ny + 120); c.curve_to(cx + 175, ny + 60, cx + 170, ny + 10, cx + 85, ny - 5); c.close_path()
    _shape(c, col if o != 'tank' else col, torso)
    c.set_source_rgb(0.08, 0.08, 0.08); c.set_line_width(4)
    if o == 'hoodie':
        _shape(c, tuple(np.array(col) * 0.85), lambda: (c.new_path(), c.move_to(cx - 110, ny), c.curve_to(cx - 60, ny + 60, cx + 60, ny + 60, cx + 110, ny),
                                                          c.curve_to(cx + 60, ny - 30, cx - 60, ny - 30, cx - 110, ny)), 5)
        for sx in (-1, 1): c.move_to(cx + sx * 30, ny + 40); c.line_to(cx + sx * 34, ny + 160); c.stroke()
        c.rectangle(cx - 95, ny + 300, 190, 90); c.stroke()
    elif o == 'suit':
        _shape(c, (0.97, 0.97, 0.97), lambda: (c.new_path(), c.move_to(cx - 70, ny), c.line_to(cx, ny + 200), c.line_to(cx + 70, ny), c.close_path()), 4)
        _shape(c, ch.get('tie', (0.75, 0.12, 0.12)), lambda: (c.new_path(), c.move_to(cx - 16, ny + 15), c.line_to(cx + 16, ny + 15),
                                                              c.line_to(cx + 22, ny + 170), c.line_to(cx, ny + 200), c.line_to(cx - 22, ny + 170), c.close_path()), 4)
        c.move_to(cx - 70, ny); c.line_to(cx - 20, ny + 250); c.stroke(); c.move_to(cx + 70, ny); c.line_to(cx + 20, ny + 250); c.stroke()
    elif o in ('labcoat', 'coat'):
        if o == 'labcoat':
            _shape(c, ch.get('inner', (0.55, 0.65, 0.8)), lambda: (c.new_path(), c.move_to(cx - 60, ny), c.line_to(cx, ny + 170), c.line_to(cx + 60, ny), c.close_path()), 4)
        c.move_to(cx - 60, ny); c.line_to(cx - 5, ny + 220); c.line_to(cx - 5, hem); c.stroke()
        c.move_to(cx + 60, ny); c.line_to(cx + 5, ny + 220); c.stroke()
        for k in range(3): c.arc(cx + 30, ny + 280 + k * 110, 9, 0, 2 * math.pi); c.fill()
        c.rectangle(cx - 140, ny + 420, 80, 70); c.stroke()
    elif o == 'apron':
        _shape(c, ch.get('apron_col', (0.95, 0.95, 0.92)), lambda: (c.new_path(), c.rectangle(cx - 105, ny + 150, 210, 330)), 5)
        c.move_to(cx - 80, ny + 150); c.line_to(cx - 60, ny); c.stroke(); c.move_to(cx + 80, ny + 150); c.line_to(cx + 60, ny); c.stroke()
    elif o == 'uniform':
        for sx in (-1, 1): c.rectangle(cx + sx * 75 - 35, ny + 120, 70, 55); c.stroke()
        _shape(c, (0.95, 0.8, 0.25), lambda: (c.new_path(), c.arc(cx - 75, ny + 95, 14, 0, 2 * math.pi)), 3)
        for k in range(4): c.arc(cx, ny + 60 + k * 90, 8, 0, 2 * math.pi); c.fill()
    elif o == 'rags':
        for k in range(4):
            x = cx - 120 + k * 75; c.move_to(x, hem); c.line_to(x + 20, hem - 40); c.line_to(x + 40, hem); c.stroke()
        c.move_to(cx - 100, ny + 150); c.line_to(cx - 60, ny + 190); c.stroke(); c.move_to(cx + 50, ny + 260); c.line_to(cx + 100, ny + 240); c.stroke()
    elif o == 'tank':
        _shape(c, SKIN, lambda: (c.new_path(), c.move_to(cx - 85, ny - 5), c.curve_to(cx - 40, ny + 90, cx + 40, ny + 90, cx + 85, ny - 5), c.close_path()), 4)
    # front hands + prop
    for side in (-1, 1):
        _hand(c, *hands[side])
    prop = ch.get('prop')
    if prop: _prop(c, prop, *hands[1])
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
    elif hat == 'crown':
        _shape(c, (0.98, 0.8, 0.2), lambda: (c.new_path(), c.move_to(cx - hw * 0.8, top + 40), c.line_to(cx - hw * 0.8, top - 70), c.line_to(cx - hw * 0.4, top - 10),
                                             c.line_to(cx, top - 90), c.line_to(cx + hw * 0.4, top - 10), c.line_to(cx + hw * 0.8, top - 70), c.line_to(cx + hw * 0.8, top + 40), c.close_path()))


def figure(ch):
    """Full-body RGBA sprite (SW x SH, feet at the bottom). Cached per character look."""
    key = ('fig', tuple(sorted((k, str(v)) for k, v in ch.items())))
    if key in _CACHE: return _CACHE[key]
    body = _body(ch)
    head = hires_head(ch.get('face', 'feels'), 560, ch.get('look', 1))
    out = np.zeros_like(body)
    hh, hw_ = head.shape[:2]; x0 = int(SW / 2 - hw_ / 2); y0 = NECK_Y + 95 - hh
    ys, xs = max(0, y0), max(0, x0)
    hy0, hx0 = ys - y0, xs - x0
    hd = head[hy0:, hx0:][:SH - ys, :SW - xs]
    out[ys:ys + hd.shape[0], xs:xs + hd.shape[1]] = hd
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


def place(img, r, ch, feet, height=1.8, bob=0.0):
    """Full-body figure standing in the 3D set (feet = world xyz). Call after r.render(). bob: 0..1 talking bounce."""
    p0 = r.project(np.asarray(feet, float)); p1 = r.project(np.asarray(feet, float) + np.array([0, height, 0]))
    if p0 is None or p1 is None: return img
    hp = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if hp < 10: return img
    spr = figure(ch)
    # soft ground shadow
    sh = np.zeros_like(img[:, :, 0]); cv2.ellipse(sh, (int(p0[0]), int(p0[1])), (int(hp * 0.2), int(hp * 0.035) + 1), 0, 0, 360, 255, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), hp * 0.02 + 1)[:, :, None].astype(np.float32) / 255 * 0.35
    img = (img * (1 - sh)).astype(np.uint8)
    s = hp / (SH * 0.98) * (1 + 0.015 * bob)
    return _blit(img, spr, p0[0], p0[1] + hp * 0.01, s)


def blur_bg(img, k=0.006):
    """Depth-of-field look behind close-ups (blur at quarter size = cheap)."""
    H, W = img.shape[:2]; sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), max(1, W * k))
    return cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)


def closeup(bg, ch, t, side='center', talk=0.0, zoom=0.0, blur=True):
    """Big head-and-shoulders shot (the signature look). side: 'left' | 'center' | 'right'. talk: 0..1 while speaking.
    zoom: 0..1 slow push-in. The figure is cut at the chest, filling ~75 % of the frame height."""
    img = blur_bg(bg) if blur else bg.copy(); H, W = img.shape[:2]
    spr = figure(ch)
    s = (H * 0.74) / (SH * 0.66) * (1 + 0.10 * zoom)
    x = {'left': W * 0.33, 'center': W * 0.5, 'right': W * 0.67}[side]
    bob = 6 * talk * abs(math.sin(t * 9.0)) + 3 * math.sin(t * 1.7)
    ang = 1.2 * talk * math.sin(t * 5.3)
    return _blit(img, spr, x, H + SH * s * 0.30 - bob, s, ang)


def two_shot(bg, a, b, t, talk_a=0.0, talk_b=0.0, blur=True):
    """Two busts facing each other (left looks right, right looks left)."""
    img = blur_bg(bg) if blur else bg.copy(); H, W = img.shape[:2]
    a = dict(a, look=1); b = dict(b, look=-1)
    s = (H * 0.62) / (SH * 0.66)
    for ch, x, tk in ((a, W * 0.24, talk_a), (b, W * 0.76, talk_b)):
        bob = 5 * tk * abs(math.sin(t * 9.0))
        img = _blit(img, figure(ch), x, H + SH * s * 0.30 - bob, s)
    return img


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
