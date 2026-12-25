/* node render.js EP ASSET_DIR WORDS.json OUT_DIR [--still 0.5,3,..] [--only id,id] [--audio master.wav --out film.mp4]
   Tiap adegan dirender jadi segmen sendiri, jadi perbaikan cukup merender adegan yang berubah. */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
const FPS=30,[ep,assets,wordsF,outDir]=process.argv.slice(2,6);
const arg=k=>{const i=process.argv.indexOf('--'+k);return i>0?process.argv[i+1]:null};
const words=JSON.parse(fs.readFileSync(wordsF));
const here=__dirname;
let total=words.dur;const audio=arg('audio');
if(audio)total=parseFloat(execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',audio]).toString());
const nTotal=Math.round(total*FPS);total=nTotal/FPS;
async function open(b){
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  p.on('pageerror',e=>{console.error('HALAMAN:',e.message);process.exitCode=1});
  await p.route('**/*',r=>r.request().url().startsWith('file:')||r.request().url().startsWith('data:')?r.continue():r.abort());
  await p.goto('file://'+path.join(here,'page.html'));
  await p.evaluate(([w,t,a])=>{window.WORDS=w;window.TOTAL=t;window.A=a},[words,total,'file://'+path.resolve(assets)+'/']);
  await p.addScriptTag({path:path.join(here,'lib.js')});await p.addScriptTag({path:path.join(here,`ep${ep}.js`)});
  const info=await p.evaluate(()=>boot());
  const cdp=await p.context().newCDPSession(p);
  return {p,info,shot:async t=>{await p.evaluate(t=>seek(t),t);const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:94,optimizeForSpeed:true});return Buffer.from(r.data,'base64')}};
}
(async()=>{
  fs.mkdirSync(outDir,{recursive:true});
  const b=await chromium.launch({args:['--force-color-profile=srgb','--allow-file-access-from-files']});
  const a=await open(b);
  fs.writeFileSync(path.join(outDir,'info.json'),JSON.stringify(a.info,null,1));
  if(process.argv.includes('--info')){a.info.scenes.forEach(s=>console.log(s.id,s.t0.toFixed(2),s.t1.toFixed(2),(s.t1-s.t0).toFixed(2)));await b.close();return}
  const st=arg('still');
  if(st){for(const x of st.split(',')){const m=x.match(/^([a-z]\w*)(?::([\d.]+))?$/i);let t=parseFloat(x);if(m&&isNaN(t)){const s=a.info.scenes.find(s=>s.id===m[1]);t=s.t0+(s.t1-s.t0)*(m[2]?parseFloat(m[2]):.8)}
      fs.writeFileSync(path.join(outDir,`s_${t.toFixed(2).padStart(6,'0')}.jpg`),await a.shot(t))}await b.close();return}
  const only=arg('only')?arg('only').split(','):null;
  const segs=a.info.scenes.map((s,i,L)=>({id:s.id,f0:Math.round(s.t0*FPS),f1:i+1<L.length?Math.round(L[i+1].t0*FPS):nTotal}));
  const todo=segs.filter(s=>!only||only.includes(s.id)).sort((x,y)=>(y.f1-y.f0)-(x.f1-x.f0));
  const t0=Date.now();
  const worker=async w=>{let s;const pg=w?await open(b):a;while((s=todo.shift())){
      const f=path.join(outDir,s.id+'.mp4');
      const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-vf','scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360',f],{stdio:['pipe','inherit','inherit']});
      const done=new Promise((r,j)=>ff.on('close',c=>c?j(Error('ffmpeg '+s.id)):r()));
      for(let i=s.f0;i<s.f1;i++){const buf=await pg.shot((i+.5)/FPS);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
      ff.stdin.end();await done;console.log(s.id,s.f1-s.f0,'frame',((Date.now()-t0)/1000).toFixed(0)+'s')}};
  await Promise.all([0,1,2,3].map(worker));await b.close();
  const out=arg('out');
  if(out){fs.writeFileSync(path.join(outDir,'list.txt'),segs.map(s=>`file '${path.resolve(outDir,s.id+'.mp4')}'`).join('\n'));
    execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',path.join(outDir,'list.txt'),'-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',String(total),out],{stdio:'inherit'});console.log('jadi',out)}
})().catch(e=>{console.error(e);process.exit(1)});
