"""Demo: Wojak story style — 'Life of a 1950s doctor'. Usage: python3 demo.py tts | still t.. | all"""
import sys, os, json, wave, math, subprocess, numpy as np, cv2
REPO = '/home/claude/shorts-media'
sys.path.insert(0, f'{REPO}/template'); sys.path.insert(0, f'{REPO}/assets/memes'); sys.path.insert(0, f'{REPO}/assets/music')
W, H, FPS, SR = 1080, 1920, 30, 22050
TITLE = 'Life of a 1950s doctor'

DOC = dict(face='feels', outfit='labcoat', col=(0.96, 0.96, 0.96), inner=(0.55, 0.65, 0.8), pants=(0.25, 0.25, 0.3))
SALES = dict(face='scheme', outfit='suit', col=(0.42, 0.3, 0.2), tie=(0.8, 0.15, 0.1), hat='bowler', pants=(0.3, 0.22, 0.15))
# (speaker, voice, text, shot, extra)
LINES = [
 ('N', 'am_adam',  "Nineteen fifty. You're a doctor at a big medical meeting.", 'wide', {}),
 ('S', 'am_puck',  "Free cigarettes, doc! Take a whole carton.",                 'two',  {'S': dict(prop='cigarette', pose='hold')}),
 ('D', 'am_liam',  "Free? Sure, why not.",                                       'cu_D', {'D': dict(face='smirk')}),
 ('S', 'am_puck',  "Great. Quick survey. Which brand do you smoke?",             'cu_S', {}),
 ('D', 'am_liam',  "Uh... the one you just gave me?",                            'cu_D', {'D': dict(face='stare', prop='cigarette', pose='hold')}),
 ('N', 'am_adam',  "Then the ads said: more doctors smoke our brand.",           'cu_S', {'S': dict(face='smug', prop='money', pose='hold')}),
 ('N', 'am_adam',  "That really happened. In nineteen sixty four, the government said smoking causes cancer.", 'two_late', {}),
 ('D', 'am_liam',  "Bro... I am the more doctors.",                              'cu_D', {'D': dict(face='feels_sweat', prop='cigarette', pose='hold')}),
]
PAUSE = [0.0, 0.35, 0.3, 0.3, 0.55, 0.45, 0.35, 0.7]     # deadpan pauses before each line

def tts():
    from kokoro_onnx import Kokoro; from scipy.signal import resample_poly
    k = Kokoro(os.path.expanduser('~/tts/kokoro-v1.0.onnx'), os.path.expanduser('~/tts/voices-v1.0.bin'))
    out = [np.zeros(int(SR * 0.3), np.int16)]; t = 0.3; lines = []; words = []
    for i, (spk, v, text, shot, ex) in enumerate(LINES):
        if PAUSE[i]: out.append(np.zeros(int(SR * PAUSE[i]), np.int16)); t += PAUSE[i]
        a, sr = k.create(text, voice=v, speed=1.05 if spk != 'N' else 1.1, lang='en-us')
        a = resample_poly(a, SR, sr); a = (np.clip(a, -1, 1) * 32767).astype(np.int16)
        idx = np.nonzero(np.abs(a) > 500)[0]; a = a[max(0, idx[0] - 200): idx[-1] + 600]
        d = len(a) / SR; ws = text.split(); L = sum(len(w) + 2 for w in ws); acc = 0
        for w in ws:
            w0 = t + d * acc / L; acc += len(w) + 2; words.append(dict(w=w, t0=w0, t1=t + d * acc / L, s=i))
        lines.append(dict(i=i, t0=t, t1=t + d)); out.append(a); t += d
    out.append(np.zeros(int(SR * 0.8), np.int16)); v = np.concatenate(out)
    w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes()); w.close()
    json.dump(dict(lines=lines, words=words, total=len(v) / SR), open('timing.json', 'w'), indent=1)
    for l in lines: print(round(l['t0'], 2), round(l['t1'], 2), LINES[l['i']][2])

if sys.argv[1] == 'tts': tts(); sys.exit()

TM = json.load(open('timing.json')); LN = TM['lines']; WORDS = TM['words']; DUR = TM['total']
def line_at(t):
    k = 0
    for l in LN:
        if t >= l['t0'] - (PAUSE[l['i']] if l['i'] else 0.3): k = l['i']
    return k

# ---------------- 3D set: convention hall with a cigarette booth ----------------
import gl3d as g
from gl3d import T, S, R, M
r = g.Renderer(W, H)
r.mesh('box', g.box()); r.mesh('cyl', g.cylinder(24)); r.mesh('sph', g.sphere(24, 32))
def it(key, model, col, **kw): d = dict(mesh=r.cache[key], model=model, col=col); d.update(kw); return d
def set_items():
    I = [it('box', M(T(0, -0.05, 0), S(60, 0.1, 60)), (0.55, 0.38, 0.24), spec=0.15)]            # wooden floor
    I.append(it('box', M(T(0, 3, -6), S(30, 6, 0.2)), (0.82, 0.78, 0.68)))                       # back wall
    for x in (-8, -4, 0, 4, 8): I.append(it('box', M(T(x, 3, -5.85), S(0.3, 6, 0.2)), (0.6, 0.5, 0.38)))   # pillars
    I.append(it('box', M(T(0, 4.6, -5.8), S(7, 1.0, 0.1)), (0.7, 0.12, 0.12)))                   # red banner
    I.append(it('box', M(T(0, 4.6, -5.75), S(6.6, 0.12, 0.1)), (0.95, 0.85, 0.4)))
    # booth: table + stacks of cartons (generic, no brand)
    I.append(it('box', M(T(0.8, 0.5, -2.6), S(3.2, 1.0, 1.0)), (0.75, 0.15, 0.12), spec=0.2))
    I.append(it('box', M(T(0.8, 1.02, -2.6), S(3.3, 0.05, 1.1)), (0.95, 0.92, 0.85)))
    for k in range(9):
        x = -0.4 + (k % 3) * 0.55 + (k // 3) * 0.1; y = 1.12 + (k // 3) * 0.2
        I.append(it('box', M(T(x + 0.3, y, -2.6), S(0.5, 0.18, 0.28)), (0.95, 0.95, 0.92) if k % 2 else (0.85, 0.2, 0.15)))
    for x, z in ((-4.5, -1.5), (5.5, -1.0), (-6, 1.5)):                                               # other tables
        I.append(it('box', M(T(x, 0.45, z), S(2.0, 0.9, 0.9)), (0.3, 0.35, 0.5)))
    for x in (-7, -3, 3, 7):                                                                          # ceiling lamps
        I.append(it('sph', M(T(x, 5.4, -3), S(0.35)), (1.0, 0.95, 0.8), mat=4, noshadow=True))
    return I
BG = (0.82, 0.78, 0.7); LDIR = (0.3, -0.8, -0.5)

def cam(shot, u):
    if shot == 'wide': return (np.array([-1.2 + 0.8*u, 1.9, 4.8 - 0.8*u]), np.array([0.5, 1.2, -2.5]), 44)
    if shot in ('two', 'two_late'): return (np.array([0.3, 1.6, 2.6 - 0.3*u]), np.array([0.6, 1.4, -2.6]), 50)
    if shot == 'cu_D': return (np.array([-1.0, 1.6, 2.0]), np.array([1.2, 1.4, -2.6]), 46)
    return (np.array([1.8, 1.6, 2.0]), np.array([-0.8, 1.4, -2.6]), 46)

import wojak_story as ws
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F_CAP = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 72) if os.path.exists('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf') else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 64)
def caption(img, t):
    ws_ = [w for w in WORDS if w['t0'] - 0.05 <= t]
    if not ws_: return img
    cur = ws_[-1]; line = [w for w in WORDS if w['s'] == cur['s']]
    if t > LN[cur['s']]['t1'] + 0.35: return img
    k = line.index(cur); grp = line[(k // 3) * 3:(k // 3) * 3 + 3]
    pil = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pil)
    txt = [w['w'].strip('.,?!:').upper() for w in grp]; sp = 18
    wid = [d.textlength(x, font=F_CAP) for x in txt]; x = W / 2 - (sum(wid) + sp * (len(txt) - 1)) / 2
    for w, x_, tw in zip(grp, txt, wid):
        col = (255, 210, 63) if w is cur else (255, 255, 255)
        d.text((x, H * 0.80), x_, font=F_CAP, fill=col, stroke_width=6, stroke_fill=(15, 15, 18)); x += tw + sp
    return np.asarray(pil.convert('RGB')).copy()

def frame(t):
    i = line_at(t); spk, _, _, shot, ex = LINES[i]
    a = LN[i]['t0'] - (PAUSE[i] if i else 0.3); b = LN[i + 1]['t0'] - PAUSE[i + 1] if i + 1 < len(LN) else DUR
    u = min(1, max(0, (t - a) / (b - a)))
    D = dict(DOC, **ex.get('D', {})); Sa = dict(SALES, **ex.get('S', {}))
    if shot == 'two_late': D = dict(D, face='stare', prop='cigarette', pose='hold')
    talking = LN[i]['t0'] <= t <= LN[i]['t1']
    tD = 1.0 if (talking and spk == 'D') else 0.0; tS = 1.0 if (talking and spk == 'S') else 0.0
    e, tg, fov = cam(shot, u)
    img = r.render(set_items(), e, tg, fov, BG, LDIR, fog=(12, 40), shadow=((0, 0.5, -2), 7))
    if shot == 'wide':
        img = ws.place(img, r, dict(SALES, pose='wave'), (1.6, 0, -1.6), 1.75, bob=tS)
        img = ws.place(img, r, dict(DOC, look=-1), (-2.2 + 2.4 * u, 0, 0.6 - 1.0 * u), 1.75)
    elif shot in ('two', 'two_late'):
        img = ws.two_shot(img, Sa, D, t, talk_a=tS, talk_b=tD)
    elif shot == 'cu_D':
        img = ws.closeup(img, dict(D, look=1), t, 'center', talk=tD, zoom=u)
    else:
        img = ws.closeup(img, dict(Sa, look=-1), t, 'center', talk=tS, zoom=u)
    vig = (1 - 0.35 * (((np.linspace(-1, 1, W)[None, :] ** 2) + (np.linspace(-1, 1, H)[:, None] ** 2)) / 2))
    img = (img * vig[:, :, None]).astype(np.uint8)
    img = ws.title_bar(img, TITLE)
    return caption(img, t)

if sys.argv[1] == 'still':
    for ts in sys.argv[2:]:
        Image.fromarray(frame(float(ts))).save(f'still_{float(ts):05.2f}.jpg', quality=90)
    sys.exit()

# ---------------- full render + memes + audio ----------------
n = int(DUR * FPS)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'video_only.mp4'], stdin=subprocess.PIPE)
for fi in range(n): p.stdin.write(frame(fi / FPS).tobytes())
p.stdin.close(); p.wait()
import memes
def wt(i, word):
    for w in WORDS:
        if w['s'] == i and w['w'].strip('.,?!:').lower().startswith(word): return w['t0']
MEMES = [(wt(0, 'doctor'), 'feels', 1.3, 'right'), (wt(1, 'free'), 'smug_gold'), (wt(3, 'which'), 'scheme_sweat', 1.3, 'right'),
         (wt(4, 'gave'), 'stare'), (wt(5, 'more'), 'soy_shock', 0.8, 'center'), (wt(6, 'cancer'), 'doomer_gray', 1.3, 'right'),
         (wt(7, 'doctors'), 'feels_blue_shake')]
layers = memes.make(MEMES, DUR)
# audio: voices + owner's calm piano + meme booms
import bgm
vw = wave.open('voice.wav'); voice = np.frombuffer(vw.readframes(vw.getnframes()), np.int16).astype('f4') / 32768; vw.close()
N = len(voice); music = bgm.load('piano-closeyoureyes', N / SR, SR)[:N]
music = np.pad(music, (0, max(0, N - len(music))))
env = np.convolve(np.abs(voice), np.ones(2000) / 2000, 'same'); music = music * (1 - 0.5 * np.clip(env * 12, 0, 1))
sfx = np.zeros(N)
for k, m in enumerate(MEMES):
    big = len(m) > 3 and m[3] == 'center'; L = int(0.9 * SR); u_ = np.arange(L) / SR
    boom = np.tanh(3 * np.sin(2 * np.pi * (52 * (1, 1.18, 0.9, 1.33)[k % 4] + 140 * np.exp(-u_ * 30)) * u_) * np.exp(-u_ * (3.2 if big else 5))) * (0.5 if big else 0.32)
    a_ = int(m[0] * SR); sfx[a_:a_ + L] += boom[:N - a_]
mix = voice + music * 0.55 + sfx; mix = mix / np.max(np.abs(mix)) * 0.9
w = wave.open('mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
ins, chain, last = [], '', '0:v'
for i, (f, (x, y)) in enumerate(layers):
    ins += ['-i', f]; chain += f'[{last}][{i+2}:v]overlay={x}:{y}:eof_action=pass[o{i}];'; last = f'o{i}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'video_only.mp4', '-i', 'mix.wav', *ins, '-filter_complex', chain.rstrip(';'), '-map', f'[{last}]', '-map', '1:a',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'final.mp4'], check=True)
print('done', DUR)
