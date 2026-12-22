def whistle(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.35*np.sin(2*np.pi*np.cumsum(2400 - 1500*u/d)/SR)*np.minimum(1, u/0.05)*np.minimum(1, (d - u)/0.1)
def tink():
    n = int(0.35*SR); u = np.arange(n)/SR
    return 0.6*(np.sin(2*np.pi*3150*u) + 0.6*np.sin(2*np.pi*4720*u))*np.exp(-u*14)
add(0.02, whistle(1.8), 0.7); add(sc.T_KILL, tink(), 1.4); add(sc.T_KILL + 0.02, boing(), 0.7); add(wt(1, 'kill') + 0.25, ding(1320), 0.6)
add(wt(2, 0), page(), 1.0); add(wt(2, 'hits'), whoosh(0.5), 1.0); add(wt(2, 'bullet'), thud(), 1.4)
add(wt(3, 'flat'), coins(4), 0.9); add(wt(3, 'light'), ding(1760), 0.8)
add(wt(4, 'air'), shh(0.9), 0.9); add(wt(4, 'tumbles'), boing(), 0.8)
add(wt(5, 'taller'), clank(), 0.9); add(wt(5, 'deadlier'), thud(), 1.2); add(wt(6, 0) - 0.3, drumroll(0.6), 0.5)
add(sc.T_BALL, ding(1568), 1.2); add(wt(7, 'after'), whistle(1.2), 0.6); add(wt(7, 'stops'), clank(), 1.1)
add(sc.T_FLICK, tink(), 1.4); add(sc.T_FLICK + 0.05, boing(), 0.8); add(wt(9, 0), coins(5), 0.6); add(wt(10, 0), fanfare(), 0.6)
