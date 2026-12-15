"""Meme plan: Santa's suit."""
import scene as sc
wt = sc.wt
VERDICT = (wt(14, 0), sc.st(15) - wt(14, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.6, 'left'),
    (wt(2, 'internet'), 'soy_point', 2.0, 'right', 'THE INTERNET'),
    (wt(4, 'bro'), 'brainlet_drool', 1.6, 'left'),
    (wt(5, 'those'), 'wj_detective', 1.6, 'right'),
    (wt(7, 'american'), 'hist_oldman', 2.2, 'left', 'THE ARTIST'),
    (wt(9, 'cozy'), 'bloomer', 1.3, 'right'),
    (wt(10, 'right'), 'soy_shock', 0.8, 'center'),
    (wt(11, 'stars'), 'lion', 1.5, 'left'),
    (wt(12, 'enemy'), 'wj_laughing', 1.5, 'left'),
    (wt(13, 'same'), 'chad_side', 1.7, 'left', 'THE ARTIST'),
]
GAGS = [
    (wt(4, 'soda'), 'text', 'BRUH', 1.0, (800, 620)),
    (wt(9, 'picture'), 'zoom', (540, 800)),
    (wt(12, 'puppet'), 'circle', 'puppet', 1.2),
    (wt(2, 'soda') + 0.3, 'text', '🤡', 1.0, (860, 620)),
]
PHOTOS = [
    (wt(6, 'this'), 1.95, 'media/puck1902.jpg', 'REAL 1902 COVER'),
    (wt(13, 'artist') + 0.35, 1.45, 'media/nast1881.jpg', 'SAME ARTIST, 1881'),
]
