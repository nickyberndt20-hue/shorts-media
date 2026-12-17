def jet(d=1.5):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 900)*np.minimum(1, u*12)*np.minimum(1, (d-u)/0.4)*0.9
def zap(d=0.4):
    n = int(d*SR); u = np.arange(n)/SR
    return (np.sign(np.sin(2*np.pi*(90 + 60*np.sin(2*np.pi*37*u))*u))*0.3 + hpf(rng.standard_normal(n), 3000)*0.4)*(rng.random(n//200 + 1).repeat(200)[:n] > 0.4)*np.exp(-u*4)
def fire(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 1300)*np.minimum(1, u*10)*np.minimum(1, (d-u)/0.3)*0.7
add(0.05, jet(1.9), 1.1); add(wt(1, 'nasa'), jet(1.6), 0.9); add(wt(1, 'millions'), coins(12), 1.0); add(wt(1, 'russia'), clank(), 0.8)
add(wt(2, 'fact'), ding(880), 0.8); add(wt(2, 'fake'), buzzer()[:int(0.25*SR)], 0.6); add(wt(3, 'christmas') - 0.2, sleigh(), 1.2); add(wt(3, 'your'), bells(), 0.7); add(wt(4, 'pencils'), ding(1320), 0.7)
add(wt(5, '1965'), page(), 0.8); add(wt(5, '128'), coins(14), 1.3); add(wt(5, '128'), thud(), 1.0); add(wt(6, 'bro'), buzzer()[:int(0.3*SR)], 0.6); add(wt(6, 'month'), cheer(0.9), 1.0)
add(sc.T_SNAP, clank(), 1.4); add(sc.T_SNAP, tick(), 3.0)
for k in range(4): add(wt(8, 'float') + k*0.2, tick(), 1.5)
add(wt(8, 'machines'), zap(0.5), 1.4); add(wt(9, 0), fire(1.2), 1.2); add(wt(10, 'paid'), coins(12), 1.0); add(wt(10, 'magic'), glass(0.5), 0.8)
add(sc.T_BALL, thud(), 0.8); add(sc.T_FAKE, buzzer()[:int(0.4*SR)], 0.9); add(sc.T_FAKE, thud(), 1.3); add(wt(12, 'himself'), glass(0.5), 1.0); add(wt(12, 'himself'), coins(14), 1.3)
add(wt(13, '400'), ding(1568), 0.8); add(wt(13, 'under'), coins(4), 0.9); add(wt(14, 'same'), fanfare(), 1.0); add(wt(15, 0), jet(1.5), 0.4); add(wt(16, 0), jet(1.4), 0.6)
