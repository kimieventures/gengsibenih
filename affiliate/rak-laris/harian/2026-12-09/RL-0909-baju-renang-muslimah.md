# RL-0909 · Baju renang muslimah sehelai lengan panjang berskirt

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · pindaan pengalaman pemakaian (8 Dis) · Batch 2026-12-09 · Persona: Kak Ain v2 (A) · Template ITH: T9 Fesyen Muslimah / SB01

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Baju renang muslimah sehelai lengan panjang berskirt |
| Kategori | Sports & Outdoor |
| Harga paparan | RM29.49 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 1.46K |
| Jumlah terjual | 18.16K |
| GMV | RM535.42K |
| Carian listing | `Baju Renang Sehelai, untuk Wanita, Nipis dan Lengan Panjang,` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Muslimah 18–45, family trip pantai/kolam, waterpark |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **MANDI KOLAM PAKAI T-SHIRT?** | "Mandi kolam pakai baju biasa, naik terus berat." |
| B | **POV: MAK PUN JOIN MAIN AIR** | "POV: kali ni mak tak duduk tepi, mak join sekali." |
| C | **NAIK DARI KOLAM, TETAP KEMAS** | "Naik dari kolam pun tetap kemas dan yakin." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Mandi kolam pakai baju biasa, naik terus berat." | **MANDI KOLAM PAKAI T-SHIRT?** | close-up Ain naik kolam dengan t-shirt basah berat, muka tak selesa |
| 2–7 | MASALAH | "Weh, dengar dulu. Mandi kolam pakai baju biasa — berat, melekat, nampak tak kemas; akhirnya duduk tepi je tengok anak main." | Masalah sebenar | Ain duduk tepi kolam tengok anak main, tak boleh join |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa baju renang muslimah sehelai lengan panjang berskirt. Sehelai, lengan panjang, berskirt — ringan dalam air, terletak kemas bila naik, yakin join anak main." | Baju renang muslimah sehelai lengan panjang berskirt | Ain pakai baju renang muslimah (produk listing) main air dengan anak, naik dari kolam — terletak kemas — demo: Ain pakai baju renang muslimah, berenang & main air dengan anak, naik dari kolam — baju tak berat, terletak kemas, skirt menutup. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | Ain senyum yakin bertuala tepi kolam, tunjuk ke bawah |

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
    "name": "Baju renang muslimah sehelai lengan panjang berskirt",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Ain naik kolam dengan t-shirt basah berat, muka tak selesa",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "Ain duduk tepi kolam tengok anak main, tak boleh join",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "Ain pakai baju renang muslimah (produk listing) main air dengan anak, naik dari kolam — terletak kemas",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "Ain senyum yakin bertuala tepi kolam, tunjuk ke bawah",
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
      "dialogue": "Mandi kolam pakai baju biasa, naik terus berat."
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Mandi kolam pakai baju biasa"
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa baju renang muslimah sehelai lengan panjang berskirt."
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
| TikTok | `rl0909_tt` | Mandi kolam pakai baju biasa, naik terus berat. 🛒 Beg kuning bawah! #RakLaris #bajurenangmuslimah #burkini #tiktokshopmalaysia |
| Instagram Reels | `rl0909_ig` | MANDI KOLAM PAKAI T-SHIRT? Mandi kolam pakai baju biasa, naik terus berat. ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #bajurenangmuslimah #burkini #affiliate |
| Facebook Reels | `rl0909_fb` | MANDI KOLAM PAKAI T-SHIRT? Mandi kolam pakai baju biasa, naik terus berat. ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #bajurenangmuslimah #burkini |
| YouTube Shorts | `rl0909_yt` | Baju renang muslimah sehelai lengan panjang berskirt | Mandi Kolam Pakai T-Shirt? #Shorts #RakLaris #bajurenangmuslimah #burkini |
| Threads | `rl0909_th` | Mandi kolam pakai baju biasa, naik terus berat. Sehelai, lengan panjang, berskirt — ringan dalam air, terletak kemas bila naik, yakin join anak main. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0909_th] (link affiliate, AI visual) #bajurenangmuslimah |
| Shopee Video | `rl0909_sv` | Baju renang muslimah sehelai lengan panjang berskirt. Sehelai, lengan panjang, berskirt — ringan dalam air, terletak kemas bila naik, yakin join anak main. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Sahkan model termasuk tudung/hood atau tidak; jangan claim 'UV protection' tanpa listing. Gaya Kak Ain: pakaian fitted menampakkan bentuk badan tetapi menutup aurat; produk dalam video MESTI sama potongan dengan gambar listing (jangan ubah panjang/fit produk). PENGALAMAN PEMAKAIAN: tunjuk melalui demo (gerak, cermin, sepanjang hari) — persona AI TIDAK boleh claim 'aku dah pakai X bulan'. Petikan pengalaman pembeli hanya dari ulasan sebenar dalam listing (Boss/Claude salin & sahkan), ditulis 'kata pembeli: …'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
