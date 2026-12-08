# RL-0907 · QAYRAA P1 jersi muslimah athleisure

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Kak Ain v2 (A) · Template ITH: T9 Fesyen Muslimah / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | QAYRAA P1 jersi muslimah athleisure |
| Kategori | Womenswear & Underwear |
| Harga paparan | RM8.49 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 15.37K |
| Jumlah terjual | 1.08M |
| GMV | RM9.13M |
| Carian listing | `QAYRAA P1 (S-XL) Athleisure Jersi Muslimah PREMIUM Microfibe` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Muslimah 18–45, jogging, zumba, aktiviti sekolah |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **MUSLIMAH NAK JOGGING?** | "Nak jogging tapi baju sukan semua tak kena?" |
| B | **POV: OUTFIT JOGGING YANG TERLETAK** | "POV: keluar jogging, rasa yakin sebab outfit terletak elok." |
| C | **SOPAN TAPI NAMPAK HEBAT** | "Siapa kata muslimah tak boleh nampak hebat masa bersukan?" |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Nak jogging tapi baju sukan semua tak kena?" | **MUSLIMAH NAK JOGGING?** | close-up Ain cantik bertudung sukan tengok baju sukan longgar di cermin, muka tak puas hati |
| 2–7 | MASALAH | "Weh, dengar dulu. Baju sukan biasa sama ada terlalu longgar nampak selekeh, atau terlalu pendek tak sopan — hilang yakin nak senam di luar." | Masalah sebenar | Ain regang badan di taman, baju lama terselak / berkedut, betulkan |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa qayraa p1 jersi muslimah athleisure. Terletak elok di badan, nampak kemas & bergaya tapi tetap sopan — ringan, cepat kering, rasa yakin bila bergerak." | QAYRAA P1 jersi muslimah athleisure | Ain pakai jersi (produk listing) fitted di badan, pusing depan cermin, kemudian jogging & regang tangan tinggi — kemas, tak terselak — demo: Ain pakai jersi + seluar sukan fitted, pusing depan cermin tunjuk potongan elok di badan, kemudian jogging, regang tangan tinggi — baju kekal kemas, tak terselak. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | Ain senyum yakin selepas jogging, lap peluh, tunjuk ke bawah |

Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.

## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)
```json
{
  "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
  "aspect_ratio": "9:16",
  "character": {
    "description": "beautiful Malay woman 25-32 wearing a hijab, fit toned curvy figure, fitted athleisure outfit that follows her body shape while covering arms and legs, natural makeup, confident friendly smile",
    "face_reference": "ATTACH persona reference image (100% same face)"
  },
  "product": {
    "name": "QAYRAA P1 jersi muslimah athleisure",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Ain cantik bertudung sukan tengok baju sukan longgar di cermin, muka tak puas hati",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Ain regang badan di taman, baju lama terselak / berkedut, betulkan",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Ain pakai jersi (produk listing) fitted di badan, pusing depan cermin, kemudian jogging & regang tangan tinggi — kemas, tak terselak",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Ain senyum yakin selepas jogging, lap peluh, tunjuk ke bawah",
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
    "speaker": "beautiful Malay woman 25-32 wearing a hijab, fit toned curvy figure, fitted athleisure outfit that follows her body shape while covering arms and legs, natural makeup, confident friendly smile"
  },
  "scenes": [
    {
      "panel": 1,
      "camera": "slow push-in",
      "dialogue": "Nak jogging tapi baju sukan semua tak kena?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Baju sukan biasa sama ada terlalu longgar nampak selekeh, atau terlalu pendek tak sopan"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa qayraa p1 jersi muslimah athleisure."
    },
    {
      "panel": 4,
      "camera": "static, subject points down to bottom of frame",
      "dialogue": "Aku letak kat beg kuning, tengok sendiri."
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
| TikTok | `rl0907_tt` | Nak jogging tapi baju sukan semua tak kena? 🛒 Beg kuning bawah! #RakLaris #jersimuslimah #muslimahactive #tiktokshopmalaysia |
| Instagram Reels | `rl0907_ig` | MUSLIMAH NAK JOGGING? Nak jogging tapi baju sukan semua tak kena? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #jersimuslimah #muslimahactive #affiliate |
| Facebook Reels | `rl0907_fb` | MUSLIMAH NAK JOGGING? Nak jogging tapi baju sukan semua tak kena? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #jersimuslimah #muslimahactive |
| YouTube Shorts | `rl0907_yt` | QAYRAA P1 jersi muslimah athleisure | Muslimah Nak Jogging? #Shorts #RakLaris #jersimuslimah #muslimahactive |
| Threads | `rl0907_th` | Nak jogging tapi baju sukan semua tak kena? Terletak elok di badan, nampak kemas & bergaya tapi tetap sopan — ringan, cepat kering, rasa yakin bila bergerak. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0907_th] (link affiliate, AI visual) #jersimuslimah |
| Shopee Video | `rl0907_sv` | QAYRAA P1 jersi muslimah athleisure. Terletak elok di badan, nampak kemas & bergaya tapi tetap sopan — ringan, cepat kering, rasa yakin bila bergerak. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Angka terjual ikut FindNiche — sahkan dalam listing. Sahkan varian P1/P2/P3 & saiz. Gaya Kak Ain: pakaian fitted menampakkan bentuk badan tetapi menutup aurat; produk dalam video MESTI sama potongan dengan gambar listing (jangan ubah panjang/fit produk). PENGALAMAN PEMAKAIAN: tunjuk melalui demo (gerak, cermin, sepanjang hari) — persona AI TIDAK boleh claim 'aku dah pakai X bulan'. Petikan pengalaman pembeli hanya dari ulasan sebenar dalam listing (Boss/Claude salin & sahkan), ditulis 'kata pembeli: …'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
