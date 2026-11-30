import sys; sys.path.insert(0, '..'); from lib import *
e = Ep('ep8'); S, E, w, T = e.S, e.E, e.w, e.T
SMS = '<div class="h">💬 SMS · 12:04 am</div>📦 Parcel anda <b>TERTAHAN</b>. Bayar <b>RM1.50</b> untuk kemas kini alamat:<br><u>link-palsu.xx/parcel</u>'
it = rangka(e, '📓 DIARI DUIT TUNAS · EP 8', 'Watak & cerita rekaan · ilustrasi · bahan pendidikan')
it += [hook(S[1], 'RM1.50 je…<br>tapi akaun boleh<br><em>KOSONG</em> 😳'),
       item(0, E[1], SMS, '', 'sms', 'none'),
       item(0, E[1], 'ILUSTRASI', 'left:700px;top:480px;transform:rotate(6deg);font-size:30px', 'lbl', 'none'),
       ch(0, E[1], 'T_phone', 360, 920, 420, 'none', 'bob')]
it += [item(S[2], E[2], '<div class="h">🔗 link-palsu.xx/parcel</div>Nombor kad: ____<br>Tarikh luput: ____<br>CVV: ___<br><b>Kod OTP: ______</b>', '', 'sms', 'drop'),
       item(w(2, 'scam'), E[2], 'SCAM 🚩', 'left:330px;top:1120px;font-size:90px;transform:rotate(-7deg)', 'lbl', 'pop', 'shake'),
       ch(S[2], E[2], 'T_shock', 640, 860, 380, 'right', 'shake')]
it += [item(S[3], E[3], '<h3 style="font-family:Fredoka;font-size:58px;margin-bottom:14px">✅ Cara selamat</h3>1. Jangan klik link SMS<br>2. Buka app / laman kurier <b>sendiri</b><br>3. Taip nombor tracking sendiri<br>4. Tertipu? <b style="color:#C8473B">NSRC 997</b>', 'left:90px;right:90px;top:430px;font-size:50px;line-height:1.35;text-align:left', 'card', 'pop'),
       ch(S[3], E[3], 'K_perisai', 380, 960, 380, 'up', 'bob')]
it += penutup(e, 'Belajar kenal scam PERCUMA 🛡️<br>Link di bio')
tulis(e, it)
