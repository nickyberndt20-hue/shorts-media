"""Meme plan: the 1938 radio panic myth. Jokes hit the newspapers and the puppet show, not the frightened listeners."""
import scene as sc
wt = sc.wt
VERDICT = (wt(15, 0), sc.st(16) - wt(15, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.5, 'left'),
    (wt(1, 'attacked'), 'alien', 1.4, 'right'),
    (wt(1, 'almost'), 'wj_unimpressed', 1.2, 'left', '1938 FAMILY'),
    (wt(2, 'made'), 'wj_detective', 1.3, 'right'),
    (wt(4, 'halloween'), 'soy_waow', 1.5, 'left'),
    (wt(5, 'screamed'), 'rage_scream', 1.4, 'right', 'NEWSPAPERS'),
    (wt(6, 'not'), 'feels', 1.2, 'left'),
    (wt(7, 'survey'), 'craig', 1.5, 'right', 'SURVEY GUY'),
    (wt(9, 'puppet'), 'soy_tv', 1.6, 'left', 'LISTENERS'),
    (wt(12, 0), 'soy_open', 0.8, 'center'),
    (wt(13, 'stealing'), 'rage_ceo_cry', 1.5, 'left', 'NEWS BOSS'),
    (wt(14, 'made'), 'scheme', 1.5, 'right'),
]
GAGS = [
    (wt(9, 'show'), 'circle', 'puppet', sc.st(10) - wt(9, 'show')),
    (wt(8, 'had'), 'text', 'BRUH', 0.9, (270, 560)),
    (wt(11, 'facts') - 0.2, 'zoom', (540, 820)),
    (wt(14, 'dangerous'), 'text', '🤡', 0.8, (190, 900)),
]
PHOTOS = [(wt(4, 0), wt(4, 'halloween') - wt(4, 0) + 0.15, 'media/tripod.jpg', 'THE STORY: 1906 BOOK ART')]
