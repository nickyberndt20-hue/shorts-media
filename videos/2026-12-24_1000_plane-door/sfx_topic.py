def wind(d=1.5):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 200, 3000)*np.minimum(1, u/0.1)*np.exp(-u*1.2)*0.6
def trumpet(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR; f = 150 + 40*np.sin(u*30)
    return 0.35*np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-u*2)
add(0.02, groan(1.4), 0.6); add(0.05, scratch(), 0.6)
add(wt(1, 'nobody'), buzzer()[:int(0.3*SR)], 0.8)
add(sc.T_YANK, clank(), 1.0); add(sc.T_YANK, wind(1.8), 1.2); add(wt(2, 'sucked'), whoosh(0.6), 1.0)
add(wt(3, 'pushes'), whoosh(0.4), 0.7); add(sc.T_HARD, thud(), 1.2)
add(wt(4, 'bigger'), pop(), 0.6); add(wt(4, 'plug'), glass(0.4), 0.4)
add(wt(5, 'pull'), whoosh(0.4), 0.6); add(wt(5, 'inward'), clack(), 0.8)
add(wt(6, 'hero'), boing(), 0.6); add(wt(7, 0) - 0.3, drumroll(0.6), 0.5)
add(sc.T_NOPE, ding(1568), 0.8); add(wt(8, 'elephants'), trumpet(), 1.0); add(wt(8, 'elephants') + 0.1, thud(), 0.9)
add(wt(9, 0), page(), 0.6); add(wt(10, 0), fanfare(), 0.6)
