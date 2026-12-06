
/* ===== Pek Alat Pelabur (bonus pembaca Mula Kecil di Bursa) — 6 Dis 2026 =====
 * binaPekAlat(): cipta Google Sheet templat (milik akaun ini), kongsi "sesiapa dengan pautan boleh lihat",
 * simpan ID dalam PEK_ALAT_ID. Pembeli guna pautan /copy untuk buat salinan sendiri (data mereka peribadi).
 * Semua alat: pengguna isi data sendiri. Tiada nama saham, tiada isyarat. */
function pekAlatUrl_() { const id = cfg_('PEK_ALAT_ID'); return id ? 'https://docs.google.com/spreadsheets/d/' + id + '/copy' : ''; }

function binaPekAlat() {
  if (cfg_('PEK_ALAT_ID')) { Logger.log('Sudah ada: ' + pekAlatUrl_()); return; }
  const ss = SpreadsheetApp.create('Pek Alat Pelabur · Geng Si Benih');
  const HIJAU = '#5FA82E', KREM = '#FFF6E5', KUNING = '#FFF2B3', COKLAT = '#3B2A1A', LEMBUT = '#E4F3D6';
  const tajuk = (sh, t, sub) => {
    sh.setHiddenGridlines(true); sh.getRange('A1:H1').merge().setValue(t).setFontSize(18).setFontWeight('bold').setFontColor(COKLAT).setBackground(KREM);
    sh.getRange('A2:H2').merge().setValue(sub).setFontColor('#5E4B37').setWrap(true).setBackground(KREM);
    sh.setRowHeight(1, 36); sh.setRowHeight(2, 40);
  };
  const input = r => r.setBackground(KUNING).setBorder(true, true, true, true, false, false, COKLAT, SpreadsheetApp.BorderStyle.SOLID);
  const PENAFIAN = 'Bahan pendidikan, bukan nasihat pelaburan. Alat ini tidak mencadangkan saham untuk dibeli atau dijual. Kadar & yuran ialah contoh; sentiasa semak nota kontrak dan caj broker anda.';

  // ---------- 1. Mula ----------
  const mula = ss.getSheets()[0]; mula.setName('Mula');
  tajuk(mula, '🌱 Pek Alat Pelabur', 'Bonus pembaca modul Mula Kecil di Bursa. Kotak KUNING = isi sendiri. Kotak lain dikira automatik.');
  const isi = [
    ['Tab', 'Guna untuk', 'Rujukan modul'],
    ['Kos Bursa', 'Kira kos beli & jual sebenar, untung bersih, harga pulang modal, jadual nilai belian minimum', 'Hari 11–12'],
    ['Skor 100', '4 tapisan + skor 100 mata untuk syarikat pilihan ANDA sendiri', 'Hari 26'],
    ['Sejarah Skor', 'Simpan skor setiap kali anda menilai, supaya nampak perubahan', 'Hari 26'],
    ['Jurnal', 'Rekod setiap keputusan: sebab, had rugi, perasaan, pelajaran', 'Hari 28'],
    ['7 Peraturan', 'Perlembagaan peribadi anda. Isi, tandatangan, semak setiap 6 bulan', 'Hari 21'],
    ['', '', ''],
    ['Cara mula', '1) Fail > Buat salinan (jika belum). 2) Isi kotak kuning sahaja. 3) Simpan nota kontrak sebenar anda.', ''],
    ['Penafian', PENAFIAN, '']];
  mula.getRange(4, 1, isi.length, 3).setValues(isi).setWrap(true).setVerticalAlignment('top');
  mula.getRange(4, 1, 1, 3).setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff');
  mula.setColumnWidth(1, 130); mula.setColumnWidth(2, 460); mula.setColumnWidth(3, 130);

  // ---------- 2. Kos Bursa ----------
  const k = ss.insertSheet('Kos Bursa');
  tajuk(k, '🧮 Pengira Kos Bursa', 'Untung bermula selepas tolak kos PERGI (beli) DAN BALIK (jual).');
  const kIn = [
    ['Harga beli seunit (RM)', 0.5], ['Bilangan lot (1 lot = 100 unit)', 1], ['Harga jual seunit (RM) — pilihan', 0.55],
    ['Brokeraj (%)', 0.1], ['Caj minimum brokeraj (RM)', 8], ['Jenis', 'REIT / ETF / waran (+SST 8%)']];
  k.getRange('A4:B9').setValues(kIn); input(k.getRange('B4:B9'));
  k.getRange('B9').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Saham biasa (tiada SST)', 'REIT / ETF / waran (+SST 8%)'], true).build());
  k.getRange('B4').setNumberFormat('0.000'); k.getRange('B6').setNumberFormat('0.000');
  const kOut = [
    ['Unit', '=B5*100'],
    ['Nilai belian (RM)', '=B4*B11'],
    ['Brokeraj beli', '=MAX(B12*B7/100,B8)'],
    ['SST atas brokeraj', '=IF(LEFT(B9,4)="REIT",B13*0.08,0)'],
    ['Yuran penjelasan 0.03% (maks RM1,000)', '=MIN(B12*0.0003,1000)'],
    ['Duti setem (RM1 setiap RM1,000 atau sebahagiannya, maks RM1,000)', '=MIN(ROUNDUP(B12/1000,0),1000)'],
    ['KOS BELI', '=SUM(B13:B16)'],
    ['Kos beli sebagai % modal', '=IF(B12>0,B17/B12,0)'],
    ['Nilai jualan (RM)', '=B6*B11'],
    ['KOS JUAL', '=IF(B19>0,MAX(B19*B7/100,B8)*IF(LEFT(B9,4)="REIT",1.08,1)+MIN(B19*0.0003,1000)+MIN(ROUNDUP(B19/1000,0),1000),0)'],
    ['Untung kasar (RM)', '=B19-B12'],
    ['UNTUNG BERSIH masuk poket (RM)', '=IF(B19>0,B19-B12-B17-B20,"")'],
    ['Harga jual minimum untuk pulang modal (anggaran)', '=IF(B11>0,(B12+B17+B20)/B11,0)'],
    ['Harga perlu naik untuk pulang modal', '=IF(B4>0,B23/B4-1,0)']];
  k.getRange(11, 1, kOut.length, 2).setValues(kOut);
  k.getRange('B12:B17').setNumberFormat('"RM"#,##0.00'); k.getRange('B19:B22').setNumberFormat('"RM"#,##0.00');
  k.getRange('B18').setNumberFormat('0.0%'); k.getRange('B24').setNumberFormat('0.0%'); k.getRange('B23').setNumberFormat('"RM"0.000');
  [17, 20, 22].forEach(r => k.getRange(r, 1, 1, 2).setFontWeight('bold').setBackground(LEMBUT));
  k.getRange('A26').setValue('NILAI BELIAN MINIMUM YANG MASUK AKAL (guna brokeraj, caj minimum & jenis di atas)').setFontWeight('bold');
  k.getRange('A27:C27').setValues([['Nilai belian (RM)', 'Kos beli (RM)', 'Kos % modal']]).setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff');
  const nilai = [50, 100, 250, 500, 1000, 2000, 5000, 10000];
  k.getRange(28, 1, nilai.length, 3).setValues(nilai.map((n, i) => {
    const r = 28 + i;
    return [n, '=MAX(A' + r + '*$B$7/100,$B$8)*IF(LEFT($B$9,4)="REIT",1.08,1)+MIN(A' + r + '*0.0003,1000)+MIN(ROUNDUP(A' + r + '/1000,0),1000)', '=B' + r + '/A' + r];
  }));
  k.getRange('A28:B35').setNumberFormat('"RM"#,##0.00'); k.getRange('C28:C35').setNumberFormat('0.0%');
  k.getRange('C28:C35').setBackground(null);
  const cf = k.getConditionalFormatRules();
  cf.push(SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(0.01).setBackground('#F8D7D3').setRanges([k.getRange('C28:C35'), k.getRange('B18')]).build());
  cf.push(SpreadsheetApp.newConditionalFormatRule().whenNumberLessThanOrEqualTo(0.01).setBackground(LEMBUT).setRanges([k.getRange('C28:C35'), k.getRange('B18')]).build());
  k.setConditionalFormatRules(cf);
  k.getRange('A37').setValue('Peraturan 4 Si Benih: KOS < 1%. Merah = kos melebihi 1% modal. ' + PENAFIAN).setWrap(true).setFontColor('#5E4B37');
  k.getRange('A37:C37').merge(); k.setRowHeight(37, 60);
  k.setColumnWidth(1, 380); k.setColumnWidth(2, 170); k.setColumnWidth(3, 110);

  // ---------- 3. Skor 100 ----------
  const s = ss.insertSheet('Skor 100');
  tajuk(s, '🔎 Semak Senarai Skor 100', 'Untuk ANDA SENDIRI menilai syarikat pilihan anda secara tersusun. Skor bukan isyarat beli; ia rekod pemikiran anda.');
  s.getRange('A4:B5').setValues([['Nama syarikat (pilihan anda)', ''], ['Tarikh nilai', new Date()]]); input(s.getRange('B4:B5'));
  s.getRange('B5').setNumberFormat('dd/mm/yyyy');
  s.getRange('A7:D7').setValues([['LANGKAH 1: 4 TAPISAN (gagal satu = berhenti)', 'Lulus / Gagal', 'Soalan', 'Contoh: Kopi Kampung Berhad (rekaan)']]).setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff');
  const tap = [
    ['Kecairan', '', 'Didagangkan aktif setiap hari?', 'Lulus'],
    ['Untung', '', 'Untung bersih kebanyakan tahun kebelakangan?', 'Lulus'],
    ['Hutang', '', 'Hutang tidak berlebihan berbanding ekuiti?', 'Lulus (hutang/ekuiti 0.3)'],
    ['Kos lot', '', 'Belian anda mampu melepasi tahap kos 1%? (tab Kos Bursa)', 'Lulus']];
  s.getRange(8, 1, 4, 4).setValues(tap); input(s.getRange('B8:B11'));
  s.getRange('B8:B11').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Lulus', 'Gagal'], true).build());
  s.getRange('A12').setValue('Keputusan tapisan'); s.getRange('B12:D12').merge()
    .setFormula('=IF(COUNTIF(B8:B11,"Gagal")>0,"BERHENTI: gagal tapisan, tak perlu skor",IF(COUNTIF(B8:B11,"Lulus")=4,"Lulus semua tapisan → teruskan Langkah 2","Isi keempat-empat tapisan"))').setFontWeight('bold');
  s.getRange('A14:E14').setValues([['LANGKAH 2: SKOR 100 MATA', 'Maks', 'Soalan panduan', 'Markah anda', 'Contoh (rekaan)']]).setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff');
  const sk = [
    ['Kualiti', 40, 'ROE konsisten 5 tahun? Untung tumbuh? Perniagaan anda faham dalam satu ayat?', '', 32],
    ['Nilai', 20, 'PE munasabah berbanding sejarah & sektor? Bukan sekadar "murah"?', '', 12],
    ['Dividen', 20, 'Dividen dibayar dari untung sebenar? Rekod konsisten?', '', 16],
    ['Trend', 10, 'Arah jangka panjang (zoom out), bukan seminggu?', '', 7],
    ['Pandangan luar', 10, 'Faham hujah laporan awam & laporan tahunan? Ada risiko yang anda tak faham?', '', 6]];
  s.getRange(15, 1, 5, 5).setValues(sk); input(s.getRange('D15:D19'));
  for (let r = 15; r <= 19; r++) s.getRange(r, 4).setDataValidation(SpreadsheetApp.newDataValidation().requireNumberBetween(0, s.getRange(r, 2).getValue()).setHelpText('0 hingga markah maksimum').build());
  s.getRange('A20:E20').setValues([['JUMLAH', 100, '', '=IF(COUNTIF(B8:B11,"Gagal")>0,"—",SUM(D15:D19))', '=SUM(E15:E19)']]).setFontWeight('bold').setBackground(LEMBUT);
  s.getRange('A22').setValue('Ingat: skor 73 hari ini boleh jadi 55 tahun depan bila data berubah. Jangan ubah markah supaya syarikat kegemaran nampak bagus. Simpan setiap skor dalam tab "Sejarah Skor". ' + PENAFIAN).setWrap(true).setFontColor('#5E4B37');
  s.getRange('A22:E22').merge(); s.setRowHeight(22, 70);
  [180, 110, 420, 110, 130].forEach((w, i) => s.setColumnWidth(i + 1, w)); s.getRange('C8:C19').setWrap(true);

  // ---------- 4. Sejarah Skor ----------
  const h = ss.insertSheet('Sejarah Skor');
  tajuk(h, '📈 Sejarah Skor', 'Satu baris setiap kali anda menilai. Bandingkan skor yang sama dari masa ke masa.');
  h.getRange('A4:J4').setValues([['Tarikh', 'Syarikat', 'Tapisan (Lulus/Gagal)', 'Kualiti /40', 'Nilai /20', 'Dividen /20', 'Trend /10', 'Pandangan luar /10', 'Jumlah /100', 'Nota (apa berubah?)']]).setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff').setWrap(true);
  h.getRange('A5:H5').setValues([[new Date(), 'Kopi Kampung Berhad (contoh rekaan)', 'Lulus', 32, 12, 16, 7, 6]]);
  h.getRange('J5').setValue('Contoh dari modul Hari 26');
  h.getRange('I5:I104').setFormulaR1C1('=IF(COUNT(R[0]C[-5]:R[0]C[-1])=0,"",IF(R[0]C[-6]="Gagal","—",SUM(R[0]C[-5]:R[0]C[-1])))');
  h.getRange('A5:A104').setNumberFormat('dd/mm/yyyy'); input(h.getRange('A6:H40')); h.getRange('J6:J40').setBackground(KUNING);
  h.setFrozenRows(4); h.setColumnWidth(2, 220); h.setColumnWidth(10, 260);

  // ---------- 5. Jurnal ----------
  const j = ss.insertSheet('Jurnal');
  tajuk(j, '📒 Jurnal Pelaburan', 'Jurnal menilai KEPUTUSAN, bukan sekadar HASIL. Catat untung DAN rugi. Baca 10 minit setiap hujung bulan.');
  j.getRange('A4:B7').setValues([
    ['Jumlah keputusan dicatat', '=COUNTA(A11:A500)'],
    ['Ikut 7 Peraturan (%)', '=IFERROR(COUNTIF(K11:K500,"Ya")/COUNTA(K11:K500),"")'],
    ['Purata perasaan (1 tenang – 5 FOMO/panik)', '=IFERROR(AVERAGE(I11:I500),"")'],
    ['Keputusan semasa FOMO/panik (perasaan 4–5)', '=COUNTIF(I11:I500,">=4")']]);
  j.getRange('B5').setNumberFormat('0%'); j.getRange('B6').setNumberFormat('0.0'); j.getRange('A4:B7').setBackground(LEMBUT).setFontWeight('bold');
  j.getRange('A10:L10').setValues([['Tarikh', 'Instrumen', 'Beli/Jual', 'Harga (RM)', 'Unit', 'Kos (RM)', 'Sebab (tesis)', 'Had rugi (RM)', 'Perasaan 1–5', 'Semak semula pada', 'Ikut 7 Peraturan?', 'Pelajaran (isi bila semak semula)']])
    .setFontWeight('bold').setBackground(HIJAU).setFontColor('#fff').setWrap(true);
  j.getRange('A11:L11').setValues([[new Date(), 'Syarikat rekaan', 'Beli', 1.2, 500, 9.8, 'Untung tumbuh, hutang rendah', 1.02, 3, '3 bulan', 'Ya', 'Contoh dari modul Hari 28']]);
  j.getRange('C11:C500').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Beli', 'Jual'], true).build());
  j.getRange('I11:I500').setDataValidation(SpreadsheetApp.newDataValidation().requireNumberBetween(1, 5).setHelpText('1 tenang, 3 biasa, 5 FOMO/panik').build());
  j.getRange('K11:K500').setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Ya', 'Tidak'], true).build());
  j.getRange('A11:A500').setNumberFormat('dd/mm/yyyy'); input(j.getRange('A12:L60'));
  j.setFrozenRows(10); [100, 150, 80, 90, 70, 80, 240, 100, 90, 120, 110, 260].forEach((w, i) => j.setColumnWidth(i + 1, w));

  // ---------- 6. 7 Peraturan ----------
  const p = ss.insertSheet('7 Peraturan');
  tajuk(p, '📜 7 Peraturan Peribadi Si Benih', 'Peraturan yang baik membosankan. Semak setiap 6 bulan; ubah hanya bila tenang.');
  const pr = [
    ['1. TAPAK DULU', 'Dana kecemasan penuh sebelum melabur.', ''],
    ['2. DUIT SENDIRI SAHAJA', 'Tiada pinjaman, contra atau margin.', ''],
    ['3. FAHAM SEBELUM BELI', 'Boleh terangkan perniagaan dalam satu ayat.', ''],
    ['4. KOS < 1%', 'Tak beli jumlah yang kosnya melebihi 1% modal (tab Kos Bursa).', ''],
    ['5. HAD SAIZ', 'Tiada satu saham melebihi ___% portfolio. Isi →', 20],
    ['6. HAD RUGI', 'Semak semula bila jatuh ___% atau bila tesis berubah. Isi →', 10],
    ['7. TIADA TIP', 'Keputusan berdasarkan kajian sendiri dan dicatat dalam jurnal.', ''],
    ['', '', ''], ['Tandatangan', '', ''], ['Tarikh', new Date(), ''], ['Semak semula pada', '=B13+182', '']];
  p.getRange(4, 1, pr.length, 3).setValues(pr); p.getRange('A4:A14').setFontWeight('bold');
  input(p.getRange('C8:C9')); input(p.getRange('B12:B13')); p.getRange('B13:B14').setNumberFormat('dd/mm/yyyy');
  p.getRange('A16').setValue('Had saiz dalam RM untuk portfolio:').setFontWeight('bold'); p.getRange('B16').setValue(5000); input(p.getRange('B16'));
  p.getRange('A17').setValue('Had maksimum satu saham (RM)'); p.getRange('B17').setFormula('=B16*C8/100').setNumberFormat('"RM"#,##0');
  p.getRange('A18').setValue('Risiko maksimum satu saham jika had rugi dicapai (RM)'); p.getRange('B18').setFormula('=B17*C9/100').setNumberFormat('"RM"#,##0');
  p.setColumnWidth(1, 300); p.setColumnWidth(2, 420); p.setColumnWidth(3, 80);

  DriveApp.getFileById(ss.getId()).setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
  ss.setActiveSheet(mula);
  P.setProperty('PEK_ALAT_ID', ss.getId());
  log_('pek_alat', ss.getId());
  Logger.log('Pek Alat: ' + ss.getUrl() + '\nSalinan: ' + pekAlatUrl_());
}
