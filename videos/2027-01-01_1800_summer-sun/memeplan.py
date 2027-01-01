"""Meme plan: Earth is closest to the Sun in early January, in northern winter; textbooks drew a stretched oval; the gap is only ~3 %;
the tilt makes the seasons. Cast: the textbook, a student."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.3, 'left'),
    (wt(1, 'closest'), 'thinking', 1.1, 'left'),
    (wt(2, 'up'), 'doomer', 1.2, 'right'),
    (wt(3, 'textbooks'), 'fant_harpy_s_nest_teacher', 2.0, 'left', 'THE TEXTBOOK'),
    (wt(4, 'so'), 'cry_grad', 1.5, 'right', 'A STUDENT'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'only'), 'wj_toldyou', 1.0, 'left'),
    (wt(7, 'tilt'), 'bigbrain', 1.2, 'right'),
]
GAGS = [
    (wt(3, 'oval'), 'circle', 'oval', 0.9),
    (wt(6, 'farthest'), 'text', 'BRO???', 0.7, (540, 1000)),
    (wt(7, 'leans'), 'zoom', (560, 820)),
]
PHOTOS = []
