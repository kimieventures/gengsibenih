# Hikayat Benih: Belalang & Semut versi 12.12 (dongeng rekaan, 2D emoji). Angka contoh.
import sys; sys.path.insert(0, '..'); from lib import *
e = Ep('belalang', {3: 0.3, 7: 0.4, 10: 0.3}); S, E, w, T = e.S, e.E, e.w, e.T
it = rangka(e, '🌾 HIKAYAT BENIH', 'Dongeng & watak rekaan · angka contoh · bahan pendidikan')
it += [hook(S[1], 'Gaji RM600.<br>Habis dalam <em>12 minit</em> 😱'),
       emo(0, E[0], '🦗', 380, 640, 300, 'none', 'wig'),
       item(0, E[0], '💰 RM600', 'left:300px;right:300px;top:1020px;font-size:70px', 'card', 'none'),
       emo(0, E[0], '🌾', 80, 900, 160, 'none', ''), emo(0, E[0], '🌾', 860, 900, 160, 'none', '')]
it += [item(S[1], E[1], '<div style="font-family:Fredoka;font-size:52px;color:#C8473B">⚡ FLASH SALE 12.12</div><div style="font-size:90px;font-family:Fredoka">00:00</div>', 'left:220px;right:220px;top:420px', 'card', 'drop'),
       item(w(1, 'dua', 2), E[1], '⏰ 12 minit kemudian…', 'left:180px;right:180px;top:860px;font-size:60px', 'chip', 'pop')]
it += [emo(S[2], E[2], '🛒', 180, 520, 260, 'pop', 'wig'), emo(S[2], E[2], '🦗', 560, 540, 260, 'pop', 'shake'),
       item(S[2], E[2], '👛 Baki: <b style="color:#C8473B">RM0</b>', 'left:250px;right:250px;top:900px;font-size:70px', 'card', 'pop', 'pulse')]
envs = [(4, 'PERLU', 'RM300', '🎒', '#F2D9A6'), (5, 'SIMPAN', 'RM150', '🏦', '#CFE8C2'), (6, 'SERONOK', 'RM150', '🛍️', '#F8CFC8')]
it += [emo(S[3], E[6], '🐜', 430, 960, 200, 'pop', 'bob')]
for k, (i, a, b, ic, c) in enumerate(envs):
    it.append(item(S[3] + k * 0.3, E[6], '✉️', f'left:{90 + k*315}px;top:520px;background:{c};font-size:90px;padding-top:40px', 'env', 'pop'))
    it.append(item(S[i], E[6], f'{ic}<br>{a}<br><b>{b}</b>', f'left:{90 + k*315}px;top:520px;background:{c}', 'env', 'pop'))
it += [item(w(6, 'habis'), E[6], 'Habis sampul = STOP ✋', 'left:160px;right:160px;top:800px;font-size:56px;background:#C8473B', 'chip', 'pop', 'pulse')]
it += [item(S[7], E[8], '<div style="font-family:Fredoka;font-size:70px">📅 JANUARI</div><div style="font-size:52px">🎒 Yuran sekolah: <b>RM300</b></div>', 'left:150px;right:150px;top:420px', 'card', 'drop'),
       emo(S[7], E[8], '🦗', 200, 800, 240, 'pop', 'shake'), emo(S[7], E[7], '😵‍💫', 470, 760, 140, 'pop', 'wig'),
       item(S[8], E[8], 'Pinjam sikit? 🥺', '', 'bub', 'pop').replace('style="', 'style="left:420px;top:780px;width:540px;')]
it += [emo(S[9], E[9], '🐜', 420, 330, 220, 'pop', 'bob'),
       item(S[9], E[9], '<div style="font-size:54px">🛍️ Sale: <b>setiap bulan</b> 🔁</div><div style="font-size:54px;margin-top:14px">🎒 Yuran: <b style="color:#C8473B">tak boleh tunggu</b> ⏳</div>', 'left:90px;right:90px;top:640px;text-align:left', 'card', 'pop')]
it += [item(S[10] - 0.3, E[10], '<h2>1 BENIH HARI NI 🌱</h2><p>Bahagi duit dulu,<br>baru belanja.</p>', '', 'cop', 'pop'),
       ch(S[10], E[10], 'T_thumb', 400, 1000, 300, 'pop', 'bob')]
it += penutup(e, 'Korang Belalang<br>ke Semut? Komen 👇')
tulis(e, it)
