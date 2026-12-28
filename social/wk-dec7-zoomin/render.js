const {chromium}=require('playwright');const R=__dirname+'/';
const X=[['01-nice-list','psst,','Santa checked the list twice.<br>You made it. Act surprised.'],
['02-reveal','okay family,','Announcing a baby this<br>Christmas? Let the big sister\'s<br>sweatshirt say it for you. 🎄'],
['03-christmas-eve','mom,','The Christmas Eve box can still<br>be done tonight. Type their<br>name, print, cut. You\'ve got this.']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [o,s,t] of X){await p.goto('file://'+R+'zoom.html?s='+encodeURIComponent(s)+'&t='+encodeURIComponent(t));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:R+o+'.jpg',type:'jpeg',quality:95});}
await b.close();})();
