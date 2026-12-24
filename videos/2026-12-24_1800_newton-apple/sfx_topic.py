def chime(d=0.8):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*(np.sin(2*np.pi*1046*u) + 0.6*np.sin(2*np.pi*1568*u) + 0.4*np.sin(2*np.pi*2093*u))*np.exp(-u*4)
add(0.02, whoosh(0.5), 0.6); add(0.05, scratch(), 0.6)
add(wt(1, 'never'), buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'head') + 0.1, thud(), 0.8)
add(wt(2, 'said'), clack(), 0.5); add(sc.T_BONK, boing(), 1.0); add(sc.T_BONK, clank(), 0.7)
add(wt(3, 'closed'), thud(), 1.0); add(wt(3, 'home'), whoosh(0.4), 0.6)
add(wt(4, 'apple'), whoosh(0.3), 0.6); add(wt(4, 'drop'), thud(), 0.9)
add(wt(5, 'straight'), whoosh(0.4), 0.6)
add(wt(6, 'gravity'), chime(), 1.0); add(wt(7, 0) - 0.3, drumroll(0.6), 0.5)
add(sc.T_NOPE, ding(1568), 0.8); add(wt(8, 'twenty'), page(), 0.8); add(wt(8, 'years'), page(), 0.6)
add(wt(9, 0), page(), 0.6); add(wt(10, 0), fanfare(), 0.6)
