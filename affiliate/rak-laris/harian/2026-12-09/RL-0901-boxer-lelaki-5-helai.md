# RL-0901 · Boxer lelaki set 5 helai

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Boxer lelaki set 5 helai (seluar dalam sukan, bernafas) |
| Kategori | Menswear & Underwear |
| Harga paparan | RM8.69 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 17.31K |
| Jumlah terjual | 165.86K |
| GMV | RM1.44M |
| Carian listing | `Petinju Lelaki, 1 Helai / Set 5 Helai, Seluar Dalam Sukan Lu` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki 18–40, kaki gym, rider, pekerja lapangan |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **BOXER LAMA DAH LONGGAR?** | "Boxer lama korang dah kendur macam getah nasi lemak?" |
| B | **POV: SQUAT TANPA BETULKAN SELUAR** | "POV: squat seratus kali, tak payah betulkan apa-apa." |
| C | **YAKIN DARI DALAM** | "Orang tak nampak, tapi rasa yakin tu datang dari dalam." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Boxer lama korang dah kendur macam getah nasi lemak?" | **BOXER LAMA DAH LONGGAR?** | close-up Zack sado pegang boxer lama yang kendur, angkat kening |
| 2–7 | MASALAH | "Jangan scroll dulu. Boxer lama kendur, naik-naik bila squat dan panas melekat — tak yakin nak bergerak." | Masalah sebenar | Zack di gym squat, tarik-tarik seluar, muka tak selesa (berpakaian penuh) |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa boxer lelaki set 5 helai. Pinggang tak bergulung, kain bernafas — gerak bebas, rasa yakin dari pagi sampai gym." | Boxer lelaki set 5 helai | Zack pakai jogger + t-shirt fitted, squat & deadlift lancar; waistband boxer (produk listing) nampak sedikit di atas jogger; selang dengan shot patung badan memakai boxer untuk tunjuk potongan — demo: POV satu hari: Zack sarung boxer di bawah jogger, squat & angkat beban di gym — pinggang getah kekal di tempat, tak naik; nampak hanya waistband di atas jogger / pada patung badan (half-body mannequin) untuk tunjuk potongan. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack depan cermin gym, betulkan t-shirt, senyum yakin, tunjuk ke bawah |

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
    "name": "Boxer lelaki set 5 helai",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack sado pegang boxer lama yang kendur, angkat kening",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Zack di gym squat, tarik-tarik seluar, muka tak selesa (berpakaian penuh)",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack pakai jogger + t-shirt fitted, squat & deadlift lancar; waistband boxer (produk listing) nampak sedikit di atas jogger; selang dengan shot patung badan memakai boxer untuk tunjuk potongan",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack depan cermin gym, betulkan t-shirt, senyum yakin, tunjuk ke bawah",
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
      "dialogue": "Boxer lama korang dah kendur macam getah nasi lemak?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Boxer lama kendur, naik-naik bila squat dan panas melekat"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa boxer lelaki set 5 helai."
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
| TikTok | `rl0901_tt` | Boxer lama korang dah kendur macam getah nasi lemak? 🛒 Beg kuning bawah! #RakLaris #boxerlelaki #seluardalamlelaki #tiktokshopmalaysia |
| Instagram Reels | `rl0901_ig` | BOXER LAMA DAH LONGGAR? Boxer lama korang dah kendur macam getah nasi lemak? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #boxerlelaki #seluardalamlelaki #affiliate |
| Facebook Reels | `rl0901_fb` | BOXER LAMA DAH LONGGAR? Boxer lama korang dah kendur macam getah nasi lemak? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #boxerlelaki #seluardalamlelaki |
| YouTube Shorts | `rl0901_yt` | Boxer lelaki set 5 helai | Boxer Lama Dah Longgar? #Shorts #RakLaris #boxerlelaki #seluardalamlelaki |
| Threads | `rl0901_th` | Boxer lama korang dah kendur macam getah nasi lemak? Pinggang tak bergulung, kain bernafas — gerak bebas, rasa yakin dari pagi sampai gym. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0901_th] (link affiliate, AI visual) #boxerlelaki |
| Shopee Video | `rl0901_sv` | Boxer lelaki set 5 helai. Pinggang tak bergulung, kain bernafas — gerak bebas, rasa yakin dari pagi sampai gym. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Paparan produk: flat-lay / di tangan / regang kain sahaja — TIADA model berseluar dalam sahaja (polisi TikTok). Sahkan saiz & bahan ikut listing. PENGALAMAN PEMAKAIAN: tunjuk melalui demo (gerak, cermin, sepanjang hari) — persona AI TIDAK boleh claim 'aku dah pakai X bulan'. Petikan pengalaman pembeli hanya dari ulasan sebenar dalam listing (Boss/Claude salin & sahkan), ditulis 'kata pembeli: …'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
