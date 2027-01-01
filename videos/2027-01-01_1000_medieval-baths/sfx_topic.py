def splash(d=0.7):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 400, 5000)*np.exp(-u*6)*0.6 + 0.3*np.sin(2*np.pi*(300 - 200*u)*u)*np.exp(-u*12)
def horn(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR; env = np.minimum(1, u/0.05)*np.exp(-u*1.5)
    return 0.25*env*sum(np.sign(np.sin(2*np.pi*233*m*u))/m for m in (1, 2, 3))
def hammer(k=3):
    out = np.zeros(int(0.7*SR))
    for j in range(k):
        n = int(0.08*SR); u = np.arange(n)/SR; i0 = int(j*0.2*SR)
        out[i0:i0+n] += (bp(rng.standard_normal(n), 800, 4000)*0.6 + 0.5*np.sin(2*np.pi*160*u))*np.exp(-u*40)
    return out
add(0.05, splash(), 0.6)
add(sc.T_THIRTY, splash(0.5), 0.5)
add(wt(2, 'criers'), horn(), 0.6); add(sc.T_HOT, bells(), 0.5)
add(sc.T_WEEK, splash(0.5), 0.5)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8); add(sc.T_NOPE + 0.1, hammer(), 0.8)
add(sc.T_1500, thud(), 0.8)
add(sc.T_DISEASE, groan(0.8), 0.5); add(sc.T_OUT, splash(0.8), 0.7)
add(wt(8, 0), page(), 0.6)
