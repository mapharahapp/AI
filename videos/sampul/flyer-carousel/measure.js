const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 1000 } });
  await p.route('**/*', r => r.request().url().startsWith('file:') || r.request().url().startsWith('data:') ? r.continue() : r.abort());
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  const out = await p.evaluate(() => [...document.querySelectorAll('.slide .t')].map(e => {
    const r = document.createRange(); r.selectNodeContents(e); const w = r.getBoundingClientRect().width / 0.3;
    return `${e.closest('.slide').dataset.name.slice(0,4)} fs${getComputedStyle(e).fontSize} w${Math.round(w)} "${e.textContent}"`; }));
  console.log(out.join('\n')); await b.close();
})();
