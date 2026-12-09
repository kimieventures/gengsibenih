# RL-0903 · Seluar pendek sukan lelaki M-5XL

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Seluar pendek sukan lelaki M-5XL |
| Kategori | Menswear & Underwear |
| Harga paparan | RM7.49 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 7.69K |
| Jumlah terjual | 59.66K |
| GMV | RM446.85K |
| Carian listing | `M-5XL Men Short Pants Sport Shorts Beach Shorts Casual Fashi` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki 18–45, gym, futsal, plus size (M–5XL) |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **SQUAT, SELUAR KOYAK?** | "Squat dalam sikit je, terus bunyi 'krak'?" |
| B | **SAIZ 5XL PUN ADA** | "Abang-abang badan besar, ni untuk korang." |
| C | **SATU SELUAR, 3 TEMPAT** | "Gym, futsal, pantai — satu seluar je." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Squat dalam sikit je, terus bunyi 'krak'?" | **SQUAT, SELUAR KOYAK?** | close-up Zack terkejut pegang seluar lama yang ketat |
| 2–7 | MASALAH | "Jangan scroll dulu. Seluar pendek ketat bila squat, saiz besar susah cari yang selesa." | Masalah sebenar | Zack squat di gym, muka risau seluar tegang |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa seluar pendek sukan lelaki m-5xl. Saiz sampai 5XL, ringan untuk gym, futsal, pantai." | Seluar pendek sukan lelaki M-5XL | Zack deep squat & high knee, kain bergerak bebas — demo: Zack deep squat & high knee dengan seluar pendek; tunjuk label saiz. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack half body di gym, senyum, tunjuk ke bawah |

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
    "name": "Seluar pendek sukan lelaki M-5XL",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack terkejut pegang seluar lama yang ketat",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Zack squat di gym, muka risau seluar tegang",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack deep squat & high knee, kain bergerak bebas",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack half body di gym, senyum, tunjuk ke bawah",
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
      "dialogue": "Squat dalam sikit je, terus bunyi 'krak'?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Seluar pendek ketat bila squat, saiz besar susah cari yang selesa."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa seluar pendek sukan lelaki m-5xl."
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
| TikTok | `rl0903_tt` | Squat dalam sikit je, terus bunyi 'krak'? 🛒 Beg kuning bawah! #RakLaris #seluarpendeklelaki #gymmalaysia #tiktokshopmalaysia |
| Instagram Reels | `rl0903_ig` | SQUAT, SELUAR KOYAK? Squat dalam sikit je, terus bunyi 'krak'? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #seluarpendeklelaki #gymmalaysia #affiliate |
| Facebook Reels | `rl0903_fb` | SQUAT, SELUAR KOYAK? Squat dalam sikit je, terus bunyi 'krak'? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #seluarpendeklelaki #gymmalaysia |
| YouTube Shorts | `rl0903_yt` | Seluar pendek sukan lelaki M-5XL | Squat, Seluar Koyak? #Shorts #RakLaris #seluarpendeklelaki #gymmalaysia |
| Threads | `rl0903_th` | Squat dalam sikit je, terus bunyi 'krak'? Saiz sampai 5XL, ringan untuk gym, futsal, pantai. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0903_th] (link affiliate, AI visual) #seluarpendeklelaki |
| Shopee Video | `rl0903_sv` | Seluar pendek sukan lelaki M-5XL. Saiz sampai 5XL, ringan untuk gym, futsal, pantai. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Sahkan julat saiz M–5XL & bahan dalam listing.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
