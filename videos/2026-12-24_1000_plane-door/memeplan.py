"""Meme plan: plane-door myth. Jokes hit the movie hero, the 'everyone gets sucked out' film scene and the elephant tug of war."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.4, 'right'),
    (wt(1, 'up'), 'buff', 1.3, 'right', 'MOVIE HERO'),
    (wt(2, 'in'), 'soy_tv', 1.3, 'left', 'MOVIE FANS'),
    (wt(3, 'hard'), 'smug', 1.0, 'left'),
    (wt(5, 'to'), 'chad_chin', 1.2, 'left', 'ENGINEERS'),
    (wt(6, 'hero'), 'wj_gymjaks_buffwojak2', 1.1, 'right', 'MOVIE HERO'),
    (wt(7, 0), 'soy_shock', 0.75, 'center'),
    (wt(8, 'elephants'), 'cry_buff', 1.2, 'right', 'MOVIE HERO'),
]
GAGS = [
    (wt(2, 'sucked'), 'text', '💀', 0.8, (300, 1000)),
    (wt(4, 'bigger') + 0.05, 'circle', 'inner', 0.6),
    (wt(5, 'inward'), 'zoom', (540, 820)),
]
PHOTOS = []   # physics video: no archive image
