"""Meme plan: space explosions are silent. Jokes hit the movie studios' fake booms; the studios and the astronaut are the story cast."""
import scene as sc
wt = sc.wt
VERDICT = (wt(8, 0), sc.st(9) - wt(8, 0), 'chad', 'soy_shock')
MEMES = [
    (0.05, 'stare', 1.4, 'left'),
    (wt(1, 'in'), 'wj_bigeyes', 1.3, 'right'),
    (wt(2, 'movies'), 'rage_grin', 2.2, 'right', 'MOVIE STUDIOS'),
    (wt(3, 'air'), 'bigbrain', 1.3, 'left'),
    (wt(4, 'almost'), 'wj_supernat_spacebrain', 1.3, 'left'),
    (wt(5, 'astronauts'), 'astronaut', 1.9, 'topright', 'ASTRONAUT'),
    (wt(6, 0), 'soy_shock', 0.75, 'center'),
    (wt(7, 'is'), 'wj_sweat', 1.3, 'left'),
]
GAGS = [
    (4.0, 'circle', 'rings', 1.0),
    (12.1, 'text', '💀', 0.8, (760, 1000)),
    (wt(7, 'earplugs'), 'zoom', (540, 760)),
]
PHOTOS = []
