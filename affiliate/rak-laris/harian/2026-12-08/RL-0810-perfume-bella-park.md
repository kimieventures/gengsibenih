# RL-0810 · BELLA PARK Perfume Pink Edition

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: P3 POV Bila Orang Tanya Pakai Pewangi Apa / P11

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | BELLA PARK Perfume Pink Edition |
| Kategori | Beauty & Personal Care (Fragrance) |
| Harga paparan | RM35.00 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 13.16K |
| Jumlah terjual | 227.70K |
| GMV | RM7.97M |
| Carian listing | `BELLA PARK PERFUME PINK EDITION` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Wanita 18–35, hadiah 12.12 / hari jadi |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **POV: KAWAN TANYA PAKAI APA** | "POV: kawan ofis tanya, 'Kau pakai perfume apa ni?'" |
| B | **HADIAH 12.12 YANG SELAMAT** | "Tak tahu nak hadiahkan apa 12.12? Ni pilihan selamat." |
| C | **227 RIBU BOTOL TERJUAL** | "Dua ratus ribu lebih botol terjual. Aku nak bau sendiri." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "POV: kawan ofis tanya, 'Kau pakai perfume apa ni?'" | **POV: KAWAN TANYA PAKAI APA** | close-up Kak Ain di meja ofis, rakan sekerja condong bertanya |
| 2–7 | MASALAH | "Weh, dengar dulu. Pewangi murah hilang sebelum tengah hari; pewangi mahal tak mampu." | Masalah sebenar | medium shot pagi tergesa, pewangi lama tak terasa |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa bella park perfume pink edition. Harga mampu milik untuk hadiah; botol cantik untuk gift." | BELLA PARK Perfume Pink Edition | hero shot botol pink Bella Park disembur di pergelangan — demo: Sembur sekali di pergelangan tangan, kawan pejabat lalu dan tanya. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body berjalan yakin di lobi ofis, botol di tangan |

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
    "name": "BELLA PARK Perfume Pink Edition",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain di meja ofis, rakan sekerja condong bertanya",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot pagi tergesa, pewangi lama tak terasa",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot botol pink Bella Park disembur di pergelangan",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body berjalan yakin di lobi ofis, botol di tangan",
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
      "dialogue": "POV: kawan ofis tanya, 'Kau pakai perfume apa ni?'"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Pewangi murah hilang sebelum tengah hari; pewangi mahal tak mampu."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa bella park perfume pink edition."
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
| TikTok | `rl0810_tt` | POV: kawan ofis tanya, 'Kau pakai perfume apa ni?' 🛒 Beg kuning bawah! #RakLaris #perfumemurah #hadiah1212 #tiktokshopmalaysia |
| Instagram Reels | `rl0810_ig` | POV: KAWAN TANYA PAKAI APA POV: kawan ofis tanya, 'Kau pakai perfume apa ni?' ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #perfumemurah #hadiah1212 #affiliate |
| Facebook Reels | `rl0810_fb` | POV: KAWAN TANYA PAKAI APA POV: kawan ofis tanya, 'Kau pakai perfume apa ni?' ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #perfumemurah #hadiah1212 |
| YouTube Shorts | `rl0810_yt` | BELLA PARK Perfume Pink Edition | Pov: Kawan Tanya Pakai Apa #Shorts #RakLaris #perfumemurah #hadiah1212 |
| Threads | `rl0810_th` | POV: kawan ofis tanya, 'Kau pakai perfume apa ni?' Harga mampu milik untuk hadiah; botol cantik untuk gift. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0810_th] (link affiliate, AI visual) #perfumemurah |
| Shopee Video | `rl0810_sv` | BELLA PARK Perfume Pink Edition. Harga mampu milik untuk hadiah; botol cantik untuk gift. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Bau tidak boleh dibuktikan dalam video — jangan claim 'tahan 12 jam'. Pastikan listing kedai rasmi/asli (elak tiruan). Harga RM35 = Yield (komisen per unit lebih besar).

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
