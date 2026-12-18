"""Meme plan: the Santa hotline legend. Jokes hit the legend and the military, never the kid."""
import scene as sc
wt = sc.wt
VERDICT = (wt(13, 0), sc.st(14) - wt(13, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.5, 'left'),
    (wt(1, 'war'), 'wj_nervous', 1.3, 'right'),
    (wt(2, 'phones'), 'soy_crazy', 1.4, 'left', 'THE LEGEND'),
    (wt(3, 'printed'), 'wj_facepalm', 1.4, 'right'),
    (wt(5, 'watched'), 'boomer', 1.6, 'left', 'THE COLONEL'),
    (wt(6, 'weeks'), 'wj_confused', 1.2, 'right'),
    (wt(7, 'kid'), 'npc_angry', 1.4, 'left', 'MYTH FANS'),
    (wt(8, 'crew'), 'wj_laughing', 1.6, 'right', 'THE CREW'),
    (wt(10, 0), 'soy_open', 0.8, 'center'),
    (wt(11, 'press'), 'big_chess', 1.5, 'left', 'THE COLONEL'),
    (wt(12, 'still'), 'bloomer_proud', 1.5, 'right'),
]
GAGS = [
    (wt(7, 'desk') - 0.3, 'circle', 'dphone', sc.st(8) - wt(7, 'desk') + 0.3),
    (wt(5, 'bombers') + 0.1, 'text', 'BRUH', 0.8, (800, 900)),
    (wt(9, 'wiped') - 0.1, 'zoom', (640, 820)),
    (wt(12, 'every') + 0.1, 'text', '😭', 0.8, (190, 1000)),
]
PHOTOS = []
