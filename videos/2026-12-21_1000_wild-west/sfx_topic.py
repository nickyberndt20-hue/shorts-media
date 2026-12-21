def hoof(k=6):
    out = np.zeros(int((0.12*k + 0.3)*SR)); c = clank()
    for j in range(k): i0 = int(j*0.12*SR); n = int(0.06*SR); u = np.arange(n)/SR; out[i0:i0+n] += 0.6*bp(rng.standard_normal(n), 150, 1200)*np.exp(-u*40)
    return out
def ricochet(d=0.45):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*(2600*u - 1800*u*u/d))*np.exp(-u*5)
add(0.02, fanfare(), 0.9); add(0.15, hoof(10), 0.8); add(wt(1, 'took'), clank(), 1.0); add(wt(1, 'door'), thud(), 1.3); add(wt(1, 'door') + 0.1, clank(), 0.9)
add(wt(2, 0), page(), 1.2); add(wt(2, 'daily'), ricochet(), 1.0); add(wt(2, 'daily') + 0.05, buzzer()[:int(0.3*SR)], 0.6)
add(wt(3, 'tombstone'), ding(1320), 0.9); add(sc.T_HAND, thud(), 1.4); add(sc.T_HAND + 0.05, clank(), 1.0)
add(wt(4, 'first'), page(), 1.0); add(sc.vis(sc.T_SIGN), thud(), 1.6); add(sc.vis(sc.T_SIGN) + 0.02, buzzer()[:int(0.3*SR)], 0.8)
add(wt(5, 'gunfight'), drumroll(1.0), 0.6); add(sc.T_BALL, ding(1568), 1.2); add(wt(7, 'enforcing'), clank(), 1.0); add(wt(7, 'ban'), thud(), 1.1)
add(wt(8, 'under'), tick(), 1.0); [add(wt(8, 'under') + 0.12*k, tick(), 1.0) for k in range(1, 6)]; add(wt(8, 'killings'), boing(), 0.9)
add(wt(9, 0), hoof(6), 0.6); add(wt(10, 0), fanfare(), 0.6)
