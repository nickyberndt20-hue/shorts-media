"""Meme plan: Vikings beat Columbus to America. Jokes hit the schoolbook credit and the 'just legends' excuse; the Vikings and the digger are the story cast."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'smug', 1.4, 'left'),
    (wt(1, '470'), 'hist_soldier', 1.5, 'left', 'VIKINGS'),
    (wt(2, 'schoolbooks'), 'cry_grad', 1.8, 'right', 'STUDENTS'),
    (wt(3, 'houses'), 'wj_detective', 1.6, 'left', 'DIGGER'),
    (wt(4, 'old'), 'npc', 1.3, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'metal'), 'grug_chad', 1.3, 'left'),
    (sc.T_DATE, 'wj_toldyou', 1.5, 'right', 'VIKINGS'),
]
GAGS = [
    (wt(2, 'columbus'), 'circle', 'toy', 0.9),
    (wt(3, 'viking'), 'text', '💀', 0.6, (760, 1000)),
    (wt(4, 'legends'), 'text', '🤡', 0.6, (300, 1000)),
    (wt(4, 'viking'), 'zoom', (540, 900)),
]
PHOTOS = [(wt(1, 'vikings'), 1.6, 'media/vinland_arbo_1889.jpg', 'LEIF ERIKSON, 1889 PAINTING')]
