# RL-0910 · Handsock sukan unisex HS7429

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Kak Ain v2 (A) · Template ITH: T9 Fesyen Muslimah / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Handsock sukan unisex HS7429 (28cm) |
| Kategori | Muslim Fashion |
| Harga paparan | RM3.03 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 9.37K |
| Jumlah terjual | 216.30K |
| GMV | RM655.38K |
| Carian listing | `(HS7429 PENDEK) Sarung Lengan tak melorot Separuh (28CM) Han` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Muslimah & lelaki rider, jogging, kerja luar |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **HANDSOCK MELOROT LAGI?** | "Angkat tangan sikit, handsock dah melorot." |
| B | **POV: ANGKAT TANGAN TANPA RISAU** | "POV: angkat tangan tinggi, langsung tak payah betulkan." |
| C | **RIDER PUN PAKAI** | "Bukan untuk perempuan je — rider pun pakai." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Angkat tangan sikit, handsock dah melorot." | **HANDSOCK MELOROT LAGI?** | close-up Ain betulkan handsock melorot sambil jogging |
| 2–7 | MASALAH | "Weh, dengar dulu. Handsock melorot setiap kali angkat tangan — asyik betulkan, hilang fokus dan tak yakin." | Masalah sebenar | Ain angkat tangan ikat tudung, lengan terdedah, segan |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa handsock sukan unisex hs7429. Getah kemas tak melorot, terletak elok di lengan — bergerak bebas dengan yakin." | Handsock sukan unisex HS7429 | Ain pakai handsock (produk listing) + jersi fitted, jogging & angkat tangan tinggi — kekal kemas — demo: Ain pakai handsock dengan jersi fitted, jogging & angkat tangan tinggi ikat tudung — handsock kekal di tempat; Zack cameo pakai masa ride. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | Ain & Zack (rider) senyum yakin, tunjuk ke bawah |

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
    "name": "Handsock sukan unisex HS7429",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Ain betulkan handsock melorot sambil jogging",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Ain angkat tangan ikat tudung, lengan terdedah, segan",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Ain pakai handsock (produk listing) + jersi fitted, jogging & angkat tangan tinggi — kekal kemas",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Ain & Zack (rider) senyum yakin, tunjuk ke bawah",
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
      "dialogue": "Angkat tangan sikit, handsock dah melorot."
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Handsock melorot setiap kali angkat tangan"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa handsock sukan unisex hs7429."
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
| TikTok | `rl0910_tt` | Angkat tangan sikit, handsock dah melorot. 🛒 Beg kuning bawah! #RakLaris #handsock #muslimahsport #tiktokshopmalaysia |
| Instagram Reels | `rl0910_ig` | HANDSOCK MELOROT LAGI? Angkat tangan sikit, handsock dah melorot. ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #handsock #muslimahsport #affiliate |
| Facebook Reels | `rl0910_fb` | HANDSOCK MELOROT LAGI? Angkat tangan sikit, handsock dah melorot. ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #handsock #muslimahsport |
| YouTube Shorts | `rl0910_yt` | Handsock sukan unisex HS7429 | Handsock Melorot Lagi? #Shorts #RakLaris #handsock #muslimahsport |
| Threads | `rl0910_th` | Angkat tangan sikit, handsock dah melorot. Getah kemas tak melorot, terletak elok di lengan — bergerak bebas dengan yakin. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0910_th] (link affiliate, AI visual) #handsock |
| Shopee Video | `rl0910_sv` | Handsock sukan unisex HS7429. Getah kemas tak melorot, terletak elok di lengan — bergerak bebas dengan yakin. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Sahkan angka terjual & saiz (28CM pendek) dalam listing. Gaya Kak Ain: pakaian fitted menampakkan bentuk badan tetapi menutup aurat; produk dalam video MESTI sama potongan dengan gambar listing (jangan ubah panjang/fit produk). PENGALAMAN PEMAKAIAN: tunjuk melalui demo (gerak, cermin, sepanjang hari) — persona AI TIDAK boleh claim 'aku dah pakai X bulan'. Petikan pengalaman pembeli hanya dari ulasan sebenar dalam listing (Boss/Claude salin & sahkan), ditulis 'kata pembeli: …'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
