"""Meme plan: Einstein never failed math. Jokes hit the newspaper and the myth believers."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'brainlet', 1.4, 'left'),
    (wt(1, 'crushed') + 0.05, 'bigbrain', 1.0, 'right'),
    (wt(2, 'newspaper') + 0.1, 'soy_soyjakangry', 1.2, 'right', 'THE COLUMN'),
    (wt(3, 'einstein') + 0.1, 'wj_laughing', 1.0, 'left'),
    (wt(3, 'calculus') + 0.1, 'big_cube', 1.0, 'right', 'TEEN GENIUS'),
    (wt(4, 'sixteen') + 0.1, 'wj_think', 0.9, 'left'),
    (wt(5, 0) + 0.1, 'npc_eyebrow', 1.0, 'right', 'MYTH FANS'),
    (wt(6, 0), 'soy_scream', 0.75, 'center'),
    (wt(7, 'sank') - 0.1, 'feels', 1.0, 'left', 'TEEN GENIUS'),
    (wt(8, 'too') - 0.1, 'wj_shrug', 0.8, 'right'),
]
GAGS = [
    (wt(2, 'flunked') + 0.15, 'circle', 'grade', 0.75),
    (wt(4, 'failed') + 0.1, 'text', 'BRUH', 0.8, (790, 1060)),
    (wt(8, 'two') - 0.05, 'zoom', (540, 900)),
]
PHOTOS = [(wt(7, 'his') + 0.02, wt(7, 'languages') - wt(7, 'his') + 0.12, 'media/einstein_matura_1896_crop.jpg', '1896: 6 = BEST', (540, 700))]
