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
drop0, drop1 = sc.st(5) + 0.3, sc.T_BALL + 0.2       # breakdown before the big reveal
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
BGM = 'beanie-beat'          # PIPELINE 4a: myth bust reply, energetic, not in last 3 (red-visualizer, ah-music, purple-visualizer)
if BGM:
    import bgm
    music = bgm.load(BGM, DUR, SR, drop_t=sc.T_BALL + 0.2).astype('f8')
    mus = music
venv = lpf(np.abs(voice), 8); duck = 1 - 0.35*np.clip(venv/0.04, 0, 1)
music *= duck*np.clip(t/0.15, 0, 1)*np.clip((DUR-t)/0.8, 0, 1)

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
for (ti, s_) in sc.IMPACTS:
    if abs(ti - sc.T_BALL - 0.2) > 0.05: add(ti, boom(s_), 0.8)
for ti in sc.GLITCH: add(ti, scratch(), 1.0)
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
def puff():
    n = int(0.3*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 700)*np.exp(-u*12)*0.8
def tink(f=2600):
    n = int(0.18*SR); u = np.arange(n)/SR
    return 0.35*(np.sin(2*np.pi*f*u) + 0.5*np.sin(2*np.pi*f*2.3*u))*np.exp(-u*30)
def shh(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 3000)*np.sin(np.pi*u/d)**2*0.35
def sleigh():
    n = int(0.5*SR); u = np.arange(n)/SR
    return 0.12*sum(np.sin(2*np.pi*f*u) for f in (3100, 3500, 4200))*np.exp(-u*6)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*14*u)))
def hiss(d=0.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 1500, 6000)*np.exp(-u*3)*0.5
def heart():
    n = int(0.25*SR); u = np.arange(n)/SR
    return np.sin(2*np.pi*55*u)*np.exp(-u*18)*1.2
def wobble(d=1.2):   # UFO hum
    n = int(d*SR); u = np.arange(n)/SR
    f = 180 + 40*np.sin(2*np.pi*6*u)
    return 0.35*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/d)**2
def powerdown():
    n = int(0.7*SR); u = np.arange(n)/SR
    f = 600*np.exp(-u*4) + 60
    return 0.4*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-u*3)
def splash():
    n = int(0.5*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 800, 6000)*np.exp(-u*6)*0.7
add(0.0, wobble(sc.T_DIARY0), 0.9)
add(sc.T_DIARY0, powerdown(), 0.8)
add(sc.T_NO, boom(1.0), 0.9); add(sc.T_NO, clack(), 0.8)
add(sc.T_SCROLLS, puff(), 1.0); add(sc.T_SCROLLS + 0.3, puff(), 0.7)
add(sc.T_DIARY, tink(1800), 0.7)
add(sc.T_BOAT, splash(), 0.6)
add(sc.T_DRAG, groan(1.0), 0.9); add(sc.T_IMPOSS, buzzer(), 0.35)
add(sc.T_NOPE, ding(1760), 0.9)
add(sc.T_POURED, splash(), 0.9); add(sc.T_WATER, splash(), 0.7)
add(sc.T_HALF, ding(1320), 0.8)
add(sc.T_WRONG, groan(1.0), 1.0); add(sc.T_WRONG, scratch(), 0.8)
add(sc.T_BENT, clank(), 0.9)
add(sc.T_PRACT, buzzer(), 0.4); add(sc.st(10), wobble(1.0), 0.6)
add(sc.T_HUMANS, ding(1568), 1.0); add(sc.T_HUMANS, boom(0.8), 0.5)
add(sc.st(12), wobble(sc.DUR - sc.st(12)), 0.8)
mix = voice*1.0 + music*0.50 + sfx*0.30   # music raised 0.30 -> 0.50 (owner request 2026-12-03)
print('rms voice', np.sqrt(np.mean(voice**2)), 'music', np.sqrt(np.mean((music*0.50)**2)), 'sfx', np.sqrt(np.mean((sfx*0.30)**2)))
stt = np.stack([mix, mix], 1)
stt[:, 0] += 0.03*np.roll(mus, 260)*0.3; stt[:, 1] -= 0.03*np.roll(mus, 260)*0.3
stt = np.clip(stt/np.max(np.abs(stt))*0.9, -1, 1)
w = wave.open('mix_raw.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((stt*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_raw.wav', '-af', 'acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.2:LRA=8', '-ar', str(SR), 'mix.wav'], check=True)
print('ok', DUR)
