// Tulisan di kertas Bayu (episode 08), transparan. Pakai: node kertas08.js FOLDER, lalu python3 warp.py FOLDER FOLDER_ASET
// Hasil jadinya ada di lapisan/08/.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const OUT=path.resolve(process.argv[2]);
const css=fs.readFileSync(path.join(__dirname,'engine.css'),'utf8').split('\n').filter(l=>l.startsWith('@font-face')).join('').replace(/url\(fonts/g,'url(file://'+__dirname+'/fonts');
const W=1760,H=1160; // 2x ukuran kertas di foto
const V={judul:`<div style="position:absolute;left:0;right:0;top:60px;text-align:center;font-family:Inter,sans-serif;font-weight:800;font-size:128px;letter-spacing:2px;color:#17181C">LEMBUR BAYU</div><div style="position:absolute;left:180px;right:180px;top:250px;height:8px;background:#17181C"></div>`,
 min20:`<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font-family:Anton;color:#17181C;white-space:nowrap;line-height:1"><span style="font-size:500px;letter-spacing:-6px">−20</span><span style="font-size:170px;margin-left:28px">JAM</span></div>`,
 empat:`<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font-family:Anton;color:#17181C;white-space:nowrap;line-height:1"><span style="font-size:500px">4</span><span style="font-size:170px;margin-left:28px">JAM</span></div>`,
 lingkar:`<svg style="position:absolute;left:0;top:0" width="${W}" height="${H}"><path d="M300 560C380 290 1260 220 1470 500C1600 790 1230 1000 840 1000C420 1000 190 830 290 590C360 430 560 340 780 306" fill="none" stroke="#E6332D" stroke-width="30" stroke-linecap="round"/></svg>`};
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:W,height:H}});
fs.writeFileSync(path.join(OUT,'k.html'),'<meta charset=utf-8><style>'+css+'*{margin:0}</style><body></body>');await p.goto('file://'+path.join(OUT,'k.html'));
for(const k in V){await p.evaluate(h=>{document.body.innerHTML=h},V[k]);await p.evaluate(()=>Promise.all([document.fonts.load('40px Anton'),document.fonts.ready]));await p.screenshot({path:path.join(OUT,`k_${k}.png`),omitBackground:true})}
await b.close()})();
