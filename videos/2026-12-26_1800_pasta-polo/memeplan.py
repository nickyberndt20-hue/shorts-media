"""Meme plan: Marco Polo pasta myth. Jokes hit the 1929 magazine, its made-up sailor called Spaghetti and the myth fans."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'marco'), 'hist_aristocrat', 2.0, 'right', 'VENICE TRADER'),
    (wt(2, 'magazine'), 'rage_boardroom', 2.2, 'right', 'PASTA MAGAZINE'),
    (wt(3, 'sailor'), 'hist_pirate', 2.0, 'left', 'FAKE SAILOR'),
    (wt(4, 'had') + 0.03, 'npc_basic', 1.3, 'left', 'MYTH FANS'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'sicily'), 'chad_grin', 1.1, 'right'),
    (wt(7, 'magazine'), 'rage_grin', 1.4, 'left', 'PASTA MAGAZINE'),
]
GAGS = [
    (wt(1, 'pasta'), 'circle', 'crate', 0.6),
    (wt(2, '1929'), 'text', '🤡', 0.8, (760, 1000)),
    (wt(7, 'american'), 'zoom', (620, 880)),
]
PHOTOS = [(wt(6, 'over'), sc.en(6) + 0.05 - wt(6, 'over'), 'media/spaghetti_eaters_1760.jpg', 'SPAGHETTI EATERS, ITALY 1760s')]
