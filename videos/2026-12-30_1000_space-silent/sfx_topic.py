def rumble(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 220)*1.2*np.exp(-u*2.5)*np.minimum(1, u/0.02)
def hum(d):
    n = int(d*SR); u = np.arange(n)/SR
    return (0.12*np.sin(2*np.pi*120*u) + 0.08*np.sin(2*np.pi*240*u) + bp(rng.standard_normal(n), 300, 2500)*0.25)*np.minimum(1, np.minimum(u/0.1, (d - u)/0.1))
def pew():
    n = int(0.3*SR); u = np.arange(n)/SR
    return 0.3*np.sign(np.sin(2*np.pi*(1800 - 4000*u)*u))*np.exp(-u*10)
def silence_cut(): return np.zeros(10)
# the movie boom is loud in the cinema, cut to nothing in real space (the joke)
add(0.0, rumble(0.5), 0.5); add(0.05, scratch(), 0.5)
add(wt(1, 'blast'), pew(), 0.4)
add(sc.T_SILENT, ding(1568), 0.4)
add(wt(2, 'sci'), pew(), 0.5); add(sc.T_BOOMS, boom(1.0), 1.0); add(sc.T_BOOMS + 0.05, rumble(1.0), 0.9)
add(wt(3, 'sound'), boing(), 0.4); add(wt(3, 'waves'), waves(1.0), 0.8)
add(wt(4, 'nothing'), buzzer(), 0.5)
add(wt(6, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(7, 'station'), hum(2.4), 0.9); add(sc.T_PLUGS, thud(), 0.7)
add(wt(8, 0), page(), 0.6)
