# RL-0807 · GOSMELL spray deodoran semula jadi 90ML

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Abang Zack · Template ITH: SB01 Hook → Problem → Solution → CTA

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | GOSMELL spray deodoran semula jadi 90ML (ketiak, badan, kaki) |
| Kategori | Beauty & Personal Care |
| Harga paparan | RM13.00 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 13.03K |
| Jumlah terjual | 149.27K |
| GMV | RM1.94M |
| Carian listing | `Spray Deodoran Semula Jadi GOSMELL 90ML` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki aktif, rider, pekerja lapangan, budak futsal |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **LEPAS FUTSAL, KASUT BAU?** | "Lepas futsal, kasut bau sampai kawan tutup hidung?" |
| B | **RIDER, NI UNTUK KORANG** | "Rider, seharian bawah panas — benda ni duduk dalam beg aku." |
| C | **SATU BOTOL, DUA TEMPAT** | "Satu botol untuk ketiak dengan kasut. Senang." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Lepas futsal, kasut bau sampai kawan tutup hidung?" | **LEPAS FUTSAL, KASUT BAU?** | close-up Abang Zack lepas futsal, kawan buat muka tutup hidung (lawak) |
| 2–7 | MASALAH | "Jangan scroll dulu. Bau badan/kasut lepas futsal atau seharian ride motor — segan masuk kereta kawan." | Masalah sebenar | medium shot tanggal kasut di bilik persalinan |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa gosmell spray deodoran semula jadi 90ml. Satu botol untuk ketiak dan kaki, saiz muat beg gym." | GOSMELL spray deodoran semula jadi 90ML | hero shot botol GOSMELL disembur ke dalam kasut — demo: Sembur ke ketiak dan dalam kasut futsal, senyum lega. |
| 15–20 | CTA | "Beg kuning bawah ni, check varian dulu." | 🛒 TEKAN BEG KUNING | half body segar, kemas, masuk kereta kawan |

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
    "name": "GOSMELL spray deodoran semula jadi 90ML",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Abang Zack lepas futsal, kawan buat muka tutup hidung (lawak)",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot tanggal kasut di bilik persalinan",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot botol GOSMELL disembur ke dalam kasut",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body segar, kemas, masuk kereta kawan",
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
      "dialogue": "Lepas futsal, kasut bau sampai kawan tutup hidung?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Bau badan/kasut lepas futsal atau seharian ride motor"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa gosmell spray deodoran semula jadi 90ml."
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
| TikTok | `rl0807_tt` | Lepas futsal, kasut bau sampai kawan tutup hidung? 🛒 Beg kuning bawah! #RakLaris #baubadan #lelakikemas #tiktokshopmalaysia |
| Instagram Reels | `rl0807_ig` | LEPAS FUTSAL, KASUT BAU? Lepas futsal, kasut bau sampai kawan tutup hidung? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #baubadan #lelakikemas #affiliate |
| Facebook Reels | `rl0807_fb` | LEPAS FUTSAL, KASUT BAU? Lepas futsal, kasut bau sampai kawan tutup hidung? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #baubadan #lelakikemas |
| YouTube Shorts | `rl0807_yt` | GOSMELL spray deodoran semula jadi 90ML | Lepas Futsal, Kasut Bau? #Shorts #RakLaris #baubadan #lelakikemas |
| Threads | `rl0807_th` | Lepas futsal, kasut bau sampai kawan tutup hidung? Satu botol untuk ketiak dan kaki, saiz muat beg gym. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0807_th] (link affiliate, AI visual) #baubadan |
| Shopee Video | `rl0807_sv` | GOSMELL spray deodoran semula jadi 90ML. Satu botol untuk ketiak dan kaki, saiz muat beg gym. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Kosmetik — tiada claim perubatan ('ubat bau badan', 'antibakteria 99%'). Sahkan kandungan/arah guna di listing.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
