"""Meme plan: the bacon breakfast campaign. Jokes hit the ad trick, never the doctors' patients."""
import scene as sc
wt = sc.wt
VERDICT = (wt(16, 0), sc.st(17) - wt(16, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.5, 'left'),
    (wt(1, 'was'), 'cry_nooo', 1.4, 'right'),
    (wt(2, 'doctors'), 'wj_doctor', 1.5, 'left', '1920s DOCTOR'),
    (wt(3, 'just'), 'wj_tiredwojak2', 1.5, 'right'),
    (wt(4, 'hated'), 'rage_boardroom', 1.6, 'left', 'BACON BOSS'),
    (wt(5, 'ad'), 'hist_aristocrat', 1.8, 'right', 'THE AD MAN'),
    (wt(6, 'not'), 'feels', 1.2, 'left'),
    (wt(9, '4,500'), 'soy_trio', 1.5, 'left'),
    (wt(10, 'ran'), 'soy_point', 1.5, 'right', 'READERS'),
    (wt(13, 0), 'soy_shock', 0.8, 'center'),
    (wt(14, 'ad'), 'scheme', 1.5, 'left'),
]
GAGS = [
    (wt(8, 'small'), 'circle', 'small', 0.95),
    (wt(11, 'into'), 'text', 'BRUH', 0.9, (270, 560)),
    (wt(12, 'bacon') - 0.35, 'zoom', (440, 820)),
    (wt(15, 'say'), 'text', '🤡', 0.8, (190, 900)),
]
PHOTOS = []
