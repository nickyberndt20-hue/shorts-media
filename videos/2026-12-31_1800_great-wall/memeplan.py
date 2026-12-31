"""Meme plan: you can't see the Great Wall from space; a 1932 cartoon spread the myth; road-wide wall = garden hose from ~half a km;
China's first astronaut saw nothing (2003). Cast: the cartoonist, the first astronaut."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'see'), 'npc_basic', 1.2, 'left'),
    (wt(2, '1932'), 'boomer', 2.2, 'left', 'THE CARTOONIST'),
    (wt(3, 'only'), 'thinking', 1.1, 'right'),
    (wt(4, 'hose'), 'brainlet_tiny', 1.2, 'left'),
    (wt(4, 'football'), 'insane', 1.0, 'right'),
    (wt(5, 'astronaut'), 'astronaut', 2.0, 'left', 'FIRST ASTRONAUT'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (sc.T_NOTHING, 'wj_toldyou', 1.0, 'left'),
]
GAGS = [
    (wt(3, 'road'), 'circle', 'car', 0.9),
    (wt(4, 'five'), 'text', '💀', 0.7, (540, 430)),
    (wt(7, 'looked'), 'zoom', (540, 900)),
]
PHOTOS = []
