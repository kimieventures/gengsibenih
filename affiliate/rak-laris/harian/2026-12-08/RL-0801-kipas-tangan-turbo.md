# RL-0801 · Kipas tangan Turbo-Fan 199 kelajuan

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: TG13 Masalah + Penyelesaian + Viral / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Kipas tangan Turbo-Fan 199 kelajuan (bladeless, 3000mAh, USB-C, paparan LED) |
| Kategori | Phones & Electronics |
| Harga paparan | RM7.49 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 6.80K |
| Jumlah terjual | 187.21K |
| GMV | RM1.40M |
| Carian listing | `Turbo-Fan 199 Speed Handheld Portable Bladeless Mini Fan 3000mAh` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Pekerja naik LRT/MRT, pelajar, mak-mak tunggu anak sekolah |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **ORANG KL! LRT PANAS?** | "Orang KL, korang sampai ofis dah lencun ke?" |
| B | **RM7 JE. SERIUS.** | "Benda bawah sepuluh ringgit ni selamatkan aku dari panas LRT." |
| C | **199 KELAJUAN?!** | "Kipas kecik ni ada 199 kelajuan. Aku test tahap paling kuat." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Orang KL, korang sampai ofis dah lencun ke?" | **ORANG KL! LRT PANAS?** | close-up Kak Ain dalam gerabak LRT sesak, peluh di dahi |
| 2–7 | MASALAH | "Weh, dengar dulu. Berpeluh dalam LRT sesak dan tunggu bas tengah hari — baju lencun sebelum sampai ofis." | Masalah sebenar | medium shot berdiri berhimpit, kipas lama/tisu tak membantu |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa kipas tangan turbo-fan 199 kelajuan. Kecil muat beg tangan, cas Type-C, tiada bilah terdedah." | Kipas tangan Turbo-Fan 199 kelajuan | hero shot kipas putih dalam tangan, paparan LED menyala — demo: Keluarkan kipas dari beg tangan, tekan butang, tunjuk paparan LED naik ke 199, rambut/tudung bergerak. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body senyum tenang dalam LRT, kipas di tangan |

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
    "name": "Kipas tangan Turbo-Fan 199 kelajuan",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain dalam gerabak LRT sesak, peluh di dahi",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot berdiri berhimpit, kipas lama/tisu tak membantu",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot kipas putih dalam tangan, paparan LED menyala",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body senyum tenang dalam LRT, kipas di tangan",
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
      "dialogue": "Orang KL, korang sampai ofis dah lencun ke?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Berpeluh dalam LRT sesak dan tunggu bas tengah hari"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa kipas tangan turbo-fan 199 kelajuan."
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
| TikTok | `rl0801_tt` | Orang KL, korang sampai ofis dah lencun ke? 🛒 Beg kuning bawah! #RakLaris #kipasmini #lrtlife #tiktokshopmalaysia |
| Instagram Reels | `rl0801_ig` | ORANG KL! LRT PANAS? Orang KL, korang sampai ofis dah lencun ke? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #kipasmini #lrtlife #affiliate |
| Facebook Reels | `rl0801_fb` | ORANG KL! LRT PANAS? Orang KL, korang sampai ofis dah lencun ke? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #kipasmini #lrtlife |
| YouTube Shorts | `rl0801_yt` | Kipas tangan Turbo-Fan 199 kelajuan | Orang Kl! Lrt Panas? #Shorts #RakLaris #kipasmini #lrtlife |
| Threads | `rl0801_th` | Orang KL, korang sampai ofis dah lencun ke? Kecil muat beg tangan, cas Type-C, tiada bilah terdedah. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0801_th] (link affiliate, AI visual) #kipasmini |
| Shopee Video | `rl0801_sv` | Kipas tangan Turbo-Fan 199 kelajuan. Kecil muat beg tangan, cas Type-C, tiada bilah terdedah. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Sahkan varian warna & kandungan kotak (tali lanyard?), kapasiti bateri ikut listing. Jangan sebut 'selamat untuk kanak-kanak' melainkan listing sahkan.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
