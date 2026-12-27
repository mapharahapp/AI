/* Episode 07: Paling Laku Belum Tentu Paling Untung (suruh AI menanyai biaya jualanmu) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
fmt.rp=v=>Math.round(v/10)*10>=1000?(Math.round(v/10)*10).toLocaleString('id-ID'):String(Math.round(v));
const kartu=(isi,bawah='')=>`<div class="card" style="left:60px;top:410px;width:960px;height:830px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:40px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>
 <div class="abs" style="left:52px;top:112px;width:860px;font-weight:700;font-size:56px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div>${bawah}</div>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const titik=c=>`<i style="flex:none;width:30px;height:30px;border-radius:50%;background:${c};margin-right:20px"></i>`;
/* hitungan contoh: satu pesanan satu bungkus, tanpa voucher */
const HIT=[['Harga jual','20.000','#17181C','s'],['Bahan','− 9.000','#FFD23F','s+.3'],['Kemasan','− 2.000','#a8703a','s+.55'],['Admin 10%','− 2.000','#E6332D','s+.8'],['Gratis ongkir 9,5%','− 1.900','#E6332D','s+1.05'],['Proses pesanan','− 1.250','#E6332D','s+1.3']];
window.EP={scenes:[
{id:'r1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .5 .46 1.07')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" style="font-size:112px">“Laku 50 bungkus,</span></span></div>
 <div class="title" style="top:414px"><span class="st r" data-i="@kok" data-a="stamp" data-r="-2" style="font-size:88px">kok untungnya segini?”</span></div>`,capY:1330},
{id:'r2',start:'@rani',html:`${foto('H2.jpg','.5 .5 1.0 .5 .46 1.1','','<div class="tag">gambar AI, ilustrasi · angka contoh</div>')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@20000" data-a="stamp" style="font-size:108px">Harga 20.000</span></span><span class="row"><span class="st c" data-i="@bahannya" data-a="stamp" style="font-size:108px">Bahan 9.000</span></span></div>`,capY:1330},
{id:'r3',start:'@jadi',html:`${foto('H2.jpg','.48 .42 1.3 .47 .4 1.45','','<div class="tag">gambar AI, ilustrasi · angka contoh</div>')}
 <div class="abs" style="left:110px;top:262px;width:860px;background:#fff;border-radius:70px;padding:30px 0 40px;text-align:center;box-shadow:0 14px 40px rgba(23,24,28,.3)" data-i="s" data-a="pop"><div style="font-weight:800;font-size:60px;color:#55544e">20.000 − 9.000</div><div style="font-family:Anton;font-size:150px;line-height:1.05;color:var(--green)" data-i="@untungnya" data-a="stamp">= 11.000</div></div>
 <i class="abs" style="left:560px;top:590px;width:56px;height:56px;border-radius:50%;background:#fff" data-i="s" data-a="pop"></i><i class="abs" style="left:520px;top:664px;width:32px;height:32px;border-radius:50%;background:#fff" data-i="s" data-a="pop"></i>`,capY:1330},
{id:'r4',start:'@padahal',html:`<div class="tag" style="background:rgba(255,255,255,.14)">dicek 27 Des 2026</div>
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@sejak" style="font-size:104px">Sejak 1 Desember</span></span><span class="row"><span class="st r" data-i="@naik" data-a="stamp" data-r="-2" style="font-size:124px">Potongan naik</span></span></div>
 <div class="abs" style="left:400px;top:590px;width:280px;height:310px;border-radius:30px;background:#fff;overflow:hidden;text-align:center" data-i="@1" data-a="pop"><div style="height:92px;background:var(--red);color:#fff;font-family:Anton;font-size:56px;line-height:90px;letter-spacing:2px">DES 2026</div><div style="font-family:Anton;font-size:200px;line-height:210px">1</div></div>
 <div class="card" style="left:60px;top:990px;width:960px;height:250px;padding:36px 50px;background:var(--cream)" data-i="@potongan" data-a="up"><div style="font-weight:800;font-size:56px">Program Gratis Ongkir XTRA</div><div style="font-weight:600;font-size:38px;color:#55544e;margin-top:14px;line-height:1.3">Untuk penjual non-Mall. Programnya opsional.</div></div>
 <div class="src" style="top:1440px">TakarLaba dan Flexeet, merujuk artikel resmi Shopee</div>`},
{id:'r5',start:'@buat',bg:'cream',html:`<div class="tag">dicek 27 Des 2026</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Makanan ringan</span></span></div>
 <div class="abs" style="left:150px;top:880px;width:320px;height:300px;background:#b9b4a7;border-radius:18px 18px 0 0" data-i="s" data-a="up"></div>
 <div class="abs" style="left:150px;top:690px;width:320px;text-align:center;font-family:Anton;font-size:170px;line-height:1;color:#77756d" data-i="@6" data-a="pop">6%</div>
 <div class="abs bt" style="left:610px;top:880px;width:320px;height:300px;background:var(--red);border-radius:18px 18px 0 0" data-i="@jadi" data-a="fade" data-d=".1"></div>
 <div class="abs lb" style="left:560px;top:690px;width:420px;text-align:center;font-family:Anton;font-size:160px;line-height:1;color:var(--red);white-space:nowrap" data-i="@jadi" data-a="fade" data-d=".1"><span data-count="6|9.5|1," data-c0="@jadi" data-c1="@95>"></span>%</div>
 <div class="abs" style="left:60px;top:1180px;width:960px;height:8px;background:var(--ink)"></div>
 <div class="abs" style="left:150px;top:1200px;width:320px;text-align:center;font-weight:800;font-size:44px;color:#77756d">dulu</div><div class="abs" style="left:560px;top:1200px;width:420px;text-align:center;font-weight:800;font-size:44px">sejak 1 Des 2026</div>
 <div class="src" style="top:1440px">Ukuran biasa, penjual non-Mall. Mall menyusul 1 Jan 2027.</div>`,
 update(t,s){const a=at('@jadi',s),b=at('@95>',s),p=E3.out(clamp((t-a)/(b-a))),h=300+175*p;const n=s.el.querySelector('.bt');n.style.top=(1180-h)+'px';n.style.height=h+'px';s.el.querySelector('.lb').style.top=(1180-h-178)+'px'}},
{id:'r6',start:'@terus',html:`${foto('H3.jpg','.5 .5 1.0 .55 .58 1.16')}
 <div class="title" style="top:262px"><span class="row" style="display:flex;justify-content:center;gap:18px"><span class="st y" data-i="@plastiknya" data-a="stamp" style="font-size:100px">Plastik?</span><span class="st y" data-i="@lakbannya" data-a="stamp" style="font-size:100px">Lakban?</span></span></div>
 <div class="title" style="top:410px"><span class="row"><span class="st y" data-i="@biaya" data-o="@nggak" data-a="stamp" style="font-size:100px">Biaya admin?</span></span></div>
 <div class="title" style="top:410px"><span class="row"><span class="st r" data-i="@nggak" data-a="stamp" data-r="-2" style="font-size:88px">Nggak pernah kehitung</span></span></div>`,capY:1330},
{id:'r7',start:'@rani',html:`${foto('H4.jpg','.5 .52 1.0 .52 .56 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:100px">Rani buka Gemini</span></span></div>
 <div class="bub me" style="left:140px;top:430px;font-size:72px;font-weight:800;white-space:nowrap;padding:30px 44px" data-i="@tapi" data-a="pop">Untungku berapa?</div>
 <svg class="abs" style="left:0;top:0;z-index:22" width="1080" height="1920"><path data-draw data-t0="@nggak" data-dd=".35" d="M120 524C360 484 700 534 960 494" fill="none" stroke="#E6332D" stroke-width="14" stroke-linecap="round"/></svg>`,capY:1330},
{id:'r8',start:'@berapa',html:`${foto('H4.jpg','.6 .58 1.25 .8 .64 1.75','data-k0="s+.3" data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@dia" style="font-size:104px">Dia suruh AI</span></span><span class="row"><span class="st g" data-i="@yang" data-a="stamp" data-r="-2" style="font-size:124px">yang nanya!</span></span></div>`,capY:1330},
{id:'r9',start:'@ketik',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:104px">Ketik ini:</span></span></div>
 ${kartu(`Aku jualan keripik online, harganya Rp20.000 sebungkus. <span data-type data-t0="@tanyai" data-t1="@ketemu>">Tanyai aku satu per satu sampai semua biaya jualanku ketemu.</span> <span style="background:#FFD23F;box-shadow:0 0 0 6px #FFD23F;border-radius:4px" data-type data-t0="@jangan" data-t1="@dulu>">Jangan hitung dulu.</span>`,`<div class="abs" style="right:40px;bottom:32px" data-i="@dulu" data-a="pop">${ICON.send}</div>`)}`},
{id:'r10',start:'@bahan',bg:'cream',html:`<div class="tag">pertanyaan Gemini 27 Des 2026, diringkas · jawaban contoh</div>
 <div class="bub ai" style="left:60px;top:270px;max-width:820px;font-size:45px" data-i="s" data-a="up" data-d=".2">Berapa biaya <b style="font-weight:800">bahan baku</b> atau harga modal per bungkus untuk keripik, bumbu, dan minyak gorengnya?</div>
 <div class="bub me" style="right:60px;top:566px;font-size:64px;font-weight:800;white-space:nowrap" data-i="@gampang" data-a="pop">9.000</div>
 <div class="abs" style="right:330px;top:586px" data-i="@gampang+.2" data-a="pop">${ICON.ok(84)}</div>
 <div class="bub ai" style="left:60px;top:740px;max-width:820px;font-size:45px" data-i="@kardus" data-a="up" data-d=".2">Bagaimana dengan <b style="font-weight:800">kardus luar, bubble wrap, lakban,</b> dan kertas resi?</div>
 <div class="bub me" style="right:60px;top:1000px;font-size:64px;font-weight:800;white-space:nowrap" data-i="@mulai" data-a="pop">Hmm...</div>
 <div class="title" style="top:1090px;right:340px"><span class="st y" data-i="@mulai" data-a="stamp" data-r="-4" style="font-size:80px">Mulai mikir</span></div>`},
{id:'r11',start:'@gas',html:`${foto('H5.jpg','.5 .5 1.0 .5 .46 1.1','','<div class="tag">gambar AI, ilustrasi · pertanyaan dari uji 27 Des, diringkas</div>')}
 <div class="bub ai" style="left:50px;top:262px;max-width:860px;font-size:50px;font-weight:700" data-i="s" data-a="pop">Biaya <b style="font-weight:800">gas elpiji</b>, listrik, dan penyusutan alat sudah termasuk?</div>
 <div class="stamp" style="left:60px;top:1060px;font-size:170px" data-i="@diem" data-a="stamp" data-r="-6">Diem.</div>`,capY:1330},
{id:'r12',start:'@terus',bg:'cream',html:`<div class="tag">contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Potongan toko</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:560px;padding:30px 56px;border-radius:44px" data-i="s" data-a="up" data-d=".2">${[['Admin','kira-kira 5%?'],['Gratis ongkir','3 persenan?'],['Proses','seribuan?']].map(([a,b],i)=>`<div style="display:flex;justify-content:space-between;align-items:center;height:166px;${i?'border-top:3px solid #e6e1d5':''}"><span style="font-weight:800;font-size:56px">${a}</span><span style="font-family:Caveat;font-weight:700;font-size:88px;color:#1d3a86">${b}</span></div>`).join('')}</div>
 <svg class="abs" style="left:0;top:0;z-index:20" width="1080" height="1920">${[0,1,2].map(i=>`<path data-draw data-t0="@jangan+${(i*.12).toFixed(2)}" data-dd=".25" d="M530 ${548+i*166}C680 ${530+i*166} 840 ${560+i*166} 990 ${536+i*166}" fill="none" stroke="#E6332D" stroke-width="14" stroke-linecap="round"/>`).join('')}</svg>
 <div class="stamp" style="left:96px;top:1040px;font-size:112px" data-i="@dikira-kira" data-a="stamp" data-r="-4">Jangan dikira-kira!</div>`},
{id:'r13',start:'@jangan#2',bg:'cream',html:`<div class="tag">contoh jawaban usang, bukan hasil uji</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:88px">Angka dari AI? Jangan</span></span></div>
 <div class="bub ai" style="left:60px;top:440px;width:960px;max-width:960px;padding:44px 52px 50px" data-i="s" data-a="up" data-d=".2"><div style="font-weight:700;font-size:50px;line-height:1.3">Potongan gratis ongkir untuk makanan ringan:</div><div style="font-family:Anton;font-size:300px;line-height:1.05;color:#55544e;position:relative;display:inline-block">6%<i class="abs" style="left:-20px;right:-20px;top:46%;height:22px;background:var(--red);border-radius:11px" data-i="@tarifnya" data-a="wipe" data-d=".25"></i></div></div>
 <div class="stamp" style="left:420px;top:780px;font-size:124px" data-i="@tarifnya+.15" data-a="stamp" data-r="-6">Tarif lama</div>
 <div class="src" style="top:1440px">Tarifnya ganti 1 Des 2026. Angka lama masih banyak beredar.</div>`},
{id:'r14',start:'@buka',bg:'cream',html:`<div class="tag">contoh rincian, bukan tampilan asli aplikasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:92px">Buka rincian pesanan</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:770px;padding:40px 52px;border-radius:44px;border:3px solid var(--line)"><div style="font-weight:800;font-size:54px">Rincian pesanan</div><div style="font-weight:600;font-size:34px;color:#77756d;margin-top:6px">1 bungkus keripik, Rp20.000</div>
 ${[['Biaya admin','10%','2.000'],['Gratis Ongkir XTRA','9,5%','1.900'],['Biaya proses pesanan','','1.250']].map(([a,b,c],i)=>`<div style="display:flex;justify-content:space-between;align-items:center;height:168px;margin-top:${i?0:26}px;border-top:3px solid #e6e1d5"><span style="font-weight:700;font-size:46px;line-height:1.2">${a}${b?`<br><span style="font-weight:600;font-size:36px;color:#77756d">${b}</span>`:''}</span><span style="position:relative;font-family:Anton;font-size:104px;line-height:1"><i class="abs" style="left:-12px;right:-12px;top:6%;bottom:0;background:#FFD23F" data-i="@salin+${(i*.14).toFixed(2)}" data-a="wipe" data-d=".2"></i><span style="position:relative">${c}</span></span></div>`).join('')}</div>`},
{id:'r15',start:'@hasilnya',bg:'cream',html:`<div class="tag">hitungan contoh, 1 pesanan 1 bungkus</div>
 <div class="card" style="left:60px;top:270px;width:960px;height:970px;padding:30px 52px;border-radius:44px">
 ${HIT.map(([a,b,c,w],i)=>`<div style="display:flex;align-items:center;height:96px;${i?'border-top:3px solid #efeade':''}" data-i="${w}" data-a="up" data-d=".18">${titik(c)}<span style="flex:1;font-weight:${i?700:800};font-size:46px">${a}</span><span style="font-family:Anton;font-size:74px;line-height:1;color:${i>2?'#E6332D':'#17181C'}">${b}</span></div>`).join('')}
 <div style="height:8px;background:var(--ink);margin-top:10px"></div>
 <div style="display:flex;align-items:center;justify-content:space-between;margin-top:26px"><span style="font-weight:800;font-size:64px">Sisa</span><span style="font-family:Anton;font-size:250px;line-height:1;color:var(--green)" data-i="@dari" data-a="fade"><span data-count="11000|3850|rp" data-c0="@11000>" data-c1="@3850+.25"></span></span></div></div>`},
{id:'r16',start:'@itu',bg:'cream',html:`<div class="tag">hitungan contoh, 1 pesanan 1 bungkus</div>
 <div class="abs" style="left:0;right:0;top:300px;text-align:center;font-weight:800;font-size:60px;color:#55544e">Sisa per bungkus</div>
 <div class="abs" style="left:0;right:0;top:380px;text-align:center;font-family:Anton;font-size:380px;line-height:1;color:var(--green)">3.850</div>
 <div class="title" style="top:830px"><span class="row"><span class="st r" data-i="@belum" data-a="stamp" data-r="-3" style="font-size:124px">Belum gas</span></span></div>
 <div class="title" style="top:1030px"><span class="row"><span class="st r" data-i="@sama" data-a="stamp" data-r="2" style="font-size:124px">Belum tenaga</span></span></div>`},
{id:'r17',start:'@jumlahin',html:`${foto('H6.jpg','.5 .5 1.0 .46 .62 1.2')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Jumlahin ulang</span></span><span class="row"><span class="st y" data-i="@pakai" data-o="@baru" style="font-size:104px">pakai kalkulator</span></span></div>
 <div class="title" style="top:410px"><span class="row"><span class="st g" data-i="@baru" data-a="stamp" style="font-size:88px">baru putusin harganya</span></span></div>`,capY:1330},
{id:'r18',start:'@simpan',html:`${foto('H6.jpg','.46 .62 1.2 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px;right:150px"><span class="row"><span class="st y" data-i="s" style="font-size:108px">Simpan video ini</span></span></div>
 <div class="title" style="top:410px"><span class="row"><span class="st y" data-i="@coba" style="font-size:76px">Coba ke barang terlarismu</span></span></div>
 <div class="abs" style="left:900px;top:254px" data-i="s" data-a="stamp">${SIMPAN}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@coba" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'r19',start:'@soalnya',html:`${foto('H1.jpg','.5 .46 1.07 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@yang" style="font-size:112px">Yang paling laku...</span></span></div>
 <div class="title" style="top:414px"><span class="st r" data-i="@belum" data-a="stamp" data-r="-2" style="font-size:78px">belum tentu paling untung</span></div>`,capY:1330}
]};
