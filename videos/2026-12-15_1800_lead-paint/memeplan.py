"""Meme plan: lead paint + the coloring book. No memes on the 1904 'harming children' sentence (2e)."""
import scene as sc
wt = sc.wt
VERDICT = (wt(14, 0), sc.st(15) - wt(14, 0), 'chad', 'brainlet')
MEMES = [
    (0.05, 'smirk', 1.6, 'left'),
    (wt(1, 'coloring'), 'soy_gape', 1.3, 'right'),
    (wt(5, 'not'), 'feels', 1.4, 'left'),
    (wt(6, 'cute'), 'rage_boardroom', 1.9, 'left', 'THE COMPANY'),
    (wt(7, 'showed'), 'soy_wave', 1.5, 'left', 'PARENTS'),
    (wt(8, 'helps'), 'rage_grin', 1.5, 'right'),
    (wt(9, 'lessons'), 'brainlet_windup', 1.3, 'right'),
    (wt(11, 0), 'soy_shock', 0.8, 'center'),
    (wt(12, '1978'), 'rage_ceo_cry', 1.6, 'left', 'THE COMPANY'),
    (wt(13, 'still'), 'wj_detective', 1.6, 'right', 'INSPECTOR'),
]
GAGS = [
    (wt(6, 'boy') + 0.05, 'circle', (565, 470), 0.95),
    (wt(9, 'swimming'), 'text', 'BRO???', 1.0, (790, 640)),
    (wt(10, 'after'), 'zoom', (540, 800)),
    (wt(8, 'health'), 'text', '🤡', 0.8, (890, 1130)),
]
PHOTOS = [
    (wt(6, 'cute'), 1.5, 'media/boy1907.jpg', 'THE REAL BOY, 1907'),
    (wt(8, 'said'), 1.6, 'media/ad1923c.jpg', 'REAL 1923 AD'),
]
