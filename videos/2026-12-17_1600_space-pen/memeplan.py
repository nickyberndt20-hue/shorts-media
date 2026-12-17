"""Meme plan: the space pen myth. Jokes hit the myth and the pencil price."""
import scene as sc
wt = sc.wt
VERDICT = (wt(15, 0), sc.st(16) - wt(15, 0), 'chad', 'brainlet')
MEMES = [
    (0.05, 'insane', 1.5, 'left'),
    (wt(1, 'millions'), 'npc_alert', 1.4, 'right'),
    (wt(1, 'used'), 'smirk', 1.1, 'left'),
    (wt(3, 'your'), 'boomer', 1.7, 'right', 'YOUR UNCLE'),
    (wt(4, 'used'), 'astronaut', 1.6, 'left', 'NASA 1965'),
    (wt(5, 'dollars'), 'rage_charts', 1.5, 'right'),
    (wt(6, 'month'), 'soy_tantrum', 1.2, 'left', 'TAXPAYERS'),
    (wt(8, 'float'), 'wj_bigeyes', 1.3, 'right'),
    (wt(9, 'pencils'), 'wj_nervous', 1.1, 'left'),
    (wt(11, 0), 'soy_gape', 0.8, 'center'),
    (wt(12, 'maker'), 'big_chair', 1.6, 'left', 'PEN MAKER'),
    (wt(14, 'they'), 'zoomer_smug', 1.4, 'right'),
]
GAGS = [
    (wt(5, 'paid'), 'circle', 'pencil', 0.95),
    (wt(6, 'bro') + 0.1, 'text', 'BRO???', 0.9, (300, 430)),
    (wt(10, 'pen') - 0.5, 'zoom', (560, 800)),
    (wt(13, 'under'), 'text', '💀', 0.8, (190, 900)),
]
PHOTOS = [(wt(13, 'just'), wt(13, 'under') - wt(13, 'just') - 0.05, 'media/launch.jpg', 'NASA, APOLLO 7, 1968')]
