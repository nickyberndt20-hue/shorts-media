"""Meme plan: medieval towns had public bathhouses (Paris 30+), criers called "the baths are hot!", most people bathed weekly;
the baths emptied in the 1500s when a new disease scared people away. Cast: the town crier, a peasant, the Renaissance crowd."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.3, 'left'),
    (wt(0, 'medieval'), 'chad_shower', 0.9, 'right'),
    (wt(1, 'public'), 'wj_cool', 1.0, 'left'),
    (wt(2, 'criers'), 'hist_guard', 1.6, 'right', 'TOWN CRIER'),
    (wt(3, 'most'), 'fant_desecration_era_human_peasant', 1.8, 'right', 'A PEASANT'),
    (wt(4, 'dirty'), 'wj_crying_stinkywojak', 1.1, 'right'),
    (wt(5, 0), 'soy_shock', 0.75, 'center'),
    (wt(6, 'later'), 'hist_renaissance', 1.9, 'left', 'THE 1500s'),
    (wt(7, 'out'), 'npc_showernpc', 0.8, 'right'),
]
GAGS = [
    (wt(2, 'baths'), 'circle', 'sign', 1.0),
    (wt(4, 'never'), 'text', 'BRO???', 0.7, (320, 980)),
    (wt(7, 'scared'), 'zoom', (540, 900)),
]
PHOTOS = []
