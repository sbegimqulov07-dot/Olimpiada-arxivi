// Telefon ko'rinishini suratga olish: node korin.cjs <kod> <masala> [ochiq] [en] → /tmp/k_<kod>_<n>_<i>.png (bo'laklab)
const { chromium } = require('playwright');
(async () => {
  const [kod, n, ochiq = '0', en = '390'] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +en, height: 844 }, deviceScaleFactor: 1.5 });
  await p.goto(`http://localhost:4199/icho/#o/${kod}/${n}`); await p.waitForSelector('.punkt'); await p.waitForTimeout(500);
  if (ochiq === '1') { for (const k of await p.$$eval('[data-punkt]', (e) => e.map((x) => x.dataset.punkt))) { const s = `[data-punkt="${k}"] `; const x = await p.$(s + '[data-amal="bilmayman"]'); if (x) { await x.click(); await p.waitForTimeout(30); const y = await p.$(s + '[data-amal="yechim"]'); if (y) await y.click(); } } }
  await p.evaluate(async () => { document.querySelectorAll('img').forEach((i) => (i.loading = 'eager')); await Promise.all([...document.images].map((i) => i.decode().catch(() => 0))); });
  await p.addStyleTag({ content: '.panel{position:static!important}' });
  const h = await p.evaluate(() => document.documentElement.scrollHeight); console.log('balandlik', h);
  await p.screenshot({ path: `/tmp/k_${kod}_${n}.png`, fullPage: true }); await b.close();
})();
