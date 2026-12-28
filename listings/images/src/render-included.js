const {chromium}=require('playwright');const R=__dirname+'/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2000,height:1600}});
for(const [v,o] of (process.argv[2]?[[process.argv[2],process.argv[3]]]:[['nlk','../nice-list-kit_whats-included.jpg'],['mega','../christmas-eve-mega-bundle_whats-included.jpg'],['complete','../complete-printables-bundle_first-photo.jpg'],['nye','../nye-kids-kit_whats-included.jpg']])){
await p.goto('file://'+R+'included.html?v='+v);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.screenshot({path:R+o,type:'jpeg',quality:90});}await b.close();})();
