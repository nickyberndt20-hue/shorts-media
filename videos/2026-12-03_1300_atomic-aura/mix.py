"""Owner's sound unchanged (0-38.0 s) + optional deep boom exactly on the drop (27.48 s), gain capped so nothing clips."""
import numpy as np, subprocess, wave
import scipy.signal as sg
SR, DUR, DROP = 44100, 38.0, 27.48
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', '../../assets/aura/sound.m4a', '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'],
                     capture_output=True, check=True).stdout
snd = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float64)/32768
N = int(DUR*SR); snd = np.pad(snd, ((0, max(0, N-len(snd))), (0, 0)))[:N]
n = int(3.0*SR); u = np.arange(n)/SR
rng = np.random.default_rng(1)
sub = np.sin(2*np.pi*(55*u - 12*u*u/3.0))*np.exp(-u*1.3)*(1-np.exp(-u*300))
b, a = sg.butter(2, 120/(SR/2)); rum = sg.lfilter(b, a, rng.standard_normal(n))*np.exp(-u*2.0)*3
boom = sub + rum; boom /= np.abs(boom).max()
i0 = int(DROP*SR); seg = snd[i0:i0+n]
g = 0.6
while g > 0.02 and np.abs(seg + g*boom[:len(seg), None]).max() > 0.995: g *= 0.9
mix = snd.copy()
if g >= 0.15: mix[i0:i0+n] += g*boom[:len(seg), None]
else: g = 0.0   # sound already at full scale on the drop: no headroom, keep it untouched
print('boom gain', round(g, 3), 'peak', round(float(np.abs(mix).max()), 4))
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1)*32767).astype(np.int16).tobytes())
