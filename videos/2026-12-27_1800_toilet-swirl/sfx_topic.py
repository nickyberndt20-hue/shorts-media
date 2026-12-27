def flush(d=1.6):
    n = int(d*SR); u = np.arange(n)/SR
    roar = bp(rng.standard_normal(n), 250, 2500)*np.sin(np.pi*np.minimum(u/d, 1))**0.5
    gurgle = np.sin(2*np.pi*(180 + 120*np.sin(2*np.pi*9*u))*u)*(0.5 + 0.5*np.sin(2*np.pi*4*u))*0.25
    return (roar*0.6 + gurgle)*np.clip((d - u)/0.4, 0, 1)
def wind(d=2.0):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 150, 900)*(0.6 + 0.4*np.sin(2*np.pi*0.7*u))*np.sin(np.pi*u/d)*0.7
def drip():
    n = int(0.15*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*(900 + 900*u/0.15)*u)*np.exp(-u*30)
def tvblip():
    n = int(0.25*SR); u = np.arange(n)/SR
    return 0.2*np.sign(np.sin(2*np.pi*(1200 - 600*u/0.25)*u))*np.exp(-u*10)
add(0.0, flush(1.8), 0.8); add(0.05, scratch(), 0.5)
add(wt(1, 'backwards'), buzzer()[:int(0.3*SR)], 0.7); add(wt(1, 'australia'), boing(), 0.6)
add(wt(2, 'cartoon'), tvblip(), 0.7); add(wt(2, 'believe'), cheer(0.8), 0.4)
add(sc.st(3), wind(3.0), 0.8)
add(sc.st(4), flush(1.3), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'small'), boing(), 0.5); add(wt(6, 'small') + 0.1, wind(1.2), 0.4)
for k in range(4): add(sc.T_JETS + 0.12*k, drip(), 0.6)
add(wt(7, 'swirl'), flush(1.0), 0.5)
add(wt(8, 0), page(), 0.6); add(wt(9, 0) - 0.05, flush(0.8), 0.4)
