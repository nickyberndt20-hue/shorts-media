"""Hand-drawn full-body Wojak characters (owner-supplied drawings, 2026-12-12) — the look the owner wants.
bodies/casual.png : beanie + hoodie + jeans + sneakers (cigarette)      bodies/suit.png : fedora + suit + tie + briefcase
Variants: recolour top / bottom, mirror. The original faces stay (face swapping did not match the drawing style).
Use through wojak_story.figure(dict(body='casual'|'suit', top=(r,g,b), bottom=(r,g,b), look=±1))."""
import os, numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
# measured on the drawings (pixel coords of the source PNGs)
BODIES = {
    'casual': dict(file='bodies/casual.png', face_w=80, chin=(212, 118), hat_y=72, hat_dark=95,
                   top=(80, 372), bottom=(352, 712), top_ref='dark', bottom_ref='dark',
                   hands=[(122, 372, 192, 446), (266, 366, 318, 438), (150, 40, 262, 146)]),   # + face
    'suit':   dict(file='bodies/suit.png', face_w=96, chin=(203, 162), hat_y=98, hat_dark=175,
                   top=(165, 446), bottom=(446, 700), top_ref='grey', bottom_ref='grey',
                   hands=[(98, 412, 156, 505), (262, 408, 304, 466), (140, 90, 272, 182)]),   # + face
}
_C = {}


def _load(name):
    if name not in _C: _C[name] = cv2.imread(os.path.join(HERE, BODIES[name]['file']), cv2.IMREAD_UNCHANGED)
    return _C[name]


def _recolor(im, mask, rgb):
    """Shade-preserving recolour of the masked cloth (lines stay dark)."""
    if mask.sum() < 10: return im
    lum = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
    ref = np.percentile(lum[mask], 70)
    k = np.clip(lum / max(ref, 1.0), 0, 1.6)
    tgt = np.array(rgb[::-1], np.float32) * (255 if max(rgb) <= 1 else 1)
    new = np.clip(tgt[None, None, :] * (0.25 + 0.75 * k[:, :, None]), 0, 255)
    line = (k < 0.45)[:, :, None]                                   # outlines / deep folds stay dark
    new = np.where(line, im[:, :, :3] * 0.9, new)
    m = cv2.GaussianBlur(mask.astype(np.float32), (3, 3), 0)[:, :, None]
    out = im.copy(); out[:, :, :3] = (new * m + im[:, :, :3] * (1 - m)).astype(np.uint8)
    return out


def _cloth_mask(im, name, part):
    b = BODIES[name]; y0, y1 = b[part]; h, w = im.shape[:2]
    bgr = im[:, :, :3]; lum = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    yy = np.arange(h)[:, None] * np.ones((1, w))
    m = (im[:, :, 3] > 200) & (yy >= y0) & (yy < y1) & (hsv[:, :, 1] < 70)     # no orange collar / brown case / tie
    if b[part + '_ref'] == 'dark': m &= lum < 120                             # black hoodie / dark jeans (skin/hands are bright)
    else: m &= (lum > 70) & (lum < 215)                                        # grey suit (shirt is white, shoes black)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(bool)
    for x0, y0, x1, y1 in b.get('hands', []):            # never tint the hands: fill the bright hand shape and cut it out
        sub = (lum[y0:y1, x0:x1] > 185).astype(np.uint8)
        cs, _ = cv2.findContours(sub, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cs = [c for c in cs if cv2.contourArea(c) > 40]
        hm = np.zeros_like(sub); cv2.drawContours(hm, cs, -1, 1, -1); hm = cv2.dilate(hm, np.ones((5, 5), np.uint8))
        m[y0:y1, x0:x1] &= ~hm.astype(bool)
    return m


def _face_mask(im, b):
    """The skin area of the original face (inside its own outline), from the hat brim down to the chin."""
    lum = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2HSV)
    H, W = lum.shape; cx, cy = b['chin']; fw = b['face_w']
    box = np.zeros((H, W), bool); box[b['hat_y'] - 30:cy + 6, int(cx - fw):int(cx + fw)] = True
    skin = box & (lum > 175) & (hsv[:, :, 1] < 40) & (im[:, :, 3] > 200)
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(skin)
    if n > 1: skin = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    cs, _ = cv2.findContours(skin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(skin); cv2.drawContours(m, cs, -1, 1, -1)               # fill the eyes/mouth holes
    return cv2.erode(m, np.ones((3, 3), np.uint8)).astype(bool)


def _swap_face(im, b, face_sprite):
    """Replace only the facial features: inside the original face outline we paint skin and the new face's lines."""
    fm = _face_mask(im, b)
    ys, xs = np.nonzero(fm)
    if len(ys) < 50: return im
    fs = cv2.cvtColor(face_sprite, cv2.COLOR_RGBA2BGRA)
    a = fs[:, :, 3] > 100; rows = np.nonzero(a.max(1))[0]; cols = np.nonzero(a.max(0))[0]
    fs = fs[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    # fit the new head's face part (top ~74 %) onto the original face box, a bit larger so its own outline falls outside
    tw = (xs.max() - xs.min()) * 1.22; th_face = (ys.max() - ys.min()) * 1.25
    s = min(tw / fs.shape[1], th_face / (fs.shape[0] * 0.74))
    fs = cv2.resize(fs, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    fh, fw = fs.shape[:2]
    x0 = int((xs.min() + xs.max()) / 2 - fw / 2); y0 = int(ys.max() + 4 - fh * 0.74)
    layer = np.zeros_like(im); H, W = im.shape[:2]
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + fw), min(H, y0 + fh)
    layer[ya:yb, xa:xb] = fs[ya - y0:yb - y0, xa - x0:xb - x0]
    skin = np.array([239, 240, 242], np.float32)
    lf = layer[:, :, 3:4].astype(np.float32) / 255
    new = layer[:, :, :3] * lf + skin * (1 - lf)
    m = cv2.GaussianBlur(fm.astype(np.float32), (3, 3), 0)[:, :, None]
    out = im.copy(); out[:, :, :3] = (new * m + im[:, :, :3] * (1 - m)).astype(np.uint8)
    return out


def build(ch, face_sprite=None):
    """Return an RGBA (straight alpha, RGB order) full-body sprite for ch['body']."""
    name = ch['body']; b = BODIES[name]
    im = _load(name).copy()
    if ch.get('top'): im = _recolor(im, _cloth_mask(im, name, 'top'), ch['top'])
    if ch.get('bottom'): im = _recolor(im, _cloth_mask(im, name, 'bottom'), ch['bottom'])
    if ch.get('look', 1) < 0: im = cv2.flip(im, 1)
    return cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)
