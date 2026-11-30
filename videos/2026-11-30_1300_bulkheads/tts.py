import json, subprocess, wave, numpy as np, re, sys, os
VOICE = os.environ.get("PIPER_VOICE", os.path.expanduser("~/tts/en_US-ryan-high.onnx"))
S = [
 "One hole in the hull, and a ship this big should sink. Here's why it doesn't.",
 "Water rushes in below the waterline, and an open hull fills up end to end.",
 "Too much water inside, and the ship runs out of buoyancy.",
 "The fix? Steel walls across the hull, called watertight bulkheads.",
 "Now a hole floods just one compartment, and the rest keep the ship afloat.",
 "Problem solved? Not even close.",
 "If those walls stop too low, the flooded end sinks deeper, and water spills over the top.",
 "One compartment after another, like an ice cube tray. That's part of how the Titanic sank.",
 "So engineers did something simple.",
 "They sealed the top, with walls that reach a watertight deck high above the waterline.",
 "Wait. Then the crew can't get through, right?",
 "Nope. The walls have watertight doors, and the bridge can close them all at once.",
 "Shut them, and every compartment becomes its own sealed box.",
 "Now you'll notice those heavy doors on every ship.",
]
GAP = 0.12
SR = 22050
out = []; words = []; sents = []; t = 0.25
out.append(np.zeros(int(SR*0.25), np.int16))
for i, s in enumerate(S):
    fn = f"./s{i}.wav"
    subprocess.run(["python3","-m","piper","-m",VOICE,"-f",fn,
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
w = wave.open("./voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes()); w.close()
json.dump(dict(words=words, sents=sents, total=len(v)/SR), open("./timing.json", "w"), ensure_ascii=False, indent=1)
for s in sents: print(f"{s['i']:2d} {s['t0']:6.2f}-{s['t1']:6.2f} {s['text']}")
print("total", len(v)/SR)
