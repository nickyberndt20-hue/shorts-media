"""Meme plan: Wild West gun bans. Jokes hit the movie myth and its fans, never real victims."""
import scene as sc
wt = sc.wt
VERDICT = (wt(9, 0), sc.st(10) - wt(9, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'cowboy') + 0.05, 'hist_cowboy', 1.4, 'right', 'COWBOY'),
    (wt(2, 'dime') + 0.05, 'soy_tv', 1.3, 'left', 'MOVIE FANS'),
    (wt(3, 'handed') + 0.1, 'wj_confused', 1.0, 'right'),
    (wt(4, 'first') + 0.05, 'wj_point', 1.1, 'left', 'LAWMAN'),
    (wt(5, 'gunfight') + 0.05, 'npc_eyebrow', 1.0, 'right', 'MYTH FANS'),
    (wt(6, 0), 'soy_scream', 0.75, 'center'),
    (wt(7, 'lawmen') + 0.05, 'wj_toldyou', 1.0, 'left', 'LAWMAN'),
    (wt(8, 'dodge') + 0.05, 'wj_unimpressed', 1.0, 'right'),
]
GAGS = [
    (wt(1, 'door') + 0.1, 'circle', 'pile', 0.75),
    (wt(2, 'daily') + 0.1, 'text', 'BRUH', 0.8, (790, 1060)),
    (wt(8, 'killings') - 0.05, 'zoom', (540, 1000)),
]
PHOTOS = []
