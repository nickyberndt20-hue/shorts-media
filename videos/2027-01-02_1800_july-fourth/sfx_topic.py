def boomf():
    n = int(0.7*SR); u = np.arange(n)/SR
    return (np.sin(2*np.pi*(60 + 60*np.exp(-u*10))*u)*np.exp(-u*5) + bp(rng.standard_normal(n), 800, 6000)*np.exp(-u*7)*0.5)*0.6
def quill(d=0.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 7000)*(0.5 + 0.5*np.abs(np.sin(2*np.pi*7*u)))*np.sin(np.pi*u/d)*0.35
def gavel():
    n = int(0.25*SR); u = np.arange(n)/SR
    return (0.7*np.sin(2*np.pi*220*u) + bp(rng.standard_normal(n), 500, 3000)*0.8)*np.exp(-u*30)
for k in range(3): add(0.05 + k*0.55, boomf(), 0.5)
add(sc.T_NOBODY, buzzer(), 0.45)
add(sc.T_NOTES, page(), 0.7)
add(sc.T_APPROVED, gavel(), 0.9); add(sc.T_APPROVED + 0.18, gavel(), 0.7); add(sc.T_APPROVED + 0.3, cheer(0.9), 0.35)
add(sc.T_AUG, page(), 0.8)
add(sc.T_FANCY + 0.2, quill(0.9), 0.6)
add(wt(6, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(sc.T_LATER, tick(), 0.8); add(sc.T_NEVER, buzzer(), 0.4)
add(wt(8, 0), page(), 0.6)
