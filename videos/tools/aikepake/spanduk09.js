// Tulisan di spanduk warung (episode 09), transparan, belum dimiringkan. Pakai: node spanduk09.js FOLDER
// Hasil yang sudah mengikuti lipatan spanduk ada di lapisan/09/K_s1..s4.png.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const OUT=path.resolve(process.argv[2]);
const css=fs.readFileSync(path.join(__dirname,'engine.css'),'utf8').split('\n').filter(l=>l.startsWith('@font-face')).join('').replace(/url\(fonts/g,'url(file://'+__dirname+'/fonts');
const W=1760,H=1260,b=(y,s,t,c='#17181C')=>`<div style="position:absolute;left:0;right:0;top:${y}px;text-align:center;font-family:Anton;font-size:${s}px;line-height:1;color:${c};white-space:nowrap;letter-spacing:1px">${t}</div>`;
const V={s1:b(215,225,'“UDAH TRANSFER,')+b(465,225,'BU!”'),s2:b(740,150,'MASA NGGAK PERCAYA?!','#E6332D'),s3:b(215,215,'BUKTI BISA DIBIKIN.'),s4:b(480,180,'UANG MASUK','#E6332D')+b(680,180,'NGGAK BISA.','#E6332D')};
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:W,height:H}});
fs.writeFileSync(path.join(OUT,'k.html'),'<meta charset=utf-8><style>'+css+'*{margin:0}</style><body></body>');await p.goto('file://'+path.join(OUT,'k.html'));
for(const k in V){await p.evaluate(h=>{document.body.innerHTML=h},V[k]);await p.evaluate(()=>Promise.all([document.fonts.load('40px Anton'),document.fonts.ready]));await p.screenshot({path:path.join(OUT,`k_${k}.png`),omitBackground:true})}
await br.close()})();
