def hum(d=1.6):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.12*(np.sin(2*np.pi*120*u) + 0.5*np.sin(2*np.pi*240*u))*np.clip(u/0.1, 0, 1)*np.clip((d - u)/0.2, 0, 1)
def beep():
    n = int(0.25*SR); u = np.arange(n)/SR
    return 0.3*np.sin(2*np.pi*1900*u)*(u < 0.18)
def sizzle(d=0.7):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 9000)*0.25*np.exp(-u*2.5)
add(0.02, whoosh(0.5), 0.6); add(0.05, scratch(), 0.6); add(0.1, hum(1.7), 0.6)
add(wt(1, 'inside'), buzzer()[:int(0.3*SR)], 0.8)
add(sc.st(2) + 0.1, whoosh(0.5), 0.5); add(wt(2, 'inch'), clack(), 0.7)
add(wt(3, 'outside'), whoosh(0.4), 0.5)
add(wt(4, 'pie'), beep(), 0.6); add(sc.T_BURN, sizzle(), 1.0); add(sc.T_BURN, thud(), 0.6)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'dry'), whoosh(0.4), 0.5); add(wt(6, 'pass'), sizzle(0.5), 0.7)
add(sc.T_ICY, clank(), 0.9); add(sc.T_ICY + 0.05, glass(), 0.6)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), beep(), 0.5)
