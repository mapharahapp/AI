/* node render-sampul.js FILE.html FOLDER_KELUARAN
   Menyimpan tiap .slide jadi PNG 1080x1920 dan mencetak posisi judulnya (kiri, kanan, atas, bawah). */
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [file, outDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 2100 } });
  await page.goto('file://' + path.resolve(file));
  await page.addStyleTag({ content: 'body{padding:0!important}.cap{display:none}:root{--scale:1!important}.board{display:block!important}' });
  await page.evaluate(() => document.fonts.ready);
  for (const slide of await page.$$('.slide')) {
    const name = await slide.getAttribute('data-name');
    await slide.screenshot({ path: path.join(outDir, name + '.png') });
    console.log(name, await slide.evaluate(el => {
      const q = el.getBoundingClientRect();
      return [...el.querySelectorAll('.h span,.st')].map(x => {
        const r = x.getBoundingClientRect();
        return x.textContent + ' ' + [r.left - q.left, r.right - q.left, r.top - q.top, r.bottom - q.top].map(Math.round);
      }).join(' | ');
    }));
  }
  await browser.close();
})();
