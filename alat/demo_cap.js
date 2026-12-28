// Tangkapan kalkulator untuk video demo GSB. Guna: node alat/demo_cap.js specs.json (lihat contoh alat/img/demo/specs-2026-12-28.json)
// Rangkaian luar disekat (trafik Apps Script tidak tercemar). Output alat/img/demo/<name>-N.jpg + nilai kalkulator (JSON) untuk semak narasi.
const { chromium } = require('playwright');
const fs = require('fs');
const R = '/home/claude/gengsibenih';
const specs = JSON.parse(fs.readFileSync(process.argv[2]));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await p.route('**/*', r => r.request().url().startsWith('file:') ? r.continue() : r.abort());
  const out = {};
  for (const s of specs) {
    out[s.name] = [];
    for (let i = 0; i < s.shots.length; i++) {
      const sh = s.shots[i];
      await p.goto('file://' + R + '/index.html?v=' + s.v);
      const tun = fs.readFileSync(R + '/alat/img/' + sh.tunas).toString('base64');
      const res = await p.evaluate(({ sh, tun }) => {
        for (const [id, val] of Object.entries(sh.set)) { const e = document.getElementById(id); e.value = val; e.dispatchEvent(new Event('input')); e.dispatchEvent(new Event('change')); }
        const t = document.getElementById(sh.circle); const el = t.closest('li') || t;
        const r = el.getBoundingClientRect();
        const c = document.createElement('div');
        Object.assign(c.style, { position: 'absolute', left: (r.left - 6 + scrollX) + 'px', top: (r.top - 6 + scrollY) + 'px', width: (r.width + 12) + 'px', height: (r.height + 12) + 'px', border: '3px solid #D21F1F', borderRadius: '50%', zIndex: 9 });
        document.body.appendChild(c);
        const im = document.createElement('img'); im.src = 'data:image/png;base64,' + tun;
        Object.assign(im.style, { position: 'absolute', right: '4px', top: '14px', width: '150px', zIndex: 10 });
        document.body.appendChild(im);
        const ids = ['k-bulan','k-tahun','k-5','l-kos','l-nilai','l-kpct','l-bep','e-beza','e-pct','e-bep'];
        const o = {}; ids.forEach(i => o[i] = document.getElementById(i).textContent.trim()); return o;
      }, { sh, tun });
      await p.waitForTimeout(250);
      const f = `${R}/alat/img/demo/${s.name}-${i + 1}.jpg`;
      await p.screenshot({ path: f, type: 'jpeg', quality: 88 });
      out[s.name].push(res);
    }
  }
  console.log(JSON.stringify(out, null, 0));
  await b.close();
})();
