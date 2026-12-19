"""Meme plan: the gladiator lie. Jokes hit Hollywood and the paying boss; no meme on the "kill one" beat."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'right'),
    (wt(1, 'probably'), 'chad_roman', 1.4, 'left', 'GLADIATOR'),
    (wt(2, 'even'), 'wj_confused', 1.1, 'right'),
    (wt(2, 'stick') + 1.12, 'hist_aristocrat', 1.1, 'right', 'THE OWNER'),
    (wt(4, 'full'), 'rage_ceo_cry', 1.3, 'left', 'THE BOSS'),
    (wt(5, 'buy') - 0.1, 'smug', 1.0, 'right', 'THE OWNER'),
    (wt(5, 'buy') + 1.11, 'npc_group', 0.8, 'left', 'MOVIE FANS'),
    (wt(7, 0), 'soy_open', 0.8, 'center'),
    (wt(7, 0) + 1.21, 'wj_shrug', 1.4, 'right', 'HISTORIANS'),
]
GAGS = [
    (wt(2, 'stick') - 0.1, 'circle', 'stick', 0.85),
    (wt(2, 'stick') + 2.33, 'zoom', (820, 900)),
    (wt(8, 'painting') + 0.1, 'text', '🤡', 0.8, (850, 1080)),
]
PHOTOS = [(wt(8, 'hollywood') + 0.12, sc.st(9) - wt(8, 'hollywood') - 0.07, 'media/pollice_verso_1872.jpg', '1872 PAINTING')]
