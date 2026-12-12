import sys, os, subprocess, time, numpy as np
from PIL import Image
import gl3d, scene as sc, overlay as ov

W, H, FPS = 1080, 1920, 30
r = gl3d.Renderer(W, H); sc.build(r)
BG = (0.86, 0.91, 0.97)
LDIR = (0.45, -0.75, -0.50)

def frame(t):
    e, tg, f, name = sc.camera(t)
    sc.wj.reset()                                   # Wojak heads (PIPELINE.md 2f)
    items = sc.scene_items(r, t, {'eye': e})
    parts = sc.particles(t)
    fog = (90.0, 420.0)
    img = r.render(items, e, tg, f, BG, LDIR, particles=parts, fog=fog, shadow=sc.SHADOW[name])
    img = sc.wj.draw(img, r)                        # draw the Wojak heads on top of the 3D figures
    return ov.compose(img, t, r)

if sys.argv[1] == 'still':
    for ts in sys.argv[2:]:
        t = float(ts); t0 = time.time(); im = frame(t)
        Image.fromarray(im).save(f'still_{t:05.2f}.jpg', quality=90); print(t, round(time.time()-t0, 2), 's')
else:
    names = [x['name'] for x in sc.SHOTS] if sys.argv[1] == 'all' else sys.argv[1:]
    for name in names:
        s = [x for x in sc.SHOTS if x['name'] == name][0]
        f0 = round(s['t0']*FPS); f1 = round(s['t1']*FPS)
        tmp = f'shots/{name}.tmp.mp4'
        os.makedirs('shots', exist_ok=True)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        t0 = time.time()
        for fi in range(f0, f1):
            p.stdin.write(frame(fi/FPS).tobytes())
        p.stdin.close(); rc = p.wait()
        if rc == 0: os.replace(tmp, f'shots/{name}.mp4')
        print(name, f1-f0, 'frames', round(time.time()-t0, 1), 's', 'rc', rc, flush=True)
