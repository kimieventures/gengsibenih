# RL-0809 · BMS Garbamon plastik sampah gulung heavy duty

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: HL3 Produk Kecil, Impak Besar / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | BMS Garbamon plastik sampah gulung heavy duty (jumbo, tebal) |
| Kategori | Home Supplies |
| Harga paparan | RM7.96 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 16.30K |
| Jumlah terjual | 114.57K |
| GMV | RM911.98K |
| Carian listing | `BMS Garbamon Garbage Bag Heavy duty on roll Jumbo` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Suri rumah, keluarga besar, penyewa rumah |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **PLASTIK SAMPAH KOYAK LAGI?!** | "Angkat sampah, plastik koyak, air meleleh. Siapa pernah?" |
| B | **16 RIBU ORDER SEMINGGU** | "Plastik sampah ni enam belas ribu order seminggu. Ada sebab." |
| C | **JOM TEST: ISI PENUH** | "Jom test, isi penuh sampah dapur, angkat tinggi." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Angkat sampah, plastik koyak, air meleleh. Siapa pernah?" | **PLASTIK SAMPAH KOYAK LAGI?!** | close-up Kak Ain muka 'alamak' pegang plastik koyak |
| 2–7 | MASALAH | "Weh, dengar dulu. Plastik sampah koyak masa angkat — air sampah meleleh atas lantai dapur." | Masalah sebenar | medium shot lantai dapur kotor dengan tumpahan |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa bms garbamon plastik sampah gulung heavy duty. Gulungan senang tarik satu-satu; tebal untuk sampah dapur." | BMS Garbamon plastik sampah gulung heavy duty | hero shot gulungan plastik hitam BMS, tarik sehelai — demo: Tarik satu plastik dari gulungan, isi sampah berat, angkat tinggi tanpa koyak. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body angkat beg sampah penuh dengan yakin keluar rumah |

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
    "name": "BMS Garbamon plastik sampah gulung heavy duty",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain muka 'alamak' pegang plastik koyak",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot lantai dapur kotor dengan tumpahan",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot gulungan plastik hitam BMS, tarik sehelai",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body angkat beg sampah penuh dengan yakin keluar rumah",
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
      "dialogue": "Angkat sampah, plastik koyak, air meleleh. Siapa pernah?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Plastik sampah koyak masa angkat"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa bms garbamon plastik sampah gulung heavy duty."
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
| TikTok | `rl0809_tt` | Angkat sampah, plastik koyak, air meleleh. Siapa pernah? 🛒 Beg kuning bawah! #RakLaris #plastiksampah #rumahkemas #tiktokshopmalaysia |
| Instagram Reels | `rl0809_ig` | PLASTIK SAMPAH KOYAK LAGI?! Angkat sampah, plastik koyak, air meleleh. Siapa pernah? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #plastiksampah #rumahkemas #affiliate |
| Facebook Reels | `rl0809_fb` | PLASTIK SAMPAH KOYAK LAGI?! Angkat sampah, plastik koyak, air meleleh. Siapa pernah? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #plastiksampah #rumahkemas |
| YouTube Shorts | `rl0809_yt` | BMS Garbamon plastik sampah gulung heavy duty | Plastik Sampah Koyak Lagi?! #Shorts #RakLaris #plastiksampah #rumahkemas |
| Threads | `rl0809_th` | Angkat sampah, plastik koyak, air meleleh. Siapa pernah? Gulungan senang tarik satu-satu; tebal untuk sampah dapur. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0809_th] (link affiliate, AI visual) #plastiksampah |
| Shopee Video | `rl0809_sv` | BMS Garbamon plastik sampah gulung heavy duty. Gulungan senang tarik satu-satu; tebal untuk sampah dapur. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Saiz & bilangan helai ikut varian listing. Elak claim 'takkan koyak' — guna 'lebih tebal dari plastik biasa yang aku pakai' hanya jika diuji; jika tidak, 'listing kata heavy duty'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
