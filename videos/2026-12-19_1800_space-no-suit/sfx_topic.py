def hiss(d=1.0):
    n = int(d*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 2500)*np.minimum(1, u/0.01)*np.exp(-u*1.6)*0.6
def bubbles(d=1.6):
    n = int(d*SR); out = np.zeros(n + SR)
    for k in range(int(d*16)):
        m = int(0.07*SR); u = np.arange(m)/SR; f = 450 + 900*rng.random(); i0 = int(rng.random()*d*SR); out[i0:i0+m] += 0.35*np.sin(2*np.pi*(f*u + 4500*u*u))*np.sin(np.pi*u/0.07)
    return out
def ice_crack():
    n = int(0.5*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 2000)*(np.exp(-u*30) + 0.6*np.exp(-np.maximum(0, u - .12)*35)*(u > .12) + 0.5*np.exp(-np.maximum(0, u - .22)*30)*(u > .22))*0.8 + 0.2*np.sin(2*np.pi*3100*u)*np.exp(-u*14)
def alarm(k=2):
    n = int(0.22*SR); u = np.arange(n)/SR; one = 0.2*np.sign(np.sin(2*np.pi*720*u))*np.minimum(1, (0.22 - u)/0.04); two = 0.2*np.sign(np.sin(2*np.pi*540*u))*np.minimum(1, (0.22 - u)/0.04)
    return np.concatenate([one, two]*k)
def stretch(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR; f = 240 + 520*(u/d)**2 + 25*np.sin(2*np.pi*23*u)
    return 0.3*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/d)**0.5
add(0.02, bubbles(1.8), 1.2); add(0.05, hiss(1.0), 0.7); add(wt(1, 0), bubbles(2.4), 1.6); add(wt(1, 'tongue'), splat(), 1.0); add(wt(1, 'and'), ding(1760), 1.0)
add(wt(2, 0), tick(), 1.0); add(sc.T_POP, thud(), 1.2); add(sc.T_POP, hiss(1.3), 1.5); add(sc.T_POP + 0.15, alarm(2), 1.0)
add(wt(3, 'movies'), drumroll(0.7), 0.6); add(sc.T_BOOM, thud(), 1.4); add(sc.T_BOOM + 0.02, splat(), 1.0); add(wt(3, 'nah'), buzzer()[:int(0.3*SR)], 0.7); add(wt(3, 'strong'), clank(), 1.0)
add(wt(4, 'puff') - 0.1, stretch(1.0), 1.2); add(wt(4, 'balloon'), boing(), 1.0); add(wt(5, 'freeze') - 0.05, ice_crack(), 1.2); add(sc.T_BALL, ice_crack(), 1.5); add(sc.T_BALL, thud(), 1.2)
add(wt(7, 'heat'), shh(1.0), 0.8); add(wt(8, 'danger'), alarm(2), 1.0); add(wt(8, 'no'), thud(), 1.0); add(wt(8, 'passed'), thud(), 0.8); add(sc.T_AIR, hiss(0.9), 1.1); add(wt(8, 'woke'), fanfare(), 1.1); add(wt(8, 'woke'), cheer(), 1.1)
add(wt(9, 0), bubbles(1.8), 0.6); add(wt(10, 0), bubbles(1.6), 0.9)
