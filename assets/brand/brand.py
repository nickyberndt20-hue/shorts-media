"""FactMotion brand: "THEY LIED TO YOU" (owner choice 2026-12-14, PIPELINE.md 2i).

Every Short opens with sentence 0 = "They lied to you about <topic>." and closes with the last sentence
= "Now you know. They hoped you wouldn't."

Visuals (drawn by overlay.py on every frame):
  OPEN   0.0 s -> a black CLASSIFIED censor bar with a red stamp sits in the pill area; on the topic word it is
         ripped in two (halves fly apart) and reveals the topic in a red pill. Topic pill stays until sentence 1.
  CLOSE  on "Now you know." a red "NOW YOU KNOW." stamp slams on; on "wouldn't" the censor bar slides back over it,
         so the replay starts with the bar again (loop).
Sounds (added by audio.py): low hit + static at 0.0, paper/tape rip on the reveal, stamp thud on the close,
bar swoosh at the end.
Use from a video folder: overlay.py sets BRAND_TOPIC and calls brand.draw(img, t); audio.py calls brand.sfx(add, SR).
"""
import math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
F_STAMP = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 92)
F_TOPIC = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 104)
F_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 30)
RED = (214, 28, 36); DARK = (12, 12, 14)
BAR_Y = 520          # centre of the bar / topic pill (same area as BIG pills, above the captions and the verdict card)
BAR_W, BAR_H = 900, 190


def _clean(w): return re.sub(r"[^a-z0-9']", '', w.lower())


def times(sc):
    """Reveal + close times from timing.json words. Falls back gracefully if a sentence doesn't follow the brand."""
    s0 = [w for w in sc.WORDS if w['s'] == 0]
    rev = None
    for i, w in enumerate(s0):
        if _clean(w['w']) == 'about' and i + 1 < len(s0): rev = s0[i + 1]['t0']; break
    if rev is None: rev = s0[-1]['t0'] if s0 else 0.6
    last = len(sc.SENTS) - 1
    sl = [w for w in sc.WORDS if w['s'] == last]
    close0 = sl[0]['t0'] if sl else sc.DUR - 2.0
    close1 = next((w['t0'] for w in sl if _clean(w['w']).startswith('wouldn')), sl[-1]['t0'] if sl else sc.DUR - 0.6)
    top_end = sc.st(1) if len(sc.SENTS) > 1 else rev + 1.5
    return dict(rev=rev, top_end=top_end, close0=close0, close1=close1, end=sc.DUR)


def _bar(w=BAR_W, h=BAR_H, text='CLASSIFIED'):
    lay = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((20, 20, 20 + w, 20 + h), fill=(*DARK, 255))
    for y in range(28, 20 + h, 9):                       # faint scanlines so it reads as "redacted", not a plain box
        d.line((24, y, 16 + w, y), fill=(30, 30, 34, 255), width=2)
    st = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    bb = ds.textbbox((0, 0), text, font=F_STAMP); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x0, y0 = (w - tw) // 2, (h - th) // 2 - bb[1]
    ds.rectangle((x0 - 26, y0 + bb[1] - 18, x0 + tw + 26, y0 + bb[3] + 18), outline=(*RED, 255), width=8)
    ds.text((x0, y0), text, font=F_STAMP, fill=(*RED, 255))
    st = st.rotate(-4, resample=Image.BICUBIC)
    lay.alpha_composite(st, (20, 20))
    return lay


def _pill(text, font=F_TOPIC, fill=RED, pad=(42, 22)):
    bb = font.getbbox(text); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w, h = tw + 2 * pad[0], th + 2 * pad[1]
    lay = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((26, 30, 26 + w, 30 + h), 18, fill=(0, 0, 0, 120))        # shadow
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 18, fill=(*fill, 255), outline=(255, 255, 255, 255), width=5)
    d.text((20 + pad[0] - bb[0], 20 + pad[1] - bb[1]), text, font=font, fill=(255, 255, 255, 255))
    return lay


_CACHE = {}
def _get(key, fn):
    if key not in _CACHE: _CACHE[key] = fn()
    return _CACHE[key]


def _put(img, lay, cx, cy, s=1.0, ang=0.0, a=1.0):
    if s != 1.0: lay = lay.resize((max(1, int(lay.width * s)), max(1, int(lay.height * s))), Image.LANCZOS)
    if ang: lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1.0:
        lay = lay.copy(); al = lay.split()[3].point(lambda v: int(v * a)); lay.putalpha(al)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def draw(img, t, sc, topic):
    """Draw the brand opener/closer on an RGBA PIL image at time t. topic = text revealed under the bar (max ~14 chars)."""
    T = times(sc)
    bar = _get('bar', _bar)
    cx, cy = W // 2, BAR_Y
    # ---- OPEN: bar until the topic word, then rip ----
    if t < T['rev']:
        k = min(1.0, t / 0.08)                                   # already on screen at frame 0, tiny slam
        _put(img, bar, cx, cy, s=1.06 - 0.06 * k)
    elif t < T['rev'] + 0.35:
        u = (t - T['rev']) / 0.35; e = 1 - (1 - u) ** 3
        half = bar.width // 2
        L_ = bar.crop((0, 0, half, bar.height)); R_ = bar.crop((half, 0, bar.width, bar.height))
        _put(img, L_, cx - half / 2 - 520 * e, cy + 140 * e * e, ang=18 * e, a=1 - u * 0.6)
        _put(img, R_, cx + half / 2 + 520 * e, cy - 90 * e * e, ang=-22 * e, a=1 - u * 0.6)
    if topic and T['rev'] <= t < T['top_end'] + 0.05:
        age = t - T['rev']
        s = 0.55 + 0.45 * min(1, age / 0.1) + 0.12 * math.sin(min(1, age / 0.25) * math.pi)
        pill = _get(('topic', topic), lambda: _pill(topic.upper()))
        if pill.width > W - 60: s *= (W - 60) / pill.width
        _put(img, pill, cx, cy, s=s, a=min(1, (T['top_end'] + 0.05 - t) / 0.12))
    # ---- CLOSE: NOW YOU KNOW stamp, then the bar slides back over it ----
    if T['close0'] <= t:
        age = t - T['close0']
        stamp = _get('now', lambda: _pill('NOW YOU KNOW.', fill=RED))
        s = 1.35 - 0.35 * min(1, age / 0.09)
        _put(img, stamp, cx, cy, s=s, ang=-3)
    if T['close1'] <= t:
        u = min(1, (t - T['close1']) / 0.22); e = 1 - (1 - u) ** 3
        _put(img, bar, cx - (1 - e) * (W + 100), cy)


# ---------------- sound ----------------
def sfx(add, SR, sc):
    """add(at_seconds, signal, gain) from audio.py."""
    T = times(sc); rng = np.random.default_rng(11)
    _add = add
    def add(at, sig, pk): _add(at, sig / (np.abs(sig).max() + 1e-9) * pk, 1.0)   # normalise each sound to peak pk
    def env(n, k): return np.exp(-np.arange(n) / SR * k)
    # 0.0 s sound logo: sub hit + short static burst (~0.3 s)
    n = int(0.45 * SR); u = np.arange(n) / SR
    hit = np.sin(2 * np.pi * (42 * u + 90 * (1 - np.exp(-u * 25)) / 25)) * env(n, 7)
    stat = rng.standard_normal(n) * env(n, 14) * (np.sign(np.sin(2 * np.pi * 37 * u)) * 0.5 + 0.5)
    add(0.0, 0.9 * hit + 0.25 * stat, 0.85)
    # rip on reveal: band of noise with a falling "tear" texture
    n = int(0.32 * SR); u = np.arange(n) / SR
    rip = rng.standard_normal(n) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * (180 - 300 * u) * u))) * np.sin(np.pi * u / 0.32) ** 0.5
    add(T['rev'] - 0.03, rip, 0.5)
    # stamp thud on "Now you know."
    n = int(0.3 * SR); u = np.arange(n) / SR
    thud = np.sin(2 * np.pi * 70 * u) * env(n, 16) + 0.3 * rng.standard_normal(n) * env(n, 60)
    add(T['close0'], thud, 0.8)
    # bar slides back on "wouldn't"
    n = int(0.25 * SR); u = np.arange(n) / SR
    sw = rng.standard_normal(n) * np.sin(np.pi * u / 0.25) ** 2
    add(T['close1'], sw, 0.3)
