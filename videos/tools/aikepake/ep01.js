/* Episode 01: Spanduknya Pakai AI? Skip Warungnya! */
const menu=(y,i,pos,sz,name)=>`<div class="card" style="left:110px;top:${y}px;width:860px;height:212px;overflow:hidden" data-i="s+${i}" data-a="up"><div class="abs" style="left:0;top:0;width:300px;height:212px;background:url(${A}G1.jpg) ${pos}/${sz}"></div><div class="abs" style="left:340px;top:36px;font-weight:800;font-size:46px">${name}</div><div class="abs" style="left:340px;top:106px;width:380px;height:22px;border-radius:11px;background:#e9e2d3"></div><div class="abs" style="left:340px;top:146px;width:250px;height:22px;border-radius:11px;background:#e9e2d3"></div>
 <div class="abs" style="left:0;top:0;width:300px;height:212px;background:rgba(23,24,28,.62)" data-i="@melarang+${i*.35}" data-a="fade"></div><div class="abs" style="left:100px;top:56px" data-i="@melarang+${i*.35}" data-a="stamp">${ICON.no(100)}</div></div>`;
window.EP={scenes:[
{id:'a1',start:'0',html:`<div class="frame full">${img('H1.jpg','.47 .355 1.34 .5 .44 1.07','data-ke="io"')}</div>
 <div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st k">Spanduknya AI?</span></span></div>
 <div class="stamp" style="left:290px;top:560px;font-size:210px" data-i="@skip" data-a="stamp" data-d=".4" data-r="-9">Skip!</div>`},
{id:'a2',start:'@komentar',html:`<div class="frame full" style="filter:blur(14px) brightness(.5)">${img('H1.jpg','.5 .44 1.12 .5 .44 1.2')}</div>
 <div class="tag">komentar asli, nama disamarkan</div>
 <div class="card" style="left:70px;top:300px;width:940px;height:620px;padding:46px 56px" data-i="s" data-a="up">
  <div class="abs" style="left:56px;top:46px;width:92px;height:92px;border-radius:50%;background:#d9d2c3"></div><div class="abs" style="left:176px;top:60px;width:300px;height:26px;border-radius:13px;background:#d9d2c3"></div><div class="abs" style="left:176px;top:102px;width:180px;height:20px;border-radius:10px;background:#ebe5d8"></div>
  <div style="margin-top:122px;font-weight:700;font-size:57px;line-height:1.3">“Setiap mau makan... KLO spanduknya Ai, Gue <span style="background:linear-gradient(transparent 58%,#FFD23F 58%)">Skip warungnya</span>...”</div>
  <div class="abs" style="left:56px;bottom:34px;display:flex;align-items:center;gap:26px"><span style="display:block" data-i="@disukai" data-a="pop">${ICON.heart}</span><span style="font-family:Anton;font-size:124px;line-height:1" data-count="0|3900|rb" data-c0="@disukai" data-c1="@orang"></span><span style="font-weight:700;font-size:50px;color:#77756d">suka</span></div></div>`},
{id:'a3',start:'@padahal',html:`<div class="frame full">${img('H3.jpg','.5 .47 1.05 .45 .43 1.42','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st c" data-i="@niat">Niatnya sederhana:</span></span><span class="row"><span class="st y" data-i="@kelihatan" style="font-size:116px">Kelihatan enak</span></span></div>`},
{id:'a4',start:'@fotonya',html:`<div class="frame full">${img('H4.jpg','.5 .5 1.02 .5 .57 1.2')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:290px"><span class="row"><span class="st y" data-i="@gelap" data-r="-2">Fotonya gelap</span></span><span class="row"><span class="st r" data-i="@berantakan" data-r="1.5">Meja berantakan</span></span></div>`},
{id:'a5',start:'@jadi',bg:'cream',html:`<div class="tag">chat ilustrasi, gambar AI</div>
 <div class="bub me" style="right:60px;top:300px;font-size:54px" data-i="s" data-a="up" data-d=".22">Bikinin foto ayam goreng kremes yang menggoda dong</div>
 <div class="bub ai" style="left:60px;top:600px;font-size:48px;color:#5d5b54" data-i="s+.35" data-o="@dibikinin+.1" data-a="up" data-d=".2">sedang membuat gambar...</div>
 <div class="card" style="left:60px;top:600px;width:800px;height:650px;overflow:hidden" data-i="@dibikinin" data-a="up" data-d=".25"><div class="frame full">${img('G1.jpg','.5 .52 1.02 .5 .52 1.1')}</div></div>`},
{id:'a6',start:'@masalahnya',html:`<div class="frame full">${img('G1.jpg','.52 .48 1.0 .52 .48 1.16')}</div>
 <div class="frame" style="left:0;top:0;width:1080px;height:880px" data-i="@banyak" data-a="fade" data-d=".2"><div class="frame full">${img('G1.jpg','.5 .46 1.0 .5 .46 1.08')}</div></div>
 <div class="frame" style="left:0;top:880px;width:1080px;height:1040px" data-i="@banyak" data-a="rise" data-d=".35"><div class="frame full">${img('ASLI.jpg','.62 .42 1.0 .62 .42 1.1','style="object-position:66% 50%"')}</div><div class="abs" style="left:0;right:0;top:0;height:14px;background:var(--cream)"></div></div>
 <div class="tag" data-i="s" data-o="@takut" data-a="fade">gambar AI</div><div class="tag" data-i="@takut" data-a="fade">atas: gambar AI, bawah: foto stok</div>
 <div class="title" style="top:270px"><span class="row"><span class="st c" data-i="@bukan" data-o="@banyak">Gambarnya bagus kok</span></span></div>
 <div class="title" style="top:250px"><span class="row"><span class="st k" data-i="@takut">Di spanduk</span></span></div>
 <div class="title" style="top:1110px"><span class="row"><span class="st r" data-i="@aslinya">Yang datang</span></span></div>`,capY:1500},
{id:'a7',start:'@di',bg:'cream',html:`<div class="tag">tampilan ilustrasi, gambar AI</div>
 ${menu(566,.25,'50% 45%','420px','Ayam kremes')}${menu(796,.4,'20% 88%','620px','Nasi ayam')}${menu(1026,.55,'60% 20%','700px','Ayam pedas')}
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="s+.05" style="font-size:88px">India · Zomato</span></span><span class="row"><span class="st r" data-i="@melarang" style="font-size:88px">Foto menu AI: dilarang</span></span></div>
 <div class="src" style="top:1440px">Diumumkan 18 Agustus 2024 · Business Today</div>`},
{id:'a8',start:'@soalnya',bg:'cream',html:`<div class="tag">keluhan ilustrasi</div>
 <div class="title" style="top:270px"><span class="row"><span class="st r" data-i="s+.05">Banyak yang komplain</span></span></div>
 <div class="bub in" style="left:70px;top:470px;font-size:58px" data-i="s+.15" data-a="up">Kok beda sama fotonya?</div>
 <div class="bub in" style="right:70px;top:640px;font-size:58px" data-i="@banyak" data-a="up">Di foto besar, yang datang kecil...</div>
 <div class="bub in" style="left:70px;top:880px;font-size:58px" data-i="@yang" data-a="up">Ini foto beneran?</div>
 <div class="bub red" style="right:90px;top:1050px;font-size:58px;border-bottom-right-radius:10px" data-i="@komplain" data-a="pop">Nggak sesuai ekspektasi!</div>`},
{id:'a9',start:'@menurut',bg:'cream',html:`<div class="tag">sampul digambar ulang</div>
 <div class="card" style="left:170px;top:330px;width:740px;height:900px;border-radius:10px;padding:70px 64px" data-i="s" data-a="up" data-r="-2">
  <div style="font-family:Plex;font-weight:500;font-size:34px;color:#77756d">Carnegie Mellon, Juli 2026</div>
  <div style="font-family:Anton;font-size:92px;line-height:1.12;margin-top:36px">RISET LARANGAN FOTO MENU AI</div>
  <div style="font-family:Plex;font-weight:700;font-size:40px;margin-top:34px">Dai, Li &amp; Telang</div>
  ${[0,1,2,3,4,5].map(i=>`<div style="height:18px;border-radius:9px;background:#e9e2d3;margin-top:${i?22:54}px;width:${[100,94,98,88,96,60][i]}%"></div>`).join('')}</div>`},
{id:'a10',start:'@setelah',bg:'cream',html:`
 <div class="title" style="top:240px"><span class="row"><span class="st k" data-i="s" style="font-size:88px">Pesanan setelah dilarang</span></span></div>
 <div class="abs" style="left:0;right:0;top:392px;text-align:center;font-family:Anton;font-size:250px;line-height:1.1;color:var(--green)" data-i="@pesanannya" data-a="pop">+<span data-count="0|10.4|1," data-c0="@naik" data-c1="@persen"></span>%</div>
 <div class="abs" style="left:150px;top:1240px;width:780px;height:6px;background:var(--ink)"></div>
 <div class="abs" style="left:230px;bottom:680px;width:240px;height:410px;background:#c9c1ae;border-radius:14px 14px 0 0" data-i="@dibanding" data-a="up"></div>
 <div class="abs" style="left:610px;bottom:680px;width:240px;height:453px;background:var(--green);border-radius:14px 14px 0 0" data-i="@pesanannya" data-a="up"></div>
 <div class="abs" style="left:230px;width:240px;top:1130px;text-align:center;font-weight:800;font-size:44px" data-i="@dibanding" data-a="fade">Swiggy</div>
 <div class="abs" style="left:610px;width:240px;top:1130px;text-align:center;font-weight:800;font-size:44px;color:#fff" data-i="@pesanannya" data-a="fade">Zomato</div>
 <div class="src" style="top:1440px">Dai, Li &amp; Telang, Carnegie Mellon (2026)<br>Naik dibanding Swiggy, aplikasi saingannya</div>`},
{id:'a11',start:'@terus',html:`<div class="frame full" style="filter:blur(16px) brightness(.42)">${img('H4.jpg','.5 .5 1.12 .5 .5 1.24')}</div><div class="title" style="top:360px"><span class="row"><span class="st c" data-i="s" style="font-size:128px">Berhenti</span></span><span class="row"><span class="st c" data-i="@berhenti" style="font-size:128px">pakai AI?</span></span></div>
 <div class="stamp" style="left:262px;top:760px;font-size:190px" data-i="@nggak" data-o="@ganti" data-a="stamp" data-r="-6">Nggak</div>
 <div class="title" style="top:770px"><span class="row"><span class="st y" data-i="@ganti" data-a="pop" style="font-size:158px">Ganti tugasnya</span></span></div>`},
{id:'a12',start:'@jadikan',html:`<div class="frame" style="left:0;top:0;width:1080px;height:900px" data-i="s" data-a="down"><div class="frame full">${img('H4.jpg','.612 .47 2.3 .612 .445 2.6','style="height:1920px"')}</div></div>
 <div class="frame" style="left:0;top:914px;width:1080px;height:1006px" data-i="s" data-a="up"><div class="frame full" style="filter:grayscale(1) brightness(.62)">${img('H4.jpg','.67 .596 2.2 .67 .596 2.35','style="height:1920px"')}</div></div>
 <div class="title" style="top:640px"><span class="row"><span class="st g" data-i="@tukang" style="font-size:128px">Tukang lampu</span></span></div>
 <div class="title" style="top:1010px"><span class="row"><span class="st k" data-i="@tukang#2" style="font-size:128px;text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:14px">Tukang masak</span></span></div>
 <div class="abs" style="left:886px;top:560px" data-i="@lampu" data-a="pop">${ICON.ok(120)}</div><div class="abs" style="left:886px;top:1130px" data-i="@masak" data-a="pop">${ICON.no(120)}</div><div class="tag">gambar AI, ilustrasi</div>`,capY:1480},
{id:'a13',start:'@caranya',html:`<div class="frame full">${img('H10.jpg','.42 .5 1.0 .5 .56 1.22','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="s" style="font-size:100px">1. Foto yang asli</span></span><span class="row"><span class="st y" data-i="@dekat" style="font-size:100px">dekat jendela</span></span></div>`},
{id:'a14',start:'@buka',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@tulis" style="font-size:92px">2. Buka Gemini</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@tulis" style="font-size:92px">2. Tulis ini:</span></span></div>
 <div class="card" style="left:60px;top:440px;width:960px;height:700px;border-radius:44px;border:3px solid var(--line)" data-i="s" data-a="up">
  <div class="abs" style="left:44px;top:34px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>
  <div class="abs" style="left:44px;top:92px;width:220px;height:165px;border-radius:26px;overflow:hidden;background:url(${A}GELAP.jpg) center/cover" data-i="@masukkan" data-a="pop"></div>
  <div class="abs" style="left:292px;top:122px;font-weight:600;font-size:38px;color:#77756d;line-height:1.35" data-i="@fotonya" data-a="fade">foto-ayam.jpg<br>sudah masuk</div>
  <div class="abs" style="left:44px;top:278px;width:872px;font-weight:700;font-size:62px;line-height:1.24" ><span data-type data-t0="@rapikan" data-t1="@latarnya">Rapikan latarnya,</span><br><span data-type data-t0="@terangkan" data-t1="@cahayanya+.35">terangkan cahayanya,</span><br><span data-type data-t0="@jangan" data-t1="@makanannya+.4">jangan ubah makanannya.</span></div>
  <div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div><div class="abs" style="right:40px;bottom:32px" data-i="@makanannya+.3" data-a="pop">${ICON.send}</div></div>`},
{id:'a15',start:'@habis',bg:'cream',html:`<div class="tag">foto stok, digelapkan untuk contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">3. Cocokkan sama aslinya</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:720px;overflow:hidden" data-i="s" data-a="up"><img class="abs" style="left:0;top:0;width:960px;height:720px" src="${A}G2.jpg"><div class="abs cut" style="left:0;top:0;width:960px;height:720px;overflow:hidden"><img style="width:960px;height:720px;display:block" src="${A}GELAP.jpg"></div>
  <div class="abs bar" style="top:0;width:10px;height:720px;background:#fff;box-shadow:0 0 16px rgba(0,0,0,.4)"></div>
  <div class="abs lb" style="left:24px;bottom:24px;background:var(--ink);color:#fff;font-weight:700;font-size:36px;padding:8px 20px;border-radius:10px">asli</div><div class="abs rb" style="right:24px;bottom:24px;background:var(--green);color:#fff;font-weight:700;font-size:36px;padding:8px 20px;border-radius:10px">hasil AI</div></div>
 <div class="abs" style="left:60px;top:1172px;width:960px;display:flex;justify-content:space-between;font-family:Anton;font-size:58px;text-transform:uppercase">${[['jumlahnya','Jumlah'],['ukurannya','Ukuran'],['isinya','Isi']].map(([w,l])=>`<span style="display:flex;gap:18px;align-items:center;background:#fff;padding:12px 28px 14px 16px;border-radius:50px" data-i="@${w}" data-a="pop">${ICON.ok(62)}${l}</span>`).join('')}</div>`,
 update(t,s){const k=[[0,1],[.55,1],[1.75,.12],[2.6,.5],[3.6,.72],[4.6,.3],[6,.42]],l=t-s.t0;let v=.42;for(let i=1;i<k.length;i++)if(l<=k[i][0]){const p=E3.io(clamp((l-k[i-1][0])/(k[i][0]-k[i-1][0])));v=k[i-1][1]+(k[i][1]-k[i-1][1])*p;break}
  const x=960*v;s.el.querySelector('.cut').style.width=x+'px';s.el.querySelector('.bar').style.left=(x-5)+'px';s.el.querySelector('.lb').style.opacity=v>.24?1:0;s.el.querySelector('.rb').style.opacity=v<.72?1:0},capY:1330},
{id:'a16',start:'@ayamnya',html:`<div class="frame full">${img('G3.jpg','.5 .42 1.0 .47 .36 1.25','style="object-position:58% 50%" data-ke="io"')}</div><div class="tag">contoh salah, sengaja dibuat</div>
 <svg class="abs circ" style="left:0;top:0" width="1080" height="1920"><path data-draw data-t0="@nambah" data-dd=".45" d="M250 560C200 380 430 300 580 340C740 385 770 560 640 650C500 740 290 720 250 540" fill="none" stroke="#E6332D" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="title" style="top:930px"><span class="row"><span class="st y" data-i="@satu">Ayamnya nambah?</span></span><span class="row"><span class="st r" data-i="@jangan" data-a="stamp" style="font-size:128px" data-r="-2">Jangan dipakai!</span></span></div>`},
{id:'a17',start:'@terakhir',bg:'cream',html:`<div class="tag">contoh unggahan</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">4. Kasih keterangan</span></span></div>
 <div class="card" style="left:100px;top:430px;width:880px;height:820px;overflow:hidden" data-i="s" data-a="up"><img class="abs" style="left:0;top:0;width:880px;height:660px;object-fit:cover" src="${A}G2.jpg">
 <div class="abs" style="left:0;right:0;bottom:0;height:160px;background:var(--yellow);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:50px"><span data-type data-t0="@foto" data-t1="@AI>">Foto asli, latar dirapikan AI</span></div></div>`},
{id:'a18',start:'@buat',bg:'cream',html:`<div class="title" style="top:270px"><span class="row"><span class="st k" data-i="s">Buat jualan online</span></span><span class="row"><span class="st r" data-i="@memang" style="font-size:112px">Memang aturannya</span></span></div>
 <div class="card" style="left:110px;top:596px;width:860px;height:372px;padding:40px 56px" data-i="s+.1" data-a="up"><div style="font-family:Plex;font-weight:700;font-size:44px;color:var(--red)">Permendag 19/2026, Pasal 47</div><div style="font-weight:700;font-size:54px;line-height:1.26;margin-top:20px">Promosi jualan online yang pakai AI harus diberi keterangan.</div></div>
 <div class="src" style="top:1440px">Sumber: Katadata dan Bisnis.com, Juni 2026</div>`},
{id:'a19',start:'@kirim',html:`<div class="frame full">${img('H16.jpg','.55 .52 1.12 .47 .355 1.34','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:96px">Kirim ke yang</span></span><span class="row"><span class="st y" data-i="@jualan" style="font-size:96px">jualan makanan</span></span></div>
 <div class="abs" style="left:0;right:0;top:1440px;text-align:center" data-i="@sebelum" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`}
]};
