"""Meme plan: Newton's apple myth. Jokes hit the cartoon bonk, the 'gravity on the spot' myth and old Newton hyping his own story.
No meme or gag during s3 (the plague beat stays serious, PIPELINE 2e)."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'never'), 'hist_renaissance', 1.2, 'right', 'YOUNG NEWTON'),
    (wt(2, 'newton'), 'wj_toldyou', 1.3, 'left', 'NEWTON'),
    (wt(4, 'the'), 'thinking', 1.1, 'right'),
    (wt(5, 'does'), 'bigbrain', 1.1, 'right'),
    (wt(6, 'gravity'), 'lion', 1.1, 'left'),
    (wt(7, 0), 'soy_shock', 0.75, 'center'),
]
GAGS = [
    (wt(2, 'bonk'), 'text', 'BONK', 0.8, (760, 1000)),
    (wt(4, 'apple') + 0.02, 'circle', 'apple', 0.6),
    (wt(5, 'down'), 'zoom', (440, 900)),
]
PHOTOS = [(wt(8, 'theory'), wt(8, 'years') + 0.25 - wt(8, 'theory'), 'media/newton_1689.jpg', 'NEWTON, 1689 PORTRAIT')]
