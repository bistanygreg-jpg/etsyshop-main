// transparent PNG per bird, 1800 px tall
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1900}});
for(const n of ['goose','flamingo','duck']){await p.setContent('<body style="margin:0">'+fs.readFileSync(__dirname+'/'+n+'.svg','utf8').replace('<svg','<svg style="height:1700px;margin:60px"'));await p.screenshot({path:'/tmp/'+n+'_raw.png',omitBackground:true})}
await b.close()})()
