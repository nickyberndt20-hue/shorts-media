def chatter(d=1.0, rate=13.0):
    n = int(d*SR); x = np.zeros(n)
    for k in range(int(d*rate)):
        i = int(k/rate*SR)
        if i + 600 < n: u = np.arange(600)/SR; x[i:i+600] += 0.6*np.sin(2*np.pi*(900 + 300*(k % 2))*u)*np.exp(-u*90)
    return x
add(0.02, chatter(1.8), 0.8); add(sc.T_NEVER, buzzer()[:int(0.3*SR)], 0.8); add(wt(1, 'wood'), clack(), 0.9)
add(wt(2, 'one'), ding(1760), 0.7); add(wt(3, 'hippo'), groan(0.6), 0.6); add(wt(3, 'cow'), boing(), 0.5); add(wt(3, 'lead'), clank(), 0.9)
add(wt(4, 'human'), thud(), 1.0); add(wt(5, 'ledger'), page(), 0.7); add(wt(5, 'teeth'), coins(6), 0.5)
add(wt(6, 'made'), scratch(), 0.5); add(wt(7, 0) - 0.3, drumroll(0.6), 0.5)
add(sc.T_BALL, buzzer()[:int(0.35*SR)], 0.9); add(wt(8, 'wine'), splat(), 0.8); add(wt(8, 'wood'), clack(), 0.9)
add(wt(9, 0), page(), 0.6); add(wt(10, 0), fanfare(), 0.6)
