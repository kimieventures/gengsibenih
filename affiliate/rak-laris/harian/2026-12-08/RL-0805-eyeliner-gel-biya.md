# RL-0805 · BIYA Gel eyeliner pencil 1.7mm

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: B10 Master 3-Scene: Hook + Cuba + Hasil / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | BIYA Gel eyeliner pencil 1.7mm (tahan lama, kalis air & peluh) |
| Kategori | Beauty & Personal Care |
| Harga paparan | RM6.90 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 41.09K |
| Jumlah terjual | 94.25K |
| GMV | RM650.35K |
| Carian listing | `BIYA Gel eyeliner pencil 1.7mm` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Wanita bekerja 18–35, pelajar IPT, ibu muda |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **MATA PANDA PUKUL 2 PETANG?** | "Pukul dua petang, mata dah jadi panda?" |
| B | **#1 BEAUTY TIKTOK MINGGU NI** | "Ni antara eyeliner paling laju terjual dekat TikTok Malaysia minggu ni." |
| C | **JOM TEST: SAPU JARI** | "Orang kata eyeliner murah cepat cair. Jom test dekat tangan." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Pukul dua petang, mata dah jadi panda?" | **MATA PANDA PUKUL 2 PETANG?** | close-up Kak Ain di cermin tandas ofis, eyeliner comot |
| 2–7 | MASALAH | "Weh, dengar dulu. Eyeliner cair jadi 'panda' tengah hari sebab cuaca panas lembab Malaysia." | Masalah sebenar | medium shot berpeluh di luar bangunan tengah hari |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa biya gel eyeliner pencil 1.7mm. Hujung 1.7mm senang lukis; pigmen pekat." | BIYA Gel eyeliner pencil 1.7mm | hero shot pensel eyeliner dalam tangan, garisan kemas di belakang tangan — demo: Lukis garisan pada belakang tangan, tunggu, sapu dengan jari — tunjuk keadaan selepas. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body senyum, mata kemas, pegang produk |

Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.

## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)
```json
{
  "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
  "aspect_ratio": "9:16",
  "character": {
    "description": "Malay woman 29-35, casual dusty-pink shawl hijab, oval face, light-medium natural skin texture, friendly smile, no-makeup makeup",
    "face_reference": "ATTACH persona reference image (100% same face)"
  },
  "product": {
    "name": "BIYA Gel eyeliner pencil 1.7mm",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain di cermin tandas ofis, eyeliner comot",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot berpeluh di luar bangunan tengah hari",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot pensel eyeliner dalam tangan, garisan kemas di belakang tangan",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body senyum, mata kemas, pegang produk",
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
    "speaker": "Malay woman 29-35, casual dusty-pink shawl hijab, oval face, light-medium natural skin texture, friendly smile, no-makeup makeup"
  },
  "scenes": [
    {
      "panel": 1,
      "camera": "slow push-in",
      "dialogue": "Pukul dua petang, mata dah jadi panda?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Eyeliner cair jadi 'panda' tengah hari sebab cuaca panas lembab Malaysia."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa biya gel eyeliner pencil 1.7mm."
    },
    {
      "panel": 4,
      "camera": "static, subject points down to bottom of frame",
      "dialogue": "Aku letak kat beg kuning, tengok sendiri."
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
| TikTok | `rl0805_tt` | Pukul dua petang, mata dah jadi panda? 🛒 Beg kuning bawah! #RakLaris #eyelinermurah #makeupmalaysia #tiktokshopmalaysia |
| Instagram Reels | `rl0805_ig` | MATA PANDA PUKUL 2 PETANG? Pukul dua petang, mata dah jadi panda? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #eyelinermurah #makeupmalaysia #affiliate |
| Facebook Reels | `rl0805_fb` | MATA PANDA PUKUL 2 PETANG? Pukul dua petang, mata dah jadi panda? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #eyelinermurah #makeupmalaysia |
| YouTube Shorts | `rl0805_yt` | BIYA Gel eyeliner pencil 1.7mm | Mata Panda Pukul 2 Petang? #Shorts #RakLaris #eyelinermurah #makeupmalaysia |
| Threads | `rl0805_th` | Pukul dua petang, mata dah jadi panda? Hujung 1.7mm senang lukis; pigmen pekat. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0805_th] (link affiliate, AI visual) #eyelinermurah |
| Shopee Video | `rl0805_sv` | BIYA Gel eyeliner pencil 1.7mm. Hujung 1.7mm senang lukis; pigmen pekat. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** 'Kalis air/peluh' hanya boleh disebut sebagai ciri listing ('listing kata kalis peluh') — demo sebenar perlu footage Boss; AI demo = label Ilustrasi. Hook B: sahkan masih top ranking semasa siar.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
