def gush(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return bp(rng.standard_normal(n), 350, 3500)*(0.7 + 0.3*np.sin(2*np.pi*9*u))*np.minimum(1, u*12)*np.minimum(1, (d-u)/0.25)*0.5
def glug(k=3):
    out = np.zeros(int((0.14*k + 0.3)*SR))
    for j in range(k):
        n = int(0.13*SR); u = np.arange(n)/SR; i0 = int(j*0.14*SR); out[i0:i0+n] += 0.6*np.sin(2*np.pi*(160*u + 500*u*u))*np.exp(-u*14)
    return out
def buzzfly(d=1.2):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.12*np.sign(np.sin(2*np.pi*(190*u + 2*np.sin(2*np.pi*2.5*u))))*(0.5 + 0.5*np.sin(2*np.pi*1.7*u))
add(0.02, gush(2.0), 1.2); add(0.05, splat(), 1.0); add(0.9, thud(), 0.8); add(wt(1, 0), gush(2.2), 0.8); add(wt(1, 'water'), splat(), 1.1); add(wt(2, 'dirty'), splat(), 1.0); add(wt(2, 'dirty'), buzzfly(0.9), 1.0); add(wt(2, 'everyone'), glug(6), 1.1); add(wt(2, 'beer'), cheer(0.7), 0.8)
for w_ in ('three', 'things', 'kill'): add(wt(3, w_) - 0.08, thud(), 1.2); add(wt(3, w_), splat(), 0.6)
add(wt(4, 0), ding(1568), 0.9); add(wt(4, 'laid'), clank(), 0.9); add(wt(4, 'pipes'), clank(), 1.0); add(wt(4, 'pipes') + 0.1, gush(1.0), 0.6); add(wt(4, 'clean'), gush(1.0), 0.9); add(wt(5, 0), ding(1760), 0.9); add(wt(5, 'schoolbook'), page(), 1.4); add(wt(5, 'thousand'), page(), 1.2)
add(wt(6, 'ale'), clank(), 0.6); add(wt(6, 'ale') + 0.2, glug(3), 1.0); add(wt(6, 'water'), splat(), 0.7); add(wt(6, 'water') + 0.2, glug(3), 0.9); add(wt(7, 0), ding(1976), 0.9); add(wt(7, 'fines'), buzzer()[:int(0.35*SR)], 0.8); add(wt(8, 'spoil'), splat(), 1.3); add(wt(8, 'you'), coins(14), 1.2); add(wt(8, 'big'), coins(14), 1.2)
add(wt(9, 0), buzzfly(1.4), 1.1); add(sc.T_BALL, cheer(1.2), 1.2); add(sc.T_BALL + 0.1, clank(), 0.9); add(wt(11, 'loved'), cheer(0.9), 1.0); add(wt(11, 'beer'), glug(3), 1.0); add(wt(11, 'lunch'), fanfare(), 0.9); add(wt(12, 'good'), ding(1976), 1.0); add(wt(12, 'bad'), buzzer()[:int(0.3*SR)], 0.8)
add(wt(13, 0), gush(2.0), 0.35); add(wt(14, 0), gush(1.5), 0.6)
