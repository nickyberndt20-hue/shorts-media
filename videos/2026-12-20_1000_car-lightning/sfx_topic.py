def thunder(d=1.8, s=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.55*s*(hpf(rng.standard_normal(n), 1500)*np.exp(-u*22)*0.9 + lpf(rng.standard_normal(n), 260)*(np.exp(-u*2.2) + 0.5*np.exp(-np.maximum(0, u - .35)*4)*(u > .35))*2.2 + 0.7*np.sin(2*np.pi*(34 + 50*np.exp(-u*9))*u)*np.exp(-u*3))
def zap(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.45*np.sign(np.sin(2*np.pi*100*u + 3*np.sin(2*np.pi*37*u)))*bp(rng.standard_normal(n), 800, 7000)*np.minimum(1, (d - u)/0.08)*1.6
def rain(d):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 1200, 7000)*0.09*np.minimum(1, np.minimum(u/0.1, (d - u)/0.1))
add(0.0, rain(sc.DUR - 0.1), 1.0); add(0.02, thunder(1.8), 1.3); add(0.25, zap(0.8), 0.8)
add(wt(1, 0), thunder(1.6), 1.2); add(wt(1, 'car'), zap(0.6), 0.8); add(wt(1, 'fine'), ding(1760), 1.0); add(wt(2, 'told'), tick(), 1.0); add(wt(2, 'rubber'), boing(), 1.0)
add(wt(3, 0), thunder(1.8), 1.3); add(wt(3, 'miles'), zap(0.6), 0.9); add(wt(4, 'rubber'), boing(), 0.9); add(sc.T_BLAST, thunder(1.5), 1.4); add(sc.T_BLAST + 0.03, splat(), 1.0)
add(wt(5, 'everyone'), drumroll(1.0), 0.6); add(wt(5, 'fried'), zap(0.7), 1.2); add(sc.T_BALL, thunder(1.4), 1.2); add(wt(7, 'metal'), clank(), 1.1); add(wt(7, 'around'), zap(0.6), 0.7); add(wt(7, 'them'), ding(1760), 1.0)
add(wt(8, 'shut'), shh(0.6), 1.0); add(wt(8, 'windows') + 0.2, thud(), 0.9); add(wt(8, 'touch'), buzzer()[:int(0.35*SR)], 0.8); add(wt(9, 0), thunder(1.5), 0.7); add(wt(10, 0), thunder(1.4), 0.9)
