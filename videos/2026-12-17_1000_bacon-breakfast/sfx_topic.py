def sizzle(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR; c = (rng.random(n) > 0.996)*rng.standard_normal(n)*3
    return (hpf(rng.standard_normal(n), 4500)*0.22 + bp(c, 2000, 8000)*1.2)*np.sin(np.pi*np.clip(u/d, 0, 1))**0.4
add(0.1, sizzle(1.8), 1.0); add(wt(1, 'your'), sizzle(1.9), 1.0); add(wt(1, 'bacon'), boing(), 0.9); add(wt(2, 'thousands'), cheer(1.3), 0.9)
add(wt(3, 'toast'), clank(), 0.7); add(wt(3, 'coffee'), glass(0.4), 0.6); add(wt(4, 'hated'), thud(), 1.3); add(wt(4, 'hated') + 0.25, thud(), 1.2); add(wt(4, 'hated') + 0.05, buzzer()[:int(0.3*SR)], 0.5)
add(wt(5, '1920'), page(), 0.8); add(sc.T_IDEA, ding(1568), 1.0); add(sc.T_NOT + 0.25, thud(), 1.5); add(sc.T_NOT + 0.28, clank(), 1.0)
for k in range(14): add(wt(7, 'doctor') + k*0.13, page(), 0.45)
add(wt(7, '5,000'), drumroll(0.8), 0.6); add(wt(8, 'big'), ding(880), 0.7); add(wt(8, 'small'), ding(1760), 0.7); add(wt(9, '4,500'), cheer(1.2), 1.1); add(wt(9, 'big'), fanfare(), 0.9)
for k in range(8): add(wt(10, 0) + k*0.2, clank(), 0.4)
add(wt(10, 'health'), page(), 1.0); add(wt(11, 'bro'), drumroll(0.9), 0.6); add(wt(11, 'bacon'), ding(1320), 1.0); add(wt(11, 'bacon'), sizzle(0.7), 1.0); add(wt(12, 'picked'), tick(), 1.5)
add(sc.T_BALL, thud(), 0.9); add(sc.T_ADD, splat(), 1.2); add(sc.T_ADD + 0.03, sizzle(1.0), 1.1); add(wt(15, 'say'), boing(), 0.6); add(wt(15, 'ask'), buzzer()[:int(0.3*SR)], 0.6)
add(wt(16, 0), sizzle(1.5), 0.5); add(wt(17, 0), sizzle(1.4), 0.6)
