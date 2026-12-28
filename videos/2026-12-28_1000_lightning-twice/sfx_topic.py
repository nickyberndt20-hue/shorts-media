def thunder(d=1.8, s=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.55*s*(hpf(rng.standard_normal(n), 1500)*np.exp(-u*22)*0.9 + lpf(rng.standard_normal(n), 260)*(np.exp(-u*2.2) + 0.5*np.exp(-np.maximum(0, u - .35)*4)*(u > .35))*2.2 + 0.7*np.sin(2*np.pi*(34 + 50*np.exp(-u*9))*u)*np.exp(-u*3))
def zap(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.45*np.sign(np.sin(2*np.pi*100*u + 3*np.sin(2*np.pi*37*u)))*bp(rng.standard_normal(n), 800, 7000)*np.minimum(1, (d - u)/0.08)*1.6
def rain(d):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 1200, 7000)*0.09*np.minimum(1, np.minimum(u/0.1, (d - u)/0.1))
def door():
    n = int(0.3*SR); u = np.arange(n)/SR
    return 0.5*lpf(rng.standard_normal(n), 300)*np.exp(-u*18)
add(0.0, rain(sc.DUR - 0.1), 1.0); add(0.02, thunder(1.8), 1.3); add(0.25, zap(0.8), 0.8)
add(wt(1, 'hit'), thunder(1.6), 1.2); add(wt(1, 'hit') + 0.02, zap(0.5), 0.8); add(wt(1, 'twenty'), ding(1760), 0.8)
add(wt(2, 'never'), tick(), 0.9); add(wt(2, 'old'), buzzer()[:int(0.3*SR)], 0.6)
add(wt(3, 'spot'), zap(0.4), 0.4); add(wt(3, 'safe'), boing(), 0.8)
add(wt(4, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, thunder(1.6), 1.4); add(sc.T_NOPE + 0.02, zap(0.7), 1.1)
add(wt(5, 'tall'), ding(1568), 0.6); add(wt(6, 'same'), thunder(0.9), 0.9); add(wt(6, 'again'), zap(0.5), 1.0); add(wt(6, 'again', occ=1), thunder(1.2), 1.1)
add(wt(7, 'thunder'), thunder(1.3), 0.8); add(wt(7, 'indoors'), door(), 1.0)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), thunder(1.4), 0.7)
