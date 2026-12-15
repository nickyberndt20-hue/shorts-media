import numpy as np, wave, subprocess, math
import scipy.signal as sg
import scene as sc, overlay as ov
SR = 44100
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice.wav', '-ar', str(SR), '-ac', '1', 'voice44.wav'], check=True)
w = wave.open('voice44.wav'); voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype('f4')/32768; w.close()
DUR = sc.DUR; N = int(DUR*SR)
voice = np.pad(voice, (0, max(0, N-len(voice))))[:N]
t = np.arange(N)/SR
rng = np.random.default_rng(3)
def bp(x, lo, hi, o=2): b, a = sg.butter(o, [lo/(SR/2), hi/(SR/2)], 'band'); return sg.lfilter(b, a, x)
def lpf(x, f, o=2): b, a = sg.butter(o, f/(SR/2)); return sg.lfilter(b, a, x)
def hpf(x, f, o=2): b, a = sg.butter(o, f/(SR/2), 'high'); return sg.lfilter(b, a, x)
def mtof(m): return 440*2**((m-69)/12)

# ---------- music: driving 124 bpm beat ----------
bpm = 124; beat = 60/bpm; bar = 4*beat
mus = np.zeros(N); drums = np.zeros(N)
prog = [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]  # Am F C G
def put(buf, at, sig):
    i0 = int(at*SR)
    if i0 >= N or i0 < 0: return
    n = min(len(sig), N-i0); buf[i0:i0+n] += sig[:n]
kick_n = int(0.3*SR); ku = np.arange(kick_n)/SR
KICK = np.sin(2*np.pi*(45*ku + 140*(1-np.exp(-ku*30))/30))*np.exp(-ku*9)
SN = (bp(rng.standard_normal(int(0.2*SR)), 1200, 7000)*0.8 + np.sin(2*np.pi*190*np.arange(int(0.2*SR))/SR)*0.4)*np.exp(-np.arange(int(0.2*SR))/SR*22)
HH = hpf(rng.standard_normal(int(0.05*SR)), 7000)*np.exp(-np.arange(int(0.05*SR))/SR*80)
drop0, drop1 = sc.T_BALL - 1.1, sc.T_BALL + 0.2       # breakdown before the big reveal
nb = int(DUR/beat) + 2
for b in range(nb):
    tb = b*beat
    if tb >= DUR: break
    inbreak = drop0 <= tb < drop1
    ch = prog[(b//4) % 4]
    if not inbreak:
        put(drums, tb, KICK*0.9)
        if b % 2 == 1: put(drums, tb, SN*0.45)
        for k in range(2): put(drums, tb + k*beat/2 + beat/4, HH*0.25)
        # bass: offbeat 8ths
        n = int(beat/2*SR); u = np.arange(n)/SR; f = mtof(ch[0]-12)
        bass = (np.sign(np.sin(2*np.pi*f*u))*0.5 + np.sin(2*np.pi*f*u))*np.exp(-u*6)
        put(mus, tb + beat/2, lpf(bass, 600)*0.35)
    # pluck arp
    for k in range(2):
        m = ch[(b*2 + k) % 4] + 12
        n = int(0.3*SR); u = np.arange(n)/SR
        put(mus, tb + k*beat/2, 0.08*np.exp(-u*10)*np.sin(2*np.pi*mtof(m)*u)*(1-np.exp(-u*500))*(0.5 if inbreak else 1))
    # pad on bar starts
    if b % 4 == 0:
        n = int(bar*SR); u = np.arange(n)/SR
        pad = sum(np.sin(2*np.pi*mtof(m)*u + np.sin(2*np.pi*0.3*u)) for m in ch)*0.025
        put(mus, tb, pad*np.minimum(1, u/0.3)*np.minimum(1, (bar-u)/0.3))
# riser into the reveal
n = int((drop1 - drop0)*SR); u = np.arange(n)/SR; d = n/SR
riser = bp(rng.standard_normal(n), 400, 6000)*(u/d)**2*0.5 + np.sin(2*np.pi*(200*u + 500*u*u/d))*(u/d)**2*0.15
put(mus, drop0, riser)
music = mus + drums*0.8
# ---------- owner's background music (PIPELINE 3.4a); set BGM = None to keep the synthetic beat ----------
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'music')))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'music')))
BGM = 'beanie-beat'
if BGM:
    import bgm
    music = bgm.load(BGM, DUR, SR, drop_t=sc.T_BALL + 0.2).astype('f8')
    mus = music
venv = lpf(np.abs(voice), 8); duck = 1 - 0.35*np.clip(venv/0.04, 0, 1)
music *= duck*np.clip(t/0.15, 0, 1)*np.clip((DUR-t)/0.05, 0, 1)

# ---------- sfx ----------
sfx = np.zeros(N)
def add(at, sig, gn=1.0): put(sfx, at, sig*gn)
def whoosh(d=0.35):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 400, 4000)*np.sin(np.pi*u/d)**2*0.5
def pop():
    n = int(0.12*SR); u = np.arange(n)/SR
    return 0.35*np.exp(-u*40)*np.sin(2*np.pi*(900-500*u/0.12)*u)
def boom(s=1.0):
    n = int(0.9*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*(38 + 60*np.exp(-u*12))*u)*np.exp(-u*4)*1.2 + lpf(rng.standard_normal(n), 900)*np.exp(-u*10)*0.8)*s
def clack():
    n = int(0.16*SR); u = np.arange(n)/SR
    return (1.0*np.sin(2*np.pi*(230 - 90*u/0.16)*u) + 0.8*bp(rng.standard_normal(n), 1500, 7000)*np.exp(-u*60) + 0.5*np.sin(2*np.pi*1650*u)*np.exp(-u*40))*np.exp(-u*28)
def scratch():
    n = int(0.3*SR); u = np.arange(n)/SR
    f = 600 + 1800*np.abs(np.sin(2*np.pi*5*u))
    return 0.5*bp(rng.standard_normal(n), 500, 5000)*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*5)
def groan(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR; f = 55 + 30*np.sin(2*np.pi*0.9*u)
    return (0.6*np.sin(2*np.pi*np.cumsum(f)/SR) + 0.4*bp(rng.standard_normal(n), 150, 900))*np.sin(np.pi*u/d)**2
for s_ in sc.SHOTS[1:]: add(s_['t0'] - 0.18, whoosh(), 0.6)
for lb in ov.LABELS:
    if 'CLACK' not in lb['text']: add(lb['t0'], pop(), 0.9 if lb.get('big') else 0.6)
V = getattr(sc, 'vis', lambda x: x)
for (ti, s_) in sc.IMPACTS:
    if abs(ti - sc.T_BALL - 0.2) > 0.05: add(V(ti), boom(s_), 0.8)
for ti in sc.GLITCH: add(V(ti), scratch(), 1.0)
ov.brand.sfx(add, SR, sc)
ctrl = np.arange(0, DUR, 1/100)
def ding(f=1568):
    n = int(0.6*SR); u = np.arange(n)/SR
    return 0.3*(np.sin(2*np.pi*f*u) + 0.4*np.sin(2*np.pi*2*f*u))*np.exp(-u*6)
def buzzer():
    n = int(0.45*SR); u = np.arange(n)/SR
    return 0.35*np.sign(np.sin(2*np.pi*110*u))*np.minimum(1, (0.45-u)/0.05)
def clank():
    n = int(0.25*SR); u = np.arange(n)/SR
    return (0.6*np.sin(2*np.pi*420*u) + 0.4*np.sin(2*np.pi*1130*u) + 0.6*bp(rng.standard_normal(n), 800, 5000)*np.exp(-u*50))*np.exp(-u*18)
def coins(k=8):
    out = np.zeros(int(0.9*SR))
    for j in range(k):
        n = int(0.12*SR); u = np.arange(n)/SR; f = 2600 + 1800*rng.random()
        sig = 0.25*(np.sin(2*np.pi*f*u) + 0.5*np.sin(2*np.pi*f*2.7*u))*np.exp(-u*35)
        i0 = int(rng.random()*0.7*SR); out[i0:i0+n] += sig[:len(out)-i0]
    return out
def shh(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 3000)*np.sin(np.pi*u/d)**2*0.35
def thud():
    n = int(0.3*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*(70 + 80*np.exp(-u*25))*u)*np.exp(-u*14) + lpf(rng.standard_normal(n), 500)*np.exp(-u*20)*0.6)
def dig():
    n = int(0.25*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 300, 2500)*np.exp(-u*12)*0.7
def waves(d):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 600)*(0.5 + 0.5*np.sin(2*np.pi*0.25*u))**2*0.35
def page():
    n = int(0.4*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 1500, 7000)*np.sin(np.pi*u/0.4)**2*0.35
def cheer(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 400, 2500)*(0.6 + 0.4*np.sin(2*np.pi*6*u))*np.sin(np.pi*u/d)*0.4
def tick():
    n = int(0.05*SR); u = np.arange(n)/SR
    return 0.4*np.sin(2*np.pi*3000*u)*np.exp(-u*90)
def cough():
    n = int(0.35*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 250, 2500)*(np.exp(-u*14) + 0.6*np.exp(-np.maximum(0, u-0.15)*14)*(u > 0.15))*0.9
def bells():
    n = int(1.2*SR); u = np.arange(n)/SR
    return 0.12*sum(np.sin(2*np.pi*f*u)*np.exp(-u*3) for f in (1318, 1568, 2093))
def sleigh():
    n = int(0.5*SR); u = np.arange(n)/SR
    return 0.12*sum(np.sin(2*np.pi*f*u) for f in (3100, 3500, 4200))*np.exp(-u*6)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*14*u)))
# --- topic SFX ---
def glass(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*(np.sin(2*np.pi*2400*u) + 0.6*np.sin(2*np.pi*3700*u) + 0.3*np.sin(2*np.pi*5900*u))*np.exp(-u*9)
def fanfare():
    n = int(0.9*SR); u = np.arange(n)/SR; out = np.zeros(n)
    for k, m in enumerate((60, 64, 67, 72)):
        i0 = int(k*0.12*SR); uu = u[:n-i0]
        out[i0:] += 0.15*np.sign(np.sin(2*np.pi*mtof(m)*uu))*np.exp(-uu*4)
    return lpf(out, 3000)
def splat():
    n = int(0.4*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 1400)*np.exp(-u*12)*1.1 + 0.4*np.sin(2*np.pi*(160 - 200*u)*u)*np.exp(-u*14)
def boing():
    n = int(0.5*SR); u = np.arange(n)/SR
    return 0.45*np.sin(2*np.pi*(220*u + 14*np.sin(2*np.pi*11*u)))*np.exp(-u*6)
def drumroll(d):
    out = np.zeros(int(d*SR) + SR)
    for k in range(int(d/0.06)):
        n = int(0.09*SR); u = np.arange(n)/SR; i0 = int(k*0.06*SR); out[i0:i0+n] += bp(rng.standard_normal(n), 300, 4000)*np.exp(-u*40)*0.5
    return out
wt = sc.wt
def plane_hum(d):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(np.sign(np.sin(2*np.pi*72*u)) + np.sign(np.sin(2*np.pi*75*u)), 420)*0.22*np.minimum(1, u/0.1)*np.minimum(1, (d-u)/0.15)
def crunch():
    n = int(0.22*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 900, 6000)*(np.exp(-u*30) + 0.8*np.exp(-np.maximum(0, u-0.09)*35)*(u > 0.09))*1.1
for k, n_ in enumerate(sc.NAMES):
    if sc.SETOF[n_] == 'night': add(sc.SHOT_T[k], plane_hum(sc.SHOT_T[k+1] - sc.SHOT_T[k]), 0.8)
add(0.35, crunch(), 1.2); add(wt(1, 'carrot'), crunch(), 1.0); add(wt(1, 'war'), fanfare(), 0.6)
for w_, f_ in ((wt(4, 0), 1046), (wt(4, 'b'), 1318), (wt(4, 'c'), 1568)): add(w_, ding(f_), 0.6)
for k in range(8): add(sc.T_PAUSE + 0.02 + k*0.11, tick(), 1.6)                 # the guess pause
add(wt(5, 'carrots'), fanfare(), 0.9); add(wt(6, 'vegetable'), cheer(), 0.8); add(wt(6, 'vegetable') + 0.1, coins(5), 0.6)
add(wt(7, 'see'), clank(), 1.0); add(wt(7, 'see') + 0.05, boing(), 0.7); add(wt(8, 'super'), ding(1975), 0.6)
add(wt(10, 'nope'), buzzer(), 0.4); add(wt(10, 'it'), whoosh(0.5), 1.4); add(sc.T_C, ding(1318), 0.8)
for k in range(5): add(sc.T_SECRET + 0.1 + k*0.32, ding(2093)[:int(0.28*SR)], 0.7)   # radar pings
add(wt(11, 'doubt'), boing(), 0.6); add(wt(12, 'grandma'), crunch(), 0.9); add(wt(13, 'yes'), ding(1568), 0.6); add(wt(13, 'no'), buzzer()[:int(0.3*SR)], 0.4); add(wt(13, 'no') + 0.2, clank(), 0.7)
# ---- meme hits (owner request 2026-12-10): own synthesized "meme boom" on every meme, music dips for the big 'center' punch ----
from memeplan import MEMES
def meme_boom(big=False):
    n = int(1.1*SR); u = np.arange(n)/SR
    body = np.sin(2*np.pi*(52 + 140*np.exp(-u*30))*u)*np.exp(-u*(3.2 if big else 5))
    body = np.tanh(body*3.0)*0.9                                    # saturated, "deep-fried" meme boom
    click = bp(rng.standard_normal(n), 2000, 8000)*np.exp(-u*120)*0.5
    return (body + click)*(1.3 if big else 1.0)
for m in MEMES:
    big = len(m) > 3 and m[3] == 'center'
    add(m[0], meme_boom(big), 1.0)
    if big:                                                          # comedic beat: music drops out under the punch
        dip = np.ones(N); a, b = int((m[0]-0.05)*SR), int((m[0] + (m[2] if len(m) > 2 else 0.8))*SR)
        dip[max(0, a):min(N, b)] = 0.15; music = music*np.convolve(dip, np.ones(800)/800, 'same')
import memeplan
if getattr(memeplan, 'VERDICT', None):
    add(memeplan.VERDICT[0], meme_boom(True), 1.0); add(memeplan.VERDICT[0] + 0.3, meme_boom(False), 0.9)
if getattr(memeplan, 'PHOTOS', []):                                # real historical images (PIPELINE.md 2k)
    import sys; sys.path.insert(0, '/home/claude/shorts-media/assets/archive'); import archive; archive.sfx(add, SR, memeplan.PHOTOS)
gags_ = getattr(memeplan, 'GAGS', [])
if gags_:
    import sys; sys.path.insert(0, '/home/claude/shorts-media/assets/memes'); import gags; gags.sfx(add, SR, gags_, meme_boom)
mix = voice*1.0 + music*0.50 + sfx*0.26   # music raised 0.30 -> 0.50 (owner request 2026-12-03)
print('rms voice', np.sqrt(np.mean(voice**2)), 'music', np.sqrt(np.mean((music*0.50)**2)), 'sfx', np.sqrt(np.mean((sfx*0.26)**2)))
stt = np.stack([mix, mix], 1)
stt[:, 0] += 0.03*np.roll(mus, 260)*0.3; stt[:, 1] -= 0.03*np.roll(mus, 260)*0.3
stt = np.clip(stt/np.max(np.abs(stt))*0.9, -1, 1)
w = wave.open('mix_raw.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((stt*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_raw.wav', '-af', 'acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.2:LRA=8', '-ar', str(SR), 'mix.wav'], check=True)
print('ok', DUR)
