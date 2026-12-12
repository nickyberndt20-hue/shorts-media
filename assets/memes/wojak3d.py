"""Wojak heads on the 3D figures (owner request 2026-12-12: "alle Charaktere in den Videos sollen im Wojak-Style sein").

The 3D world, camera and bodies stay; every person gets a drawn Wojak head (billboard) instead of a 3D head sphere.
The head always faces the camera, tilts with the body lean, and can change expression over time.

Use in scene.py:
    import sys; sys.path.insert(0, '/home/claude/shorts-media/assets/memes'); import wojak3d as wj
    def person(r, p, col, lean=0.0, face='feels', look=1, ...):
        ... 3D body (torso, arms, legs) as before, but NO head sphere ...
        wj.head(neck_world_pos, 0.19, face, up=up_vec, look=look)    # neck = top of the torso; 0.19 = old head-sphere radius
        (gear='ninja' / 'hood' / (r,g,b) hair colour for costumes; hats stay 3D but go ABOVE the head: neck + up*radius*2.6)
Use in render.py frame():
    wj.reset()                                   # before sc.scene_items(...)
    img = r.render(...)
    img = wj.draw(img, r)                        # after r.render, before ov.compose
Expression over time:  face = wj.face_at(t, 'feels', [(wt(3, 0), 'soy_cry', 1.5), (wt(6, 2), 'chad', 2.0)])
Faces + who they fit: CAST below. Any meme variant works too ('chad_gold', 'scheme_red', 'feels_sweat', 'npc_gray'...).
"""
import os, numpy as np, cv2
import memes

HERE = os.path.dirname(os.path.abspath(__file__))

# faces that work as a single head: crop (x0, y0, x1, y1) as fractions of the tight bbox -> head + a bit of neck
HEAD_CROP = {
    'feels': (0.05, 0, 0.95, 0.80), 'soy_cry': (0.08, 0, 0.97, 0.86), 'chad': (0.08, 0, 1, 0.80), 'smug': (0, 0, 1, 1),
    'angry': (0, 0, 1, 1), 'thinking': (0, 0, 1, 0.74), 'cool': (0.18, 0, 1, 0.80), 'insane': (0, 0, 1, 1),
    'npc': (0.18, 0, 1, 0.86), 'cope': (0, 0, 1, 0.76), 'smirk': (0.08, 0, 1, 0.86), 'stare': (0, 0, 1, 1),
    'scheme': (0.24, 0, 1, 0.86), 'mask': (0.08, 0, 1, 0.86), 'withered': (0.08, 0, 1, 0.82), 'boomer': (0, 0, 1, 0.86),
    'zoomer': (0.18, 0, 1, 0.78), 'printer': (0, 0, 1, 0.82), 'brainlet': (0.14, 0, 0.86, 0.72),
}
CAST = """Who gets which face (pick per character, keep it for the whole video; change only the expression):
  ordinary person / worker / patient / soldier / sailor -> feels (default), thinking, smirk, cope
  hero / clever inventor / the one who was right       -> chad (or smirk)
  villain / company boss / con man / greedy merchant    -> scheme, smug, cool, mask (cover-up), printer (money)
  angry official / authority / strict boss              -> angry
  the crowd that follows the trend / believes the myth  -> npc, brainlet
  old man / "back then" people                          -> boomer, withered (very old / after years)
  young person / "today" people                         -> zoomer
  someone in shock / despair                            -> soy_cry, stare, insane
Expressions for reactions (wj.face_at): soy_cry (outrage/despair), stare (wtf), insane (madness), cope ("it's fine"),
  smug/smirk (got away with it), chad (triumph), angry (caught), feels (sad calm), <face>_sweat (nervous)."""

_HEADS, _FIGS, _CACHE = [], [], {}


def reset():
    _HEADS.clear(); _FIGS.clear()


def figure(feet, top, ch):
    """Full drawn Wojak character (body + clothes + head, see wojak_story.figure) standing in the 3D scene.
    feet / top: world xyz of the soles and the top of the head (e.g. wp(Pm, (0,0,0)), wp(Pm, (0,1.85,0))) - height and lean follow them.
    ch: dict(face, outfit, col, pants, hat, prop, pose, look, gear) - change it over time for expressions/poses."""
    feet = np.asarray(feet, float); top = np.asarray(top, float)
    _FIGS.append((feet, top, dict(ch)))


def head(neck, radius, face='feels', lean=0.0, look=1, scale=1.35, up=None, gear=None):
    """neck: world xyz where the head sits (top of torso). radius: size of the old head sphere.
    up: world 'up' vector of the body (e.g. wp(Pm, (0,1,0)) - wp(Pm, (0,0,0))) - or lean: body lean (rad, z-axis) if no up.
    look: +1 face looks to screen-right, -1 to screen-left. scale: >1 for bigger cartoon heads.
    gear: None | 'ninja' (dark hood with eye slit) | 'hood' (dark hood, face free) | (r, g, b) hair/cap colour band on top."""
    if up is None: up = (-np.sin(lean), np.cos(lean), 0.0)
    up = np.asarray(up, float); up = up / (np.linalg.norm(up) + 1e-9)
    _HEADS.append((np.asarray(neck, float), float(radius), face, up, look, scale, gear))


def face_at(t, base, events):
    """events: [(t0, face, duration), ...] -> the face to show at time t (expression change, e.g. synced with the memes)."""
    for t0, f, d in events:
        if t0 <= t < t0 + d: return f
    return base


def _gear(im, gear):
    """Accessories painted on the head sprite (BGRA). Eye line of these faces sits at ~38-55 % of the height."""
    h, w = im.shape[:2]; a = im[:, :, 3] > 20
    yy = np.arange(h)[:, None] / h * np.ones((1, w))
    if gear in ('ninja', 'hood'):
        cover = a & ((yy < 0.36) | (yy > 0.56)) if gear == 'ninja' else a & (yy < 0.30)
        g = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2GRAY)
        im[cover, :3] = np.clip(18 + g[cover, None] * 0.10, 0, 255).astype(np.uint8)   # black cloth, faint lines stay
    elif gear is not None:
        col = np.array(gear[::-1], np.float32) * (255 if max(gear) <= 1 else 1)
        cover = a & (yy < 0.22)
        im[cover, :3] = (im[cover, :3].astype(np.float32) * 0.35 + col * 0.65).astype(np.uint8)
    return im


def _sprite(face, look, gear=None):
    key = (face, look, str(gear))
    if key in _CACHE: return _CACHE[key]
    base, vs = memes.split(face)
    if base not in HEAD_CROP: raise SystemExit(f'wojak3d: {base} is not usable as a head; use one of {list(HEAD_CROP)}')
    im = cv2.imread(os.path.join(HERE, base + '.png'), cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h, w = im.shape[:2]; x0, y0, x1, y1 = HEAD_CROP[base]
    im = im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)].copy()
    h, w = im.shape[:2]; f = 360 / h; im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    # neck fades out at the bottom so it blends into the 3D torso
    h = im.shape[0]; fade = np.clip((np.arange(h) - h*0.88) / (h*0.12), 0, 1)[:, None]
    im[:, :, 3] = (im[:, :, 3] * (1 - fade)).astype(np.uint8)
    for v in vs:
        if v in memes.LOOKS: im = memes.look(im, v)
    if gear is not None: im = _gear(im, gear)
    if look < 0: im = cv2.flip(im, 1)                  # source faces look roughly to the right
    # thin dark outline so the head reads well on any background
    a = im[:, :, 3]; edge = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    out = np.zeros_like(im); out[:, :, 3] = edge; out[:, :, :3] = 25
    af = a[:, :, None].astype(np.float32) / 255
    out[:, :, :3] = (im[:, :, :3] * af + out[:, :, :3] * (1 - af)).astype(np.uint8); out[:, :, 3] = np.maximum(edge, a)
    out = cv2.cvtColor(out, cv2.COLOR_BGRA2RGBA)           # renderer frames are RGB
    _CACHE[key] = out
    return out


def draw(img, r):
    """Composite all registered heads onto the rendered RGB frame (far heads first)."""
    if not _HEADS and not _FIGS: return img
    img = np.ascontiguousarray(img).copy(); H, W = img.shape[:2]
    if _FIGS:
        import wojak_story as ws
        figs = []
        for feet, top, ch in _FIGS:
            v = top - feet; hgt = float(np.linalg.norm(v))
            if hgt < 1e-3: continue
            figs.append(((r.VP @ np.array([*feet, 1.0]))[3], feet, v / hgt, hgt, ch))
        for depth, feet, up, hgt, ch in sorted(figs, key=lambda x: -x[0]):
            if depth <= 0.05: continue
            img = ws.place(img, r, ch, feet, hgt, up=up)
    items = []
    for neck, rad, face, up, look, scale, gear in _HEADS:
        p0 = r.project(neck); p1 = r.project(neck + up * rad * 2.6 * scale)
        if p0 is None or p1 is None: continue
        v = np.array(p1) - np.array(p0); hp = float(np.hypot(*v))
        if hp < 8 or hp > H * 3: continue
        depth = (r.VP @ np.array([*neck, 1.0]))[3]
        items.append((depth, p0, v, hp, face, look, gear))
    for depth, p0, v, hp, face, look, gear in sorted(items, key=lambda x: -x[0]):
        sp = _sprite(face, look, gear); sh, sw = sp.shape[:2]
        s = hp / sh; ang = np.degrees(np.arctan2(v[0], -v[1]))     # tilt with the body
        M = cv2.getRotationMatrix2D((sw/2, sh*0.97), -ang, s)        # pivot = bottom of the neck
        M[0, 2] += p0[0] - sw/2; M[1, 2] += p0[1] - sh*0.97
        # only warp the region that can be touched
        R = int(max(sw, sh) * s) + 4; x0, y0 = int(max(0, p0[0]-R)), int(max(0, p0[1]-R)); x1, y1 = int(min(W, p0[0]+R)), int(min(H, p0[1]+R))
        if x1 <= x0 or y1 <= y0: continue
        M[0, 2] -= x0; M[1, 2] -= y0
        layer = cv2.warpAffine(sp, M, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a = layer[:, :, 3:4].astype(np.float32) / 255
        roi = img[y0:y1, x0:x1]
        img[y0:y1, x0:x1] = (layer[:, :, :3] * a + roi * (1 - a)).astype(np.uint8)
    return img
