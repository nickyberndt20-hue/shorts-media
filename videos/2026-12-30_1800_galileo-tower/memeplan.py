"""Meme plan: Galileo's Pisa drop probably never happened; a Dutch engineer did the real drop test in 1586. Cast: his student, the Dutch engineer."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'brainlet', 1.4, 'left'),
    (wt(1, 'he'), 'stare', 0.9, 'right'),
    (wt(2, 'own'), 'hist_renaissance', 2.2, 'right', 'HIS STUDENT'),
    (wt(3, 'wrote'), 'wj_detective', 1.3, 'left'),
    (wt(4, 'nobody'), 'npc', 1.3, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'dutch'), 'grug_chad', 2.2, 'left', 'DUTCH ENGINEER'),
    (wt(6, '1586'), 'chad_grin', 1.3, 'right'),
]
GAGS = [
    (wt(2, 'decades'), 'circle', 'paper', 0.9),
    (wt(7, 'ten'), 'text', 'BRO???', 0.8, (760, 1000)),
    (sc.T_LAND, 'zoom', (600, 1000)),
]
PHOTOS = [(wt(1, 'dropped'), 1.6, 'media/pisa_tower_photochrom_1890s.jpg', 'PISA, 1890s')]
