// node build.js <id>: fills video.tpl.html from data.json + <id>.wav.json, writes <id>/video.html
const fs=require('fs'),path=require('path');const H=__dirname;
const A=require(H+'/art.js');const D=JSON.parse(fs.readFileSync(H+'/data.json'));
const id=process.argv[2];const d=D.find(x=>x.id===id);const tim=JSON.parse(fs.readFileSync(H+`/${id}.wav.json`));const GAP=1.3;const L=tim.length-1;tim[L]=[tim[L][0]+GAP,tim[L][1]+GAP,tim[L][2]];
const endAt=Math.round((tim[tim.length-1][0]-0.25)*1000);const dur=Math.min(12000,Math.max(9000,Math.round(tim[tim.length-1][1]*1000)+900));
let html='';d.lines.forEach(([_,disp],k)=>{const t0=tim[k][0]*1000,t1=(k+1<tim.length?tim[k+1][0]:tim[k][1])*1000;const n=disp.length;
 disp.forEach((ln,j)=>{const at=Math.round(t0+j*Math.min(450,(t1-t0)/n));html+=`<span class="ln${k===d.lines.length-1?' punch':''}" style="animation:pop 380ms ${at}ms both">${ln}</span>`;});});
const punchAt=Math.round(tim[d.lines.length-1][1]*1000-300);
const assets=path.join(H,'../../reels-v2/assets/');
let out=fs.readFileSync(H+'/video.tpl.html','utf8').replace('__DUR__',dur).replace('__KW__',d.kw).replace('__LINES__',html)
 .replace('__ART__',`<div style="animation:jolt 600ms ${punchAt}ms both">${A[d.art]}</div>`).replace('__END__',endAt)
 .replace('__PROD__','file://'+assets+d.prod).replace('__PNAME__',d.pname).replace('__SUB__',d.sub);
fs.mkdirSync(H+'/'+id,{recursive:true});fs.writeFileSync(H+`/${id}/video.html`,out);console.log(id,'dur',dur,'end',endAt);
