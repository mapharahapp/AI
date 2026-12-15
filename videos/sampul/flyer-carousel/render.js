// Render every .slide of the storyboard at full size (1080x1920) to PNG with Chromium.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, outDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.route('**/*', r => r.request().url().startsWith('file:') || r.request().url().startsWith('data:') ? r.continue() : r.abort());
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  const n = await page.locator('.slide:not(.preview)').count();
  for (let i = 0; i < n; i++) {
    const name = await page.evaluate((i) => {
      const s = [...document.querySelectorAll('.slide:not(.preview)')][i];
      document.getElementById('solo')?.remove();
      const holder = document.createElement('div');
      holder.id = 'solo';
      holder.style.cssText = 'position:fixed;left:0;top:0;width:1080px;height:1920px;z-index:99999;';
      const copy = s.cloneNode(true); copy.style.transform = 'none';
      holder.appendChild(copy); document.body.appendChild(holder);
      return `${String(i + 1).padStart(2, '0')}-${s.dataset.name}.png`;
    }, i);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(outDir, name), clip: { x: 0, y: 0, width: 1080, height: 1920 } });
    console.log(name);
  }
  const fonts = await page.evaluate(() => [...document.fonts].map(f => `${f.family}:${f.status}`).join(' '));
  console.log(fonts);
  await browser.close();
})();
