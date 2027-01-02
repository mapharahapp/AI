/* Episode 23: Bintang Satu, Tinggal Tulang! (balas ulasan ngawur pakai AI: 4 batasan + faktanya) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="2.3">AI YANG KEPAKE</div>';
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
const stabilo=c=>`background:linear-gradient(transparent 56%,${c} 56%)`,KN=stabilo('#FFD23F'),HL=stabilo('#a9e2bf'),MR=stabilo('#ffb3ac');
const penuh=(f,kb,x='')=>`<div class="frame full">${img(f,kb,x)}</div>`;
const kartu=(isi,h=800,y=440)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:110px;width:856px;font-weight:700;font-size:54px;line-height:1.32">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const kirim=(t,s,a)=>{const n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''};
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>';
const Q1='Balas ulasan ini maksimal 3 kalimat, yang sopan.',Q2='Jangan minta maaf kalau aku nggak salah, dan jangan janji gratisan.',Q3='Faktanya: 1 kotak isinya 1 potong ayam, sesuai foto menu.';
const R1='Makasih ulasannya, Kak.',R2='Satu kotak memang isinya satu potong ayam, kayak di foto menu.',R3='Kalau pas dibuka isinya kurang, kirim fotonya ya, nanti kami cek.';
/* bintang: n menyala dari 5 */
const bintang=(n,s)=>`<svg width="${s*5.4}" height="${s}" viewBox="0 0 540 100">${[0,1,2,3,4].map(i=>`<path transform="translate(${i*108} 0)" d="M50 4l14 31 34 4-25 23 7 34-30-17-30 17 7-34L2 39l34-4z" fill="${i<n?'#F5B400':'#ddd7c9'}"/>`).join('')}</svg>`;
const ORANG=(s,c='#c9c0ac')=>`<svg width="${s}" height="${s}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="${c}"/><circle cx="50" cy="40" r="17" fill="#fff"/><path d="M18 84a32 28 0 0 1 64 0z" fill="#fff"/></svg>`;
/* kartu ulasan besar (adegan 1 dan penutup) */
const ULASAN=`<div class="abs" style="left:50px;top:262px;width:980px;height:1200px;background:#fff;border-radius:44px;box-shadow:0 18px 50px rgba(23,24,28,.2);overflow:hidden"><div class="abs" style="left:44px;top:36px">${ORANG(116)}</div><div class="abs" style="left:186px;top:42px;font-weight:800;font-size:46px">Pembeli</div><div class="abs" style="left:186px;top:100px;font-weight:600;font-size:34px;color:#77756d">ulasan baru</div><div class="abs" style="left:44px;top:182px">${bintang(1,128)}</div><div class="abs" style="left:44px;right:30px;top:338px;font-weight:800;font-size:82px;line-height:1.1;letter-spacing:-1px;white-space:nowrap">Ayamnya dikit banget.</div><div class="frame" style="left:0;top:466px;width:980px;height:734px">`;
const AWAL=kb=>`${ULASAN}${img('K1.jpg',kb)}</div></div><div class="tag">contoh ulasan, gambar AI</div>`;
/* kartu ulasan kecil di atas balasan */
const KECILAN=(x='')=>`<div class="card" style="left:60px;top:410px;width:960px;height:290px;border-radius:40px;border:3px solid var(--line);overflow:hidden" ${x}><div class="abs" style="left:40px;top:34px">${ORANG(84)}</div><div class="abs" style="left:146px;top:50px;font-weight:800;font-size:40px">Pembeli</div><div class="abs" style="left:40px;top:136px">${bintang(1,58)}</div><div class="abs" style="left:40px;top:210px;font-weight:700;font-size:44px">Ayamnya dikit banget.</div><div class="frame" style="right:30px;top:30px;width:230px;height:230px;border-radius:24px">${img('K1.jpg','.5 .5 1.0')}</div></div>`;
const balas=(isi,h,x='',b='Balasan penjual')=>`<div class="abs" style="left:120px;top:730px;width:900px;height:${h}px;background:#d9f2dd;border-radius:14px 44px 44px 44px;box-shadow:0 10px 34px rgba(23,24,28,.16);padding:30px 44px" ${x}><div style="font-weight:700;font-size:36px;color:#3f6b4d">${b}</div><div style="font-weight:700;font-size:52px;line-height:1.3;margin-top:10px">${isi}</div></div>`;
const mata=(x,y,s)=>`<svg style="position:absolute;left:${x}px;top:${y}px" width="${s}" height="${s*.62}" viewBox="0 0 100 62"><path d="M4 31C24 2 76 2 96 31 76 60 24 60 4 31z" fill="#fff" stroke="#17181C" stroke-width="7" stroke-linejoin="round"/><circle class="bj" cx="50" cy="31" r="15" fill="#17181C"/></svg>`;
const MATA=[[70,470],[300,452],[540,470],[790,450],[62,1120],[300,1146],[560,1130],[800,1150],[52,600],[880,590],[50,760],[884,750],[52,930],[886,930]];
const MAAF='<span class="mf" style="white-space:nowrap">';
const SITU='Situ makan ayam apa makan kotaknya sekalian?!';
window.EP={scenes:[
{id:'f1',start:'0',bg:'cream',html:`${AWAL('.5 .5 1.0 .42 .55 1.14')}${SERI}`,capY:1490},
{id:'f2',start:'@ini',html:`${geser('H1.jpg','.5 .5 1.0 .47 .47 1.06',230)}${TAG}
 <div class="abs" style="left:56px;top:270px;width:500px;height:500px;z-index:18;border:14px solid #fff;border-radius:12px;box-shadow:0 16px 44px rgba(0,0,0,.45);overflow:hidden" data-i="s" data-a="pop" data-r="-3"><div class="frame full">${img('K1.jpg','.34 .52 1.5')}</div><svg class="abs" style="left:0;top:0" width="472" height="472"><path data-draw data-t0="@udah" data-dd=".4" d="M120 120C200 40 330 90 330 220C330 350 190 400 110 330C50 270 60 160 150 110" fill="none" stroke="#E6332D" stroke-width="15" stroke-linecap="round"/></svg></div>
 <div class="title" style="left:580px;right:20px;top:350px">${st('c','Tinggal',128,'data-i="@tinggal" data-a="stamp"')}${st('r','Tulang!',140,'data-i="@tulang" data-a="stamp" data-r="-3"')}</div>`,capY:1500},
{id:'f3',start:'@nasinya',html:`${geser('H2.jpg','.5 .5 1.0 .5 .6 1.1',230)}${TAG}
 <div class="title" style="top:262px"><span class="st k" style="font-size:80px;margin-right:22px" data-i="@habis-0.1" data-a="stamp">Nasi: habis</span><span class="st k" style="font-size:80px" data-i="@habis#2-0.1" data-a="stamp">Ayam: habis</span></div>
 ${judul(st('r','Foto: tulang',150,'data-i="@tulangnya-0.15" data-a="stamp" data-r="-2"'),402)}`,capY:1500},
{id:'f4',start:'@bu',html:`${geser('H3.jpg','.5 .5 1.0 .5 .56 1.14',70)}${TAG}
 <div class="abs" style="left:60px;top:270px;width:960px;min-height:290px;background:#fff;border-radius:44px 44px 44px 12px;padding:28px 46px 40px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.35)" data-i="@langsung" data-a="up"><div style="font-weight:700;font-size:36px;color:#77756d">Tulis balasan...</div><div style="font-weight:800;font-size:61px;line-height:1.24;margin-top:12px" data-type data-t0="@situ" data-t1="@sekalian>-0.2">${SITU}</div></div>`,capY:1500},
{id:'f5',start:'@untung',html:`${geser('H4.jpg','.5 .5 1.0 .56 .4 1.12',70)}${TAG}
 ${judul(st('r','Jangan dikirim!',146,'data-i="@keburu" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f6',start:'@soalnya',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('r','Yang baca semua orang',92,'data-i="@semua-0.1" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="left:190px;top:640px;width:700px;background:#fff;border-radius:40px 40px 40px 12px;border:3px solid var(--line);box-shadow:0 14px 40px rgba(23,24,28,.18);padding:30px 44px 42px;z-index:6" data-i="s" data-a="pop"><div style="font-weight:700;font-size:36px;color:#77756d">Balasan penjual</div><div style="font-weight:800;font-size:60px;line-height:1.24;margin-top:8px">${SITU}</div></div>
 ${MATA.map(([x,y],i)=>`<div data-i="@dibaca+${(i*.08+.1).toFixed(2)}" data-a="pop" style="position:absolute;inset:0;transform-origin:${x+75}px ${y+46}px">${mata(x,y,150)}</div>`).join('')}
 <div class="src" style="top:1440px;font-size:34px">Bantuan Google: balasan pemilik usaha tampil untuk umum</div>`,capY:1290,
 update(t,s){s.el.querySelectorAll('.bj').forEach((n,i)=>{const [x,y]=MATA[i],a=Math.atan2(880-y,540-x);n.setAttribute('cx',50+18*Math.cos(a)+3*Math.sin(t*5+i));n.setAttribute('cy',31+7*Math.sin(a))})}},
{id:'f7',start:'@akhirnya',bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Minta tolong Gemini',112,'data-i="@minta"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<div style="display:flex;gap:30px;align-items:center;margin-bottom:34px"><div class="frame" style="position:relative;width:240px;height:240px;border-radius:26px;flex:none">${img('K1.jpg','.45 .5 1.1')}</div><div>${bintang(1,58)}<div style="font-size:42px;margin-top:16px;color:#55544e">&ldquo;Ayamnya dikit banget.&rdquo;</div></div></div><span style="font-size:66px" data-type data-t0="@balasin" data-t1="@ini>-0.1">Balasin ulasan ini.</span>`,720)}</div>${KECIL}`,
 update(t,s){kirim(t,s,at('@ini>',s)-.12)}},
{id:'f8',start:'@jadi',bg:'cream',html:`${tag('contoh jawaban, bisa beda di HP kamu')}
 ${judul(`<span class="st y" style="font-size:98px;margin-right:16px" data-i="@maaf-0.05" data-a="stamp">Maaf</span><span class="st y" style="font-size:98px;margin-right:16px" data-i="@maaf+.25" data-a="stamp">Maaf</span><span class="st r" style="font-size:112px" data-i="@gratis-0.1" data-a="stamp" data-r="-3">Gratis?!</span>`)}
 <div class="abs" style="left:60px;top:450px;width:960px;height:800px;background:#fff;border-radius:44px;border:3px solid var(--line);box-shadow:0 18px 50px rgba(23,24,28,.16);overflow:hidden"><div class="gulir" style="position:absolute;left:52px;width:856px;top:36px"><div style="font-weight:700;font-size:40px;color:#77756d">Gemini</div><div style="font-weight:600;font-size:54px;line-height:1.36;margin-top:16px">Halo Kak, ${MAAF}kami mohon maaf</span> sebesar-besarnya atas ketidaknyamanannya.<br><br>${MAAF}Kami minta maaf</span> sekali lagi kalau porsi ayamnya mengecewakan.<br><br>Sebagai gantinya, kami kirim <span class="gr" style="white-space:nowrap;font-weight:800">1 kotak baru, gratis!</span></div></div></div>`,capY:1310,
 update(t,s){const q=E3.io(clamp((t-at('@malah',s)+.1)/.7));s.el.querySelector('.gulir').style.transform=`translateY(${-q*170}px)`;
  s.el.querySelectorAll('.mf').forEach((n,i)=>{const h=clamp((t-at('@kebablasan',s)-i*.4)/.35)*100;n.style.background=`linear-gradient(90deg,#ffb3ac ${h}%,transparent ${h}%)`});
  const g=clamp((t-at('@ganti',s))/.35)*100;s.el.querySelector('.gr').style.background=`linear-gradient(90deg,#FFD23F ${g}%,transparent ${g}%)`}},
{id:'f9',start:'@lho',html:`${geser('H5.jpg','.5 .5 1.0 .5 .5 1.12',80)}${TAG}
 ${judul(st('r','Yang salah siapa?!',120,'data-i="@salah" data-a="stamp" data-r="-1"')+st('c','Ayamnya habis, kok',88,'data-i="@ayamnya"'))}`,capY:1500},
{id:'f10',start:'@jadi',bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Perintahnya ditambah',104,'data-i="@ditambahin" data-o="@maksimal"'))}
 ${judul(`<span class="st y" style="font-size:84px;margin-right:16px" data-i="@maksimal" data-a="stamp">1. Maks 3 kalimat</span><span class="st g" style="font-size:84px" data-i="@sopan" data-a="stamp">2. Sopan</span>`)}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<span style="font-size:64px"><span data-type data-t0="@balas" data-t1="@kalimat>">Balas ulasan ini <span>maksimal 3 kalimat,</span></span><span data-type data-t0="@yang" data-t1="@sopan>"> yang sopan.</span></span>`,720)}</div>${KECIL}`},
{id:'f11',start:'@jangan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','3. Jangan minta maaf',108,'data-i="@jangan" data-o="@jangan#2" data-a="stamp" data-r="-1"'))}${judul(st('y','4. Jangan janji gratisan',92,'data-i="@jangan#2" data-a="stamp" data-r="-1"'))}
 ${kartu(`${Q1} <span style="${KN}" data-type data-t0="@jangan" data-t1="@salah>">Jangan minta maaf kalau aku nggak salah,</span><span style="${KN}" data-type data-t0="@dan" data-t1="@gratisan>-0.15"> dan jangan janji gratisan.</span>`,720)}${KECIL}`},
{id:'f12',start:'@terus',html:`${geser('H6.jpg','.5 .5 1.0 .47 .66 1.1',-225)}${TAG}
 <div class="abs" style="left:60px;top:262px;width:960px;background:#fff;border-radius:36px;padding:20px 40px 30px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.35);font-weight:800;font-size:52px;line-height:1.26" data-i="s+.05" data-a="up"><span style="display:inline-block;background:var(--green);color:#fff;font-family:Anton;font-weight:400;font-size:52px;padding:2px 18px 8px;border-radius:8px;margin-right:14px">+ FAKTANYA</span><span data-type data-t0="@satu" data-t1="@menu>-0.15">1 kotak isinya 1 potong ayam, sesuai foto menu.</span></div>`,capY:1520},
{id:'f13',start:'@nah',bg:'cream',html:`${tag('contoh balasan')}
 ${judul(st('g','Balasannya jadi gini',108,'data-i="@balasannya" data-a="stamp" data-r="-1"'))}
 <div style="position:absolute;inset:0" data-i="s" data-a="up">${KECILAN()}</div>
 ${balas(`<span style="font-size:60px;${HL}" data-type data-t0="@makasih" data-t1="@kak>-0.1">${R1}</span>`,250,'data-i="@begini" data-a="pop"')}`},
{id:'f14',start:'@satu',bg:'cream',html:`${tag('gambar AI, ilustrasi')}
 ${judul(st('k','1 kotak = 1 potong ayam',100,'data-i="@satu" data-a="stamp"'))}
 <div class="frame" style="left:50px;top:440px;width:480px;height:640px;border-radius:30px" data-i="s" data-a="pop">${img('H6C.jpg','.5 .5 1.0 .5 .6 1.08')}</div>
 <div class="frame" style="left:550px;top:440px;width:480px;height:640px;border-radius:30px" data-i="@isinya" data-a="pop">${img('K1.jpg','.38 .6 1.0 .38 .6 1.1')}</div>
 <div class="title" style="left:50px;right:550px;top:1020px"><span class="st g" style="font-size:74px" data-i="s+.15">Pas dikirim</span></div><div class="title" style="left:550px;right:50px;top:1020px"><span class="st r" style="font-size:74px" data-i="@isinya+.15">Pas difoto</span></div>
 <div class="abs" style="left:60px;right:60px;top:1150px;text-align:center;font-weight:800;font-size:46px;z-index:20" data-i="@kayak" data-a="pop"><span style="display:inline-block;background:#d9f2dd;border-radius:30px;padding:14px 34px 20px">&ldquo;...kayak di foto menu.&rdquo;</span></div>`},
{id:'f15',start:'@kalau',bg:'cream',html:`${tag('contoh balasan')}
 ${judul(st('g','3 kalimat, beres',124,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${KECILAN()}${balas(`<span style="font-size:47px;line-height:1.3;display:block;margin-top:-4px">${R1} ${R2} <span class="r3">${R3}</span></span>`,470)}`,capY:1300,
 update(t,s){const h=clamp((t-s.t0-.1)/2.2);s.el.querySelector('.r3').style.cssText=`background:linear-gradient(#8fd6ab,#8fd6ab) no-repeat;background-size:${h*100}% 100%;border-radius:6px`}},
{id:'f16',start:'@sopan',html:`${geser('H7.jpg','.5 .5 1.0 .52 .42 1.16',170)}${TAG}
 ${judul(st('c','Kalem,',130,'data-i="s"')+st('g','tapi kena',150,'data-i="@langsung" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f17',start:'@kecuali',bg:'cream',html:`${tag('pendapat kami')}
 ${judul(st('k','Siapa yang salah?',120,'data-i="s"'))}
 ${[[440,'Pembelinya ngawur','Jawab pakai fakta','var(--green)','s+.1','lm'],[850,'Kita yang salah','Ngaku, minta maaf','var(--red)','@kalau','']].map(([y,a,b,c,i,k])=>`<div class="abs ${k}" style="left:60px;top:${y}px;width:960px;height:370px;background:#fff;border-radius:44px;border:8px solid ${c};box-shadow:0 12px 36px rgba(23,24,28,.15);text-align:center" data-i="${i}" data-a="up"><div style="font-weight:800;font-size:62px;margin-top:38px">${a}</div><div style="display:inline-block;margin-top:30px;background:${c};color:#fff;font-family:Anton;text-transform:uppercase;font-size:88px;line-height:1;padding:18px 34px 26px;border-radius:14px" ${k?'':'data-i="@ngaku" data-a="stamp"'}>${b}</div></div>`).join('')}`,capY:1310},
{id:'f18',start:'@simpan',html:`${geser('H6.jpg','.5 .5 1.0 .5 .55 1.06',-150)}<div class="shade" style="background:rgba(23,24,28,.5)"></div>${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:30px 46px 42px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-weight:700;font-size:36px;color:#77756d">ketik di Gemini:</div><div style="font-weight:800;font-size:55px;line-height:1.3;margin-top:8px"><span style="${KN}">${Q1}</span> ${Q2} <span style="${HL}">Faktanya:</span> <span style="color:#77756d">[tulis faktamu]</span>. Ulasannya: <span style="color:#77756d">[tempel di sini]</span></div></div>
 <div class="abs" style="left:0;right:0;top:1160px;text-align:center;z-index:30" data-i="@buat" data-a="pop"><span style="display:inline-block;background:var(--yellow);color:var(--ink);font-weight:800;font-size:60px;padding:12px 36px 18px;border-radius:60px">@aikepake</span></div>`,capY:1400},
{id:'f19',start:'@besoknya',html:`${geser('H8.jpg','.5 .5 1.0 .5 .62 1.14',60)}${TAG}
 ${judul(st('k','Bu Erna pesan lagi',106,'data-i="@bu"')+st('y','2 kotak!',160,'data-i="@dua" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f20',start:'@habis',bg:'dark',html:`${geser('H9S.jpg','.5 .5 1.0 .5 .8 1.22',-300)}${TAG}
 <svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920"><g fill="none" stroke="#FFD23F" stroke-width="13" stroke-linecap="round" class="dering"><path d="M322 1300q-34 54 0 108M276 1270q-52 84 0 168M632 1300q34 54 0 108M678 1270q52 84 0 168"/></g></svg>
 <div class="abs cream" style="inset:0;z-index:40;background:var(--cream)" data-i="e-.3" data-a="fade" data-d=".04">${AWAL('.5 .5 1.0')}</div>`,capY:1540,
 update(t,s){const a=at('@bunyi',s)-.15,n=s.el.querySelector('.dering');n.style.opacity=t>a?.55+.45*Math.sin((t-a)*26):0}}
]};
