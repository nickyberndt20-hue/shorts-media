def crackle(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR; out = lpf(rng.standard_normal(n), 900)*0.25
    for k in range(int(d*25)):
        i0 = int(rng.random()*(n - 400)); out[i0:i0+400] += bp(rng.standard_normal(400), 1500, 6000)*np.exp(-np.arange(400)/60)*0.6
    return out*np.sin(np.pi*u/d)
def strum():
    n = int(0.8*SR); u = np.arange(n)/SR; out = np.zeros(n)
    for j, f in enumerate((196, 247, 294, 392)):
        i0 = int(j*0.02*SR); m = n - i0; uu = u[:m]
        out[i0:] += 0.2*np.sign(np.sin(2*np.pi*f*uu))*np.exp(-uu*5)
    return lpf(out, 3000)
def screech(d=0.45):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.25*np.sin(2*np.pi*(700 + 300*np.sin(2*np.pi*7*u))*u)*np.sin(np.pi*u/d)
for x in (0.0, sc.st(4), sc.st(8), sc.st(9)): add(x, crackle(1.6), 0.5)
add(0.05, screech(), 0.5); add(wt(0, 'fiddle'), screech(0.3), 0.5)
add(wt(1, '35'), whoosh(0.5), 0.7); add(wt(1, 'rome'), crackle(0.9), 0.5)
add(wt(2, 'spread'), page(), 0.9); add(wt(2, 'hated'), clank(), 0.5)
add(wt(3, 'not'), buzzer()[:int(0.3*SR)], 0.8); add(wt(3, 'thousand'), thud(), 0.7)
add(wt(4, 'partied'), cheer(1.0), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'gardens'), cheer(0.9), 0.4)
add(wt(7, 'cut'), coins(), 0.8); add(wt(7, 'eat'), ding(1318), 0.5)
add(wt(8, 0), strum(), 0.5); add(wt(9, 0), page(), 0.5)
