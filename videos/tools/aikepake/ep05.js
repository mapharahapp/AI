/* Episode 05: Jangan Nanya Libur, Ajukan Cuti! (chat izin cuti 31 Desember) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const foto=(f,kb,x='')=>`<div class="frame full">${img(f,kb,x)}</div>${TAG}`;
const garis=(t,c)=>`<span style="background:linear-gradient(transparent 60%,${c} 60%)">${t}</span>`;
const pil=(t,c,x='')=>`<span style="display:inline-block;background:${c};font-weight:800;font-size:36px;padding:10px 20px 12px;border-radius:14px;white-space:nowrap" ${x}>${t}</span>`;
/* kalender Desember 2026: tanggal 1 jatuh hari Selasa */
const KAL=(()=>{const H=['Min','Sen','Sel','Rab','Kam','Jum','Sab'];
 let h=`<div class="abs" style="left:0;top:0;width:960px;height:120px;background:var(--red);color:#fff;font-family:Anton;font-size:70px;line-height:118px;text-align:center;letter-spacing:1px">DESEMBER 2026</div>`+H.map((x,j)=>`<span class="abs" style="left:${j*137}px;top:120px;width:137px;height:70px;line-height:70px;text-align:center;font-weight:800;font-size:34px;color:${j?'#77756d':'#E6332D'}">${x}</span>`).join('');
 for(let d=1;d<=31;d++){const k=d+1,c=k%7,r=Math.floor(k/7),merah=c===0||d===25,ket=d===24?'cuti bersama':d===25?'libur nasional':'';
  h+=`<div class="abs" style="left:${c*137+1}px;top:${190+r*118}px;width:137px;height:118px;text-align:center;border-top:2px solid #e6e1d5;${d===24?'background:#ffe9a6;':''}"><div style="font-family:Anton;font-size:${ket?56:64}px;line-height:1;margin-top:${ket?12:26}px;color:${merah?'#E6332D':'#17181C'}">${d}</div>${ket?`<div style="font-weight:800;font-size:19px;margin-top:6px;color:${d===25?'#E6332D':'#7a5c00'}">${ket}</div>`:''}</div>`}
 return h})();
const kupon=i=>`<div class="abs" style="left:${90+(i%4)*232}px;top:${610+Math.floor(i/4)*196}px;width:204px;height:168px;background:#fff;border:5px solid var(--ink);border-radius:18px;text-align:center;box-shadow:0 10px 0 rgba(23,24,28,.12)" data-i="s+${(.05+i*.1).toFixed(2)}" data-a="down" data-d=".28" data-r="${[-3,2,-1,3][(i+Math.floor(i/4))%4]}"><div style="font-family:Anton;font-size:64px;line-height:1;margin-top:24px;color:var(--green)">CUTI</div><div style="font-weight:800;font-size:30px;margin-top:8px">1 hari</div></div>`;
/* kalimat yang diketik ke Gemini: sama persis dengan yang diuji 27 Des 2026 */
const P1='Buatkan chat izin cuti ke atasanku, paling banyak empat kalimat, sopan.';
const P=[['Cuti tanggal 31 Desember.','#FFD23F'],['Laporan stok selesai tanggal 30.','#a9e2bf'],['Yang gantiin Dimas.','#ffc2bd']];
const kartu=(isi,bawah='')=>`<div class="card" style="left:60px;top:410px;width:960px;height:830px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:40px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>
 <div class="abs" style="left:52px;top:112px;width:860px;font-weight:700;font-size:56px;line-height:1.3">${isi}</div><div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div>${bawah}</div>`;
/* jawaban Gemini dari uji 27 Des 2026, disalin apa adanya */
const J=['Selamat pagi/siang Pak/Bu, saya izin mengajukan cuti pada tanggal 31 Desember.','Laporan stok akan saya selesaikan paling lambat tanggal 30 Desember.','Selama saya cuti, tugas saya akan digantikan sementara oleh Dimas.','Mohon persetujuannya, terima kasih.'];
window.EP={scenes:[
{id:'a1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .5 .54 1.07')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" style="font-size:112px">“Bos, tanggal 31</span></span></div>
 <div class="title" style="top:414px;left:330px"><span class="st r" data-i="@libur" data-a="stamp" data-r="-2" style="font-size:112px">libur, nggak?”</span></div>`,capY:1330},
{id:'a2',start:'@kerja',html:`${foto('H2.jpg','.5 .5 1.0 .46 .5 1.16','data-ke="io"')}
 <div class="stamp" style="left:216px;top:270px;font-size:250px" data-i="s" data-a="stamp" data-d=".3" data-r="-4">Kerja!</div>`,capY:1330},
{id:'a3',start:'@gitu',lead:.02,html:`${foto('H3.jpg','.5 .5 1.0 .5 .52 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:108px">Lagi rame banget</span></span><span class="row"><span class="st k" data-i="@jawabannya" style="font-size:92px">Jawabannya ketebak</span></span></div>
 <div data-i="s+.15" data-a="fade">${sumber('5 video serupa: 2,8 juta+ tayangan · vidIQ 27 Des',1440)}</div>`,capY:1330},
{id:'a4',start:'@soalnya',bg:'cream',html:`<div class="tag">chat ilustrasi</div>
 <div class="bub me" style="right:60px;top:330px;font-size:84px;max-width:900px;padding:40px 50px" data-i="s" data-a="up" data-d=".2">Bos, tanggal 31 libur, nggak?</div>
 <svg class="abs" style="left:0;top:0;z-index:20" width="1080" height="1920"><path data-draw data-t0="@pertanyaannya" data-dd=".3" d="M150 350L960 620" fill="none" stroke="#E6332D" stroke-width="20" stroke-linecap="round"/><path data-draw data-t0="@pertanyaannya+.25" data-dd=".3" d="M960 350L150 620" fill="none" stroke="#E6332D" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="stamp" style="left:140px;top:760px;font-size:124px;text-align:center;line-height:1.08" data-i="@salah" data-a="stamp" data-r="-4">Pertanyaannya<br>salah!</div>`},
{id:'a5',start:'@31',bg:'cream',html:`<div class="tag">kalender digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@bukan" style="font-size:100px">Kamis, 31 Desember</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@bukan" data-o="@cuti" data-a="stamp" style="font-size:96px">Bukan tanggal merah</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@cuti" data-a="stamp" style="font-size:96px">Bukan cuti bersama</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:786px;border-radius:26px;overflow:hidden;border:3px solid var(--line)" data-i="s" data-a="up" data-d=".2">${KAL}</div>
 <svg class="abs" style="left:0;top:0;z-index:20" width="1080" height="1920"><path data-draw data-t0="s+.25" data-dd=".5" d="M624 1140C630 1094 718 1086 740 1130C758 1180 716 1218 668 1214C618 1208 598 1164 632 1122" fill="none" stroke="#17181C" stroke-width="12" stroke-linecap="round"/>
 <path data-draw data-t0="@cuti" data-dd=".4" d="M622 1026C628 982 720 974 742 1014C758 1062 714 1100 668 1096C620 1090 600 1050 634 1008" fill="none" stroke="#E6332D" stroke-width="10" stroke-linecap="round"/></svg>
 <div class="abs" style="left:756px;top:1132px;z-index:21;color:#fff" data-i="@memang" data-a="pop">${pil('&larr; hari kerja','#17181C','')}</div>
 <div class="src" style="top:1440px">SKB 3 Menteri: libur nasional &amp; cuti bersama 2026</div>`},
{id:'a6',start:'@yang',bg:'cream',html:`<div class="tag">ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:100px">Yang kamu punya:</span></span><span class="row"><span class="st y" data-i="@jatah" data-a="stamp" style="font-size:124px">Jatah cuti</span></span></div>
 ${[...Array(12)].map((_,i)=>kupon(i)).join('')}`},
{id:'a7',start:'@paling',html:`<div class="tag" style="background:rgba(255,255,255,.14)">diringkas dari undang-undangnya</div>
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="s" style="font-size:96px">Paling sedikit</span></span></div>
 <div class="abs" style="left:0;right:0;top:400px;text-align:center;font-family:Anton;font-size:440px;line-height:1;color:var(--yellow)" data-i="s+.1" data-a="pop"><span data-count="1|12|0" data-c0="s+.1" data-c1="@12"></span></div>
 <div class="title" style="top:830px"><span class="row"><span class="st y" data-i="@hari" data-a="stamp" style="font-size:112px">hari kerja</span></span></div>
 <div class="card" style="left:60px;top:1000px;width:960px;height:264px;padding:34px 50px;background:var(--cream)" data-i="@kalau" data-a="up"><div style="font-weight:800;font-size:54px;line-height:1.22">Setelah 12 bulan kerja terus-menerus</div><div style="font-family:Plex;font-weight:700;font-size:34px;color:var(--red);margin-top:10px">UU 27/2026 Pasal 118 ayat (5)</div></div>`},
{id:'a8',start:'@jadi',bg:'cream',html:`<div class="tag">ilustrasi</div>
 <div class="title" style="top:330px"><span class="row"><span class="st k" data-i="s" style="font-size:150px">Nanya libur?</span></span></div>
 <svg class="abs" style="left:0;top:0;z-index:22" width="1080" height="1920"><path data-draw data-t0="@jangan" data-dd=".35" d="M120 440C380 400 700 452 968 408" fill="none" stroke="#E6332D" stroke-width="18" stroke-linecap="round"/></svg>
 <div class="stamp" style="left:62px;top:720px;font-size:150px;color:var(--green);border-color:var(--green);border-width:16px" data-i="@ajukan" data-a="stamp" data-r="-5">Ajukan cuti!</div>
 <div class="abs" style="left:0;right:0;top:1090px;text-align:center" data-i="@cuti" data-a="fade"><span style="font-weight:700;font-size:44px;color:#55544e">Libur itu dikasih. Cuti itu hakmu.</span></div>`},
{id:'a9',start:'@masalahnya',html:`${foto('H4.jpg','.5 .5 1.0 .5 .46 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@begitu" style="font-size:100px">Begitu dengar “cuti”</span></span><span class="row"><span class="st y" data-i="@pak" style="font-size:92px">Pak Yudi mikir satu</span></span></div>`,capY:1330},
{id:'a10',start:'@terus',html:`${foto('H4.jpg','.52 .42 1.22 .52 .4 1.34')}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="s" style="font-size:100px">“Terus kerjaannya</span></span><span class="row"><span class="st r" data-i="@siapa" data-a="stamp" data-r="-2" style="font-size:100px">siapa yang pegang?”</span></span></div>`,capY:1330},
{id:'a11',start:'@makanya',html:`${foto('H5.jpg','.5 .5 1.0 .44 .54 1.14')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@nggak" style="font-size:100px">Bayu nggak minta</span></span><span class="row"><span class="st r" data-i="@alasan" data-a="stamp" data-r="-2" style="font-size:112px">Alasan ke AI</span></span></div>`,capY:1330},
{id:'a12',start:'@dia',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:100px">Ketik 3 hal ini:</span></span></div>
 ${kartu(`${P1} ${[['@tanggalnya','@tanggalnya>'],['@kerjaan','@beres>'],['@sama','@gantiin>']].map(([a,b],i)=>`<span style="background:linear-gradient(transparent 60%,${P[i][1]} 60%)" data-type data-t0="${a}" data-t1="${b}">${P[i][0]}</span>`).join(' ')}`,
 `<div class="abs" style="left:150px;bottom:44px;display:flex;gap:14px">${[['tanggal','@tanggalnya'],['kerjaan beres','@kerjaan'],['pengganti','@sama']].map(([t,a],i)=>pil(t,P[i][1],`data-i="${a}" data-a="pop"`)).join('')}</div>`)}`},
{id:'a13',start:'@terus',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:96px">+ satu kalimat lagi</span></span></div>
 ${kartu(`${P1} ${P.map(p=>garis(p[0],p[1])).join(' ')} <span style="background:#FFD23F;box-shadow:0 0 0 6px #FFD23F;border-radius:4px" data-type data-t0="@jangan" data-t1="@sebut>">Jangan tambahin alasan yang nggak aku sebut.</span>`,
 `<div class="abs" style="right:40px;bottom:32px" data-i="@sebut" data-a="pop">${ICON.send}</div>`)}`},
{id:'a14',start:'@soalnya',html:`${geser('H6.jpg','.5 .5 1.0 .5 .44 1.1',110)}${TAG}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@ai" data-a="stamp" style="font-size:112px">AI bisa ngarang</span></span><span class="row"><span class="st c" data-i="@nenekmu" style="font-size:80px">Nenekmu: sehat walafiat</span></span></div>`,capY:1330},
{id:'a15',start:'@jadinya',bg:'cream',html:`<div class="tag">jawaban Gemini 27 Des 2026, digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:100px">Jadinya 4 kalimat</span></span></div>
 <div class="card" style="left:60px;top:420px;width:960px;padding:36px 44px 40px;border-radius:44px;border:3px solid var(--line)">${J.map((t,i)=>`<div style="display:flex;gap:26px;align-items:flex-start;${i?'margin-top:22px':''}" data-i="s+${(.05+i*.22).toFixed(2)}" data-a="up" data-d=".25"><span style="flex:none;width:64px;height:64px;border-radius:50%;background:var(--ink);color:#fff;font-family:Anton;font-size:40px;line-height:62px;text-align:center">${i+1}</span><span style="font-weight:600;font-size:43px;line-height:1.3">${t}</span></div>`).join('')}</div>
 <div class="title" style="top:1130px;display:flex;justify-content:center;gap:18px">${[['Sopan','@sopan','y'],['Jelas','@jelas','y'],['Tanpa drama','@tanpa','g']].map(([t,a,c])=>`<span class="st ${c}" data-i="${a}" data-a="stamp" style="font-size:66px;padding:12px 24px 16px">${t}</span>`).join('')}</div>`},
{id:'a16',start:'@laporan',html:`${foto('H7.jpg','.5 .5 1.0 .52 .5 1.06')}
 <div class="bub in" style="right:50px;top:258px;font-size:54px;max-width:640px;font-weight:800" data-i="s" data-a="pop">Laporan stok siapa yang pegang?</div>
 <div class="bub me" style="left:50px;top:470px;font-size:54px;font-weight:800;white-space:nowrap" data-i="@sudah" data-a="pop">Sudah ada di chat, Pak.</div>`,capY:1330},
{id:'a17',start:'@disetujui',html:`${foto('H7.jpg','.52 .5 1.06 .66 .56 1.3')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:88px">Disetujui atau nggak?</span></span><span class="row"><span class="st y" data-i="@tetap" style="font-size:88px">Ikut aturan kantormu</span></span></div>
 <div data-i="@tetap" data-a="fade">${sumber('Pasal 118 ayat (7): diatur di aturan perusahaan',1440)}</div>`,capY:1330},
{id:'a18',start:'@kirim',html:`${foto('H5.jpg','.42 .56 1.22 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:112px">Kirim ke teman</span></span><span class="row"><span class="st y" data-i="@yang" style="font-size:80px">yang mau nanya bosnya</span></span></div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@teman" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'a19',start:'@malamnya',html:`${foto('H8.jpg','.5 .5 1.0 .46 .46 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:124px">Malamnya...</span></span></div>`,capY:1330},
{id:'a20',start:'@bos',html:`${foto('H8.jpg','.46 .46 1.1 .42 .44 1.28')}
 <div class="bub me" style="right:50px;top:262px;font-size:76px;font-weight:800;width:860px;min-height:270px;padding:36px 46px" data-i="s" data-a="up" data-d=".2"><span data-type data-t0="@bos" data-t1="@nggak>">Bos... tanggal 31 libur, nggak?</span></div>`,capY:1330}
]};
