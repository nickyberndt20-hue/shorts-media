"""Meme plan: falling penny myth. Jokes hit the internet's bullet claim, the nervous pedestrian and the 'deadlier' guess."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'penny') + 0.05, 'wj_nervous', 1.9, 'right', 'PEDESTRIAN'),
    (wt(2, 'internet') + 0.05, 'npc_computernpc', 1.3, 'left', 'THE INTERNET'),
    (wt(3, 'super') + 0.05, 'bigbrain', 1.0, 'right'),
    (wt(4, 'back') + 0.05, 'wj_confused', 1.0, 'left'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (wt(7, 'feet') + 0.05, 'wj_shrug', 1.2, 'right', 'PEDESTRIAN'),
    (wt(8, 0) + 0.05, 'wj_toldyou', 1.1, 'left'),
]
GAGS = [
    (wt(2, 'bullet') + 0.15, 'text', '💀', 0.8, (790, 1060)),
    (wt(5, 'taller'), 'zoom', (540, 700)),
    (wt(8, 'forehead'), 'circle', 'head', 0.4),
]
PHOTOS = []
