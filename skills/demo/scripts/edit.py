# Usage: python3 -I edit.py <take> <out.mp4>  -- <take> is the path recorder.js saved to, without an extension.
# Removes every cut the recording marked and encodes H.264. Needs ffmpeg and ffprobe.
# Playwright records the page at its CSS viewport size and pads the rest of the frame grey when
# recordVideo.size is larger, ignoring deviceScaleFactor. So this always crops to the viewport,
# upscales 2x, and refuses to finish if the output still has a padded edge.
import json, subprocess, sys
take, out = sys.argv[1], sys.argv[2]
d = json.load(open(f'{take}.marks.json'))
vp = d.get('viewport', {'width': 390, 'height': 844})
W, H = vp['width'], vp['height']


def video_lag():
    # recorder.js shows a green screen that ends at d['sync']. Find its last frame in the video.
    # The video starts late by the difference, so without this a cut would begin after its first frames.
    fps = 50
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', '6', '-i', f'{take}.webm', '-vf', f'fps={fps},crop={W}:{H}:0:0,scale=1:1:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    green = [i for i in range(len(raw) // 3) if raw[i*3] < 90 and raw[i*3+1] > 180 and raw[i*3+2] < 90]
    if not green: sys.exit('FAIL: no sync screen in the take, so the cuts cannot be trusted. Record it again with recorder.js')
    return d['sync'] - (green[-1] + 1) / fps


lag = video_lag()
end = {m['label']: m['t'] for m in d['marks']}['end']
# These can show private details from their first frame, so nothing of them is kept. Any other cut
# keeps 0.3s, to show the tap that began it.
CUT_FROM_FIRST_FRAME = {'sign in', 'manual'}
MARGIN = 0.15  # the two clocks still differ by a few frames
segs, cur = [], d['start']
for c in sorted(d['cuts'], key=lambda c: c['s']):
    stop = c['s'] - MARGIN if c['label'] in CUT_FROM_FIRST_FRAME else c['s'] + 0.3
    if stop > cur: segs.append((cur, stop))
    cur = c['e']
segs.append((cur, end))
segs = [(round(a - lag, 2), round(b - lag, 2)) for a, b in segs if b - a > 0.05]
if not segs: sys.exit('FAIL: the cuts cover the whole take, so there is nothing left to show')
total = sum(b - a for a, b in segs)

crop = f"crop={W}:{H}:0:0,scale={W*2}:{H*2}:flags=lanczos,"
fc = ";".join(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS[v{i}]" for i, (a, b) in enumerate(segs))
fc += ";" + "".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0,{crop}fps=30,fade=t=in:st=0:d=0.4,fade=t=out:st={max(total-0.6, 0):.2f}:d=0.6,format=yuv420p[out]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{take}.webm', '-filter_complex', fc, '-map', '[out]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)


def padded_edge_share(path, t):
    # Share of near-mid-grey pixels in the right and bottom 4% strips of one frame.
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout
    w, h = W * 2, H * 2
    sx, sy = int(w * 0.96), int(h * 0.96)
    px = [raw[y * w + x] for y in range(h) for x in range(sx, w, 3)] + [raw[y * w + x] for y in range(sy, h) for x in range(0, w, 3)]
    return sum(110 <= p <= 145 for p in px) / len(px)


probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', out], capture_output=True, text=True, check=True).stdout.strip()
assert probe == f'{W*2},{H*2}', f'output is {probe}, expected {W*2}x{H*2}'
checks = [round(total * f, 2) for f in (0.2, 0.4, 0.6, 0.8)]
bad = [(t, s) for t in checks if (s := padded_edge_share(out, t)) > 0.6]
if bad:
    sys.exit(f'FAIL: {out} has a grey padded edge at {bad}; page is not filling the frame')
print('segments', segs, 'total', round(total, 2), 'frame check ok at', checks)
