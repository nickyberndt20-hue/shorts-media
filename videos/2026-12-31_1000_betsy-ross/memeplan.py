"""Meme plan: no proof Betsy Ross made the first flag; grandson's 1870 story; Hopkinson billed for the design (a cask of wine, never paid).
Cast: the seamstress, her grandson, the signer."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'insane', 1.4, 'left'),
    (wt(1, 'she'), 'fem_trad_tradgirl', 2.0, 'left', 'THE SEAMSTRESS'),
    (wt(2, 'grandson'), 'hist_oldman', 2.2, 'left', 'HER GRANDSON'),
    (wt(4, 'nobody'), 'npc', 1.3, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'signer'), 'hist_1700s', 2.2, 'left', 'THE SIGNER'),
    (wt(6, 'bill'), 'smug', 1.0, 'right'),
    (wt(7, 'wine'), 'tpl_heavily_drinking_wine', 1.3, 'right'),
]
GAGS = [
    (wt(1, 'first'), 'circle', 'flag', 0.9),
    (wt(7, 'price'), 'text', 'BRO???', 0.7, (760, 1000)),
    (sc.T_NEVER, 'zoom', (560, 900)),
]
PHOTOS = [(wt(3, 0), 1.5, 'media/betsy_ross_weisgerber_1893.jpg', '1893 PAINTING')]
