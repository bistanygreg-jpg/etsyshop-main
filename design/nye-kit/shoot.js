// Render the listing photos (2000x1600 JPG) from listing-photos.html.
// Usage: node design/nye-kit/shoot.js <outdir>
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 2000, height: 3300}});
  await p.goto('file://' + path.join(__dirname, 'listing-photos.html'), {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['hero', 'inside']) {
    const el = await p.$('#' + id);
    await el.screenshot({path: path.join(out, 'nye-' + id + '.jpg'), type: 'jpeg', quality: 92});
    console.log('shot', id);
  }
  await b.close();
})();
