def wind(d=1.4):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 300, 1500)*(0.5 + 0.5*np.sin(2*np.pi*0.8*u))*np.sin(np.pi*u/d)*0.5
def shimmer(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.2*sum(np.sin(2*np.pi*f*u)*np.exp(-u*3) for f in (880, 1320, 1760))
add(0.05, shimmer(), 0.5)
add(sc.T_CLOSEST, shimmer(0.8), 0.6)
add(wt(2, 'up'), wind(1.6), 0.7); add(sc.T_WINTER, glass(), 0.4)
add(wt(3, 'textbooks'), page(), 0.7); add(sc.T_OVAL, boing(), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(sc.T_THREE, tick(), 0.8)
add(sc.T_TILT, whoosh(0.4), 0.7); add(sc.T_AWAY, wind(0.9), 0.4)
add(wt(8, 0), page(), 0.6)
