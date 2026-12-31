def quill(d=1.6):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 8000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*5*u)))*0.25
def bell(f=520):
    n = int(1.4*SR); u = np.arange(n)/SR
    return 0.3*sum(np.sin(2*np.pi*f*m*u)*np.exp(-u*(2 + m)) for m in (1, 2.4, 3.9))
def murmur(d=1.4):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 200, 900)*(0.6 + 0.4*np.sin(2*np.pi*3*u))*np.sin(np.pi*u/d)*0.4
def glug(k=4):
    out = np.zeros(int(0.8*SR))
    for j in range(k):
        n = int(0.14*SR); u = np.arange(n)/SR; f = 180 + 60*j
        sig = 0.4*np.sin(2*np.pi*(f + 300*u)*u)*np.exp(-u*18); i0 = int(j*0.17*SR); out[i0:i0+n] += sig[:len(out)-i0]
    return out
add(0.05, scratch(), 0.5)
add(sc.T_ZERO, buzzer(), 0.5)
add(wt(2, 'grandson'), murmur(1.6), 0.6); add(sc.T_1870, bell(), 0.6)
add(wt(3, 0), page(), 0.6)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'signer'), quill(1.6), 0.7); add(sc.T_BILL, page(), 0.6)
add(sc.T_WINE, thud(), 0.9); add(sc.T_WINE + 0.15, glug(), 0.8)
add(sc.T_NEVER, buzzer(), 0.5); add(sc.T_NEVER + 0.3, coins(6), 0.4)
add(wt(8, 0), page(), 0.6)
