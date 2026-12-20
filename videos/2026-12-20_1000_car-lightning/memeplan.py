"""Meme plan: lightning vs. the rubber-tire myth. Jokes hit the myth, never real victims."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.4, 'left'),
    (wt(1, 'family') + 0.05, 'wj_driving', 1.3, 'left', 'THE DAD'),
    (wt(2, 0) + 0.1, 'boomer', 1.2, 'left', 'YOUR UNCLE'),
    (wt(3, 'jumped'), 'wj_bigeyes', 1.1, 'right'),
    (wt(4, 0) + 0.1, 'brainlet_drool', 1.0, 'right', 'TIRE FANS'),
    (wt(5, 0) + 0.15, 'wj_nervous', 1.1, 'right', 'THE DAD'),
    (wt(6, 0), 'soy_waow', 0.75, 'center'),
    (wt(7, 'metal') + 0.1, 'chad_side', 1.3, 'left', 'METAL SHELL'),
    (wt(8, 'shut') + 0.1, 'bloomer_proud', 1.2, 'left'),
]
GAGS = [
    (wt(2, 'rubber') + 0.35, 'circle', 'tire', 0.8),
    (sc.T_BLAST + 0.1, 'text', 'BRUH', 0.75, (780, 1060)),
    (wt(8, 'touch') - 0.1, 'zoom', (620, 1000)),
]
PHOTOS = []
