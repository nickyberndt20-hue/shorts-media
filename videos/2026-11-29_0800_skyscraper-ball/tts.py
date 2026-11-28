import json, subprocess, wave, numpy as np, re, sys
S = [
 "This giant ball is the only reason people at the top of this tower don't throw up.",
 "If you build a skyscraper this tall, the wind makes it sway like a tree.",
 "The top moves back and forth, and people up there literally get seasick.",
 "The old fix? Just make it stiffer. More steel. More concrete.",
 "Problem solved? Not really.",
 "That's insanely heavy, insanely expensive, and it still wobbles.",
 "So engineers did something wild.",
 "They hung a six hundred and sixty ton steel ball near the top.",
 "When the tower leans left, the ball swings right. It fights every move.",
 "Wait. A ball that heavy, swinging freely? That sounds dangerous.",
 "Exactly. So it's held by giant shock absorbers that soak up the energy.",
 "The sway drops a lot, and nobody up there feels sick anymore.",
 "And in one tower in Taipei, you can actually go and see it.",
 "So next time you're up high, there might be a giant ball swinging right above you.",
]
GAP = 0.12
SR = 22050
out = []; words = []; sents = []; t = 0.25
out.append(np.zeros(int(SR*0.25), np.int16))
for i, s in enumerate(S):
    fn = f"/home/claude/work_tower/s{i}.wav"
    subprocess.run(["python3","-m","piper","-m","/home/claude/tts/en_US-ryan-high.onnx","-f",fn,
                    "--length-scale","0.86","--sentence-silence","0"], input=s.encode(), check=True, capture_output=True)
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
        ws = c.split(); wl = [len(re.sub(r"[^\wäöüß]", "", x))+1.5 for x in ws]; tot = sum(wl); acc = 0
        for x, l in zip(ws, wl):
            words.append(dict(w=x, s=i, t0=t + r0 + (r1-r0)*acc/tot, t1=t + r0 + (r1-r0)*(acc+l)/tot)); acc += l
    sents.append(dict(i=i, t0=t, t1=t+dur, text=s))
    out.append(a); out.append(np.zeros(int(SR*GAP), np.int16)); t += dur + GAP
out.append(np.zeros(int(SR*0.6), np.int16))
v = np.concatenate(out)
w = wave.open("/home/claude/work_tower/voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes()); w.close()
json.dump(dict(words=words, sents=sents, total=len(v)/SR), open("/home/claude/work_tower/timing.json", "w"), ensure_ascii=False, indent=1)
for s in sents: print(f"{s['i']:2d} {s['t0']:6.2f}-{s['t1']:6.2f} {s['text']}")
print("total", len(v)/SR)
