// Build the New Year's Eve Kit: fillable PDFs (US Letter + A4) and page previews.
// Usage: NODE_PATH=<dir with pdf-lib> node design/nye-kit/render.js <outdir>
// Sellable PDFs go to <outdir> (scratchpad), never into the public repo.
const {chromium} = require('playwright');
const {PDFDocument, rgb} = require('pdf-lib');
const fs = require('fs');
const path = require('path');
(async () => {
  const out = process.argv[2];
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const sizes = {letter: {w: '8.5in', h: '11in'}, a4: {w: '210mm', h: '297mm'}};
  for (const [name, s] of Object.entries(sizes)) {
    const p = await b.newPage({viewport: {width: 1000, height: 1400}, deviceScaleFactor: 2});
    await p.goto('file://' + path.join(__dirname, 'kit.html'), {waitUntil: 'networkidle'});
    await p.addStyleTag({content: `:root{--pw:${s.w};--ph:${s.h}}`});
    await p.evaluate(() => document.fonts.ready);
    const fields = await p.$$eval('.page', pages => pages.map(pg => {
      const r0 = pg.getBoundingClientRect();
      return [...pg.querySelectorAll('[data-field]')].map(f => {
        const r = f.getBoundingClientRect();
        return {name: f.dataset.field, multi: !!f.dataset.multi,
          x: r.left - r0.left, y: r.top - r0.top, w: r.width, h: r.height};
      });
    }));
    const pdfBytes = await p.pdf({width: s.w, height: s.h, printBackground: true, margin: {top: 0, right: 0, bottom: 0, left: 0}});
    if (name === 'letter') {
      const pages = await p.$$('.page');
      for (let i = 0; i < pages.length; i++) await pages[i].screenshot({path: path.join(out, 'page-' + (i + 1) + '.png')});
    }
    await p.close();
    const doc = await PDFDocument.load(pdfBytes);
    const form = doc.getForm();
    const pdfPages = doc.getPages();
    if (pdfPages.length !== fields.length) throw new Error(name + ': ' + pdfPages.length + ' pdf pages vs ' + fields.length + ' html pages');
    fields.forEach((list, i) => {
      const pg = pdfPages[i];
      const H = pg.getHeight();
      for (const f of list) {
        const tf = form.createTextField(f.name);
        const k = 0.75;
        const w = f.w * k;
        const h = f.h * k;
        tf.addToPage(pg, {x: f.x * k, y: H - (f.y + f.h) * k, width: w, height: h, borderWidth: 0, textColor: rgb(0.2, 0.15, 0.13)});
        if (f.multi) tf.enableMultiline();
        tf.setFontSize(f.multi ? 13 : (h >= 20 ? 12 : 10));
      }
    });
    doc.setTitle("The New Year's Eve Kit (Milestone & Meaning)");
    fs.writeFileSync(path.join(out, 'nye-kit-' + name + '.pdf'), await doc.save());
    console.log(name, 'pages', pdfPages.length, 'fields', fields.flat().length);
  }
  await b.close();
})();
