"""Meme plan: the mouthwash lie. Jokes hit the ad men, not the people who were scared."""
import scene as sc
wt = sc.wt
VERDICT = (wt(13, 0), sc.st(14) - wt(13, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.5, 'right'),
    (wt(1, 'clean'), 'soy_disgust', 1.2, 'right'),
    (wt(2, 'scared'), 'wj_nervous', 1.3, 'left', 'CUSTOMERS'),
    (wt(3, 'scary'), 'rage_boardroom', 1.6, 'right', 'THE COMPANY'),
    (wt(4, 'ad'), 'wj_facepalm', 1.2, 'left'),
    (wt(5, 'friends'), 'wj_cringe', 1.2, 'right', 'YOUR FRIENDS'),
    (wt(6, 'sold'), 'smug', 1.2, 'left'),
    (sc.T_EX, 'rage_grin', 1.6, 'left', 'THE COMPANY'),
    (wt(9, 'kills'), 'brainlet_clap', 1.4, 'left', 'CUSTOMERS'),
    (wt(10, 0), 'soy_open', 0.8, 'center'),
    (wt(11, 'viruses'), 'wj_toldyou', 1.5, 'right', 'SCIENCE'),
    (wt(12, 'admit'), 'rage_ceo_cry', 1.6, 'right', 'THE COMPANY'),
]
GAGS = [
    (wt(7, 0) + 0.25, 'circle', 'stack', sc.T_EX - wt(7, 0) - 0.35),
    (wt(5, 'tell'), 'text', '💀', 0.7, (820, 640)),
    (wt(9, 'must'), 'zoom', (560, 760)),
    (wt(12, 'million'), 'text', 'BRUH', 0.8, (800, 560)),
]
PHOTOS = [(wt(8, 'bigger'), sc.st(9) + 0.1 - wt(8, 'bigger'), 'media/cold_ad_1932.jpg', 'REAL 1932 AD')]
