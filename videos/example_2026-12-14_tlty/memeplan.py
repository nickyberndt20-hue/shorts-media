"""Meme plan — example video with the 2026-12-14 style (brand 2i, more memes + gags 2e, wojak story cast)."""
import scene as sc
wt = sc.wt
# verdict card ends where the brand closer ("Now you know.") starts
VERDICT = (wt(13, 'heroin'), sc.st(14) - wt(13, 'heroin'), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'smirk', 1.7, 'left'),                                          # hook meme at 0.0 s (2f)
    (wt(4, 'bayer'), 'rage_boardroom', 1.8, 'right', 'THE COMPANY'),       # story character
    (wt(5, 'testers'), 'tpl_flexing_wojak', 2.3, 'left', 'TESTERS'),       # story character
    (wt(7, 'not'), 'feels', 1.4, 'right'),
    (wt(8, 'really'), 'brainlet_clap', 1.4, 'left'),
    (wt(10, 'right'), 'soy_shock', 0.8, 'center'),                          # big punch after the 0.35 s pause
    (wt(11, 'turns'), 'doomer', 1.7, 'right'),
    (wt(12, 'quit'), 'rage_ceo_cry', 2.2, 'left', 'THE COMPANY'),          # same character, now caught
    (wt(12, 'bans'), 'chains', 1.4, 'right'),
]
GAGS = [
    (wt(2, 'pitch'), 'text', '🤡'),
    (wt(6, 'heroin') + 0.35, 'circle', (540, 935), 1.3),             # circles the 'Heroin' label on the real bottle
    (wt(8, 'vibe'), 'text', 'BRUH'),
    (wt(9, 'safer'), 'zoom', (540, 900)),
]
PHOTOS = [   # real public-domain images, sources in sources.md (PIPELINE 2k)
    (wt(1, 'sold'), 1.9, 'media/sign1924.jpg', 'BEFORE 1924'),
    (wt(6, 'so'), 2.0, 'media/bottle.jpg', 'AROUND 1900'),
]
