/* Episode 21: Bayu, Ini yang Minta Maaf Kamu, apa AI?! (surat maaf buatan AI, tulis 3 isinya sendiri) */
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
const Q1='Rapikan tulisanku ini, maksimal 4 kalimat.',Q2='Jangan tambah alasan,',Q3='dan tetap pakai gaya bicaraku.';
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>';
const KASAR='pak maaf ya laporan buat klien telat 2 hari, itu salah saya, saya telat ngeceknya. bapak jadi yang kena marah klien...';
/* surat contoh: baris pertama = pembuka AI yang ikut kesalin */
const surat=(x='',b1='',b2='')=>`<div class="abs sr" style="left:110px;top:440px;width:860px;height:810px;background:#fff;border:3px solid var(--line);box-shadow:0 18px 50px rgba(23,24,28,.18);padding:44px 56px;font-family:'DejaVu Serif',Georgia,serif;font-size:37px;line-height:1.42;color:#2a2a2e;transform-origin:10% 8%" ${x}><div style="font-weight:700;color:#17181C"><span ${b1}>Tentu! Ini versi yang lebih menyesal:</span></div><div style="height:26px"></div>Yth. Pak Yudi,<div style="height:22px"></div>Dengan segala kerendahan hati, saya menyampaikan permohonan maaf yang setulus-tulusnya.<div style="height:22px"></div><span ${b2}>Mohon maaf atas ketidaknyamanannya.</span><div style="height:22px"></div>Semoga ke depannya kita dapat terus bersinergi.<div style="height:26px"></div>Hormat saya,<br>Bayu</div>`;
const isi=(n,t,y,a,c)=>`<div class="abs" style="left:90px;top:${y}px;width:900px;height:214px;background:#fff;border-radius:34px;border:3px solid var(--line);box-shadow:0 10px 34px rgba(23,24,28,.14);display:flex;align-items:center;gap:36px;padding:0 40px" data-i="${a}" data-a="up"><div style="width:130px;height:130px;border-radius:50%;background:${c};color:#fff;font-family:Anton;font-size:84px;line-height:122px;text-align:center;flex:none">${n}</div><div style="font-weight:800;font-size:66px">${t}</div></div>`;
const surel=(i,x,y,r)=>`<div class="abs" style="left:${x}px;top:${y}px;width:820px;background:#fff;border-radius:22px;border:3px solid var(--line);box-shadow:0 10px 30px rgba(23,24,28,.2);padding:20px 34px 28px;transform:rotate(${r}deg)"><div style="font-weight:600;font-size:32px;color:#77756d">Dear Professor,</div><div style="font-weight:700;font-size:46px;line-height:1.3">I want to <span style="${KN}">sincerely apologize</span></div></div>`;
const podium=dua=>`<div class="abs" style="left:90px;right:90px;top:1120px;height:8px;background:var(--ink)"></div>
 <div class="abs q2" style="left:120px;bottom:800px;width:400px;background:#c9c0ac;border-radius:20px 20px 0 0;text-align:center;font-family:Anton;font-size:170px;color:#fff;line-height:1.2;overflow:hidden">${dua?2:""}</div><div class="abs q1" style="left:560px;bottom:800px;width:400px;background:var(--red);border-radius:20px 20px 0 0;text-align:center;font-family:Anton;font-size:230px;color:#fff;line-height:1.25;overflow:hidden">1</div>`;
const naik=(s,k,p,h)=>{s.el.querySelector(k).style.height=E3.out(clamp(p))*h+'px'};
const ASLI='Pak, maaf ya laporan buat klien telat 2 hari, <span style="'+HL+'">itu salah saya</span> karena telat ngeceknya. Jadi Bapak yang kena marah klien. Hari ini jam 3 sore saya kirim laporannya ke Bapak. Lain kali drafnya saya kasih sehari sebelumnya.';
const H1K='.5 .5 1.0';
const AWAL=`${geser('H1S.jpg',H1K+' .47 .46 1.14',210)}<div class="tag">gambar AI, surat contoh</div>${judul(st('c','Minta maaf',126)+st('r','pakai AI?!',160))}`;
window.EP={scenes:[
{id:'f1',start:'0',html:`${AWAL}${SERI}`,capY:1540},
{id:'f2',start:'@pak',bg:'cream',html:`${tag('surat contoh')}
 ${judul(st('k','Surat maaf',118,'data-i="@surat"')+'')}
 ${surat('data-i="s" data-a="up"')}
 <div class="abs" style="right:70px;top:1090px;z-index:12" data-i="@rapi" data-a="stamp" data-r="-8"><span style="display:inline-block;border:10px solid var(--green);color:var(--green);background:rgba(255,255,255,.94);font-family:Anton;font-size:96px;line-height:1;padding:14px 32px 20px">RAPI BANGET</span></div>`,capY:1310},
{id:'f3',start:'@sayangnya',bg:'cream',html:`${tag('surat contoh')}
 ${judul(st('r','Baris 1 ikut kesalin',110,'data-i="@baris" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="left:0;top:420px;width:1080px;height:830px;overflow:hidden"><div style="position:absolute;left:0;top:-420px;width:1080px;height:1920px">${surat('',`class="b1"`)}</div></div>`,capY:1310,
 update(t,s){const q=E3.io(clamp((t-at('@baris',s))/.6)),h=clamp((t-at('@pertamanya',s))/.5);s.el.querySelector('.sr').style.transform=`scale(${1+.12*q})`;const b=s.el.querySelector('.b1');b.style.background=`linear-gradient(90deg,#FFD23F ${h*100}%,transparent ${h*100}%)`}},
{id:'f3b',start:'@tentu',html:`${penuh('H1S.jpg','.5 .47 1.7 .52 .44 2.15')}<div class="tag">gambar AI, surat contoh</div>`,capY:1500},
{id:'f4',start:'@ceritanya',html:`${penuh('H3.jpg','.5 .5 1.0 .55 .58 1.2')}${TAG}
 ${judul(st('c','Laporan',124,'data-i="@laporan"')+st('r','telat 2 hari',160,'data-i="@telat" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f5',start:'@yang',lead:.05,html:`${penuh('H2.jpg','.5 .5 1.0 .45 .5 1.16')}${TAG}
 ${judul(st('k','Yang dimarahin',118,'data-i="s"')+st('y','Pak Yudi',170,'data-i="@pak" data-a="stamp" data-r="-2"'))}`,capY:1400},
{id:'f6',start:'@terus',bg:'cream',html:`${tag('surat contoh')}
 ${judul(st('k','Isi suratnya?',124,'data-i="@isi"'))}
 <div style="opacity:.3">${surat()}</div>
 <div class="abs" style="left:60px;right:60px;top:690px;text-align:center;z-index:12" data-i="@mohon" data-a="pop"><div style="display:inline-block;background:#fff;border:8px solid var(--ink);border-radius:30px;padding:36px 44px 44px;font-family:'DejaVu Serif',serif;font-weight:700;font-size:72px;line-height:1.28">Mohon maaf atas <span style="white-space:nowrap">ketidaknyamanannya.</span></div></div>`,capY:1310},
{id:'f7',start:'@salahnya',bg:'cream',html:`${tag('surat contoh')}
 ${surat('data-i="0"','','')}
 ${judul(st('r','Salahnya apa?',150,'data-i="@salahnya" data-a="stamp" data-r="-2"'))}
 <svg class="abs kaca" style="left:0;top:0;z-index:14" width="360" height="360" viewBox="0 0 120 120"><circle cx="48" cy="48" r="36" fill="rgba(180,222,240,.45)" stroke="#17181C" stroke-width="9"/><path d="M75 75l34 34" stroke="#17181C" stroke-width="14" stroke-linecap="round"/></svg>
 ${tengah(1130,'nggak disebut','@nggak','var(--ink)',60)}`,capY:1310,
 update(t,s){const q=(t-s.t0)*2.6;s.el.querySelector('.kaca').style.transform=`translate(${360+260*Math.sin(q)}px,${640+90*Math.sin(q*1.7)}px)`}},
{id:'f8',start:'@ini',html:`${penuh('H4.jpg','.5 .55 1.12 .5 .5 1.0')}${TAG}
 ${judul(st('y','Kejadian beneran',112,'data-i="@beneran" data-a="stamp" data-r="-1"'),262)}
 ${tengah(860,'Universitas Illinois, Oktober 2025','@amerika','var(--ink)',50)}`,capY:1400},
{id:'f9',start:'@puluhan',bg:'cream',html:`${tag('digambar ulang dari cerita dosennya')}
 ${judul(st('k','Puluhan surel maaf',102,'data-i="s"'))}
 ${[[70,470,-3],[180,590,2],[90,720,-1],[190,850,3],[80,980,-2],[150,1090,1]].map((p,i)=>`<div data-i="@${i<2?'puluhan':i<4?'minta':'kalimat'}+${(i%2*.3+.1).toFixed(1)}" data-a="up" style="position:absolute;inset:0">${surel(i,...p)}</div>`).join('')}
 <div class="src" style="top:1440px;font-size:34px">The New York Times, Oktober 2025.<br>Dosennya menduga surel ini ditulis AI</div>`,capY:1320},
{id:'f10',start:'@sama#2',html:`${penuh('H4S.jpg','.5 .34 1.35 .51 .33 2.0')}${TAG}
 ${judul(st('r','Dibacain sekelas',118,'data-i="@dibacain" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'f11',start:'@biar',html:`${penuh('H5.jpg','.5 .5 1.0 .48 .6 1.18')}${TAG}
 ${judul(st('g','Tulis sendiri dulu',116,'data-i="@tulis" data-a="stamp" data-r="-1"')+st('c','Jelek nggak apa-apa',88,'data-i="@jelek"'))}`,capY:1560},
{id:'f12',start:'@isinya',bg:'cream',html:`${judul(st('g','Isinya 3 ini',140,'data-i="s"'))}
 ${isi(1,'Salahku apa','480','@salahku-0.05','var(--red)')}${isi(2,'Siapa yang kena','730','@siapa-0.05','var(--ink)')}${isi(3,'Kapan aku beresin','980','@kapan-0.05','var(--green)')}`,capY:1310},
{id:'f13',start:'@baru',html:`${penuh('H6.jpg','.5 .5 1.0 .48 .6 1.2')}${TAG}
 ${judul(st('c','Baru kirim ke',112,'data-i="@baru"')+st('y','Gemini',160,'data-i="@gemini" data-a="stamp" data-r="-1"'))}`,capY:1560},
{id:'f14',start:'@rapikan',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Ketik ini',124,'data-i="s"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up" data-d=".2">${kartu(`<span data-type data-t0="@rapikan" data-t1="@kalimat>">${Q1}</span>`)}</div>${KECIL}`},
{id:'f15',start:'@jangan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','Jangan tambah alasan',98,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}" data-type data-t0="@jangan" data-t1="@alasan>">${Q2}</span> <span data-type data-t0="@dan" data-t1="@bicaraku>">${Q3}</span><div style="font-weight:500;font-size:42px;line-height:1.35;color:#5d5b54;margin-top:26px" data-i="@tetap" data-a="fade">${KASAR}</div>`)}${KECIL}`,
 update(t,s){kirim(t,s,at('@bicaraku>',s)+.02)}},
{id:'f16',start:'@hasilnya',bg:'cream',html:`<div style="position:absolute;inset:0;z-index:30" data-o="@pendek">${tag('surat contoh')}</div><div style="position:absolute;inset:0;z-index:30" data-i="@pendek" data-a="fade" data-d=".05">${tag('jawaban asli Gemini, 1 Jan 2027')}</div>
 ${judul(st('g','Cuma 4 kalimat',128,'data-i="@pendek" data-a="stamp" data-r="-1"'))}
 <div class="lama" style="position:absolute;inset:0;transform-origin:50% 45%">${surat()}</div>
 <div class="abs" style="left:60px;top:480px;width:960px;background:#d9f2dd;border-radius:44px 44px 12px 44px;padding:44px 50px 54px;font-weight:600;font-size:56px;line-height:1.34;box-shadow:0 14px 40px rgba(23,24,28,.18);z-index:12" data-i="@pendek-0.1" data-a="pop">${ASLI}</div>`,capY:1310,
 update(t,s){const q=E3.in(clamp((t-at('@pendek',s)+.35)/.35)),n=s.el.querySelector('.lama');n.style.transform=`scale(${1-.9*q})`;n.style.opacity=1-q}},
{id:'f17',start:'@laporan',html:`${penuh('H7.jpg','.5 .5 1.0 .42 .48 1.12')}<div class="tag">gambar AI, jawaban asli Gemini dipendekkan</div>
 <div class="abs" style="left:70px;top:270px;width:940px;background:#d9f2dd;border-radius:40px 40px 40px 12px;padding:26px 42px 36px;font-weight:700;font-size:54px;line-height:1.3;box-shadow:0 14px 40px rgba(0,0,0,.35);z-index:18" data-i="s" data-a="up">&ldquo;...laporan buat klien telat 2 hari, <span class="akui">itu salah saya</span> karena telat ngeceknya.&rdquo;</div>`,capY:1500,
 update(t,s){const h=clamp((t-at('@itu',s))/.5);s.el.querySelector('.akui').style.background=`linear-gradient(90deg,#FFD23F ${h*100}%,transparent ${h*100}%)`}},
{id:'f18',start:'@di',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('r','1. Ngaku salah',140,'data-i="@paling" data-a="stamp" data-r="-1"'))}${podium()}
 <div class="src" style="top:1440px;font-size:34px">Ohio State University, 2016, 755 orang</div>`,capY:1290,
 update(t,s){naik(s,'.q1',(t-at('@paling',s)+.1)/.6,540);naik(s,'.q2',(t-s.t0)/.5,90)}},
{id:'f19',start:'@nomor',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('k','2. Tawaran beresin',116,'data-i="@dua" data-a="stamp" data-r="-1"'))}${podium(1)}
 <div class="src" style="top:1440px;font-size:34px">Ohio State University, 2016, 755 orang</div>`,capY:1290,
 update(t,s){naik(s,'.q1',1,540);s.el.querySelector('.q2').style.height=90+E3.out(clamp((t-at('@nomor',s))/.6))*290+'px';s.el.querySelector('.q2').style.background='#1E9E5A'}},
{id:'f20',start:'@menurutku',html:`${penuh('H8.jpg','.5 .5 1.0 .45 .42 1.16')}${TAG}
 ${judul(st('c','AI: ngerapiin',118,'data-i="@ngerapiin" data-a="stamp"'))}
 <div class="title" style="top:1230px"><span class="st y" style="font-size:150px" data-i="@ngaku" data-a="stamp" data-r="-2">Kamu: ngaku</span></div>`,capY:1540},
{id:'f21',start:'@simpan',html:`${geser('H6.jpg','.5 .5 1.0 .5 .5 1.06',300)}${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:28px 44px 38px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-weight:700;font-size:34px;color:#77756d">tulis sendiri dulu:</div><div style="font-weight:800;font-size:48px;line-height:1.3">1. Salahku apa<br>2. Siapa yang kena<br>3. Kapan aku beresin</div><div style="font-weight:700;font-size:34px;color:#77756d;margin-top:18px">baru ketik di Gemini:</div><div style="font-weight:800;font-size:44px;line-height:1.27">${Q1} <span style="${KN}">${Q2}</span> ${Q3}</div></div>
 <div class="abs" style="left:0;right:0;top:1660px;text-align:center;z-index:30" data-i="@isinya" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:56px;padding:12px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1540},
{id:'f22',start:'@biar',html:`${penuh('H9S.jpg','.5 .5 1.0 .36 .66 1.55').replace('data-kb','data-ke="io" data-kb')}<div class="tag">gambar AI, surat contoh</div>
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${AWAL.replace(' .47 .46 1.14',' '+H1K)}${SERI.replace('data-o="3"','')}</div>`,capY:1540}
]};
