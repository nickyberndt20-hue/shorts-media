"""Meme plan: knights were never craned onto horses. Jokes hit the 1944 film crane and the 'they could barely move' myth; the knight, the movie makers and the armor expert are the story cast."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'smirk', 1.4, 'left'),
    (wt(1, 'knight'), 'hist_knight_armor', 2.0, 'left', 'KNIGHT'),
    (4.85, 'boomer', 1.4, 'left', 'MOVIE MAKERS'),
    (wt(2, 'against'), 'cry_glasses', 1.35, 'right', 'ARMOR EXPERT'),
    (wt(4, 'knights'), 'npc', 1.2, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'run'), 'hist_knight', 1.15, 'right', 'KNIGHT'),
    (sc.T_UP, 'lion', 0.68, 'right'),
]
GAGS = [
    (3.6, 'circle', 'knight', 0.9),
    (wt(3, 'real') + 1.5, 'text', "THAT'S IT?", 0.9, (760, 1000)),
    (wt(6, 'alone') + 0.27, 'zoom', (560, 1000)),
]
PHOTOS = [(wt(3, 'real'), 1.4, 'media/armor_1548_met.jpg', 'REAL ARMOR, 1548')]
