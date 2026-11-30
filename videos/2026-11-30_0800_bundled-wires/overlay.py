from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math, re
import scene as sc

W, H = 1080, 1920
F_CAP = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 84)
F_LAB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 34)
F_BIG = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 58)
YELLOW = (255, 210, 63, 255)

# ---- caption groups ----
GROUPS = []
for s in sc.TM['sents']:
    ws = [w for w in sc.WORDS if w['s'] == s['i']]
    cur = []
    for w in ws:
        cur.append(w)
        clause_end = w['w'].endswith((',', '.', '?', '!'))
        if len(cur) == 3 or clause_end or (len(cur) == 2 and sum(len(x['w']) for x in cur) > 17):
            GROUPS.append(cur); cur = []
    if cur: GROUPS.append(cur)
for i, gp in enumerate(GROUPS):
    gp_end = GROUPS[i+1][0]['t0'] if i+1 < len(GROUPS) else gp[-1]['t1']+0.6
    if gp_end - gp[-1]['t1'] > 0.5: gp_end = gp[-1]['t1'] + 0.35
    for w in gp: w['g_end'] = gp_end

def clean(w): return re.sub(r'[.,?!]', '', w).upper()

def draw_caption(img, t):
    gp = None
    for g in GROUPS:
        if g[0]['t0'] - 0.05 <= t < g[0]['g_end']: gp = g
    if gp is None: return
    words = [clean(w['w']) for w in gp]
    cur = max([i for i, w in enumerate(gp) if w['t0'] - 0.05 <= t] or [0])
    age = t - gp[0]['t0']
    sc_ = 0.86 + 0.14*min(1, age/0.09) + 0.03*math.sin(min(1, age/0.15)*math.pi)
    space = 22
    sizes = [F_CAP.getbbox(w) for w in words]
    widths = [b[2]-b[0] for b in sizes]
    tw = sum(widths) + space*(len(words)-1)
    layer = Image.new('RGBA', (tw+80, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    x = 40
    for i, w in enumerate(words):
        col = YELLOW if i == cur else (255, 255, 255, 255)
        d.text((x - sizes[i][0], 30), w, font=F_CAP, fill=col, stroke_width=7, stroke_fill=(15, 15, 18, 255))
        x += widths[i] + space
    sh = Image.new('RGBA', layer.size, (0, 0, 0, 0)); sh.putalpha(layer.split()[3].point(lambda v: v*0.45))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    nw, nh = int(layer.width*sc_), int(layer.height*sc_)
    layer = layer.resize((nw, nh), Image.LANCZOS); sh = sh.resize((nw, nh), Image.LANCZOS)
    cx, cy = W//2, int(H*0.655)
    img.alpha_composite(sh, (cx-nw//2+4, cy-nh//2+8)); img.alpha_composite(layer, (cx-nw//2, cy-nh//2))

# ---- labels ----
def L(text, t0, t1, anchor, dot, off=(140, -120), screen=None):
    return dict(text=text, t0=t0, t1=t1, anchor=anchor, dot=dot, off=off, screen=screen)
G = (80, 200, 110); Rr = (235, 80, 70); B = (90, 150, 255); Y = (255, 196, 60); WH = (230, 230, 230)
wt = sc.wt
st, en = sc.st, sc.en
def BIG(text, t0, t1, dot, y=520): d = L(text, t0, t1, None, dot, screen=(540, y)); d['big'] = True; return d
LABELS = [
    BIG('*CRACKLE*', 0.25, wt(0, 'leaking')-0.05, B),
    BIG('ENERGY LEAKING', wt(0, 'leaking'), en(0)+0.05, Rr),
    L('HIGH VOLTAGE', wt(1, 'voltage'), wt(1, 'break')-0.05, 'wire', Y, off=(60, 520)),
    BIG('AIR BREAKS DOWN', wt(1, 'break'), en(1)+0.05, Rr),
    BIG('CORONA', wt(2, 'corona'), wt(2, 'wastes')-0.05, B),
    BIG('WASTED POWER', wt(2, 'wastes'), en(2)+0.05, Rr),
    L('WATER DROPS', wt(3, 'droplets'), en(3)+0.05, 'drop', B, off=(60, 430)),
    BIG('EVEN WORSE', wt(3, 'worse'), en(3)+0.05, Rr, y=460),
    BIG('THICKER WIRE', wt(4, 'thicker'), wt(4, 'weaker')-0.05, Y),
    BIG('WEAKER FIELD \u2713', wt(4, 'weaker'), en(4)+0.05, G),
    BIG('\u2715 NOT EVEN CLOSE', wt(5, 'not'), en(5)+0.05, Rr),
    BIG('HEAVY', wt(6, 'heavy'), wt(6, 'bigger')-0.05, Rr),
    BIG('BIGGER TOWERS', wt(6, 'bigger'), en(6)+0.05, Rr),
    BIG('???', wt(7, 'wild'), en(7)+0.05, Y),
    BIG('2', wt(8, 'two'), wt(8, 'three')-0.05, Y),
    BIG('3', wt(8, 'three'), wt(8, 'four')-0.05, Y),
    BIG('4 WIRES', wt(8, 'four'), en(8)+0.05, G),
    BIG('MORE CORONA??', wt(9, 'more'), en(9)+0.05, Rr),
    BIG('NOPE.', wt(10, 'nope'), wt(10, 'packed')-0.05, G),
    BIG('SHARED CHARGE', wt(10, 'share'), wt(10, 'drops')-0.05, Y),
    BIG('FIELD DROPS \u2193', wt(10, 'drops'), en(10)+0.05, G),
    BIG('WIND', wt(11, 'wind'), wt(11, 'slam')-0.05, B),
    BIG('CLASH!', wt(11, 'slam'), en(11)+0.05, Rr),
    BIG('SPACER DAMPER', wt(12, 'spacer'), en(12)+0.05, G),
    L('SPACER', wt(12, 'spacer')+0.3, en(12)+0.05, 'spacer', Y, off=(140, 500)),
    BIG('LOOK UP \u2191', wt(13, 'spot'), 99, Y),
]

def pill(img, x, y, text, dot, a, s_, big=False):
    d0 = ImageDraw.Draw(img)
    FNT = F_BIG if big else F_LAB
    bb = FNT.getbbox(text); tw = bb[2]-bb[0]; th = 58 if big else 34
    padx, pady = (32, 20) if big else (22, 14)
    w = tw + padx*2 + (44 if big else 30); h = th + pady*2
    lay = Image.new('RGBA', (w+20, h+20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, 10+w, 10+h), radius=h//2, fill=(28, 30, 34, int(225*a)), outline=(255, 255, 255, int(60*a)), width=2)
    dr = 13 if big else 8
    d.ellipse((10+padx-2, 10+h//2-dr, 10+padx-2+2*dr, 10+h//2+dr), fill=(*dot, int(255*a)))
    d.text((10+padx+(44 if big else 30)-bb[0], 10+pady-bb[1]+1), text, font=FNT, fill=(255, 255, 255, int(255*a)))
    if s_ != 1:
        lay = lay.resize((max(1, int(lay.width*s_)), max(1, int(lay.height*s_))), Image.LANCZOS)
    img.alpha_composite(lay, (int(x-lay.width/2), int(y-lay.height/2)))

def draw_labels(img, t, r):
    anc = sc.anchors(t)
    d = ImageDraw.Draw(img)
    for lb in LABELS:
        if not (lb['t0'] <= t < lb['t1']): continue
        age = t-lb['t0']; rem = lb['t1']-t
        a = min(1, age/0.12, rem/0.15)
        u = min(1, age/0.28)
        s_ = 1 + 0.18*math.sin(u*math.pi)*(1-u) if u < 1 else 1
        s_ *= 0.6 + 0.4*min(1, age/0.12)
        if lb['screen']:
            x, y = lb['screen']
            if lb.get('big'):
                s2 = 0.4 + 0.6*min(1, age/0.09) + 0.25*math.sin(min(1, age/0.22)*math.pi)
                rot = 0
                pill(img, x, y, lb['text'], lb['dot'], a, s2, big=True)
            else:
                pill(img, x + 160 - 160*min(1, age/0.15)**0.5 + 0, y, lb['text'], lb['dot'], a, s_)
            continue
        p = r.project(anc[lb['anchor']])
        if p is None: continue
        px, py = p
        tx = min(W-200, max(200, px+lb['off'][0])); ty = min(H-260, max(260, py+lb['off'][1]))
        lu = min(1, age/0.25)
        ex, ey = px + (tx-px)*lu, py + (ty-py)*lu
        d.line((px, py, ex, ey), fill=(255, 255, 255, int(220*a)), width=4)
        d.ellipse((px-9, py-9, px+9, py+9), fill=(*lb['dot'], int(255*a)), outline=(255, 255, 255, int(255*a)), width=3)
        if lu > 0.5: pill(img, tx, ty, lb['text'], lb['dot'], a*min(1, (lu-0.5)*2.5), s_)

def vignette():
    y, x = np.mgrid[0:H, 0:W]
    dx = (x/W-0.5)*1.0; dy = (y/H-0.5)*1.0
    v = 1 - 0.38*np.clip((dx*dx+dy*dy)*1.6-0.12, 0, 1)
    return v[..., None].astype('f4')
VIG = vignette()

def draw_arrows(img, t, r):
    d = ImageDraw.Draw(img)
    for p0, p1, col, a in sc.arrows(t):
        q0 = r.project(p0); q1 = r.project(p1)
        if q0 is None or q1 is None or a <= 0.01: continue
        v = np.array(q1) - np.array(q0); L_ = np.linalg.norm(v)
        if L_ < 8: continue
        u = v/L_; nrm = np.array([-u[1], u[0]]); hd = min(34, L_*0.45)
        tip = np.array(q1); base = tip - u*hd
        A_ = int(255*a)
        d.line((*q0, *base), fill=(20, 20, 24, int(A_*0.5)), width=16)
        d.line((*q0, *base), fill=(*col, A_), width=10)
        d.polygon([tuple(tip+u*4), tuple(base+nrm*hd*0.75), tuple(base-nrm*hd*0.75)], fill=(*col, A_), outline=(20, 20, 24, int(A_*0.5)))

def compose(frame, t, r):
    ff = frame.astype('f4')*VIG
    for (ti, s_) in sc.IMPACTS:
        d = t - ti
        if 0 <= d < 0.14 and s_ >= 0.8: ff = ff + (255 - ff)*0.55*s_*(1 - d/0.14)
    for ti in sc.GLITCH:
        d = t - ti
        if 0 <= d < 0.28:
            k = int(22*(1 - d/0.28)) + 2
            ff[:, :, 0] = np.roll(ff[:, :, 0], k, axis=1); ff[:, :, 2] = np.roll(ff[:, :, 2], -k, axis=1)
            band = int((t*97) % 1) 
            y0 = int((math.sin(t*131)*0.5+0.5)*(H-200)); ff[y0:y0+120] = np.roll(ff[y0:y0+120], k*3, axis=1)
    if sc.shot_of(t)[1] in ('hook', 'voltage', 'corona', 'rain'):
        ff = ff*np.array([0.42, 0.46, 0.62], 'f4')
    if sc.shot_of(t)[1] == 'insane':
        u = sc.ss(sc.st(8), sc.wt(8, 'insane'), t)
        ff = ff*(1 - 0.35*u*(1-VIG[..., 0:1]*0 ) * (1.0 - 0.0)) if False else ff*(1 - 0.3*u) + 0
    gl = sc.glows(t)
    if gl:
        lay = Image.new('L', (W//2, H//2), 0); dl = ImageDraw.Draw(lay)
        core = Image.new('L', (W//2, H//2), 0); dc = ImageDraw.Draw(core)
        fl = 0.75 + 0.25*math.sin(t*41)
        for p, s_ in gl:
            q = r.project(p)
            if q is None: continue
            x, y = q[0]/2, q[1]/2; rr = 9*s_
            dl.ellipse((x-rr, y-rr, x+rr, y+rr), fill=int(200*fl))
            dc.ellipse((x-2.2*s_, y-2.2*s_, x+2.2*s_, y+2.2*s_), fill=255)
        halo = np.asarray(lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H)), 'f4')/255
        cr = np.asarray(core.filter(ImageFilter.GaussianBlur(1.2)).resize((W, H)), 'f4')/255
        ff = ff + halo[..., None]*np.array([120, 150, 255], 'f4')*1.3 + cr[..., None]*np.array([200, 215, 255], 'f4')
    f = ff.clip(0, 255).astype(np.uint8)
    img = Image.fromarray(f).convert('RGBA')
    draw_arrows(img, t, r)
    draw_labels(img, t, r)
    draw_caption(img, t)
    return np.asarray(img.convert('RGB'))
