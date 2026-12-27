/* Episode 06: Notanya Sobek, Utang Lunas? (salin nota sobek, yang bolong ditulis TIDAK TERBACA) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const foto=(f,kb,x='')=>`<div class="frame full">${img(f,kb,x)}</div>${TAG}`;
/* nota contoh: bentuk dan isinya sama dengan nota06.html, gambar yang dipakai untuk uji di HP */
let sd=7;const RN=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
let kayu='';for(let i=0;i<9;i++){const x=i*120;kayu+=`<rect x="${x}" width="118" height="1920" fill="hsl(${24+RN()*6},${42+RN()*10}%,${31+RN()*7}%)"/>`;for(let j=0;j<16;j++){const a=x+RN()*115;kayu+=`<path d="M${a} 0 C ${a+RN()*14-7} 570, ${a+RN()*14-7} 1280, ${a+RN()*10-5} 1920" stroke="rgba(40,18,4,${.08+RN()*.16})" stroke-width="${1+RN()*2}" fill="none"/>`}}
const KAYU=`<svg class="abs" style="left:0;top:0" width="1080" height="1920"><rect width="1080" height="1920" fill="#8a5a34"/>${kayu}</svg>`;
const BRS=[['Kopi','6 gls','30.000'],['Gorengan','12 bj','18.000'],['Mi rebus','3','36.000'],['Es teh','5 gls','20.000'],['Nasi rames','4','72.000']];
let lembar='<div style="position:absolute;inset:0;background:#fbf6e6"></div>';for(let y=200;y<1100;y+=84)lembar+=`<div style="position:absolute;left:0;right:0;height:2px;background:#b9cfe0;top:${y+58}px"></div>`;
lembar+=`<div style="position:absolute;inset:0;font-family:Kalam;color:#1d3a86;font-size:44px"><div style="position:absolute;left:46px;top:38px;font:700 56px Kalam">Nota Utang Pak Yudi</div><div style="position:absolute;left:48px;top:118px;font-size:34px">Desember 2026</div>`;
BRS.forEach((r,i)=>{lembar+=`<div style="position:absolute;left:46px;right:46px;display:flex;top:${200+i*126}px;transform:rotate(${(RN()-.5)*1.1}deg)"><span style="flex:1">${r[0]}</span><span style="width:120px;text-align:center">${r[1]}</span><span style="width:180px;text-align:right">${r[2]}</span></div>`});
lembar+=`<div style="position:absolute;left:420px;right:40px;top:838px;height:4px;background:#1d3a86;transform:rotate(-.6deg)"></div><div style="position:absolute;left:46px;right:46px;display:flex;top:862px;font-weight:700;font-size:50px"><span style="flex:1">TOTAL</span><span style="width:120px"></span><span style="width:240px;text-align:right">176.000</span></div></div>`;
function jag(pts,step=16,amp=9){const o=[];for(let i=0;i<pts.length-1;i++){const[a,b]=pts[i],[c,d]=pts[i+1],L=Math.hypot(c-a,d-b),n=Math.max(1,Math.round(L/step));for(let k=0;k<n;k++){const t=k/n,j=k?((RN()-.5)*2*amp):0;o.push([a+(c-a)*t+(-(d-b)/L)*j,b+(d-b)*t+((c-a)/L)*j])}}o.push(pts[pts.length-1]);return o}
const v1=jag([[410,0],[380,180],[430,360],[395,548]]),hL=jag([[0,560],[200,538],[395,548]]),hR=jag([[395,548],[560,558],[780,540]]);
const lub=jag([[780,680],[560,672],[520,740],[555,815],[780,802]],13,8);
const v2=jag([[395,548],[430,760],[380,930],[415,1120]]);
const rev=a=>[...a].reverse(),poli=p=>p.map(a=>a[0].toFixed(1)+'px '+a[1].toFixed(1)+'px').join(',');
const POT=[{p:[[0,0],...v1,...rev(hL)],d:[-46,-30,-2.2]},{p:[...v1,...hR.slice(1),[780,0]],d:[44,-18,1.8]},{p:[...hL,...v2.slice(1),[0,1120]],d:[-38,34,1.4]},{p:[...hR,...lub,[780,1120],...rev(v2)],d:[46,46,-1.6]}];
const BAY='filter:drop-shadow(0 10px 12px rgba(30,12,0,.45))';
const nota=(k=1)=>POT.map((q,i)=>`<div class="abs pc" style="left:0;top:0;width:780px;height:1120px;${BAY};transform:translate(${q.d[0]*k}px,${q.d[1]*k}px) rotate(${q.d[2]*k}deg)"><div style="position:absolute;inset:0;clip-path:polygon(${poli(q.p)})">${lembar}</div></div>`).join('');
/* sobekan kelima: bagian yang hilang, bentuknya pas dengan lubangnya */
const SOBEK=`<div class="abs p5" style="left:0;top:0;width:780px;height:1120px;${BAY}"><div style="position:absolute;inset:0;clip-path:polygon(${poli(lub)})">${lembar}</div></div>`;
/* meja kayu dengan nota di atasnya. Z: skala akhir, titik yang dituju, lalu posisinya di layar */
const Z=[1.45,560,1094,540,820],ZT=`transform:translate(${Z[3]-Z[1]*Z[0]}px,${Z[4]-Z[2]*Z[0]}px) scale(${Z[0]})`;
const meja=(diNota='',gaya='',k=1)=>`<div class="abs zm" style="left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;${gaya}">${KAYU}<div class="abs" style="left:197px;top:440px;width:780px;height:1120px;transform:scale(.88);transform-origin:0 0">${nota(k)}${diNota}</div></div>`;
const tebak=x=>`<div class="abs" style="left:556px;top:698px;background:#fff;border-radius:12px;padding:0 14px;font-family:Plex;font-weight:700;font-size:58px;line-height:1.3;color:#E6332D;white-space:nowrap" ${x}</div>`;
const mini=`<div class="abs" style="right:48px;top:36px;width:190px;height:262px;border-radius:24px;overflow:hidden;background:#8a5a34"><div class="abs" style="left:10px;top:9px;width:780px;height:1120px;transform:scale(.218);transform-origin:0 0">${nota(1)}</div></div>`;
const kartu=(isi,bawah='')=>`<div class="card" style="left:60px;top:410px;width:960px;height:830px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:40px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>${mini}
 <div class="abs" style="left:52px;top:330px;width:860px;font-weight:700;font-size:52px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div>${bawah}</div>`;
const S1='Salin nota ini jadi daftar: nama barang, jumlah, harga, dan totalnya.';
/* jawaban Gemini dari uji 27 Des 2026, disalin apa adanya */
const JW=[['Kopi','Jumlah: 6 gls | Harga: 30.000','@kopi'],['Gorengan','Jumlah: 12 bj | Harga: 18.000','@gorengan'],['Mi rebus','Jumlah: 3 | Harga: 36.000','@mi'],['Es teh','Jumlah: 5 gls | Harga: 20.000','@es'],['Nasi rames','Jumlah: 4 | Harga: TIDAK TERBACA','e-.5'],['TOTAL','176.000','e-.4']];
const PITA=[...Array(16)].map((_,i)=>[(RN()-.5)*620,(RN()-.5)*700,(RN()-.5)*110]);
window.EP={scenes:[
{id:'n1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .5 .56 1.07')}
 <div class="title" style="top:300px"><span class="row"><span class="st k" style="font-size:108px">“Notanya sobek, Bu.</span></span></div>
 <div class="title" style="top:452px"><span class="st r" data-i="@berarti" data-a="stamp" data-r="-2" style="font-size:108px">Berarti lunas, ya?”</span></div>`,capY:1330},
{id:'n2',start:'@bu#2',html:`${foto('H2.jpg','.5 .52 1.0 .5 .6 1.12')}
 <div class="title" style="top:300px"><span class="row"><span class="st k" data-i="s" style="font-size:96px">Bu Tini nggak marah</span></span><span class="row"><span class="st y" data-i="@sobekannya" style="font-size:92px">Sobekannya dipungut</span></span></div>`,capY:1330},
{id:'n3',start:'@dijejer',html:`${meja('','',3.4)}<div class="tag">nota contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:80px">Dijejer, difoto dari atas</span></span></div>
 <svg class="abs" style="left:0;top:0;z-index:15" width="1080" height="1920" data-i="@terus" data-a="fade" data-d=".15"><path d="M120 520V420H220M860 420H960V520M960 1350V1450H860M220 1450H120V1350" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="abs kilat" style="inset:0;background:#fff;opacity:0;z-index:40"></div>`,
 update(t,s){const p=E3.out(clamp((t-s.t0)/(at('@meja',s)+.35-s.t0))),k=1+2.4*(1-p);s.el.querySelectorAll('.pc').forEach((n,i)=>{const d=POT[i].d;n.style.transform=`translate(${d[0]*k}px,${d[1]*k}px) rotate(${d[2]*k}deg)`});
  const f=t-at('@difoto',s)-.3;s.el.querySelector('.kilat').style.opacity=f>0?Math.max(0,.95-f/.3):0},capY:1480},
{id:'n4',start:'@lagi',html:`<div class="tag" style="background:rgba(255,255,255,.14)">ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:112px">Lagi rame:</span></span><span class="row"><span class="st c" data-i="@ai" style="font-size:84px">AI nyusun kertas sobek</span></span></div>
 <div class="abs" style="left:188px;top:620px;width:704px;height:600px">${PITA.map((_,i)=>`<div class="abs pt" style="left:${i*44}px;top:0;width:44.5px;height:600px;background:repeating-linear-gradient(to bottom,#fbf6e6 0,#fbf6e6 34px,#c2bbab 34px,#c2bbab 44px)"></div>`).join('')}</div>`,
 update(t,s){const p=E3.io(clamp((t-s.t0-.1)/(at('@sobek',s)+.2-s.t0-.1)));s.el.querySelectorAll('.pt').forEach((n,i)=>{const d=PITA[i],q=1-p;n.style.transform=`translate(${d[0]*q}px,${d[1]*q}px) rotate(${d[2]*q}deg)`})}},
{id:'n5',start:'@model',bg:'cream',html:`<div class="tag">dicek 27 Des 2026</div>
 <div class="card" style="left:60px;top:290px;width:960px;height:420px;padding:44px 52px" data-i="s" data-a="up" data-d=".2"><div style="font-weight:700;font-size:42px;color:#77756d">Model yang lagi heboh</div><div style="font-family:Anton;font-size:116px;line-height:1.1;margin-top:26px">GPT-6.3 Astra</div><div style="font-weight:600;font-size:38px;color:#55544e;margin-top:14px">untuk ChatGPT Plus ke atas</div>
 <div class="stamp" style="right:30px;top:22px;font-size:66px;border-width:10px;padding:8px 22px 12px" data-i="@berbayar" data-a="stamp" data-r="5">Berbayar</div></div>
 <div class="card" style="left:60px;top:780px;width:960px;height:420px;padding:44px 52px;border:8px solid var(--green)" data-i="@bu" data-a="up"><div style="font-weight:700;font-size:42px;color:#77756d">Yang dipakai Bu Tini</div><div style="font-family:Anton;font-size:116px;line-height:1.1;margin-top:26px">Gemini</div><div style="font-weight:600;font-size:38px;color:#55544e;margin-top:14px">bisa terima foto, ada batas pakainya</div>
 <div class="stamp" style="right:30px;top:22px;font-size:66px;border-width:10px;padding:8px 22px 12px;color:var(--green);border-color:var(--green)" data-i="@gratis" data-a="stamp" data-r="-5">Gratis</div></div>`},
{id:'n6',start:'@dia',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@dia#2" style="font-size:96px">Bukan minta disusun</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@dia#2" data-a="stamp" style="font-size:96px">Minta isinya disalin</span></span></div>
 ${kartu(`<span data-type data-t0="@dia#2" data-t1="@daftar>">${S1}</span>`,`<div class="abs" style="right:40px;bottom:32px" data-i="@daftar" data-a="pop">${ICON.send}</div>`)}`},
{id:'n7',start:'@tapi',html:`${meja(`<svg class="abs" style="left:0;top:0" width="780" height="1120"><path data-draw data-t0="@bolong" data-dd=".4" d="M520 700C560 640 760 640 790 720C810 800 720 850 640 846C540 842 480 780 530 690" fill="none" stroke="#E6332D" stroke-width="11" stroke-linecap="round"/></svg>`)}<div class="tag">nota contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@satu" data-o="@nah" style="font-size:92px">Satu angkanya bolong</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@nah" data-a="stamp" style="font-size:100px">Di sini bahayanya</span></span></div>`,
 update(t,s){const a=s.t0+.25,b=at('@bolong',s)+.5,p=E3.io(clamp((t-a)/(b-a))),z=1+(Z[0]-1)*p,X=Z[1]+(Z[3]-Z[1])*p,Y=Z[2]+(Z[4]-Z[2])*p;s.el.querySelector('.zm').style.transform=`translate(${X-Z[1]*z}px,${Y-Z[2]*z}px) scale(${z})`}},
{id:'n8',start:'@kalau',html:`${meja(tebak('data-i="@ai" data-a="pop"><span data-type data-t0="@ai" data-t1="@nebak>">60.000</span>'),ZT)}<div class="tag">contoh tebakan, bukan hasil uji</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">Kalau nggak dilarang</span></span><span class="row"><span class="st r" data-i="@ai" data-a="stamp" style="font-size:112px">AI bisa nebak</span></span></div>`},
{id:'n9',start:'@angkanya',html:`${meja(tebak('>60.000'),ZT)}<div class="tag">contoh tebakan, bukan hasil uji</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:108px">Angkanya rapi</span></span></div>
 <div class="stamp" style="left:70px;top:890px;font-size:124px" data-i="@karangan" data-a="stamp" data-r="-6">Karangan!</div>`},
{id:'n10',start:'@makanya',html:`${foto('H4.jpg','.5 .52 1.0 .46 .56 1.14')}
 <div class="title" style="top:300px"><span class="row"><span class="st k" data-i="s" style="font-size:100px">Bu Tini nambah</span></span><span class="row"><span class="st y" data-i="@satu" data-a="stamp" style="font-size:124px">1 kalimat</span></span></div>`,capY:1330},
{id:'n11',start:'@yang',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:96px">Tambah kalimat ini:</span></span></div>
 ${kartu(`${S1} <span style="background:#FFD23F;box-shadow:0 0 0 6px #FFD23F;border-radius:4px" data-type data-t0="@yang" data-t1="@ditebak>">Yang nggak kebaca, tulis TIDAK TERBACA. Jangan ditebak.</span>`,`<div class="abs" style="right:40px;bottom:32px" data-i="@ditebak" data-a="pop">${ICON.send}</div>`)}`},
{id:'n12',start:'@kopi',bg:'cream',html:`<div class="tag">jawaban Gemini 27 Des 2026, digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@kebaca" data-a="stamp" style="font-size:112px">4 baris kebaca</span></span></div>
 <div class="card" style="left:60px;top:440px;width:960px;padding:46px 44px 50px;border-radius:44px;border:3px solid var(--line)"><div style="font-weight:500;font-size:39px;line-height:1.3;color:#3a3a36">Berikut adalah salinan isi nota berdasarkan gambar:</div>
 ${JW.map(([a,b,w],i)=>`<div style="position:relative;padding-left:66px;margin-top:${i?30:40}px;font-size:39px;line-height:1.3;letter-spacing:-.3px" data-i="${w}" data-a="up" data-d=".2"><span class="abs" style="left:10px;top:13px;width:24px;height:24px;border:4px solid var(--ink);border-radius:50%"></span>${i<4?`<span class="abs" style="left:-2px;top:0" data-i="${w}+.25" data-a="pop">${ICON.ok(50)}</span>`:''}<b style="font-weight:800">${a}</b> — ${b}</div>`).join('')}</div>`},
{id:'n13',start:'@nasi',bg:'cream',html:`<div class="tag">jawaban Gemini 27 Des 2026, digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:108px">Nasi rames...</span></span></div>
 <div class="card" style="left:60px;top:440px;width:960px;height:560px;padding:56px 60px;border-radius:44px;border:3px solid var(--line)" data-i="s" data-a="up" data-d=".2"><div style="font-weight:800;font-size:84px">Nasi rames</div><div style="font-weight:600;font-size:68px;margin-top:20px">Jumlah: 4</div><div style="font-weight:600;font-size:68px;margin-top:14px">Harga:</div>
 <div style="margin-top:8px;font-weight:800;font-size:92px;white-space:nowrap"><span style="position:relative"><i class="abs" style="left:-10px;right:-10px;top:8%;bottom:2%;background:#FFD23F" data-i="@tidak" data-a="wipe" data-d=".3"></i><span style="position:relative">TIDAK TERBACA</span></span></div></div>
 <div class="title" style="top:1060px"><span class="row"><span class="st g" data-i="@terbaca" data-a="stamp" style="font-size:96px">Nggak ditebak!</span></span></div>`},
{id:'n14',start:'@tuh',html:`${geser('H3.jpg','.5 .5 1.0 .42 .7 1.25',-200,'data-k0="s+.4" data-k1="e-.55" data-ke="io"')}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="s" data-o="@nggak" style="font-size:112px">“Tuh kan, Bu.”</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@nggak" data-a="stamp" data-r="-2" style="font-size:96px">“Nggak ada buktinya!”</span></span></div>
 <svg class="abs" style="left:0;top:0;z-index:15" width="1080" height="1920"><path data-draw data-t0="e-.5" data-dd=".3" d="M360 1400C350 1290 470 1240 560 1262C660 1290 680 1420 600 1490C510 1550 380 1500 362 1390" fill="none" stroke="#FFD23F" stroke-width="14" stroke-linecap="round"/></svg>`,capY:1150},
{id:'n15',start:'@eits',html:`${foto('H4.jpg','.47 .55 1.2 .47 .52 1.3')}
 <div class="stamp" style="left:300px;top:290px;font-size:190px" data-i="s" data-a="stamp" data-d=".3" data-r="-5">Eits!</div>
 <div class="title" style="top:590px"><span class="row"><span class="st y" data-i="@totalnya" style="font-size:92px">Totalnya masih ada</span></span></div>`,capY:1330},
{id:'n16',start:'@176000',bg:'cream',html:`<div class="tag">hitungan dari nota contoh</div>
 <div class="card" style="left:60px;top:280px;width:960px;height:940px;padding:50px 56px;border-radius:44px">
 <div style="display:flex;justify-content:space-between;align-items:baseline" data-i="s" data-a="up" data-d=".2"><span style="font-weight:800;font-size:60px">Total</span><span style="font-family:Anton;font-size:136px;line-height:1">176.000</span></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:60px"><span style="font-weight:800;font-size:54px;white-space:nowrap" data-i="@dikurangi" data-a="fade">− yang kebaca</span><span style="font-family:Anton;font-size:136px;line-height:1;color:var(--red)" data-i="@104000" data-a="stamp">104.000</span></div>
 <div style="font-family:Plex;font-weight:700;font-size:36px;color:#77756d;margin-top:22px;text-align:right" data-i="@yang" data-a="fade">30.000 + 18.000 + 36.000 + 20.000</div>
 <div style="height:8px;background:var(--ink);margin-top:44px" data-i="@104000>" data-a="wipe"></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:44px" data-i="@104000>" data-a="fade"><span style="font-weight:800;font-size:60px">Sisanya</span><span style="font-family:Anton;font-size:190px;line-height:1;color:#b9b4a7">?</span></div></div>`},
{id:'n17',start:'@sisanya',html:`${meja(SOBEK,ZT)}<div class="tag">nota contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:124px">Sisanya 72.000</span></span></div>`,
 update(t,s){const a=at('@72000',s)-.25,p=E3.out(clamp((t-a)/.5)),q=1-p;const n=s.el.querySelector('.p5');n.style.transform=`translate(${260*q}px,${-520*q}px) rotate(${24*q}deg)`;n.style.opacity=t<a?0:1}},
{id:'n18',start:'@pak',html:`${geser('H3.jpg','.39 .82 1.8 .39 .86 2.05',-330)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">Pak Yudi pelan-pelan</span></span><span class="row"><span class="st y" data-i="@buka" style="font-size:92px">buka genggamannya</span></span></div>`,capY:1330},
{id:'n19',start:'@di',html:`${foto('H5t.jpg','.5 .6 1.05 .49 .655 1.5','data-k1="@72000" data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:96px">Di situ sobekannya</span></span><span class="row"><span class="st g" data-i="@72000" data-a="stamp" data-r="-2" style="font-size:124px">72.000. Cocok!</span></span></div>`,capY:1330},
{id:'n20',start:'@kirim',html:`${foto('H6.jpg','.5 .55 1.12 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:112px">Kirim ke teman</span></span><span class="row"><span class="st y" data-i="@yang" style="font-size:80px">yang utangnya nyangkut</span></span></div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@teman" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'n21',start:'@notanya',html:`${foto('H1.jpg','.5 .56 1.07 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:300px"><span class="row"><span class="st k" style="font-size:108px">“Notanya sobek, Bu...”</span></span></div>`,capY:1330}
]};
