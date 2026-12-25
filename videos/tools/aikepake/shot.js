// node shot.js halaman.html ASSET_DIR selector=keluar.png ...
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [h,a,...r]=process.argv.slice(2);const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:2900,height:1920}});
const tmp=path.join(__dirname,'.tmp.html');fs.writeFileSync(tmp,fs.readFileSync(h,'utf8').replaceAll('ASSET','file://'+path.resolve(a)));
await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const x of r){const [s,o]=x.split('=');await p.locator(s).screenshot({path:o})}await b.close();fs.unlinkSync(tmp)})();
