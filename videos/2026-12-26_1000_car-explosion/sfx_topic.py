def engine(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.18*np.sign(np.sin(2*np.pi*(55 + 25*u/d)*u))*lpf(np.ones(n), 50)*np.clip(u/0.1, 0, 1)
def crunch():
    n = int(0.5*SR); u = np.arange(n)/SR
    return (bp(rng.standard_normal(n), 300, 4000)*np.exp(-u*7) + 0.6*np.sin(2*np.pi*60*u)*np.exp(-u*10))*0.9
def drip():
    n = int(0.15*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*(900 + 900*u/0.15)*u)*np.exp(-u*30)
def fire(d=1.5):
    n = int(d*SR); u = np.arange(n)/SR
    return (lpf(rng.standard_normal(n), 1200)*0.5 + bp(rng.standard_normal(n), 2000, 6000)*(rng.random(n) > 0.995)*3)*0.3*np.clip(u/0.2, 0, 1)
def blast():
    n = int(1.2*SR); u = np.arange(n)/SR
    return (lpf(rng.standard_normal(n), 400)*1.2 + np.sin(2*np.pi*(40 + 60*np.exp(-u*8))*u))*np.exp(-u*3)*0.8
add(0.0, blast(), 0.8); add(0.05, scratch(), 0.6)
add(sc.st(1), engine(sc.T_CRASH - sc.st(1)), 0.6); add(sc.T_CRASH, crunch(), 1.0)
add(wt(1, 'explode'), buzzer()[:int(0.3*SR)], 0.7)
add(wt(2, 'safe'), ding(1568), 0.6)
add(wt(3, 'explode'), buzzer()[:int(0.25*SR)], 0.6); add(wt(3, 'burns'), fire(0.8), 0.7)
add(wt(4, 'air'), whoosh(0.4), 0.5)
for k in range(4): add(wt(5, 'leaking') + 0.33*k, drip(), 0.6)
add(wt(6, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(sc.T_FIRE, fire(2.2), 0.9)
add(wt(8, 0), page(), 0.6); add(wt(9, 0) - 0.05, blast()[:int(0.6*SR)], 0.4)
