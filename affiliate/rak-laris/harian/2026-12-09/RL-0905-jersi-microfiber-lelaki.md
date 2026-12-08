# RL-0905 · ADVO jersi microfiber lelaki

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | ADVO jersi microfiber lelaki |
| Kategori | Menswear & Underwear |
| Harga paparan | RM8.5 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 6.84K |
| Jumlah terjual | 268.79K |
| GMV | RM2.28M |
| Carian listing | `ADVO [New Series] Microfiber T-Shirt Men Jersey Round Neck T` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki 16–45, futsal, gym, kerja lapangan |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **BAJU BERAT LEPAS FUTSAL?** | "Main 2 game, baju dah berat macam tuala." |
| B | **268 RIBU DAH TERJUAL** | "Kenapa ramai sangat beli jersi kosong ni?" |
| C | **SATU TEAM, SATU WARNA** | "Nak set team futsal murah? Ni caranya." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Main 2 game, baju dah berat macam tuala." | **BAJU BERAT LEPAS FUTSAL?** | close-up Zack perah baju kapas basah lepas futsal |
| 2–7 | MASALAH | "Jangan scroll dulu. Baju kapas berat bila berpeluh, lambat kering lepas futsal." | Masalah sebenar | medium shot gelanggang futsal, kawan-kawan berpeluh |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa advo jersi microfiber lelaki. Microfiber ringan, banyak warna, sesuai untuk team set." | ADVO jersi microfiber lelaki | Zack sado pakai jersi microfiber, percik air, kibas — demo: Zack percik air pada jersi, kibas — cepat kering; pakai main futsal. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack dengan kawan pakai warna sama, tunjuk ke bawah |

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
    "name": "ADVO jersi microfiber lelaki",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack perah baju kapas basah lepas futsal",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot gelanggang futsal, kawan-kawan berpeluh",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack sado pakai jersi microfiber, percik air, kibas",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack dengan kawan pakai warna sama, tunjuk ke bawah",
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
      "dialogue": "Main 2 game, baju dah berat macam tuala."
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Baju kapas berat bila berpeluh, lambat kering lepas futsal."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa advo jersi microfiber lelaki."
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
| TikTok | `rl0905_tt` | Main 2 game, baju dah berat macam tuala. 🛒 Beg kuning bawah! #RakLaris #jersikosong #futsalmalaysia #tiktokshopmalaysia |
| Instagram Reels | `rl0905_ig` | BAJU BERAT LEPAS FUTSAL? Main 2 game, baju dah berat macam tuala. ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #jersikosong #futsalmalaysia #affiliate |
| Facebook Reels | `rl0905_fb` | BAJU BERAT LEPAS FUTSAL? Main 2 game, baju dah berat macam tuala. ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #jersikosong #futsalmalaysia |
| YouTube Shorts | `rl0905_yt` | ADVO jersi microfiber lelaki | Baju Berat Lepas Futsal? #Shorts #RakLaris #jersikosong #futsalmalaysia |
| Threads | `rl0905_th` | Main 2 game, baju dah berat macam tuala. Microfiber ringan, banyak warna, sesuai untuk team set. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0905_th] (link affiliate, AI visual) #jersikosong |
| Shopee Video | `rl0905_sv` | ADVO jersi microfiber lelaki. Microfiber ringan, banyak warna, sesuai untuk team set. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** 'Terjual' ikut data FindNiche — sahkan angka dalam listing sebelum sebut, atau buang hook B. Jangan claim anti-bakteria tanpa bukti listing.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
