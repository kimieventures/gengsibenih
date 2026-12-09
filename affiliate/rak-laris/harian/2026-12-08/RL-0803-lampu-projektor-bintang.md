# RL-0803 · Lampu tayangan bintang dengan alat kawalan jauh

**Status:** ✅ LULUS AZIZUL (8 Dis 2026) — sedia produksi media · Batch 2026-12-08 · Persona: Kak Ain · Template ITH: PB7 POV Hidupkan Lampu, Vibe Terus Berubah / HL4

## 1. Data produk (petunjuk pasaran)
| Medan | Nilai |
|---|---|
| Nama listing | Lampu tayangan bintang dengan alat kawalan jauh (7 corak warna, USB) |
| Kategori | Phones & Electronics |
| Harga paparan | RM14.50 (jangan sebut tepat dalam video) |
| Order 7 hari (TikTok MY) | 8.25K |
| Jumlah terjual | 62.95K |
| GMV | RM912.77K |
| Carian listing | `Lampu Tayangan Bintang Alat Kawalan Jauh 7 Corak Warna USB` |
| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |
| Audiens | Ibu bapa, pasangan muda, pelajar hiasan bilik; hadiah 12.12 |

## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)
| Var | Teks skrin (frame pertama) | VO 0–2 s |
|---|---|---|
| A | **TUTUP LAMPU. TENGOK SILING.** | "Tutup lampu bilik… dan tengok siling ni." |
| B | **HADIAH 12.12 BAWAH RM20** | "Cari hadiah 12.12 yang orang terus terkejut? Ni dia." |
| C | **BILIK BOSAN? 3 SAAT JE** | "Bilik bosan boleh jadi macam ni dalam tiga saat." |

## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)
| Saat | Babak | VO (BM santai) | Teks skrin | Visual |
|---|---|---|---|---|
| 0–2 | HOOK | "Tutup lampu bilik… dan tengok siling ni." | **TUTUP LAMPU. TENGOK SILING.** | close-up Kak Ain di bilik gelap, jari pada suis lampu |
| 2–7 | MASALAH | "Weh, dengar dulu. Bilik nampak bosan dan anak susah nak tidur bila lampu besar ditutup." | Masalah sebenar | medium shot bilik biasa malap, anak gelisah atas katil |
| 7–15 | PENYELESAIAN | "Sampai aku jumpa lampu tayangan bintang dengan alat kawalan jauh. Ubah suasana bilik tanpa renovate; remote 7 corak warna; cucuk USB." | Lampu tayangan bintang dengan alat kawalan jauh | hero shot projektor di meja sisi memancarkan bintang ke siling — demo: Tutup lampu siling, tekan remote — siling terus penuh corak bintang bergerak. |
| 15–20 | CTA | "Aku letak kat beg kuning, tengok sendiri." | 🛒 TEKAN BEG KUNING | half body Kak Ain dan bilik penuh cahaya bintang lembut |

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
    "name": "Lampu tayangan bintang dengan alat kawalan jauh",
    "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"
  },
  "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
  "panels": {
    "panel_1_hook": {
      "shot": "close-up 50mm, eye contact",
      "action": "close-up Kak Ain di bilik gelap, jari pada suis lampu",
      "mood": "relatable, curious"
    },
    "panel_2_problem": {
      "shot": "medium 35mm, slightly underexposed",
      "action": "medium shot bilik biasa malap, anak gelisah atas katil",
      "mood": "real struggle, empathy"
    },
    "panel_3_solution": {
      "shot": "product hero 50mm, bright key light",
      "action": "hero shot projektor di meja sisi memancarkan bintang ke siling",
      "mood": "relief, confident"
    },
    "panel_4_cta": {
      "shot": "half body 35mm, warm golden light",
      "action": "half body Kak Ain dan bilik penuh cahaya bintang lembut",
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
      "dialogue": "Tutup lampu bilik… dan tengok siling ni."
    },
    {
      "panel": 2,
      "camera": "handheld slight shake",
      "dialogue": "Bilik nampak bosan dan anak susah nak tidur bila lampu besar ditutup."
    },
    {
      "panel": 3,
      "camera": "orbit around product, rack focus to product",
      "dialogue": "Sampai aku jumpa lampu tayangan bintang dengan alat kawalan jauh."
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
| TikTok | `rl0803_tt` | Tutup lampu bilik… dan tengok siling ni. 🛒 Beg kuning bawah! #RakLaris #hiasanbilik #hadiah1212 #tiktokshopmalaysia |
| Instagram Reels | `rl0803_ig` | TUTUP LAMPU. TENGOK SILING. Tutup lampu bilik… dan tengok siling ni. ⏎ 👉 Link di bio (Rak Laris). Save untuk nanti! ⏎ #RakLaris #hiasanbilik #hadiah1212 #affiliate |
| Facebook Reels | `rl0803_fb` | TUTUP LAMPU. TENGOK SILING. Tutup lampu bilik… dan tengok siling ni. ⏎ Link produk dalam komen pertama 👇 (link affiliate) ⏎ #RakLaris #hiasanbilik #hadiah1212 |
| YouTube Shorts | `rl0803_yt` | Lampu tayangan bintang dengan alat kawalan jauh | Tutup Lampu. Tengok Siling. #Shorts #RakLaris #hiasanbilik #hadiah1212 |
| Threads | `rl0803_th` | Tutup lampu bilik… dan tengok siling ni. Ubah suasana bilik tanpa renovate; remote 7 corak warna; cucuk USB. Aku kumpul dalam Rak Laris: [LINK AFFILIATE rl0803_th] (link affiliate, AI visual) #hiasanbilik |
| Shopee Video | `rl0803_sv` | Lampu tayangan bintang dengan alat kawalan jauh. Ubah suasana bilik tanpa renovate; remote 7 corak warna; cucuk USB. Semak varian sebelum checkout. (Video AI) |

## 7. Pematuhan (Compliance) — semak sebelum LULUS
- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)
- [ ] Label AI-generated + affiliate/paid partnership di setiap platform
- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan
- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil
- [ ] Muzik dari library platform sahaja
- [ ] **Khusus produk:** Corak/warna ikut listing sebenar; video Flow mesti guna gambar produk listing. Jangan claim 'bantu tidur' sebagai fakta — guna 'suasana lebih tenang'.

## 8. Keputusan Boss
`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).
