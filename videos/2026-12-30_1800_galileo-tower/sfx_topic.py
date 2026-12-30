def whistle(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.22*np.sin(2*np.pi*(1800*u - 500*u*u))*np.minimum(1, u/0.05)*np.exp(-u*0.8)
def quill(d=1.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 8000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*5*u)))*0.25
def bell(f=520):
    n = int(1.4*SR); u = np.arange(n)/SR
    return 0.3*sum(np.sin(2*np.pi*f*m*u)*np.exp(-u*(2 + m)) for m in (1, 2.4, 3.9))
add(0.0, whistle(0.7), 0.6); add(0.05, scratch(), 0.5)
add(sc.T_NEVER, buzzer(), 0.5)
add(wt(2, 'student'), quill(1.6), 0.7); add(wt(2, 'decades'), page(), 0.6)
add(wt(3, 'pisa'), buzzer(), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'dutch'), bell(), 0.6)
add(sc.T_LAND - 1.6, whistle(1.5), 0.7); add(sc.T_LAND, thud(), 1.0); add(sc.T_LAND + 0.02, thud(), 0.9)
add(wt(8, 0), page(), 0.6)
