def siren(d=1.5):
    n = int(d*SR); u = np.arange(n)/SR; f = 520 + 260*np.sin(2*np.pi*0.9*u - 1.2)
    return 0.22*np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, u*8)*np.minimum(1, (d-u)/0.3)
def laser(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR; f = 1500*np.exp(-u*5) + 120
    return 0.35*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-u*5)
def static(d=0.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 900, 5000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*13*u)))*0.45
def bell(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.22*(np.sin(2*np.pi*1400*u) + np.sin(2*np.pi*1850*u))*(0.5 + 0.5*np.sign(np.sin(2*np.pi*22*u)))*np.minimum(1, (d-u)/0.08)
add(0.05, siren(1.9), 1.0); add(0.3, laser(), 0.9); add(1.1, laser(), 0.8); add(wt(1, 'aliens'), laser(), 1.1); add(wt(1, 'live'), laser(), 1.0); add(wt(1, 'almost') - 0.1, static(0.3), 0.8); add(wt(1, 'nobody'), glass(0.4), 0.7)
for k in range(8): add(wt(2, 0) + k*0.13, tick(), 1.8)
add(wt(3, 'what'), static(0.7), 0.9); add(wt(3, 'screamed'), siren(1.2), 0.9); add(wt(3, 'mars'), boing(), 0.9); add(wt(3, 'attacking'), laser(), 1.0); add(wt(4, 'halloween'), bells(), 0.8)
add(wt(5, 0), page(), 1.0); add(wt(5, 'mass'), thud(), 1.2); add(wt(5, 'panic'), cheer(0.8), 0.9); add(wt(6, 'whole'), cheer(1.0), 1.1); add(sc.T_NOT, thud(), 1.2); add(sc.T_NOT + 0.35, boing(), 0.6)
for k in range(4): add(wt(7, 'survey') + k*0.4, bell(0.28), 0.9)
add(sc.T_TWO, ding(1568), 1.0); add(sc.T_TWO + 0.15, ding(1976), 1.0); add(wt(9, 'puppet'), boing(), 0.9); add(wt(9, 'show'), cheer(1.2), 0.9); add(wt(9, 'on'), clank(), 0.6)
add(wt(10, 'some'), siren(1.3), 0.6); add(wt(11, 'facts') - 0.1, bells(), 0.8); add(sc.T_BALL, thud(), 0.9); add(wt(13, 'radio'), coins(12), 1.0); add(wt(13, 'money'), coins(14), 1.2)
add(sc.T_MASK, thud(), 1.3); add(sc.T_MASK, buzzer()[:int(0.4*SR)], 0.8); add(wt(15, 0), siren(1.5), 0.35); add(wt(16, 0), siren(1.4), 0.6)
