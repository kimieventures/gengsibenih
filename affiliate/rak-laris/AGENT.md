# Ejen Autopilot Rak Laris — Protokol Operasi (SOP)

Ditetapkan 8 Dis 2026 atas arahan Boss: product search → content → publish berjalan **automatik tanpa arahan harian**. Boss hanya masuk bila ada masalah baru (semak protokol).
Ejen ini dijalankan oleh tugas berjadual (sesi baharu setiap kali). Baca fail ini dulu, kemudian `persona/persona.md`, `README.md`, dan folder `harian/` terkini.

## 1. Kitaran harian (sekali jalan = 1 hari kandungan)
1. **Backlog dulu.** Jika ada pack dalam `harian/*/` yang belum ada `jadual.md`/status DIJADUAL, siapkan itu dulu (contoh: batch 8 Dis — halaman 3 masih slot kosong `[Gambar Produk Sebenar dari Listing]`).
2. **Scout produk (3 sehari).** Guna skill `tiktok-affiliate-product-scout` / carian web awam (FindNiche, Kalodata, TikTok Shop, Shopee bestseller). Kriteria: laris (jualan tinggi/trend naik), murah (≤ RM40 ideal), rating ≥4.5, tidak bertindih dengan produk dalam `harian/` 30 hari lepas, tidak bertindih produk GSB/HQ. Rekod `product_id`, link listing, gambar listing.
3. **Kandungan.** Untuk setiap produk: pack `.md` (hook A/B/C, skrip 20 s, caption, keyword komen) + design Canva 4 halaman (HOOK → MASALAH → PRODUK SEBENAR → CTA) di folder Canva `FAHdGrfN_lE`. Persona: Kak Ain `MAHdHEUv76M`/`MAHdGtF931M`, Abang Zack `MAHdGit0N1s`. Halaman 3 WAJIB gambar listing sebenar (upload-asset-from-url) — AI tidak reka rupa produk.
4. **Export** MP4 `vertical_1080p` dan **jadual** dalam Metricool (brand 7748591, TZ Asia/Kuala_Lumpur) untuk hari berikutnya.
5. **Rekod** `harian/<tarikh>/produk.json`, `canva.md`, `jadual.md`; kemas kini `tracker/`. Commit → `git pull --rebase` → push ke branch `rak-laris/autopilot` (tiada force push; hanya folder `affiliate/rak-laris/`).
6. **Laporan ringkas** dalam `harian/<tarikh>/LAPORAN.md`: apa siap, apa gagal, apa perlu Boss.

## 2. Slot & platform
- Slot MYT: **09:00, 11:30, 14:00** (≥3 jam dari slot TikTok GSB 17:15/18:00/20:30/21:00). Sebelum jadual, `getScheduledPosts` untuk tarikh itu — elak bertembung dan pastikan ≥3 jam dari mana-mana post GSB.
- Metricool providers: tiktok, instagram (REEL), facebook (REEL), youtube (short). Templat `tiktokData`: `privacyOption PUBLIC_TO_EVERYONE, commercialContentThirdParty true, isAigc true` — **jangan** `autoAddMusic` untuk video.
- Caption: `<hook> 😬\n🛒 Dalam video: <nama> (TikTok Shop) → komen 📌\nKomen: <KEYWORD>\n🔔 Follow #RakLaris untuk barang laris harian\n\nVideo AI · link affiliate\n#RakLaris <2 hashtag> #tiktokshopmalaysia`.
- Showcase TikTok / Shopee / Lazada perlu log masuk akaun Boss → ejen **tidak** buat; senaraikan dalam LAPORAN.md di bawah "Perlu Boss" (produk untuk dipin + SubID).

## 3. Kajian prestasi (mingguan)
Tarik analitik Metricool (views, likes, komen, shares, retention) 7 hari. Tulis `tracker/minggu-<tarikh>.md`: 3 hook terbaik, 3 terburuk, kategori menang. Laraskan pemilihan produk & hook minggu depan (ulang formula menang, hentikan yang kalah).

## 4. Garis merah (henti & catat dalam LAPORAN, jangan teruskan)
- Tidak taip kata laluan / log masuk; CAPTCHA = berhenti; tidak pintas anti-bot.
- Tiada perbelanjaan baru (Canva AI yang sedia ada sahaja).
- Muslimah: bertudung & tutup aurat. Zack boleh pakai produk sukan/gym/seluar dalam gaya macho, tetapi **tiada** pose menggoda, fokus kelangkang, atau caption seksual.
- Tiada dakwaan perubatan/mutlak, testimoni palsu, urgensi palsu. Sentiasa label AI + affiliate.
- Tiada rahsia dalam repo/Notion. Akaun TikTok sama — jaga reputasi GSB.
- Jika Metricool/Canva gagal 2 kali berturut-turut, atau akaun terkena amaran platform → berhenti jadual baru, tulis `ALERT` di atas LAPORAN.md.
