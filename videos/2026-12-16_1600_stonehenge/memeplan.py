"""Meme plan: who built Stonehenge."""
import scene as sc
wt = sc.wt
VERDICT = (wt(13, 0), sc.st(14) - wt(13, 0), 'chad', 'brainlet')
MEMES = [
    (0.05, 'stare', 1.5, 'left'),
    (wt(1, 'wizard'), 'npc_basic', 1.4, 'right'),
    (wt(3, 'guess') + 0.1, 'thinking', 1.3, 'left'),
    (wt(4, 'writer'), 'hist_monk', 2.0, 'left', 'THE WRITER'),
    (wt(5, 'fiction'), 'wj_clownface', 1.4, 'right'),
    (wt(6, 'scholars'), 'hist_renaissance', 2.0, 'right', 'THE EXPERTS'),
    (wt(7, 'old'), 'brainlet_think', 1.2, 'left'),
    (wt(8, 0), 'soy_shock', 0.8, 'center'),
    (wt(9, 'two'), 'wj_toldyou', 1.4, 'right'),
    (wt(10, 'stone'), 'grug_chad', 2.0, 'left', 'FARMER'),
    (wt(12, 'sunset'), 'bloomer', 1.2, 'right'),
]
GAGS = [
    (wt(2, 'they') + 0.1, 'circle', (475, 770), 0.95),
    (wt(5, 'called'), 'text', 'BRO???', 0.9, (790, 640)),
    (wt(7, 'fits'), 'zoom', (540, 820)),
    (wt(11, 'scotland'), 'text', '😭', 0.8, (880, 700)),
]
PHOTOS = [
    (wt(4, 'claimed'), 1.5, 'media/merlin.jpg', 'REAL DRAWING, 1300s'),
    (wt(6, 'druids') - 0.35, 1.5, 'media/druid.jpg', 'STUKELEY, 1724'),
]
