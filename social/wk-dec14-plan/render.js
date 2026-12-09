const {chromium}=require('playwright');const R=__dirname+'/';const A=R+'../reels-v2/assets/';
const Z=[['01-zoomin-printer','psst,','Shipping is over.<br>The printer never closed.<br>Christmas Eve is still on. 🎄']];
const P=[
['02-pin-moments-cookies','LITTLE MOMENTS WORTH KEEPING','Christmas Eve traditions: the note Santa leaves by the empty cookie plate',A+'cookie-note.png','Mega Bundle · <b>instant download</b>','CHRISTMAS EVE BOX · $14.99'],
['03-pin-moments-nye','LITTLE MOMENTS WORTH KEEPING','New Year\'s Eve with kids who won\'t make it to midnight',A+'nye-countdown.jpg','6 pages · <b>print at home</b>','KIDS NYE KIT · $5.99'],
['04-pin-lastminute-megabox','LAST-MINUTE CHRISTMAS EVE BOX','Too late to ship? Print the Christmas Eve box tonight',A+'mega-bundle.png','20% off · <b>Dec 15–23</b>','MEGA BUNDLE · $14.99 → $11.99'],
['05-pin-lastminute-nicelist','LAST-MINUTE SANTA LETTER','A letter from Santa with their name on it, printed tonight',A+'nice-list-kit.png','20% off · <b>Dec 15–23</b>','NICE LIST KIT · $6.99 → $5.59']];
(async()=>{const b=await chromium.launch();let p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [o,s,t] of Z){await p.goto('file://'+R+'zoom.html?s='+encodeURIComponent(s)+'&t='+encodeURIComponent(t));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:R+o+'.jpg',type:'jpeg',quality:95});}
p=await b.newPage({viewport:{width:1000,height:1500}});
for(const [o,k,h,i,c,r] of P){await p.goto('file://'+R+'pin.html?'+new URLSearchParams({k,h,i:'file://'+i,c,r}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);await p.screenshot({path:R+o+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
