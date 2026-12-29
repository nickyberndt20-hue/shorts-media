def creak(d=0.8):
    n = int(d*SR); u = np.arange(n)/SR
    f = 180 + 60*np.sin(2*np.pi*3*u)
    return 0.3*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(rng.standard_normal(n), 300, 2000)*0.6*np.minimum(1, np.minimum(u/0.05, (d - u)/0.1))
def clang():
    n = int(0.6*SR); u = np.arange(n)/SR
    return 0.4*sum(np.sin(2*np.pi*f*u)*np.exp(-u*k) for f, k in ((620, 6), (1310, 8), (2270, 10)))
def neigh(d=0.7):
    n = int(d*SR); u = np.arange(n)/SR
    f = 900 + 500*np.sin(2*np.pi*7*u)*np.exp(-u*2)
    return 0.25*np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, np.minimum(u/0.05, (d - u)/0.2))
def steps(k=5, gap=0.14):
    out = np.zeros(int((k*gap + 0.2)*SR))
    for j in range(k):
        c = clank() if j % 2 == 0 else thud(); i = int(j*gap*SR); m = min(len(c), len(out) - i); out[i:i+m] += 0.5*c[:m]
    return out
add(0.0, creak(1.0), 0.7); add(0.05, scratch(), 0.5)
add(wt(1, 'craned'), creak(0.7), 0.9); add(wt(1, 'horse'), neigh(), 0.6)
add(wt(2, 'movie'), page(), 0.6); add(wt(2, 'advice'), boing(), 0.6)
add(wt(3, '50'), ding(1760), 0.7); add(wt(3, 'spread'), clang(), 0.6)
add(sc.T_FALL + 0.4, clang(), 0.9); add(sc.T_FALL + 0.4, thud(), 0.8)
add(wt(5, 0) - 0.3, drumroll(0.5), 0.5); add(sc.T_NOPE, ding(1568), 0.8)
add(wt(6, 'run'), steps(6), 0.8); add(wt(6, 'mount'), clank(), 0.7)
add(wt(7, 'stirrup'), clang(), 0.5); add(sc.T_UP + 0.45, thud(), 0.8); add(sc.T_UP + 0.45, neigh(), 0.6)
add(wt(8, 0), page(), 0.6); add(wt(9, 0), creak(0.8), 0.5)
