def seawash(d):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 700)*(0.5 + 0.5*np.sin(2*np.pi*0.35*u)**2)*0.5*np.minimum(1, np.minimum(u/0.2, (d - u)/0.2))
def horn(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.35*(np.sin(2*np.pi*110*u) + 0.5*np.sin(2*np.pi*220*u) + 0.25*np.sin(2*np.pi*330*u))*np.minimum(1, u/0.15)*np.minimum(1, (d - u)/0.3)
def chop():
    n = int(0.2*SR); u = np.arange(n)/SR
    return 0.6*bp(rng.standard_normal(n), 400, 3000)*np.exp(-u*30)
def shimmer(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.15*sum(np.sin(2*np.pi*f*u) for f in (1320, 1760, 2640))*np.exp(-u*2.5)
add(0.0, seawash(2.0), 0.9); add(0.02, horn(1.3), 0.9); add(0.05, scratch(), 0.5)
add(sc.st(1), seawash(3.2), 0.7); add(wt(1, '470'), ding(1760), 0.9)
add(wt(2, 'schoolbooks'), page(), 0.8); add(wt(2, 'credit'), fanfare(), 0.5)
add(wt(3, 'dug'), dig(), 0.9); add(wt(3, 'houses'), thud(), 0.8)
add(wt(4, 'legends'), boing(), 0.6)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
for k in range(3): add(wt(6, 'cut') + 0.15*k, chop(), 0.9)
add(wt(6, 'metal'), clank(), 0.9)
add(wt(7, 'storm'), shimmer(1.4), 0.9); add(wt(7, '1021'), ding(2093), 0.8)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), seawash(1.5), 0.6)
