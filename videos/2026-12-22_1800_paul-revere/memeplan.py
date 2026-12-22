"""Meme plan: Paul Revere myth. Jokes hit the poem, the secret warning and the patrol stop."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.4, 'left'),
    (wt(1, 'never') + 0.05, 'hist_1700s', 1.9, 'right', 'THE RIDER'),
    (wt(3, 'colonists') + 0.05, 'thinking', 1.2, 'left'),
    (sc.st(4) + 0.05, 'wj_sweat', 1.0, 'right', 'THE RIDER'),
    (wt(5, 'poem') + 0.05, 'hist_renaissance', 1.4, 'left', 'THE POET'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (wt(7, 'patrol') + 0.05, 'hist_guard', 1.1, 'left', 'BRITISH PATROL'),
    (wt(8, 'another') + 0.05, 'bloomer', 1.0, 'right'),
]
GAGS = [
    (wt(4, 'regulars'), 'text', '🤫', 0.8, (790, 1060)),
    (wt(5, 'concord'), 'zoom', (540, 800)),
    (wt(8, 'concord') + 0.23, 'circle', 'bridge', 0.55),
]
PHOTOS = [(wt(2, 'poem'), 1.75, 'media/revere_poem_1861.jpg', 'THE POEM, 1861')]
