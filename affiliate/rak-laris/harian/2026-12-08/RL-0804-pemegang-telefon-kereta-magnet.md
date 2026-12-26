# RL-0804 · Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Abang Zack · Template ITH: TG11 POV Guna Tech Orang Pertama / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum |
| Kategori | Phones & Electronics |
| Harga paparan | RM14.38 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 6.75K |
| Jumlah terjual | 9.08K |
| GMV | RM130.61K |
| Carian listing | `Pemegang Telefon Kereta Magnetik 360 Cawan Sedut Vakum` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Pemandu Grab/e-hailing, rider kereta harian, orang guna Waze |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **WAZE JATUH LAGI?** | "Tengah ikut Waze, telefon jatuh bawah kaki. Pernah?" |
| B | **DRIVER GRAB WAJIB TENGOK** | "Driver Grab, benda ni kecik tapi selamatkan mood seharian." |
| C | **TAP. LEKAT. SIAP.** | "Tap, lekat, siap. Takde skru, takde klip." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Tengah ikut Waze, telefon jatuh bawah kaki. Pernah?" | **WAZE JATUH LAGI?** | close-up Abang Zack dalam kereta, kening berkerut tengok bawah |
| 2–7 | MASALAH | "Jangan scroll dulu. Telefon jatuh bawah kaki masa ikut Waze — bahaya dan menyusahkan." | Masalah sebenar | medium shot telefon tergelincir dari dashboard ke lantai |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum. Pasang tanpa skru, telefon kukuh di paras mata, mudah putar." | Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum | hero shot tangan tap telefon pada pemegang magnet di dashboard — demo: Lekat tapak vakum di dashboard, 'tap' telefon pada magnet, pusing 360° landscape/portrait. |
| 15–20 | CTA | "Beg kuning bawah ni, check varian dulu." | 🛒 TEKAN BEG KUNING | half body memandu tenang, telefon di pemegang paras mata |

Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.

## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)
```json
{
  "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
  "aspect_ratio": "9:16",
  "character": {
    "description": "Malay man 23-28, black textured crop hair, light stubble, oval face, medium matte skin, warm trustworthy smile",
    "face_reference": "ATTACH persona reference image (100% same face)"
  },
  "product": {
    "name": "Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Abang Zack dalam kereta, kening berkerut tengok bawah",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot telefon tergelincir dari dashboard ke lantai",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot tangan tap telefon pada pemegang magnet di dashboard",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body memandu tenang, telefon di pemegang paras mata",
      "mood": "warm, trust, light urgency"
    }
  },
  "style_lock": "hyper realistic, consistent lighting and colour tone across panels",
  "negative_prompt": "No face drift between panels / No product drift (design, colour, logo unchanged) / No cartoon / No plastic skin / No extra fingers / No deformation / No watermark / No subtitle / No text overlay or labels in panels or video / No drastic background change"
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
    "speaker": "Malay man 23-28, black textured crop hair, light stubble, oval face, medium matte skin, warm trustworthy smile"
  },
  "scenes": [
    {
      "panel": 1,
      "camera": "slow push-in",
      "dialogue": "Tengah ikut Waze, telefon jatuh bawah kaki. Pernah?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Telefon jatuh bawah kaki masa ikut Waze"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum."
    },
    {
      "panel": 4,
      "camera": "static, subject points down to bottom of frame",
      "dialogue": "Beg kuning bawah ni, check varian dulu."
    }
  ],
  "transitions": "quick match cuts between panels",
  "rules": "NO text overlay, labels, watermark or subtitles in the video (captions are added in editing)",
  "negative_prompt": "No face drift between panels / No product drift (design, colour, logo unchanged) / No cartoon / No plastic skin / No extra fingers / No deformation / No watermark / No subtitle / No text overlay or labels in panels or video / No drastic background change"
}
```
Nota: Flow = 8 s (4 panel). Untuk versi 20 s: sambung 2 klip Flow + narasi penuh (skrip §3) dalam editor / enjin `alat/cgi_ep.py`.

## 6. Kapsyen ikut platform (link affiliate guna SubID)
| Platform | SubID | Kapsyen |
|---|---|---|
| TikTok | `rl0804_tt` | Tengah ikut Waze, telefon jatuh bawah kaki. Pernah? 🛒 Beg kuning bawah! #RakLaris #aksesorikereta #phoneholder #tiktokshopmalaysia |
| Instagram Reels | `rl0804_ig` | WAZE JATUH LAGI? Tengah ikut Waze, telefon jatuh bawah kaki. Pernah? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #aksesorikereta #phoneholder #affiliate |
| Facebook Reels | `rl0804_fb` | WAZE JATUH LAGI? Tengah ikut Waze, telefon jatuh bawah kaki. Pernah? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #aksesorikereta #phoneholder |
| YouTube Shorts | `rl0804_yt` | Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum | Waze Jatuh Lagi? #Shorts #RakLaris #aksesorikereta #phoneholder |
| Threads | `rl0804_th` | Tengah ikut Waze, telefon jatuh bawah kaki. Pernah? Pasang tanpa skru, telefon kukuh di paras mata, mudah putar. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0804_th] (link affiliate, AI visual) #aksesorikereta |
| Shopee Video | `rl0804_sv` | Pemegang telefon kereta magnetik, putar 360°, cawan sedut vakum. Pasang tanpa skru, telefon kukuh di paras mata, mudah putar. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Sahkan keserasian casing tebal / perlukan plat magnet; tunjuk dalam kereta berhenti (bukan memandu sambil pegang telefon). Elak claim 'tak akan jatuh'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
