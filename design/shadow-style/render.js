// Sunlit-shadow product scenes (owner, Dec 7). node design/shadow-style/render.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const v of ['sweat','kit']){await p.goto('file://'+path.join(__dirname,'scene.html')+'?v='+v);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,'sample-'+v+'.jpg'),type:'jpeg',quality:92});}
await b.close();})();
