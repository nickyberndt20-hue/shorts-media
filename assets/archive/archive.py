"""Real historical images (owner request 2026-12-14, PIPELINE.md 2k): an archive photo / old ad drops into the frame like a
printed photo — white paper border, slight tilt, slow zoom (Ken Burns), year tag, "thud" sound.

Use in the video's memeplan.py:
    PHOTOS = [(t, dur, 'media/<file>.jpg', '1898 AD', (x, y))]   # (x, y) optional centre, default (540, 690)
Files live in the video folder (media/ is git-ignored); list every file + its source page + licence in sources.md
in the video folder and in the YouTube description ("Images: Wikimedia Commons / Library of Congress, public domain").
overlay.py draws them (draw(img, t, PHOTOS)); audio.py adds the sound (sfx(add, SR, PHOTOS)).
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1920
F_TAG = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 46)
MAXW, MAXH = 800, 820
_CACHE = {}


def _card(path):
    if path in _CACHE: return _CACHE[path]
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    s = min(MAXW / im.width, MAXH / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    # light "old print" grade so photos and the low-poly look belong together
    a = np.asarray(im).astype(np.float32)
    grey = a.mean(2, keepdims=True); a = a * 0.8 + grey * 0.2
    a = a * np.array([1.04, 1.0, 0.92]) + 6
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    b = 22
    card = Image.new('RGBA', (im.width + 2 * b, im.height + 2 * b), (245, 242, 232, 255))
    card.paste(im, (b, b))
    _CACHE[path] = card
    return card


def _tag(text):
    bb = F_TAG.getbbox(text); w, h = bb[2] - bb[0] + 44, bb[3] - bb[1] + 26
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=(20, 20, 24, 235), outline=(255, 255, 255, 255), width=3)
    d.text((22 - bb[0], 13 - bb[1]), text, font=F_TAG, fill=(255, 214, 70, 255))
    return lay


def draw(img, t, photos):
    for i, ph in enumerate(photos):
        t0, dur, path, tag = ph[:4]
        cx, cy = ph[4] if len(ph) > 4 else (540, 690)
        if not (t0 <= t < t0 + dur) or not os.path.exists(path): continue
        age, left = t - t0, t0 + dur - t
        card = _card(path)
        drop = 1 - (1 - min(1, age / 0.18)) ** 3                   # drops in from above
        zoom = 1.0 + 0.06 * min(1, age / dur)                      # slow Ken Burns zoom
        ang = (-4 if i % 2 == 0 else 3.5) + 6 * (1 - drop)
        k = zoom * (1.12 - 0.12 * drop)
        lay = card.resize((int(card.width * k), int(card.height * k)), Image.BILINEAR).rotate(ang, resample=Image.BICUBIC, expand=True)
        a = min(1.0, left / 0.15)
        y = cy - (1 - drop) * 380 + (0 if left >= 0.15 else (1 - left / 0.15) * 120)
        sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sh.putalpha(lay.split()[3].point(lambda v: int(v * 0.45 * a)))
        img.alpha_composite(sh, (int(cx - lay.width / 2 + 12), int(y - lay.height / 2 + 18)))
        if a < 1: lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        img.alpha_composite(lay, (int(cx - lay.width / 2), int(y - lay.height / 2)))
        if tag and age > 0.12:
            tg = _tag(tag)
            if a < 1: tg.putalpha(tg.split()[3].point(lambda v: int(v * a)))
            img.alpha_composite(tg, (int(cx - lay.width / 2 + 20), int(y - lay.height / 2 - tg.height // 2)))   # tag on the top edge, clear of captions


def sfx(add, SR, photos):
    rng = np.random.default_rng(31)
    for ph in photos:
        n = int(0.35 * SR); u = np.arange(n) / SR
        thud = np.sin(2 * np.pi * (80 - 30 * u) * u) * np.exp(-u * 14) + 0.35 * rng.standard_normal(n) * np.exp(-u * 70)   # paper slap
        whoosh = rng.standard_normal(int(0.2 * SR)) * np.sin(np.pi * np.arange(int(0.2 * SR)) / (0.2 * SR)) ** 2 * 0.25
        add(ph[0] - 0.05, whoosh, 1.0); add(ph[0] + 0.17, thud / (np.abs(thud).max() + 1e-9) * 0.8, 1.0)
