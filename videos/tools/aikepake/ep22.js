/* Episode 22: Foto Nikahan Kok Disobek?! (menyambung foto sobek, jangan biarkan AI mengarang muka) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
const tengah=(y,t,a,bg='var(--ink)',fs=54,c='#fff',an='pop')=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:22" data-i="${a}" data-a="${an}"><span style="display:inline-block;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 36px 18px;border-radius:50px;white-space:nowrap">${t}</span></div>`;
const stabilo=c=>`background:linear-gradient(transparent 56%,${c} 56%)`,KN=stabilo('#FFD23F'),HL=stabilo('#a9e2bf'),MR=stabilo('#ffb3ac');
const penuh=(f,kb)=>`<div class="frame full">${img(f,kb)}</div>`;
const kartu=(isi,h=800)=>`<div class="card" style="left:60px;top:440px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:110px;width:856px;font-weight:700;font-size:54px;line-height:1.32">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const kirim=(t,s,a)=>{const n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''};
const Q1='Sambungkan potongan foto ini jadi satu foto utuh.',Q2='Bagian yang hilang biarkan kosong,',Q3a='jangan ditebak,',Q3b='jangan ubah wajah.';
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai.<br>Edit foto khusus 18 tahun ke atas</div>';
/* letak enam potongan di foto utuh (964 x 1264) */
const PTG={P00:[0,0,491,642],P01:[0,576,472,409],P02:[0,924,492,340],P10:[434,0,530,626],P11:[432,576,532,372],P12:[454,912,510,352]};
const SK=.62,OX=241,OY=455;
const ptg=(n,x='')=>{const [a,b,w,h]=PTG[n];return `<img class="abs pt" data-n="${n}" src="${A+n}.png" style="left:${OX+a*SK}px;top:${OY+b*SK}px;width:${w*SK}px;height:${h*SK}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.35))" ${x}>`};
const kain=`<div class="frame full"><img src="${A}KAIN.jpg"></div>`;
const jatuh=(s,n,t,a,dx,r)=>{const q=clamp((t-a)/.34),e=E3.out(q),el=s.el.querySelector(`[data-n="${n}"]`);el.style.transform=`translate(${dx*(1-e)}px,${-900*(1-e)}px) rotate(${r*(1-e)}deg)`;el.style.opacity=q>0?1:0};
const BOLONG=`<svg class="abs bolong" style="left:0;top:0;z-index:8" width="1080" height="1920"><rect x="${OX+6}" y="${OY+6}" width="270" height="350" rx="14" fill="rgba(255,255,255,.35)" stroke="#E6332D" stroke-width="9" stroke-dasharray="26 18"/><text x="${OX+141}" y="${OY+250}" text-anchor="middle" font-family="Anton" font-size="210" fill="#E6332D">?</text></svg>`;
const hasil=(f,y=440,w=860)=>`<div class="frame full" style="filter:blur(36px);transform:scale(1.15)"><img src="${A+f}"></div><div class="abs" style="left:${(1080-w)/2}px;top:${y}px;width:${w}px;border-radius:22px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.5);z-index:6"><img src="${A+f}" style="display:block;width:100%"></div>`;
const H1K='.5 .5 1.0';
const AWAL=`${geser('H1S.jpg',H1K+' .42 .5 1.13',130)}${TAG}${judul(st('c','Siapa yang',106)+st('r','nyobek?!',158))}`;
window.EP={scenes:[
{id:'f1',start:'0',html:`${AWAL}${SERI}`,capY:1540},
{id:'f2',start:'@ibu',html:`${penuh('H2.jpg','.5 .5 1.0 .58 .5 1.2')}${TAG}
 ${judul(st('y','Ibu sendiri',150,'data-i="@ibu" data-a="stamp" data-r="-1"')+st('c','waktu lagi marahan',92,'data-i="@waktu"'))}`,capY:1500},
{id:'f3',start:'@rani',html:`${geser('H3S.jpg','.5 .5 1.0 .7 .6 1.3',60)}${TAG}
 ${judul(st('k','Kaleng biskuit',120,'data-i="@kaleng" data-o="@isinya"'))}${judul(st('y','Isinya bukan biskuit',104,'data-i="@isinya" data-a="stamp" data-r="-1"'))}`,capY:1560},
{id:'f4',start:'@sobek',html:`${kain}<div class="tag">foto contoh, tokoh AI</div>
 ${judul(st('c','Sobek jadi 6',118,'data-i="@enam" data-o="@satu"'))}${judul(st('r','1 potong hilang',118,'data-i="@satu" data-a="stamp" data-r="-1"'))}
 ${['P01','P02','P10','P11','P12'].map(n=>ptg(n)).join('')}<div data-i="@hilang" data-a="pop" style="position:absolute;inset:0;transform-origin:${OX+140}px ${OY+180}px">${BOLONG}</div>
 <div class="abs" style="left:0;right:0;top:1290px"></div>`,capY:1330,
 update(t,s){[['P10',0,300,40],['P01',.16,-300,-50],['P12',.34,260,30],['P02',.5,-220,-30],['P11',.68,120,60]].forEach(([n,d,dx,r])=>jatuh(s,n,t,s.t0+.05+d,dx,r));const b=s.el.querySelector('.bolong');b.style.opacity=.75+.25*Math.sin(t*9)}},
{id:'f5',start:'@potongannya',html:`${penuh('H4S.jpg','.62 .7 1.5 .62 .74 1.65')}${TAG}
 ${judul(st('g','1. Jejerin di kain polos',92,'data-i="@dijejerin" data-o="@difoto"'))}${judul(st('y','2. Foto dari atas',118,'data-i="@difoto" data-a="stamp" data-r="-1"'))}`,capY:1580},
{id:'f6',start:'@terus',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('g','3. Kirim ke Gemini',112,'data-i="s" data-o="@ketik"'))}${judul(st('k','Ketik ini',124,'data-i="@ketik"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<div style="width:330px;height:396px;border-radius:26px;overflow:hidden;position:relative;border:3px solid var(--line)" data-i="@dikirim" data-a="pop"><img src="${A}SOBEK.jpg" style="position:absolute;width:330px;left:-3px;top:-10px"></div><div style="margin-top:26px"><span data-type data-t0="@sambungkan" data-t1="@utuh>">${Q1}</span></div>`)}</div>${KECIL}`,
 update(t,s){kirim(t,s,at('@utuh>',s)+.02)}},
{id:'f8',start:'@jadi#2',html:`${hasil('R1.jpg')}<div class="tag">diedit AI, foto contoh</div>
 ${judul(st('g','Mulus banget',130,'data-i="@mulus" data-a="stamp" data-r="-1"'))}`,capY:1535},
{id:'f9',start:'@tapi',html:`${penuh('H5.jpg','.5 .5 1.0 .55 .46 1.35')}${TAG}
 ${judul(st('r','Ini siapa?!',160,'data-i="@ini" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f10',start:'@soalnya',html:`${geser('R1.jpg','.36 .36 1.0 .3 .3 1.2',300)}<div class="tag">diedit AI, foto contoh</div>
 ${judul(st('k','Yang hilang',112,'data-i="@bagian"')+st('r','ditebak AI',150,'data-i="@ditebak" data-a="stamp" data-r="-1"'))}
 <svg class="abs" style="left:0;top:0;z-index:12" width="1080" height="1920"><ellipse class="lk" data-draw data-t0="@hilang" data-dd=".5" cx="420" cy="950" rx="215" ry="270" fill="none" stroke="#FFD23F" stroke-width="16" stroke-linecap="round"/></svg>`,capY:1500},
{id:'f11',start:'@makanya',bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('g','Tambahin ini',130,'data-i="@tambahin" data-a="stamp" data-r="-1"'))}
 ${kartu(`<span style="color:#8b8a84">${Q1}</span> <span style="${KN}" data-type data-t0="@bagian" data-t1="@kosong>">${Q2}</span>`)}${KECIL}`},
{id:'f12',start:'@jangan',lead:.03,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('r','Jangan ditebak',130,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`<span style="color:#8b8a84">${Q1}</span> <span style="${KN}">${Q2}</span> <span style="${KN}" data-type data-t0="@jangan" data-t1="@ditebak>">${Q3a}</span> <span data-type data-t0="@dan" data-t1="@dan>">dan</span> <span style="${KN}" data-type data-t0="@jangan#2" data-t1="@wajah>-0.1">${Q3b}</span>`)}${KECIL}`,
 update(t,s){kirim(t,s,at('@wajah>',s)-.05)}},
{id:'f13',start:'@sekarang',html:`${hasil('R2.jpg')}<div class="tag">diedit AI, foto contoh</div>
 ${judul(st('g','Nyambung',140,'data-i="@nyambung" data-a="stamp" data-r="-1" data-o="@cuma"'))}${judul(st('y','Yang hilang tetap kosong',92,'data-i="@cuma"'))}
 <svg class="abs" style="left:0;top:0;z-index:12" width="1080" height="1920"><rect data-i="@bolong" data-a="fade" x="232" y="560" width="300" height="380" rx="18" fill="none" stroke="#FFD23F" stroke-width="12" stroke-dasharray="30 20"/></svg>`,capY:1535},
{id:'f14',start:'@bapak',html:`${penuh('H6.jpg','.5 .55 1.05 .46 .62 1.75').replace('data-kb','data-ke="io" data-kb')}${TAG}`,capY:1560},
{id:'f15',start:'@potongan',html:`${penuh('H7S.jpg','.45 .58 1.0 .48 .6 1.16')}${TAG}
 ${judul(st('y','32 tahun',170,'data-i="@tiga" data-a="stamp" data-r="-2"')+st('c','di dompet Bapak',104,'data-i="@dua"'))}`,capY:1580},
{id:'f16',start:'@ditaruh',html:`${kain}<div class="tag">foto contoh, tokoh AI</div>
 <div class="abs" style="inset:0" data-o="@lengkap+0.1">${['P01','P02','P10','P11','P12','P00'].map(n=>ptg(n)).join('')}</div>
 <div class="abs kilat" style="inset:0;background:#fff;opacity:0;z-index:30"></div>
 <div class="abs" style="left:${OX}px;top:${OY}px;width:${964*SK}px;z-index:5;box-shadow:0 18px 50px rgba(0,0,0,.4)" data-i="@lengkap" data-a="fade" data-d=".15"><img src="${A}F1.jpg" style="display:block;width:100%"></div>
 ${judul(st('g','Lengkap!',160,'data-i="@lengkap" data-a="stamp" data-r="-2"'))}`,capY:1330,
 update(t,s){jatuh(s,'P00',t,s.t0+.05,-260,-40);const k=t-at('@difoto',s);s.el.querySelector('.kilat').style.opacity=k>0&&k<.28?.85*(1-k/.28):0}},
{id:'f17',start:'@menurutku',html:`${penuh('H8S.jpg','.5 .5 1.0 .6 .6 1.2')}${TAG}
 ${judul(st('g','Mending bolong',120,'data-i="@mending" data-a="stamp"')+st('r','daripada dikarang',110,'data-i="@daripada" data-a="stamp" data-r="-1"'))}`,capY:1580},
{id:'f18',start:'@simpan',html:`${geser('H5.jpg','.5 .5 1.0 .5 .5 1.06',300)}${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:28px 44px 40px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-weight:700;font-size:34px;color:#77756d">foto potongannya dari atas, ketik di Gemini:</div><div style="font-weight:800;font-size:54px;line-height:1.28;margin-top:6px">${Q1} <span style="${KN}">${Q2} ${Q3a}</span> dan <span style="${KN}">${Q3b}</span></div></div>
 <div class="abs" style="left:0;right:0;top:1660px;text-align:center;z-index:30" data-i="@perintahnya" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:56px;padding:12px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1540},
{id:'f19',start:'@siapa',html:`${geser('H9.jpg','.5 .5 1.0 .5 .42 1.16',130)}${TAG}
 ${judul(st('y','Siapa tahu ada juga',104,'data-i="s"'))}
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${AWAL.replace(' .42 .5 1.13',' '+H1K)}${SERI.replace('data-o="3"','')}</div>`,capY:1540}
]};
