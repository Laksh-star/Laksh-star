const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve('plates.html')); await p.evaluate(() => window.__ready);
  fs.mkdirSync('out', { recursive: true });
  for (let n = 1; n <= 12; n++) {
    const b64 = await p.evaluate(k => { plate(k); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, n);
    fs.writeFileSync(`out/plate-${String(n).padStart(2, '0')}.png`, Buffer.from(b64, 'base64'));
  }
  console.log(errs.join('\n') || 'no errors'); await b.close();
})();
