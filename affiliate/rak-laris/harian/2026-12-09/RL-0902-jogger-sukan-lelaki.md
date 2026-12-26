# RL-0902 · Seluar jogger sukan lelaki

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Seluar jogger sukan lelaki |
| Kategori | Menswear & Underwear |
| Harga paparan | RM9.19 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 13.06K |
| Jumlah terjual | 101.72K |
| GMV | RM934.84K |
| Carian listing | `Men Casual Pants Man Long Pants Sports Wear Seluar Lelaki Jo` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki 18–45, jogging, futsal, lepak |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **SELUAR TREK MELOROT?** | "Lari sikit, seluar dah melorot. Pernah?" |
| B | **GYM KE MAMAK, SATU SELUAR** | "Dari gym terus ke mamak, tak payah tukar." |
| C | **RM SINGLE DIGIT?** | "Jogger bawah sepuluh ringgit — jom test squat." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Lari sikit, seluar dah melorot. Pernah?" | **SELUAR TREK MELOROT?** | close-up Zack tarik seluar trek longgar, geleng |
| 2–7 | MASALAH | "Jangan scroll dulu. Seluar trek lama panas, jatuh-jatuh bila lari, poket cetek telefon tercampak." | Masalah sebenar | Zack jogging, seluar lama melorot, berhenti betulkan |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa seluar jogger sukan lelaki. Pinggang getah selesa, potongan jogger kemas untuk gym dan lepak." | Seluar jogger sukan lelaki | Zack squat & lunge dengan jogger baru, kamera ikut kaki — demo: Zack jogging taman, cangkung & stretch tanpa seluar melorot. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack duduk kedai mamak pakai jogger sama, tunjuk ke bawah |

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
    "name": "Seluar jogger sukan lelaki",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack tarik seluar trek longgar, geleng",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Zack jogging, seluar lama melorot, berhenti betulkan",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack squat & lunge dengan jogger baru, kamera ikut kaki",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack duduk kedai mamak pakai jogger sama, tunjuk ke bawah",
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
      "dialogue": "Lari sikit, seluar dah melorot. Pernah?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Seluar trek lama panas, jatuh-jatuh bila lari, poket cetek telefon tercampak."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa seluar jogger sukan lelaki."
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
| TikTok | `rl0902_tt` | Lari sikit, seluar dah melorot. Pernah? 🛒 Beg kuning bawah! #RakLaris #joggerlelaki #seluarsukan #tiktokshopmalaysia |
| Instagram Reels | `rl0902_ig` | SELUAR TREK MELOROT? Lari sikit, seluar dah melorot. Pernah? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #joggerlelaki #seluarsukan #affiliate |
| Facebook Reels | `rl0902_fb` | SELUAR TREK MELOROT? Lari sikit, seluar dah melorot. Pernah? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #joggerlelaki #seluarsukan |
| YouTube Shorts | `rl0902_yt` | Seluar jogger sukan lelaki | Seluar Trek Melorot? #Shorts #RakLaris #joggerlelaki #seluarsukan |
| Threads | `rl0902_th` | Lari sikit, seluar dah melorot. Pernah? Pinggang getah selesa, potongan jogger kemas untuk gym dan lepak. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0902_th] (link affiliate, AI visual) #joggerlelaki |
| Shopee Video | `rl0902_sv` | Seluar jogger sukan lelaki. Pinggang getah selesa, potongan jogger kemas untuk gym dan lepak. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Jangan sebut harga tepat (berubah). Sahkan saiz & warna listing.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
