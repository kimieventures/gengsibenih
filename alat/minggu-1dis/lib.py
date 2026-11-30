# Helper minggu 1 Dis 2026: rangka kertas + hook frame 0 + penutup satu CTA. Guna tbblib.Ep (suara + sari kata).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from tbblib import *
CSS2 = """
.hook{left:60px;right:60px;top:120px;text-align:center;font-family:Fredoka,'Noto Color Emoji',sans-serif;font-size:96px;line-height:1.05;color:#fff;
  -webkit-text-stroke:0;text-shadow:0 6px 0 #000,6px 0 0 #000,-6px 0 0 #000,0 -6px 0 #000,5px 5px 0 #000,-5px -5px 0 #000,5px -5px 0 #000,-5px 5px 0 #000}
.hook em{font-style:normal;background:#FFD400;color:#000;text-shadow:none;padding:0 14px;border-radius:12px}
.sms{left:120px;right:120px;top:520px;background:#fff;border:7px solid #3B2A1A;border-radius:38px;box-shadow:0 12px 0 #3B2A1A;padding:28px 34px;font-size:50px;line-height:1.25}
.sms .h{font-size:30px;color:#888;margin-bottom:10px} .sms u{color:#2463D6}
.lbl{background:#C8473B;color:#fff;font-family:Fredoka,sans-serif;font-size:44px;padding:8px 22px;border-radius:12px}
.bar{left:110px;right:110px;top:560px;height:150px;border:7px solid #3B2A1A;border-radius:26px;overflow:hidden;display:flex;background:#fff;box-shadow:0 10px 0 #3B2A1A}
.bar div{height:100%;display:flex;align-items:center;justify-content:center;font-family:Fredoka,sans-serif;font-size:38px;color:#fff;border-right:4px solid #3B2A1A}
.row{left:110px;right:110px;font-size:52px;display:flex;justify-content:space-between;background:#fff;border:5px solid #3B2A1A;border-radius:22px;padding:14px 26px}
.row b{font-family:Fredoka,sans-serif}
.env{width:270px;height:200px;background:#F2D9A6;border:7px solid #3B2A1A;border-radius:14px;text-align:center;padding-top:40px;font-family:Fredoka,sans-serif;font-size:42px;line-height:1.15;box-shadow:0 10px 0 #3B2A1A}
"""
def hook(t1, html, top=175): return item(0, t1, html, f'top:{top}px', 'hook', 'none')
def rangka(e, chip, label):
    return [item(0, e.T, '', '', 'paper', 'none'),
            item(0, e.END + .2, chip, '', 'epc', 'none'),
            item(0, e.END + .2, label, 'bottom:60px', 'disc', 'none')]
def penutup(e, cta, sub=''):
    t0 = e.END + .2; T = e.T
    return [item(t0, T, f'<img src="{img("GROUP")}" style="width:760px">', 'left:160px;top:300px', '', 'pop', 'bob'),
            big(t0 + .2, T, 'Geng Si Benih', 980, 120, '#3B2A1A', 'up'),
            item(t0 + .4, T, cta, 'left:110px;right:110px;top:1140px;font-size:58px', 'chip', 'pop', 'pulse'),
            item(t0, T, 'Watak & cerita rekaan · ilustrasi · suara AI · bahan pendidikan, bukan nasihat pelaburan', 'bottom:60px', 'disc', 'none')]
def tulis(e, it): e.write(it, CSS2)
