const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const pins=JSON.parse(fs.readFileSync(path.join(__dirname,'pins.json')));
const root=path.resolve(__dirname,'../../listings/photo-pack');const out=path.resolve(__dirname,'../../social/wk-dec1-bigcousin-pins');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1500}});
for(const x of pins){const u='file://'+path.join(__dirname,'pin.html')+'?k='+encodeURIComponent(x.k)+'&h='+encodeURIComponent(x.h)+'&i='+encodeURIComponent('file://'+path.join(root,x.img));
await p.goto(u);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(out,x.out+'.png')});}
await b.close();})();
