// Listing photos, 2000 x 2000. Usage: node photos.js <dir> <outdir>
// <dir> holds letter-N.jpg (from build.py) and r1, r2, r3.jpg from float3d.js:
//   r1 "n=48", r2 "n=48&set=2", r3 "n=48&view=close"
const {chromium}=require('playwright');(async()=>{const [d,o]=process.argv.slice(2);const b=await chromium.launch();await Promise.all([1,2,3,4,5,6].map(async i=>{const p=await b.newPage({viewport:{width:2000,height:2000}});await p.goto('file://'+__dirname+'/photos.html?n='+i+'&d='+d,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${o}/0${i}.jpg`,type:'jpeg',quality:90})}));await b.close()})()
