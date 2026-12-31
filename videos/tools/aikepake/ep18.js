/* Episode 18: 40 Foto, Aku Nggak Ada Satu Pun! (memasukkan orang yang motoin ke foto rame-rame pakai Gemini) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const coret=(d,t0,c='#E6332D',w=18,dd=.3)=>svg(`<path data-draw data-t0="${t0}" data-dd="${dd}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`);
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
/* foto persegi berbingkai putih */
const cetak=(x,y,s,f,kb='.5 .5 1.0 .5 .5 1.0',atr='',xi='',b=14)=>`<div class="abs" style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;background:#fff;padding:${b}px;border-radius:${b*1.4}px;box-shadow:0 18px 50px rgba(23,24,28,.28);z-index:8" ${atr}><div class="frame" style="position:relative;width:${s-2*b}px;height:${s-2*b}px;border-radius:${b*.7}px">${img(f,kb,xi)}</div></div>`;
const pil=(x,y,t,a,bg='var(--ink)',fs=52,c='#fff')=>`<div class="abs" style="left:${x}px;top:${y}px;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 32px 18px;border-radius:50px;white-space:nowrap;z-index:22" data-i="${a}" data-a="pop">${t}</div>`;
const tengah=(y,t,a,bg='var(--ink)',fs=54,c='#fff')=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:22" data-i="${a}" data-a="pop"><span style="display:inline-block;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 36px 18px;border-radius:50px;white-space:nowrap">${t}</span></div>`;
/* bayangan orang yang hilang */
const ORANG=(x,y,s,a)=>`<svg class="abs" style="left:${x}px;top:${y}px;z-index:12" width="${s}" height="${s*1.5}" viewBox="0 0 60 90" data-i="${a}" data-a="fade"><path d="M4 88V62c0-12 9-19 18-21a16 16 0 1 1 16 0c9 2 18 9 18 21v26" fill="rgba(23,24,28,.72)" stroke="#FFD23F" stroke-width="5.5" stroke-dasharray="9 7" stroke-linecap="round"/></svg>`;
const HL='background:linear-gradient(transparent 58%,#a9e2bf 58%)',KN='background:linear-gradient(transparent 58%,#FFD23F 58%)';
const mini=(f,l,x='')=>`<div style="display:inline-block;position:relative;width:200px;height:200px;border-radius:26px;overflow:hidden;border:4px solid var(--line);margin-left:20px" ${x}><img src="${A+f}" style="width:192px;height:192px;display:block"><span style="position:absolute;left:0;bottom:0;background:var(--ink);color:#fff;font-weight:800;font-size:34px;padding:2px 16px 6px;border-radius:0 18px 0 0">${l}</span></div>`;
const kartu=(isi,h=800,x1='',x2='')=>`<div class="card" style="left:60px;top:440px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="right:44px;top:36px;white-space:nowrap">${mini('F1.jpg','1',x1)}${mini('F2.jpg','2',x2)}</div><div class="abs" style="left:52px;top:262px;width:866px;font-weight:700;font-size:58px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const P1='Masukkan orang di foto 2 ke foto 1, berdiri paling kanan.',P2='Jangan ubah',P2b=' wajah, baju, dan posisi orang lain.',P3='Samakan cahayanya.';
/* chat grup digambar ulang */
const grup=(isi)=>`<div class="abs" style="left:60px;right:60px;top:430px;height:140px;background:#fff;border-radius:40px 40px 0 0;border-bottom:4px solid var(--line)"><div class="abs" style="left:30px;top:20px;width:100px;height:100px;border-radius:50%;background:#b5542f;color:#fff;font-weight:800;font-size:54px;line-height:96px;text-align:center">K</div><div class="abs" style="left:160px;top:34px;font-weight:800;font-size:56px;white-space:nowrap">Keluarga</div></div><div class="abs" style="left:60px;right:60px;top:570px;height:680px;background:#e9e1cf;border-radius:0 0 40px 40px;overflow:hidden">${isi}</div>`;
const kiriman=(x,y,s,f,a,bg='#fff',teks='',kb='.5 .5 1.0 .5 .5 1.0')=>`<div class="abs" style="left:${x}px;top:${y}px;width:${s}px;background:${bg};padding:12px;border-radius:30px;box-shadow:0 8px 24px rgba(23,24,28,.14)" data-i="${a}" data-a="pop"><div class="frame" style="position:relative;width:${s-24}px;height:${s-24}px;border-radius:20px">${img(f,kb)}</div>${teks}</div>`;
const AWAL=judul(st('y','40 foto',210));
const H1A='.5 .42 1.14';
window.EP={scenes:[
{id:'e1',start:'0',html:`${foto('H1.jpg',H1A+' .42 .42 1.22')}${SERI}${AWAL}
 ${judul(st('r','Aku: 0',210,'data-i="@nggak" data-a="stamp" data-r="-2"'),524)}`,capY:1500},
{id:'e2',start:'@semalam',html:`${geser('H2.jpg','.5 .5 1.0 .56 .48 1.12',140)}${TAG}
 ${judul(st('c','Yang motoin:',124,'data-i="@motoin"')+st('y','Rani terus',168,'data-i="@rani" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'e3',start:'@kata',html:`${foto('H1.jpg','.6 .42 1.2 .74 .42 1.5','data-ke="out" data-k1="s+1.2"')}
 ${judul(st('c','&ldquo;Ya kan kamu',132,'data-i="@ya"')+st('c','yang megang HP&rdquo;',118,'data-i="@megang-.15"'))}`,capY:1500},
{id:'e4',start:'@tiap',bg:'cream',html:`${tag('gambar AI, ilustrasi')}
 ${judul(st('k','Tiap keluarga punya',104,'data-i="@tiap"'))}
 ${[[.5,.5,1],[.6,.46,1.12],[.55,.5,1.05],[.62,.48,1.16],[.5,.5,1.02],[.58,.44,1.1],[.55,.5,1.08],[.6,.5,1.14],[.5,.46,1]].map(([a,b,z],i)=>cetak(60+(i%3)*325,430+Math.floor(i/3)*275,310,'F1.jpg',`${a} ${b} ${z} ${a} ${b} ${z}`,`data-i="s+${(i*.07).toFixed(2)}" data-a="pop"`,'',10).replace(/height:310px/,'height:262px').replace(/height:290px/,'height:242px')).join('')}
 ${[0,1,2,3,4,5,6,7,8].map(i=>ORANG(256+(i%3)*325,512+Math.floor(i/3)*275,112,`@satu+${(i*.05).toFixed(2)}`)).join('')}`},
{id:'e5',start:'@paling',html:`${geser('H3.jpg','.5 .5 1.0 .5 .42 1.06',300)}${TAG}
 ${judul(st('g','Paling rajin motoin',112,'data-i="@rajin" data-o="@paling#2"'))}
 ${judul(st('r','Paling nggak ada',124,'data-i="@paling#2" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'e6',start:'@mau',html:`${foto('H4.jpg','.5 .5 1.02 .56 .68 1.35')}
 ${judul(st('c','Mau foto ulang?',124,'data-i="@ulang"')+st('r','Udah pulang',160,'data-i="@pulang" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'e7',start:'@nah',bg:'cream',html:`${tag('gambar AI, ilustrasi')}
 ${judul(st('g','Bisa ditolong AI',118,'data-i="@bisa" data-a="stamp" data-r="-1"'))}
 ${cetak(50,480,470,'F1.jpg',undefined,'data-i="s" data-a="left" data-d=".4"')}${cetak(560,480,470,'F2.jpg',undefined,'data-i="s+.1" data-a="right" data-d=".4"')}
 <div class="abs" style="left:480px;top:655px;width:120px;height:120px;border-radius:50%;background:var(--yellow);border:8px solid var(--ink);font-family:Anton;font-size:88px;line-height:88px;text-align:center;z-index:12" data-i="@bisa" data-a="pop">+</div>
 ${tengah(1030,'2 foto + 1 perintah','@ditolong','var(--ink)',72)}`},
{id:'e8',start:'@pilih',bg:'cream',html:`${tag('gambar AI, ilustrasi')}
 ${judul(st('k','Foto 1: rame-rame',112,'data-i="s" data-o="@sama"'))}${judul(st('y','Foto 2: kamu sendiri',108,'data-i="@sama" data-a="stamp"'))}
 ${cetak(130,430,820,'F1.jpg','.42 .5 1.0 .42 .46 1.08')}
 ${cetak(130,430,820,'F2.jpg','.42 .5 1.0 .4 .46 1.08','data-i="@sama" data-a="right" data-d=".4"').replace('z-index:8','z-index:10')}
 <div class="src" style="top:1440px;font-size:34px" data-i="@kamu" data-a="fade">nggak punya? foto sekarang, bajunya disamain</div>`},
{id:'e9',start:'@kirim',bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Kirim ke Gemini',118,'data-i="s"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu('<span style="color:#8b8a84">Tanya Gemini</span>',800,'data-i="@dua-duanya" data-a="pop"','data-i="@dua-duanya+.18" data-a="pop"')}</div>
 <div class="src" style="top:1440px;font-size:34px">gratis bisa, ada batas pakai, 18 tahun ke atas</div>`},
{id:'e10',start:'@masukkan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Ketik ini',118,'data-i="s"'))}
 ${kartu(`<span data-type data-t0="@masukkan" data-t1="@kanan>">${P1}</span>`)}
 <div class="src" style="top:1440px;font-size:34px">gratis bisa, ada batas pakai, 18 tahun ke atas</div>`},
{id:'e11',start:'@jangan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','Kunci: jangan ubah',112,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`${P1} <span style="${KN}" data-type data-t0="@jangan" data-t1="@ubah>">${P2}</span><span data-type data-t0="@wajah" data-t1="@lain>">${P2b}</span> <span style="${HL}" data-type data-t0="@samakan" data-t1="@cahayanya>">${P3}</span>`)}
 <div class="src" style="top:1440px;font-size:34px">gratis bisa, ada batas pakai, 18 tahun ke atas</div>`,
 update(t,s){const a=at('@cahayanya>',s),n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''}},
{id:'e12',start:'@dan#2',bg:'dark',html:`<div class="frame full" style="filter:blur(26px) brightness(.55)"><img src="${A}F1.jpg"></div>${tag('gambar AI · hasil perintah tadi')}
 ${judul(st('c','Sebelum',132,'data-i="s" data-o="@rani"'))}${judul(st('g','Rani ikut foto!',140,'data-i="@rani" data-a="stamp" data-r="-1"'))}
 ${cetak(60,440,960,'F1.jpg')}<div class="sesudah" style="position:absolute;inset:0;z-index:9">${cetak(60,440,960,'F3.jpg')}</div><i class="abs garis" style="top:440px;width:14px;height:960px;background:var(--yellow);z-index:15"></i>`,capY:1450,
 update(t,s){const a=at('@rani',s)-.1,q=E3.io(clamp((t-a)/.55)),x=1034-q*990;s.el.querySelector('.sesudah').style.clipPath=`inset(0 0 0 ${x}px)`;const g=s.el.querySelector('.garis');g.style.left=(x-7)+'px';g.style.opacity=q>0&&q<1?1:0}},
{id:'e13',start:'@tapi',html:`${foto('F3.jpg','.5 .5 1.0 .5 .5 1.05','',tag('gambar AI · hasil perintah tadi'))}
 ${judul(st('r','Tahan dulu',180,'data-i="@jangan" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'e14',start:'@hitung',bg:'cream',html:`${tag('gambar AI · hasil perintah tadi')}
 ${judul(st('k','1. Jumlah orang',118,'data-i="s" data-o="@cek"'))}${judul(st('k','2. Muka',118,'data-i="@cek" data-o="@lihat"'))}${judul(st('k','3. Jari',118,'data-i="@lihat"'))}
 <div class="abs" style="left:90px;top:420px;width:900px;height:840px;background:#fff;padding:14px;border-radius:20px;box-shadow:0 18px 50px rgba(23,24,28,.28);z-index:8"><div class="frame" style="position:relative;width:872px;height:812px;border-radius:10px"><img class="zum" src="${A}F3.jpg" style="width:872px;height:872px;object-fit:cover;transform-origin:0 0"></div></div>
 <div class="abs angka" style="inset:0;z-index:14">${[[.175,.2],[.31,.225],[.435,.175],[.755,.2]].map(([x,y],i)=>`<div class="abs" style="left:${104+x*872-46}px;top:${434+y*872-60}px;width:92px;height:92px;border-radius:50%;background:var(--yellow);border:7px solid var(--ink);font-family:Anton;font-size:56px;line-height:72px;text-align:center" data-i="@hitung+${(.1+i*.18).toFixed(2)}" data-a="pop">${i+1}</div>`).join('')}</div>`,
 update(t,s){const P=[[.5,.5,1],[.3,.32,2.05],[.39,.5,2.9]],a=at('@cek',s),b=at('@lihat',s),q=E3.io(clamp((t-a+.1)/.35)),r=E3.io(clamp((t-b+.1)/.35));
  const m=(i,j,k)=>P[i].map((v,n)=>v+(P[j][n]-v)*k),p=r>0?m(1,2,r):m(0,1,q),w=872,h=812,z=p[2];
  s.el.querySelector('.zum').style.transform=`translate(${clamp(w/2-p[0]*w*z,w-w*z,0)}px,${clamp(h/2-p[1]*w*z,h-w*z,0)}px) scale(${z})`;s.el.querySelector('.angka').style.opacity=1-clamp(q*3)}},
{id:'e15',start:'@ai',bg:'cream',html:`${tag('gambar AI, contoh')}
 ${judul(st('y','Bandingin mukanya',118,'data-i="@muka" data-a="stamp" data-r="-1"'))}
 ${cetak(50,470,480,'F1.jpg','.182 .355 3.6 .182 .355 3.6','data-i="s" data-a="left" data-d=".35"')}${cetak(550,470,480,'F3.jpg','.182 .355 3.6 .182 .355 3.6','data-i="s+.08" data-a="right" data-d=".35"')}
 ${pil(150,970,'Sebelum','s+.2')}${pil(650,970,'Sesudah','s+.3','var(--green)')}
 ${tengah(1120,'yang ini masih sama','@tanpa','#fff',54,'var(--ink)')}`},
{id:'e16',start:'@bohong',html:`${geser('H5.jpg','.5 .5 1.0 .47 .5 1.1',130)}${TAG}
 ${judul(st('c','Bohong nggak, sih?',118,'data-i="s" data-o="@kamu"'))}
 ${judul(st('g','Kamu memang',124,'data-i="@kamu" data-a="stamp"')+st('g','ada di sana',124,'data-i="@ada"'))}`,capY:1500},
{id:'e17',start:'@yang',html:`${foto('F3.jpg','.6 .5 1.0 .62 .5 1.0','',tag('contoh yang jangan ditiru'))}
 <img class="abs" src="${A}K_yudi.png" style="left:380px;top:690px;width:560px;z-index:9" data-i="@masukin" data-a="stamp" data-r="7">
 ${coret('M400 760L930 1330','@nggak+.1','#E6332D',34,.2)}${coret('M930 760L400 1330','@nggak+.28','#E6332D',34,.2)}
 ${judul(st('r','Yang nggak datang',118,'data-i="@orang"')+st('k','jangan ditempel',118,'data-i="@datang" data-a="stamp"'))}`,capY:1500},
{id:'e18',start:'@dan',bg:'cream',html:`${tag('contoh, digambar ulang')}
 ${judul(st('g','Bilang aja diedit',118,'data-i="@bilang" data-a="stamp" data-r="-1"'))}
 ${grup(kiriman(330,24,570,'F3.jpg','s','#d9f2dd','<div style="font-weight:700;font-size:40px;line-height:1.2;padding:12px 14px 8px">Aku nyusul masuk foto, diedit pakai AI</div>','.5 .3 1.0 .5 .3 1.0').replace('height:546px','height:470px'))}`},
{id:'e19',start:'@simpan',html:`${geser('H6.jpg','.5 .5 1.0 .5 .56 1.06',70)}${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:30px 44px 38px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.45)" data-i="s" data-a="up"><div style="font-weight:700;font-size:36px;color:#77756d">ke Gemini, kirim bareng 2 foto:</div><div style="font-weight:800;font-size:47px;line-height:1.28;margin-top:6px">${P1} <span style="${KN}">${P2}</span>${P2b} ${P3}</div></div>
 <div class="abs" style="left:0;right:0;top:1660px;text-align:center;z-index:30" data-i="@nanti" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:56px;padding:12px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1500},
{id:'e20',start:'@soalnya',bg:'cream',html:`${tag('contoh, digambar ulang')}
 ${judul(st('k','Grup keluargamu',118,'data-i="@grup"'))}
 ${grup(`${kiriman(30,24,290,'F1.jpg','s','#fff','','.42 .42 1.25 .42 .42 1.25')}${kiriman(340,24,290,'F1.jpg','s+.35','#fff','','.3 .4 1.7 .3 .4 1.7')}${kiriman(650,24,290,'F1.jpg','s+.7','#fff')}
 <div class="abs" style="left:30px;top:350px;background:#fff;border-radius:34px;border-top-left-radius:8px;padding:24px 36px 30px;font-weight:700;font-size:54px;white-space:nowrap" data-i="@keluargamu" data-a="pop">Fotonya bagus-bagus!</div>
 <div class="abs" style="left:30px;top:500px;background:var(--red);color:#fff;border-radius:34px;border-top-left-radius:8px;padding:26px 40px 34px;font-weight:800;font-size:62px;white-space:nowrap" data-i="@pasti" data-a="stamp">Rani mengetik<span class="titik">...</span></div>`)}
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${foto('H1.jpg',H1A+' '+H1A)}${SERI.replace('data-o="3"','')}${AWAL}</div>`,capY:1330,
 update(t,s){s.capY=t>=s.t1-.3?1500:1330;s.el.querySelector('.titik').textContent='.'.repeat(1+Math.floor(t*4)%3)}}
]};
