"""Meme plan: Washington's teeth myth. Jokes hit the wooden-teeth myth, the hippo ivory and the wine stains.
No meme or gag between 9.8 s and 15.4 s: the enslaved-people beat (s5) stays serious (PIPELINE 2e)."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'his') + 0.05, 'hist_1700s', 1.3, 'right', 'THE PRESIDENT'),
    (wt(2, 'he') + 0.0, 'wj_sweat', 1.0, 'right', 'THE PRESIDENT'),
    (wt(3, 'hippo'), 'wj_doctor', 1.3, 'right', 'HIS DENTIST'),
    (wt(3, 'lead'), 'soy_disgust', 0.8, 'right'),
    (wt(7, 0), 'soy_shock', 0.75, 'center'),
    (wt(8, 'stains') + 0.1, 'tpl_heavily_drinking_wine', 1.3, 'left', 'THE PRESIDENT'),
]
GAGS = [
    (wt(1, 'wood'), 'text', '🤡', 0.8, (300, 1000)),
    (wt(2, 'left') + 0.02, 'circle', 'tooth', 0.6),
    (wt(8, 'grain'), 'zoom', (540, 820)),
]
PHOTOS = []   # Wikimedia Commons API answered too-busy / 429 this run: no archive image (2k allows skipping)
