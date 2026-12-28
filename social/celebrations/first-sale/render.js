const {chromium}=require('playwright');const path=require('path'),fs=require('fs'),os=require('os');const {execFileSync}=require('child_process');
(async()=>{const [out]=process.argv.slice(2);const fps=30;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file://'+path.resolve(__dirname,'gong.html'),{waitUntil:'networkidle'});await p.evaluate(async()=>{await document.fonts.load('800 50px "Bricolage Grotesque"');await document.fonts.load('600 20px "JetBrains Mono"');});
const {dur,hits}=await p.evaluate(()=>({dur:window.DUR,hits:window.HITS}));fs.writeFileSync(path.join(__dirname,'hits.json'),JSON.stringify({dur,hits}));
const n=Math.round(dur*fps),dir=fs.mkdtempSync(path.join(os.tmpdir(),'gong-'));
for(let i=0;i<n;i++){await p.evaluate(t=>window.setT(t),i/fps);await p.screenshot({path:path.join(dir,`f${String(i).padStart(5,'0')}.jpg`),type:'jpeg',quality:90});}
await b.close();execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(fps),'-i',path.join(dir,'f%05d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out]);fs.rmSync(dir,{recursive:true,force:true});console.log('frames',n);})();
