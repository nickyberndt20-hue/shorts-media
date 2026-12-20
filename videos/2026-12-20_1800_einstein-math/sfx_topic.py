def chalk(d=0.5):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 2500, 8000)*(0.4 + 0.6*(np.sin(2*np.pi*9*u) > 0))*0.5*np.minimum(1, (d - u)/0.05)
def haha(k=4):
    out = np.zeros(int((0.16*k + 0.2)*SR))
    for j in range(k):
        n = int(0.12*SR); u = np.arange(n)/SR; f = 230 - 12*j; i0 = int(j*0.16*SR); out[i0:i0+n] += 0.4*(np.sin(2*np.pi*f*u) + 0.6*np.sin(2*np.pi*2*f*u) + 0.4*np.sin(2*np.pi*4*f*u))*np.sin(np.pi*u/0.12)
    return out
def press(k=5):
    out = np.zeros(int((0.14*k + 0.4)*SR)); c = clank()
    for j in range(k): i0 = int(j*0.14*SR); out[i0:i0+len(c)] += c*0.6
    return out
add(0.02, fanfare(), 0.9); add(0.1, chalk(1.2), 0.9); add(wt(1, 'never'), page(), 1.2); add(wt(1, 'never') + 0.08, buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'crushed'), thud(), 1.4); add(wt(1, 'crushed') + 0.05, cheer(1.0), 1.2)
add(wt(2, 0), press(7), 1.0); add(wt(2, 'newspaper'), page(), 1.4); add(wt(2, 'flunked'), buzzer()[:int(0.3*SR)], 0.8); add(wt(3, 'laughed'), haha(6), 1.3); add(wt(3, 'calculus'), ding(1760), 1.1); add(wt(3, 'calculus') + 0.1, chalk(0.7), 0.8); add(wt(3, 'fifteen'), fanfare(), 0.7)
add(wt(4, 0), tick(), 1.0); [add(wt(4, 0) + 0.25*k, tick(), 1.2) for k in range(1, 5)]; add(sc.T_STAMP, thud(), 1.6); add(sc.T_STAMP + 0.02, clank(), 0.8)
add(wt(5, 0), drumroll(1.0), 0.6); add(sc.T_BALL, ding(1568), 1.2); add(wt(7, 'his'), page(), 1.2); add(wt(7, 'brilliant'), fanfare(), 1.0)
for k in range(5): add(wt(7, 'languages') + 0.06 + 0.2*k, thud(), 0.9)
add(wt(7, 'sank'), splat(), 1.3); add(wt(8, 'two'), boing(), 1.0); add(wt(9, 0), chalk(1.0), 0.7); add(wt(10, 0), fanfare(), 0.6)
