/* Episode 02: Kuenya hancur, Kak! Balikin uangku sekarang! */
const E1A='.5 .53 1.0',buka=`<div class="tag">chat ilustrasi, gambar AI</div><div class="bub in" style="left:60px;top:290px;font-size:64px;font-weight:700">Kuenya hancur, Kak!</div>`;
const kaki=[[890,470],[950,590],[930,715],[860,850],[240,860],[120,780],[205,440],[108,522],[108,614]];
const belah=(f,top,h,pos,kb,extra='')=>`<div class="frame" style="left:0;top:${top}px;width:1080px;height:${h}px" ${extra}><div class="frame full">${img(f,kb,`style="object-position:50% ${pos}%"`)}</div></div>`;
const kartu=(x,f,pos,cap,col,kb,i)=>`<div class="card" style="left:${x}px;top:420px;width:466px;height:690px;overflow:hidden" data-i="${i}" data-a="up"><div class="frame" style="left:0;top:0;width:466px;height:590px"><div class="frame full">${img(f,kb,`style="object-position:50% ${pos}%" data-k0="@warnanya" data-k1="@isinya+.4" data-ke="io"`)}</div></div><div class="abs" style="left:0;right:0;bottom:0;height:100px;background:${col};color:#fff;font-family:Anton;font-size:46px;text-transform:uppercase;display:flex;align-items:center;justify-content:center">${cap}</div></div>`;
window.EP={scenes:[
{id:'b1',start:'0',html:`<div class="frame full">${img('E1.jpg',E1A+' .52 .56 1.16')}</div>${buka}
 <div class="bub red" style="right:50px;top:450px;font-size:76px;font-weight:800;border-bottom-right-radius:10px" data-i="@balikin" data-a="pop">Balikin uangku sekarang!</div>`,capY:1490},
{id:'b2',start:'@bentar',html:`<div class="frame full">${img('E1.jpg','.52 .56 1.16 .535 .605 2.3','data-k1="@putih" data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <svg class="abs" style="left:0;top:0" width="1080" height="1920"><ellipse data-draw data-t0="@dalam" data-dd=".5" cx="540" cy="955" rx="300" ry="290" fill="none" stroke="#FFD23F" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="title" style="top:268px"><span class="row"><span class="st k" data-i="@dalam" style="font-size:118px">Dalamnya</span></span><span class="row"><span class="st y" data-i="@putih" data-a="stamp" style="font-size:150px" data-r="-2">Putih?</span></span></div>`,capY:1490},
{id:'b3',start:'@padahal',html:`${belah('E0.jpg',0,950,42,'.5 .5 1.0 .56 .7 1.1')}${belah('E1.jpg',964,956,87,'.5 .5 1.08 .53 .48 1.2')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st c" data-i="s+.05">Yang dikirim:</span></span><span class="row"><span class="st y" data-i="@brownies" data-a="stamp" style="font-size:140px">Brownies!</span></span></div>
 <div class="title" style="top:1010px"><span class="row"><span class="st r" data-i="s+.05" style="font-size:84px">Di foto pembeli: putih</span></span></div>`,capY:1490},
{id:'b4',start:'@cerita',html:`${geser('H3.jpg','.5 .5 1.0 .47 .45 1.1',120,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st c" data-i="s+.05">Cerita ini dari</span></span><span class="row"><span class="st y" data-i="@kolom">kolom komentar</span></span></div>`,capY:1440},
{id:'b5',start:'@disukai',html:`<div class="frame full" style="filter:blur(14px) brightness(.5)">${img('H3.jpg','.49 .52 1.24 .49 .52 1.3')}</div><div class="tag">komentar asli, nama disamarkan</div>
 <div class="card" style="left:70px;top:300px;width:940px;height:625px;padding:46px 56px" data-i="s" data-a="up">
  <div class="abs" style="left:56px;top:42px;width:84px;height:84px;border-radius:50%;background:#d9d2c3"></div><div class="abs" style="left:168px;top:54px;width:300px;height:24px;border-radius:12px;background:#d9d2c3"></div><div class="abs" style="left:168px;top:94px;width:180px;height:18px;border-radius:9px;background:#ebe5d8"></div>
  <div style="margin-top:104px;font-weight:700;font-size:50px;line-height:1.28">“...di foto keliatan base cake-nya <span style="background:linear-gradient(transparent 58%,#FFD23F 58%)">putih</span>, padahal seller bikin base cake-nya <span style="background:linear-gradient(transparent 58%,#FFD23F 58%)">brownies</span>.”</div>
  <div class="abs" style="left:56px;bottom:32px;display:flex;align-items:center;gap:26px"><span>${ICON.heart}</span><span style="font-family:Anton;font-size:124px;line-height:1" data-count="0|9500|rb" data-c0="s+.1" data-c1="@lebih"></span><span style="font-weight:700;font-size:50px;color:#77756d">suka</span></div></div>`},
{id:'b6',start:'@fotonya',html:`<div class="frame full">${img('E1.jpg','.52 .56 1.1 .52 .56 1.28')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="stamp" style="left:104px;top:340px;font-size:132px" data-i="@diduga" data-a="stamp" data-r="-6">Diduga foto AI</div>`,capY:1490},
{id:'b7',start:'@bulan',html:`${geser('E2.jpg','.5 .5 1.12 .5 .5 1.0',-110,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st k" data-i="s+.05" >Wales, bulan lalu</span></span><span class="row"><span class="st r" data-i="@mug">Foto mug pecah</span></span></div>${sumber('Laporan BBC, 29 November 2026',1530)}`,capY:1410},
{id:'b8',start:'@kata',html:`${geser('E2.jpg','.5 .5 1.0 .5 .5 1.0',-110)}<div class="tag">gambar AI, ilustrasi</div>
 <svg class="abs" style="left:0;top:-110px" width="1080" height="1920"><g fill="none" stroke="#E6332D" stroke-width="13" stroke-linecap="round" stroke-dasharray="34 30" data-i="@pecahannya" data-a="fade" data-d=".4"><ellipse cx="715" cy="735" rx="285" ry="62"/><path d="M430 740 L446 1290 Q452 1400 560 1408 L870 1408 Q978 1400 984 1290 L1000 740"/></g></svg>
 ${[[600,962,140],[752,970,150],[905,985,140],[925,760,120]].map(([x,y,s],i)=>`<div class="abs" style="left:${x-60}px;top:${y-s*.6}px;width:120px;text-align:center;font-family:Anton;font-size:${s}px;line-height:1.2;color:#E6332D" data-i="@nggak+${i*.16}" data-a="pop">?</div>`).join('')}
 <div class="title" style="top:268px"><span class="row"><span class="st k" data-i="@pecahannya">Pecahannya kurang</span></span><span class="row"><span class="st r" data-i="@jadi">Sisanya ke mana?</span></span></div>`,capY:1440},
{id:'b9',start:'@di',html:`${geser('E3.jpg','.5 .5 1.06 .5 .5 1.0',-130,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st k" data-i="s+.05">China, Nov 2025</span></span></div>
 <div class="abs" style="right:60px;top:186px;background:var(--red);color:#fff;font-weight:800;font-size:36px;padding:10px 22px;border-radius:10px;display:flex;gap:14px;align-items:center;z-index:30" data-i="@video" data-a="pop"><svg width="26" height="30"><path d="M0 0L26 15L0 30z" fill="#fff"/></svg>video pembeli</div>
 <div class="title" style="top:900px"><span class="row"><span class="st r" data-i="@mati" data-a="stamp" data-r="-4" style="font-size:130px">Katanya mati</span></span></div>`,capY:1440},
{id:'b10',start:'@tapi',html:`${geser('E3.jpg','.5 .5 1.0 .5 .5 1.0',-130)}<div class="tag">gambar AI, ilustrasi</div>
 ${kaki.map(([x,y],i)=>{const r=i==8?56:36;return `<div class="abs" style="left:${x-r}px;top:${y+370-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;background:${i==8?'var(--red)':'var(--yellow)'};color:${i==8?'#fff':'var(--ink)'};font-family:Anton;font-size:${i==8?78:46}px;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(0,0,0,.35);z-index:${i==8?9:5}" data-i="${i==8?'@sembilan':'s+'+(.1+i*.11)}" data-a="${i==8?'stamp':'pop'}" data-d=".22">${i+1}</div>`}).join('')}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@sembilan" data-a="stamp" style="font-size:120px">Kakinya 9?!</span></span></div>${sumber('normalnya 8, belum termasuk capit',440)}`,capY:1440},
{id:'b11',start:'@pembelinya',html:`<div class="frame full" style="filter:blur(18px) brightness(.3)">${img('E3.jpg','.5 .5 1.1 .5 .5 1.2')}</div>
 <div class="title" style="top:330px"><span class="row"><span class="st r" data-i="@ditahan" style="font-size:128px">Ditahan polisi</span></span></div>
 <div class="abs" style="left:0;right:0;top:530px;text-align:center;font-family:Anton;font-size:560px;line-height:1.15;color:#fff" data-i="@delapan" data-a="stamp">8</div>
 <div class="title" style="top:1130px"><span class="row"><span class="st c" data-i="@hari" style="font-size:112px">hari</span></span></div>${sumber('China Daily, 12 Desember 2025')}`},
{id:'b12',start:'@repotnya',html:`${geser('H6.jpg','.5 .5 1.0 .5 .5 1.04',100,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@ada" style="font-size:96px">Yang jujur juga ada</span></span></div>`,capY:1140},
{id:'b13',start:'@salah',html:`<div class="frame full">${img('H6.jpg','.5 .48 1.08 .47 .44 1.32','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st k" data-i="s+.05">Salah tuduh?</span></span><span class="row"><span class="st r" data-i="@kehilangan">Pelanggan hilang</span></span></div>`,capY:1140},
{id:'b14',start:'@jadi',html:`${geser('H7.jpg','.5 .5 1.0 .47 .47 1.1',130,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st c" data-i="@refund" data-o="@cek">Jangan refund dulu</span></span><span class="row"><span class="st c" data-i="@marah" data-o="@cek">Jangan marah dulu</span></span></div>
 <div class="title" style="top:300px"><span class="row"><span class="st y" data-i="@cek" data-a="stamp" style="font-size:150px">Cek 3 hal</span></span></div>`,capY:1440},
{id:'b15',start:'@satu',bg:'cream',html:`<div class="tag">gambar AI, ilustrasi</div><div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s">1. Cocokkan</span></span></div>
 ${kartu(60,'E0.jpg',66,'Yang dikirim','var(--ink)','.5 .5 1.0 .6 .6 1.7','@fotonya')}${kartu(554,'E1.jpg',66,'Foto pembeli','var(--red)','.5 .5 1.0 .54 .5 1.7','@fotonya+.15')}
 <div class="abs" style="left:60px;top:1140px;width:960px;display:flex;justify-content:space-between;font-family:Anton;font-size:60px;text-transform:uppercase">${[['warnanya','Warna','no'],['isinya','Isi','no'],['jumlahnya','Jumlah','ok']].map(([w,l,k])=>`<span style="display:flex;gap:18px;align-items:center;background:#fff;padding:12px 30px 14px 16px;border-radius:50px" data-i="@${w}" data-a="pop">${ICON[k](66)}${l}</span>`).join('')}</div>`,capY:1330},
{id:'b16',start:'@dua',bg:'cream',html:`<div class="tag">tampilan digambar ulang, foto AI</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@tanya" style="font-size:92px">2. Masukkan ke Gemini</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@tanya" style="font-size:92px">2. Tanya ini:</span></span></div>
 <div class="card" style="left:60px;top:400px;width:960px;height:830px;border-radius:44px;border:3px solid var(--line)" data-i="s" data-a="up">
  <div class="abs" style="left:44px;top:30px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>
  <div class="abs" style="right:44px;top:34px;width:260px;height:260px;border-radius:32px;overflow:hidden;background:url(${A}E1.jpg) 50% 62%/115%" data-i="@masukkan" data-a="pop"></div>
  <div class="abs" style="right:44px;top:314px;width:740px;box-sizing:border-box;background:#EEE9DD;border-radius:46px 46px 12px 46px;padding:30px 42px 34px" data-i="@tanya" data-a="pop"><div style="font-weight:700;font-size:56px;line-height:1.25;min-height:70px" data-type data-t0="@gambar" data-t1="@AI+.3">Gambar ini dibuat atau diedit pakai AI?</div></div>
  <div class="abs" style="left:36px;right:36px;bottom:30px;height:104px;border-radius:52px;background:var(--cream);box-shadow:0 0 0 2px var(--line)"><div class="abs" style="left:12px;top:10px">${ICON.plus}</div><div class="abs" style="left:122px;top:27px;font-weight:600;font-size:38px;color:#8b8a84">Minta Gemini</div></div></div>`},
{id:'b17',start:'@nggak',bg:'cream',html:`<div class="tag">jawaban Gemini 25 Des 2026, digambar ulang</div>
 <div class="card" style="left:60px;top:262px;width:960px;box-sizing:border-box;border-radius:44px;border:3px solid var(--line);padding:28px 44px 36px" data-i="s" data-a="fade">
  <div style="font-weight:700;font-size:40px;color:#77756d">Gemini</div>
  <div style="margin-top:16px;font-weight:600;font-size:46px;line-height:1.3">Ya, sebagian besar atau seluruh gambar ini dibuat atau diedit menggunakan <b style="font-weight:800;background:linear-gradient(transparent 58%,#FFD23F 58%)">AI Google</b>.</div>
  <div style="margin-top:14px;font-weight:500;font-size:36px;line-height:1.32;color:#55544e">Pemeriksaan mendeteksi adanya tanda air digital (<b>SynthID</b>)…</div></div>
 <div class="title" style="top:770px"><span class="row"><span class="st k" data-i="@nggak" style="font-size:88px">Nggak ketemu tandanya?</span></span></div>
 <div class="title" style="top:1000px"><span class="row"><span class="st r" data-i="@belum" style="font-size:112px">Belum tentu asli</span></span></div>
 <div class="title" style="top:1164px"><span class="row"><span class="st y" data-i="@dikenali" style="font-size:76px">Terutama kenal AI Google</span></span></div>
 <div class="src" style="top:1500px">Login dulu, jatah cek harian terbatas<br>Sumber: Bantuan Google</div>`,capY:1400},
{id:'b18',start:'@tiga',html:`${geser('H11.jpg','.5 .5 1.0 .48 .46 1.04',340,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s">3. Minta barangnya</span></span><span class="row"><span class="st y" data-i="@balik">dikirim balik</span></span></div>
 <div class="stamp" style="left:90px;top:1300px;font-size:96px" data-i="@paling" data-o="@minta" data-a="stamp" data-r="-8">Paling kuat!</div>`,capY:1180},
{id:'b19',start:'@memang',html:`${geser('H12.jpg','.5 .5 1.0 .5 .48 1.04',210)}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="s+.03">Memang rusak?</span></span><span class="row"><span class="st g" data-i="@ganti" data-a="stamp">Ganti</span></span></div>`,capY:1480},
{id:'b20',start:'@ngotot',bg:'cream',html:`<div class="tag">chat ilustrasi</div>
 <div class="bub me" style="right:60px;top:480px;font-size:56px;max-width:760px" data-i="s" data-a="up" data-d=".2">Kuenya tolong dikirim balik dulu ya, Kak</div>
 <div class="bub in" style="left:60px;top:740px;font-size:62px;font-weight:700;max-width:900px" data-i="@nggak" data-a="up" data-d=".25">Nggak mau! Refund aja!</div>
 <div class="abs" style="left:70px;top:880px;font-weight:600;font-size:40px;color:#77756d" data-i="@balikin" data-a="fade">sedang mengetik...</div>
 <div class="title" style="top:268px"><span class="row"><span class="st r" data-i="@boleh" data-a="stamp" style="font-size:140px" data-r="-2">Boleh curiga</span></span></div>`},
{id:'b21',start:'@mulai',html:`<div class="frame full">${img('H13.jpg','.5 .5 1.0 .5 .5146 1.03','data-ke="io"')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s+.05" style="font-size:112px">Foto dulu,</span></span><span class="row"><span class="st y" data-i="@sebelum" style="font-size:112px">baru kirim</span></span></div>`,capY:1275},
{id:'b22',start:'@simpan',html:`${geser('H3.jpg','.5 .5 1.0 .47 .47 1.12',150)}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:268px"><span class="row"><span class="st y" data-i="s" style="font-size:130px">Simpan dulu</span></span></div>
 <div class="abs" style="left:0;right:0;top:470px;text-align:center" data-i="@video" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>
 <div class="frame" style="left:0;top:0;width:1080px;height:1920px;z-index:40" data-i="@HP-mu" data-a="rise" data-d=".45"><div class="frame full">${img('E1.jpg',E1A+' '+E1A)}</div>${buka}</div>`,capY:1490}
]};
