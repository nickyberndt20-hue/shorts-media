"""Meme plan: the iron maiden myth. Nobody is ever shown inside the box."""
import scene as sc
wt = sc.wt
VERDICT = (wt(14, 0), sc.st(15) - wt(14, 0), 'chad', 'soy_cry')
MEMES = [
    (0.05, 'insane', 1.5, 'left'),
    (wt(1, 'isn'), 'cry_grad', 1.4, 'right'),
    (wt(2, 'still'), 'npc_group', 1.3, 'left', 'TOURISTS'),
    (wt(3, 'fact'), 'wj_think', 1.2, 'right'),
    (wt(4, 'writer'), 'hist_1700s', 2.0, 'left', 'THE WRITER'),
    (wt(5, 'zero'), 'wj_detective', 1.6, 'right', 'HISTORIAN'),
    (wt(6, 'not'), 'feels', 1.3, 'left'),
    (wt(7, 'actually'), 'hist_aristocrat', 1.8, 'right', '1800s GUY'),
    (wt(9, 'toured'), 'soy_tv', 1.5, 'left', 'VISITORS'),
    (wt(11, 0), 'soy_scream', 0.8, 'center'),
    (wt(12, 'fake'), 'wj_punch', 1.2, 'right'),
]
GAGS = [
    (wt(8, 'fake'), 'text', 'BRUH', 0.9, (270, 640)),
    (wt(8, 'furniture') - 0.15, 'circle', 'plant', 0.95),
    (wt(10, 'real'), 'zoom', (540, 860)),
    (wt(13, 'worse'), 'text', '🤡', 0.8, (190, 900)),
]
PHOTOS = [(wt(9, 'copy') + 0.1, 1.15, 'media/castle.jpg', 'NUREMBERG CASTLE, 1893 CATALOGUE')]
