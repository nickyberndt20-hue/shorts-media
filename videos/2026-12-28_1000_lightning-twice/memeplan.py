"""Meme plan: lightning strikes the same place twice. Jokes hit the old saying, the hiker who trusts it and the tower that keeps getting zapped."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'twenty'), 'insane', 1.3, 'right'),
    (wt(2, 'never'), 'wj_old', 2.2, 'left', 'GRANDPA'),
    (wt(3, 'spot'), 'bloomer_hike', 1.5, 'right', 'HIKER'),
    (wt(4, 0), 'soy_shock', 0.75, 'center'),
    (wt(5, 'tall'), 'chad_grin', 1.3, 'left'),
    (wt(6, 'same'), 'bigbrain', 1.3, 'right'),
    (wt(7, 'thunder'), 'wj_sweat', 1.5, 'left', 'HIKER'),
]
GAGS = [
    (wt(1, 'hit'), 'circle', 'top', 0.9),
    (wt(3, 'safe'), 'text', 'BRO???', 0.7, (300, 1000)),
    (wt(5, 'lonely'), 'text', '💀', 0.6, (760, 1000)),
    (wt(6, 'again'), 'zoom', (540, 600)),
]
PHOTOS = []   # physics video: no archive image
