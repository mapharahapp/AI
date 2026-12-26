/* Episode 03: Jangan Tanda Tangan Dulu! (kontrak kerja) */
const PDF=(s=150)=>`<svg width="${s}" height="${s*1.2}" viewBox="0 0 100 120"><path d="M8 4h58l26 26v82a6 6 0 0 1-6 6H8a6 6 0 0 1-6-6V10a6 6 0 0 1 6-6z" fill="#fff" stroke="#17181C" stroke-width="5"/><path d="M66 4v26h26" fill="none" stroke="#17181C" stroke-width="5"/><rect x="2" y="54" width="90" height="36" fill="#E6332D"/><text x="47" y="82" text-anchor="middle" font-family="Anton" font-size="29" fill="#fff">PDF</text></svg>`;
/* kata yang distabilo satu per satu */
const hl=(t,w)=>`<span style="position:relative;white-space:nowrap"><i class="abs" style="left:-8px;right:-8px;top:14%;bottom:2%;background:#FFD23F" data-i="${w}" data-a="wipe" data-d=".2"></i><span style="position:relative">${t}</span></span>`;
const buram=(f,b=.42)=>`<div class="frame full" style="filter:blur(16px) brightness(${b})">${img(f,'.5 .5 1.12 .5 .5 1.2')}</div>`;
const orang=`<div class="abs" style="left:56px;top:46px;width:92px;height:92px;border-radius:50%;background:#d9d2c3"></div><div class="abs" style="left:176px;top:60px;width:300px;height:26px;border-radius:13px;background:#d9d2c3"></div><div class="abs" style="left:176px;top:102px;width:180px;height:20px;border-radius:10px;background:#ebe5d8"></div>`;
const kotak=(n,warna,isi,w,dt)=>[...Array(n)].map((_,i)=>`<div class="abs" style="left:${isi(i)}px;top:0;width:168px;height:150px;border-radius:18px;background:${warna};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:74px;color:#fff" data-i="${w(i)}" data-a="pop">${dt?dt[i]:i+1}</div>`).join('');
/* kolom chat dengan dua lampiran, dipakai adegan 14 dan 15 supaya menyambung */
const chat=(isi,masuk)=>`<div class="card" style="left:60px;top:430px;width:960px;height:800px;border-radius:44px;border:3px solid var(--line)" ${masuk?'data-i="s" data-a="up"':''}>
 <div class="abs" style="left:48px;top:44px;width:206px;height:252px;border-radius:22px;border:4px solid var(--line);overflow:hidden;background:#fff" ${masuk?'data-i="@kirim" data-a="pop"':''}><img src="${A}KONTRAK.jpg" style="position:absolute;left:-22px;top:-8px;width:246px"></div>
 <div class="abs" style="left:282px;top:44px;width:206px;height:252px;border-radius:22px;border:4px solid var(--line);background:#faf7f0" ${masuk?'data-i="@dua-duanya" data-a="pop"':''}><div class="abs" style="left:50px;top:26px">${PDF(100)}</div><div class="abs" style="left:0;right:0;bottom:16px;text-align:center;font-weight:700;font-size:28px;color:#55544e">UU 27/2026</div></div>
 ${isi}<div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div></div>`;
const pasal=(y,i,a,b)=>`<div class="abs" style="left:44px;right:44px;top:${y}px;height:176px;border-radius:26px;background:#faf7f0;display:flex;align-items:center;justify-content:space-between;padding:0 30px 0 34px" data-i="s+${i}" data-a="up" data-d=".2"><span style="font-weight:800;font-size:46px;line-height:1.2">${a}</span><span style="background:var(--red);color:#fff;font-family:Anton;font-size:46px;padding:10px 22px 14px;border-radius:14px;white-space:nowrap">${b}</span></div>`;
window.EP={scenes:[
{id:'a1',start:'0',html:`<div class="frame full">${img('H1.jpg','.5 .6 1.12 .5 .64 1.22')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k">“Isinya sama, kok!”</span></span></div>`},
{id:'a2',start:'@eh',html:`<div class="frame full">${img('H1.jpg','.5 .64 1.22 .52 .795 2.05','data-ke="io" data-k0="@aturan" data-k1="@ganti"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="stamp" style="left:150px;top:268px;font-size:112px" data-i="@eh" data-o="@aturan" data-a="stamp" data-r="-4">Eh, jangan dulu</div>
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="@aturan" style="font-size:112px">Aturannya</span></span><span class="row"><span class="st r" data-i="@baru" data-a="stamp" style="font-size:150px" data-r="-2">Baru ganti</span></span></div>
 <div data-i="@oktober" data-a="fade">${sumber('UU 27/2026, berlaku 28 Oktober 2026')}</div>`},
{id:'a3',start:'@ada',html:`${buram('H2.jpg')}<div class="tag">komentar asli, nama disamarkan</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:88px">Cerita di kolom komentar</span></span></div>
 <div class="card" style="left:70px;top:436px;width:940px;height:640px;padding:46px 56px" data-i="s+.1" data-a="up">${orang}
 <div style="margin-top:122px;font-weight:700;font-size:54px;line-height:1.32">“kak di kontrakku tertulis karyawan tidak mendapatkan kompensasi apapun ketika masa kont berakhir dan skrng udh mo ttd kontrak lgi”</div></div>`},
{id:'a4',start:'@di#2',html:`${buram('H2.jpg')}<div class="tag">komentar asli, nama disamarkan</div>
 <div class="card" style="left:50px;top:330px;width:980px;height:680px;padding:60px 60px"><div style="font-weight:800;font-size:82px;line-height:1.3">“...tertulis karyawan ${hl('tidak','@nggak')} ${hl('mendapatkan','@dapat')} ${hl('kompensasi','@kompensasi')} ${hl('apapun','@apa')} ketika masa kont berakhir...”</div></div>`},
{id:'a5',start:'@dan',html:`<div class="frame full">${img('H2.jpg','.5 .58 1.0 .56 .66 1.2')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@mau" style="font-size:96px">Mau tanda tangan lagi</span></span></div>`,capY:1420},
{id:'a6',start:'@padahal',html:`<div class="tag">isi pasal, diringkas</div>
 <div class="card" style="left:60px;top:290px;width:960px;height:520px;padding:52px 60px;background:var(--cream)" data-i="s" data-a="up"><div style="font-family:Plex;font-weight:700;font-size:44px;color:var(--red)" >UU 27/2026, Pasal 88 ayat (1)</div>
 <div style="font-weight:700;font-size:58px;line-height:1.3;margin-top:26px">Kontrak berakhir, “Pemberi Kerja <b style="font-weight:800">wajib</b> memberikan uang kompensasi kepada Pekerja/Buruh.”</div></div>
 <div class="stamp" style="left:112px;top:1010px;font-size:138px" data-i="@wajib" data-a="stamp" data-r="-4">Wajib dibayar</div>
 <div class="src" style="top:1440px" data-i="@uang" data-a="fade">Usaha mikro dan kecil: besarnya sesuai kesepakatan</div>`},
{id:'a7',start:'@mau',html:`<div class="frame full">${img('H3.jpg','.45 .5 1.0 .42 .58 1.14')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@nanya" style="font-size:92px">Nanya HRD? Sungkan</span></span><span class="row"><span class="st r" data-i="@baca" style="font-size:92px">Baca sendiri? Pusing</span></span></div>`,capY:1420},
{id:'a8',start:'@tanya',html:`<div class="frame full">${img('H3.jpg','.5 .9 2.35 .53 .9 2.7')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:270px"><span class="row"><span class="st c" data-i="s" data-o="@tapi" style="font-size:138px">Tanya AI?</span></span><span class="row"><span class="st g" data-i="@boleh" data-o="@tapi" style="font-size:138px">Boleh</span></span></div>
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="@tapi" style="font-size:112px">Tapi ada</span></span><span class="row"><span class="st r" data-i="@jebakannya" data-a="stamp" style="font-size:150px" data-r="-2">Jebakannya!</span></span></div>`,capY:1030},
{id:'a9',start:'@AI#2',bg:'cream',html:`<div class="tag">dua artikel di web, nama disamarkan</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">AI bisa pakai</span></span><span class="row"><span class="st r" data-i="@aturan" style="font-size:112px">Aturan lama</span></span></div>
 ${[[620,'artikel 7 November 2026','5 tahun','#E6332D','s'],[1000,'artikel 4 Desember 2026','4 tahun','#1E9E5A','s+.45']].map(([y,d,n,w,i])=>`<div class="card" style="left:70px;top:${y}px;width:940px;height:240px;padding:34px 48px" data-i="${i}" data-a="up"><div style="display:flex;gap:18px;align-items:center"><span style="width:44px;height:44px;border-radius:50%;background:#d9d2c3"></span><span style="width:230px;height:22px;border-radius:11px;background:#e9e2d3"></span><span style="font-family:Plex;font-weight:500;font-size:32px;color:#77756d">${d}</span></div><div style="font-weight:800;font-size:66px;margin-top:28px;white-space:nowrap">Kontrak maksimal <span style="color:${w}">${n}</span></div></div>`).join('')}`},
{id:'a10',start:'@dulu',bg:'cream',html:`<div class="title" style="top:236px;text-align:left;left:70px"><span class="st k" data-i="s" style="font-size:84px">Dulu: 5 tahun</span></div>
 <div class="abs" style="left:70px;top:400px;width:940px;height:150px">${kotak(5,'#a59d8c',i=>i*193,i=>`s+${(.3+i*.16).toFixed(2)}`)}
 <svg class="abs" style="left:0;top:0" width="940" height="150"><path data-draw data-t0="@sekarang" data-dd=".3" d="M-10 118L950 32" stroke="#E6332D" stroke-width="18" stroke-linecap="round" fill="none"/></svg></div>
 <div class="title" style="top:640px;text-align:left;left:70px"><span class="st g" data-i="@sekarang" style="font-size:84px">Sekarang: 4 tahun</span></div>
 <div class="abs" style="left:70px;top:804px;width:940px;height:150px">${kotak(4,'#1E9E5A',i=>[0,184,410,636][i],i=>`@sekarang+${(.15+i*.14).toFixed(2)}`)}</div>
 <div class="abs" style="left:70px;top:1000px;width:352px;text-align:center;font-weight:800;font-size:38px" data-i="@sekarang+.3" data-a="fade">kontrak awal</div>
 <div class="abs" style="left:480px;top:1000px;width:394px;text-align:center;font-weight:800;font-size:38px" data-i="@empat" data-a="fade">2 kali perpanjangan</div>
 <div class="src" style="top:1096px;color:#77756d">PP 35/2021 Pasal 8, lalu UU 27/2026 Pasal 82</div>
 <div class="abs" style="left:0;right:0;top:1440px;text-align:center" data-i="@empat" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:700;font-size:36px;line-height:1.35;padding:16px 34px 18px;border-radius:14px">Diuji 26 Des 2026: Gemini sudah benar, 4 tahun.<br>Tetap cek sendiri.</span></div>`},
{id:'a11',start:'@jadi',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@kasih" style="font-size:100px">Jangan cuma nanya</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@kasih" style="font-size:112px">Kasih bahannya</span></span></div>
 <div class="card" style="left:60px;top:470px;width:960px;height:170px;border-radius:85px;border:3px solid var(--line)" data-i="s" data-a="up"><div class="abs" style="left:44px;top:40px">${ICON.plus}</div><div class="abs" style="left:160px;top:52px;font-weight:600;font-size:46px;color:#77756d">Kontrakku aman nggak?</div><div class="abs" style="right:40px;top:36px">${ICON.send}</div></div>
 <div class="card" style="left:90px;top:710px;width:420px;height:500px;border-radius:26px;overflow:hidden" data-i="@kasih" data-a="up" data-r="-3"><img src="${A}KONTRAK.jpg" style="position:absolute;left:0;top:0;width:420px"><div class="abs" style="left:0;right:0;bottom:0;background:var(--ink);color:#fff;font-weight:800;font-size:40px;text-align:center;padding:16px 0 20px">kontrakmu</div></div>
 <div class="card" style="left:570px;top:710px;width:420px;height:500px;border-radius:26px;overflow:hidden" data-i="@bahannya" data-a="up" data-r="3"><div class="abs" style="left:105px;top:70px">${PDF(210)}</div><div class="abs" style="left:0;right:0;bottom:0;background:var(--ink);color:#fff;font-weight:800;font-size:40px;text-align:center;padding:16px 0 20px">undang-undangnya</div></div>
`},
{id:'a12',start:'@satu',html:`<div class="abs" style="left:0;top:0;width:1080px;height:1920px;transform-origin:0 0" data-kb=".55 .58 1.32 .55 .6 1.5"><img src="${A}H4.jpg" style="position:absolute;width:1080px;height:1920px;left:0;top:0">
 ${[['nama',877,'@nama'],['NIK',1105,'@NIK'],['gaji',1308,'@gajimu']].map(([t,y,w])=>`<div class="abs" style="left:528px;width:134px;top:${y-38}px;text-align:center;font-family:Caveat;font-weight:700;font-size:64px;line-height:76px;color:#17181C" data-i="${w}" data-a="pop" data-r="-3">${t}</div>`).join('')}</div>
 <div class="tag">gambar AI, ilustrasi</div><div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">1. Tutup data pribadi</span></span></div>`,capY:1480},
{id:'a13',start:'@baru',html:`<div class="frame full">${img('H5.jpg','.44 .55 1.02 .42 .55 1.12')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:92px">Baru foto kontraknya</span></span></div>`,capY:1330},
{id:'a14',start:'@dua',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">2. Unduh PDF UU-nya</span></span></div>
 <div class="card" style="left:60px;top:436px;width:960px;height:790px;border-radius:40px;overflow:hidden;border:3px solid var(--line)" data-i="s" data-a="up">
 <div class="abs" style="left:0;right:0;top:0;height:136px;background:#eee7d8"></div><div class="abs" style="left:36px;right:36px;top:28px;height:80px;border-radius:40px;background:#fff;padding:0 36px;font-family:Plex;font-weight:700;font-size:44px;line-height:78px"><span data-type data-t0="s+.15" data-t1="@PDF">jdih.kemnaker.go.id</span></div>
 <div class="abs" style="left:52px;top:190px" data-i="@undang-undang" data-a="pop">${PDF(210)}</div>
 <div class="abs" style="left:310px;top:186px;width:600px;font-weight:800;font-size:54px;line-height:1.22" data-i="@undang-undang" data-a="up">UU Nomor 27 Tahun 2026<div style="font-weight:600;font-size:38px;color:#77756d;margin-top:14px">Pelindungan Ketenagakerjaan</div></div>
 <div class="abs" style="left:52px;top:500px;width:850px;height:112px;border-radius:24px;background:var(--green);color:#fff;font-weight:800;font-size:52px;text-align:center;line-height:106px" data-i="@barunya" data-a="pop">Unduh</div>
 <div class="abs" style="left:52px;top:650px;width:850px;height:100px;display:flex;align-items:center;gap:22px;font-family:Plex;font-weight:700;font-size:44px" data-i="@situs" data-a="up">${ICON.ok(70)} 2026uu027.pdf</div></div>
 <div class="src" style="top:1440px">Situs resmi Kemnaker, bagian peraturan (JDIH)</div>`},
{id:'a15',start:'@tiga',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">3. Kirim dua-duanya</span></span></div>
 ${chat(`<div class="abs" style="left:48px;top:350px;font-weight:600;font-size:50px;color:#b0aca1">Tulis di sini...</div>
 <div class="abs" style="left:48px;top:470px;display:flex;gap:26px;font-family:Anton;font-size:70px"><span style="background:var(--cream);padding:12px 34px 18px;border-radius:20px" data-i="@Gemini" data-a="pop">Gemini</span><span style="background:var(--cream);padding:12px 34px 18px;border-radius:20px" data-i="@ChatGPT" data-a="pop">ChatGPT</span></div>`,1)}
 <div class="src" style="top:1440px">Versi gratis bisa, jatah unggahnya terbatas</div>`},
{id:'a16',start:'@bagian',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:100px">Ketik ini:</span></span></div>
 ${chat(`<div class="abs" style="left:48px;top:336px;width:868px;font-weight:700;font-size:60px;line-height:1.26"><span data-type data-t0="@bagian" data-t1="@ini>">Bagian mana di kontrakku yang nggak cocok sama undang-undang ini?</span> <span data-type data-t0="@kutip" data-t1="@pasalnya>">Kutip pasalnya.</span></div><div class="abs" style="right:40px;bottom:32px" data-i="@pasalnya" data-a="pop">${ICON.send}</div>`)}`},
{id:'a17',start:'@habis',lead:.2,bg:'cream',html:`<div class="tag">jawaban Gemini 26 Des 2026, diringkas</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">Yang nggak cocok: 3</span></span></div>
 <div class="card" style="left:60px;top:436px;width:960px;height:660px;border-radius:40px" data-i="s" data-a="up" data-d=".2">
 ${pasal(44,.05,'Kontrak awal<br>3 tahun','Pasal 82 (2)')}${pasal(242,.15,'Masa percobaan<br>3 bulan','Pasal 86 (1)')}${pasal(440,.25,'Tanpa uang<br>kompensasi','Pasal 88 (1)')}</div>
 <svg class="abs" style="left:0;top:0;z-index:20" width="1080" height="1920"><path data-draw data-t0="@pasalnya" data-dd=".4" d="M690 486C780 440 1016 440 1030 560C1036 700 1036 900 1016 1020C980 1090 740 1090 676 1020C636 900 634 600 664 520C680 480 740 462 800 458" fill="none" stroke="#FFD23F" stroke-width="16" stroke-linecap="round"/></svg>
 <div class="src" style="top:1130px">Yang diuji kontrak contoh buatan sendiri</div>`},
{id:'a18',start:'@cocokkan',html:`<div class="frame full">${img('H6.jpg','.5 .56 1.0 .42 .66 1.2')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s">Cocokkan sendiri</span></span><span class="row"><span class="st r" data-i="@AI" style="font-size:92px">AI bisa salah kutip</span></span></div>`,capY:1440},
{id:'a19',start:'@ada',html:`<div class="frame full">${img('H7.jpg','.5 .56 1.0 .46 .62 1.16')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@tanya" style="font-size:96px">Tanya baik-baik</span></span><span class="row"><span class="st y" data-i="@sebelum" style="font-size:84px">sebelum tanda tangan</span></span></div>
 <div data-i="@hrd" data-a="fade">${sumber('Bisa juga tanya ke Dinas Tenaga Kerja',1450)}</div>`},
{id:'a20',start:'@kirim',html:`<div class="frame full">${img('H2.jpg','.56 .64 1.18 .5 .55 1.0')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:96px">Kirim ke temanmu</span></span><span class="row"><span class="st y" data-i="@kontraknya" style="font-size:96px">yang masih kontrak</span></span></div>
 <div class="abs" style="left:0;right:0;top:1500px;text-align:center" data-i="@akhir" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1350},
{id:'a21',start:'@sebelum',html:`<div class="frame full">${img('H1.jpg','.5 .66 1.3 .5 .6 1.12','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@isinya">“Isinya sama, kok!”</span></span></div>`}
]};
