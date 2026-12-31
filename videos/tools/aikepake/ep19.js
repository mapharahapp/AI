/* Episode 19: Buruan, Bay! Videonya Hilang 1 Januari! (janji cuan kartun anak AI vs syarat YouTube baru) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
const tengah=(y,t,a,bg='var(--ink)',fs=54,c='#fff',an='pop')=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:22" data-i="${a}" data-a="${an}"><span style="display:inline-block;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 36px 18px;border-radius:50px;white-space:nowrap">${t}</span></div>`;
const KN='background:linear-gradient(transparent 58%,#FFD23F 58%)',HL='background:linear-gradient(transparent 58%,#a9e2bf 58%)';
/* HP besar berisi video contoh */
const hp=(x,y,w,h,isi,atr='')=>`<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:var(--ink);border-radius:56px;padding:16px;box-shadow:0 26px 60px rgba(23,24,28,.32)" ${atr}><div style="position:relative;width:${w-32}px;height:${h-32}px;border-radius:42px;overflow:hidden">${isi}</div></div>`;
const lompat=(t,s,v=2.6,h=70)=>s.el.querySelectorAll('.lompat').forEach((n,i)=>{const p=(t*v+i*.2)%1,y=Math.sin(p*Math.PI);n.style.transform=`translateY(${-h*y}px) scale(${1+.05*(y<.15?1:0)},${1-.07*(y<.15?1:0)})`});
const HILANG=(a,b)=>`<div style="position:absolute;left:0;right:0;top:44px;text-align:center;font-family:Anton;text-transform:uppercase;line-height:1.05;white-space:nowrap"><div style="background:#E6332D;color:#fff;font-size:${a}px;padding:8px 0 16px">Video ini hilang</div><div style="background:#FFD23F;color:#17181C;font-size:${b}px;padding:6px 0 16px">1 Januari 2027</div></div>`;
/* lembar kalender */
const lembar=(x,y,bl,tg,atr)=>`<div class="abs" style="left:${x}px;top:${y}px;width:520px;height:560px;background:#fff;border-radius:26px;overflow:hidden;box-shadow:0 18px 50px rgba(23,24,28,.25);text-align:center;font-family:Anton;line-height:1" ${atr}><div style="background:var(--red);color:#fff;font-size:84px;padding:22px 0 30px">${bl}</div><div style="font-size:330px;color:var(--ink);margin-top:20px">${tg}</div></div>`;
const kartu=(isi,h=800)=>`<div class="card" style="left:60px;top:440px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:110px;width:866px;font-weight:700;font-size:48px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const Q1='Ada video janjiin uang dari YouTube, modalnya kartun anak buatan AI.',Q2='Jangan setuju dulu.',Q3='Cek syarat uang iklan YouTube terbaru, termasuk yang berubah 2027.',Q4='Sebut tanggal dan tautannya,',Q5='terus kasih tahu apa yang biasanya nggak disebut di video kayak gitu.';
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>';
const DUIT=Array.from({length:16},(_,i)=>`<g class="koin" data-n="${i}"><circle r="44" fill="#FFD23F" stroke="#17181C" stroke-width="7"/><text y="17" text-anchor="middle" font-family="Anton" font-size="46" fill="#17181C">Rp</text></g>`).join('');
/* jawaban Gemini, dipendekkan */
const jawab=(y,kpl,bg,isi,a,ic)=>`<div class="abs" style="left:60px;top:${y}px;width:960px;background:#fff;border-radius:36px;box-shadow:0 10px 34px rgba(23,24,28,.16);overflow:hidden" data-i="${a}" data-a="up"><div style="background:${bg};color:#fff;font-weight:800;font-size:46px;padding:14px 40px 20px">${kpl}</div><div style="font-weight:600;font-size:50px;line-height:1.28;padding:22px 150px 32px 40px;color:var(--ink)">${isi}</div><div class="abs" style="right:32px;bottom:42px">${ic}</div></div>`;
const H1A='.4 .42 1.06';
const AWAL=`${geser('H1.jpg',H1A+' .36 .4 1.16',150)}${TAG}${judul(st('r','Video ini hilang',104)+st('y','1 Januari!',150))}`;
window.EP={scenes:[
{id:'f1',start:'0',html:`${AWAL}${SERI}`,capY:1420},
{id:'f2',start:'@bayu',html:`${geser('H2.jpg','.5 .5 1.0 .47 .66 1.24',90)}${TAG}
 ${judul(st('c','Jumat',132,'data-i="@pak"')+st('r','1 Januari 2027',150,'data-i="@ini" data-a="stamp" data-r="-2"'))}`,capY:1580},
{id:'f3',start:'@videonya',bg:'cream',html:`${tag('contoh, digambar ulang')}
 ${hp(270,300,540,960,videoBebek(508,928,HILANG(74,78)),'data-i="s" data-a="up" data-d=".25"')}
 <div class="title" style="top:830px;z-index:24"><span class="st g" style="font-size:190px" data-i="@masih" data-a="stamp" data-r="-6">Masih ada</span></div>`,update(t,s){lompat(t,s)}},
{id:'f4',start:'@isinya',bg:'cream',html:`${tag('contoh, digambar sendiri')}
 ${judul(st('k','1. Bikin kartun anak',104,'data-i="s"')+st('y','pakai AI',132,'data-i="@pakai" data-a="stamp"'))}
 <div class="abs" style="left:90px;top:600px;border-radius:40px;overflow:hidden;box-shadow:0 18px 50px rgba(23,24,28,.25)" data-i="s" data-a="up">${videoBebek(900,650,'',.52)}</div>`,update(t,s){lompat(t,s,2.6,60)}},
{id:'f5',start:'@unggah',html:`${geser('H3.jpg','.5 .5 1.0 .5 .46 1.08',90)}${TAG}
 ${judul(st('k','2. Unggah',118,'data-i="s"')+st('y','3. Tinggal nunggu uang',96,'data-i="@tinggal" data-a="stamp" data-r="-1"'))}${svg(DUIT)}`,capY:1500,
 update(t,s){const a=at('@tinggal',s);s.el.querySelectorAll('.koin').forEach((n,i)=>{const q=(t-a-(i*.37%1)*.55)/1.15,x=70+(i*397)%940;n.setAttribute('transform',`translate(${x} ${600+clamp(q)*1250}) rotate(${(i*47+t*160)%360}) scale(${.75+(i%4)*.16})`);n.style.opacity=q>0&&q<1?1:0})}},
{id:'f6',start:'@satu',bg:'dark',html:`${tag('tampilan digambar ulang')}
 ${judul(st('c','Satu video aja',118,'data-i="s"'))}
 <div class="abs" style="left:240px;top:460px;border-radius:36px;overflow:hidden" data-i="s" data-a="pop">${videoBebek(600,340,'',.4)}<svg style="position:absolute;left:235px;top:105px" width="130" height="130" viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="rgba(23,24,28,.82)"/><path d="M18 14l17 10-17 10z" fill="#fff"/></svg></div>
 <div class="abs" style="left:0;right:0;top:985px;text-align:center;font-family:Anton;font-size:215px;line-height:1.05;color:var(--yellow);white-space:nowrap" data-i="@video" data-a="fade"><span data-count="0|4.2|1," data-c0="@video" data-c1="@juta"></span> juta</div>
 <div class="abs" style="left:0;right:0;top:1212px;text-align:center;font-weight:700;font-size:44px;color:#b9b4a7" data-i="@ditonton" data-a="fade">tayangan · vidIQ, 31 Des 2026</div>`,capY:1330,update(t,s){lompat(t,s,2.6,24)}},
{id:'f7',start:'@yang',bg:'cream',html:`${tag('kalender contoh')}
 ${judul(st('r','Yang nggak disebut',118,'data-i="s" data-a="stamp" data-r="-1" data-o="@syarat"'))}
 ${judul(st('r','Syaratnya 2x lipat',124,'data-i="@syarat" data-a="stamp" data-r="-1"'))}
 ${lembar(280,560,'Februari 2027','1','')}<div class="jatuh" style="position:absolute;inset:0;transform-origin:30% 30%">${lembar(280,560,'Januari 2027','1','')}</div>
 ${tengah(1155,'mulai 1 Februari 2027','@februari','var(--ink)',56)}`,
 update(t,s){const q=clamp((t-at('@mulai',s))/.75),e=q*q;const n=s.el.querySelector('.jatuh');n.style.transform=`translate(${e*260}px,${e*1500}px) rotate(${q*38}deg)`;n.style.opacity=q<1?1:0}},
{id:'f8',start:'@buat',bg:'cream',html:`${tag('skema, angka dari YouTube')}
 ${judul(st('k','Channel baru wajib',112,'data-i="s"'))}
 <div class="abs" style="left:90px;right:90px;top:1118px;height:8px;background:var(--ink)"></div>
 <div class="abs b1" style="left:150px;bottom:802px;width:330px;background:#c9c0ac;border-radius:20px 20px 0 0"></div><div class="abs b2" style="left:600px;bottom:802px;width:330px;background:var(--red);border-radius:20px 20px 0 0"></div>
 <div class="abs" style="left:100px;top:705px;width:430px;text-align:center;font-family:Anton;font-size:118px;line-height:1" data-i="@4000" data-a="pop">4.000<div style="font-size:50px">jam tonton</div></div>
 <div class="abs" style="left:550px;top:432px;width:430px;text-align:center;font-family:Anton;font-size:140px;line-height:1;color:var(--red)" data-i="@8000" data-a="stamp" data-r="-2">8.000<div style="font-size:50px;color:var(--ink)">jam tonton</div></div>
 <div class="abs" style="left:100px;top:1138px;width:430px;text-align:center;font-weight:700;font-size:38px;color:#5d5b54" data-i="@dari" data-a="fade">sampai 31 Jan 2027</div><div class="abs" style="left:550px;top:1138px;width:430px;text-align:center;font-weight:800;font-size:38px" data-i="@jadi" data-a="fade">mulai 1 Feb 2027</div>
 <div class="abs" style="left:0;right:0;top:1204px;text-align:center" data-i="@plus" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:50px;padding:10px 34px 15px;border-radius:50px">+ 1.000 subscriber</span></div>
 <div class="src" style="top:1428px;font-size:32px" data-i="@setahun" data-a="fade">atau 20 juta tayangan Shorts per 90 hari.<br>Yang sudah gabung nggak kena. Sumber: YouTube</div>`,capY:1335,
 update(t,s){const a=E3.out(clamp((t-s.t0-.15)/.7)),b=E3.out(clamp((t-at('@jadi',s))/.7));s.el.querySelector('.b1').style.height=a*240+'px';s.el.querySelector('.b2').style.height=b*480+'px'}},
{id:'f10',start:'@kartun',bg:'cream',html:`${tag('contoh, digambar sendiri')}
 ${judul(st('k','Dicetak massal?',132,'data-i="s"'))}
 <div class="jalan" style="position:absolute;inset:0;z-index:5"></div>
 <div class="abs" style="left:0;right:0;top:1000px;height:64px;background:#3a3b40;z-index:6"></div>${svg('<g class="roda"></g>','style="z-index:7;left:0;top:0;position:absolute"')}
 <div class="abs" style="left:-40px;top:520px;width:360px;height:560px;background:#2E9BD6;border:8px solid var(--ink);border-radius:0 40px 40px 0;z-index:8"><div style="margin:70px 40px 0 80px;height:120px;background:#fff;border:7px solid var(--ink);border-radius:18px;font-family:Anton;font-size:62px;line-height:104px;text-align:center">templat</div><div style="margin:70px 0 0 220px;width:140px;height:210px;background:var(--ink);border-radius:20px 0 0 20px"></div></div>
 <div class="title" style="top:660px;z-index:24"><span class="st r" style="font-size:180px" data-i="@ditolak" data-a="stamp" data-r="-7">Bisa ditolak</span></div>
 ${tengah(1130,'kebijakan konten tidak autentik YouTube','@bisa','#fff',42,'var(--ink)','fade')}`,
 update(t,s){const j=s.el.querySelector('.jalan'),r=s.el.querySelector('.roda');if(!j.firstChild){j.innerHTML=[0,1,2,3,4,5].map(()=>`<div style="position:absolute;top:735px">${bebek(270)}</div>`).join('');r.innerHTML=[0,1,2,3,4,5,6,7,8,9].map(i=>`<g transform="translate(${60+i*110} 1032)"><g class="rd"><circle r="24" fill="#8b8a84" stroke="#17181C" stroke-width="6"/><path d="M-14 0h28" stroke="#17181C" stroke-width="6"/></g></g>`).join('')}
  const v=(t-s.t0)*330;[...j.children].forEach((n,i)=>{const x=60+((v+i*270)%1620);n.style.left=x-60+'px';n.style.opacity=x>150?1:0});r.querySelectorAll('.rd').forEach(n=>n.setAttribute('transform',`rotate(${v*1.8%360})`))}},
{id:'f11',start:'@jadi',html:`${geser('H4.jpg','.5 .5 1.0 .55 .6 1.16',0.01)}${TAG}
 ${judul(st('k','Sebelum ikut',118,'data-i="@sebelum"')+st('g','suruh AI ngebantah',118,'data-i="@suruh" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'f12',start:'@buka',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Buka Gemini, ketik ini',104,'data-i="s"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<span data-type data-t0="@ada" data-t1="@ai>">${Q1}</span>`)}</div>${KECIL}`},
{id:'f13',start:'@jangan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','Kunci: jangan setuju',108,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}" data-type data-t0="@jangan" data-t1="@dulu>">${Q2}</span> <span data-type data-t0="@cek" data-t1="@terbaru>">${Q3}</span>`)}${KECIL}`},
{id:'f14',start:'@sebut',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('g','Minta tanggal + tautan',98,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}">${Q2}</span> ${Q3} <span style="${HL}" data-type data-t0="@sebut" data-t1="@tautannya>">${Q4}</span> <span data-type data-t0="@terus" data-t1="@disebut">${Q5}</span>`)}${KECIL}`,
 update(t,s){const a=at('@disebut>',s)-.25,n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''}},
{id:'f15',start:'@nama',bg:'cream',html:`${tag('jawaban Gemini 31 Des 2026, dipendekkan')}
 ${judul(st('k','Tulis nama aplikasinya',98,'data-i="s"'))}
 ${jawab(440,'Pakai kata &ldquo;YouTube&rdquo;','var(--green)','berlaku <span style="'+HL+'">1 Februari 2027</span>, <span style="'+HL+'">8.000 jam tayang</span> (sebelumnya 4.000 jam)','@wajib-.1',ICON.ok(96))}
 ${jawab(850,'Tanpa kata &ldquo;YouTube&rdquo;','var(--red)','&ldquo;hoaks atau modus penipuan&rdquo;<div style="font-size:36px;color:#77756d;padding-top:8px">malah bahas bagi-bagi uang</div>','@tanpa-.1',ICON.no(96))}`},
{id:'f16',start:'@tautannya',html:`${geser('H5.jpg','.5 .5 1.0 .47 .66 1.3',60)}${TAG}
 ${judul(st('y','Buka tautannya',140,'data-i="@dibuka" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="left:0;right:0;top:480px;text-align:center;z-index:22" data-i="@ya" data-a="up"><span style="display:inline-block;background:#fff;color:var(--ink);font-weight:800;font-size:50px;padding:18px 36px 22px;border-radius:22px">support.google.com/youtube</span></div>`,capY:1500},
{id:'f17',start:'@bikin',html:`${geser('H6.jpg','.5 .5 1.0 .47 .5 1.22',40)}${TAG}
 ${judul(st('g','Bikin kartun: boleh',112,'data-i="@bikin" data-a="stamp"')+st('c','Tinggal nunggu',126,'data-i="@janji"'))}
 ${svg('<path data-draw data-t0="@nunggu" data-dd=".3" d="M205 505L875 462" fill="none" stroke="#E6332D" stroke-width="22" stroke-linecap="round"/>')}`,capY:1500},
{id:'f18',start:'@simpan',html:`${geser('H7.jpg','.5 .5 1.0 .5 .5 1.05',180)}${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:26px 42px 34px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-weight:700;font-size:34px;color:#77756d">ketik di Gemini:</div><div style="font-weight:800;font-size:42px;line-height:1.27;margin-top:4px">${Q1} <span style="${KN}">${Q2}</span> ${Q3} ${Q4} ${Q5}</div></div>
 <div class="abs" style="left:0;right:0;top:1660px;text-align:center;z-index:30" data-i="@perintahnya" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:56px;padding:12px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1500},
{id:'f19',start:'@soalnya',html:`${geser('H8.jpg','.45 .5 1.0 .42 .42 1.18',330,'data-ke="in"')}${TAG}
 ${judul(st('k','Sebentar lagi pasti',112,'data-i="@sebentar"')+st('y','ada yang bilang...',118,'data-i="@ada"'))}
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${AWAL.replace('.36 .4 1.16',H1A)}${SERI.replace('data-o="3"','')}</div>`,capY:1500,
 update(t,s){s.capY=t>=s.t1-.3?1420:1500}}
]};
