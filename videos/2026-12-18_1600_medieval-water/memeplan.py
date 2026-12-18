"""Meme plan: the medieval water myth. Jokes hit the myth and the beer, not the people."""
import scene as sc
wt = sc.wt
VERDICT = (wt(13, 0), sc.st(14) - wt(13, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'brainlet', 1.5, 'left'),
    (wt(1, 'free'), 'wj_bigeyes', 1.4, 'left'),
    (wt(2, 'but') + 0.1, 'wj_tired', 1.2, 'right', 'YOUR SCHOOL'),
    (wt(2, 'everyone'), 'soy_crowd', 1.2, 'left'),
    (wt(4, 'laid'), 'craig', 1.5, 'left', 'PIPE GUY'),
    (wt(5, 'schoolbook'), 'hist_monk', 1.8, 'right', 'THE TEACHER'),
    (wt(6, 'water'), 'wj_shrug', 1.0, 'left'),
    (wt(8, 'spoil'), 'grug_brainlet', 1.1, 'left', 'DUMB GUY'),
    (wt(8, 'paid'), 'hist_guard', 1.3, 'right', 'CITY GUARD'),
    (wt(10, 0), 'soy_open', 0.8, 'center'),
    (wt(11, 'they'), 'boomer', 1.3, 'left'),
    (wt(12, 'knew'), 'bigbrain', 1.5, 'right'),
]
GAGS = [
    (wt(4, 'pipes') + 0.05, 'circle', 'pipe', wt(4, 'clean') - wt(4, 'pipes') - 0.1),
    (wt(7, 0) + 0.15, 'text', 'BRUH', 0.8, (780, 620)),
    (wt(9, 'needed'), 'zoom', (540, 800)),
    (wt(2, 'drank'), 'text', '💀', 0.7, (820, 620)),
]
PHOTOS = [(wt(5, 'thousand') - 0.05, 1.45, 'media/well_1030.jpg', 'REAL ART, C. 1030')]
