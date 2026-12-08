# RL-0904 · RHINOJR singlet inner seamless lelaki

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Abang Zack v2 · Template ITH: T1 Fesyen / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | RHINOJR singlet inner seamless lelaki |
| Kategori | Menswear & Underwear |
| Harga paparan | RM3.4 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 7.36K |
| Jumlah terjual | 52.46K |
| GMV | RM178.36K |
| Carian listing | `TS24 RHINOJR Men Inner Tank Shirt Seamless Cooling Silk Sing` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Lelaki pekerja ofis & gym, cuaca panas |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **KEMEJA TOMPOK PELUH?** | "Baru pukul 10 pagi, kemeja dah tompok?" |
| B | **INNER RAHSIA ABANG GYM** | "Ni rahsia kemeja nampak kemas sepanjang hari." |
| C | **GYM + OFIS, SATU SINGLET** | "Pagi gym, petang ofis — satu singlet." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Baru pukul 10 pagi, kemeja dah tompok?" | **KEMEJA TOMPOK PELUH?** | close-up Zack ofis tengok tompok peluh di kemeja |
| 2–7 | MASALAH | "Jangan scroll dulu. Kemeja ofis lencun peluh, nampak tompok bawah ketiak." | Masalah sebenar | medium shot Zack LRT panas, kemeja melekat |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa rhinojr singlet inner seamless lelaki. Seamless, sejuk dipakai, tak nampak garisan bawah kemeja." | RHINOJR singlet inner seamless lelaki | Zack gym pakai singlet seamless angkat dumbbell (badan sado, berbaju singlet) — demo: Zack pakai singlet seamless di bawah kemeja; versi gym: singlet sahaja angkat dumbbell. |
| 15–20 | CTA | "Beg kuning bawah ni, check saiz dulu." | 🛒 TEKAN BEG KUNING | Zack betulkan kemeja kemas di ofis, senyum, tunjuk ke bawah |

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
    "name": "RHINOJR singlet inner seamless lelaki",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Zack ofis tengok tompok peluh di kemeja",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot Zack LRT panas, kemeja melekat",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Zack gym pakai singlet seamless angkat dumbbell (badan sado, berbaju singlet)",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Zack betulkan kemeja kemas di ofis, senyum, tunjuk ke bawah",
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
      "dialogue": "Baru pukul 10 pagi, kemeja dah tompok?"
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Kemeja ofis lencun peluh, nampak tompok bawah ketiak."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa rhinojr singlet inner seamless lelaki."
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
| TikTok | `rl0904_tt` | Baru pukul 10 pagi, kemeja dah tompok? 🛒 Beg kuning bawah! #RakLaris #singletlelaki #innerlelaki #tiktokshopmalaysia |
| Instagram Reels | `rl0904_ig` | KEMEJA TOMPOK PELUH? Baru pukul 10 pagi, kemeja dah tompok? ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #singletlelaki #innerlelaki #affiliate |
| Facebook Reels | `rl0904_fb` | KEMEJA TOMPOK PELUH? Baru pukul 10 pagi, kemeja dah tompok? ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #singletlelaki #innerlelaki |
| YouTube Shorts | `rl0904_yt` | RHINOJR singlet inner seamless lelaki | Kemeja Tompok Peluh? #Shorts #RakLaris #singletlelaki #innerlelaki |
| Threads | `rl0904_th` | Baru pukul 10 pagi, kemeja dah tompok? Seamless, sejuk dipakai, tak nampak garisan bawah kemeja. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0904_th] (link affiliate, AI visual) #singletlelaki |
| Shopee Video | `rl0904_sv` | RHINOJR singlet inner seamless lelaki. Seamless, sejuk dipakai, tak nampak garisan bawah kemeja. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Jangan claim 'anti-peluh 100%' / 'sejuk 5 darjah'. Sahkan bahan & saiz.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
