"""Reaction memes (owner request 2026-12-10): meme faces pop in for a moment at key beats, as a recognisable channel trademark.

Faces (assets/memes/<name>.png) and what they are for:
  soy_shock  – "Wait… right?", shocking reveal, crazy fact          soy_cry   – outrage / "that's so unfair" / scandal reveal
  chad       – "Nope." / the real truth / the clever fix             brainlet  – the dumb myth / bad old idea / "they really thought…"
  bigbrain   – genius trick of the old builders                     feels     – "Problem solved? Not even close." / sad twist
  doomer     – dark turn ("it got worse"), poison, danger           bloomer   – happy payoff ("and that's why we have X today")
  smug       – sneaky companies / cheaters getting away with it     angry     – authorities / companies caught lying, "they knew"
  lion       – "How bro felt after saying that": right after a bold/confident line (Sigma's fact, the cheeky inventor, the flex)

  dog        – calm "peace" moment: the problem finally solved, ahh relief  chains    – freedom: a ban that finally freed people, escape, rule broken
  thinking   – "hmm…" just before the twist / a question to the viewer        cool      – the smooth trick that just works, effortless genius
  insane     – the craziest fact of the video, people going mad              npc       – everyone blindly following the trend / the myth
  cope       – people pretending it's fine ("it's totally safe!")            smirk     – "they knew…" knowing look, little sneaky detail
  stare      – weird unsettling fact, "wait, what?"                          scheme    – the evil plan / company plotting

Library (owner upload 2026-12-14): ~120 more wojaks in lib/ — names + what each fits in lib/lib.json
(rage_*, soy_*, chad_*, brainlet_*, wj_*, cry_*, big_*, npc_*, grug*, boomer*, zoomer*, craig*, alien, cat, dog2, buff, astronaut).
Story characters: a 5th item = name tag under the face, e.g. (t, 'wj_doctor', 2.4, 'right', '1890 DOCTOR') — the wojak plays a person in the story.

Usage in finalize.py:  MEMES = [(wt(3, 0), 'feels'), (wt(7, 0), 'soy_shock'), (wt(8, 0), 'chad')]
  each entry: (start_time, name) or (start_time, name, duration, pos) with pos 'left' (default, left side above the captions) or 'top' (top-left).
"""
import os, sys, subprocess, json
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
W, H = 1080, 1920
BOX = 430                                  # max size of a face on screen (bigger since 2026-12-14: wojaks more in the foreground)
CW = CH = 640                              # overlay canvas (room for pop/shake)
# TikTok safe zone (owner request 2026-12-19): TikTok covers the bottom (~y > 1440: name, description) and the right edge (~x > 930: buttons).
# 'left'/'right' therefore stand directly ABOVE the captions: bottom edge y = SAFE_BOTTOM, between x = SAFE_L and SAFE_R. Never move them lower.
SAFE_BOTTOM, SAFE_L, SAFE_R = 1185, 50, 910
PAD, PAD_B = 110, 60                       # free canvas around the face for pop/shake (sides, bottom)
POS = {'left': (SAFE_L - PAD, SAFE_BOTTOM + PAD_B - 760), 'top': (-40, 150), 'center': (160, 520),
       'right': (SAFE_R + PAD - 760, SAFE_BOTTOM + PAD_B - 760), 'topright': (480, 150)}   # top-left of canvas in the 1080x1920 frame
SCALE = {'left': 1.0, 'top': 1.0, 'center': 1.45, 'right': 1.0, 'topright': 1.0}                  # 'center' = big punch in the middle
CANVAS = {'left': 760, 'top': 640, 'center': 760, 'right': 760, 'topright': 640}
LIB = json.load(open(os.path.join(HERE, 'lib', 'lib.json'))) if os.path.exists(os.path.join(HERE, 'lib', 'lib.json')) else {}
NAMES = list(LIB) + ['soy_shock', 'soy_cry', 'chad', 'brainlet', 'bigbrain', 'feels', 'doomer', 'bloomer', 'smug', 'angry', 'lion',
         'dog', 'chains', 'thinking', 'cool', 'insane', 'npc', 'cope', 'smirk', 'stare', 'scheme']


def sticker(name, k=1.0, label=None):
    f = os.path.join(HERE, name + '.png')
    if not os.path.exists(f): f = os.path.join(HERE, 'lib', name + '.png')
    im = cv2.imread(f, cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]   # tight crop
    h, w = im.shape[:2]; s = min(BOX * 0.9 * k / np.sqrt(w * h), 520 * k / max(w, h)); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    b = 10; im = cv2.copyMakeBorder(im, b, b, b, b, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = im[:, :, 3]
    edge = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (3, 3), 0)
    out = np.zeros_like(im); out[:, :, :3] = 255; out[:, :, 3] = edge           # white sticker border
    af = a[:, :, None].astype(np.float32) / 255
    out[:, :, :3] = (im[:, :, :3] * af + 255 * (1 - af)).astype(np.uint8)
    if label: out = _tag(out, label)
    return out


def _tag(st, text):
    """Story-character name tag (red pill, white text) under the face."""
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 44)
    bb = F.getbbox(text.upper()); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + 40, th + 26
    W_ = max(st.shape[1], pw + 8); H_ = st.shape[0] + ph - 18
    can = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    can.alpha_composite(Image.fromarray(cv2.cvtColor(st, cv2.COLOR_BGRA2RGBA)), ((W_ - st.shape[1]) // 2, 0))
    d = ImageDraw.Draw(can); x0 = (W_ - pw) // 2; y0 = H_ - ph
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 12, fill=(214, 28, 36, 255), outline=(255, 255, 255, 255), width=4)
    d.text((x0 + 20 - bb[0], y0 + 13 - bb[1]), text.upper(), font=F, fill=(255, 255, 255, 255))
    return cv2.cvtColor(np.asarray(can), cv2.COLOR_RGBA2BGRA)


def make(events, dur, out='memes.mov'):
    ev = []
    for e in events:
        t0, name = e[0], e[1]; d = e[2] if len(e) > 2 else 1.6; pos = e[3] if len(e) > 3 else 'left'
        if name not in NAMES: sys.exit(f'unknown meme {name}; use one of {NAMES}')
        if pos == 'center' and len(e) < 3: d = 0.8
        lab = e[4] if len(e) > 4 else None
        ev.append((t0, t0 + d, sticker(name, SCALE[pos], lab), pos))
    n = int(round(dur * FPS)) + 2
    layers = {}
    for pos in {e[3] for e in ev} or {'left'}:
        CW = CH = CANVAS[pos]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'qtrle', f'{pos}_{out}'], stdin=subprocess.PIPE)
        empty = np.zeros((CH, CW, 4), np.uint8)
        for i in range(n):
            t = i / FPS; frame = empty
            for t0, t1, st, ps in ev:
                if ps != pos or not (t0 <= t < t1): continue
                k = t - t0; left = t1 - t
                big = pos == 'center'
                # punchy pop again (owner 2026-12-14: "they weren't annoying"), keeps the bigger size + slide-out
                if k < 0.12: sc = 0.2 + 0.95 * (1 - (1 - k / 0.12) ** 3)          # pop up to 115 %
                elif k < 0.2: sc = 1.15 - 0.15 * (k - 0.12) / 0.08                # settle to 100 %
                else: sc = 1.0 + 0.02 * np.sin(k * 9)
                fade = min(1.0, k / 0.08, left / 0.18)
                drop = 0.0 if left >= 0.18 else (1 - left / 0.18) ** 2 * (30 if pos in ('left', 'right') else 90)   # slides down on exit (short: captions are right below)
                if pos in ('top', 'topright'): drop = -drop
                ang = 14 * np.exp(-k * 6) * np.sin(k * 40) + 3 * np.sin(k * 3)       # snap-wobble, then slight sway
                sh = 10 * np.exp(-k * 8) * np.sin(k * 55)                          # little impact shake
                h, w = st.shape[:2]
                M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc)
                x0, y0 = CW / 2 - w / 2, CH / 2 - h / 2
                if pos in ('left', 'right'):                                       # anchored to the safe-zone corner, whatever the face size
                    x0 = PAD if pos == 'left' else CW - PAD - w; y0 = CH - PAD_B - h
                M[0, 2] += x0 + sh; M[1, 2] += y0 + drop
                frame = np.zeros((CH, CW, 4), np.uint8)
                shadow = cv2.warpAffine(cv2.GaussianBlur(st[:, :, 3], (0, 0), 8), M + np.array([[0, 0, 7], [0, 0, 11]]), (CW, CH))
                frame[:, :, 3] = (shadow * 0.55).astype(np.uint8)
                c = cv2.warpAffine(st, M, (CW, CH))
                a = c[:, :, 3:4].astype(np.float32) / 255
                frame[:, :, :3] = (c[:, :, :3] * a).astype(np.uint8)
                frame[:, :, 3] = np.maximum(frame[:, :, 3], c[:, :, 3])
                if fade < 1: frame = (frame.astype(np.float32) * fade).astype(np.uint8)
            p.stdin.write(frame.tobytes())
        p.stdin.close(); p.wait()
        if p.returncode: sys.exit('meme render failed')
        layers[pos] = f'{pos}_{out}'
    return [(path, POS[pos]) for pos, path in layers.items()]


# ---- Wojak verdict card (owner request 2026-12-12, PIPELINE.md 2f): the channel's signature ending ----
# Two faces side by side with labels, "OR" in the middle: "CHAD MOVE  or  SOYJAK MOVE?"  -> viewers vote in the comments.
VW, VH = 1040, 700           # card canvas
VPOS = (20, 560)             # top-left in the 1080x1920 frame (centre of the screen, above the captions)
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'


def _label(text, fill, size=66):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(FONT, size)
    bb = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textbbox((0, 0), text, font=f, stroke_width=6)
    w, h = bb[2] - bb[0] + 36, bb[3] - bb[1] + 26
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=18, fill=fill + (245,), outline=(255, 255, 255, 255), width=5)
    d.text((18 - bb[0], 13 - bb[1]), text, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(15, 15, 18, 255))
    a = np.array(im); return cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)


def _paste(frame, st, cx, cy, sc, ang):
    h, w = st.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc); M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    c = cv2.warpAffine(st, M, (VW, VH)); a = c[:, :, 3:4].astype(np.float32) / 255
    frame[:, :, :3] = (c[:, :, :3] * a + frame[:, :, :3] * (1 - a)).astype(np.uint8)
    frame[:, :, 3] = np.maximum(frame[:, :, 3], c[:, :, 3])


def _pop(k, left):
    if k < 0: return 0.0
    if k < 0.12: s = 0.2 + 0.95 * (1 - (1 - k / 0.12) ** 3)
    elif k < 0.2: s = 1.15 - 0.15 * (k - 0.12) / 0.08
    else: s = 1.0 + 0.025 * np.sin(k * 8)
    return s * (max(0.0, left / 0.12) if left < 0.12 else 1.0)


def verdict(t0, d, dur, left='chad', right='soy_shock', labels=('CHAD MOVE', 'SOYJAK MOVE?'), out='verdict.mov'):
    """t0 = start (on the verdict sentence), d = how long it stays (until the video ends is fine). Returns (file, (x, y))."""
    for nm in (left, right):
        if nm not in NAMES: sys.exit(f'unknown meme {nm}; use one of {NAMES}')
    fl, fr = sticker(left, 1.05), sticker(right, 1.05)
    ll, lr = _label(labels[0], (34, 150, 70)), _label(labels[1], (200, 40, 50))
    orr = _label('OR', (240, 180, 0), 76)
    n = int(round(dur * FPS)) + 2; t1 = t0 + d
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'qtrle', out], stdin=subprocess.PIPE)
    empty = np.zeros((VH, VW, 4), np.uint8)
    for i in range(n):
        t = i / FPS
        if not (t0 <= t < t1): p.stdin.write(empty.tobytes()); continue
        k = t - t0; rest = t1 - t; f = empty.copy()
        # dark backing plate so the card reads over any 3D scene
        pl = _pop(k, rest)
        if pl > 0:
            ov = f.copy(); cv2.rectangle(ov, (10, 40), (VW - 10, VH - 20), (20, 18, 16, 170), -1)
            f = (ov * min(1.0, pl)).astype(np.uint8)
        for (st, lb, cx, dt, sway) in ((fl, ll, 240, 0.0, -1), (fr, lr, VW - 240, 0.3, 1)):
            s = _pop(k - dt, rest)
            if s <= 0: continue
            kk = k - dt; ang = 14 * np.exp(-kk * 6) * np.sin(kk * 40) * sway + 3 * np.sin(kk * 3 + sway)
            _paste(f, st, cx, 290, s, ang)
            _paste(f, lb, cx, 590, s, 0)
        s = _pop(k - 0.15, rest)
        if s > 0: _paste(f, orr, VW // 2, 300, s * (1.0 + 0.08 * np.sin((k - 0.15) * 10)), 0)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit('verdict render failed')
    return (out, VPOS)
