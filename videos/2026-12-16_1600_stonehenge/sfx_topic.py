def magic_(d=0.9):
    n = int(d*SR); u = np.arange(n)/SR
    return 0.22*sum(np.sin(2*np.pi*f*(1 + 0.25*u)*u)*np.exp(-np.maximum(0, u - k*0.08)*6)*(u > k*0.08) for k, f in enumerate((880, 1175, 1480, 1760, 2350)))
def drag(d=0.7):
    n = int(d*SR); u = np.arange(n)/SR
    return lpf(rng.standard_normal(n), 420)*np.sin(np.pi*u/d)*(0.6 + 0.4*np.sin(2*np.pi*9*u))*1.4
add(0.25, magic_(), 1.2); add(wt(1, 'wizard'), magic_(), 1.2); add(wt(1, 'wizard') + 0.05, thud(), 0.8); add(wt(2, 'druids'), ding(520), 0.8)
for k in ('a', 'b', 'c'): add(wt(3, k), ding(1175), 0.7)
x = wt(3, 'guess') + 0.1
while x < sc.st(4) - 0.1: add(x, tick(), 2.2); x += 0.2
add(wt(4, '1136'), page(), 1.0); add(wt(4, 'merlin'), magic_(), 1.2); add(wt(5, 'fan'), page(), 1.2); add(wt(5, 'called'), boing(), 0.7)
add(wt(6, '1600'), page(), 0.9); add(wt(6, 'scholars'), ding(1320), 0.4); add(wt(7, 'white'), ding(440), 0.6); add(wt(9, 'nope'), buzzer()[:int(0.35*SR)], 0.6)
for k in range(9): add(wt(9, 'two') + k*0.08, tick(), 1.6)
add(sc.T_C, ding(1568), 1.0); add(sc.T_C + 0.1, cheer(0.9), 0.8); add(wt(10, 'stone'), drag(), 1.0); add(wt(10, 'dragged'), drag(0.9), 1.3); add(wt(10, 'giants'), thud(), 1.2)
for k in range(6): add(wt(11, 'stone') + k*0.24, thud(), 0.5)
add(wt(12, 'sunset'), bells(), 1.2)
