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

Usage in finalize.py:  MEMES = [(wt(3, 0), 'feels'), (wt(7, 0), 'soy_shock'), (wt(8, 0), 'chad')]
  each entry: (start_time, name) or (start_time, name, duration, pos) with pos 'left' (default, bottom-left) or 'top' (top-left).
"""
import os, sys, subprocess
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
W, H = 1080, 1920
BOX = 330                                  # max size of a face on screen
CW = CH = 560                              # overlay canvas (room for pop/shake)
POS = {'left': (-10, 1230), 'top': (-10, 170), 'center': (190, 560)}   # top-left of canvas in the 1080x1920 frame
SCALE = {'left': 1.0, 'top': 1.0, 'center': 1.75}                  # 'center' = big punch in the middle
CANVAS = {'left': 560, 'top': 560, 'center': 700}
NAMES = ['soy_shock', 'soy_cry', 'chad', 'brainlet', 'bigbrain', 'feels', 'doomer', 'bloomer', 'smug', 'angry', 'lion',
         'dog', 'chains', 'thinking', 'cool', 'insane', 'npc', 'cope', 'smirk', 'stare', 'scheme']


def sticker(name, k=1.0):
    im = cv2.imread(os.path.join(HERE, name + '.png'), cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(im[:, :, 3] > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]   # tight crop
    h, w = im.shape[:2]; s = min(BOX * 0.9 * k / np.sqrt(w * h), 420 * k / max(w, h)); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    b = 10; im = cv2.copyMakeBorder(im, b, b, b, b, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = im[:, :, 3]
    edge = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (3, 3), 0)
    out = np.zeros_like(im); out[:, :, :3] = 255; out[:, :, 3] = edge           # white sticker border
    af = a[:, :, None].astype(np.float32) / 255
    out[:, :, :3] = (im[:, :, :3] * af + 255 * (1 - af)).astype(np.uint8)
    return out


def make(events, dur, out='memes.mov'):
    ev = []
    for e in events:
        t0, name = e[0], e[1]; d = e[2] if len(e) > 2 else 1.3; pos = e[3] if len(e) > 3 else 'left'
        if name not in NAMES: sys.exit(f'unknown meme {name}; use one of {NAMES}')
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
