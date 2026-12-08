# Persona Rak Laris (Character Studio — langkah 1 prosedur ITH)

Dua watak AI tetap. Kedua-duanya **AI sepenuhnya** (bukan wajah orang sebenar) → setiap video dilabel AI-generated.
Jana sekali di Gemini/Flow dengan spesifikasi di bawah (struktur CH02/CH01 + CH04 expression sheet), simpan gambar rujukan, kemudian **lampir gambar yang sama** dalam setiap storyboard supaya muka konsisten.

## 1. Kak Ain — "kakak bijak belanja" (default: rumah, dapur, kecantikan, fesyen)
| Medan CH01 | Pilihan |
|---|---|
| Etnik | Melayu |
| Umur | 29–35 (dewasa, confident) |
| Hijab | Hijab casual (shawl biasa) — warna dusty pink / cream |
| Bentuk muka | Oval |
| Kulit | Light medium, natural (sikit tekstur) |
| Mata | Almond, coklat gelap, bulu mata natural |
| Ekspresi | Friendly smile — mesra, macam kawan pejabat |
| Makeup | No-makeup makeup |
| Kamera | Close-up dada ke atas, 85mm, latar rumah teres kabur, cahaya tingkap |
| Suara VO | BM Malaysia santai, sedikit loghat KL; pace laju-sederhana |
| Ayat tetap | Buka: "Weh, dengar dulu." · Tutup: "Aku letak kat beg kuning, tengok sendiri." |

## 2. Abang Zack — "abang gajet praktikal" (default: gajet, kereta, aksesori telefon)
| Medan CH02 | Pilihan |
|---|---|
| Etnik | Melayu |
| Umur | 23–28 (mature muda, sharp) |
| Rambut | Textured crop, hitam |
| Facial hair | Light stubble |
| Bentuk muka | Oval |
| Kulit | Medium, matte natural |
| Ekspresi | Warm smile — trustworthy |
| Kamera | Close-up, 85mm, latar kereta/meja kerja kabur, cahaya semula jadi |
| Suara VO | BM santai, tenaga tinggi; boleh selit English ringan ("game changer") |
| Ayat tetap | Buka: "Jangan scroll dulu." · Tutup: "Beg kuning bawah ni, check varian dulu." |

## Peraturan persona
- Tiada claim "aku dah guna 3 bulan" kecuali Boss sahkan penggunaan sebenar → guna bahasa "ramai beli sebab…", "aku tunjuk cara dia berfungsi".
- Hashtag identiti: **#RakLaris** (berasingan dari #BabDuit dan #GengSiBenih).
- Negative prompt tetap: no cartoon, no plastic skin, no text overlay, no watermark, no face drift.

## Gambar rujukan (dijana Canva AI, 8 Dis 2026 — kelulusan Azizul)
| Persona | Canva media ID | Pautan |
|---|---|---|
| Kak Ain | `MAHdGtF931M` | https://www.canva.com/M/MAHdGtF931M |
| Abang Zack | `MAHdGit0N1s` | https://www.canva.com/M/MAHdGit0N1s |
Guna ID ini sebagai `imageReferences` (Canva) atau lampiran face reference (Flow) dalam setiap storyboard.

## Persona v2 (8 Dis 2026, arahan Azizul — untuk engagement lebih tinggi)
Berkuat kuasa mulai batch seterusnya. Batch 8 Dis kekal dengan persona v1 kecuali Boss minta jana semula.

| Persona | Gaya | Canva media ID |
|---|---|---|
| **Abang Zack v2** | Lelaki Melayu handsome, badan sado/masculine, t-shirt fitted, rambut kemas | `MAHdHNhxaO8` |
| **Kak Ain v2 (A)** | Cantik, fit/berisi menarik, bertudung, baju fitted tapi sopan | `MAHdHEUv76M` |
| **Persona F-B** | Cantik, badan mantap, tanpa tudung, baju fitted/stylish tidak mendedahkan | `MAHdHOzTWwM` |

- **A/B test persona perempuan:** produk kecantikan/fesyen/rumah dipecah antara A dan B. Pantau views 3 s, % tonton, klik beg kuning dalam `tracker/prestasi.csv` (kolum `nota` = `persona:A`/`persona:B`). Selepas ±20 post, kekalkan yang menang.
- Garis merah: tiada pakaian mendedahkan / pose sugestif. TikTok sekat FYP untuk kandungan "sexually suggestive", jadi menarik ≠ seksi melampau.
- VO: suara persona dijana dalam Flow (prompt §5 `voice`) atau VO berasingan disunting atas klip 20 s (skrip §3).

**Kemas kini 8 Dis (Azizul):** kedua-dua persona v2 LULUS. Gaya Kak Ain v2: pakaian **fitted, menampakkan bentuk badan tetapi menutup aurat** (lengan & kaki bertutup, bertudung), bukan labuh longgar. Produk dalam video tetap ikut potongan sebenar dalam gambar listing.

## Formula "pengalaman pemakaian" (pakaian, inner, muslimah — arahan Azizul 8 Dis)
Tunjuk produk **dipakai & dipadankan di badan**: terletak elok, nampak hebat, selesa, naikkan keyakinan.
1. **POV satu hari / satu aktiviti**: pakai → bergerak (squat, jogging, angkat tangan, berenang) → produk kekal kemas.
2. **Cermin check**: persona pusing depan cermin tunjuk potongan di badan, senyum yakin.
3. **Padanan outfit**: produk + item lain (jogger, tudung sukan, kasut) yang nampak bergaya.
4. **Bahasa VO**: "terletak elok", "gerak bebas", "rasa yakin". Ia menerangkan apa yang ditunjuk, bukan testimoni rekaan. Persona AI tidak claim tempoh pemakaian. Pengalaman pembeli hanya dipetik dari ulasan sebenar listing ("kata pembeli: …").
5. **Seluar dalam**: tunjuk kesan memakai (squat bebas, waistband kemas di atas jogger, patung badan untuk potongan). Tiada model berseluar dalam sahaja dan tiada fokus kawasan sulit (polisi TikTok + FYP).
6. Rupa produk dalam video = gambar listing (Flow guna gambar listing sebagai rujukan). Imej mood Canva hanya rujukan gaya.

### Kemas kini gaya Zack (8 Dis, arahan Boss)
- Pakaian default produk gym/apparel: **seluar pendek training (atas lutut) + tee fitted warna trending** (sage green, burnt orange, cobalt blue, washed charcoal) + kasut sneakers bersih.
- Produk bukan sukan (rumah, gajet): kekal t-shirt fitted biasa.
- Tetap dalam garis merah: tiada pose sugestif, tiada separuh bogel kecuali konteks renang/pantai.
- Rujukan visual gaya gym: Canva `MAHdHjdhVOo` (tee sage green + seluar training hitam). Media ini dipakai sebagai presenter untuk video bercakap.

### Kemas kini gaya persona (8 Dis, arahan Boss — ganti peraturan lama yang bercanggah)
**Muslimah (Kak Ain A):** WAJIB bertudung + tutup aurat (lengan, kaki, leher, dada bertutup). Pakaian fitted yang menampakkan susuk badan = pilihan, bukan wajib.
- Gambar listing yang tunjuk model **tak bertudung / tak tutup aurat** → produk itu TIDAK dipakai untuk segmen muslimah (contoh: RL-0909 baju renang ditukar, 8 Dis).
- Tiada babak baju basah melekat / jarang.

**Pakaian sukan, gym & seluar dalam lelaki (Zack):** persona MEMAKAI produk dan tonjol gaya macho: badan sado, otot lengan/dada/bahu jelas, tee/singlet fitted, compression, seluar training pendek; babak renang/pantai boleh tanpa baju.
- Seluar dalam lelaki: Zack boleh pakai boxer dalam pose model biasa (berdiri tegak, bingkai pinggang–peha, fokus waistband & potongan), atau boxer + jogger/tee. Gaya atlet yakin, bukan erotik.
- Garis merah (TikTok/FYP + akaun sama dengan GSB): tiada pose/gerak menggoda, tiada close-up kawasan sulit, tiada bulge-focus, tiada kapsyen/VO berbaur seksual ("menghairahkan", "panas"). Tujuan: "macho, fit, yakin" — bukan "menggoda".
- Produk dalam video tetap sama dengan gambar listing.

## Persona v3 — "Karisma & daya tarikan" (8 Dis malam, arahan Boss — ganti bahagian bercanggah di atas)
Matlamat: persona nampak **menarik, seksi dari segi keyakinan, berkarisma, bergaya**. Penonton berhenti scroll kerana aura dan keyakinan persona, bukan kerana unsur seks.

**BOLEH (galakkan):**
- Pandangan mata yakin terus ke kamera, senyum separuh/smirk, kening angkat, kenyit mata ringan.
- Walk-in slow-mo ke kamera, tolehan rambut (Zack) / betulkan tudung dengan gaya (Ain), cahaya sinematik (golden hour, rim light gym).
- Zack: otot jelas, kulit berpeluh lepas workout, singlet/compression/tee fitted, tanpa baju di kolam/pantai, flex lengan, pose atlet.
- Ain: pakaian fitted yang menampakkan susuk tetapi **WAJIB tutup aurat** (bertudung, lengan, kaki, leher dan dada bertutup, tidak jarang, tidak basah melekat). Mekap glam, pose model fesyen, yakin dan anggun.
- VO dan caption: "nampak power", "confident gila", "terletak cun", "aura lain macam", "bergaya habis".

**TIDAK BOLEH (garis merah — FYP TikTok + akaun dikongsi dengan GSB):**
- Kamera berlama pada dada, punggung atau kawasan sulit. Bulge-focus.
- Gigit bibir, sentuh badan sendiri secara sensual, gerak/tarian erotik, pose atas katil.
- Kata-kata atau caption berunsur seks atau dewasa.
- Ain tanpa tudung atau aurat terdedah.
