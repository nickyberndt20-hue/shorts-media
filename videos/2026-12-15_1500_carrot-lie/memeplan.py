"""Meme plan: the carrot lie."""
import scene as sc
wt = sc.wt
VERDICT = (wt(14, 0), sc.st(15) - wt(14, 0), 'chad', 'soy_cry')
MEMES = [
    (0.05, 'insane', 1.5, 'left'),
    (wt(1, 'war'), 'wj_bigeyes', 1.3, 'right'),
    (wt(3, 'guess'), 'wj_think', 1.6, 'left', 'YOU'),
    (wt(5, 'government'), 'boomer', 2.0, 'left', 'GOVERNMENT'),
    (wt(6, 'vegetable'), 'brainlet_clap', 1.4, 'left'),
    (wt(7, 'carrots'), 'npc_group', 2.0, 'left', 'EVERYONE'),
    (wt(9, 'right'), 'soy_shock', 0.8, 'center'),
    (wt(10, 'secret'), 'big_chess', 1.7, 'left'),
    (wt(11, 'enemy'), 'npc_eyebrow', 1.4, 'right'),
    (wt(12, 'grandma'), 'wj_old', 1.5, 'left', 'GRANDMA'),
]
GAGS = [
    (wt(6, 'vegetable') + 0.25, 'circle', 'medal', 1.2),
    (wt(8, 'eyes'), 'zoom', (540, 820)),
    (wt(2, 'dark'), 'text', 'HOW???', 0.8, (760, 640)),
]
PHOTOS = [
    (wt(7, 'posters') + 0.25, 1.75, 'media/night.jpg', 'REAL WW2 POSTER'),
    (wt(12, 0), 1.25, 'media/doctor.jpg', 'MEET DOCTOR CARROT'),
]
