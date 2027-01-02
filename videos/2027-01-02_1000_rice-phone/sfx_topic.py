def drip():
    n = int(0.18*SR); u = np.arange(n)/SR
    return 0.35*np.sin(2*np.pi*(900 + 1400*u/0.18)*u)*np.exp(-u*28)
def rattle(d=0.7):
    out = np.zeros(int(d*SR))
    for k in range(int(d/0.03)):
        n = int(0.02*SR); u = np.arange(n)/SR; i0 = int(k*0.03*SR + rng.random()*0.01*SR)
        out[i0:i0+n] += bp(rng.standard_normal(n), 2500, 8000)*np.exp(-u*150)*0.5
    return out
def fizz(d=0.6):
    n = int(d*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 4000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*23*u)))*np.exp(-u*3)*0.35
add(0.05, rattle(0.8), 0.6)
for k in range(3): add(0.5 + k*0.6, drip(), 0.5)
add(sc.T_TERR, buzzer(), 0.45); add(wt(1, 'drying'), drip(), 0.6)
add(sc.T_SWORE, cheer(1.0), 0.45)
add(sc.T_TEST, page(), 0.6); add(wt(3, 'buried'), rattle(0.5), 0.6)
add(sc.T_MOST, fanfare(), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(sc.T_TWICE, splat(), 0.5)
add(sc.T_WARN, tick(), 0.8); add(sc.T_BITS, fizz(), 0.7); add(sc.T_BITS + 0.1, rattle(0.5), 0.5)
add(wt(8, 0), page(), 0.6)
