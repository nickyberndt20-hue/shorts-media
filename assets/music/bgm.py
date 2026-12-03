"""Background music from the owner's tracks (assets/music/*.m4a, see index.json and README.md).

Usage inside a video folder's audio.py (after `music = ...` and before ducking):
    import sys, os; sys.path.insert(0, bgm_dir())   # or use the helper below
    music = bgm.load('red-visualizer', DUR, SR, drop_t=sc.T_BALL)
"""
import json, os, subprocess, numpy as np
import scipy.signal as sg

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = json.load(open(os.path.join(HERE, 'index.json')))

def _decode(path, sr):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype('f4')/32768

LOGO_CUT = 5.0   # every track ends with the TikTok audio logo ~4.3 s before the end (+ silence) -> always cut the last 5 s

def _strip_end(x, sr):
    """Remove the TikTok audio logo at the end and any quiet fade-out before it (owner request 2026-12-03)."""
    x = x[:max(sr, len(x) - int(LOGO_CUT*sr))]
    fr = sr//4
    end = len(x)
    while end > sr*10 and np.sqrt(np.mean(x[end - fr:end]**2)) < 0.015:   # drop silent / faded tail
        end -= fr
    return x[:end]

def load(name, dur, sr=44100, drop_t=None, start=None, target_rms=0.18, breakdown=0.95):
    """Return a mono music bed of `dur` seconds.
    drop_t: time of the big reveal; the music gets filtered + quieter for `breakdown` s before it and hits full on drop_t.
    start: offset into the track (default: the strong section from index.json)."""
    info = INDEX[name]
    x = _strip_end(_decode(os.path.join(HERE, info['file']), sr), sr)
    s0 = info['start'] if start is None else start
    N = int(dur*sr); i0 = int(s0*sr)
    seg = x[i0:i0 + N]
    if len(seg) < N:                      # loop from the strong section if the track runs out
        seg = np.concatenate([seg, np.tile(x[int(info['start']*sr):], 1 + N//max(1, len(x) - int(info['start']*sr)))])[:N]
    seg = seg - seg.mean()
    seg *= target_rms/(np.sqrt(np.mean(seg**2)) + 1e-9)
    t = np.arange(N)/sr
    if drop_t is not None:
        a, b = drop_t - breakdown, drop_t
        k = np.clip((t - a)/(b - a), 0, 1)*(t < b)           # 0..1 inside the breakdown, 0 outside
        bb, aa = sg.butter(2, 500/(sr/2))
        low = sg.lfilter(bb, aa, seg)
        seg = seg*(1 - k) + low*k*0.6
    seg *= np.clip(t/0.08, 0, 1)*np.clip((dur - t)/0.5, 0, 1)
    return seg.astype('f4')

def pick(mood, recent=()):
    """Choose a track for a mood ('energetic' or 'calm'), avoiding the most recently used ones."""
    pool = [n for n, v in INDEX.items() if v.get('mood') == mood] or list(INDEX)
    fresh = [n for n in pool if n not in recent]
    return (fresh or pool)[0]
