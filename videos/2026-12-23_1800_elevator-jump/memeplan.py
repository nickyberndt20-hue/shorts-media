"""Meme plan: falling-elevator jump myth. Jokes hit the movie hero, the ceiling bonk and the 'doomed' fake-out."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.4, 'left'),
    (wt(1, 'jumping'), 'chad_grin', 1.4, 'right', 'MOVIE HERO'),
    (wt(2, 'from'), 'wj_sweat', 1.2, 'right', 'THE RIDER'),
    (wt(4, 'ceiling'), 'brainlet_bonk', 1.0, 'left'),
    (wt(5, 'so'), 'doomer', 1.1, 'right', 'THE RIDER'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (wt(7, 'several'), 'bigbrain', 1.1, 'left'),
    (wt(8, 'snap'), 'craig', 1.0, 'left', 'ENGINEERS'),
]
GAGS = [
    (wt(2, 'highway'), 'text', '💀', 0.8, (300, 1000)),
    (wt(3, 'jogging'), 'zoom', (540, 760)),
    (wt(8, 'grab') + 0.15, 'circle', 'brake', 0.55),
]
PHOTOS = []   # physics video: no archive image
