import json, subprocess, wave, numpy as np, re, sys, os
# Voice: Kokoro "am_adam" (chosen by the channel owner, 2026-12-03). Piper ryan is only a fallback.
KOKORO_MODEL = os.path.expanduser("~/tts/kokoro-v1.0.onnx")
KOKORO_VOICES = os.path.expanduser("~/tts/voices-v1.0.bin")
KOKORO_VOICE = os.environ.get("KOKORO_VOICE", "am_adam")
KOKORO_SPEED = float(os.environ.get("KOKORO_SPEED", "1.1"))
VOICE = os.environ.get("PIPER_VOICE", os.path.expanduser("~/tts/en_US-ryan-high.onnx"))
_kokoro = None
if os.path.exists(KOKORO_MODEL) and os.path.exists(KOKORO_VOICES):
    from kokoro_onnx import Kokoro
    from scipy.signal import resample_poly
    _kokoro = Kokoro(KOKORO_MODEL, KOKORO_VOICES)
    print("voice: kokoro", KOKORO_VOICE)
else:
    print("WARNING: Kokoro model missing, falling back to Piper ryan")

def synth(text, fn):
    if _kokoro is not None:
        a, sr = _kokoro.create(text, voice=KOKORO_VOICE, speed=KOKORO_SPEED, lang="en-us")
        a = resample_poly(a, 22050, sr)  # pipeline works at 22050 Hz
        a = np.clip(a * 32767, -32768, 32767).astype(np.int16)
        w = wave.open(fn, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(a.tobytes()); w.close()
    else:
        subprocess.run(["python3","-m","piper","-m",VOICE,"-f",fn,
                        "--length-scale","0.86","--sentence-silence","0"], input=text.encode(), check=True, capture_output=True)
S = [
 'They lied to you about Stonehenge.',
 'For centuries, books said a wizard built it.',
 'Then they blamed the druids.',
 'A, wizard. B, druids. C, farmers. Guess now.',
 'In 1136, a writer claimed Merlin did it.',
 'Bro wrote fan fiction and called it history.',
 'In the 1600s, scholars picked druids instead.',
 'White robes, old temple. That fits...',
 'right?',
 'Nope. The stones are two thousand years older.',
 'It was C. Stone Age farmers dragged these giants.',
 'One stone even came from Scotland.',
 'And every December, the sunset still lines up.',
 'Giving a wizard the credit: chad move or soyjak move?',
 "Now you know. They hoped you wouldn't.",
]
PAUSE_BEFORE = {4: 0.9, 8: 0.35}
SPOKEN = {'1870s': 'eighteen seventies', '1938': 'nineteen thirty-eight', '1136': 'eleven thirty-six', '1600s': 'sixteen hundreds', '1793': 'seventeen ninety-three', '1515': 'fifteen fifteen', '1800s': 'eighteen hundreds', '1893': 'eighteen ninety-three'}   # years read aloud naturally; captions keep the digits
def say(x):
    for k, v in SPOKEN.items(): x = x.replace(k, v)
    return x
GAP = 0.06
SR = 22050
out = []; words = []; sents = []; t = 0.25
out.append(np.zeros(int(SR*0.25), np.int16))
for i, s in enumerate(S):
    fn = f"./s{i}.wav"
    if i in PAUSE_BEFORE: out.append(np.zeros(int(SR*PAUSE_BEFORE[i]), np.int16)); t += PAUSE_BEFORE[i]
    synth(say(s), fn)
    w = wave.open(fn); a = np.frombuffer(w.readframes(w.getnframes()), np.int16); w.close()
    # trim lead/trail silence
    env = np.abs(a.astype(float))
    idx = np.where(env > 600)[0]
    a = a[max(0, idx[0]-200): idx[-1]+800]
    dur = len(a)/SR
    # internal pauses -> align with commas
    fr = 256; e = np.array([np.sqrt(np.mean(a[k:k+fr].astype(float)**2)) for k in range(0, len(a)-fr, fr)])
    quiet = e < 250
    pauses = []; k = 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]: j += 1
            if (j-k)*fr/SR > 0.09 and k > 5 and j < len(quiet)-5: pauses.append(((k*fr)/SR, (j*fr)/SR))
            k = j
        else: k += 1
    clauses = [c.strip() for c in re.split(r"(?<=[,.?!])\s+", s) if c.strip()]
    if len(pauses) >= len(clauses)-1 and len(clauses) > 1:
        # pick the longest len(clauses)-1 pauses, in order
        pk = sorted(sorted(pauses, key=lambda p: p[0]-p[1])[:len(clauses)-1])
        bounds = [0.0] + [x for p in pk for x in p] + [dur]
        ranges = [(bounds[2*c], bounds[2*c+1]) for c in range(len(clauses))]
    else:
        L = [len(c) for c in clauses]; tot = sum(L); acc = 0; ranges = []
        for l in L: ranges.append((dur*acc/tot, dur*(acc+l)/tot)); acc += l
    for c, (r0, r1) in zip(clauses, ranges):
        ws = c.split(); wl = [len(re.sub(r"[^\wäöüß]", "", say(x)))+1.5 for x in ws]; tot = sum(wl); acc = 0
        for x, l in zip(ws, wl):
            words.append(dict(w=x, s=i, t0=t + r0 + (r1-r0)*acc/tot, t1=t + r0 + (r1-r0)*(acc+l)/tot)); acc += l
    sents.append(dict(i=i, t0=t, t1=t+dur, text=s))
    out.append(a); out.append(np.zeros(int(SR*GAP), np.int16)); t += dur + GAP
out.append(np.zeros(int(SR*0.6), np.int16))
v = np.concatenate(out)
w = wave.open("./voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes()); w.close()
json.dump(dict(words=words, sents=sents, total=len(v)/SR), open("./timing.json", "w"), ensure_ascii=False, indent=1)
for s in sents: print(f"{s['i']:2d} {s['t0']:6.2f}-{s['t1']:6.2f} {s['text']}")
print("total", len(v)/SR)
