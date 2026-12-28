// Flat-lay product scenes on linen/oak (owner reference: lifeisgoldenco.com, Dec 7). node design/shadow-style/render-flat.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [v,s] of [['blm','linen'],['kit','oak'],['blm','oak'],['kit','linen']]){await p.goto('file://'+path.join(__dirname,'flatlay.html')+`?v=${v}&s=${s}`);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,`flat-${v}-${s}.jpg`),type:'jpeg',quality:92});}
await b.close();})();
