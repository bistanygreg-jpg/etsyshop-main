// node render.js <out.jpg> <scale>   (scale 4 = 7200x10800, 300 dpi at 24x36)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:2700},deviceScaleFactor:+process.argv[3]||1});
await p.goto('file://'+__dirname+'/guestbook.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>['Barlow Condensed','Fraunces','Jost'].map(f=>f+[...document.fonts].some(x=>x.family.includes(f)&&x.status=='loaded'))));
await (await p.$('svg')).screenshot({path:process.argv[2],type:'jpeg',quality:93});await b.close()})()
