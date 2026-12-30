/* Episode 16: Nomornya dari Google, Bu! Masa Penipu?! (nomor CS palsu ikut dikutip jawaban AI, ambil dari menu Bantuan) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const coret=(d,t0,c='#E6332D',w=18,dd=.3)=>svg(`<path data-draw data-t0="${t0}" data-dd="${dd}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`);
const SIMPAN='<svg width="140" height="176" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const AWAL='<div class="title" style="top:276px"><span class="row"><span class="st y" style="font-size:140px;transform:rotate(-1deg)">Dari Google, Bu!</span></span></div>';
/* nomor selalu bertitik, tidak ada nomor sungguhan */
const NO='08&bull;&bull; &bull;&bull;&bull;&bull; &bull;&bull;&bull;&bull;';
const BINTANG='<svg width="58" height="58" viewBox="0 0 48 48" style="display:inline-block;vertical-align:-12px;margin-right:16px"><path d="M24 3c2 13 8 19 21 21-13 2-19 8-21 21-2-13-8-19-21-21 13-2 19-8 21-21z" fill="#17181C"/></svg>';
const KACA='<svg width="64" height="64" viewBox="0 0 64 64"><circle cx="27" cy="27" r="18" fill="none" stroke="#77756d" stroke-width="7"/><path d="M41 41l16 16" stroke="#77756d" stroke-width="7" stroke-linecap="round"/></svg>';
const cari=(isi,y=440)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:140px;border-radius:70px;border:4px solid var(--line)"><div class="abs" style="left:40px;top:34px">${KACA}</div><div class="abs" style="left:126px;top:32px;font-weight:700;font-size:50px;white-space:nowrap">${isi}</div></div>`;
const garis=(w,m=20)=>`<i style="display:block;width:${w}px;height:26px;border-radius:13px;background:#e4ddcc;margin-top:${m}px"></i>`;
const KEPALA=`<div style="font-weight:800;font-size:54px">${BINTANG}Ringkasan AI</div>`;
const balon=(y,a)=>`<div class="abs" style="left:90px;top:${y}px;width:900px;background:var(--red);color:#fff;border-radius:50px;border-bottom-left-radius:12px;padding:34px 50px 42px;font-weight:800;font-size:76px;line-height:1.18;z-index:22;box-shadow:0 18px 60px rgba(0,0,0,.5)" data-i="${a}" data-a="stamp">Boleh minta kode OTP-nya, Kak?</div>`;
const sumb=(x,y,t,a,isi)=>`<div class="card" style="left:${x}px;top:${y}px;width:290px;height:250px;border-radius:36px;text-align:center" data-i="${a}" data-a="pop"><div style="margin:34px auto 0;width:110px">${isi}</div><div style="font-weight:800;font-size:50px;margin-top:14px">${t}</div></div>`;
const I=d=>`<svg width="110" height="110" viewBox="0 0 48 48"><g fill="none" stroke="#17181C" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">${d}</g></svg>`;
const SITUS=I('<rect x="5" y="8" width="38" height="32" rx="4"/><path d="M5 17h38M11 12.6h.1M16 12.6h.1M12 24h24M12 31h15"/>'),FORUM=I('<path d="M6 8h26v18H18l-7 6v-6H6z"/><path d="M36 17h6v17h-5v6l-7-6H19v-3"/>'),ARTIKEL=I('<path d="M11 5h19l8 8v30H11z"/><path d="M29 5v9h9M17 22h15M17 29h15M17 36h9"/>');
const GEDUNG=I('<path d="M5 18 24 6l19 12zM7 42h34M10 20v18M19 20v18M29 20v18M38 20v18"/>'),TOGA=I('<path d="M3 18 24 8l21 10-21 10zM12 23v11c6 6 18 6 24 0V23M42 20v14"/>');
const situs=(y,ikon,t,a,b)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:360px;border-radius:44px;overflow:hidden" data-i="${a}" data-a="up"><div style="height:64px;background:#e4ddcc;padding:20px 30px"><i style="display:inline-block;width:24px;height:24px;border-radius:50%;background:#fff;margin-right:14px"></i><i style="display:inline-block;width:24px;height:24px;border-radius:50%;background:#fff;margin-right:14px"></i><i style="display:inline-block;width:24px;height:24px;border-radius:50%;background:#fff"></i></div><div class="abs" style="left:50px;top:110px;transform:scale(1.4);transform-origin:0 0">${ikon}</div><div class="abs" style="left:250px;top:96px;font-weight:800;font-size:58px;white-space:nowrap">${t}</div><div class="abs" style="left:250px;top:176px">${garis(560,6)}${garis(420,22)}${garis(500,22)}</div></div>
 <div class="stamp" style="left:370px;top:${y+190}px;font-size:84px;padding:8px 26px 14px;z-index:22" data-i="${b}" data-a="stamp" data-r="-3">Nomor palsu</div>`;
const nomor=(y,id)=>`<div class="abs card ${id}" style="left:60px;top:${y}px;width:960px;height:220px;border-radius:44px;font-family:Plex;font-weight:700;font-size:86px;line-height:214px;text-align:center;white-space:nowrap">${NO}</div>`;
const langkah=(y,n,t,k,a,c='var(--ink)')=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:270px;border-radius:44px" data-i="${a}" data-a="up"><div class="abs" style="left:36px;top:50px;width:170px;height:170px;border-radius:50%;background:${c};color:#fff;font-family:Anton;font-size:110px;line-height:158px;text-align:center">${n}</div><div class="abs" style="left:246px;top:54px;font-weight:800;font-size:72px;line-height:1.1;white-space:nowrap">${t}</div><div class="abs" style="left:246px;top:150px;font-weight:700;font-size:50px;color:#55544e;white-space:nowrap">${k}</div></div>`;
const ringkas=(y,n,t,k)=>`<div class="abs" style="left:60px;top:${y}px;width:960px;height:215px;background:#fff;border-radius:40px;box-shadow:0 12px 34px rgba(23,24,28,.12)"><div class="abs" style="left:32px;top:42px;width:130px;height:130px;border-radius:50%;background:var(--ink);color:#fff;font-family:Anton;font-size:84px;line-height:120px;text-align:center">${n}</div><div class="abs" style="left:196px;top:42px;font-weight:800;font-size:58px;line-height:1.1;white-space:nowrap">${t}</div><div class="abs" style="left:196px;top:118px;font-weight:700;font-size:46px;color:#55544e;white-space:nowrap">${k}</div></div>`;
window.EP={scenes:[
{id:'c1',start:'0',html:`${geser('H1.jpg','.5 .5 1.0 .5 .48 1.08',170,'data-ke="out" data-k0="@masa" data-k1="@masa+.5"')}${TAG}${SERI}${AWAL}
 <div class="stamp" style="left:270px;top:1230px;font-size:150px;padding:10px 40px 20px" data-i="@penipu" data-a="stamp" data-r="-4">Penipu?!</div>`,capY:1500},
{id:'c2',start:'@uang',html:`${geser('H2.jpg','.5 .5 1.0 .47 .5 1.07',170)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@nyangkut" data-a="stamp" data-r="-1" style="font-size:140px">Uang nyangkut</span></span></div>
 <div class="abs" style="left:690px;top:470px;width:320px;height:370px;border-radius:30px;background:#fff;overflow:hidden;text-align:center;z-index:20;box-shadow:0 18px 50px rgba(23,24,28,.4)" data-i="@besok" data-a="down" data-r="4"><div style="background:var(--red);color:#fff;font-weight:800;font-size:44px;height:76px;line-height:72px">Januari</div><div style="font-family:Anton;font-size:180px;line-height:1.1;color:var(--red)">1</div><div style="font-weight:800;font-size:44px">besok libur</div></div>`,capY:1500},
{id:'c3',start:'@dia',bg:'cream',html:`${tag('contoh, digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:118px">Cari di Google</span></span></div>
 ${cari('<span data-type data-t0="s+.1" data-t1="@google>-.1">nomor cs aplikasi pembayaran</span>')}`},
{id:'c4',start:'@yang',bg:'cream',html:`${tag('contoh, digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@ai" data-a="stamp" data-r="-1" style="font-size:118px">Jawaban AI</span></span></div>
 ${cari('nomor cs aplikasi pembayaran')}
 <div class="card" style="left:60px;top:620px;width:960px;height:600px;border-radius:44px;padding:44px 52px;border:4px solid var(--line)" data-i="@paling" data-a="up">${KEPALA}${garis(820,34)}${garis(700,26)}${garis(780,26)}${garis(520,26)}${garis(640,26)}</div>
 <div class="src" style="top:1440px;font-size:34px">ringkasan AI nggak selalu muncul</div>`},
{id:'c5',start:'@rapi',bg:'cream',html:`${tag('contoh, digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@sama" style="font-size:118px">Rapi banget</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@sama" data-a="stamp" data-r="-1" style="font-size:118px">Ada nomornya!</span></span></div>
 <div class="card" style="left:60px;top:450px;width:960px;height:750px;border-radius:44px;padding:44px 52px;border:4px solid var(--line)">${KEPALA}<div style="font-weight:700;font-size:60px;line-height:1.3;margin-top:34px">Untuk masalah saldo, hubungi CS di nomor:</div><div style="margin-top:40px;background:#e2f4e6;border:7px solid var(--green);border-radius:34px;font-family:Plex;font-weight:700;font-size:74px;height:180px;line-height:162px;text-align:center;white-space:nowrap" data-i="@nomornya" data-a="stamp">${NO}</div>${garis(560,40)}</div>
 <div class="src" style="top:1440px;font-size:34px">ringkasan AI nggak selalu muncul</div>`},
{id:'c6',start:'@ditelepon',html:`<div class="frame" style="left:0;top:0;width:536px;height:1920px">${img('H3.jpg','.5 .5 1.0 .5 .5 1.06','style="width:1080px;max-width:none;left:-190px"')}</div><div class="frame" style="left:544px;top:0;width:536px;height:1920px">${img('H4.jpg','.5 .5 1.0 .5 .5 1.06','style="width:1080px;max-width:none;left:-120px"')}</div><i class="abs" style="left:536px;top:0;width:8px;height:1920px;background:#fff"></i>${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@ramah" data-a="stamp" data-r="-1" style="font-size:140px">Ramah banget</span></span></div>`,capY:1500},
{id:'c7',start:'@sampai',html:`${foto('H3.jpg','.5 .5 1.06 .56 .47 1.35','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@otp" data-a="stamp" data-r="-2" style="font-size:170px">Kode OTP?!</span></span></div>
 ${balon(1130,'@kode')}`,capY:1500},
{id:'c8',start:'@untung',html:`${foto('H1.jpg','.38 .26 2.3 .5 .5 1.0','data-ke="io" data-k0="s+.2" data-k1="@tini"')}
 <div class="title" style="top:1190px"><span class="row"><span class="st y" data-i="@disambar" data-a="stamp" data-r="-3" style="font-size:200px">Nyaris!</span></span></div>`,capY:1500},
{id:'c9',start:'@kok',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@ai" style="font-size:112px">AI ngutip internet</span></span></div>
 <div class="card" style="left:240px;top:470px;width:600px;height:180px;border-radius:44px;border:5px solid var(--ink);text-align:center;padding-top:50px;z-index:12" data-i="s" data-a="pop">${KEPALA}</div>
 ${svg(['M205 930C205 780 540 860 540 660','M540 930V660','M875 930C875 780 540 860 540 660'].map((d,i)=>`<path data-draw data-t0="@ngutip+${(i*.12).toFixed(2)}" data-dd=".35" d="${d}" fill="none" stroke="#17181C" stroke-width="10" stroke-linecap="round" />`).join(''),'').replace('z-index:21','z-index:5')}
 ${sumb(60,930,'Situs','@ngutip-.1',SITUS)}${sumb(395,930,'Forum','@ngutip+.02',FORUM)}${sumb(730,930,'Artikel','@ngutip+.14',ARTIKEL)}`},
{id:'c10',start:'@dan',html:`${foto('H5.jpg','.5 .5 1.05 .66 .45 1.7','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@penipu" style="font-size:124px">Penipu nyebar</span></span><span class="row"><span class="st r" data-i="@nomor" data-a="stamp" data-r="-1" style="font-size:140px">Nomor palsu</span></span></div>`,capY:1500},
{id:'c11',start:'@april',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@bca" style="font-size:112px">BCA ngingetin</span></span></div>
 ${situs(440,GEDUNG,'Situs pemerintah','@situs','@pemerintah>-.25')}${situs(840,TOGA,'Lembaga pendidikan','@lembaga','@pendidikan>-.25')}
 <div class="src" style="top:1440px;font-size:38px">Peringatan BCA, 13 April 2026</div>`},
{id:'c12',start:'@bulan',html:`<div class="frame" style="left:-60px;top:-60px;right:-60px;bottom:-60px;filter:blur(14px) brightness(.6)">${img('H5.jpg','.66 .45 1.6 .6 .45 1.7')}</div>${tag('ringkasan peringatan')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@google" data-a="stamp" data-r="-1" style="font-size:124px">Google juga</span></span></div>
 <div class="abs" style="left:60px;top:480px;width:960px;background:var(--cream);border-radius:44px;padding:52px 60px 56px;z-index:18" data-i="s+.1" data-a="up"><div style="font-weight:800;font-size:72px;line-height:1.25">Awas nomor bantuan palsu di situs yang dibobol dan di forum.</div><div style="font-family:Plex;font-weight:500;font-size:36px;color:#5d5b54;margin-top:30px">Google, 10 Desember 2026, diringkas</div></div>`,capY:1290},
{id:'c13',start:'@ai-nya',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@dia" style="font-size:112px">AI nggak bohong</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@dia" data-a="stamp" style="font-size:112px">Yang mana penipu?</span></span></div>
 <div class="abs" style="left:0;right:0;top:450px;text-align:center" data-i="s" data-a="pop"><span style="display:inline-block;background:#fff;border:5px solid var(--ink);border-radius:36px;padding:22px 44px 26px">${KEPALA}</span></div>
 ${nomor(650,'n1')}${nomor(920,'n2')}
 <div class="stamp" style="left:610px;top:1080px;font-size:100px;padding:8px 28px 14px" data-i="@penipu" data-a="stamp" data-r="-5">Penipu</div>`,
 update(t,s){const a=at('@penipu',s),n=s.el.querySelector('.n2'),b=t>=a;n.style.background=b?'var(--red)':'#fff';n.style.color=b?'#fff':'';n.style.transform=b&&t<a+.5?`translateX(${Math.sin((t-a)*50)*14*(1-(t-a)*2)}px)`:'none'}},
{id:'c14',start:'@makanya',html:`${geser('H6.jpg','.5 .5 1.0 .48 .5 1.1',150)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@jangan" style="font-size:140px">Dicari</span></span><span class="row"><span class="st g" data-i="@diambil" data-a="stamp" data-r="-1" style="font-size:176px">Diambil</span></span></div>
 ${coret('M330 372C480 350 610 366 752 346','@dicari>-.1','#E6332D',26,.22)}`,capY:1500},
{id:'c15',start:'@buka',html:`${foto('H7.jpg','.5 .5 1.0 .48 .56 1.9','data-ke="io" data-k1="@cari"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@cari" style="font-size:124px">1. Buka aplikasinya</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@cari" data-a="stamp" style="font-size:124px">2. Menu Bantuan</span></span></div>
 <div class="card" style="left:160px;top:450px;width:760px;height:770px;border-radius:60px;border:14px solid #17181C;z-index:18;overflow:hidden" data-i="@cari" data-a="up"><div style="height:120px;background:#eee7d8;font-weight:800;font-size:54px;line-height:114px;padding-left:44px">Akun</div>
 ${['Profil','Riwayat','Keamanan'].map((t,i)=>`<div class="abs" style="left:44px;right:44px;top:${140+i*130}px;height:130px;border-bottom:3px solid var(--line);font-weight:700;font-size:54px;line-height:126px;color:#77756d">${t}</div>`).join('')}
 <div class="abs" style="left:28px;right:28px;top:560px;height:150px;border-radius:34px;background:#e2f4e6;border:8px solid var(--green);font-weight:800;font-size:66px;line-height:126px;padding-left:32px" data-i="@bantuan" data-a="stamp">Bantuan<span class="abs" style="right:30px;top:-6px;font-size:90px;color:var(--green)">&rsaquo;</span></div></div>
 <div data-i="@hubungi" data-a="fade" style="position:absolute;inset:0;z-index:19">${sumber('contoh aplikasi · bisa juga bernama Pusat Bantuan',1250)}</div>`,capY:1480},
{id:'c16',start:'@terus',html:`${geser('H8.jpg','.5 .5 1.0 .47 .52 1.12',130)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@otp" data-o="@tutup" style="font-size:150px">Minta OTP?</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@tutup" data-a="stamp" data-r="-2" style="font-size:200px">Tutup.</span></span></div>`,capY:1500},
{id:'c17',start:'@cs',html:`${foto('H8.jpg','.47 .45 1.35 .47 .44 1.55')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:124px">CS yang asli</span></span></div>
 <div class="stamp" style="left:130px;top:1180px;font-size:112px" data-i="@nggak" data-a="stamp" data-r="-3">Nggak minta OTP</div>`,capY:1500},
{id:'c18',start:'@telanjur',bg:'cream',html:`${tag('urutannya')}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" data-a="stamp" data-r="-1" style="font-size:124px">Telanjur ngasih?</span></span></div>
 ${langkah(480,1,'Hubungi bankmu','lewat aplikasinya','@langsung','var(--red)')}${langkah(800,2,'Lapor ke OJK','iasc.ojk.go.id atau 157','@baru')}`},
{id:'c19',start:'@simpan',bg:'cream',html:`${tag('butuh nomor CS?')}
 <div class="title" style="top:262px;right:180px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Simpan ini</span></span></div>
 <div class="abs" style="left:880px;top:236px;z-index:22" data-i="s+.1" data-a="down">${SIMPAN}</div>
 <div class="abs" style="inset:0" data-i="s" data-a="up" data-d=".22">${ringkas(460,1,'Ambil dari menu Bantuan','jangan dicari di Google')}${ringkas(700,2,'Ada yang minta OTP?','tutup')}${ringkas(940,3,'Telanjur ngasih?','bankmu, lalu iasc.ojk.go.id')}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@hari" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`},
{id:'c20',start:'@soalnya',html:`${foto('H2.jpg','.45 .42 1.0 .4 .4 1.45','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@kita" data-o="e-.35" style="font-size:118px">Kita semua...</span></span></div>
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3">${geser('H1.jpg','.5 .5 1.0 .5 .5 1.0',170)}${TAG}${AWAL}</div>`,capY:1500}
]};
