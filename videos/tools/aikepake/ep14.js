/* Episode 14: Minta Naik Gaji? Setahun Ini Kamu Ngapain Aja?! (Gemini mewawancarai kamu, ringkas jadi 5 hasil kerja) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const coret=(d,t0,c='#E6332D',w=18,dd=.3)=>svg(`<path data-draw data-t0="${t0}" data-dd="${dd}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`);
const kartu=(isi,h=860,y=390,fs=58)=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:106px;width:866px;font-weight:700;font-size:${fs}px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:30px">${ICON.plus}</div><div class="abs" style="right:40px;bottom:28px">${ICON.send}</div></div>`;
const SIMPAN='<svg width="140" height="176" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const AWAL='<div class="title" style="top:262px"><span class="row"><span class="st k" style="font-size:122px">Setahun ini</span></span><span class="row"><span class="st y" style="font-size:150px;transform:rotate(-1deg)">ngapain aja?!</span></span></div>';
/* perintah yang diuji di HP 30 Des 2026 */
const P1='Wawancarai aku soal kerjaanku tahun 2026.',P2='Tanya satu per satu, mulai dari Januari.',P3='Habis itu ringkas jadi 5 hasil kerja.',P4='Yang nggak aku sebut, jangan dikarang.';
const HL='background:linear-gradient(transparent 58%,#a9e2bf 58%)',KN='background:linear-gradient(transparent 58%,#FFD23F 58%)';
/* 12 bulan setahun */
const BL=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'];
const bulan=(y,isi)=>BL.map((b,i)=>`<div class="abs bl" data-b="${i}" style="left:${60+(i%4)*245}px;top:${y+Math.floor(i/4)*225}px;width:225px;height:205px;border-radius:26px;background:#fff;box-shadow:0 8px 24px rgba(23,24,28,.1);overflow:hidden;text-align:center"><i class="abs" style="left:0;right:0;top:0;height:34px;background:var(--red)"></i><div class="abs" style="left:0;right:0;top:${isi&&isi[i]?40:62}px;font-family:Anton;font-size:${isi&&isi[i]?66:88}px;line-height:1.1">${b}</div>${isi&&isi[i]?`<div class="abs" style="left:6px;right:6px;top:116px;font-weight:800;font-size:37px;line-height:1.05" data-i="${isi[i][1]}" data-a="pop">${isi[i][0]}</div>`:''}</div>`).join('');
const redup=(f)=>(t,s)=>s.el.querySelectorAll('.bl').forEach(n=>{const k=f(+n.dataset.b,t,s);n.style.opacity=1-.82*k;n.style.filter=`grayscale(${k})`});
const chip=(x,y,t,a,w,bg='var(--ink)',fs=56)=>`<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:108px;border-radius:54px;background:${bg};color:#fff;font-weight:800;font-size:${fs}px;line-height:102px;text-align:center;z-index:20;white-space:nowrap" data-i="${a}" data-a="pop">${t}</div>`;
const baris=(n,t,a,x='')=>`<div style="font-weight:700;font-size:56px;line-height:1.72;white-space:nowrap" ${a?`data-i="${a}" data-a="fade" data-d=".15"`:''}>${n}. <span ${x}>${t}</span></div>`;
window.EP={scenes:[
{id:'a1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .54 .44 1.12','data-ke="out" data-k0="@setahun" data-k1="@setahun+.5"')}${SERI}${AWAL}`,capY:1500},
{id:'a2',start:'@nadia',html:`${geser('H2.jpg','.5 .5 1.0 .47 .46 1.08',130)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@blank" data-o="@yang" data-a="stamp" data-r="-3" style="font-size:210px">Blank</span></span></div>
 <div class="abs" style="left:400px;top:262px;width:620px;height:250px;background:#fff;border-radius:125px;z-index:20;text-align:center;box-shadow:0 14px 40px rgba(23,24,28,.3)" data-i="@yang" data-a="pop"><div style="font-weight:700;font-size:46px;margin-top:44px;color:#77756d">Yang keinget:</div><div style="font-weight:800;font-size:76px;line-height:1.15" data-i="@minggu" data-a="pop">minggu lalu</div></div>
 <i class="abs" style="left:640px;top:530px;width:62px;height:62px;border-radius:50%;background:#fff;z-index:20" data-i="@yang+.06" data-a="pop"></i><i class="abs" style="left:610px;top:606px;width:34px;height:34px;border-radius:50%;background:#fff;z-index:20" data-i="@yang+.02" data-a="pop"></i>`,capY:1500},
{id:'a3',start:'@padahal',html:`${foto('H3.jpg','.5 .5 1.0 .52 .54 1.14')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@data" data-a="stamp" style="font-size:132px">Data 300 orang</span></span><span class="row"><span class="st k" data-i="@dia" style="font-size:112px">Nadia yang beresin</span></span></div>`,capY:1480},
{id:'a4',start:'@bosnya',html:`${foto('H4.jpg','.5 .5 1.0 .5 .53 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Bosnya juga lupa</span></span><span class="row"><span class="st y" data-i="@recency" data-a="stamp" data-r="-2" style="font-size:160px">Recency bias</span></span></div>
 <div data-i="@recency+.3" data-a="fade">${sumber('istilah penilaian kerja, sumber: SHRM',1440)}</div>`,capY:1290},
{id:'a5',start:'@yang',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@kamu" style="font-size:112px">Yang keinget: ini</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@kamu" data-o="@apalagi" style="font-size:124px">Kamu aja lupa...</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@apalagi" data-a="stamp" data-r="-2" style="font-size:132px">Apalagi bosmu</span></span></div>
 ${bulan(480)}${coret('M790 1140C770 960 1000 880 1036 1000C1070 1130 960 1180 860 1160C800 1148 776 1110 790 1040','@barubaru','#E6332D',14,.45)}`,
 update:redup((i,t,s)=>i>10?0:clamp((t-s.t0-.25-i*.09)/.25))},
{id:'a6',start:'@mumpung',html:`${geser('H5.jpg','.5 .5 1.0 .5 .54 1.1',-60)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@suruh" style="font-size:124px">Kantor lagi sepi</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@suruh" data-a="stamp" data-r="-1" style="font-size:124px">Biar AI yang nanya</span></span></div>`,capY:1500},
{id:'a7',start:'@ketik',bg:'cream',html:`${tag('tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Ketik ini</span></span></div>
 <div class="abs" style="inset:0" data-i="s" data-a="right" data-d=".35">${kartu(`<span data-type data-t0="@wawancarai" data-t1="@2026>">${P1}</span>`,820,440)}</div>
 <div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>`},
{id:'a8',start:'@tanya',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Satu per satu</span></span></div>
 ${kartu(`${P1} <span style="${HL}" data-type data-t0="@tanya" data-t1="@januari>">${P2}</span>`,820,440)}
 <div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>`},
{id:'a9',start:'@habis',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:104px">Jadi 5 hasil kerja</span></span></div>
 ${kartu(`${P1} ${P2} <span style="${HL}" data-type data-t0="@habis" data-t1="@kerja>">${P3}</span>`,820,440)}`},
{id:'a10',start:'@yang',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" data-a="stamp" data-r="-1" style="font-size:112px">Jangan dikarang</span></span></div>
 ${kartu(`${P1} ${P2} ${P3} <span style="${KN}" data-type data-t0="@yang" data-t1="@dikarang>">${P4}</span>`,820,440)}`},
{id:'a11',start:'@jawabnya',html:`${geser('H6.jpg','.5 .5 1.0 .5 .54 1.05',185)}${tag('gambar AI, ilustrasi · pertanyaan Gemini, dipendekkan')}
 <div class="abs" style="left:60px;top:270px;width:960px;background:#fff;border-radius:44px;border-bottom-left-radius:10px;padding:22px 44px 28px;box-shadow:0 14px 40px rgba(23,24,28,.3);z-index:20" data-i="s" data-a="pop"><div style="font-weight:700;font-size:36px;color:#77756d">Gemini</div><div style="font-weight:800;font-size:52px;line-height:1.2;margin-top:2px">Januari 2026: apa kerjaan utama, proyek, atau pencapaianmu?</div></div>
 ${chip(60,578,'Kalender','@kalender',400,'var(--red)')}${chip(490,578,'Email terkirim','@email',530,'var(--ink)')}`,capY:1500},
{id:'a12',start:'@ketemu',bg:'cream',html:`${tag('contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" data-a="stamp" data-r="-1" style="font-size:132px">Ketemu!</span></span></div>
 ${bulan(480,{2:['data 300 karyawan','@ngapain'],7:['acara kantor','@nyelametin']})}`,
 update:redup((i,t,s)=>i===2?1-clamp((t-at('@maret',s))/.2):i===7?1-clamp((t-at('@agustus',s))/.2):1)},
{id:'a13',start:'@hasilnya',bg:'cream',html:`${tag('contoh hasil, digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@ada" style="font-size:112px">Tetap dicek</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@ada" data-o="@hapus" style="font-size:112px">Angka dari mana?</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@hapus" data-a="stamp" data-r="-2" style="font-size:150px">Hapus!</span></span></div>
 <div class="card" style="left:60px;top:480px;width:960px;height:700px;border-radius:44px;border:3px solid var(--line);padding:36px 52px" data-i="s" data-a="up"><div style="font-weight:700;font-size:40px;color:#77756d;margin-bottom:12px">Hasil kerja 2026</div>
 ${baris(1,'Merapikan data 300 orang')}${baris(2,'Menyiapkan acara kantor')}${baris(3,'<b style="color:var(--red);font-weight:800">Efisiensi naik 40%</b>')}${baris(4,'Mengurus karyawan baru')}${baris(5,'Merapikan arsip surat')}</div>
 ${coret('M96 822C76 768 300 758 470 762C700 768 760 790 744 830C724 872 480 882 300 878C150 874 104 860 98 816','@angka','#E6332D',12,.4)}
 ${coret('M112 824L732 816','@hapus','#E6332D',22,.22)}`},
{id:'a14',start:'@nama',html:`${foto('H6.jpg','.56 .8 1.85 .56 .8 2.15','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@jangan" data-a="stamp" style="font-size:118px">Jangan diketik</span></span></div>
 ${[['Nama klien','@nama',460],['Rahasia kantor','@rahasia',625]].map(([t,a,y])=>`<div class="abs" style="left:190px;top:${y}px;width:700px;height:140px;border-radius:70px;background:#fff;z-index:20;box-shadow:0 14px 40px rgba(23,24,28,.3)" data-i="${a}" data-a="pop"><div class="abs" style="left:26px;top:22px">${ICON.no(96)}</div><div class="abs" style="left:150px;top:28px;font-weight:800;font-size:66px;white-space:nowrap">${t}</div></div>`).join('')}`,capY:1500},
{id:'a15',start:'@sekarang',html:`${foto('H7.jpg','.5 .5 1.0 .5 .47 1.06')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@1" style="font-size:140px">1 lembar</span></span><span class="row"><span class="st y" data-i="@5" data-a="stamp" data-r="-1" style="font-size:140px">5 baris</span></span></div>
 <div class="abs" style="left:120px;top:1060px;width:840px;height:400px;background:#fffdf6;border-radius:8px;z-index:19;padding:26px 44px;box-shadow:0 20px 60px rgba(23,24,28,.45);transform:rotate(-1.5deg)"  data-i="@isinya" data-a="up" data-r="-1.5"><div style="font-family:Anton;font-size:44px;line-height:1.1">HASIL KERJA 2026 <span style="font-family:Inter;font-weight:600;font-size:28px;color:#77756d">contoh</span></div>${['Merapikan data 300 orang','Menyiapkan acara kantor','Mengurus karyawan baru','Merapikan arsip surat','Membuat jadwal cuti'].map((t,i)=>`<div style="font-weight:700;font-size:42px;line-height:1.4;white-space:nowrap" data-i="@isinya+${(.15+i*.14).toFixed(2)}" data-a="fade" data-d=".12">${i+1}. ${t}</div>`).join('')}</div>`,capY:1490},
{id:'a16',start:'@naik',html:`${foto('H7.jpg','.5 .47 1.06 .3 .42 1.75','data-ke="io" data-k1="@tapi"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@tapi" style="font-size:124px">Naik? Belum tentu</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@tapi" data-a="stamp" data-r="-1" style="font-size:132px">Nggak diam lagi</span></span></div>`,capY:1480},
{id:'a17',start:'@simpan',bg:'cream',html:`${tag('ketik di Gemini')}
 <div class="title" style="top:262px;right:180px"><span class="row"><span class="st k" data-i="s" style="font-size:92px">Simpan perintahnya</span></span></div>
 <div class="abs" style="left:880px;top:236px;z-index:22" data-i="s+.1" data-a="down">${SIMPAN}</div>
 <div class="abs" style="inset:0" data-i="s" data-a="up" data-d=".25">${kartu(`${P1} ${P2} ${P3} <span style="${KN}">${P4}</span>`,820,450)}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@sebelum" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`},
{id:'a18',start:'@soalnya',html:`${foto('H8.jpg','.5 .5 1.0 .46 .42 1.3','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@pasti" style="font-size:124px">Ada yang nanya...</span></span></div>
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3"><div class="frame full">${img('H1.jpg','.5 .5 1.0 .5 .5 1.0')}</div>${TAG}${AWAL}</div>`,capY:1500}
]};
