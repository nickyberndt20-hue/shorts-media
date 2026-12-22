def hooves(d=1.0, rate=7.0):
    n = int(d*SR); x = np.zeros(n)
    for k in range(int(d*rate)):
        for o in (0.0, 0.05):
            i = int((k/rate + o)*SR)
            if i + 800 < n: u = np.arange(800)/SR; x[i:i+800] += 0.5*np.sin(2*np.pi*(160 + 40*(k % 2))*u)*np.exp(-u*60)
    return x
add(0.02, hooves(1.9), 0.9); add(sc.T_YELL, buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'british'), thud(), 1.1)
add(wt(2, 'got'), scratch(), 0.9); add(wt(3, 'called'), cheer(1.0), 0.6)
add(wt(4, 'quietly'), shh(0.8), 0.9); add(wt(4, 'regulars'), clack(), 0.8)
add(sc.st(5), hooves(2.4, 8.0), 0.9); add(wt(6, 0) - 0.3, drumroll(0.6), 0.5)
add(sc.T_BALL, buzzer()[:int(0.35*SR)], 0.9); add(wt(7, 'caught'), clank(), 1.2); add(wt(7, 'caught') + 0.05, thud(), 1.2)
add(sc.st(8), hooves(1.8, 8.0), 0.9); add(wt(8, 'concord'), fanfare(), 0.8); add(wt(9, 0), page(), 0.6); add(wt(10, 0), fanfare(), 0.6)
