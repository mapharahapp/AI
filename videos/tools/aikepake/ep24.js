/* Episode 24: Bayar QRIS Kok Nambah Seribu, Bu?! (tanya AI pakai aturan terbaru + link resmi, lalu dibaca) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const RP='R<span style="text-transform:none">p</span>';
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="2.4">AI YANG KEPAKE</div>';
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
const tengah=(y,t,a,bg='var(--ink)',fs=54,c='#fff',an='pop')=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:22" data-i="${a}" data-a="${an}"><span style="display:inline-block;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 36px 18px;border-radius:50px;white-space:nowrap">${t}</span></div>`;
const stabilo=c=>`background:linear-gradient(transparent 56%,${c} 56%)`,KN=stabilo('#FFD23F'),HL=stabilo('#a9e2bf');
const penuh=(f,kb,x='')=>`<div class="frame full">${img(f,kb,x)}</div>`;
const kartu=(isi,h=720)=>`<div class="card" style="left:60px;top:440px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:110px;width:856px;font-weight:700;font-size:56px;line-height:1.32">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const kirim=(t,s,a)=>{const n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''};
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>';
const Q1='Pedagang boleh nambahin biaya QRIS ke pembeli nggak?',Q2='Pakai aturan terbaru, sebut berlaku sejak kapan,',Q3='dan kasih link resmi Bank Indonesia.';
/* tabel digambar ulang dari halaman MDR QRIS Bank Indonesia */
const baris=(y,a,b,nyala,x='')=>`<div class="abs" style="left:36px;top:${y}px;width:888px;height:230px;border-radius:30px;background:${nyala?'#d9f2dd':'#f3efe6'};border:6px solid ${nyala?'#1E9E5A':'transparent'};opacity:${nyala?1:.55}" ${x}><div class="abs" style="left:34px;top:34px;font-weight:800;font-size:54px;line-height:1.1">${a}</div><div class="abs" style="left:34px;top:112px;font-weight:600;font-size:48px;color:#55544e;white-space:nowrap">sampai ${b}</div><div class="abs" style="right:34px;top:22px;font-family:Anton;font-size:140px;line-height:1.1;color:${nyala?'#1E9E5A':'#8b8a84'}">0%</div></div>`;
const tabel=(n1,n2)=>`<div class="card" style="left:60px;top:440px;width:960px;height:770px;border-radius:44px;overflow:hidden"><div style="height:112px;background:#17181C;display:flex;align-items:center;padding:0 40px;gap:22px"><svg width="40" height="48" viewBox="0 0 40 48"><rect x="3" y="20" width="34" height="26" rx="5" fill="#FFD23F"/><path d="M11 20v-6a9 9 0 0 1 18 0v6" fill="none" stroke="#FFD23F" stroke-width="5"/></svg><span style="color:#fff;font-weight:700;font-size:50px">bi.go.id</span></div><div style="font-weight:800;font-size:46px;padding:22px 40px 0">Potongan QRIS (MDR) buat pedagang</div>${baris(216,'Semua pedagang*','Rp100.000',n1)}${baris(466,'Usaha mikro','Rp500.000',n2)}</div>`;
const BI='<div class="src" style="top:1440px;font-size:33px">*kategori reguler. Bank Indonesia, MDR QRIS, berlaku 1 Oktober 2026</div>';
/* kalender Oktober 2026: tanggal 1 jatuh hari Kamis */
const KALENDER=`<div class="card" style="left:60px;top:450px;width:440px;height:560px;border-radius:36px;overflow:hidden;text-align:center" data-i="s" data-a="up"><div style="background:var(--red);color:#fff;font-family:Anton;font-size:64px;line-height:1;padding:22px 0 28px">OKTOBER</div><div style="font-family:Anton;font-size:280px;line-height:1.1;margin-top:4px">1</div><div style="font-weight:700;font-size:46px;color:#77756d">2026</div></div>`;
const aturan=(x,k,bg,isi,t,i)=>`<div class="abs ${k}" style="left:540px;top:${x}px;width:480px;height:266px;border-radius:30px;background:${bg};border:6px solid var(--ink);padding:30px 34px" data-i="${i}" data-a="right"><div style="font-family:Anton;font-size:76px;line-height:1">${t}</div><div style="font-weight:700;font-size:40px;line-height:1.25;margin-top:20px">${isi}</div></div>`;
const AWAL=kb=>`${penuh('H1S.jpg',kb)}<div class="tag">contoh, gambar AI</div>${judul(st('r','Bayar QRIS nambah?!',104))}`;
window.EP={scenes:[
{id:'f1',start:'0',html:`${AWAL('.6 .57 1.28 .6 .55 1.44')}${SERI}`,capY:1500},
{id:'f2',start:'@es',html:`${geser('H2.jpg','.5 .5 1.0 .45 .6 1.1',-190)}${TAG}
 ${judul(st('k','Es teh',88,'data-i="s"'))}
 ${judul(`<span class="st c" style="font-size:180px" data-i="@lima-0.1" data-a="stamp" data-o="@enam-0.05">${RP}5.000</span>`,412)}${judul(`<span class="st r" style="font-size:190px" data-i="@enam" data-a="stamp" data-r="-3">${RP}6.000</span>`,404)}`,capY:1500},
{id:'f3',start:'@kata',html:`${geser('H2.jpg','.45 .55 1.1 .72 .5 1.9',-190,'data-ke="io" data-k1="@dipotong"')}${TAG}
 <div class="abs" style="left:60px;top:290px;width:960px;background:#fff;border-radius:50px;padding:30px 40px 42px;text-align:center;font-weight:800;font-size:84px;line-height:1.15;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.35)" data-i="@kan" data-a="pop">Kan dipotong bank, Nad!<svg class="abs" style="left:640px;bottom:-66px" width="90" height="70"><path d="M0 0h80L60 66z" fill="#fff"/></svg></div>`,capY:1500},
{id:'f4',start:'@nadia',html:`${penuh('H3.jpg','.5 .5 1.0 .48 .46 1.2')}${TAG}
 ${judul(st('k','Nggak usah debat',104,'data-i="@males"')+st('y','Tanya dulu',156,'data-i="@tanya" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f5',start:'@pedagang',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Ketik di Gemini',112,'data-i="s"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up" data-d=".2">${kartu(`<span style="font-size:68px" data-type data-t0="@pedagang" data-t1="@nggak>-0.25">${Q1}</span>`)}</div>${KECIL}`,
 update(t,s){kirim(t,s,at('@nggak>',s)-.22)}},
{id:'f6',start:'@jawabannya',bg:'cream',html:`${tag('contoh jawaban, bisa beda di HP kamu')}
 ${judul(st('g','Nggak boleh',150,'data-i="@nggak" data-a="stamp" data-r="-1"'))}
 <div class="card jb" style="left:60px;top:490px;width:960px;height:690px;border-radius:44px;border:3px solid var(--line);padding:38px 52px"><div style="font-weight:700;font-size:40px;color:#77756d">Gemini</div><div style="font-weight:600;font-size:60px;line-height:1.36;margin-top:18px"><span style="${HL};font-weight:800">Nggak boleh.</span> Biaya layanan QRIS (MDR) ditanggung pedagang, dan dilarang dibebankan ke pembeli.</div></div>
 <div class="abs" style="left:0;right:0;top:800px;text-align:center;z-index:25" data-i="@jangan" data-a="stamp" data-r="-6"><span style="display:inline-block;font-family:Anton;text-transform:uppercase;color:var(--red);border:16px solid var(--red);background:rgba(244,239,228,.95);font-size:156px;line-height:1;padding:20px 44px 32px">Tunggu dulu</span></div>`,
 update(t,s){s.el.querySelector('.jb').style.filter=t>at('@jangan',s)+.1?'blur(5px)':''}},
{id:'f7',start:'@aturan',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('y','Aturannya baru berubah',92,'data-i="@baru" data-a="stamp" data-r="-1"'))}
 ${KALENDER}${aturan(450,'lama','#ddd7c9','sebelum Oktober','Aturan lama','s+.2')}${aturan(744,'anyar','#FFD23F','berlaku 1 Oktober','Aturan baru','@oktober')}
 ${tengah(1090,'AI bisa aja pakai yang lama','@ai','var(--red)',58)}
 <svg class="abs pn" style="left:0;top:0;z-index:23" width="1080" height="1920" data-i="@lama-0.2" data-a="pop"><path d="M556 482L1004 684M1004 482L556 684" stroke="#E6332D" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="src" style="top:1440px;font-size:34px">Bank Indonesia: berlaku 1 Oktober 2026</div>`,
 update(t,s){const k=.5+.5*Math.sin((t-s.t0)*6);s.el.querySelector('.anyar').style.boxShadow=`0 0 ${20+30*k}px rgba(255,180,0,.8)`}},
{id:'f8',start:'@makanya',bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Tambahin ini',124,'data-i="@tambahin" data-o="@pakai"'))}${judul(st('y','+ Aturan terbaru',124,'data-i="@pakai" data-o="@sebut" data-a="stamp" data-r="-1"'))}${judul(st('y','+ Berlaku sejak kapan',108,'data-i="@sebut" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}" data-type data-t0="@pakai" data-t1="@kapan>-0.1">${Q2}</span>`)}${KECIL}`},
{id:'f9',start:'@terus',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('g','+ Link resmi BI',138,'data-i="@link-0.1" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}">${Q2}</span> <span style="${HL}" data-type data-t0="@terus" data-t1="@indonesia>-0.3">${Q3}</span>`)}${KECIL}`,
 update(t,s){kirim(t,s,at('@indonesia>',s)-.25)}},
{id:'f10',start:'@habis',html:`${geser('H4.jpg','.5 .5 1.0 .48 .6 1.14',120)}${TAG}
 ${judul(st('c','Buka linknya',120,'data-i="@dibuka"')+st('y','Baca beneran',140,'data-i="@dibaca" data-a="stamp" data-r="-2"'))}
 ${tengah(1370,'cek alamatnya: bi.go.id','@beneran-0.2','var(--ink)',52)}`,capY:1510},
{id:'f11',start:'@ketemu',bg:'cream',html:`${tag('tabel digambar ulang dari bi.go.id')}
 ${judul(st('g','Ketemu!',150,'data-i="s" data-o="@seratus" data-a="stamp" data-r="-2"'))}${judul(st('g',`Sampai ${RP}100.000: 0%`,98,'data-i="@seratus" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up"><div class="t0" style="position:absolute;inset:0">${tabel(0,0)}</div><div class="t1" style="position:absolute;inset:0;display:none">${tabel(1,0)}</div></div>${BI}`,
 update(t,s){const n=t>at('@transaksi',s);s.el.querySelector('.t0').style.display=n?'none':'block';s.el.querySelector('.t1').style.display=n?'block':'none'}},
{id:'f12',start:'@usaha',lead:.03,bg:'cream',html:`${tag('tabel digambar ulang dari bi.go.id')}
 ${judul(st('g',`Usaha mikro: ${RP}500.000`,94,'data-i="@mikro" data-a="stamp" data-r="-1"'))}${tabel(0,1)}${BI}`},
{id:'f13',start:'@jadi',bg:'cream',html:`${tag('struk contoh')}
 ${judul(st('g',`Potongannya ${RP}0`,128,'data-i="@nggak" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="left:190px;top:460px;width:700px;height:760px;background:#fff;box-shadow:0 18px 50px rgba(23,24,28,.2);clip-path:polygon(0 0,100% 0,100% 97%,95% 100%,90% 97%,85% 100%,80% 97%,75% 100%,70% 97%,65% 100%,60% 97%,55% 100%,50% 97%,45% 100%,40% 97%,35% 100%,30% 97%,25% 100%,20% 97%,15% 100%,10% 97%,5% 100%,0 97%);padding:50px 54px;font-family:Plex;font-weight:700" data-i="s" data-a="up"><div style="text-align:center;font-size:58px">Warung Bu Tini</div><div style="text-align:center;font-weight:500;font-size:38px;color:#77756d;margin-top:6px">dibayar pakai QRIS</div><div style="border-top:5px dashed #c9c0ac;margin:34px 0"></div><div style="display:flex;justify-content:space-between;font-size:50px"><span>Es teh</span><span>Rp5.000</span></div><div style="display:flex;justify-content:space-between;font-size:50px;margin-top:30px"><span>Potongan<br>QRIS (MDR)</span><span style="background:#a9e2bf;padding:0 14px;align-self:center" data-i="@kepotong" data-a="stamp">Rp0</span></div><div style="border-top:5px dashed #c9c0ac;margin:34px 0"></div><div style="display:flex;justify-content:space-between;font-size:50px"><span>Masuk ke<br>Bu Tini</span><span style="align-self:center" data-i="@sama" data-a="pop">Rp5.000</span></div></div>`,capY:1290},
{id:'f14',start:'@bu',html:`${geser('H5.jpg','.5 .5 1.0 .52 .6 1.32',-200,'data-ke="io"')}${TAG}
 ${judul(st('r','Seribunya',142,'data-i="@seribu" data-a="stamp" data-r="-1"')+st('c','buat siapa?',142,'data-i="@buat" data-a="stamp"'))}`,capY:1500},
{id:'f15',start:'@ternyata',html:`${penuh('H6S.jpg','.5 .5 1.0 .74 .58 1.55','data-ke="io"')}${TAG}
 ${judul(st('y','Ikut-ikutan',156,'data-i="@ikut-ikutan" data-a="stamp" data-r="-2"')+st('c','warung sebelah',96,'data-i="@warung"'))}`,capY:1540},
{id:'f16',start:'@kertasnya',html:`${geser('H7S.jpg','.66 .83 2.2 .5 .48 1.0',-130,'data-ke="io" data-k0="@seribunya-0.25" data-k1="@dibalikin+0.1"')}${TAG}
 ${judul(st('k','Disobek!',130,'data-i="@disobek" data-o="@seribunya" data-a="stamp" data-r="-2"'))}${judul(st('r',`Balik ${RP}1.000`,116,'data-i="@seribunya+.1" data-a="stamp" data-r="-1"')+st('y','+ 2 bakwan',116,'data-i="@bakwan-0.1" data-a="stamp" data-r="1"'))}`,capY:1530},
{id:'f17',start:'@jadi',html:`${geser('H8.jpg','.5 .5 1.0 .48 .62 1.1',-110)}${TAG}
 ${judul(st('g','Tunjukin halamannya',104,'data-i="@tunjukin" data-a="stamp" data-r="-1"')+st('r','jangan marah',124,'data-i="@jangan" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'f18',start:'@bisa',html:`${geser('H8.jpg','.74 .58 1.6 .78 .56 1.95',-110)}${TAG}
 ${judul(st('c','Bisa jadi dia',104,'data-i="s"')+st('y','belum tahu',146,'data-i="@belum-0.1" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f19',start:'@kalau',bg:'cream',html:`${tag('kontak resmi, bi.go.id')}
 ${judul(st('k','Masih ngotot? Lapor',102,'data-i="@ngotot"'))}
 <div class="card" style="left:60px;top:450px;width:960px;height:760px;border-radius:50px;text-align:center" data-i="@lapor-0.1" data-a="up"><div style="margin-top:46px;font-weight:800;font-size:70px">Bank Indonesia</div><div style="display:flex;justify-content:center;align-items:center;gap:40px;margin-top:16px"><svg class="tl" width="200" height="200" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#1E9E5A"/><path d="M32 26c-8 4-9 14-4 24 6 13 16 23 28 28 9 4 18 2 22-6l-14-12-8 5c-7-4-12-9-15-16l6-8z" fill="#fff"/></svg><span style="font-family:Anton;font-size:330px;line-height:1.15;color:var(--green)" data-i="@satu-0.1" data-a="stamp">131</span></div><div style="font-weight:700;font-size:46px;margin-top:2px">bicara@bi.go.id</div><div style="font-weight:600;font-size:42px;color:#55544e;margin-top:10px">Senin sampai Jumat, 08.00 sampai 16.00</div></div>`,
 update(t,s){const a=at('@telepon',s);s.el.querySelector('.tl').style.transform=t>a?`rotate(${10*Math.sin((t-a)*26)*Math.max(0,1-(t-a)/1.4)}deg)`:''}},
{id:'f20',start:'@simpan',html:`${geser('H8.jpg','.5 .5 1.0 .5 .6 1.06',-60)}<div class="shade" style="background:rgba(23,24,28,.5)"></div>${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:34px 46px 44px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-family:Anton;font-size:74px;line-height:1.1;color:var(--red)">Biaya QRIS nggak boleh dibebankan ke pembeli</div><div style="border-top:5px dashed #c9c0ac;margin:28px 0"></div><div style="font-weight:800;font-size:52px;line-height:1.4">Potongan buat pedagang <span style="${HL}">0%</span>:<br>semua* sampai <span style="${KN}">Rp100.000</span><br>usaha mikro sampai <span style="${KN}">Rp500.000</span></div><div style="font-weight:600;font-size:36px;line-height:1.35;color:#55544e;margin-top:22px">*kategori reguler, berlaku 1 Oktober 2026<br>Sumber: bi.go.id. Lapor: telepon 131</div></div>
 <div class="abs" style="left:0;right:0;top:1230px;text-align:center;z-index:30" data-i="@buat" data-a="pop"><span style="display:inline-block;background:var(--yellow);color:var(--ink);font-weight:800;font-size:60px;padding:12px 36px 18px;border-radius:60px">@aikepake</span></div>`,capY:1450},
{id:'f21',start:'@soalnya',html:`${geser('H9S.jpg','.4 .5 1.0 .76 .72 1.7',-90,'data-ke="io" data-k0="@jajan" data-k1="e-.35"')}${TAG}
 ${judul(st('k','Besoknya...',124,'data-i="@besoknya" data-o="@sebelah"'))}
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${AWAL('.6 .57 1.28 .6 .57 1.28')}</div>`,capY:1540}
]};
