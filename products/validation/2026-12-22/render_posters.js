// Print-size posters (300 dpi JPEG). Usage: node render_posters.js <outdir>
const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch();
for(const [id,k] of [['coach_18x24',3],['team_18x24',3],['coach_24x36',4],['team_24x36',4]]){
 const p=await b.newPage({viewport:{width:1900,height:2800},deviceScaleFactor:k});
 await p.goto('file://'+path.resolve(__dirname,'../../../design/apparel-kit/validation1.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await (await p.$('#'+id+' svg')).screenshot({path:path.join(process.argv[2],id+'.jpg'),type:'jpeg',quality:93});await p.close();console.log(id)}
await b.close()})();
