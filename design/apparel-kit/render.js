// Render kit designs to transparent PNGs, cropped later.
// Usage: node design/apparel-kit/render.js <html file in this folder> <outdir> [id ...]
// Full-size outputs are print files: write them to the scratchpad, never commit them.
const {chromium} = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [file, outdir, ...ids] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 3200, height: 3600}});
  await p.goto('file://' + path.join(__dirname, file), {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  const all = ids.length ? ids : await p.$$eval('.wrap[id]', els => els.map(e => e.id));
  for (const id of all) {
    const el = await p.$('#' + id + ' svg');
    await el.screenshot({path: path.join(outdir, id + '.png'), omitBackground: true});
    // Cut-off check: ink on the canvas edge means a word or drawing is clipped inside the art file.
    const png = fs.readFileSync(path.join(outdir, id + '.png')).toString('base64');
    const sides = await p.evaluate(async src => {
      const i = new Image(); i.src = 'data:image/png;base64,' + src; await i.decode();
      const c = document.createElement('canvas'); c.width = i.width; c.height = i.height;
      const x = c.getContext('2d'); x.drawImage(i, 0, 0);
      const ink = (...r) => x.getImageData(...r).data.some((v, k) => k % 4 === 3 && v > 40);
      const w = i.width, h = i.height;
      return Object.entries({left: [0, 0, 1, h], right: [w - 1, 0, 1, h], top: [0, 0, w, 1], bottom: [0, h - 1, w, 1]})
        .filter(([, r]) => ink(...r)).map(([n]) => n);
    }, png);
    if (sides.length) { console.log('CLIPPED', id, 'ink touches the canvas edge:', sides.join(', ')); process.exitCode = 1; }
    else console.log('rendered', id);
  }
  await b.close();
})();
