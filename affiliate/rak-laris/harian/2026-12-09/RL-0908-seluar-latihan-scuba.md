# RL-0908 · ELGINI E16243 seluar latihan scuba

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Kak Ain v2 (A) · Template ITH: T9 Fesyen Muslimah / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | ELGINI E16243 seluar latihan scuba |
| Kategori | Sports & Outdoor |
| Harga paparan | RM22.14 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 14.11K |
| Jumlah terjual | 180.13K |
| GMV | RM3.99M |
| Carian listing | `ELGINI E16243 Seluar Latihan Scuba S-XXL | Scuba Training Pa` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Wanita 18–45, gym, pilates, kerja & santai |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **LEGGING TERLALU JARANG?** | "Legging nipis sangat sampai segan nak bangun?" |
| B | **POV: SQUAT TANPA RISAU** | "POV: squat depan cermin gym, langsung tak risau." |
| C | **GYM KE KAFE, SATU SELUAR** | "Lepas pilates terus ke kafe — tak tukar, tetap nampak kemas." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Legging nipis sangat sampai segan nak bangun?" | **LEGGING TERLALU JARANG?** | close-up Ain bertudung pegang legging nipis dekat cahaya, muka risau |
| 2–7 | MASALAH | "Weh, dengar dulu. Legging nipis jarang dan melekat tak cantik — segan nak squat, segan nak keluar ke kafe lepas gym." | Masalah sebenar | Ain di gym tarik baju tutup legging, tak selesa nak squat |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa elgini e16243 seluar latihan scuba. Kain tebal sederhana tak jarang, stretch ikut pergerakan, potongan cantik di badan — gym ke kafe tanpa tukar." | ELGINI E16243 seluar latihan scuba | Ain pakai seluar scuba (produk listing) + baju sukan fitted, squat & lunge depan cermin — tak jarang, terletak elok — demo: Ain pakai seluar scuba dengan baju sukan fitted, squat & lunge depan cermin gym — tak jarang, potongan terletak; kemudian terus jalan ke kafe dengan yakin. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | Ain jalan masuk kafe dengan yakin, senyum, tunjuk ke bawah |

Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.

## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)
```json
{
  "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
  "aspect_ratio": "9:16",
  "character": {
    "description": "beautiful Malay woman 25-32 wearing a hijab, fit toned curvy figure, fitted athleisure outfit that follows her body shape while covering arms and legs, natural makeup, confident friendly smile",
    "face_reference": "ATTACH persona reference image (100% same face)"
  },
  "product": {
    "name": "ELGINI E16243 seluar latihan scuba",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Ain bertudung pegang legging nipis dekat cahaya, muka risau",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Ain di gym tarik baju tutup legging, tak selesa nak squat",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Ain pakai seluar scuba (produk listing) + baju sukan fitted, squat & lunge depan cermin — tak jarang, terletak elok",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Ain jalan masuk kafe dengan yakin, senyum, tunjuk ke bawah",
      "mood": "warm, trust, light urgency"
    }
  },
  "style_lock": "hyper realistic, consistent lighting and colour tone across panels",
  "negative_prompt": "No face drift between panels / No product drift (design, colour, logo unchanged) / No cartoon / No plastic skin / No extra fingers / No deformation / No watermark / No subtitle / No text overlay or labels in panels or video / No drastic background change / No sexualized or suggestive poses / No person shown wearing only underwear"
}
```

## 5. Prompt video 8 s — Google Flow (rujuk imej storyboard di atas)
```json
{
  "task": "recreate attached 2x2 storyboard as one 8-second vertical video (Google Flow), 4 angles, ~2s per panel",
  "aspect_ratio": "9:16",
  "source": "ATTACHED storyboard image is the primary reference",
  "storyboard_lock": {
    "follow_attached_storyboard_exactly": true,
    "do_not_change_panel_order": true,
    "recreate_each_panel_as_video": true,
    "no_extra_scene": true,
    "no_missing_scene": true
  },
  "voice": {
    "type": "character talking",
    "language": "Bahasa Melayu Malaysia, casual",
    "speaker": "beautiful Malay woman 25-32 wearing a hijab, fit toned curvy figure, fitted athleisure outfit that follows her body shape while covering arms and legs, natural makeup, confident friendly smile"
  },
  "scenes": [
    {
      "panel": 1,
      "camera": "slow push-in",
      "dialogue": "Legging nipis sangat sampai segan nak bangun?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Legging nipis jarang dan melekat tak cantik"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa elgini e16243 seluar latihan scuba."
    },
    {
      "panel": 4,
      "camera": "static, subject points down to bottom of frame",
      "dialogue": "Aku letak kat beg kuning, tengok sendiri."
    }
  ],
  "transitions": "quick match cuts between panels",
  "rules": "NO text overlay, labels, watermark or subtitles in the video (captions are added in editing)",
  "negative_prompt": "No face drift between panels / No product drift (design, colour, logo unchanged) / No cartoon / No plastic skin / No extra fingers / No deformation / No watermark / No subtitle / No text overlay or labels in panels or video / No drastic background change / No sexualized or suggestive poses / No person shown wearing only underwear"
}
```
Nota: Flow = 8 s (4 panel). Untuk versi 20 s: sambung 2 klip Flow + narasi penuh (skrip §3) dalam editor / enjin `alat/cgi_ep.py`.

## 6. Kapsyen ikut platform (link affiliate guna SubID)
| Platform | SubID | Kapsyen |
|---|---|---|
| TikTok | `rl0908_tt` | Legging nipis sangat sampai segan nak bangun? 🛒 Beg kuning bawah! #RakLaris #seluarsukanwanita #muslimahgym #tiktokshopmalaysia |
| Instagram Reels | `rl0908_ig` | LEGGING TERLALU JARANG? Legging nipis sangat sampai segan nak bangun? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #seluarsukanwanita #muslimahgym #affiliate |
| Facebook Reels | `rl0908_fb` | LEGGING TERLALU JARANG? Legging nipis sangat sampai segan nak bangun? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #seluarsukanwanita #muslimahgym |
| YouTube Shorts | `rl0908_yt` | ELGINI E16243 seluar latihan scuba | Legging Terlalu Jarang? #Shorts #RakLaris #seluarsukanwanita #muslimahgym |
| Threads | `rl0908_th` | Legging nipis sangat sampai segan nak bangun? Kain tebal sederhana tak jarang, stretch ikut pergerakan, potongan cantik di badan — gym ke kafe tanpa tukar. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0908_th] (link affiliate, AI visual) #seluarsukanwanita |
| Shopee Video | `rl0908_sv` | ELGINI E16243 seluar latihan scuba. Kain tebal sederhana tak jarang, stretch ikut pergerakan, potongan cantik di badan — gym ke kafe tanpa tukar. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** 'Nombor 1' = ranking FindNiche 7 hari — sebut 'antara paling laris' sahaja. Sahkan bahan & saiz. Gaya Kak Ain: pakaian fitted menampakkan bentuk badan tetapi menutup aurat; produk dalam video MESTI sama potongan dengan gambar listing (jangan ubah panjang/fit produk). PENGALAMAN PEMAKAIAN: tunjuk melalui demo (gerak, cermin, sepanjang hari) — persona AI TIDAK boleh claim 'aku dah pakai X bulan'. Petikan pengalaman pembeli hanya dari ulasan sebenar dalam listing (Boss/Claude salin & sahkan), ditulis 'kata pembeli: …'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
