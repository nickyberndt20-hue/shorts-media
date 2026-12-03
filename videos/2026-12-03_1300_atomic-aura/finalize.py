"""Join the rendered parts + mix.wav into final.mp4 and verify (aura edit: voice/timing checks skipped, duration must be 38.0 s)."""
import subprocess, json, sys, os
parts = ['shots/part0.mp4', 'shots/part1.mp4']
missing = [p for p in parts if not os.path.exists(p)]
if missing: sys.exit(f'missing: {missing}')
open('list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run = lambda *a: subprocess.run(list(a), check=True)
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'video_only.mp4')
run('ffmpeg', '-v', 'error', '-y', '-i', 'video_only.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
    '-crf', '22', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', '38.0', '-movflags', '+faststart', 'final.mp4')
err = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'final.mp4', '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_type,width,height,r_frame_rate,duration',
                                  '-of', 'json', 'final.mp4'], capture_output=True, text=True).stdout)
v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in info['streams'] if s['codec_type'] == 'audio']
dur = float(info['format']['duration']); size = int(info['format']['size'])
ok = (not err) and v['width'] == 1080 and v['height'] == 1920 and bool(a) and abs(dur - 38.0) < 0.1 and size < 45_000_000
print(json.dumps(dict(ok=ok, duration=dur, v_dur=v.get('duration'), a_dur=a[0].get('duration') if a else None, size_mb=round(size/1e6, 1),
                      w=v['width'], h=v['height'], fps=v['r_frame_rate'], decode_errors=err[:300])))
run('ffmpeg', '-v', 'error', '-y', '-i', 'final.mp4', '-vf', 'fps=1/2,scale=216:384,tile=10x2', '-frames:v', '1', 'contact_sheet.jpg')
if not ok: sys.exit(1)
