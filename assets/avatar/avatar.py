"""Owner's avatar in the bottom-left corner, moving with the voice (owner request 2026-12-10).
face.png = the owner's own photo (logo removed from the cap). Used in Shorts only, not in the long Iceberg doc.

    python3 /home/claude/shorts-media/assets/avatar/avatar.py voice.wav 31.2   -> avatar.mov (alpha)
finalize.py calls make() automatically and overlays it at POS.
"""
import os, sys, subprocess, wave
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
CW, CH = 330, 440          # canvas of the overlay (card + room for bounce/ring)
CARD_W = 228               # card width on screen (px of the 1080 wide video)
POS = (34, 1330)           # top-left of the canvas in the 1080x1920 frame (below captions, above the app's title text)
YELLOW = (63, 210, 255)    # BGR, same yellow as the captions


def envelope(wav, n):
    with wave.open(wav) as f:
        sr, ch = f.getframerate(), f.getnchannels()
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    hop = sr / FPS
    e = np.array([np.sqrt(np.mean(x[int(i*hop):int((i+1)*hop)]**2) + 1e-9) if int(i*hop) < len(x) else 0 for i in range(n)])
    e = e / (np.percentile(e[e > 0], 95) if (e > 0).any() else 1)
    e = np.clip(e, 0, 1)
    out = np.zeros(n); v = 0                      # fast attack, slower release
    for i, s in enumerate(e):
        v = v + (s - v) * (0.6 if s > v else 0.18); out[i] = v
    return out


def card():
    face = cv2.imread(os.path.join(HERE, 'face.png'), cv2.IMREAD_UNCHANGED)
    s = CARD_W / face.shape[1]
    face = cv2.resize(face, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    h, w = face.shape[:2]; b = 6                   # white border
    out = np.zeros((h + 2*b, w + 2*b, 4), np.uint8)
    border = cv2.resize(face[:, :, 3], (w + 2*b, h + 2*b), interpolation=cv2.INTER_LINEAR)
    out[:, :, :3] = 255; out[:, :, 3] = border
    a = face[:, :, 3:4].astype(np.float32) / 255
    reg = out[b:b+h, b:b+w]
    reg[:, :, :3] = (face[:, :, :3] * a + reg[:, :, :3] * (1 - a)).astype(np.uint8)
    return out


def make(wav='voice.wav', dur=None, out='avatar.mov'):
    if dur is None:
        with wave.open(wav) as f: dur = f.getnframes() / f.getframerate()
    n = int(round(dur * FPS)) + 2
    env = envelope(wav, n)
    c = card(); ch, cw = c.shape[:2]
    alpha = c[:, :, 3]
    shadow = cv2.GaussianBlur(alpha, (0, 0), 9)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'qtrle', out], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; e = env[i]
        pop = min(1, t / 0.25); pop = 1 - (1 - pop)**3            # quick pop-in at the start
        sc = (0.9 + 0.1*pop) * (1 + 0.07*e)                        # grows a bit when talking
        ang = 2.5*np.sin(t*2.1) + 3*e*np.sin(t*17)                 # small head-wobble while talking
        dy = -14*e + 3*np.sin(t*2.7)                               # bounce up on loud words
        M = cv2.getRotationMatrix2D((cw/2, ch/2), ang, sc)
        M[0, 2] += CW/2 - cw/2; M[1, 2] += CH/2 - ch/2 + dy
        frame = np.zeros((CH, CW, 4), np.uint8)
        sh = cv2.warpAffine(shadow, M + np.array([[0, 0, 6], [0, 0, 10]]), (CW, CH))
        frame[:, :, 3] = (sh * 0.5).astype(np.uint8)
        # yellow "speaking" ring, glows with the voice
        ring = cv2.warpAffine(cv2.dilate(alpha, np.ones((15, 15), np.uint8)), M, (CW, CH))
        ring = cv2.GaussianBlur(ring, (0, 0), 4)
        ra = (ring.astype(np.float32) * min(1, e*1.4)).astype(np.uint8)
        m = ra > frame[:, :, 3]
        frame[m, :3] = YELLOW; frame[:, :, 3] = np.maximum(frame[:, :, 3], ra)
        cc = cv2.warpAffine(c, M, (CW, CH), flags=cv2.INTER_LINEAR)
        a = cc[:, :, 3:4].astype(np.float32) / 255
        frame[:, :, :3] = (cc[:, :, :3] * a + frame[:, :, :3] * (1 - a)).astype(np.uint8)
        frame[:, :, 3] = np.maximum(frame[:, :, 3], cc[:, :, 3])
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit('avatar render failed')
    return out


if __name__ == '__main__':
    make(sys.argv[1] if len(sys.argv) > 1 else 'voice.wav', float(sys.argv[2]) if len(sys.argv) > 2 else None)
