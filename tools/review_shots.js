// Page text and sliced screenshots for the review panel. Usage: node tools/review_shots.js <path under /IDRS/> <out dir>
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [path, out] = process.argv.slice(2);
  const base = 'http://localhost:8765/IDRS/';
  const b = await chromium.launch();
  for (const [w, slice] of [[1440, 1500], [390, 1800]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const pg = await ctx.newPage();
    const errs = [];
    pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto(base + path, { waitUntil: 'networkidle' });
    await pg.waitForTimeout(400);
    const info = await pg.evaluate(() => ({
      h: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
      lead: Math.round((document.querySelector('figure.chart > svg') || document.body).getBoundingClientRect().bottom + window.scrollY) }));
    // fold-out blocks: screenshots show them as a reader first sees them (closed); the text and one extra shot show them open
    if (w === 1440) {
      const t = await pg.evaluate(() => { document.querySelectorAll('details').forEach(d => d.open = true); return document.querySelector('main').innerText + '\n\n[CHART DESCRIPTIONS FOR SCREEN READERS]\n' +
        [...document.querySelectorAll('figure.chart desc')].map(d => d.textContent).join('\n'); });
      fs.writeFileSync(out + '/page.txt', t);
      await pg.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = false));
    }
    let i = 1;
    // measure again just before slicing: the page can be shorter than first measured, and a clip past its end fails
    const H = Math.min(info.h, await pg.evaluate(() => document.documentElement.scrollHeight));
    for (let y = 0; y < H - 1; y += slice, i++) {
      await pg.screenshot({ path: `${out}/page_${w}_${String(i).padStart(2, '0')}.png`, fullPage: true, clip: { x: 0, y, width: w, height: Math.min(slice, H - y) } });
    }
    const dets = await pg.$$('details');
    for (let k = 0; k < dets.length; k++) {
      await dets[k].evaluate(d => d.open = true);
      await dets[k].screenshot({ path: `${out}/page_${w}_foldout_${k + 1}.png` });
      await dets[k].evaluate(d => d.open = false);
    }
    console.log(w, JSON.stringify(info), 'slices:', i - 1, 'errors:', errs.length);
    await ctx.close();
  }
  // the home page top and its company cards, for context
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const pg = await ctx.newPage();
  await pg.goto(base, { waitUntil: 'networkidle' });
  await pg.waitForTimeout(300);
  await pg.screenshot({ path: out + '/home_1440.png', fullPage: true });
  await b.close();
})();
