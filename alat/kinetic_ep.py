# Video "kinetic explainer" 9:16 (gaya kertas krim + teks besar + cip kata kunci + kad ikon + watak), narasi, tanpa muzik.
# Guna: python3 kinetic_ep.py <ep.json>
# ep.json: {"out": "...mp4", "handle": "@gengsibenih", "pin": "teks CTA tetap", "label": "...",
#           "scenes": [{"line": "teks besar", "say": "narasi", "chips": ["A","B","C"], "icon": "🧮", "char": "T_idea"}]}
import asyncio, base64, json, os, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cgi_ep import tts, dt, FONT

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
WARNA = ['#1E1E1E', '#2E7D32', '#F5C04A', '#FFFFFF']
POS = [(5, 36), (60, 33), (6, 61), (58, 63)]

HTML = """<!doctype html><html><head><meta charset=utf-8><style>
*{box-sizing:border-box}body{margin:0;width:432px;height:768px;overflow:hidden;font-family:Poppins,Arial,sans-serif;
background:#EFEBDD;background-image:radial-gradient(#d9d4c2 1px,transparent 1px);background-size:9px 9px;position:relative}
.no{position:absolute;left:30px;top:44px;font:700 12px monospace;color:#555}
.h{position:absolute;right:26px;top:96px;font:700 12px Poppins;color:#333}.h:before{content:'';display:inline-block;width:8px;height:8px;border-radius:50%;background:#F5A623;margin-right:6px}
.line{position:absolute;left:30px;right:26px;top:118px;font-weight:800;font-size:33px;line-height:1.12;color:#111;letter-spacing:-.5px}
.chip{position:absolute;padding:7px 14px;border-radius:20px;font-weight:800;font-size:13px;border:2px solid #111;box-shadow:3px 3px 0 #111;white-space:nowrap}
.card{position:absolute;left:50%;top:48%;transform:translate(-50%,-50%) rotate(-2deg);width:150px;height:150px;background:#fff;border:3px solid #111;border-radius:14px;
box-shadow:6px 6px 0 #111;display:flex;align-items:center;justify-content:center;font-size:76px}
.ch{position:absolute;right:22px;bottom:-4px;height:165px}
.hid{opacity:0}
</style></head><body><div class=no>// NO</div><div class=h>HANDLE</div><div class=line>LINE</div>CHIPS<div class="card STEPC">ICON</div><img class="ch" src="CHAR"></body></html>"""

def frame(pg, sc, i, step, handle, path):
    chips = ''
    for k, c in enumerate(sc.get('chips', [])[:4]):
        x, y = POS[k]; bg = WARNA[k % len(WARNA)]; fg = '#fff' if bg in ('#1E1E1E', '#2E7D32') else '#111'
        chips += f'<div class="chip {"hid" if step < 1 else ""}" style="left:{x}%;top:{y}%;background:{bg};color:{fg};transform:rotate({(-3, 2, 3, -2)[k]}deg)">{c}</div>'
    ch = os.path.join(HERE, 'img', sc.get('char', 'T_idea') + '.png')
    h = (HTML.replace('NO', '%02d' % (i + 1)).replace('HANDLE', handle).replace('LINE', sc['line']).replace('CHIPS', chips)
         .replace('STEPC', 'hid' if step < 2 else '').replace('ICON', sc.get('icon', '💡')).replace('CHAR', 'data:image/png;base64,' + base64.b64encode(open(ch, 'rb').read()).decode()))
    pg.set_content(h); pg.wait_for_timeout(250); pg.screenshot(path=path)

def main(p):
    ep = json.load(open(p)); tmp = tempfile.mkdtemp(); segs = []; t = 0.0
    durs = [asyncio.run(tts(sc['say'], f'{tmp}/a{i}.mp3'))[0] for i, sc in enumerate(ep['scenes'])]
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 432, 'height': 768}, device_scale_factor=2.5)
        for i, sc in enumerate(ep['scenes']):
            a = f'{tmp}/a{i}.mp3'; dur = durs[i] + 0.3
            imgs = []
            for st in range(3):
                f = f'{tmp}/s{i}_{st}.png'; frame(pg, sc, i, st, ep.get('handle', '@gengsibenih'), f); imgs.append(f)
            parts = [min(0.6, dur * 0.2), min(1.0, dur * 0.25)]; parts.append(dur - sum(parts))
            v = f'{tmp}/v{i}.mp4'; inp = []; fc = []
            for k, (im, du) in enumerate(zip(imgs, parts)):
                inp += ['-loop', '1', '-t', f'{du:.3f}', '-i', im]
                fc.append(f'[{k}]scale={W}:{H},fps={FPS},format=yuv420p[p{k}]')
            fc.append(''.join(f'[p{k}]' for k in range(3)) + 'concat=n=3:v=1:a=0[v]')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inp + ['-i', a, '-filter_complex', ';'.join(fc) + f';[3]apad=pad_dur=0.3[a]',
                '-map', '[v]', '-map', '[a]', '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-ar', '44100', v], check=True)
            segs.append(v); t += dur
        b.close()
    lst = f'{tmp}/l.txt'; open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    raw = f'{tmp}/raw.mp4'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw], check=True)
    f = []
    if ep.get('pin'): f.append(dt(tmp, ep['pin'], min(44, int(1500 / max(1, len(ep['pin'])))), 1390, 2.5, t, box='0x5FA82E@0.95', border=0, color='white'))
    f.append(dt(tmp, ep['label'], min(30, int(1900 / max(1, len(ep['label'])))), 1860, border=3))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-filter_complex', ','.join(f) + '[v];[0:a]loudnorm=I=-16:TP=-1.5[a]',
        '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', ep['out']], check=True)
    print(ep['out'], round(t, 1), 's')

if __name__ == '__main__': main(sys.argv[1])
