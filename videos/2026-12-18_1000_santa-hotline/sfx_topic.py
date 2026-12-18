def tring(d=0.5, f=1400):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.24*(np.sin(2*np.pi*f*u) + np.sin(2*np.pi*f*1.32*u))*(0.5 + 0.5*np.sign(np.sin(2*np.pi*22*u)))*np.minimum(1, (d-u)/0.08)
def sonar():
    n = int(0.7*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*980*u)*np.exp(-u*6)
def drone(d=1.6):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.3*np.sign(np.sin(2*np.pi*(70 + 3*np.sin(2*np.pi*3*u))*u))*np.sin(np.pi*u/d)
def flash():
    n = int(0.2*SR); u = np.arange(n)/SR
    return hpf(rng.standard_normal(n), 2500)*np.exp(-u*30)*0.6
add(0.05, tring(0.9), 1.1); add(1.1, tring(0.7), 1.0); add(wt(1, 'war'), tring(0.6), 1.0); add(wt(1, 'kid'), tick(), 2.0); add(wt(1, 'santa'), sleigh(), 1.0)
for k in range(7): add(wt(2, 0) + k*0.23, tring(0.3, 1200 + 130*k), 0.75)
add(wt(3, 0), page(), 1.0); add(wt(3, 'secret'), tring(0.35), 0.8); add(wt(3, 'phone'), tring(0.4), 0.9); add(wt(4, 0), thud(), 1.1); add(wt(4, 'fake'), buzzer()[:int(0.35*SR)], 0.8)
add(wt(5, 0), sonar(), 1.0); add(wt(5, 'watched'), sonar(), 1.0); add(wt(5, 'bombers') - 0.3, drone(), 1.0); add(wt(6, 0), tring(0.7), 1.1); add(wt(6, 'weeks'), ding(1568), 0.9); add(wt(7, 0), thud(), 1.0); add(wt(7, 'normal'), tring(0.3), 0.8)
for k in range(12): add(sc.T_SL + k*0.11, bp(rng.standard_normal(int(0.07*SR)), 2500, 7000)*0.5, 0.8)
add(wt(8, 'radar'), sonar(), 1.0); add(wt(9, 'wiped'), shh(0.7), 1.2); add(sc.T_BALL, thud(), 1.0)
for k in range(6): add(wt(11, 'he') + k*0.17, flash(), 1.0)
add(wt(11, 'tracking'), sleigh(), 1.3); add(wt(11, 'tracking') + 0.3, sonar(), 1.0); add(wt(12, 0), tring(0.4), 0.7); add(wt(12, 'every'), sleigh(), 1.2); add(wt(12, 'year'), bells(), 0.9); add(wt(13, 0), tring(0.6), 0.4); add(wt(14, 0), tring(0.6), 0.6)
