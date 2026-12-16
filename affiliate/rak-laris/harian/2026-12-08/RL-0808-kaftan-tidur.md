# RL-0808 · BELLAHAZAHA Kaftan tidur wanita

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: T1 Pakai Produk Cara Natural / T9 Master 3-Scene

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | BELLAHAZAHA Kaftan tidur wanita (tidak luntur warna) |
| Kategori | Muslim Fashion |
| Harga paparan | RM12.49 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 21.92K |
| Jumlah terjual | 375.34K |
| GMV | RM4.69M |
| Carian listing | `BELLAHAZAHA Kaftan Dress Kaftan Tidur Perempuan` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Isteri, ibu, wanita 20–45; hadiah untuk mak |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **TIDUR PANAS MELEKAT?** | "Malam panas, baju tidur melekat kat badan?" |
| B | **375 RIBU TERJUAL. KENAPA?** | "Kaftan ni dah terjual lebih tiga ratus ribu helai. Aku tunjuk kenapa." |
| C | **POV: POSMEN KETUK PINTU** | "POV: posmen ketuk pintu, kau tak payah tukar baju." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Malam panas, baju tidur melekat kat badan?" | **TIDUR PANAS MELEKAT?** | close-up Kak Ain bertudung sarung di rumah waktu malam, kipas berpusing, nampak rimas |
| 2–7 | MASALAH | "Weh, dengar dulu. Baju tidur panas melekat — malam Malaysia panas, tidur tak lena; baju murah cepat luntur." | Masalah sebenar | medium shot bilik tidur malam, baju tebal melekat |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa bellahazaha kaftan tidur wanita. Longgar, ringan, boleh buka pintu terima parcel terus." | BELLAHAZAHA Kaftan tidur wanita | hero shot kaftan bercorak dipakai, kain beralun — demo: Kak Ain dalam kaftan longgar, pusing sekali, kain jatuh ringan; tunjuk lipatan kain. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body buka pintu terima parcel, selesa dan sopan |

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
    "name": "BELLAHAZAHA Kaftan tidur wanita",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain bertudung sarung di rumah waktu malam, kipas berpusing, nampak rimas",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot bilik tidur malam, baju tebal melekat",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot kaftan bercorak dipakai, kain beralun",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body buka pintu terima parcel, selesa dan sopan",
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
      "dialogue": "Malam panas, baju tidur melekat kat badan?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Baju tidur panas melekat"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa bellahazaha kaftan tidur wanita."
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
| TikTok | `rl0808_tt` | Malam panas, baju tidur melekat kat badan? 🛒 Beg kuning bawah! #RakLaris #kaftanmurah #bajutidur #tiktokshopmalaysia |
| Instagram Reels | `rl0808_ig` | TIDUR PANAS MELEKAT? Malam panas, baju tidur melekat kat badan? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #kaftanmurah #bajutidur #affiliate |
| Facebook Reels | `rl0808_fb` | TIDUR PANAS MELEKAT? Malam panas, baju tidur melekat kat badan? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #kaftanmurah #bajutidur |
| YouTube Shorts | `rl0808_yt` | BELLAHAZAHA Kaftan tidur wanita | Tidur Panas Melekat? #Shorts #RakLaris #kaftanmurah #bajutidur |
| Threads | `rl0808_th` | Malam panas, baju tidur melekat kat badan? Longgar, ringan, boleh buka pintu terima parcel terus. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0808_th] (link affiliate, AI visual) #kaftanmurah |
| Shopee Video | `rl0808_sv` | BELLAHAZAHA Kaftan tidur wanita. Longgar, ringan, boleh buka pintu terima parcel terus. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Corak/warna ikut gambar listing; saiz 'free size' sahkan ukuran dada/panjang. 'Tidak luntur' = ciri listing sahaja.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
