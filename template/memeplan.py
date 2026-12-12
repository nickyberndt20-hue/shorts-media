"""Meme plan for this video (owner request 2026-12-10) — used by audio.py (meme SFX) and finalize.py (overlay).
Faces + which beat they fit: /home/claude/shorts-media/assets/memes/memes.py. Rules: PIPELINE.md 2e + 3.7b.
Entry: (time, face) or (time, face, duration, pos); pos 'left' (default), 'right', 'top', 'topright', or 'center' (big punch, max 2 per video).
Meme flood (owner request 2026-12-12): 10-14 memes, first one inside 1.5 s, alternate left/right, faces max 2x (2nd time as <face>_flip / <face>_fried)."""
import scene as sc
wt = sc.wt
MEMES = []   # e.g. [(wt(0, 1), 'npc'), (wt(1, 2), 'brainlet', 1.3, 'right'), (wt(2, 0), 'thinking'), (wt(3, 0), 'stare_flip', 1.3, 'right'),
             #       (wt(5, 0), 'feels'), (wt(6, 1), 'cope', 1.3, 'right'), (wt(8, 0), 'soy_shock', 0.8, 'center'), (wt(9, 0), 'chad', 1.3, 'right'),
             #       (wt(10, 0), 'smug'), (wt(11, 2), 'insane_fried', 0.8, 'center'), (wt(12, 0), 'bloomer', 1.3, 'right'), (wt(13, 0), 'chad_flip', 1.3, 'topright')]
