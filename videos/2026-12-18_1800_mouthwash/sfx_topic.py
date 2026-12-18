def gasp():
    n = int(0.4*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 900, 4500)*np.sin(np.pi*u/0.4)**1.5*0.5
def ghosty(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR; f = 520 + 170*np.sin(2*np.pi*1.4*u)
    return 0.25*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/d)
def squeak():
    n = int(0.16*SR); u = np.arange(n)/SR
    return 0.22*np.sin(2*np.pi*(1100*u + 2600*u*u))*np.sin(np.pi*u/0.16)
add(0.02, shh(1.3), 1.6); add(0.05, splat(), 0.9); add(0.7, gasp(), 1.0)
for k in range(5): add(wt(1, 0) + 0.3*k, squeak(), 1.0)
add(wt(1, 'clean'), splat(), 1.0); add(wt(2, 'scared'), thud(), 1.1); add(wt(2, 'scared') + 0.1, gasp(), 1.2); add(wt(3, 0), drumroll(0.9), 0.5); add(wt(3, 'bad'), shh(0.7), 1.2); add(wt(3, 'halitosis'), thud(), 1.2); add(wt(3, 'halitosis') + 0.05, ghosty(1.0), 1.0)
add(wt(4, 0), bells(), 1.0); add(wt(4, 'nobody'), buzzer()[:int(0.4*SR)], 0.8); add(wt(4, 'marry'), boing(), 0.8); add(wt(5, 0), shh(0.6), 1.0); add(wt(5, 'tell'), cough(), 1.1); add(wt(6, 0), ghosty(1.3), 1.1); add(wt(6, 'bottle'), glass(0.4), 1.0); add(sc.T_EX, thud(), 1.2); add(sc.T_EX, coins(16), 1.2); add(wt(7, 'seventy'), coins(16), 1.3); add(wt(7, 'bigger'), fanfare(), 0.7)
add(wt(8, 'bigger'), page(), 1.2); add(wt(8, 'colds'), cough(), 1.2); add(wt(9, 'kills'), splat(), 1.1); add(wt(9, 'germs'), ding(1760), 0.9); add(sc.T_BALL, thud(), 1.1); add(wt(11, 'viruses'), boing(), 1.0); add(wt(11, 'stop'), splat(), 0.8)
for k in range(3): add(sc.T_GAV - 0.05 + 0.39*k, clank(), 1.0); add(sc.T_GAV - 0.05 + 0.39*k, thud(), 1.0)
add(wt(12, 'admit'), gasp(), 0.9); add(wt(12, 'ten'), coins(16), 1.3); add(wt(13, 0), shh(1.0), 0.5); add(wt(14, 0), shh(1.0), 0.8)
