# Rak Laris — affiliate produk laju & panas (#RakLaris)

Aliran baharu dalam team Affiliate (7 Dis 2026, Claude). Fokus: **produk high-demand, cepat laku, harga impulse**, content auto ikut prosedur tool **ITH AI Academy – Affiliate Template Pro**, minimum **10 produk sehari**, semua **direview Azizul sebelum publish**.
Berasingan dari Bab Duit (#BabDuit) dan GSB (#GengSiBenih). Tidak bertindih SKU HQ (P001–P076) atau radar Zizi/Beli Pandai.

## Struktur folder
| Laluan | Isi |
|---|---|
| `00-riset/ilmu-affiliate.md` | Ilmu affiliate setiap platform, kriteria produk, formula hook, prosedur ITH, pematuhan |
| `persona/persona.md` | Kak Ain & Abang Zack (Character Studio CH01/CH02) |
| `harian/<tarikh>/produk.json` | Data 10 produk + hook + visual (sumber kebenaran batch) |
| `harian/<tarikh>/RL-xxxx-*.md` | Content pack: data, 3 hook, skrip 20 s, prompt imej 2×2, prompt video Flow, kapsyen 6 platform, pematuhan |
| `harian/<tarikh>/REVIEW.md` | Senarai semak Boss (LULUS / PINDA / TOLAK) |
| `harian/<tarikh>/LINK-UNTUK-BOSS.md` | Link produk Shopee/Lazada + Sub ID untuk Boss tukar kepada link affiliate |
| `tracker/prestasi.csv` | Prestasi setiap post (SubID, views, klik, order, komisen) |
| `alat/jana_pack.py` | Jana semula pack dari `produk.json` |

## Aliran harian
1. **Scout** — ranking TikTok MY 7-day orders (FindNiche) ikut kategori → tapis ikut kriteria `00-riset` → 10 produk + 5 simpanan dalam `produk.json`.
2. **Jana** — `python3 affiliate/rak-laris/alat/jana_pack.py <tarikh>`.
3. **Review Boss** — REVIEW.md / draft PR. Tiada post sebelum LULUS.
4. **Produksi media** (selepas lulus) — gambar listing sebenar + persona → Gemini/Flow (prompt dalam pack) → sunting 20 s.
5. **Publish** — TikTok (tag beg kuning manual), IG/FB Reels, YT Shorts, Threads, Shopee Video; link guna SubID pack.
6. **Pantau** — isi `tracker/prestasi.csv` (views, klik, order, komisen). Hook menang → ulang produk dengan angle baharu; kalah 2 kali → tukar.

## Garis merah
Tiada belanja (Canva AI/kredit/iklan) tanpa Boss. Agent tidak log masuk akaun affiliate. CAPTCHA = berhenti. Label AI + affiliate. Tiada claim perubatan/mutlak/testimoni rekaan.
