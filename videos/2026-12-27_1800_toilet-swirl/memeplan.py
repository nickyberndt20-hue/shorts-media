"""Meme plan: toilets flushing backwards in Australia. Jokes hit the TV fans, the overthinking 'Earth's spin' excuse and the plumber who knew."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'smirk', 1.4, 'left'),
    (wt(1, 'australia'), 'craig', 1.6, 'left', 'AUSSIE PLUMBER'),
    (wt(2, 'cartoon'), 'soy_tv', 1.6, 'right', 'TV FANS'),
    (wt(3, 'spin'), 'rage_bigbrain', 1.4, 'left'),
    (wt(4, 'twists'), 'brainlet_think', 1.2, 'right', 'MYTH FANS'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'small'), 'chad_grin', 1.2, 'left'),
    (wt(7, 'angle'), 'wj_toldyou', 1.6, 'right', 'AUSSIE PLUMBER'),
]
GAGS = [
    (wt(1, 'backwards'), 'circle', 'south', 0.9),
    (wt(4, 'toilet'), 'text', 'BRO???', 0.7, (300, 1000)),
    (wt(6, 'small'), 'zoom', (540, 900)),
    (wt(7, 'swirl'), 'text', '💀', 0.6, (300, 1000)),
]
PHOTOS = []   # physics video: no archive image
