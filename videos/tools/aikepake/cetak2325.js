// Tulisan tangan di kardus (24), stand QRIS, dan layar HP (23). Pakai: node cetak2325.js FOLDER_LAPISAN, lalu python3 cetak2325.py FOLDER_KERJA FOLDER_LAPISAN
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const OUT=path.resolve(process.argv[2]);
const css=fs.readFileSync(path.join(__dirname,'engine.css'),'utf8').split('\n').filter(l=>l.startsWith('@font-face')).join('').replace(/url\(fonts/g,'url(file://'+__dirname+'/fonts');
const spidol=(t,y,fs,c,r=0,w=1060)=>`<div style="position:absolute;left:0;width:${w}px;top:${y}px;text-align:center;font-family:Kalam;font-weight:700;font-size:${fs}px;line-height:1;color:${c};white-space:nowrap;transform:rotate(${r}deg);-webkit-text-stroke:${fs*.035}px ${c}">${t}</div>`;
/* angka 1 di Caveat punya kepala, jadi tidak terbaca huruf l */
const angka=(...a)=>spidol(...a).replace('font-family:Kalam','font-family:Caveat').replace(/text-stroke:[\d.]+px/,m=>'text-stroke:'+(parseFloat(m.slice(12))*1.7).toFixed(1)+'px');
const H='#1b1b20',M='#c41f1a';
/* kotak-kotak acak, bukan kode QR sungguhan */
let b=7;const acak=()=>(b=(b*16807)%2147483647)/2147483647;
const kisi=Array.from({length:225},(_,i)=>acak()>.5?`<rect x="${i%15}" y="${i/15|0}" width="1" height="1"/>`:'').join('');
const V={kardus:[1060,1240,spidol('QRIS',120,400,H,-2)+angka('+ Rp1.000',510,246,M,-1.5)+`<svg style="position:absolute;left:0;top:775px" width="1060" height="90"><path d="M120 52C330 20 720 16 945 40" fill="none" stroke="${M}" stroke-width="20" stroke-linecap="round"/></svg>`],
 kiri:[500,500,spidol('QRIS',150,200,H,-3,500)],
 kanan:[500,500,angka('+Rp',50,210,M,-3,500)+angka('1.000',230,230,M,-3,500)],
 stand:[500,860,`<div style="position:absolute;left:0;right:0;top:60px;text-align:center;font-family:Anton;font-size:150px;color:${H}">QRIS</div><svg style="position:absolute;left:90px;top:290px" width="320" height="320" viewBox="0 0 15 15" fill="${H}">${kisi}</svg><div style="position:absolute;left:0;right:0;top:660px;text-align:center;font-family:Inter;font-weight:800;font-size:62px;line-height:1.1;color:#1E9E5A">tanpa biaya<br>tambahan</div>`],
 hp:[900,500,`<div style="position:absolute;left:50px;top:60px;right:50px;font-family:Inter;font-weight:800;font-size:104px;color:${H};text-align:center">Ulasan baru</div><div style="position:absolute;left:0;right:0;top:230px;text-align:center;font-family:Inter;font-size:170px;line-height:1;letter-spacing:4px;color:#d8d3c6"><span style="color:#E6A700">★</span>★★★★</div>`]};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage();
fs.writeFileSync(path.join(OUT,'k.html'),'<meta charset=utf-8><style>'+css+'*{margin:0}body{background:#fff}</style><body></body>');
for(const k in V){const [w,h,x]=V[k];await p.setViewportSize({width:w,height:h});await p.goto('file://'+path.join(OUT,'k.html'));await p.evaluate(h=>{document.body.innerHTML=h},x);await p.evaluate(()=>Promise.all([document.fonts.load('700 40px Kalam'),document.fonts.load('700 40px Caveat'),document.fonts.load('40px Anton'),document.fonts.ready]));await p.screenshot({path:path.join(OUT,`k_${k}.png`)})}
await br.close()})();
