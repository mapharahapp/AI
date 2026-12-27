/* Mesin video @aikepake: satu halaman per episode, semua gerak dihitung dari waktu t (detik).
   Waktu ditulis sebagai jangkar kata: "@gelap" (awal kata), "@gelap>" (akhir kata), "@gambar#2+0.1", "s+0.3" (awal adegan), "e-0.2" (akhir adegan). */
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E3={out:t=>1-Math.pow(1-t,3),in:t=>t*t*t,io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,lin:t=>t,back:t=>1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2)};
const norm=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');
let W=[],S=[],DUR=0,CH=[];
function at(expr,sc){
  if(typeof expr==='number')return expr;
  const m=String(expr).trim().match(/^(s|e|@[A-Za-z0-9-]+(?:#\d+)?>?|\d+(?:\.\d+)?)\s*([+-]\s*[\d.]+)?$/);
  if(!m)throw Error('waktu tidak dikenal: '+expr);
  const off=m[2]?parseFloat(m[2].replace(/\s/g,'')):0;let b;
  if(m[1]==='s')b=sc.t0;else if(m[1]==='e')b=sc.t1;
  else if(m[1][0]==='@'){
    const end=m[1].endsWith('>'),[w,n]=m[1].slice(1).replace('>','').split('#');
    const from=sc&&sc.t0!=null?sc.t0-.02:-1;
    const hit=W.filter(x=>norm(x.w)===norm(w)&&x.s>=from)[(n||1)-1];
    if(!hit)throw Error('kata tidak ada: '+expr+' di adegan '+(sc&&sc.id));
    b=end?hit.e:hit.s;
  }else b=parseFloat(m[1]);
  return b+off;
}
function chunks(){
  let c=[],out=[];
  const flush=()=>{if(c.length){out.push(c);c=[]}};
  W.forEach((w,i)=>{
    const len=c.reduce((a,x)=>a+x.w.length+1,0)+w.w.length;
    if(c.length>=3||len>19)flush();
    c.push(w);
    const nx=W[i+1];
    if(/[.,!?:;]$/.test(w.w)||!nx||nx.s-w.e>.3)flush();
  });
  flush();
  return out.map((ws,i)=>({ws,t0:ws[0].s-.03,t1:0})).map((o,i,a)=>{const n=a[i+1],l=o.ws[o.ws.length-1].e;o.t1=n?Math.min(n.t0,l+.45):l+.4;return o});
}
const show=w=>w.replace(/\.\.\.$/,'').replace(/[.,:;]$/,'');
async function boot(){
  const d=window.WORDS;W=d.words;DUR=window.TOTAL||d.dur;
  const root=document.getElementById('stage');
  EP.scenes.forEach((s,i)=>{s.t0=null;s.t0=i?at(s.start,{t0:EP.scenes[i-1].t0})-(s.lead??.07):0;});
  EP.scenes.forEach((s,i)=>{
    s.t1=i+1<EP.scenes.length?EP.scenes[i+1].t0:DUR;
    const el=document.createElement('div');el.className='scene '+(s.bg||'dark');el.id=s.id;el.innerHTML=s.html;root.appendChild(el);s.el=el;
    s.an=[...el.querySelectorAll('[data-i],[data-o],[data-kb],[data-count],[data-type],[data-draw]')].map(n=>{
      const g=n.dataset,o={n,a:g.a||'pop',d:+(g.d||.32),r:+(g.r||0),i:g.i!=null?at(g.i,s):null,o:g.o!=null?at(g.o,s):null};
      if(g.kb){const p=g.kb.split(/[ ,;]+/).map(Number);o.kb=p;o.kt0=g.k0?at(g.k0,s):s.t0;o.kt1=g.k1?at(g.k1,s):s.t1;o.ke=g.ke||'lin'}
      if(g.count){const p=g.count.split('|');o.c=[+p[0],+p[1],p[2]||'0'];o.c0=at(g.c0||g.i,s);o.c1=at(g.c1||(o.c0+.8),s)}
      if(g.type!=null){o.txt=n.textContent;o.ty0=at(g.t0,s);o.ty1=at(g.t1,s);n.textContent='';}
      if(g.draw!=null){o.len=n.getTotalLength();n.style.strokeDasharray=o.len;o.dr0=at(g.t0||g.i,s);o.dr1=o.dr0+(+g.dd||.5)}
      return o;
    });
  });
  CH=chunks();
  await Promise.all([...document.images].map(i=>i.decode().catch(e=>{throw Error('gambar gagal: '+i.src)})));
  await Promise.all(['Anton','Caveat','Plex','Kalam'].map(f=>document.fonts.load('700 40px '+f)));await document.fonts.load('400 40px Kalam');
  await document.fonts.load('500 40px Plex');await document.fonts.load('800 40px Inter');await document.fonts.load('700 40px Inter');await document.fonts.ready;
  return {dur:DUR,scenes:EP.scenes.map(s=>({id:s.id,t0:s.t0,t1:s.t1})),chunks:CH.map(c=>({t0:c.t0,t1:c.t1,text:c.ws.map(w=>w.w).join(' ')}))};
}
const fmt={'0':v=>String(Math.round(v)),'1,':v=>v.toFixed(1).replace('.',','),'rb':v=>v>=1000?(v/1000).toFixed(1).replace('.',',')+' rb':String(Math.round(v))};
function seek(t){
  let cur=null;
  for(const s of EP.scenes){const on=t>=s.t0&&t<s.t1||(s===EP.scenes[EP.scenes.length-1]&&t>=s.t1);s.el.style.display=on?'block':'none';if(on)cur=s}
  if(!cur)cur=EP.scenes[0];
  for(const o of cur.an){
    const st=o.n.style;let tr='',op=1;
    if(o.kb){const p=E3[o.ke](clamp((t-o.kt0)/(o.kt1-o.kt0))),[x0,y0,s0,x1,y1,s1]=o.kb,z=s0+(s1-s0)*p,cx=x0+(x1-x0)*p,cy=y0+(y1-y0)*p;
      const w=o.n.offsetWidth,h=o.n.offsetHeight;
      const tx=clamp(w/2-cx*w*z,w-w*z,0),ty=clamp(h/2-cy*h*z,h-h*z,0);
      tr=`translate(${tx.toFixed(2)}px,${ty.toFixed(2)}px) scale(${z.toFixed(5)})`;}
    if(o.i!=null){
      const p=clamp((t-o.i)/o.d);
      if(t<o.i)op=0;
      else if(!o.kb){const q=E3.out(p);
        if(o.a==='pop'){const b=E3.back(p);tr+=` scale(${.55+.45*b})`;op=clamp(p*4)}
        else if(o.a==='fade')op=q;
        else if(o.a==='up'){tr+=` translateY(${(1-q)*90}px)`;op=clamp(p*3)}
        else if(o.a==='down'){tr+=` translateY(${-(1-q)*90}px)`;op=clamp(p*3)}
        else if(o.a==='left'){tr+=` translateX(${-(1-q)*1080}px)`}
        else if(o.a==='right'){tr+=` translateX(${(1-q)*1080}px)`}
        else if(o.a==='rise'){tr+=` translateY(${(1-q)*1920}px)`}
        else if(o.a==='stamp'){const k=clamp(p/.55),sc=2.1-1.1*E3.in(k);const w=p>.55?Math.sin((p-.55)*22)*(1-p)*5:0;tr+=` translate(${w}px,${-w}px) scale(${sc})`;op=clamp(p*5)}
        else if(o.a==='wipe')st.clipPath=`inset(0 ${(1-q)*100}% 0 0)`;
      }else op=E3.out(p);
    }
    if(o.o!=null&&t>=o.o-.12)op*=clamp((o.o-t)/.12);
    if(o.r)tr+=` rotate(${o.r}deg)`;
    if(o.kb||o.i!=null||o.o!=null){st.transform=tr||'none';st.opacity=op;st.visibility=op<=0?'hidden':'visible'}
    if(o.c){const p=E3.out(clamp((t-o.c0)/(o.c1-o.c0)));o.n.textContent=fmt[o.c[2]](o.c[0]+(o.c[1]-o.c[0])*p)}
    if(o.txt!=null){const k=Math.floor(clamp((t-o.ty0)/(o.ty1-o.ty0))*o.txt.length+1e-6);o.n.textContent=o.txt.slice(0,k)+(t<o.ty1+.15&&t>o.ty0-.4&&Math.floor(t*2.5)%2==0?'|':'')}
    if(o.len)o.n.style.strokeDashoffset=o.len*(1-E3.io(clamp((t-o.dr0)/(o.dr1-o.dr0))));
  }
  if(cur.update)cur.update(t,cur);
  const wm=document.getElementById('wm');wm.style.color=(cur.bg==='cream')?'rgba(23,24,28,.15)':'rgba(255,255,255,.26)';wm.style.textShadow=(cur.bg==='cream')?'none':'0 0 6px rgba(0,0,0,.22)';
  const cap=document.getElementById('cap');cap.style.top=(cur.capY||1290)+'px';
  const c=CH.find(c=>t>=c.t0&&t<c.t1);
  if(!c||cur.nocap){cap.innerHTML='';cap.dataset.k='';}
  else{
    const key=c.t0+'';if(cap.dataset.k!==key){cap.dataset.k=key;cap.innerHTML=c.ws.map(w=>`<span>${show(w.w)}</span>`).join('');cap.style.fontSize='80px';const w=cap.scrollWidth;let sum=[...cap.children].reduce((a,n)=>a+n.offsetWidth+28,0);if(sum>960)cap.style.fontSize=Math.floor(80*960/sum)+'px';}
    c.ws.forEach((w,i)=>{const nx=c.ws[i+1],on=t>=w.s-.03&&(nx?t<nx.s-.03:true);cap.children[i].className=on?'on':'';});
    const p=clamp((t-c.t0)/.12);cap.style.transform=`scale(${.92+.08*E3.out(p)})`;
  }
}
