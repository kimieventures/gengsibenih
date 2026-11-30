# Bisnes Explained ala Tunas: Kedai Kopi Pucuk (REKAAN). Konsep margin untung. Angka contoh.
import sys; sys.path.insert(0, '..'); from lib import *
e = Ep('kopi', {2: 0.2, 8: 0.3, 11: 0.3}); S, E, w, T = e.S, e.E, e.w, e.T
it = rangka(e, '🏪 BISNES EXPLAINED ALA TUNAS', 'Kedai, watak & angka rekaan · bahan pendidikan, bukan nasihat pelaburan')
it += [hook(S[1], 'Kopi RM1.<br>Untung berapa <em>SEN</em>? ☕'),
       item(0, E[0], '<div style="font-family:Fredoka;font-size:56px">🏪 KEDAI KOPI PUCUK</div><div style="font-size:30px;color:#888">kedai rekaan</div><div style="font-size:66px;margin-top:16px">☕ <b>RM1</b> / cawan</div><div style="font-size:54px;margin-top:6px">× 200 cawan sehari</div>', 'left:150px;right:150px;top:520px', 'card', 'none'),
       ch(0, E[0], 'P_wave', 380, 930, 400, 'none', 'bob')]
it += [big(S[1], E[1], 'RM200<br>sehari! 🤑', 560, 150, '#3E7D1F', 'pop', 'pulse'),
       ch(S[1], E[1], 'T_idea', 380, 930, 400, 'up', 'bob')]
segs = [(3, 35, '#8B5A2B', 'Bahan', '☕ Kopi, susu, gula'), (4, 10, '#8C8C8C', 'Cawan', '🥤 Cawan & straw'),
        (5, 25, '#2F6DB5', 'Sewa', '🏠 Sewa & elektrik'), (6, 20, '#8A4FBF', 'Gaji', '👩‍🍳 Gaji pembantu')]
bar = ''.join(f'<div style="width:{p}%;background:{c}">{p}¢</div>' for _, p, c, _, _ in segs) + '<div style="width:10%;background:#3E9B2F;border-right:0">10¢</div>'
it += [big(S[2], E[2], '🔍 RM1 = 100 sen', 360, 84, '#3B2A1A', 'pop'),
       item(S[2], E[9], '<div style="font-family:Fredoka;font-size:40px;text-align:center">Ke mana RM1 pergi?</div>', 'left:110px;right:110px;top:470px', '', 'fade')]
# bar terbina sedikit demi sedikit (topeng putih mengecil)
for k, (i, p, c, lab, desc) in enumerate(segs):
    it.append(item(S[i], E[9], f'<span>{desc}</span><b style="color:{c}">−{p} sen</b>', f'top:{760 + k*95}px', 'row', 'left'))
left = [100, 65, 55, 30, 10]
masks = ''.join(item(S[segs[k][0]] if k < 4 else 0, (S[segs[k + 1][0]] if k < 3 else E[9]), '', f'left:{110 + 7 + int(966 * (100 - left[k + 1]) / 100)}px;right:117px;top:567px;height:136px;background:#fff', '', 'none') for k in range(4))
it.append(item(S[2], E[9], bar, '', 'bar', 'fade'))
it.append(item(S[2], S[3], '', 'left:117px;right:117px;top:567px;height:136px;background:#fff', '', 'none'))
it.append(masks)
it += [item(S[7], E[9], '<span>✅ Untung bersih</span><b style="color:#3E9B2F">10 sen</b>', 'top:1140px;border-color:#3E9B2F;background:#EAF6E0', 'row', 'pop', 'pulse'),
       ch(S[7], E[7], 'T_shock', 760, 140, 280, 'pop', 'shake')]
it += [item(S[8], E[8], '<div style="font-size:50px">10 sen ÷ RM1 =</div><div style="font-family:Fredoka;font-size:120px;color:#3E9B2F">10%</div><div style="font-family:Fredoka;font-size:60px">MARGIN UNTUNG</div>', 'left:200px;right:200px;top:170px;background:#FFF;z-index:5', 'card', 'pop')]
it += [item(S[9], E[9], '<div style="font-size:52px">Jualan <b>RM200</b> → untung <b style="color:#3E9B2F">RM20</b> sehari</div>', 'left:90px;right:90px;top:200px', 'card', 'pop')]
it += [item(S[10], E[10], '<h3 style="font-family:Fredoka;font-size:58px;margin-bottom:16px">📄 Penyata kewangan (contoh)</h3><div style="display:flex;justify-content:space-between;font-size:50px"><span>Hasil (jualan)</span><b>RM73,000</b></div><div style="display:flex;justify-content:space-between;font-size:50px;color:#888"><span>− Kos & belanja</span><b>RM65,700</b></div><div style="display:flex;justify-content:space-between;font-size:54px;border-top:5px solid #3B2A1A;margin-top:12px;padding-top:12px;color:#3E9B2F"><span>Untung bersih 👈</span><b>RM7,300</b></div>', 'left:90px;right:90px;top:430px;text-align:left', 'card', 'pop'),
       ch(S[10], E[10], 'K_buku', 380, 950, 360, 'up', 'bob')]
it += [item(S[11] - 0.3, E[11], '<h2>1 BENIH HARI NI 🌱</h2><p>Jualan besar ≠<br>untung besar</p>', '', 'cop', 'pop'),
       ch(S[11], E[11], 'T_thumb', 400, 1000, 300, 'pop', 'bob')]
it += penutup(e, 'Cuba 3 hari PERCUMA 🌱<br>Link di bio')
tulis(e, it)
