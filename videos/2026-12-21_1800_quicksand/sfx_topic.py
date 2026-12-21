def gloop(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.5*np.sin(2*np.pi*(180 + 260*u/d)*u)*np.exp(-u*7)*(1 + 0.4*np.sin(2*np.pi*14*u))
def strain(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.25*bp(rng.standard_normal(n), 200, 900)*np.minimum(1, u/0.1)*np.minimum(1, (d - u)/0.1)
add(0.02, fanfare(), 0.9); add(0.1, gloop(), 1.2); add(0.6, gloop(0.4), 0.9); add(wt(1, 'pull'), buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'ever'), thud(), 1.4)
add(wt(2, 0), page(), 1.0); add(wt(2, 'sinking'), gloop(0.8), 1.2); add(wt(2, 'sight'), boing(), 0.7)
add(sc.T_TWICE, thud(), 1.5); add(sc.T_TWICE + 0.05, clank(), 0.9); add(wt(4, 'float'), ding(1320), 0.9); add(sc.vis(sc.T_STOP), gloop(0.4), 1.3); add(sc.vis(sc.T_STOP) + 0.05, thud(), 1.0)
add(wt(5, 'yank'), strain(1.0), 1.0); add(wt(6, 0) - 0.3, drumroll(0.6), 0.5); add(sc.T_BALL, ding(1568), 1.2)
add(wt(7, 'force'), strain(0.8), 1.1); add(wt(7, 'lift'), clank(), 1.2); add(wt(7, 'car'), thud(), 1.4)
add(wt(8, 'wiggle'), gloop(0.5), 0.9); add(wt(8, 'float'), fanfare(), 0.8); add(wt(9, 0), gloop(0.6), 0.6); add(wt(10, 0), fanfare(), 0.6)
