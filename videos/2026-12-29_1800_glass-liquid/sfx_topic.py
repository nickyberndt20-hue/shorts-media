def glassclink(f=2400):
    n = int(0.5*SR); u = np.arange(n)/SR
    return 0.35*sum(np.sin(2*np.pi*f*m*u)*np.exp(-u*(6 + 3*m)) for m in (1, 1.51, 2.27))
def drip():
    n = int(0.25*SR); u = np.arange(n)/SR
    return 0.4*np.sin(2*np.pi*(700 + 900*u/0.25)*u)*np.exp(-u*18)
def tick(k=8, gap=0.09):
    out = np.zeros(int((k*gap + 0.1)*SR))
    for j in range(k):
        c = glassclink(3500)[:int(0.05*SR)]; i = int(j*gap*SR); out[i:i+len(c)] += 0.6*c
    return out
def roar(d=1.5):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 400)*0.6*np.minimum(1, np.minimum(u/0.2, (d - u)/0.3))
add(0.0, glassclink(), 0.6); add(0.05, scratch(), 0.5); add(0.3, drip(), 0.6); add(1.0, drip(), 0.5)
add(wt(1, 'melting'), drip(), 0.8); add(wt(1, 'not'), ding(1568), 0.5)
add(wt(2, 'teachers'), page(), 0.6); add(wt(2, 'flows'), boing(), 0.6)
add(sc.T_THICK, glassclink(1800), 0.8)
add(sc.T_SAG, drip(), 0.8); add(sc.T_SAG + 0.4, drip(), 0.7)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'barely'), tick(14, 0.07), 0.7)
add(sc.st(7), roar(1.6), 0.7); add(wt(7, 'lumpy'), glassclink(1200), 0.6)
add(sc.T_DOWN, thud(), 0.9); add(sc.T_DOWN + 0.05, glassclink(2000), 0.7)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), glassclink(), 0.5)
