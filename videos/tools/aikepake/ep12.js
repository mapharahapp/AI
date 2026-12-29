/* Episode 12: Pesan 30 Kotak, Masa Nggak Bisa Setengah Harga?! (balasan pembeli yang nawar sadis, ditulis Gemini) */
const RP='R<span style="text-transform:none">p</span>';
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const TAGH='<div class="tag">gambar AI, ilustrasi · harga contoh</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const coret=(d,t0,c='#E6332D',w=18,dd=.3)=>svg(`<path data-draw data-t0="${t0}" data-dd="${dd}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`);
/* label harga dari karton, ada lubang talinya */
const LABEL=(t,w=560,h=170,fs=120,bg='#fff',c='#17181C')=>`<div style="position:relative;width:${w}px;height:${h}px;background:${bg};border-radius:26px 26px 26px 26px;clip-path:polygon(9% 0,100% 0,100% 100%,9% 100%,0 50%);font-family:Anton;font-size:${fs}px;line-height:${h-8}px;text-align:center;color:${c};padding-left:36px">${t}<i class="abs" style="left:38px;top:${h/2-15}px;width:30px;height:30px;border-radius:50%;background:#7c7a70"></i></div>`;
const KOTAK=`<svg width="138" height="116" viewBox="0 0 138 116"><path d="M8 46h122l-10 62H18z" fill="#c99a63" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/><path d="M14 46 26 8h86l12 38z" fill="#dcb380" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/><path d="M24 46c4-20 40-24 46-2z" fill="#fff" stroke="#17181C" stroke-width="4"/><path d="M74 46c2-22 38-22 42 0z" fill="#d9822b" stroke="#17181C" stroke-width="4"/></svg>`;
const kartu=(isi,h=800,bawah='',y=420)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:106px;width:866px;font-weight:700;font-size:58px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:32px">${ICON.plus}</div>${bawah}</div>`;
/* perintah yang diuji di HP 29 Des 2026 */
const Q1='Pembeli minta 30 nasi kotak, Rp7.500 per kotak.';
const Q2='Harga normalku Rp15.000, modalku Rp11.000.';
const Q3a='Tulis balasan yang ramah: tolak harganya, ',Q3b='tawarkan dua pilihan yang tetap untung.';
const Q4='Jangan sebut modalku.';
const ST='background:#FFD23F;box-shadow:0 0 0 7px #FFD23F;border-radius:4px';
const SIMPAN='<svg width="140" height="176" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const KERTAS=(isi,y=440,h=800)=>`<div class="abs" style="left:110px;top:${y}px;width:860px;height:${h}px;background:repeating-linear-gradient(#fffdf6 0 116px,#b9cbe0 116px 120px);border-radius:10px;box-shadow:0 18px 50px rgba(23,24,28,.2);transform:rotate(-1.2deg)"><i class="abs" style="left:96px;top:0;bottom:0;width:4px;background:#efb1ac"></i>${isi}</div>`;
const tulis=(t,x,y,a,c='#1d3a86',fs=170,d=.45)=>`<div class="abs" style="left:${x}px;top:${y}px;font-family:Caveat;font-weight:700;font-size:${fs}px;line-height:1;color:${c};white-space:nowrap;padding:0 20px 10px 0" data-i="${a}" data-a="wipe" data-d="${d}">${t}</div>`;
const balas=(no,nama,harga,a,a2,ket='')=>`<div class="abs" style="left:70px;top:300px;width:900px;border-radius:44px;border-bottom-right-radius:10px;background:#d9f2dd;padding:32px 46px 38px;box-shadow:0 14px 40px rgba(23,24,28,.3);z-index:20" data-i="${a}" data-a="pop"><div style="font-weight:800;font-size:64px">${no}. ${nama}</div><div style="font-family:Anton;font-size:190px;line-height:1.12;color:#17181C" data-i="${a2}" data-a="stamp">${harga}</div>${ket}</div>`;
const hitung=(y,nama,isi,c,a,ikon='')=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:360px;border-radius:40px;border:8px solid ${c};padding:30px 44px" data-i="${a}" data-a="up"><div style="font-weight:800;font-size:56px">${nama}</div><div style="font-family:Anton;font-size:120px;line-height:1.1;margin-top:26px;white-space:nowrap">${isi}</div>${ikon}</div>`;
window.EP={scenes:[
{id:'w1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .46 .54 1.09','',TAGH)}${SERI}
 <div class="title" style="top:270px"><span class="row"><span class="st y" data-r="-1" style="font-size:132px;transform:rotate(-1deg)">Setengah harga?!</span></span></div>
 <div class="abs" style="left:70px;top:480px;z-index:19">${LABEL('Rp15.000',500,150,108)}</div>${coret('M150 610C260 560 420 540 540 500','@setengah','#E6332D',18,.2)}
 <div class="abs" style="left:540px;top:520px;z-index:22" data-i="@setengah+.12" data-a="stamp" data-r="4">${LABEL('Rp7.500',480,166,126,'#E6332D','#fff')}</div>`,capY:1480},
{id:'w2',start:'@rani',html:`${foto('H2.jpg','.5 .5 1.0 .5 .54 1.08')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Rani jualan</span></span><span class="row"><span class="st y" data-i="@nasi" data-a="stamp" style="font-size:132px">Nasi kotak</span></span></div>`,capY:1180},
{id:'w3',start:'@harganya',html:`${foto('H2.jpg','.5 .74 1.55 .5 .78 1.75','data-ke="io"',TAGH)}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:124px">Harga ${RP}15.000</span></span><span class="row"><span class="st k" data-i="@modalnya" data-a="stamp" style="font-size:124px">Modal ${RP}11.000</span></span></div>`,capY:1090},
{id:'w4',start:'@bu',bg:'cream',html:`${tag('chat contoh, digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@nawar" data-a="stamp" data-r="-2" style="font-size:124px">Nawar ${RP}7.500</span></span></div>
 <div class="abs" style="left:60px;top:500px;width:120px;height:120px;border-radius:50%;background:#7a3f86" data-i="s" data-a="pop"><svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="46" r="21" fill="#fff"/><path d="M22 104a38 34 0 0 1 76 0z" fill="#fff"/></svg></div>
 <div class="bub in" style="left:210px;top:500px;font-size:64px;max-width:none;white-space:nowrap;padding:36px 42px" data-i="s+.08" data-a="pop">Bisa pesan <b style="font-weight:800">30 kotak</b>?</div>
 <div class="bub in" style="left:210px;top:690px;font-size:64px;max-width:none;white-space:nowrap;padding:36px 42px" data-i="@rp7500" data-a="pop"><b style="font-weight:800;color:var(--red)">Rp7.500</b> aja, ya</div>
 <div class="bub in" style="left:210px;top:880px;font-size:64px;max-width:none;white-space:nowrap;padding:36px 42px" data-i="@buat" data-a="pop">Buat malam tahun baru</div>`},
{id:'w5',start:'@30',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@rezeki" style="font-size:132px"><span data-count="1|30|0" data-c0="s" data-c1="@kotak>"></span> kotak!</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@rezeki" data-a="stamp" data-r="-2" style="font-size:124px">Rezeki nomplok?</span></span></div>
 ${[...Array(30)].map((_,i)=>`<div class="abs" style="left:${62+(i%6)*163}px;top:${510+Math.floor(i/6)*142}px" data-i="s+${(.02+i*.035).toFixed(3)}" data-a="down" data-d=".2">${KOTAK}</div>`).join('')}`},
{id:'w6',start:'@coba',bg:'cream',html:`${tag('angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Tiap kotak:</span></span></div>
 ${KERTAS(tulis('7.500',330,60,'@hitung')+tulis('− 11.000',190,220,'@tiap')+`<i class="abs" style="left:150px;top:420px;width:580px;height:9px;background:#1d3a86;border-radius:5px" data-i="@kotak" data-a="wipe"></i>`+tulis('− 3.500',160,480,'@rp3500','#E6332D',200))}
 ${svg('<path data-draw data-t0="@rp3500+.35" data-dd=".4" d="M236 1050C220 910 400 872 560 876C780 882 930 930 912 1046C896 1150 680 1176 520 1166C350 1156 226 1130 250 1000" fill="none" stroke="#E6332D" stroke-width="13" stroke-linecap="round"/>')}`},
{id:'w7',start:'@kali',html:`${geser('H3.jpg','.5 .5 1.0 .5 .54 1.08',150)}${tag('gambar AI, ilustrasi · angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:124px">3.500 &times; 30 =</span></span></div>
 <div class="stamp" style="left:96px;top:1010px;font-size:190px;padding:10px 34px 18px" data-i="@rp105000" data-a="stamp" data-r="-4">−${RP}105.000</div>`,capY:1370},
{id:'w8',start:'@makin',html:`${foto('H3.jpg','.5 .8 1.45 .5 .86 1.75','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:132px">Makin laris</span></span><span class="row"><span class="st r" data-i="@tekor" data-a="stamp" data-r="-2" style="font-size:132px">makin tekor</span></span></div>`,capY:1480},
{id:'w9',start:'@mau',html:`${foto('H4.jpg','.5 .5 1.0 .54 .5 1.12')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:102px">Nggak enak nolaknya</span></span></div>`,capY:1240},
{id:'w10',start:'@ngetik',bg:'cream',html:`${tag('contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@dihapus" style="font-size:124px">Ngetik...</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@dihapus" data-a="stamp" style="font-size:124px">Hapus lagi</span></span></div>
 <div class="bub in" style="left:60px;top:500px;font-size:78px;padding:36px 48px"><b style="font-weight:800;color:var(--red)">Rp7.500</b> aja, ya</div>
 <div class="card" style="left:60px;top:860px;width:960px;height:230px;border-radius:115px;border:4px solid var(--line)"><div class="abs tk" style="left:70px;top:58px;font-weight:700;font-size:92px;line-height:1.15;white-space:nowrap"></div><div class="abs" style="right:44px;top:66px;opacity:.35">${ICON.send}</div></div>`,
 update(t,s){const T='Maaf Bu, ',a=at('@ngetik',s),b=at('@maaf>',s),c=at('@dihapus',s)+.1,d=at('@lagi>',s)-.1;const k=t<c?clamp((t-a)/(b-a)):1-clamp((t-c)/(d-c));s.el.querySelector('.tk').innerHTML=T.slice(0,Math.round(k*T.length))+(Math.floor(t*2.6)%2?'':'<b style="color:var(--red);font-weight:400">|</b>')}},
{id:'w11',start:'@suruh',bg:'cream',html:`${tag('tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:104px">Biar Gemini yang nulis</span></span></div>
 <div class="abs" style="inset:0" data-i="s" data-a="right" data-d=".35">${kartu(`<span data-type data-t0="@pembeli" data-t1="@rp7500>">${Q1}</span>`)}</div>
 <div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>`},
{id:'w12',start:'@harga',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang · angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Kasih angkanya</span></span></div>
 ${kartu(`${Q1} <span style="background:linear-gradient(transparent 60%,#a9e2bf 60%)" data-type data-t0="@harga" data-t1="@rp11000>">${Q2}</span>`)}`},
{id:'w13',start:'@tulis',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang · angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@tawarkan" style="font-size:112px">Tolak harganya</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@tawarkan" data-a="stamp" style="font-size:112px">Kasih 2 pilihan</span></span></div>
 ${kartu(`${Q1} ${Q2} <span data-type data-t0="@tulis" data-t1="@harganya>">${Q3a}</span><span style="background:linear-gradient(transparent 60%,#a9e2bf 60%)" data-type data-t0="@tawarkan" data-t1="@untung>">${Q3b}</span>`)}`},
{id:'w14',start:'@jangan',html:`${geser('H5.jpg','.5 .5 1.0 .46 .5 1.1',170)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:132px">Jangan sebut</span></span><span class="row"><span class="st y" data-i="@modalku" data-a="stamp" data-r="-2" style="font-size:132px">Modalku</span></span></div>
 <div class="stamp" style="left:600px;top:1100px;font-size:110px;z-index:23" data-i="@wajib" data-a="stamp" data-r="-7">Wajib!</div>`,capY:1480},
{id:'w15',start:'@sekali',bg:'cream',html:`${tag('ilustrasi · angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Modal kebaca?</span></span><span class="row"><span class="st r" data-i="@nawarnya" data-a="stamp" data-r="-2" style="font-size:112px">Ditawar lagi</span></span></div>
 <div class="abs" style="left:120px;top:985px;width:840px;height:34px;border-radius:17px;background:#d9d2c2"></div><div class="abs isi" style="left:300px;top:985px;height:34px;border-radius:17px;background:var(--red)"></div>
 <div class="abs" style="left:100px;top:1090px;width:400px;text-align:center" data-i="@modalmu" data-a="pop"><div style="font-weight:800;font-size:46px;color:#55544e">Modal</div><div style="font-family:Anton;font-size:104px;line-height:1.1">Rp11.000</div></div><i class="abs" style="left:294px;top:950px;width:12px;height:104px;background:var(--ink)" data-i="@modalmu" data-a="fade"></i>
 <div class="abs" style="left:600px;top:1090px;width:400px;text-align:center"><div style="font-weight:800;font-size:46px;color:#55544e">Hargamu</div><div style="font-family:Anton;font-size:104px;line-height:1.1">Rp15.000</div></div>
 <div class="abs kn" style="top:932px;width:140px;height:140px;border-radius:50%;background:var(--red);border:12px solid #fff;box-shadow:0 12px 30px rgba(23,24,28,.35);z-index:12"></div>
 <div class="abs tw" style="top:700px;width:400px;height:180px;border-radius:36px;background:var(--red);color:#fff;text-align:center;font-weight:800;font-size:50px;line-height:1.15;padding-top:32px;z-index:12">Tawaran<br>berikutnya</div>`,
 update(t,s){const a=at('@nawarnya',s),p=E3.io(clamp((t-a)/.7)),x=800-420*p,q=s.el.querySelector.bind(s.el);q('.kn').style.left=(x-70)+'px';q('.tw').style.left=clamp(x-200,60,620)+'px';q('.isi').style.width=(x-300)+'px'}},
{id:'w16',start:'@ini',html:`${foto('H6.jpg','.5 .5 1.0 .3 .8 1.35','data-ke="io" data-k1="@lengkap>"',tag('gambar AI, ilustrasi · jawaban Gemini, dipendekkan'))}
 ${balas(1,'Isi lengkap','Rp13.500','@isi','@rp13500')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" data-o="@isi" style="font-size:124px">Ini jawabannya</span></span></div>`,capY:1500},
{id:'w17',start:'@atau',html:`${foto('H6.jpg','.3 .8 1.35 .74 .8 1.35','data-ke="io" data-k1="@rp10000"',tag('gambar AI, ilustrasi · jawaban Gemini, dipendekkan'))}
 ${balas(2,'Paket hemat','Rp10.000','@paket','@rp10000','<div style="font-weight:600;font-size:42px;color:#3d4a40;margin-top:6px">nasi, lauk utama, sambal atau lalapan</div>')}
 <div class="abs" style="left:150px;top:745px;border-radius:44px;border-bottom-right-radius:10px;background:#d9f2dd;padding:24px 40px 28px;font-weight:800;font-size:52px;white-space:nowrap;box-shadow:0 14px 40px rgba(23,24,28,.3);z-index:20" data-i="@opsi" data-a="pop">Opsi mana yang paling cocok?</div>`,capY:1500},
{id:'w18',start:'@eits',html:`${foto('H7.jpg','.5 .5 1.0 .5 .52 1.12','',tag('gambar AI, ilustrasi · angka contoh'))}
 <div class="title" style="top:290px"><span class="st r" data-i="s" data-o="@rp10000" data-a="stamp" data-r="-4" style="font-size:250px">Eits!</span></div>
 <div class="abs" style="left:110px;top:270px;width:860px;background:#fff;border-radius:44px;padding:24px 0 34px;text-align:center;box-shadow:0 14px 40px rgba(23,24,28,.3);z-index:20" data-i="@rp10000" data-a="pop"><div style="font-family:Anton;font-size:110px;line-height:1.2">10.000 − 11.000</div><div style="font-family:Anton;font-size:180px;line-height:1.1;color:var(--red)" data-i="@bawah" data-a="stamp">= −1.000?!</div></div>`,capY:1480},
{id:'w19',start:'@hitung',bg:'cream',html:`${tag('angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Hitung dulu</span></span></div>
 ${hitung(440,'Isi lengkap','13.500 − 11.000 <span style="color:var(--green)">= +2.500</span>','#1E9E5A','s+.05',`<div class="abs" style="right:36px;top:24px">${ICON.ok(92)}</div>`).replace('font-size:120px','font-size:90px')}
 ${hitung(850,'Paket hemat','10.000 − <span style="color:var(--red)">modal baru?</span>','#E6332D','@paket').replace('font-size:120px','font-size:90px')}`},
{id:'w20',start:'@kalau',html:`${foto('H8.jpg','.42 .5 1.12 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@tetap" data-o="@ya" style="font-size:124px">Tetap pergi?</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@ya" data-a="stamp" data-r="-2" style="font-size:160px">Ya sudah</span></span></div>`,capY:1290},
{id:'w21',start:'@ramah',html:`${foto('H8.jpg','.62 .5 1.2 .68 .5 1.55','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:132px">Ramah gratis</span></span><span class="row"><span class="st r" data-i="@nasinya" data-a="stamp" data-r="-2" style="font-size:132px">Nasinya nggak</span></span></div>`,capY:1400},
{id:'w22',start:'@simpan',bg:'cream',html:`${tag('contoh balasan')}
 <div class="title" style="top:262px;right:180px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">Simpan balasannya</span></span></div>
 <div class="abs" style="left:880px;top:236px;z-index:22" data-i="s+.1" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:450px;width:960px;border-radius:50px;border-bottom-right-radius:12px;background:#d9f2dd;padding:44px 52px 48px;box-shadow:0 14px 40px rgba(23,24,28,.16);font-weight:700;font-size:58px;line-height:1.32" data-i="s" data-a="up" data-d=".25">Maaf Bu, harga segitu belum bisa. Ada 2 pilihan:<div style="margin-top:26px;font-weight:800">1. Isi lengkap Rp13.500</div><div style="font-weight:800">2. Paket hemat Rp<span style="display:inline-block;width:210px;border-bottom:8px solid var(--red)">&nbsp;</span></div><div style="margin-top:26px">Opsi mana yang paling cocok, Bu?</div></div>
 <div class="src" style="top:1130px;font-size:38px;font-weight:700;color:var(--red)">Isi harganya setelah modalnya kamu hitung</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@soalnya" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`},
{id:'w23',start:'@ada',lead:.02,html:`${foto('H1.jpg','.38 .5 1.45 .5 .5 1.0','data-ke="io"',TAGH)}
 <div class="title" style="top:270px"><span class="row"><span class="st k" data-i="@datang" data-o="e-.35" style="font-size:112px">Ada yang datang...</span></span></div>
 <div class="title" style="top:270px"><span class="row"><span class="st y" data-i="e-.3" data-a="fade" data-d=".15" data-r="-1" style="font-size:132px">Setengah harga?!</span></span></div>
 <div class="abs" style="left:70px;top:480px;z-index:19" data-i="e-.3" data-a="fade" data-d=".15">${LABEL('Rp15.000',500,150,108)}</div>`,capY:1480}
]};
