#!/usr/bin/env python3
"""Jana content pack Rak Laris dari harian/<tarikh>/produk.json.

Guna:  python3 affiliate/rak-laris/alat/jana_pack.py 2026-12-08
Hasil: harian/<tarikh>/<id>-<slug>.md (satu pack setiap produk), harian/<tarikh>/REVIEW.md,
       dan baris baharu dalam tracker/prestasi.csv (jika belum wujud).
Prosedur ikut ITH Affiliate Template Pro: Character Studio -> Template/StoryBoard SB01 -> prompt imej + video (Flow).
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PERSONA = {
    "Kak Ain": {
        "ref": "persona/persona.md#1-kak-ain",
        "desc": "Malay woman 29-35, casual dusty-pink shawl hijab, oval face, light-medium natural skin texture, friendly smile, no-makeup makeup",
        "buka": "Weh, dengar dulu.",
        "tutup": "Aku letak kat beg kuning, tengok sendiri.",
    },
    "Abang Zack": {
        "ref": "persona/persona.md#2-abang-zack",
        "desc": "Malay man 23-28, black textured crop hair, light stubble, oval face, medium matte skin, warm trustworthy smile",
        "buka": "Jangan scroll dulu.",
        "tutup": "Beg kuning bawah ni, check varian dulu.",
    },
    "Abang Zack v2": {
        "ref": "persona/persona.md#persona-v2 (Canva MAHdHNhxaO8)",
        "desc": "handsome Malay man 25-32, athletic muscular build, broad shoulders, short neat black hair, light stubble, confident warm smile, wearing a fitted gym tee in a trending colour (sage green, burnt orange, cobalt blue or washed charcoal) and athletic training shorts just above the knee, clean modern sneakers",
        "buka": "Jangan scroll dulu.",
        "tutup": "Beg kuning bawah ni, check saiz dulu.",
    },
    "Kak Ain v2 (A)": {
        "ref": "persona/persona.md#persona-v2 (Canva MAHdHEUv76M)",
        "desc": "beautiful Malay woman 25-32 wearing a hijab, fit toned curvy figure, fitted athleisure outfit that follows her body shape while covering arms and legs, natural makeup, confident friendly smile",
        "buka": "Weh, dengar dulu.",
        "tutup": "Aku letak kat beg kuning, tengok sendiri.",
    },
}
SALURAN =[("tt", "TikTok"), ("ig", "Instagram Reels"), ("fb", "Facebook Reels"),
           ("yt", "YouTube Shorts"), ("th", "Threads"), ("sv", "Shopee Video")]
NEG = ("No face drift between panels / No product drift (design, colour, logo unchanged) / No cartoon / "
       "No plastic skin / No extra fingers / No deformation / No watermark / No subtitle / "
       "No text overlay or labels in panels or video / No drastic background change / "
       "No sexualized or suggestive poses / No person shown wearing only underwear")


def pendek(nama):
    return nama.split("(")[0].strip()


def subid(p, k):
    return f"{p['id'].lower().replace('-', '')}_{k}"


def prompt_imej(p, per):
    panel = {f"panel_{i+1}": v for i, v in enumerate(p["visual"])}
    return json.dumps({
        "task": "4-panel storyboard, single image, 2x2 grid, thin borders",
        "aspect_ratio": "9:16",
        "character": {"description": per["desc"], "face_reference": "ATTACH persona reference image (100% same face)"},
        "product": {"name": pendek(p["nama"]), "product_reference": "ATTACH real listing photo (design/colour/logo must match exactly)"},
        "setting": "real Malaysian everyday location, natural window light, phone-camera realism",
        "panels": {
            "panel_1_hook": {"shot": "close-up 50mm, eye contact", "action": panel["panel_1"], "mood": "relatable, curious"},
            "panel_2_problem": {"shot": "medium 35mm, slightly underexposed", "action": panel["panel_2"], "mood": "real struggle, empathy"},
            "panel_3_solution": {"shot": "product hero 50mm, bright key light", "action": panel["panel_3"], "mood": "relief, confident"},
            "panel_4_cta": {"shot": "half body 35mm, warm golden light", "action": panel["panel_4"], "mood": "warm, trust, light urgency"},
        },
        "style_lock": "hyper realistic, consistent lighting and colour tone across panels",
        "negative_prompt": NEG,
    }, ensure_ascii=False, indent=2)


def prompt_video(p, per, vo):
    return json.dumps({
        "task": "recreate attached 2x2 storyboard as one 8-second vertical video (Google Flow), 4 angles, ~2s per panel",
        "aspect_ratio": "9:16",
        "source": "ATTACHED storyboard image is the primary reference",
        "storyboard_lock": {"follow_attached_storyboard_exactly": True, "do_not_change_panel_order": True,
                            "recreate_each_panel_as_video": True, "no_extra_scene": True, "no_missing_scene": True},
        "voice": {"type": "character talking", "language": "Bahasa Melayu Malaysia, casual", "speaker": per["desc"]},
        "scenes": [
            {"panel": 1, "camera": "slow push-in", "dialogue": vo[0]},
            {"panel": 2, "camera": "handheld slight shake", "dialogue": vo[1]},
            {"panel": 3, "camera": "orbit around product, rack focus to product", "dialogue": vo[2]},
            {"panel": 4, "camera": "static, subject points down to bottom of frame", "dialogue": vo[3]},
        ],
        "transitions": "quick match cuts between panels",
        "rules": "NO text overlay, labels, watermark or subtitles in the video (captions are added in editing)",
        "negative_prompt": NEG,
    }, ensure_ascii=False, indent=2)


def caption(p, hook, k):
    tag = " ".join(["#RakLaris"] + p["hashtag"])
    q = p["hooks"][0][1]
    if k == "tt":
        return f"{q} 🛒 Beg kuning bawah! {tag} #tiktokshopmalaysia"
    if k == "ig":
        return f"{hook} {q}\n👉 Link di bio (Rak Laris). Save untuk nanti!\n{tag} #affiliate"
    if k == "fb":
        return f"{hook} {q}\nLink produk dalam komen pertama 👇 (link affiliate)\n{tag}"
    if k == "yt":
        return f"{pendek(p['nama'])} | {hook.title()} #Shorts {tag}"
    if k == "th":
        return (f"{q} {p['manfaat']} Aku kumpul dalam Rak Laris: [LINK AFFILIATE {subid(p, 'th')}] "
                f"(link affiliate, AI visual) {p['hashtag'][0]}")
    return f"{pendek(p['nama'])}. {p['manfaat']} Semak varian sebelum checkout. (Video AI)"


def pack(p, tarikh):
    per = PERSONA[p["persona"]]
    name = pendek(p["nama"])
    out = [f"# {p['id']} · {name}", "",
           f"**Status:** ⏳ MENUNGGU REVIEW AZIZUL · Batch {tarikh} · Persona: {p['persona']} · Template ITH: {p['template']}", "",
           "## 1. Data produk (petunjuk pasaran)",
           "| Medan | Nilai |", "|---|---|",
           f"| Nama listing | {p['nama']} |", f"| Kategori | {p['kategori']} |",
           f"| Harga paparan | {p['harga']} (jangan sebut tepat dalam video) |",
           f"| Order 7 hari (TikTok MY) | {p['order7']} |", f"| Jumlah terjual | {p['terjual']} |",
           f"| GMV | {p['gmv']} |", f"| Carian listing | `{p['carian_listing']}` |",
           "| Komisen | ❓ semak dalam TikTok Affiliate Marketplace / Shopee AMS (Boss/Link Hunter) |",
           f"| Audiens | {p['audiens']} |", "",
           "## 2. Hook (3 variasi A/B — beza angle, bukan beza perkataan)",
           "| Var | Teks skrin (frame pertama) | VO 0–2 s |", "|---|---|---|"]
    for i, (txt, vo) in enumerate(p["hooks"]):
        out.append(f"| {'ABC'[i]} | **{txt}** | \"{vo}\" |")
    hookA = p["hooks"][0]
    vo = [hookA[1], p["masalah"], f"Sampai aku jumpa {name.lower()}. {p['manfaat']}", per["tutup"]]
    out += ["", "## 3. Skrip penuh 20 s (Hook A; tukar baris 0–2 s untuk B/C)",
            "| Saat | Babak | VO (BM santai) | Teks skrin | Visual |", "|---|---|---|---|---|",
            f"| 0–2 | HOOK | \"{vo[0]}\" | **{hookA[0]}** | {p['visual'][0]} |",
            f"| 2–7 | MASALAH | \"{per['buka']} {vo[1]}\" | Masalah sebenar | {p['visual'][1]} |",
            f"| 7–15 | PENYELESAIAN | \"{vo[2]}\" | {name} | {p['visual'][2]} — demo: {p['demo']} |",
            f"| 15–20 | CTA | \"{vo[3]}\" | 🛒 TEKAN BEG KUNING | {p['visual'][3]} |",
            "", "Jalur tetap dari saat 3: `🛒 Beg kuning · semak varian dulu`. Label sudut: `Video AI · link affiliate`.",
            "", "## 4. Prompt imej — StoryBoard 2×2 (tampal di Gemini/Flow, lampir muka persona + gambar listing)",
            "```json", prompt_imej(p, per), "```",
            "", "## 5. Prompt video 8 s — Google Flow (rujuk imej storyboard di atas)",
            "```json", prompt_video(p, per, [vo[0], vo[1].split(' — ')[0], f"Sampai aku jumpa {name.lower()}.", per["tutup"]]), "```",
            "Nota: Flow = 8 s (4 panel). Untuk versi 20 s: sambung 2 klip Flow + narasi penuh (skrip §3) dalam editor / enjin `alat/cgi_ep.py`.",
            "", "## 6. Kapsyen ikut platform (link affiliate guna SubID)",
            "| Platform | SubID | Kapsyen |", "|---|---|---|"]
    for k, nm in SALURAN:
        out.append(f"| {nm} | `{subid(p, k)}` | {caption(p, hookA[0], k).replace(chr(10), ' ⏎ ')} |")
    out += ["", "## 7. Pematuhan (Compliance) — semak sebelum LULUS",
            "- [ ] Produk dalam video sama dengan gambar listing (Flow guna gambar rujukan listing)",
            "- [ ] Label AI-generated + affiliate/paid partnership di setiap platform",
            "- [ ] Tiada harga tepat, tiada '100%/paling murah/pasti', tiada claim perubatan, tiada testimoni rekaan",
            "- [ ] Demo yang dijana AI dilabel 'Ilustrasi' jika menunjukkan hasil",
            "- [ ] Muzik dari library platform sahaja",
            f"- [ ] **Khusus produk:** {p['pengesahan']}",
            "", "## 8. Keputusan Boss",
            "`LULUS` / `PINDA: <nota>` / `TOLAK` — tulis dalam REVIEW.md (atau komen pada papan review).", ""]
    return "\n".join(out)


def main(tarikh):
    d = ROOT / "harian" / tarikh
    data = json.loads((d / "produk.json").read_text())
    rows = []
    for p in data["produk"]:
        f = d / f"{p['id']}-{p['slug']}.md"
        f.write_text(pack(p, tarikh))
        rows.append(p)
    rev = [f"# Review batch {tarikh} — Rak Laris", "",
           f"Sumber data: {data['sumber_data']}", "",
           "| # | ID | Produk | Harga | Order 7h | Persona | Hook A | Keputusan Boss |", "|---|---|---|---|---|---|---|---|"]
    for i, p in enumerate(rows, 1):
        rev.append(f"| {i} | [{p['id']}]({p['id']}-{p['slug']}.md) | {pendek(p['nama'])} | {p['harga']} | {p['order7']} | {p['persona']} | {p['hooks'][0][0]} | ⏳ |")
    rev += ["", "Simpanan (ganti jika ada yang ditolak): " + "; ".join(data.get("simpanan", [])), ""]
    (d / "REVIEW.md").write_text("\n".join(rev))
    tr = ROOT / "tracker" / "prestasi.csv"
    tr.parent.mkdir(exist_ok=True)
    head = ["tarikh_batch", "id", "produk", "platform", "subid", "status", "tarikh_post", "url_post",
            "views", "likes", "komen", "save", "share", "klik_link", "order", "komisen_rm", "nota"]
    have = set()
    if tr.exists():
        with tr.open() as fh:
            have = {(r["id"], r["platform"]) for r in csv.DictReader(fh)}
    new = not tr.exists()
    with tr.open("a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(head)
        for p in rows:
            for k, nm in SALURAN:
                if (p["id"], nm) not in have:
                    w.writerow([tarikh, p["id"], pendek(p["nama"]), nm, subid(p, k), "MENUNGGU REVIEW"] + [""] * 11)
    print(f"{len(rows)} pack ditulis ke {d}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-12-08")
