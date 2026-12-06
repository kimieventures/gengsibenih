# Panduan Tools Kandungan & Peraturan Video Harian — GSB / Kimie Ventures
Dikemas kini: 6 Dis 2026 (keputusan Azizul). Semua agent GSB & Affiliate ikut dokumen ini.

## A. Peraturan video harian (WAJIB setiap video)
1. **Objek**: ada benda konkrit di skrin (kalkulator, cawan kopi, troli, senarai sekolah, emas, telefon). Bukan teks semata-mata.
2. **Pencerita / persona**: satu watak tetap bercakap. GSB = "Abang Benih" (wajah CGI Azizul, bank gambar `alat/img/cgi/`) atau watak Tunas/Kuntum/Pucuk. Affiliate = Si Sampul (#BabDuit).
3. **Masalah → penyelesaian**: 0–2 s hook nombor/masalah; 2–15 s masalah sebenar; 15–30 s penyelesaian (demo alat / langkah); 30–40 s CTA.
4. **Skrip & narasi**: tulis skrip penuh setiap babak; suara narator (edge-tts Osman/Yasmin) + sari kata 3 perkataan. **Tiada muzik latar umum** (narasi + bunyi tap sahaja).
5. **CTA dengan link — letak di 5 tempat, bukan sekadar ada:**
   - Jalur hijau tetap dari saat 3 hingga akhir: "Kalkulator <topik> PERCUMA · link di profil".
   - CTA bersuara di 3 s terakhir: "Save video ni. Kalkulator percuma, link di profil."
   - Kad CTA akhir (kuning) + nama alat.
   - Kapsyen baris 1 = hook, baris 2 = "🧮 Kalkulator percuma 👉 link di bio" (TikTok/IG), FB = link dalam KOMEN PERTAMA sahaja (bukan kapsyen).
   - Threads: link terus dalam post (`?s=th&v=<topik>`), gambar 4 keping tangkapan skrin alat.
   - Link sentiasa padan topik video (`?v=kopi|lot|reit|emas|kecil`) supaya penonton terus nampak kalkulator yang sama.
6. **Hook yang berjaya mesti terus sambung ke link**: hook = soalan nombor yang hanya dijawab oleh kalkulator ("Turun 20%, kena naik berapa?" → jawapan + "kira nombor korang sendiri, link di profil").
7. Pematuhan: angka contoh, tiada nama saham/broker/kedai emas, tiada janji untung, tiada statistik rekaan, label "angka contoh · suara AI · bahan pendidikan".

## B. Jimat token & kuota (tiada belanja — tiada modal pusingan lagi)
| Kerja | Tool utama (percuma/kuota sedia ada) | Claude digunakan untuk |
|---|---|---|
| Idea 30 hari | InteractiveLink "Generator Prompt Konten" → tampal di Gemini (percuma) | Pilih & semak pematuhan |
| Skrip TikTok/Threads/FB | ViralKaya mod **Bisnes** (GSB) / **Affiliate** (Bab Duit) — kuota 600/bulan (guna 11) | Suntingan akhir + semak angka |
| Gambar watak & babak | Gemini (chat wajah Azizul sedia ada) + templat ITH (Character Studio, StoryBoard SB01) | Tiada |
| Video 8 s 4 sudut | Google Flow (percuma) dengan prompt StoryBoard ITH | Tiada |
| Render narasi + sari kata + CTA | Enjin sendiri `alat/cgi_ep.py` (percuma) | Jalankan sahaja |
| Explainer animasi produk / panduan | MotionLah skill (Claude + ElevenLabs) — HANYA untuk video panduan produk/penerangan, bukan video harian | Ya (mahal token) |
| Jadual | Robot Post (IG/FB/Threads teks), Metricool percuma (TikTok + YT, kuota terhad: utamakan TikTok) | Tiada |

Peraturan kuota Metricool: TikTok dahulu; YouTube Shorts hanya untuk video terbaik (≥ purata tontonan TikTok). Jika kuota bulan habis → simpan video dalam repo, sambung bulan depan; jangan naik taraf tanpa kelulusan Azizul.

## C. Cara guna setiap tool (langkah ringkas)
### 1. ViralKaya (viralkaya.com/app)
1. Pilih mod: **Bisnes** (GSB) atau **Affiliate** (tampal link produk).
2. Bisnes: Nama = Geng Si Benih; Kategori = pendidikan kewangan & saham pemula; Produk = alat/modul + contoh angka rekaan + "bahan pendidikan, bukan nasihat pelaburan"; Link = `https://kimieventures.github.io/gengsibenih/?s=tt&v=<topik>`.
3. Platform: Skrip TikTok (scene + visual + VO) / Threads (chain 3) / Facebook.
4. Mood: Masalah-Penyelesaian, Patah Mitos, Bercerita, Tips Edukasi (ELAK FOMO/Urgent untuk GSB).
5. Special request: "watak pencerita, hook nombor 1 saat, CTA link di bio, tiada nama saham/broker, tiada janji untung".
6. Salin skrip → sunting (buang perkataan "trade/tax" yang mengelirukan) → render dengan enjin sendiri.
Contoh hasil diuji 6 Dis: skrip 3 babak "19 peratus modal kau hilang sebelum trade bermula" (kos 1 lot REIT).

### 2. InteractiveLink (sayap.interactivelink.site/Prompt_Generator)
- **Content Prompt** → isi niche + jenama + 9:16 + "gambar Watak" → mega-prompt 30 hari → tampal di Gemini → balas nombor hari → dapat hook, isi, CTA, hashtag, prompt gambar.
- **Copywriting / Landing Page Prompt** → untuk halaman jualan Kit/Pek Alat.
- Library "Interactive Advertising" (calculator, quiz, spin wheel) → idea alat percuma seterusnya (kuiz profil pelabur, kalkulator matlamat).

### 3. ITH AI Academy (Affiliate Template Pro)
- **Character Studio CH02** (Face Reference Lelaki) + **CH04** (6 ekspresi) → kunci wajah "Abang Benih" untuk semua video.
- **StoryBoard SB01** Hook → Problem → Solution → CTA: 1 gambar grid 2×2 → Google Flow jadi video 8 s, 4 sudut. Ganti "Product" dengan "kalkulator di telefon".
- **AN12 Cerita Maskot** → untuk Si Sampul (affiliate) / Tunas (GSB).
- Abaikan taktik "follow 150–250 orang sehari" (berisiko flag akaun & tidak autentik).

### 4. MotionLah (motionlah.asia/kelas)
- Skill Claude Code `/motionlah` v1.1.0 + ElevenLabs. Aliran 7 tahap: Cari idea → Brief 5 perkara → 3 konsep → skrip per babak → suara → animasi → render.
- Guna Racik Prompt untuk bina brief. Sesuai: video panduan produk/explainer 60 s. Mahal token → maksimum 1 video sebulan.
- Zip skill perlu dimuat turun oleh Azizul (butang Download dalam browser pane tidak menyimpan fail).

## D. Pengasingan GSB vs Affiliate dalam akaun yang sama (keputusan Azizul: SATU akaun kimieventures)
| | GSB (pendidikan + produk sendiri) | Bab Duit (affiliate) |
|---|---|---|
| Watak | Abang Benih (wajah Azizul) / Tunas | Si Sampul |
| Tanda kapsyen baris 1 | 🌱 | 📖 |
| Hashtag tetap | #GengSiBenih | #BabDuit |
| Warna jalur CTA | hijau | kraft/mustard |
| Link | kimieventures.github.io/gengsibenih (kalkulator) | link affiliate TikTok Shop/Shopee |
| Slot masa | 8:30–9 mlm video; Threads 7:30 mlm | 6 ptg video; Threads 12–1 tgh hari |
| Jarak | ≥3 jam antara GSB dan affiliate | |
Jurnal & laporan: Projek "GSB" vs "Affiliate" dalam 📒 Jurnal Aktiviti Harian; angka dilapor berasingan.
