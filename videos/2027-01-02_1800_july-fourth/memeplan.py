"""Meme plan: Congress approved the Declaration's words on July 4, 1776; most delegates signed the parchment on August 2; some later, two never.
Cast: the founders, Congress."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
P0 = sc.st(4) + 0.05; PD = 1.4
MEMES = [
    (0.05, 'brainlet', 1.3, 'left'),
    (wt(1, 'nobody'), 'wj_sweat', 1.1, 'right'),
    (wt(2, 'founders'), 'hist_1700s', 2.1, 'left', 'THE FOUNDERS'),
    (wt(3, 'congress'), 'hist_aristocrat', 1.9, 'right', 'CONGRESS'),
    (wt(4, 'august') + 0.1, 'wj_detective', 1.0, 'right'),
    (wt(5, 'everyone'), 'npc', 0.9, 'left'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (wt(7, 'two'), 'feels', 1.3, 'left'),
]
GAGS = [
    (wt(1, 'that'), 'circle', 'sig', 0.9),
    (wt(3, 'words'), 'zoom', (540, 900)),
    (wt(7, 'later'), 'text', 'BRUH', 0.7, (540, 1000)),
]
PHOTOS = [(P0, PD, '/home/claude/shorts-media/media/declaration_facsimile_1903.jpg', '1903 FACSIMILE')]
