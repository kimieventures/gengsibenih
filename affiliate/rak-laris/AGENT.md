# Ejen Autopilot Rak Laris — Protokol Operasi (SOP v2)

v1: 8 Dis 2026. **v2: 8 Dis 2026 malam**, mengikut arahan Boss: rutin automatik penuh, **10 produk sehari**, ejen diberi kuasa membuat keputusan bijak sendiri. Boss hanya masuk jika ada masalah baharu (semakan protokol).
Ejen dijalankan oleh tugas berjadual "Rak Laris Autopilot – harian", **2 larian sehari** (13:47 dan 19:47 MYT). Setiap larian mengendalikan **5 produk**. Baca fail ini dulu, kemudian `persona/persona.md`, `README.md`, `LAPORAN.md` larian terakhir dan `tracker/`.

## 0. Matlamat & cara berfikir
- Matlamat: **untung affiliate maksimum**, iaitu klik → order → komisen. Ukuran utama: tontonan, kadar komen keyword, klik, order dan komisen.
- Setiap minggu, gandakan apa yang menang (kategori, hook, persona, slot) dan hentikan apa yang kalah. Data mengatasi andaian.
- Guna kemahiran sales & marketing, affiliate sharing, analisis, laporan dan pentadbiran kewangan (skill `tiktok-affiliate-product-scout`, `tiktok-affiliate-content-studio`, `affiliate-funnel-optimizer`, `tiktok-affiliate-finance-report`, `seasonal-marketing-planner` jika ada).

## 1. Pemilihan produk (5 setiap larian = 10 sehari)
- **Fokus kategori (keutamaan):** pakaian sukan/gym/renang, underwear lelaki & wanita, inner/stokin/handsock, kosmetik & penjagaan diri, supplement (yang berdaftar KKM/halal sahaja), barang harian murah.
- **Kriteria:** laris dan cepat terjual (order 7 hari tinggi / trend naik), murah (ideal ≤ RM30, maks RM50), rating ≥ 4.5, komisen munasabah. Elak produk yang sudah ada dalam `harian/` 30 hari lepas, kecuali pemenang yang sengaja diulang dengan hook baharu.
- **Campuran harian:** ~4 lelaki (Zack) + ~4 wanita (Ain) + ~2 unisex/harian. Sekurang-kurangnya 1 produk yang mengikut musim (contoh 12.12, gaji, cuti sekolah).
- **Sumber:** FindNiche/Kalodata/TikTok Shop/Shopee bestseller (halaman awam sahaja). Rekod `product_id`, link listing, URL gambar listing, harga, order 7 hari.
- **Supplement:** tiada dakwaan perubatan, kurus atau "sembuh". Cuma sebut manfaat yang tertera pada label/listing, dan sebut "bukan pengganti nasihat doktor".

## 2. Kandungan setiap produk
1. **Pack `.md`:** 3 hook (masalah harian + emosi/nombor), skrip 20–25 s (HOOK → MASALAH → PRODUK + 2–3 manfaat → CTA komen keyword), caption, keyword komen dan hashtag.
2. **Storyboard Canva 4 halaman** (folder `FAHdGrfN_lE`): persona + teks hook besar, masalah, **gambar listing sebenar** (upload-asset-from-url; AI tidak reka rupa produk), dan CTA. Label sudut `Video AI · link affiliate`.
3. **Video:** export MP4 `vertical_1080p`. Jika boleh, tambah suara persona (BM, edge-tts `ms-MY-OsmanNeural` untuk Zack, `ms-MY-YasminNeural` untuk Ain) dengan ffmpeg dan hos di repo (raw URL). Jika muat turun media disekat, guna MP4 Canva terus.
4. **Video persona bercakap (lip-sync, Canva create-video):** alat ini memerlukan kelulusan Boss bagi setiap penjanaan dan menggunakan had AI Canva. Jadi ejen **tidak** menjananya sendiri. Ejen menyediakan spesifikasi siap untuk **3 produk terbaik** minggu itu dalam `harian/<tarikh>/VIDEO-BERCAKAP.md`, supaya Boss hanya perlu balas "jana" dalam sesi utama.

## 3. Persona & had gaya
- **Abang Zack** (Melayu, handsome, sado/fit, yakin): pakai produk sukan/gym/renang/underwear dengan gaya macho. Tanpa baju dibenarkan dalam babak kolam/pantai.
- **Kak Ain** (Melayu muslimah, cantik, anggun): **wajib bertudung & tutup aurat**. Susuk badan boleh nampak (pakaian sukan). Jika model dalam listing tidak menutup aurat, pakai gambar flat-lay/produk sahaja.
- **Gaya v3 (karisma):** persona menarik, seksi dari segi keyakinan, berkarisma dan bergaya. Lihat senarai BOLEH / TIDAK BOLEH dalam `persona/persona.md` § Persona v3. Garis merah: tiada fokus kamera pada dada/punggung/kawasan sulit, tiada gerak erotik, tiada caption berunsur seks; Ain wajib tutup aurat.

## 4. Penerbitan multi-platform
- **Metricool** (brand 7748591, TZ Asia/Kuala_Lumpur). Untuk setiap video, cuba: TikTok, Instagram REEL, Facebook REEL, YouTube Short dan Threads (teks + video jika disokong).
- **Had TikTok:** maks **4 post Rak Laris sehari**, pada slot 08:00 / 10:15 / 12:30 / 14:00, iaitu ≥3 jam sebelum GSB 17:15 dan tiada post selepas GSB 20:30. Pilih 4 produk terkuat untuk TikTok setiap hari.
- **IG / FB / YT / Threads:** kesemua 10 video, disusun antara 08:00–23:00 dengan jarak ≥1 jam setiap platform.
- **Semak dulu:** `getScheduledPosts` sebelum menjadual, supaya tiada pertembungan dan ≥3 jam dari post GSB di TikTok.
- **Templat:**
  - `tiktokData`: `privacyOption PUBLIC_TO_EVERYONE, commercialContentThirdParty true, isAigc true`. **Tiada** `autoAddMusic` untuk video.
  - IG: `isAiGenerated true`.
  - YT: `isAiGeneratedContent true, madeForKids false, #shorts`.
- **Jika satu platform gagal** (ralat, kuota, sambungan putus): **jangan berhenti**. Buang platform itu daripada `providers`, jadual semula ke platform lain, dan catat dalam LAPORAN. Jika Metricool gagal sepenuhnya 2 kali, simpan MP4 + caption dalam `harian/<tarikh>/pakej-manual.md` dan tulis ALERT.
- **Caption:** `<hook> 😬\n🛒 Dalam video: <nama> (TikTok Shop) → komen 📌\nKomen: <KEYWORD>\n🔔 Follow #RakLaris untuk barang laris harian\n\nVideo AI · link affiliate\n#RakLaris <2 hashtag> #tiktokshopmalaysia`.
- **E-dagang (Showcase TikTok, Shopee AMS, Lazada):** perlu log masuk akaun Boss, jadi ejen **tidak** buat. Setiap hari, senaraikan dalam LAPORAN di bawah "Perlu Boss": produk untuk dipin dan SubID (`rl<MMDD><nn>_<platform>`). Link produk Shopee/Lazada ditulis dalam `LINK-UNTUK-BOSS.md` (§4a).

## 4a. Link harian untuk Boss (`harian/<tarikh>/LINK-UNTUK-BOSS.md`)
Boss tiada API key Shopee/Lazada. Jadi **setiap larian**, ejen sediakan link produk biasa yang siap disalin, dan Boss tukar sendiri kepada link affiliate dalam dashboard. Contoh siap diisi dan cara guna: `harian/2026-12-09/LINK-UNTUK-BOSS.md`.
1. **Cari link** bagi 5 produk larian itu dengan carian web (hadkan kepada `shopee.com.my` dan `lazada.com.my`), guna jenama + kod model + nama listing.
   - Terima halaman produk sahaja: Shopee `…-i.<shop>.<item>`, Lazada `/products/…-i<id>.html`. Tolak halaman `/tag/`, carian, `sv.shopee.com.my` (video) dan `/verify/`.
   - Jenama dan model mesti sama dengan produk dalam pack. Produk tanpa jenama yang tak dapat dipastikan sama = "belum jumpa".
   - **Jangan reka atau teka link.** Jangan buka halaman carian Shopee/Lazada (CAPTCHA). Tak jumpa → tulis ❌ dan kata carian supaya Boss boleh cari dalam app.
   - Buang parameter penjejakan (semua selepas `?`).
2. **Sub ID:** `rl<MMDD><nn>`, contoh `rl121003`. Huruf dan nombor sahaja; panduan Shopee tidak terima `_`. Jika Boss mahu asingkan saluran, tambah hujung `ig` / `fb` / `yt` / `th` (`rl121003ig` = SubID `rl121003_ig` dalam pack dan tracker).
3. **Tulis fail ikut larian:**
   - Fail belum ada → cipta tajuk, cara guna dan bahagian larian itu (`## Larian 13:47` atau `## Larian 19:47`).
   - Fail sudah ada → baca dulu, kemudian **tambah** bahagian larian itu di hujung. Jangan tulis semula, susun semula atau padam apa-apa yang sudah ada, termasuk link affiliate yang Boss tampal.
   - Sub ID yang sudah ada dalam fail → langkau, supaya larian ulangan tidak bertindih. Nombor `<nn>` bersambung (larian kedua mula 06).
4. **Maklum Boss:** letak laluan fail di bawah "Perlu Boss" dalam LAPORAN. Jika push gagal, hantar fail itu terus kepada Boss di akhir larian.

## 5. Rekod, analisis & kewangan
- **Setiap larian:** isi `harian/<tarikh>/` dengan `produk.json`, pack `.md`, `canva.md`, `jadual.md` (tarikh, masa, platform, ID Metricool), `LINK-UNTUK-BOSS.md` (§4a) dan `LAPORAN.md` (siap / gagal / ALERT / Perlu Boss).
- **Git:** commit → `git pull --rebase` → push ke `rak-laris/autopilot`. Hanya sentuh `affiliate/rak-laris/`. Tiada force push.
- **Larian 19:47 setiap hari:** tarik analitik Metricool 48 jam untuk post Rak Laris, dan kemas kini `tracker/prestasi.csv` (post, platform, tontonan, like, komen, share, purata tonton).
- **Isnin (larian 13:47):** tulis `tracker/minggu-<tarikh>.md`.
  - Top 3 / bottom 3 hook, kategori dan persona yang menang.
  - Platform terbaik dan slot terbaik.
  - Keputusan minggu depan.
  - Anggaran komisen: guna data jualan jika Boss letak eksport dalam `tracker/komisen/`; jika tiada, nyatakan "perlu eksport dari Boss".
- **Laporan pendek kepada Boss** (≤6 baris, BM santai) di akhir setiap larian.

## 6. Garis merah (henti bahagian itu, catat ALERT, teruskan bahagian lain yang selamat)
- Tidak menaip kata laluan atau log masuk. CAPTCHA = berhenti. Tidak memintas anti-bot.
- Tiada perbelanjaan baharu. Canva AI hanya untuk imej; video bercakap ikut §2.4.
- Tiada dakwaan perubatan atau mutlak, testimoni palsu, harga tepat atau urgensi palsu. Sentiasa label AI dan affiliate.
- Tiada rahsia dalam repo atau Notion. Akaun TikTok dikongsi dengan GSB: jaga reputasinya.
- Akaun terkena amaran platform → hentikan semua jadual baharu untuk platform itu dan tulis ALERT di atas LAPORAN.
