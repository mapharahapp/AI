/* membuat layar HP Pak Yudi (episode 19). pakai: node layar19.js keluar.png */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:720,height:1600}});
const f=n=>`data:font/ttf;base64,${fs.readFileSync(n).toString('base64')}`;
await p.setContent(`<style>@font-face{font-family:Anton;src:url(${f(process.argv[3])})}body{margin:0}</style><body></body><script>const A='';${fs.readFileSync(path.join(__dirname,'lib.js'),'utf8')}
document.body.innerHTML=videoBebek(720,1600,'<div style="position:absolute;left:0;right:0;top:90px;text-align:center;font-family:Anton;text-transform:uppercase;line-height:1.05;white-space:nowrap"><div style="background:#E6332D;color:#fff;font-size:250px;padding:10px 0 30px">Hilang</div><div style="background:#FFD23F;color:#17181C;font-size:178px;padding:12px 0 28px">1 Januari</div></div>',.9)</script>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:process.argv[2]});await b.close()})();
