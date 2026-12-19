def sword():
    n = int(0.5*SR); u = np.arange(n)/SR
    return (0.35*sum(np.sin(2*np.pi*f*u)*k for f, k in ((2350, 1), (3720, .7), (5480, .5), (7100, .3))) + 0.5*hpf(rng.standard_normal(n), 3500)*np.exp(-u*50))*np.exp(-u*9)
def whistle(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*(2300*u) + 5*np.sin(2*np.pi*28*u))*np.minimum(1, u/0.03)*np.minimum(1, (d-u)/0.06)
def honk():
    n = int(0.22*SR); u = np.arange(n)/SR
    return 0.22*(np.sign(np.sin(2*np.pi*420*u)) + np.sign(np.sin(2*np.pi*530*u)))*np.minimum(1, (0.22-u)/0.04)
for k in range(6): add(0.08 + 0.35*k, sword(), 1.1)
add(0.0, cheer(2.2), 1.3); add(wt(1, 0), cheer(2.4), 1.5); add(wt(1, 'alive'), fanfare(), 0.9); add(wt(1, 'nine'), ding(1760), 0.9)
add(wt(2, 'referee') - 0.05, whistle(), 1.3); add(wt(2, 'stick'), thud(), 1.0); add(wt(3, 'rented'), coins(6), 1.0); add(wt(3, 'car') - 0.05, honk(), 1.2); add(wt(3, 'car') + 0.27, honk(), 1.2)
add(sc.T_FALL + 0.4, thud(), 1.3); add(wt(4, 'paid'), coins(16), 1.3); add(wt(4, 'full'), coins(16), 1.3); add(wt(5, 'break'), clank(), 1.0); add(wt(5, 'buy'), coins(12), 1.2)
add(wt(6, 'thumbs'), drumroll(1.2), 0.6); add(wt(6, 'down'), buzzer()[:int(0.35*SR)], 0.8); add(sc.T_BALL, thud(), 1.1); add(wt(8, 'nobody'), boing(), 0.9); add(wt(8, 'hollywood'), page(), 1.2); add(wt(8, 'painting'), ding(), 0.8)
for k in range(5): add(wt(9, 0) + 0.5*k, sword(), 0.5)
add(wt(10, 0), cheer(1.5), 1.2); add(wt(10, 'hoped'), sword(), 1.0)
