"""Comedy gags drawn on top of the frame (owner request 2026-12-14, PIPELINE.md 2e): more memes + funny moments.

Fill GAGS in the video's memeplan.py. Each entry is (time, kind, *args):
  (t, 'circle', target[, dur])     red hand-drawn circle + arrow around something silly. target = anchor name from
                                   scene.anchors() (follows it in 3D) or a screen point (x, y). Default 1.4 s.
  (t, 'zoom', (x, y)[, dur])       dramatic snap zoom (x1.55) on a screen point, shaky, ~0.6 s ("dramatic chipmunk").
  (t, 'text', 'BRUH'[, dur, (x, y), angle])   meme caption sticker (Anton, white + black outline, tilted). Emoji alone ('💀', '😭', '🤡')
                                   are drawn in colour. Default 1.0 s at (780, 330).
audio.py adds a sound per gag automatically: circle = "ding" + whoosh, zoom = deep meme boom, text = pop / bass "bruh" thump.
Rules: max 1 gag per 1.2 s, none in sentence 0 or the last sentence (brand bar), never on tragedy beats (2e).
"""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
F_TXT = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 120)
try: F_EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
except OSError: F_EMO = None
RED = (235, 30, 35)


def _dur(g, default):
    return g[3] if len(g) > 3 and isinstance(g[3], (int, float)) else default


def active(gags, kind, t):
    for g in gags:
        if g[1] == kind:
            d = _dur(g, {'circle': 1.4, 'zoom': 0.6, 'text': 1.0}[kind])
            if g[0] <= t < g[0] + d: yield g, t - g[0], d


def zoom(frame, t, gags):
    """frame = uint8 HxWx3; returns zoomed frame if a zoom gag is active."""
    for g, age, d in active(gags, 'zoom', t):
        x, y = g[2]
        u = min(1, age / 0.08)
        z = 1 + 0.55 * u
        sh = 10 * (1 - age / d) * u
        dx, dy = sh * math.sin(age * 91), sh * math.sin(age * 67)
        M = np.float32([[z, 0, (1 - z) * x + dx], [0, z, (1 - z) * y + dy]])
        frame = cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return frame


_STK = {}
def _sticker(text):
    if text in _STK: return _STK[text]
    emoji = F_EMO is not None and all(ord(c) > 0x2000 for c in text.replace(' ', ''))
    if emoji:
        lay = Image.new('RGBA', (160 * len(text), 160), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((10, 10), text, font=F_EMO, embedded_color=True)
        lay = lay.crop(lay.getbbox())
        lay = lay.resize((int(lay.width * 1.5), int(lay.height * 1.5)), Image.LANCZOS)
    else:
        bb = F_TXT.getbbox(text)
        lay = Image.new('RGBA', (bb[2] - bb[0] + 60, bb[3] - bb[1] + 60), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((30 - bb[0], 30 - bb[1]), text, font=F_TXT, fill=(255, 255, 255, 255), stroke_width=9, stroke_fill=(0, 0, 0, 255))
    _STK[text] = lay; return lay


def draw(img, t, gags, project=None, anchors=None):
    """img = RGBA PIL image (after labels). project(p3) -> (x, y) or None, anchors = scene.anchors(t)."""
    d = ImageDraw.Draw(img)
    for g, age, dur in active(gags, 'circle', t):
        tg = g[2]
        if isinstance(tg, str):
            if not (project and anchors and tg in anchors): continue
            p = project(anchors[tg])
            if p is None: continue
            x, y = p
        else: x, y = tg
        u = min(1, age / 0.25)                                   # circle is "drawn" in 0.25 s
        a = int(255 * min(1, (dur - age) / 0.15))
        rx, ry = 120, 95
        pts = []
        for i in range(int(64 * u) + 1):
            ang = -0.6 + i / 64 * (2 * math.pi + 0.5)
            wob = 1 + 0.06 * math.sin(ang * 3 + 1.3)
            pts.append((x + rx * wob * math.cos(ang), y + ry * wob * math.sin(ang)))
        if len(pts) > 1: d.line(pts, fill=(*RED, a), width=12, joint='curve')
        if u >= 1:                                               # arrow comes in from the top right
            v = min(1, (age - 0.25) / 0.12)
            sx, sy = x + 330, y - 330; ex, ey = x + rx * 0.8, y - ry * 0.8
            ex, ey = sx + (ex - sx) * v, sy + (ey - sy) * v
            d.line((sx, sy, ex, ey), fill=(*RED, a), width=14)
            if v >= 1:
                ang = math.atan2(ey - sy, ex - sx)
                for s_ in (-1, 1):
                    d.line((ex, ey, ex - 55 * math.cos(ang + s_ * 0.5), ey - 55 * math.sin(ang + s_ * 0.5)), fill=(*RED, a), width=14)
    for g, age, dur in active(gags, 'text', t):
        txt = g[2]; pos = g[4] if len(g) > 4 else (780, 330); ang = g[5] if len(g) > 5 else -8
        st = _sticker(txt)
        k = 0.4 + 0.6 * min(1, age / 0.07) + 0.15 * math.sin(min(1, age / 0.2) * math.pi)
        lay = st.resize((max(1, int(st.width * k)), max(1, int(st.height * k))), Image.LANCZOS).rotate(ang, resample=Image.BICUBIC, expand=True)
        a = min(1, (dur - age) / 0.12)
        if a < 1: lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        img.alpha_composite(lay, (int(pos[0] - lay.width / 2), int(pos[1] - lay.height / 2)))


def sfx(add, SR, gags, meme_boom):
    rng = np.random.default_rng(21)
    for g in gags:
        t0, kind = g[0], g[1]
        if kind == 'circle':
            n = int(0.6 * SR); u = np.arange(n) / SR
            ding = (np.sin(2 * np.pi * 1320 * u) + 0.5 * np.sin(2 * np.pi * 1980 * u)) * np.exp(-u * 7)
            add(t0 + 0.25, ding * 0.5, 1.0)
        elif kind == 'zoom':
            add(t0, meme_boom(True), 1.0)
        elif kind == 'text':
            n = int(0.35 * SR); u = np.arange(n) / SR
            thump = np.tanh(np.sin(2 * np.pi * (90 - 40 * u) * u) * 3) * np.exp(-u * 9) * 0.8
            pop = rng.standard_normal(n) * np.exp(-u * 90) * 0.4
            add(t0, thump + pop, 1.0)
