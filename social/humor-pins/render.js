const {chromium}=require('playwright');const R=__dirname+'/';const J=require(R+(process.argv[2]||'jokes.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1500}});
for(const [o,a,t] of J){await p.goto('file://'+R+'pin.html?'+new URLSearchParams({t,a}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:R+o+'.jpg',type:'jpeg',quality:92});}await b.close();})();
