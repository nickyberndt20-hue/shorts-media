"""Meme plan for this video (owner request 2026-12-10) — used by audio.py (meme SFX) and finalize.py (overlay).
Faces + which beat they fit: /home/claude/shorts-media/assets/memes/memes.py. Rules: PIPELINE.md 2e + 3.7b.
Entry: (time, face) or (time, face, duration, pos); pos 'left' (default, bottom-left), 'top', or 'center' (big punch, max 1 per video)."""
import scene as sc
wt = sc.wt
MEMES = [(wt(1, 'reason'), 'thinking'), (wt(3, 'ignoring'), 'doomer'), (wt(5, 'bro'), 'bigbrain'), (wt(7, 'kids'), 'stare'),
         (wt(8, 'anti'), 'angry'), (wt(10, 'right'), 'soy_shock', 0.8, 'center'), (wt(11, 'others'), 'bloomer')]   # e.g. [(wt(1, 2), 'brainlet'), (wt(5, 0), 'feels'), (wt(9, 0), 'soy_shock', 0.8, 'center'), (wt(10, 0), 'chad')]
