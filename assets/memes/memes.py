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

  Added 2026-12-12 (owner request "find more Wojaks online"; classic anonymous Wojak variants found via Know Your Meme, cut out by hand):
  mask       – smiling mask over a crying face: companies/officials covering up, "everything is fine" PR, hiding the truth
  withered   – "years later…", waiting decades, the long wait/decline, time passing
  boomer     – "back in my day", the old-school ways, grandpa-era habits (sunglasses boomer)
  zoomer     – "meanwhile today…", modern people, the comparison to now
  feelbro    – "I know that feel bro" hug: sympathy for ordinary people, shared struggle (never on real victims/deaths)
  printer    – money printing, inflation, rich people / company profits ("haha money printer go brrr")

Usage in finalize.py:  MEMES = [(wt(3, 0), 'feels'), (wt(7, 0), 'soy_shock'), (wt(8, 0), 'chad')]
  each entry: (start_time, name) or (start_time, name, duration, pos)
  pos: 'left' (default, bottom-left), 'right' (bottom-right), 'top' (top-left), 'topright', 'center' (big punch, max 2).

Meme flood (owner request 2026-12-12, "ganz viele Wojaks"): 10-14 memes per video, see PIPELINE.md 2e.
Variants of every face (so a face can come back a 2nd time without looking repeated):
  <face>_flip   – mirrored (good on the 'right' side so it looks into the frame)
  <face>_fried  – deep-fried meme look (oversaturated, crunchy) for the most absurd beats
  e.g. 'soy_shock_fried', 'chad_flip'. A base face may appear max 2x per video, the 2nd time as a variant.
"""
import os, sys, subprocess
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
W, H = 1080, 1920
BOX = 330                                  # max size of a face on screen
CW = CH = 560                              # overlay canvas (room for pop/shake)
POS = {'left': (-10, 1230), 'right': (530, 1230), 'top': (-10, 170), 'topright': (530, 170), 'center': (190, 560)}   # top-left of canvas in the 1080x1920 frame
SCALE = {'left': 1.0, 'right': 1.0, 'top': 1.0, 'topright': 1.0, 'center': 1.75}   # 'center' = big punch in the middle
CANVAS = {'left': 560, 'right': 560, 'top': 560, 'topright': 560, 'center': 700}
VARIANTS = ('_flip', '_fried')
NAMES = ['soy_shock', 'soy_cry', 'chad', 'brainlet', 'bigbrain', 'feels', 'doomer', 'bloomer', 'smug', 'angry', 'lion',
         'dog', 'chains', 'thinking', 'cool', 'insane', 'npc', 'cope', 'smirk', 'stare', 'scheme',
         'mask', 'withered', 'boomer', 'zoomer', 'feelbro', 'printer']


def split(name):
    for v in VARIANTS:
        if name.endswith(v): return name[:-len(v)], v
    return name, ''


def fry(im):
    """Deep-fried meme look: crushed contrast, oversaturated warm colours, sharpened, crunchy."""
    bgr = im[:, :, :3]
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = cv2.LUT(hsv[:, :, 1], np.clip(np.arange(256) * 2.2 + 40, 0, 255).astype(np.uint8))
    bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    bgr = cv2.convertScaleAbs(bgr, alpha=1.5, beta=-45)
    bgr = cv2.addWeighted(bgr, 1.0, np.full_like(bgr, (0, 60, 255)), 0.22, 0)          # orange-red cast
    bgr = cv2.filter2D(bgr, -1, np.array([[0, -1, 0], [-1, 5.0, -1], [0, -1, 0]], np.float32))
    ok, enc = cv2.imencode('.jpg', bgr, [cv2.IMWRITE_JPEG_QUALITY, 25]); bgr = cv2.imdecode(enc, cv2.IMREAD_COLOR)
    return np.dstack([bgr, im[:, :, 3]])


def sticker(name, k=1.0):
    base, var = split(name)
    im = cv2.imread(os.path.join(HERE, base + '.png'), cv2.IMREAD_UNCHANGED)
    if var == '_flip': im = cv2.flip(im, 1)
    if var == '_fried': im = fry(im)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]   # tight crop
    h, w = im.shape[:2]; s = min(BOX * 0.9 * k / np.sqrt(w * h), 420 * k / max(w, h)); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    b = 10; im = cv2.copyMakeBorder(im, b, b, b, b, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = im[:, :, 3]
    edge = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (3, 3), 0)
    out = np.zeros_like(im); out[:, :, :3] = 255; out[:, :, 3] = edge           # white sticker border
    af = a[:, :, None].astype(np.float32) / 255
    out[:, :, :3] = (im[:, :, :3] * af + 255 * (1 - af)).astype(np.uint8)
    return out


def check(events):
    """Hard rules for the meme flood; exits on errors, prints warnings for soft rules."""
    errs, warn, uses, last = [], [], {}, {}
    ev = sorted(events, key=lambda e: e[0])
    for e in ev:
        base, _ = split(e[1]); pos = e[3] if len(e) > 3 else 'left'; d = e[2] if len(e) > 2 else (0.8 if pos == 'center' else 1.3)
        if base not in NAMES: errs.append(f'unknown meme {e[1]}; use one of {NAMES} (+ _flip / _fried)')
        if pos not in POS: errs.append(f'unknown pos {pos}; use one of {list(POS)}')
        uses.setdefault(base, []).append(e[1])
        if pos in last and e[0] < last[pos]: errs.append(f'{e[1]} at {e[0]:.2f}s overlaps the previous meme at pos {pos}')
        last[pos] = e[0] + d
    if sum(1 for e in ev if len(e) > 3 and e[3] == 'center') > 2: errs.append('max 2 center punches per video')
    for b, u in uses.items():
        if len(u) > 2: errs.append(f'{b} used {len(u)}x (max 2)')
        if len(u) == 2 and len(set(u)) == 1: errs.append(f'{b} twice: the 2nd time use a _flip or _fried variant')
    gaps = [b[0] - a[0] for a, b in zip(ev, ev[1:])]
    if gaps and min(gaps) < 1.0: warn.append(f'two memes only {min(gaps):.2f}s apart (min 1.0 s)')
    if not 10 <= len(ev) <= 14: warn.append(f'{len(ev)} memes (target 10-14)')
    if ev and ev[0][0] > 1.5: warn.append(f'first meme at {ev[0][0]:.2f}s (should be inside the first 1.5 s)')
    for w in warn: print('MEME WARNING:', w)
    if errs: sys.exit('MEME ERRORS:\n  ' + '\n  '.join(errs))


def make(events, dur, out='memes.mov'):
    check(events)
    ev = []
    for e in events:
        t0, name = e[0], e[1]; d = e[2] if len(e) > 2 else 1.3; pos = e[3] if len(e) > 3 else 'left'
        if pos == 'center' and len(e) < 3: d = 0.8
        ev.append((t0, t0 + d, sticker(name, SCALE[pos]), pos))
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
                if k < 0.12: sc = 0.2 + 0.95 * (1 - (1 - k / 0.12) ** 3)          # pop up to 115 %
                elif k < 0.2: sc = 1.15 - 0.15 * (k - 0.12) / 0.08                # settle to 100 %
                else: sc = 1.0 + 0.02 * np.sin(k * 9)
                if left < 0.12: sc *= max(0.05, left / 0.12)
                ang = (14 * np.exp(-k * 6) * np.sin(k * 40)) + 3 * np.sin(k * 3)   # snap-wobble, then slight sway
                sh = 10 * np.exp(-k * 8) * np.sin(k * 55)                          # little impact shake
                h, w = st.shape[:2]
                M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc)
                M[0, 2] += CW / 2 - w / 2 + sh; M[1, 2] += CH / 2 - h / 2
                frame = np.zeros((CH, CW, 4), np.uint8)
                shadow = cv2.warpAffine(cv2.GaussianBlur(st[:, :, 3], (0, 0), 8), M + np.array([[0, 0, 7], [0, 0, 11]]), (CW, CH))
                frame[:, :, 3] = (shadow * 0.45).astype(np.uint8)
                c = cv2.warpAffine(st, M, (CW, CH))
                a = c[:, :, 3:4].astype(np.float32) / 255
                frame[:, :, :3] = (c[:, :, :3] * a).astype(np.uint8)
                frame[:, :, 3] = np.maximum(frame[:, :, 3], c[:, :, 3])
            p.stdin.write(frame.tobytes())
        p.stdin.close(); p.wait()
        if p.returncode: sys.exit('meme render failed')
        layers[pos] = f'{pos}_{out}'
    return [(path, POS[pos]) for pos, path in layers.items()]
