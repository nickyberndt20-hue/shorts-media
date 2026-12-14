"""Meme plan for this video (owner request 2026-12-10) — used by audio.py (meme SFX) and finalize.py (overlay).
Faces + which beat they fit: /home/claude/shorts-media/assets/memes/memes.py. Rules: PIPELINE.md 2e + 3.7b.
Entry: (time, face) or (time, face, duration, pos[, name tag]); pos 'left' (default), 'right', 'top', 'topright' or 'center' (big punch, max 2).
Faces: the 21 classics + ~120 library wojaks (assets/memes/lib/lib.json). Story character: (t, 'wj_doctor', 2.4, 'right', '1890 DOCTOR')."""
import scene as sc
wt = sc.wt
# Signature ending (owner request 2026-12-12, PIPELINE.md 2f): Wojak verdict card on the "Chad move or soyjak move?" sentence.
# (start, duration, left face, right face[, (left label, right label)]) — usually (wt(<verdict sentence>, 0), 2.2, 'chad', 'soy_shock')
VERDICT = None
MEMES = []   # e.g. [(wt(1, 2), 'brainlet'), (wt(5, 0), 'feels'), (wt(9, 0), 'soy_shock', 0.8, 'center'), (wt(10, 0), 'chad')]
# Comedy gags (owner request 2026-12-14, PIPELINE.md 2e + assets/memes/gags.py): 3-4 per video, between the memes.
#   (t, 'circle', '<anchor>' or (x, y)) red circle + arrow · (t, 'zoom', (x, y)) dramatic snap zoom · (t, 'text', 'BRUH' / '💀' / '😭' / '🤡')
GAGS = []   # e.g. [(wt(3, 'tiny'), 'circle', 'ball'), (wt(7, 'bro'), 'text', 'BRUH'), (wt(9, 'right'), 'zoom', (540, 900))]
# Real historical images (PIPELINE.md 2k): public-domain photos / old ads only, sources in sources.md
#   (t, duration, 'media/<file>.jpg', '1898 AD'[, (x, y)])
PHOTOS = []
