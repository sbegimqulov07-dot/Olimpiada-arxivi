// node sahifa.cjs '#/' /tmp/x.png [en] [qorongi]
const { chromium } = require('playwright');
(async () => { const [h, out, en = '390', q = '0'] = process.argv.slice(2); const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: +en, height: 844 }, deviceScaleFactor: 1.5, colorScheme: q === '1' ? 'dark' : 'light' }); const p = await c.newPage();
  const x = []; p.on('pageerror', (e) => x.push(String(e))); await p.goto('http://localhost:4199/icho/' + h); await p.waitForSelector('main'); await p.waitForTimeout(700); await p.screenshot({ path: out, fullPage: true }); console.log(out, x); await b.close(); })();
