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
drop0, drop1 = sc.T_BALL - 0.95, sc.T_BALL + 0.2       # breakdown before the big reveal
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
venv = lpf(np.abs(voice), 8); duck = 1 - 0.45*np.clip(venv/0.04, 0, 1)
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
def clang(f=520):
    n = int(0.6*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*f*u) + 0.6*np.sin(2*np.pi*f*2.76*u) + 0.4*np.sin(2*np.pi*f*5.4*u))*np.exp(-u*9)*0.5
ctrl = np.arange(0, DUR, 1/100)
def crunch(d=0.5, s=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    gr = (rng.random(n) < 0.02)*rng.standard_normal(n)*3
    return (bp(rng.standard_normal(n), 300, 5000)*0.6 + bp(gr, 800, 6000)*0.8 + lpf(rng.standard_normal(n), 300)*0.8)*np.exp(-u*(3/d))*s
def bang():
    n = int(0.6*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*(50 + 90*np.exp(-u*25))*u)*np.exp(-u*7)*1.3 + bp(rng.standard_normal(n), 1500, 8000)*np.exp(-u*18)*0.7
            + (np.sin(2*np.pi*780*u) + 0.6*np.sin(2*np.pi*1930*u))*np.exp(-u*12)*0.3)
def tinkle():
    out = np.zeros(int(0.8*SR))
    for k in range(14):
        f = 2500 + 3500*rng.random(); n = int(0.12*SR); u = np.arange(n)/SR; at = int(rng.random()*0.6*SR)
        out[at:at+n] += np.sin(2*np.pi*f*u)*np.exp(-u*40)*0.25
    return out
def engine(d):
    n = int(d*SR); u = np.arange(n)/SR; f = 60 + 40*u/d
    return (0.5*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)) * 0.3 + lpf(rng.standard_normal(n), 400)*0.4)*np.minimum(1, u/0.2)
def boing():
    n = int(0.45*SR); u = np.arange(n)/SR
    return 0.5*np.sin(2*np.pi*(300 + 250*np.sin(2*np.pi*9*u)*np.exp(-u*4))*u)*np.exp(-u*5)
def cheer():
    n = int(1.2*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 700, 3500)*0.5*np.sin(np.pi*u/1.2)**2
def sweep():
    n = int(0.5*SR); u = np.arange(n)/SR
    return 0.4*np.sin(2*np.pi*(400*u + 900*u*u))*np.exp(-u*3)
# ---- topic sounds: rain, road hiss, splashes, groove cutting, grinding, bars ----
def splash(d=0.8, s=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return (bp(rng.standard_normal(n), 300, 6000)*np.exp(-u*(4/d))*0.9 + lpf(rng.standard_normal(n), 250)*np.exp(-u*8)*0.8)*s
def ding(f=1320):
    n = int(0.7*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*f*u) + 0.4*np.sin(2*np.pi*f*2.01*u))*np.exp(-u*6)*0.45
def buzzer():
    n = int(0.45*SR); u = np.arange(n)/SR
    return 0.35*np.sign(np.sin(2*np.pi*110*u))*np.minimum(1, (0.45-u)/0.05)
def zip_(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR; f = 300 + 900*u/d
    return 0.35*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(rng.standard_normal(n), 1000, 6000)*np.sin(np.pi*u/d)
def grind(d):
    n = int(d*SR); u = np.arange(n)/SR
    return (bp(rng.standard_normal(n), 200, 2500)*(0.6 + 0.4*np.sin(2*np.pi*13*u)))*np.sin(np.pi*u/d)**0.5*0.6
# ---- topic sounds: sizzle, jet roar, tire squeal, creak, explosion, clicks, hiss ----
def sizzle(d):
    n = int(d*SR); u = np.arange(n)/SR
    cr = (rng.random(n) < 0.01)*rng.standard_normal(n)*2
    return (bp(rng.standard_normal(n), 3000, 9000)*0.35 + bp(cr, 2000, 8000)*0.8)*np.minimum(1, u/0.1)*np.minimum(1, (d-u)/0.2)
def hiss(d):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 10000)*0.6*np.minimum(1, u/0.05)*np.minimum(1, (d-u)/0.4)
def squeal(d=0.8):
    n = int(d*SR); u = np.arange(n)/SR; f = 1400 - 300*u/d
    return (0.35*np.sin(2*np.pi*np.cumsum(f)/SR) + 0.4*bp(rng.standard_normal(n), 1000, 5000))*np.exp(-u*2)*np.minimum(1, u/0.02)
def roar(d):
    n = int(d*SR); u = np.arange(n)/SR
    return (lpf(rng.standard_normal(n), 700)*0.9 + bp(rng.standard_normal(n), 2000, 6000)*0.25)*np.minimum(1, u/0.1)*np.minimum(1, (d-u)/0.2)
def click():
    n = int(0.08*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*2400*u) + bp(rng.standard_normal(n), 2000, 8000))*np.exp(-u*70)*0.6
# continuous sizzle follows the brake heat
hh = np.array([sc.heat(x) for x in ctrl])
sfx += np.interp(t, ctrl, hh**2)*bp(rng.standard_normal(N), 3000, 9000)*0.08
def shot_t(nm): return [s_['t0'] for s_ in sc.SHOTS if s_['name'] == nm][0]
def shot_end(nm): return [s_['t1'] for s_ in sc.SHOTS if s_['name'] == nm][0]
add(0.0, groan(2.0), 0.8); add(0.0, sizzle(2.0), 0.9)
add(sc.T_FIX, ding(1320), 0.5)
add(sc.T_USELESS, boing(), 0.6)
add(shot_t('land'), roar(shot_end('land2') - shot_t('land') + 0.3), 0.9)
add(sc.T_STOP, squeal(1.0), 0.9)
add(sc.T_HEAT, sizzle(1.0), 1.0)
add(sc.T_PUSHES, groan(1.0), 0.9); add(sc.T_HARDER2, groan(0.8), 1.0)
add(sc.T_SHAKEN, hiss(0.5), 0.5)
add(sc.T_BOOM, boom(1.0), 1.6); add(sc.T_BOOM, bang(), 1.2); add(sc.T_BOOM + 0.05, tinkle(), 0.8)
for j in range(3): add(sc.T_PLUGS - 0.05 + j*0.12, click(), 1.0)
add(sc.T_HOLES, clack(), 0.8)
add(sc.T_YEP, ding(1568), 0.6)
add(sc.T_MELT, sizzle(0.9), 1.2)
add(sc.T_MELT + 0.4, hiss(shot_end('hiss2') - sc.T_MELT - 0.4), 0.9)
add(sc.T_NO, ding(1046), 0.5)
add(sc.T_FLAT, boing(), 0.8)
add(sc.T_NITRO, sweep(), 0.6); add(sc.T_FIRE, hiss(0.4), 0.6)
add(sc.T_WITHOUT, groan(1.6), 0.8); add(sc.T_PICTURE, sizzle(0.9), 0.8)
sfx += lpf(rng.standard_normal(N), 300)*0.05
mix = voice*1.0 + music*0.30 + sfx*0.30
print('rms voice', np.sqrt(np.mean(voice**2)), 'music', np.sqrt(np.mean((music*0.30)**2)), 'sfx', np.sqrt(np.mean((sfx*0.30)**2)))
stt = np.stack([mix, mix], 1)
stt[:, 0] += 0.03*np.roll(mus, 260)*0.3; stt[:, 1] -= 0.03*np.roll(mus, 260)*0.3
stt = np.clip(stt/np.max(np.abs(stt))*0.9, -1, 1)
w = wave.open('mix_raw.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((stt*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_raw.wav', '-af', 'acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.2:LRA=8', '-ar', str(SR), 'mix.wav'], check=True)
print('ok', DUR)
