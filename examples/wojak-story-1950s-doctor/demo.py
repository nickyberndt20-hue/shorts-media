"""Demo: Wojak story style — 'Life of a 1950s doctor'. Usage: python3 demo.py tts | still t.. | all"""
import sys, os, json, wave, math, subprocess, numpy as np, cv2
REPO = '/home/claude/shorts-media'
sys.path.insert(0, f'{REPO}/template'); sys.path.insert(0, f'{REPO}/assets/memes'); sys.path.insert(0, f'{REPO}/assets/music')
W, H, FPS, SR = 1080, 1920, 30, 22050
TITLE = 'Life of a 1950s doctor'

DOC = dict(face='feels', outfit='labcoat', col=(0.96, 0.96, 0.96), inner=(0.55, 0.65, 0.8), pants=(0.25, 0.25, 0.3))
SALES = dict(face='smug', outfit='suit', col=(0.42, 0.3, 0.2), tie=(0.8, 0.15, 0.1), hat='bowler', pants=(0.3, 0.22, 0.15))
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
    I = [it('box', M(T(0, -0.05, 0), S(60, 0.1, 60)), (0.48, 0.32, 0.2), spec=0.25)]            # polished wooden floor
    for k in range(-14, 15): I.append(it('box', M(T(k * 1.0, 0.003, 0), S(0.02, 0.01, 60)), (0.36, 0.24, 0.15)))   # floor boards
    I.append(it('box', M(T(0, 3.5, -6), S(30, 7, 0.2)), (0.86, 0.82, 0.70)))                     # back wall
    I.append(it('box', M(T(0, 0.6, -5.85), S(30, 1.2, 0.12)), (0.38, 0.25, 0.16), spec=0.3))      # wood panelling
    I.append(it('box', M(T(0, 1.22, -5.8), S(30, 0.06, 0.16)), (0.3, 0.2, 0.12)))
    for x in (-9, -4.5, 4.5, 9):                                                                    # tall bright windows
        I.append(it('box', M(T(x, 3.4, -5.88), S(1.8, 3.2, 0.05)), (1.0, 0.97, 0.88), mat=4, noshadow=True))
        I.append(it('box', M(T(x, 3.4, -5.85), S(2.0, 3.4, 0.04)), (0.95, 0.95, 0.92)))
        I.append(it('box', M(T(x, 3.4, -5.83), S(0.06, 3.2, 0.05)), (0.9, 0.9, 0.88)))
    for x, c in ((-2.4, (0.2, 0.35, 0.6)), (2.4, (0.15, 0.45, 0.35)), (6.8, (0.6, 0.45, 0.2))):     # framed posters
        I.append(it('box', M(T(x, 2.6, -5.86), S(1.0, 1.4, 0.04)), (0.95, 0.93, 0.88)))
        I.append(it('box', M(T(x, 2.65, -5.83), S(0.8, 1.0, 0.04)), c))
    I.append(it('box', M(T(0.8, 4.3, -5.8), S(6.0, 0.9, 0.1)), (0.72, 0.12, 0.12)))                # red banner
    I.append(it('box', M(T(0.8, 4.3, -5.75), S(5.6, 0.1, 0.1)), (0.95, 0.85, 0.4)))
    # booth: table + stacks of cartons (generic, no brand) + sign on a pole
    I.append(it('box', M(T(0.8, 0.5, -2.6), S(3.2, 1.0, 1.0)), (0.72, 0.13, 0.11), spec=0.3))
    I.append(it('box', M(T(0.8, 1.02, -2.6), S(3.3, 0.05, 1.1)), (0.95, 0.92, 0.85)))
    I.append(it('box', M(T(0.8, 0.55, -2.09), S(2.6, 0.5, 0.02)), (0.95, 0.85, 0.4)))
    for k in range(12):
        x = -0.5 + (k % 4) * 0.45 + (k // 4) * 0.08; y = 1.12 + (k // 4) * 0.2
        I.append(it('box', M(T(x + 0.3, y, -2.6), S(0.4, 0.18, 0.28)), (0.96, 0.96, 0.93) if (k + k // 4) % 2 else (0.82, 0.18, 0.14)))
    I.append(it('cyl', M(T(2.5, 1.2, -2.7), S(0.04, 1.2, 0.04)), (0.25, 0.2, 0.15)))
    I.append(it('box', M(T(2.5, 2.5, -2.7), S(0.9, 0.6, 0.05)), (0.95, 0.92, 0.82)))
    for x, z, c in ((-4.5, -1.8, (0.25, 0.32, 0.5)), (5.5, -1.2, (0.3, 0.42, 0.3)), (-6.5, 1.2, (0.5, 0.35, 0.25))):   # other booths
        I.append(it('box', M(T(x, 0.45, z), S(2.0, 0.9, 0.9)), c, spec=0.2))
        I.append(it('box', M(T(x, 0.92, z), S(2.1, 0.04, 1.0)), (0.95, 0.93, 0.88)))
    for x, z in ((-8, -4.5), (8, -4.5), (-3.2, -5.2)):                                               # potted plants
        I.append(it('cyl', M(T(x, 0.3, z), S(0.3, 0.6, 0.3)), (0.55, 0.35, 0.25)))
        I.append(it('sph', M(T(x, 1.1, z), S(0.6, 0.7, 0.6)), (0.22, 0.42, 0.2)))
    for x in (-7, -3, 1, 5):                                                                          # hanging lamps
        I.append(it('cyl', M(T(x, 6.0, -2.5), S(0.015, 1.2, 0.015)), (0.2, 0.2, 0.2)))
        I.append(it('sph', M(T(x, 5.4, -2.5), S(0.28)), (1.0, 0.95, 0.8), noshadow=True))
    return I
EXTRAS = [(dict(face='smirk', outfit='suit', col=(0.25, 0.27, 0.32)), (-3.0, 0, -3.6), 1.75),
          (dict(face='feels', outfit='labcoat', col=(0.95, 0.95, 0.95), pose='hold', prop='paper'), (-3.8, 0, -3.9), 1.72),
          (dict(face='thinking', outfit='suit', col=(0.35, 0.3, 0.25), hat='bowler', look=-1), (3.4, 0, -3.4), 1.75),
          (dict(face='zoomer', outfit='coat', col=(0.5, 0.42, 0.3), look=-1), (4.3, 0, -3.8), 1.72)]
BG = (0.86, 0.82, 0.74); LDIR = (0.35, -0.75, -0.55)

def cam(shot, u):
    if shot == 'wide': return (np.array([-0.6 + 0.5*u, 1.8, 6.4 - 0.6*u]), np.array([0.2, 1.3, -3.0]), 56)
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
    img = r.render(set_items(), e, tg, fov, BG, LDIR, fog=(14, 45), shadow=((0, 0.5, -2), 9))
    for ech, ep, eh in EXTRAS: img = ws.place(img, r, ech, ep, eh)          # people in the background
    if shot == 'wide':
        img = ws.place(img, r, dict(SALES, pose='wave'), (1.6, 0, -1.6), 1.75, bob=tS)
        img = ws.place(img, r, dict(DOC, look=-1), (-2.2 + 2.4 * u, 0, 0.6 - 1.0 * u), 1.75)
    elif shot in ('two', 'two_late'):
        img = ws.two_shot(img, Sa, D, t, talk_a=tS, talk_b=tD)
    elif shot == 'cu_D':
        img = ws.closeup(img, dict(D, look=1), t, 'center', talk=tD, zoom=u)
    else:
        img = ws.closeup(img, dict(Sa, look=-1), t, 'center', talk=tS, zoom=u)
    img = ws.grade(img, t)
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
