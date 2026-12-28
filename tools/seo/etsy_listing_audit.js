// Etsy listing audit: paste into Claude in Chrome's javascript_tool while on any
// https://www.etsy.com/your/shops/me/... page (signed in). Read-only: it only fetches
// each listing editor page and reads tags + attributes from the page data.
// Returns a short JSON summary plus window.__seo (full rows) for follow-up queries.
// Output must stay small: the Chrome tool truncates at ~1,000 chars and blocks
// "key=value" strings, so query window.__seo in slices.

// 1) Collect active listing IDs. The listings page is rendered in the browser, so
// fetch() of it has no IDs. Instead: open https://www.etsy.com/your/shops/me/tools/listings
// (Active filter), wait ~3 s, run COLLECT below; then open ...listings?page=2 and run it
// again, until the count stops growing. IDs accumulate in sessionStorage across pages.
//   COLLECT:
//   const s=new Set(JSON.parse(sessionStorage.seoIds||'[]'));
//   document.querySelectorAll('a[href*="/listing-editor/edit/"]').forEach(a=>s.add(a.href.match(/edit\/(\d+)/)[1]));
//   sessionStorage.seoIds=JSON.stringify([...s]); s.size
async function activeIds() {
  return JSON.parse(sessionStorage.seoIds || '[]');
}

// 2) Read one listing's title, tags and attribute values.
async function audit(id) {
  const h = await (await fetch('/your/shops/me/listing-editor/edit/' + id)).text();
  const tm = h.match(/"tags":\[([^\]]*)\]/);
  const tags = tm ? JSON.parse('[' + tm[1] + ']') : [];
  const title = (h.match(/"title":"((?:[^"\\]|\\.)*)"/) || [])[1] || '';
  const att = {};
  h.split('"displayName":"').slice(1).forEach(c => {
    const name = c.slice(0, c.indexOf('"'));
    const m = c.match(/"scalesToValues":\[[^\]]*\],"values":\[([^\]]*)\]/);
    if (m && !(name in att)) att[name] = [...m[1].matchAll(/"value":"([^"]*)"/g)].map(x => x[1]).join('+');
  });
  return { id, title, tags, att };
}

const SEASONAL = /christmas|santa|nice list|\belf\b|north pole|reindeer|eggnog|mulled|valentine|easter|halloween|new year'?s eve/i;
const BAD_MATERIALS = /acacia|wood|bamboo|glass|metal/i; // apparel and paper should not list these

let ids = await activeIds();
if (!ids.length) throw new Error('No IDs: run COLLECT on the listings pages first');
const R = [];
for (const id of ids) { try { R.push(await audit(id)); } catch (e) { R.push({ id, err: String(e) }); } }
window.__seo = R;

JSON.stringify({
  listings: R.length,
  errors: R.filter(r => r.err).length,
  tagsUnder13: R.filter(r => r.tags && r.tags.length < 13).map(r => r.id),
  seasonalNoHoliday: R.filter(r => r.att && 'Holiday' in r.att && !r.att.Holiday && SEASONAL.test(r.title)).map(r => r.id),
  badMaterials: R.filter(r => r.att && BAD_MATERIALS.test(r.att.Materials || '')).map(r => r.id),
  graphicBlank: R.filter(r => r.att && 'Graphic' in r.att && !r.att.Graphic).length,
  primaryColorBlank: R.filter(r => r.att && 'Primary color' in r.att && !r.att['Primary color']).length,
  // Etsy search guide (Aug 2025, docs/seo-etsy-search-guide.md): multi-word tags, no repeats,
  // no tag that only repeats an attribute value, short readable titles (not keyword lists).
  singleWordTags: R.filter(r => r.tags && r.tags.some(t => !/\s/.test(t.trim()))).map(r => r.id),
  repeatedTags: R.filter(r => r.tags && new Set(r.tags.map(t => t.toLowerCase().replace(/s\b/g, ''))).size < r.tags.length).map(r => r.id),
  tagIsAttribute: R.filter(r => r.tags && r.att && r.tags.some(t => Object.values(r.att).join('+').toLowerCase().split('+').includes(t.toLowerCase()))).map(r => r.id),
  keywordListTitles: R.filter(r => r.title && (r.title.length > 90 || r.title.split(/[,|]/).length >= 4)).length,
});
