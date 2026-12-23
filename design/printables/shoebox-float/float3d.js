// node float3d.js <three package dir> <out.jpg> "<query>"   e.g. "set=1&n=48&w=2000"
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
(async()=>{const [three,out,q]=process.argv.slice(2);
const srv=http.createServer((r,s)=>{const u=decodeURI(r.url.split('?')[0]),f=u.startsWith('/three/')?path.join(three,u.slice(7)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':/js$/.test(f)?'text/javascript':'text/html'});s.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log(m.text()));
await p.goto(`http://localhost:${srv.address().port}/float3d.html?${q||''}`);await p.waitForFunction('window.done',null,{timeout:580000});
const d=await p.evaluate(()=>document.getElementById('cv').toDataURL('image/jpeg',.93));fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64'));await b.close();srv.close()})();
