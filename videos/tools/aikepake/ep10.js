/* Episode 10: PIN-ku Ketahuan? Layarnya Kan Nggak Kelihatan! (AI menebak PIN dari gerakan jari) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const tagG=t=>`<div class="tag" style="background:rgba(255,255,255,.14)">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
/* panggung: lapisan garis ikut gerak kamera foto */
const panggung=(f,kb,isi='',x='',t=TAG)=>`<div class="frame full"><div class="abs" style="inset:0;transform-origin:0 0" data-kb="${kb}" ${x}><img src="${A+f}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover">${isi}</div></div>${t}`;
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0" width="1080" height="1920" ${x}>${isi}</svg>`;
/* empat kotak PIN contoh. buka/tutup = waktu tiap angka */
const PIN=['5','2','8','0'];
const kotak=(y,f)=>`<div class="abs" style="left:0;right:0;top:${y}px;display:flex;justify-content:center;gap:24px;z-index:20">${PIN.map((d,i)=>`<span style="position:relative;width:190px;height:210px;border-radius:30px;background:#fff;border:8px solid var(--ink);box-shadow:0 14px 34px rgba(23,24,28,.3);text-align:center">${f(d,i)}</span>`).join('')}</div>`;
const TITIK='<i class="abs" style="left:62px;top:72px;width:50px;height:50px;border-radius:50%;background:#17181C"></i>';
const ANGKA=(d,x)=>`<b class="abs" style="inset:0;border-radius:20px;background:var(--red);color:#fff;font-family:Anton;font-weight:400;font-size:160px;line-height:186px" ${x}>${d}</b>`;
/* punggung HP digambar ulang untuk kartu video */
const HPB=(s=1)=>`<svg width="${150*s}" height="${210*s}" viewBox="0 0 150 210"><rect x="42" y="14" width="78" height="150" rx="14" fill="#4b5560"/><rect x="50" y="22" width="26" height="26" rx="8" fill="#39424b"/><path d="M8 210c0-46 12-74 34-92l14-12c8-6 16 4 10 12l-12 16h50c12 0 12 16 0 16 12 0 12 16 0 16 11 0 10 15-1 15 9 0 8 14-1 14H88l-14 15z" fill="#a96f4a"/><path d="M34 92c0-12 14-14 16-4l4 40-18 10z" fill="#bd8058"/></svg>`;
const kartuV=(x,y,i,merah='',w=300,h=360)=>`<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:28px;background:#e8dcc6;border:7px solid #fff;box-shadow:0 14px 34px rgba(23,24,28,.22);overflow:hidden" data-i="${i}" data-a="pop"><div style="display:flex;justify-content:center;padding-top:${h*.16}px">${HPB(1.3)}</div><i class="abs" style="left:20px;top:18px;width:0;height:0;border:18px solid transparent;border-left:30px solid #17181C;border-right:0"></i>${merah?`<div class="abs" style="inset:0;background:rgba(230,51,45,.88);color:#fff;font-family:Anton;font-size:62px;display:flex;align-items:center;justify-content:center" data-i="${merah}" data-a="stamp">Ketebak</div>`:''}</div>`;
const KISI=[[60,440],[390,440],[720,440],[225,830],[555,830]];
/* daftar tebakan contoh, PIN aslinya ada di urutan ke-7 */
const TEBAK=['5380','2580','5290','8250','5260','5180','5280','2850','6280','5270'];
const GEMBOK=(c,s=1)=>`<svg width="${150*s}" height="${180*s}" viewBox="0 0 150 180"><path d="M38 82V56a37 37 0 0 1 74 0v26" fill="none" stroke="${c}" stroke-width="18"/><rect x="16" y="78" width="118" height="92" rx="18" fill="${c}"/><circle cx="75" cy="118" r="13" fill="#fff"/><rect x="69" y="120" width="12" height="28" rx="6" fill="#fff"/></svg>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const JATUH=[['4417',110,.0],['9036',620,.18],['1752',340,.34],['8820',700,.5],['3391',90,.66],['6604',480,.82]];
/* titik-titik ini mengikuti ujung jempol di foto H2 */
const JALUR=[[694,1212],[585,1262],[505,1150],[590,1068],[440,1010]];
const JEJAK=w=>{const d='M'+JALUR.map(p=>p.join(' ')).join('L'),g=(c,t)=>`<path data-draw data-t0="${w}" data-dd="1.3" d="${d}" fill="none" stroke="${c}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round"/>`;
 return svg(g('#17181C',22)+g('#FFD23F',12)+`<circle cx="694" cy="1212" r="32" fill="none" stroke="#17181C" stroke-width="16" data-i="${w}" data-a="fade"/><circle cx="694" cy="1212" r="32" fill="none" stroke="#FFD23F" stroke-width="9" data-i="${w}" data-a="fade"/>`+JALUR.slice(1).map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="21" fill="#FFD23F" stroke="#17181C" stroke-width="7" data-i="${w}+${[.3,.65,.95,1.25][i]}" data-a="fade" data-d=".1"/>`).join(''));};
const LINGKAR=w=>`<div class="abs" style="left:738px;top:1158px" data-i="@tutupin" data-a="stamp">${GEMBOK('#1E9E5A',.36)}</div>`+svg(`<path data-draw data-t0="@layarnya+.25" data-dd=".3" d="M560 1250C560 1130 660 1110 740 1130C840 1160 850 1300 770 1360C690 1410 560 1390 556 1260" fill="none" stroke="#E6332D" stroke-width="13" stroke-linecap="round"/>`);
window.EP={scenes:[
{id:'u1',start:'0',html:`${foto('H1.jpg','.5 .5 1.0 .6 .52 1.08')}${SERI}
 <div class="title" style="top:290px"><span class="st y" data-r="-2" style="font-size:124px;transform:rotate(-2deg)">PIN-ku ketahuan?!</span></div>
 ${kotak(490,(d,i)=>TITIK+ANGKA(d,`data-i="${['0.12','0.4','0.68','0.95'][i]}" data-a="pop" data-d=".18"`))}
 <div class="abs" style="left:0;right:0;top:724px;text-align:center;z-index:20"><span style="background:rgba(23,24,28,.78);color:#fff;font-weight:600;font-size:30px;padding:6px 18px 8px;border-radius:8px">PIN contoh</span></div>`,capY:1330},
{id:'u2',start:'@layarnya#2',html:`${panggung('H2.jpg','.55 .55 1.0 .62 .6 1.3',JEJAK('@jempolnya'),'data-k0="@kelihatan" data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@layarnya" style="font-size:112px">Yang kelihatan</span></span><span class="row"><span class="st r" data-i="@jempolnya" data-a="stamp" data-r="-2" style="font-size:124px">cuma jempolnya</span></span></div>`,capY:1515},
{id:'u3',start:'@ini',bg:'cream',html:`${tag('ilustrasi')}
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@rame" data-a="stamp" data-r="-2" style="font-size:132px">Lagi rame</span></span></div>
 <div style="position:absolute;left:0;top:0;transform:rotate(-9deg);transform-origin:300px 900px">${kartuV(90,640,'s+.05','',330,420)}</div><div style="position:absolute;left:0;top:0;transform:rotate(9deg);transform-origin:800px 900px">${kartuV(660,640,'s+.15','',330,420)}</div>
 <div class="abs" style="left:300px;top:520px;width:480px;height:640px;border-radius:40px;background:#fff;overflow:hidden;text-align:center;box-shadow:0 22px 60px rgba(23,24,28,.3);z-index:8" data-i="@sejak" data-a="down"><div style="height:140px;background:var(--red);color:#fff;font-family:Anton;font-size:88px;line-height:134px;letter-spacing:2px">DES 2026</div><div style="font-family:Anton;font-size:360px;line-height:440px">16</div></div>`},
{id:'u4',start:'@lima',bg:'cream',html:`${tag('kartu video digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">5 video, PIN 4 angka</span></span></div>
 ${KISI.map(([x,y],i)=>kartuV(x,y,`s+${(.1+i*.2).toFixed(2)}`)).join('')}`},
{id:'u5',start:'@baru',lead:.02,bg:'cream',html:`${tag('kartu video digambar ulang')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-o="@empat" style="font-size:112px">5 video, PIN 4 angka</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@empat" data-a="stamp" data-r="-2" style="font-size:124px">4 dari 5 ketebak?</span></span></div>
 ${KISI.map(([x,y],i)=>kartuV(x,y,'s-1',i===2?'':`@empat+${(.05+i*.12).toFixed(2)}`)).join('')}
 <div class="src" style="top:1440px;font-size:34px" data-i="@pembuat" data-a="fade">GPT-6.3 Astra. Tes perusahaan Intelligence,<br>16 Desember 2026</div>`},
{id:'u6',start:'@serem',bg:'cream',html:`${tag('contoh daftar tebakan')}
 <div class="title" style="top:560px"><span class="row"><span class="st k" data-i="s" data-o="@bentar" data-a="stamp" style="font-size:270px">Serem?</span></span></div>
 <div class="title" style="top:560px"><span class="row"><span class="st y" data-i="@bentar" data-o="@tiap" data-a="stamp" data-r="-3" style="font-size:250px">Bentar...</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@tiap" style="font-size:112px">1 video = 10 tebakan</span></span></div>
 <div data-i="@tiap" data-a="fade">${kartuV(60,560,'@tiap','',340,460)}</div>
 <div class="abs" style="left:440px;top:440px;width:580px;height:790px;z-index:5">${TEBAK.map((n,i)=>`<div class="abs" style="left:${(i%2)*294}px;top:${Math.floor(i/2)*158}px;width:280px;height:142px;border-radius:26px;background:#fff;border:4px solid var(--line);text-align:center;font-family:Anton;font-size:84px;line-height:128px" data-i="@boleh+${(i*.11).toFixed(2)}" data-a="pop" data-d=".2">${n}</div>`).join('')}</div>
 <div class="abs" style="inset:0;z-index:9">${svg('<path data-draw data-t0="@kali" data-dd=".35" d="M452 958C470 890 700 890 726 960C744 1050 640 1082 560 1072C470 1062 430 1020 460 950" fill="none" stroke="#E6332D" stroke-width="14" stroke-linecap="round"/>')}</div>`},
{id:'u7',start:'@videonya',html:`${tagG('dicek 28 Des 2026')}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="s" style="font-size:124px">Cuma 5 video</span></span></div>
 <div class="abs" style="left:0;right:0;top:430px;text-align:center;font-family:Anton;font-size:430px;line-height:1;color:var(--yellow)" data-i="@cuma" data-o="@cara" data-a="stamp">5</div>
 <div class="abs" style="left:170px;top:560px;width:740px;height:520px;z-index:6" data-i="@cara" data-a="up"><i class="abs" style="left:0;top:0;width:300px;height:100px;border-radius:30px 30px 0 0;background:#d9a92a"></i><i class="abs" style="left:0;top:60px;right:0;bottom:0;border-radius:0 34px 34px 34px;background:var(--yellow)"></i><div class="abs" style="left:0;right:0;top:110px;text-align:center;font-family:Anton;font-size:120px;color:var(--ink)">CARA TES</div><div class="abs" style="left:295px;top:300px" data-i="@nggak" data-a="stamp">${GEMBOK('#17181C')}</div></div>
 <div class="title" style="top:1110px"><span class="st r" data-i="@nggak" data-a="stamp" data-r="-2" style="font-size:104px">Nggak dibuka</span></div>`},
{id:'u8',start:'@wartawan',html:`${tagG('angka contoh')}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@nyoba" style="font-size:102px">The Verge nyoba ulang</span></span></div>
 ${JATUH.map(([n,x,d],i)=>`<div class="abs" style="left:${x}px;top:${450+Math.floor(i/2)*200+(i%2)*60}px;width:290px;height:150px;border-radius:26px;background:var(--cream);text-align:center;font-family:Anton;font-size:96px;line-height:140px;color:#55544e;z-index:4" data-i="@nyoba+${d}" data-a="down" data-r="${[-6,5,3,-4,-3,6][i]}">${n}<i class="abs" style="left:14px;right:14px;top:66px;height:14px;border-radius:7px;background:var(--red)" data-i="@hasilnya+${(.1+i*.1).toFixed(2)}" data-a="wipe" data-d=".15"></i></div>`).join('')}
 <div class="stamp" style="left:190px;top:700px;font-size:210px" data-i="@ngawur" data-a="stamp" data-r="-6">Ngawur</div>
 <div class="src" style="top:1440px;font-size:34px" data-i="@the" data-a="fade">The Verge, lewat The Next Web, 20 Des 2026</div>`},
{id:'u9',start:'@yang',html:`${foto('H3.jpg','.5 .5 1.0 .5 .52 1.08')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">Yang berhasil:</span></span><span class="row"><span class="st y" data-i="@tulisan" data-a="stamp" data-r="-2" style="font-size:124px">tulisan tangan</span></span></div>`,capY:1330},
{id:'u10',start:'@kertasnya',html:`${foto('H3.jpg','.5 .46 1.1 .5 .43 1.25','','<div class="tag">gambar AI, ilustrasi · tulisan contoh</div>')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@baca" style="font-size:100px">Dari gerak pulpennya!</span></span></div>
 <div class="abs" style="left:130px;top:425px;width:820px;text-align:center;font-family:Caveat;font-weight:700;font-size:220px;line-height:1;color:var(--yellow);-webkit-text-stroke:18px #17181C;paint-order:stroke fill;z-index:18;white-space:nowrap;padding:0 20px 20px" data-i="@baca" data-a="wipe" data-d="1.5">beli telur</div>`,capY:1330},
{id:'u11',start:'@jadi',html:`${foto('H4.jpg','.5 .5 1.0 .5 .5 1.25','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@takutnya" style="font-size:112px">Takut secukupnya</span></span><span class="row"><span class="st g" data-i="@nutupnya" data-a="stamp" data-r="-2" style="font-size:112px">nutupnya sekalian</span></span></div>`,capY:1330},
{id:'u12',start:'@selama',html:`${panggung('H2.jpg','.6 .58 1.2 .6 .58 1.3',LINGKAR('@tutupin'))}
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@tutupin" data-a="stamp" style="font-size:132px">Layar &#10003;</span></span><span class="row"><span class="st r" data-i="@layarnya+.25" data-a="stamp" data-r="-2" style="font-size:132px">Tangan ?</span></span></div>`,capY:1515},
{id:'u13',start:'@mulai',html:`${foto('H5.jpg','.55 .55 1.0 .62 .66 1.35','data-ke="io"')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@tangannya" data-a="stamp" data-r="-2" style="font-size:140px">Tangannya juga</span></span></div>`,capY:1515},
{id:'u14',start:'@login',html:`${foto('H6.jpg','.5 .5 1.0 .6 .55 1.15')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:132px">1. Login</span></span><span class="row"><span class="st g" data-i="@sidik" data-a="stamp" style="font-size:92px">Sidik jari atau wajah</span></span></div>`,capY:1400},
{id:'u15',start:'@transfer',html:`${foto('H5.jpg','.62 .68 1.35 .64 .7 1.75')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:132px">2. Ngetik PIN</span></span><span class="row"><span class="st g" data-i="@tutupin" data-a="stamp" data-r="-2" style="font-size:112px">Tutupin tangannya</span></span></div>`,capY:1515},
{id:'u16',start:'@lagi',html:`${foto('H7.jpg','.5 .5 1.0 .5 .5 1.12')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:132px">3. Video call</span></span><span class="row"><span class="st g" data-i="@tutup" data-a="stamp" data-r="-2" style="font-size:112px">Tutup kameranya</span></span></div>`,capY:1330},
{id:'u17',start:'@simpan',html:`${foto('H7.jpg','.5 .5 1.12 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px;right:150px"><span class="row"><span class="st y" data-i="s" data-a="stamp" style="font-size:132px">Simpan dulu</span></span></div>
 <div class="title" style="top:436px"><span class="row"><span class="st k" data-i="@sebelum" style="font-size:84px">sebelum buka m-banking</span></span></div>
 <div class="abs" style="left:872px;top:262px;z-index:20" data-i="s" data-a="stamp">${SIMPAN}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@buka" data-a="pop"><span style="display:inline-block;background:#fff;color:var(--ink);font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'u18',start:'@karena',html:`${foto('H1.jpg','.6 .52 1.08 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:290px"><span class="st k" data-i="@belum" data-o="e-.35" style="font-size:84px">Belum tentu lihat layarmu</span></div>
 <div class="title" style="top:290px"><span class="st y" data-i="e-.3" data-a="fade" data-d=".15" data-r="-2" style="font-size:124px">PIN-ku ketahuan?!</span></div>
 ${kotak(490,(d,i)=>TITIK+ANGKA(d,`data-i="s" data-a="fade" data-d=".05" data-o="@ngintip+${(.05+i*.16).toFixed(2)}"`))}
 <div class="abs" style="left:0;right:0;top:724px;text-align:center;z-index:20"><span style="background:rgba(23,24,28,.78);color:#fff;font-weight:600;font-size:30px;padding:6px 18px 8px;border-radius:8px">PIN contoh</span></div>`,capY:1330}
]};
