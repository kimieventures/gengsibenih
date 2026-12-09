# RL-0906 · Seluar pantai/renang lelaki quick-dry taslan

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Seluar pantai/renang lelaki quick-dry taslan |
| Kategori | Menswear & Underwear |
| Harga paparan | RM10.98 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 1.20K |
| Jumlah terjual | 44.18K |
| GMV | RM485.12K |
| Carian listing | `Summer Men's Beach Swimming Quick-drying Taslan Beach Shorts` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki 18–45, trip pantai, kolam, family day |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **PANTAI PAKAI JEANS?** | "Siapa masih mandi pantai pakai jeans, angkat tangan." |
| B | **CUTI SEKOLAH = TRIP PANTAI** | "Cuti sekolah ni, ni satu benda wajib bawa." |
| C | **KERING SEBELUM SAMPAI KERETA** | "Naik dari air, jalan ke kereta — dah kering." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Siapa masih mandi pantai pakai jeans, angkat tangan." | **PANTAI PAKAI JEANS?** | close-up Zack pegang jeans basah berpasir, muka menyesal |
| 2–7 | MASALAH | "Jangan scroll dulu. Pergi pantai pakai seluar jeans/kapas — berat, lambat kering, berpasir." | Masalah sebenar | medium shot pantai Port Dickson, seluar berat melekat |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa seluar pantai/renang lelaki quick-dry taslan. Kain taslan quick-dry, ringan untuk renang & pantai." | Seluar pantai/renang lelaki quick-dry taslan | Zack sado (tanpa baju, konteks renang) terjun kolam & naik dengan seluar pantai — demo: Zack di tepi kolam/pantai, terjun & naik, seluar cepat kering. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack berjalan ke kereta, seluar kering, senyum, tunjuk ke bawah |

Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.

## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)
```json
{
  "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
  "aspect_ratio": "9:16",
  "character": {
    "description": "handsome Malay man 25-32, athletic muscular build, broad shoulders, short neat black hair, light stubble, confident warm smile, fitted t-shirt",
    "face_reference": "ATTACH persona reference image (100% same face)"
  },
  "product": {
    "name": "Seluar pantai/renang lelaki quick-dry taslan",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack pegang jeans basah berpasir, muka menyesal",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot pantai Port Dickson, seluar berat melekat",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack sado (tanpa baju, konteks renang) terjun kolam & naik dengan seluar pantai",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack berjalan ke kereta, seluar kering, senyum, tunjuk ke bawah",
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
    "speaker": "handsome Malay man 25-32, athletic muscular build, broad shoulders, short neat black hair, light stubble, confident warm smile, fitted t-shirt"
  },
  "scenes": [
    {
      "panel": 1,
      "camera": "slow push-in",
      "dialogue": "Siapa masih mandi pantai pakai jeans, angkat tangan."
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Pergi pantai pakai seluar jeans/kapas"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa seluar pantai/renang lelaki quick-dry taslan."
    },
    {
      "panel": 4,
      "camera": "static, subject points down to bottom of frame",
      "dialogue": "Beg kuning bawah ni, check saiz dulu."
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
| TikTok | `rl0906_tt` | Siapa masih mandi pantai pakai jeans, angkat tangan. 🛒 Beg kuning bawah! #RakLaris #seluarpantai #tripPantai #tiktokshopmalaysia |
| Instagram Reels | `rl0906_ig` | PANTAI PAKAI JEANS? Siapa masih mandi pantai pakai jeans, angkat tangan. ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #seluarpantai #tripPantai #affiliate |
| Facebook Reels | `rl0906_fb` | PANTAI PAKAI JEANS? Siapa masih mandi pantai pakai jeans, angkat tangan. ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #seluarpantai #tripPantai |
| YouTube Shorts | `rl0906_yt` | Seluar pantai/renang lelaki quick-dry taslan | Pantai Pakai Jeans? #Shorts #RakLaris #seluarpantai #tripPantai |
| Threads | `rl0906_th` | Siapa masih mandi pantai pakai jeans, angkat tangan. Kain taslan quick-dry, ringan untuk renang & pantai. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0906_th] (link affiliate, AI visual) #seluarpantai |
| Shopee Video | `rl0906_sv` | Seluar pantai/renang lelaki quick-dry taslan. Kain taslan quick-dry, ringan untuk renang & pantai. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Babak tanpa baju hanya dalam konteks renang/pantai, pose biasa (bukan sugestif). Sahkan saiz & bahan.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
