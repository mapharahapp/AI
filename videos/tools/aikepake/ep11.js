/* Episode 11: Kan Bapak Sendiri yang Bilang: Tempat Makan! (perintah AI yang nggak jelas) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const tagG=t=>`<div class="tag" style="background:rgba(255,255,255,.14)">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const coret=(d,t0,c='#E6332D',w=18,dd=.3)=>svg(`<path data-draw data-t0="${t0}" data-dd="${dd}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`);
/* foto bundar: potongan wajah dari gambar adegan. x,y = pusat (0-1), z = pembesaran */
const bundar=(f,x,y,z,s,b='#fff')=>`<span style="position:relative;display:inline-block;flex:none;width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;border:9px solid ${b};background:#ccc"><img src="${A+f}" style="position:absolute;width:${s*z}px;left:${s/2-9-x*s*z}px;top:${s/2-9-y*s*z*16/9}px"></span>`;
/* meja restoran untuk balon pikiran */
const KURSI=x=>`<path d="M${x+6} 196V112a25 25 0 0 1 50 0v84" fill="none" stroke="#8f3c22" stroke-width="12"/><path d="M${x+12} 134h38M${x+12} 160h38" stroke="#8f3c22" stroke-width="10"/>`;
const PIRING=x=>`<ellipse cx="${x}" cy="206" rx="46" ry="13" fill="#fff" stroke="#d9d2c2" stroke-width="4"/><path d="M${x-26} 203a26 22 0 0 1 52 0z" fill="#F0B93A"/>`;
const RESTO=`<svg width="560" height="330" viewBox="0 0 560 330">${[60,170,280,390].map(x=>KURSI(x+4)).join('')}<rect x="20" y="196" width="520" height="26" rx="10" fill="#F4EFE4" stroke="#c9bfa9" stroke-width="4"/><path d="M34 222h492l-14 62H48z" fill="#E6332D"/>${[96,206,316,426].map(PIRING).join('')}<path d="M70 284v36M490 284v36" stroke="#6b4a2c" stroke-width="14" stroke-linecap="round"/><path d="M280 0v34" stroke="#17181C" stroke-width="6"/><path d="M226 78a54 48 0 0 1 108 0z" fill="#FFD23F" stroke="#17181C" stroke-width="6"/></svg>`;
/* kartu chat Gemini digambar ulang */
const kartu=(isi,h=560,bawah='',y=430)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:112px;width:860px;font-weight:700;font-size:66px;line-height:1.28">${isi}</div><div class="abs" style="left:44px;bottom:34px">${ICON.plus}</div>${bawah}</div>`;
const P1='Carikan tempat makan buat 20 orang.';
const P2='Kalau ada yang belum jelas, tanya dulu, jangan nebak.';
const STABILO='background:#FFD23F;box-shadow:0 0 0 8px #FFD23F;border-radius:4px';
const kosong=(x,t,a)=>`<div class="abs" style="left:${x}px;top:860px;width:300px;height:340px;border-radius:34px;border:8px dashed var(--red);background:#fff;text-align:center" data-i="${a}" data-a="pop"><div style="font-family:Anton;font-size:190px;line-height:210px;color:var(--red)">?</div><div style="font-weight:800;font-size:50px">${t}</div></div>`;
const isi=(x,t,a)=>`<div class="abs" style="left:${x}px;top:430px;width:300px;height:180px;border-radius:30px;background:var(--green);color:#fff;text-align:center" data-i="${a}" data-a="pop"><div style="font-weight:800;font-size:50px;margin-top:22px">${t}</div><svg width="70" height="70" viewBox="0 0 48 48" style="margin:4px auto 0"><path d="M8 25l11 11L40 13" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`;
/* kartu restoran tanpa nama */
const SENDOK='<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="50" fill="#fff" stroke="#17181C" stroke-width="7"/><circle cx="75" cy="75" r="29" fill="none" stroke="#c9bfa9" stroke-width="6"/><path d="M12 34v28c0 10 14 10 14 0V34M19 34v84" fill="none" stroke="#17181C" stroke-width="7" stroke-linecap="round"/><path d="M134 118V34c-14 6-16 34-12 46h12" fill="none" stroke="#17181C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const resto=(y,n,a,g='',an='down')=>`<div class="abs" style="left:90px;top:${y}px;width:900px;height:206px;border-radius:36px;background:#fff;border:4px solid var(--line);box-shadow:0 12px 30px rgba(23,24,28,.14);${g}" data-i="${a}" data-a="${an}"><div class="abs" style="left:28px;top:26px">${SENDOK}</div><div class="abs" style="left:212px;top:36px;font-weight:800;font-size:54px">Restoran ${n}</div><i class="abs" style="left:212px;top:120px;width:300px;height:24px;border-radius:12px;background:#e6e0d2"></i><i class="abs" style="left:212px;top:156px;width:200px;height:20px;border-radius:10px;background:#eee9dd"></i><div class="abs" style="right:30px;top:62px">${ICON.ok(82)}</div></div>`;
const SIMPAN='<svg width="150" height="188" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const TANYA=[['Lokasi?','@kota'],['Jenis makanan?','@mana>'],['Budget?','@budget'],['Hari dan tanggal?','@tanggal'],['Fasilitas?','@berapa#2>-.1']];
const PANAH=(y,t0,t1)=>svg(`<path data-draw data-t0="${t0}" data-dd=".3" d="M372 ${y}H690" fill="none" stroke="#17181C" stroke-width="16" stroke-linecap="round"/><path data-draw data-t0="${t1}" data-dd=".15" d="M652 ${y-40}L700 ${y}L652 ${y+40}" fill="none" stroke="#17181C" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>`);
const ORANG='<svg width="250" height="250" viewBox="0 0 250 250"><circle cx="125" cy="125" r="121" fill="#FFD23F" stroke="#17181C" stroke-width="8"/><circle cx="125" cy="98" r="40" fill="#17181C"/><path d="M48 208a77 66 0 0 1 154 0a118 118 0 0 1-154 0z" fill="#17181C"/></svg>';
const AIB='<svg width="250" height="250" viewBox="0 0 250 250"><circle cx="125" cy="125" r="121" fill="#17181C"/><path d="M125 34c8 56 35 83 91 91c-56 8-83 35-91 91c-8-56-35-83-91-91c56-8 83-35 91-91z" fill="#FFD23F"/></svg>';
window.EP={scenes:[
{id:'v1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .56 .52 1.1')}${SERI}
 <div class="title" style="top:270px"><span class="row"><span class="st y" data-r="-1" style="font-size:102px;transform:rotate(-1deg)">Kan Bapak yang bilang!</span></span></div>
 <div class="abs" style="left:400px;top:424px;font-family:Anton;text-transform:uppercase;line-height:1;z-index:20" data-i="@tempat" data-a="stamp"><span class="st k" style="display:inline-block;font-size:92px;padding:14px 26px 18px;white-space:nowrap">Tempat makan</span></div>`,capY:1360},
{id:'v2',start:'@padahal',html:`${foto('H2.jpg','.5 .5 1.0 .56 .5 1.08')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@cuma" style="font-size:112px">Maksudnya:</span></span></div>
 <div class="abs" style="left:372px;top:424px;width:650px;height:420px;border-radius:210px;background:#fff;box-shadow:0 18px 50px rgba(23,24,28,.3);z-index:12;text-align:center" data-i="@pesan" data-a="pop"><div style="margin:34px 0 0 45px">${RESTO}</div></div>
 <i class="abs" style="left:640px;top:836px;width:50px;height:50px;border-radius:50%;background:#fff;z-index:12" data-i="@pesan" data-a="fade"></i><i class="abs" style="left:676px;top:890px;width:28px;height:28px;border-radius:50%;background:#fff;z-index:12" data-i="@pesan" data-a="fade"></i>
 <div class="title" style="top:722px;left:330px;right:0"><span class="st y" data-i="@restoran" data-a="stamp" data-r="-2" style="font-size:104px">Restoran</span></div>`,capY:1400},
{id:'v3',start:'@yang',html:`${geser('H3.jpg','.5 .5 1.0 .5 .55 1.1',140)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Yang datang:</span></span><span class="row"><span class="st r" data-i="@20" data-a="stamp" data-r="-2" style="font-size:132px"><span data-count="1|20|0" data-c0="@20" data-c1="@kotak"></span> kotak bekal</span></span></div>`,capY:1480},
{id:'v4',start:'@bayu',html:`${foto('H4.jpg','.5 .5 1.0 .46 .5 1.08')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:124px">Bayu salah?</span></span></div>${coret('M250 352C450 318 640 366 830 334','@nggak')}
 <div class="title" style="top:432px"><span class="st r" data-i="@perintahnya" data-a="stamp" data-r="-2" style="font-size:112px">Perintahnya kurang</span></div>`,capY:1400},
{id:'v5',start:'@nah',bg:'cream',html:`${tag('gambar AI, ilustrasi')}
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="@juga" style="font-size:124px">Kamu juga gitu</span></span></div>
 <div class="abs" style="left:100px;top:500px" data-i="s" data-a="pop">${bundar('H5.jpg',.505,.485,3.1,260,'#17181C')}</div><div class="abs" style="left:720px;top:500px" data-i="s+.12" data-a="pop">${bundar('H4.jpg',.475,.385,3.2,260,'#17181C')}</div>${PANAH(630,'s+.1','s+.3')}
 <div class="abs" style="left:100px;top:772px;width:260px;text-align:center;font-weight:800;font-size:48px" data-i="s" data-a="fade">Bos</div><div class="abs" style="left:720px;top:772px;width:260px;text-align:center;font-weight:800;font-size:48px" data-i="s+.12" data-a="fade">Bawahan</div>
 <div class="abs" style="left:105px;top:890px" data-i="@kamu" data-a="pop">${ORANG}</div><div class="abs" style="left:725px;top:890px" data-i="@ke" data-a="pop">${AIB}</div>${PANAH(1015,'@gitu','@gitu+.2')}
 <div class="abs" style="left:100px;top:1152px;width:260px;text-align:center;font-weight:800;font-size:48px" data-i="@kamu" data-a="fade">Kamu</div><div class="abs" style="left:720px;top:1152px;width:260px;text-align:center;font-weight:800;font-size:48px" data-i="@ke" data-a="fade">AI</div>`},
{id:'v6',start:'@kamu#2',bg:'cream',html:`${tag('contoh · tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Kamu ketik gini</span></span></div>
 ${kartu(`<span data-type data-t0="@carikan" data-t1="@orang>">${P1}</span>`,480,`<div class="abs" style="right:40px;bottom:30px" data-i="@orang>-.1" data-a="pop">${ICON.send}</div>`,560)}`},
{id:'v7',start:'@kotanya',bg:'cream',html:`${tag('contoh · tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-o="@nggak" style="font-size:112px">Kamu ketik gini</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@nggak" data-a="stamp" data-r="-2" style="font-size:124px">Nggak disebut</span></span></div>
 ${kartu(P1,370,'<i></i>',446).replace(ICON.plus,'')}
 ${kosong(60,'Kota','@kotanya')}${kosong(390,'Tanggal','@tanggalnya')}${kosong(720,'Budget','@budgetnya')}`},
{id:'v8',start:'@ya',html:`${foto('H5.jpg','.5 .5 1.0 .5 .46 1.14','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@nebak" style="font-size:132px">Dia nebak</span></span><span class="row"><span class="st r" data-i="@ngomel" data-a="stamp" data-r="-2" style="font-size:132px">Kita ngomel</span></span></div>`,capY:1480},
{id:'v9',start:'@ai',html:`${geser('H6.jpg','.5 .5 1.0 .5 .5 1.06',70)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:124px">AI bukan dukun</span></span><span class="row"><span class="st y" data-i="@karyawan" data-a="stamp" data-r="-2" style="font-size:112px">Dia karyawan baru</span></span></div>`,capY:1400},
{id:'v10',start:'@pintar',html:`${foto('H6.jpg','.42 .47 1.45 .43 .455 1.85','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:132px">Pintar &#10003;</span></span><span class="row"><span class="st r" data-i="@kenal" data-a="stamp" style="font-size:132px">Kenal kamu &#10007;</span></span></div>`,capY:1400},
{id:'v11',start:'@makanya',bg:'cream',html:`${tag('contoh · tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@satu" style="font-size:112px">Tambahin 1 kalimat</span></span></div>
 ${kartu(P1+'<b style="color:var(--red);font-weight:400" data-i="@tambahin" data-a="fade"> |</b>',760)}
 ${svg('<path data-draw data-t0="@ujungnya" data-dd=".35" d="M700 900C690 800 700 760 726 716" fill="none" stroke="#E6332D" stroke-width="16" stroke-linecap="round"/><path data-draw data-t0="@ujungnya+.25" data-dd=".2" d="M684 748L732 706L756 766" fill="none" stroke="#E6332D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')}
 <div class="abs" style="left:470px;top:910px;width:460px;text-align:center;font-weight:800;font-size:60px;color:var(--red);z-index:22" data-i="@ujungnya" data-a="fade">di ujungnya</div>`},
{id:'v12',start:'@kalau',lead:.02,bg:'cream',html:`${tag('contoh · tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" style="font-size:112px">Tambahin 1 kalimat</span></span></div>
 ${kartu(`${P1} <span style="${STABILO}" data-type data-t0="@kalau" data-t1="@nebak>">${P2}</span>`,760,`<div class="abs" style="right:40px;bottom:30px" data-i="@nebak>-.1" data-a="pop">${ICON.send}</div>`)}
 <div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>`},
{id:'v13',start:'@sekarang',bg:'cream',html:`${tag('jawaban Gemini 29 Des 2026, dipendekkan')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:92px">Sekarang dia yang nanya</span></span></div>
 <div class="card" style="left:60px;top:440px;width:960px;height:800px;border-radius:44px;border:3px solid var(--line)">${TANYA.map(([t,a],i)=>`<div class="abs" style="left:44px;top:${44+i*146}px;display:flex;align-items:center;gap:30px" data-i="${a}" data-a="up" data-d=".25"><span style="flex:none;width:96px;height:96px;border-radius:50%;background:${i%2?'var(--ink)':'var(--red)'};color:#fff;font-family:Anton;font-size:58px;line-height:92px;text-align:center">${i+1}</span><span style="font-weight:800;font-size:64px;white-space:nowrap">${t}</span></div>`).join('')}</div>
 <div class="abs" style="left:738px;top:470px;z-index:12" data-i="s+.15" data-a="pop">${bundar('H6.jpg',.40,.40,2.0,260,'#1E9E5A')}</div>
 <div class="src" style="top:1440px;font-size:34px">Diuji di aplikasi Gemini, 29 Desember 2026</div>`},
{id:'v14',start:'@kamu',bg:'cream',html:`${tag('contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@minta" style="font-size:112px">Kamu jawab</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@minta" data-a="stamp" style="font-size:112px">Minta 3 pilihan</span></span></div>
 ${isi(60,'Kota','s+.05')}${isi(390,'Budget','@jawab')}${isi(720,'Tanggal','@jawab+.18')}
 ${resto(640,'A','@minta')}${resto(862,'B','@minta+.2')}${resto(1084,'C','@3')}`,capY:1330},
{id:'v15',start:'@restorannya',html:`${foto('H7.jpg','.5 .5 1.0 .48 .48 1.12','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@telepon" data-a="stamp" data-r="-2" style="font-size:160px">Telepon dulu</span></span></div>`,capY:1480},
{id:'v16',start:'@tempatnya',bg:'cream',html:`${tag('contoh, bukan tempat asli')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">AI bisa salah</span></span><span class="row"><span class="st r" data-i="@yakin" data-a="stamp" data-r="-2" style="font-size:112px">dan tetap yakin</span></span></div>
 ${resto(600,'A','s-1')}<div data-o="@tutup+.05">${resto(830,'B','s-1')}</div><div data-i="@tutup" data-a="fade" data-d=".1">${resto(830,'B','s-1','filter:grayscale(1);background:#d8d4ca')}</div>${resto(1060,'C','s-1')}
 <div class="stamp" style="left:300px;top:842px;font-size:120px" data-i="@tutup" data-a="stamp" data-r="-6">Tutup</div>
 <div class="abs" style="left:850px;top:866px;z-index:26" data-i="@ai-nya" data-a="stamp">${ICON.ok(120)}</div>`,capY:1330},
{id:'v17',start:'@simpan',bg:'cream',html:`
 <div class="title" style="top:262px;right:190px"><span class="row"><span class="st k" data-i="s" style="font-size:98px">Simpan kalimat ini</span></span></div>
 <div class="abs" style="left:874px;top:240px;z-index:22" data-i="s+.1" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:70px;top:520px;width:940px;font-weight:800;font-size:112px;line-height:1.34;letter-spacing:-1px"><span style="background:linear-gradient(transparent 12%,#FFD23F 12%,#FFD23F 90%,transparent 90%);-webkit-box-decoration-break:clone;padding:0 14px">${P2}</span></div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@tempel" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`},
{id:'v18',start:'@eh',html:`${foto('H2.jpg','.62 .55 1.2 .6 .54 1.1')}
 <div class="title" style="top:262px;left:200px"><span class="row"><span class="st k" data-i="@sekalian" style="font-size:112px">Sekalian ya...</span></span></div>`,capY:1400},
{id:'v19',start:'@tempat',lead:.02,html:`${foto('H8.jpg','.5 .5 1.12 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:270px"><span class="row"><span class="st r" data-i="@minumnya" data-a="stamp" data-o="e-.3" data-r="-2" style="font-size:124px">Tempat minum?!</span></span></div>
 <div class="title" style="top:270px"><span class="row"><span class="st y" data-i="e-.26" data-a="fade" data-d=".15" data-r="-1" style="font-size:102px">Kan Bapak yang bilang!</span></span></div>`,capY:1360}
]};
