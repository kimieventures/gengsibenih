# RL-0802 · Pengecas 120W + kabel pengecasan pantas 4-dalam-1

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Abang Zack · Template ITH: TG2 Kenapa Gadget Jadi Lembab / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Pengecas 120W + kabel pengecasan pantas 4-dalam-1 (Type-C 65W) |
| Kategori | Phones & Electronics |
| Harga paparan | RM15.00 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 8.32K |
| Jumlah terjual | 22.12K |
| GMV | RM331.86K |
| Carian listing | `Pengecas 120W Kabel Pengecasan 4-Dalam-1 Type-C 65W` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Keluarga ramai gajet, pekerja ofis, orang travel balik kampung |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **SATU RUMAH, SATU CHARGER** | "Rumah korang pun berebut charger tiap malam?" |
| B | **BALIK KAMPUNG = BAWA 4 KABEL?** | "Balik kampung cuti sekolah ni, jangan bawak empat kabel lagi." |
| C | **IPHONE + ANDROID SEKALI** | "Satu kabel, iPhone dengan Android cas sekali. Jom tengok." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Rumah korang pun berebut charger tiap malam?" | **SATU RUMAH, SATU CHARGER** | close-up Abang Zack pegang 4 kabel berselirat, muka bosan |
| 2–7 | MASALAH | "Jangan scroll dulu. Satu rumah berebut charger — iPhone, Android, earbuds, semua kabel lain-lain dan berselirat." | Masalah sebenar | medium shot ruang tamu, ahli keluarga berebut soket |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa pengecas 120w + kabel pengecasan pantas 4-dalam-1. Satu kabel untuk Lightning + Type-C + Micro USB — kurang kabel dalam beg." | Pengecas 120W + kabel pengecasan pantas 4-dalam-1 | hero shot kabel 4-dalam-1 dicucuk ke dua telefon — demo: Satu kabel bercabang dicucuk ke iPhone dan Android serentak. |
| 15–20 | CTA | "Beg kuning bawah ni, check varian dulu." | 🛒 TEKAN BEG KUNING | half body senyum, letak kabel kemas dalam beg |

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
    "name": "Pengecas 120W + kabel pengecasan pantas 4-dalam-1",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Abang Zack pegang 4 kabel berselirat, muka bosan",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot ruang tamu, ahli keluarga berebut soket",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot kabel 4-dalam-1 dicucuk ke dua telefon",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body senyum, letak kabel kemas dalam beg",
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
      "dialogue": "Rumah korang pun berebut charger tiap malam?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Satu rumah berebut charger"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa pengecas 120w + kabel pengecasan pantas 4-dalam-1."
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
| TikTok | `rl0802_tt` | Rumah korang pun berebut charger tiap malam? 🛒 Beg kuning bawah! #RakLaris #kabelcharger #gadgetmurah #tiktokshopmalaysia |
| Instagram Reels | `rl0802_ig` | SATU RUMAH, SATU CHARGER Rumah korang pun berebut charger tiap malam? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #kabelcharger #gadgetmurah #affiliate |
| Facebook Reels | `rl0802_fb` | SATU RUMAH, SATU CHARGER Rumah korang pun berebut charger tiap malam? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #kabelcharger #gadgetmurah |
| YouTube Shorts | `rl0802_yt` | Pengecas 120W + kabel pengecasan pantas 4-dalam-1 | Satu Rumah, Satu Charger #Shorts #RakLaris #kabelcharger #gadgetmurah |
| Threads | `rl0802_th` | Rumah korang pun berebut charger tiap malam? Satu kabel untuk Lightning + Type-C + Micro USB — kurang kabel dalam beg. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0802_th] (link affiliate, AI visual) #kabelcharger |
| Shopee Video | `rl0802_sv` | Pengecas 120W + kabel pengecasan pantas 4-dalam-1. Satu kabel untuk Lightning + Type-C + Micro USB — kurang kabel dalam beg. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** WAJIB semak listing: watt sebenar (120W/65W) bergantung adaptor & peranti — JANGAN sebut kelajuan cas atau watt dalam VO. Sahkan jenis hujung kabel varian.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
