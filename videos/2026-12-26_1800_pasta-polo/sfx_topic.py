def slurp(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 600, 3500)*np.sin(np.pi*u/d)*(0.3 + 0.4*u/d)*0.6
def press_hit():
    n = int(0.3*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*90*u)*np.exp(-u*18) + bp(rng.standard_normal(n), 500, 3000)*np.exp(-u*30))*0.8
add(0.02, whoosh(0.5), 0.6); add(0.05, scratch(), 0.6); add(0.1, slurp(), 0.6)
add(sc.st(1), waves(1.8), 0.6); add(wt(1, 'not'), buzzer()[:int(0.3*SR)], 0.8)
for k in range(3): add(sc.st(2) + 0.12 + 0.26*k, press_hit(), 0.6)
add(wt(2, 'made'), page(), 0.9); add(wt(2, '1929'), clack(), 0.5)
add(sc.T_SPAG, boing(), 0.9); add(sc.T_SPAG + 0.05, cheer(0.9), 0.5)
add(wt(4, 'no'), whoosh(0.3), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'sicily'), waves(1.2), 0.4)
add(wt(7, 'american'), coins(), 0.8)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), slurp(0.4), 0.5)
