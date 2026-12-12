"""Join rendered shots + mix.wav into final.mp4 (upload quality) and verify it.
Usage: python3 finalize.py   (run inside the video folder after render.py all + audio.py)"""
import subprocess, json, sys, os
import scene as sc
names = [x['name'] for x in sc.SHOTS]
missing = [n for n in names if not os.path.exists(f'shots/{n}.mp4')]
if missing: sys.exit(f'missing shots: {missing}')
open('list.txt', 'w').write(''.join(f"file 'shots/{n}.mp4'\n" for n in names))
run = lambda *a: subprocess.run(list(a), check=True)
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'video_only.mp4')
# owner's avatar bottom-left, moving with the voice (owner request 2026-12-10, Shorts only; set AVATAR = False to skip)
AVATAR = False
sys.path.insert(0, '/home/claude/shorts-media/assets/avatar')
# reaction memes at key beats (owner request 2026-12-10, see PIPELINE.md 3.7b and assets/memes/memes.py for which face fits which beat)
from memeplan import MEMES   # fill the list in memeplan.py (audio.py uses it too for the meme SFX)
import memeplan; VERDICT = getattr(memeplan, 'VERDICT', None)   # Wojak verdict card (PIPELINE.md 2f)
sys.path.insert(0, '/home/claude/shorts-media/assets/memes')
layers = []         # (overlay file, (x, y))
if AVATAR:
    import avatar
    layers.append((avatar.make('voice.wav' if os.path.exists('voice.wav') else 'mix.wav', out='avatar.mov'), avatar.POS))
if MEMES:
    import memes
    vdur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'video_only.mp4'],
                                capture_output=True, text=True).stdout)
    layers += memes.make(MEMES, vdur)
if VERDICT:
    import memes
    vdur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'video_only.mp4'],
                                capture_output=True, text=True).stdout)
    v0, vd, vl, vr = VERDICT[:4]
    layers.append(memes.verdict(v0, vd, vdur, vl, vr, *(VERDICT[4:5])))
if layers:
    ins, chain, last = [], '', '0:v'
    for i, (f, (x, y)) in enumerate(layers):
        ins += ['-i', f]; chain += f'[{last}][{i+2}:v]overlay={x}:{y}:eof_action=pass[o{i}];'; last = f'o{i}'
    vf = [*ins, '-filter_complex', chain.rstrip(';'), '-map', f'[{last}]']
else:
    vf = ['-map', '0:v']
run('ffmpeg', '-v', 'error', '-y', '-i', 'video_only.mp4', '-i', 'mix.wav', *vf, '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
    '-crf', '24', '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'final.mp4')
# checks
err = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'final.mp4', '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_type,width,height,r_frame_rate',
                                  '-of', 'json', 'final.mp4'], capture_output=True, text=True).stdout)
v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in info['streams'] if s['codec_type'] == 'audio']
dur = float(info['format']['duration']); size = int(info['format']['size'])
ok = (not err) and v['width'] == 1080 and v['height'] == 1920 and a and 15 < dur < 60 and size < 45_000_000
print(json.dumps(dict(ok=ok, duration=dur, size_mb=round(size/1e6, 1), w=v['width'], h=v['height'], fps=v['r_frame_rate'], audio=bool(a), decode_errors=err[:300])))
run('ffmpeg', '-v', 'error', '-y', '-i', 'final.mp4', '-vf', 'fps=1/2.5,scale=216:384,tile=10x2', '-frames:v', '1', 'contact_sheet.jpg')
if not ok: sys.exit(1)
