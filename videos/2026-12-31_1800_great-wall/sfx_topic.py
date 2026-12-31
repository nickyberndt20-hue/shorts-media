def hum(d=1.6, f=90):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.18*(np.sin(2*np.pi*f*u) + 0.5*np.sin(2*np.pi*f*1.5*u))*np.sin(np.pi*u/d)
def beep(f=1200, d=0.12):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.25*np.sin(2*np.pi*f*u)*np.minimum(1, (d-u)/0.02)
def whoosh(d=0.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 300, 3000)*np.sin(np.pi*u/d)**2*0.4
add(0.05, scratch(), 0.5); add(0.0, hum(2.0), 0.6)
add(sc.T_CANT, buzzer(), 0.5)
add(sc.T_1932, page(), 0.7); add(wt(2, 'myth'), ding(1046), 0.4)
add(sc.T_WIDE, thud(), 0.7)
add(sc.T_HOSE, beep(), 0.5); add(sc.T_FIELD - 0.2, whoosh(0.8), 0.8)
add(wt(5, 'astronaut'), hum(1.4, 110), 0.5)
add(wt(6, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
for k in range(3): add(sc.T_2003 + 0.25*k, beep(900 + 150*k), 0.4)
add(sc.T_NOTHING, buzzer(), 0.6)
add(wt(8, 0), page(), 0.6)
