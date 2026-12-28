// Warm "For the ___" gift-guide cards (owner liked the warm palette of lifeisgoldenco.com, Dec 7). node design/gift-guide/render.js
const {chromium}=require('playwright');const path=require('path');
const C=[['soup','soup-model.jpg','For the soup person','Soup Season Society tee · $28.99','50% 35%'],
         ['thrift','thrift-model.jpg','For the thrifter','Thrift Haul Society tee · $28.99','50% 35%']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [n,i,t,s,pos] of C){await p.goto('file://'+path.join(__dirname,'card.html')+'?i='+encodeURIComponent(i)+'&t='+encodeURIComponent(t)+'&s='+encodeURIComponent(s)+'&p='+encodeURIComponent(pos));
await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,'card-'+n+'.jpg'),type:'jpeg',quality:92});}
await b.close();})();
