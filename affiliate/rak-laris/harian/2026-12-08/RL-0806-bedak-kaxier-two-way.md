# RL-0806 · KAXIER Powder Two Way Cake

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: B8 POV Pelanggan Cuba & Rekomen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | KAXIER Powder Two Way Cake (high coverage, oil control, matte) |
| Kategori | Beauty & Personal Care |
| Harga paparan | RM12.90 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 26.16K |
| Jumlah terjual | 108.77K |
| GMV | RM1.40M |
| Carian listing | `KAXIER Powder Two Way Cake Pressed Powder` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Wanita kulit berminyak, pekerja lapangan, pelajar |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **MUKA BERKILAT LEPAS LUNCH?** | "Lepas lunch je, muka berkilat macam lepas goreng pisang?" |
| B | **TOUCH-UP 10 SAAT** | "Ada meeting petang? Touch-up sepuluh saat je." |
| C | **108 RIBU ORANG DAH BELI** | "Lebih seratus ribu unit terjual. Aku nak tahu kenapa." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Lepas lunch je, muka berkilat macam lepas goreng pisang?" | **MUKA BERKILAT LEPAS LUNCH?** | close-up Kak Ain tengok cermin kereta, muka berkilat |
| 2–7 | MASALAH | "Weh, dengar dulu. Muka berkilat berminyak masa lunch — malu nak meeting petang." | Masalah sebenar | medium shot di kafeteria ofis, tisu lap minyak |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa kaxier powder two way cake. Compact muat beg; touch-up 10 saat." | KAXIER Powder Two Way Cake | hero shot compact KAXIER terbuka, span di tangan — demo: Buka compact, tepuk span pada bahagian T-zone, tunjuk cermin compact. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body di bilik meeting, muka matte, senyum yakin |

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
    "name": "KAXIER Powder Two Way Cake",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain tengok cermin kereta, muka berkilat",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot di kafeteria ofis, tisu lap minyak",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot compact KAXIER terbuka, span di tangan",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body di bilik meeting, muka matte, senyum yakin",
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
      "dialogue": "Lepas lunch je, muka berkilat macam lepas goreng pisang?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Muka berkilat berminyak masa lunch"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa kaxier powder two way cake."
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
| TikTok | `rl0806_tt` | Lepas lunch je, muka berkilat macam lepas goreng pisang? 🛒 Beg kuning bawah! #RakLaris #bedakmurah #kulitberminyak #tiktokshopmalaysia |
| Instagram Reels | `rl0806_ig` | MUKA BERKILAT LEPAS LUNCH? Lepas lunch je, muka berkilat macam lepas goreng pisang? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #bedakmurah #kulitberminyak #affiliate |
| Facebook Reels | `rl0806_fb` | MUKA BERKILAT LEPAS LUNCH? Lepas lunch je, muka berkilat macam lepas goreng pisang? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #bedakmurah #kulitberminyak |
| YouTube Shorts | `rl0806_yt` | KAXIER Powder Two Way Cake | Muka Berkilat Lepas Lunch? #Shorts #RakLaris #bedakmurah #kulitberminyak |
| Threads | `rl0806_th` | Lepas lunch je, muka berkilat macam lepas goreng pisang? Compact muat beg; touch-up 10 saat. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0806_th] (link affiliate, AI visual) #bedakmurah |
| Shopee Video | `rl0806_sv` | KAXIER Powder Two Way Cake. Compact muat beg; touch-up 10 saat. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Shade varian mesti ikut listing. Elak 'hilang jerawat'/'tutup jerawat 100%' — guna 'nampak lebih matte'. Hook C: angka terjual ikut paparan listing semasa siar.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
