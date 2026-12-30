// overview sheet from Printify's own mockups saved in /tmp
const {chromium}=require('playwright'),fs=require('fs');const o=process.argv[2];
const I=(k,i,w=600)=>`<div style="width:${w}px;height:${w*.72}px;overflow:hidden"><img style="width:${w}px;margin-top:${-w*.12}px" src="data:image/jpeg;base64,${fs.readFileSync('/tmp/x_'+k+'_'+i+'.jpg').toString('base64')}"></div>`;
const Z=k=>`<div style="width:600px;height:480px;overflow:hidden;border-radius:14px;position:relative"><img style="position:absolute;width:1700px;left:-550px;top:-528px" src="data:image/jpeg;base64,${fs.readFileSync('/tmp/x_'+k+'.jpg').toString('base64')}"></div>`;
const B=[['goose','The goose','Top hat, bow tie, driver as a cane'],['flamingo','The flamingo','One leg, one golf ball'],['duck','The mallard','Tux, and a golf ball in the glass']];
const row=(f)=>'<div style="display:flex;gap:30px">'+B.map(f).join('')+'</div>';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1980,height:800}});
await p.setContent(`<body style="margin:0;padding:60px;background:#fff;font-family:${fs.existsSync('/x')?'':"'Poppins','Helvetica Neue',Arial,sans-serif"};color:#16243d">
<div style="font-size:46px;font-weight:700">Groomsmen rope hats: three birds, printed</div><div style="font-size:26px;margin:6px 0 20px">Printify's own previews on the Comfort Colors rope cap</div>
${row(([k,t,s],i)=>`<div>${I('pr'+k,[1,0,0][i]*0+i)}<div style="font-size:30px;font-weight:700">${t}</div><div style="font-size:22px">${s}</div></div>`)}
<div style="height:40px"></div>${row(([k],i)=>Z('pr'+k+'_'+i))}
<div style="font-size:32px;font-weight:700;margin:50px 0 6px">Same birds, stitched</div><div style="font-size:22px">Costs $1.62 more. Navy turns purple and the pink turns hot, because the supplier picks from 15 thread colors.</div>
${row(([k],i)=>I('cc'+k,i))}</body>`);await p.screenshot({path:o,fullPage:true});await b.close()})()
