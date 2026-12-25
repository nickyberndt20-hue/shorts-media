def chime(d=0.8):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*(np.sin(2*np.pi*1046*u) + 0.6*np.sin(2*np.pi*1568*u) + 0.4*np.sin(2*np.pi*2093*u))*np.exp(-u*4)
def buzz(d=0.4):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.25*np.sign(np.sin(2*np.pi*120*u))*np.exp(-u*3)*(0.6 + 0.4*np.sin(2*np.pi*31*u))
add(0.02, whoosh(0.5), 0.6); add(0.05, scratch(), 0.6); add(wt(0, 'light'), buzz(0.5), 0.5)
add(wt(1, 'invent'), buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'invent') + 0.05, glass(), 0.7)
for k in range(4): add(sc.st(2) + 0.25 + 0.42*k, clack(), 0.5)
add(wt(3, 'joseph'), whoosh(0.4), 0.6); add(wt(3, 'glowed'), chime(), 0.9)
add(wt(4, 'stole'), whoosh(0.3), 0.7); add(wt(5, 0) - 0.3, drumroll(0.5), 0.5)
add(sc.T_NOPE, ding(1568), 0.8)
for k in range(10): add(sc.st(6) + 0.3 + 0.22*k, clack(), 0.25)
add(wt(6, 'last'), chime(), 0.8); add(wt(7, 'sued'), thud(), 1.0); add(wt(7, 'sued') + 0.2, thud(), 0.7)
add(wt(7, 'partners'), fanfare(), 0.6); add(wt(8, 0), page(), 0.6); add(wt(9, 0), fanfare(), 0.5)
