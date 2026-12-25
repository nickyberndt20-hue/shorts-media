"""Meme plan: Edison didn't invent the light bulb. Jokes hit the school myth, the 'he stole it' guess and the sue-then-partner twist.
Archive photo only if media/edison_patent_1880.jpg exists (Wikimedia API answered 429 on 2026-12-25, so none)."""
import os
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'cry_grad', 1.4, 'left'),
    (wt(1, 'edison'), 'hist_aristocrat', 1.5, 'right', 'US INVENTOR'),
    (wt(2, 'before'), 'smirk', 1.1, 'left'),
    (wt(3, 'joseph'), 'hist_oldman', 1.4, 'left', 'UK INVENTOR'),
    (wt(3, 'glowed'), 'bloomer', 1.0, 'right'),
    (wt(4, 'stole'), 'scheme', 1.0, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'tested'), 'char_oomers_oomersweating', 1.2, 'left'),
    (wt(7, 'sued'), 'angry', 1.2, 'left'),
]
GAGS = [
    (wt(2, 'had'), 'circle', 'first', 0.6),
    (wt(6, 'last'), 'zoom', (540, 820)),
    (wt(7, 'partners'), 'text', 'BRO???', 0.5, (760, 1000)),
]
_P = 'media/edison_patent_1880.jpg'
PHOTOS = [(wt(7, 'sued'), 1.4, 'media/edison_patent_1880.jpg', '1880 PATENT')] if os.path.exists(_P) else []
