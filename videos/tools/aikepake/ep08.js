/* Episode 08: Lemburku Empat Jam, Kok Ditulis Minus Dua Puluh?! (rumus lembur lewat tengah malam) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const foto=(f,kb,x='',t=TAG)=>`<div class="frame full">${img(f,kb,x)}</div>${t}`;
/* foto pembuka: Bayu dan kertasnya. Tulisan di kertas ditempel lewat kode, ikut gerak kamera foto */
const kertas=(kb,lapis,x='')=>`<div class="frame" style="left:-140px;top:-240px;right:-140px;bottom:-240px;filter:blur(40px)"><img src="${A}H1.jpg"></div><div class="frame full" style="top:-100px;bottom:100px;-webkit-mask-image:linear-gradient(to top,transparent 0,#000 160px)">${img('H1.jpg',kb,x)}${lapis.map(([f,y=''])=>img('K_'+f+'.png',kb,x+' '+y)).join('')}</div>${TAG}`;
/* lembar Excel digambar ulang, data contoh */
const RH=88,KL=[80,290,190,200,200];
const D=[['Bayu','21.00','01.00','4','−20'],['Karyawan 2','18.00','20.00','2','2'],['Karyawan 3','22.00','00.30','2,5','−21,5'],['Karyawan 4','17.00','20.30','3,5','3,5'],['Karyawan 5','23.00','02.00','3','−21'],['Karyawan 6','19.00','22.00','3','3'],['Karyawan 7','18.00','21.30','3,5','3,5']];
const sel=(j,t,s='')=>`<span style="width:${KL[j]}px;height:${RH}px;line-height:${RH-4}px;padding:0 18px;border-right:2px solid #e6e1d5;border-bottom:2px solid #e6e1d5;white-space:nowrap;flex:none;font-variant-numeric:tabular-nums;${j>1?'text-align:center;':''}${j===0?'background:#efeade;color:#77756d;text-align:center;padding:0;font-size:32px;':''}${s}">${t}</span>`;
const huruf=(on={})=>`<div style="background:#e6e1d5;display:flex;font-weight:800;font-size:44px;color:#77756d">${['','A','B','C','D'].map((k,j)=>`<span style="position:relative;width:${KL[j]}px;height:76px;line-height:72px;text-align:center;border-right:2px solid #d3ccbb">${k}${on[k]?`<i class="abs" style="inset:0;font-style:normal;background:var(--green);color:#fff" data-i="${on[k]}" data-a="pop">${k}</i>`:''}</span>`).join('')}</div>`;
const judul=`<div style="display:flex;font-weight:800;font-size:36px">${sel(0,1)}${sel(1,'NAMA')}${sel(2,'MULAI')}${sel(3,'SELESAI')}${sel(4,'LEMBUR')}</div>`;
const baris=(i,c='')=>`<div style="display:flex;font-weight:600;font-size:40px">${sel(0,i+1)}${sel(1,D[i-1][0],i===1?'font-weight:800;font-size:44px':'font-size:36px')}${sel(2,D[i-1][1])}${sel(3,D[i-1][2])}${sel(4,`<span class="d${i}">${c}</span>`,'font-weight:800;font-size:46px')}</div>`;
const lembar=(y,n,on={},x='data-i="s" data-a="up" data-d=".2"',c=()=>'')=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${76+RH*(n+1)+6}px;border-radius:24px;overflow:hidden;border:3px solid var(--line)" ${x}>${huruf(on)}${judul}${[...Array(n)].map((_,k)=>baris(k+1,c(k+1))).join('')}</div>`;
const kode=(t,s=46)=>`<span style="font-family:Plex;font-weight:700;font-size:${s}px;white-space:nowrap">${t}</span>`;
const stabilo=t=>`<span style="background:#FFD23F;box-shadow:0 0 0 7px #FFD23F;border-radius:4px;-webkit-box-decoration-break:clone">${t}</span>`;
const kartu=(isi,h,bawah='')=>`<div class="card" style="left:60px;top:410px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:34px;font-weight:700;font-size:38px;color:#77756d">Gemini</div>
 <div class="abs" style="left:52px;top:96px;width:860px;font-weight:700;font-size:52px;line-height:1.32">${isi}</div>${bawah}</div>`;
const P=['Buatkan rumus Excel buat hitung lembur.','Mulai di kolom B, selesai di kolom C.','Ada yang pulang lewat tengah malam.','Hasilnya angka jam.'];
const KOPI='<svg width="52" height="60" viewBox="0 0 58 66"><rect x="16" y="4" width="38" height="46" rx="9" fill="none" stroke="#fff" stroke-width="6"/><path d="M8 16v36a10 10 0 0 0 10 10h24" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>';
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const BERKAS='<svg width="74" height="90" viewBox="0 0 74 90"><path d="M6 4h40l22 22v60H6z" fill="#1E9E5A"/><path d="M46 4v22h22z" fill="#0f6e3c"/><path d="M22 44l28 28M50 44L22 72" stroke="#fff" stroke-width="8" stroke-linecap="round"/></svg>';
const TGL='tampilan digambar ulang · Gemini bisa gratis, ada batas pakai';
window.EP={scenes:[
{id:'s1',start:'0',html:`${kertas('.56 .9 1.15 .56 .9 1.2',[['judul'],['min20'],['lingkar']])}${SERI}`,capY:1515},
{id:'s2',start:'@bayu',html:`${foto('H2.jpg','.5 .5 1.0 .48 .5 1.08')}
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@hitung" data-a="stamp" data-r="-2" style="font-size:124px">Stok opname</span></span><span class="row"><span class="st k" data-i="@akhir" style="font-size:104px">akhir tahun</span></span></div>`,capY:1330},
{id:'s3',start:'@mulai',html:`${foto('H2b.jpg','.5 .5 1.0 .48 .46 1.12')}
 <div class="abs" style="left:190px;top:270px;width:700px;height:230px;border-radius:34px;background:#101114;border:6px solid #34363d;text-align:center;box-shadow:0 18px 50px rgba(0,0,0,.45);z-index:20" data-i="s" data-a="pop"><span class="jam" style="font-family:Plex;font-weight:700;font-size:180px;line-height:206px;color:#ff6b5e;letter-spacing:4px">21.00</span></div>
 <div class="title" style="top:528px"><span class="st g" data-i="@pagi" data-a="stamp" data-r="-2" style="font-size:124px">= 4 jam</span></div>`,capY:1330,
 update(t,s){const a=at('@malam',s),b=at('@satu',s)+.1,m=21*60+Math.round(240*E3.io(clamp((t-a)/(b-a)))/5)*5,h=Math.floor(m/60)%24;s.el.querySelector('.jam').textContent=String(h).padStart(2,'0')+'.'+String(m%60).padStart(2,'0')}},
{id:'s4',start:'@yang',html:`${foto('H3.jpg','.5 .5 1.0 .44 .5 1.1','','<div class="tag">gambar AI, ilustrasi · contoh data</div>')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@empat" data-a="stamp" style="font-size:132px">40 orang</span></span><span class="row"><span class="st r" data-i="@sore" data-a="stamp" data-r="-2" style="font-size:112px">Sore ini!</span></span></div>
 <div class="card" style="left:716px;top:610px;width:304px;height:640px;border-radius:22px;overflow:hidden" data-i="@empat" data-a="up"><div class="daf">${[...Array(40)].map((_,i)=>`<div style="height:72px;line-height:70px;border-bottom:2px solid #e6e1d5;padding-left:22px;font-weight:700;font-size:32px;white-space:nowrap"><span style="color:#a39e90;display:inline-block;width:56px">${i+1}</span>${i?'Karyawan':'Bayu'}</div>`).join('')}</div></div>`,capY:1330,
 update(t,s){const a=at('@puluh',s),p=E3.io(clamp((t-a)/(s.t1-a)));s.el.querySelector('.daf').style.transform=`translateY(${-p*(40*72-640)}px)`}},
{id:'s5',start:'@di',bg:'cream',html:`<div class="tag">contoh data · Excel digambar ulang</div>
 <div class="abs" style="left:60px;top:280px;width:960px;height:120px;border-radius:24px;background:#fff;border:3px solid var(--line);display:flex;align-items:center;padding:0 34px" data-i="s" data-a="up" data-d=".2"><span style="font-family:Plex;font-weight:700;font-size:44px;color:#77756d;width:120px;border-right:3px solid #e6e1d5;margin-right:34px">D2</span><span style="font-family:Plex;font-weight:700;font-size:58px" data-type data-t0="@ngurangin" data-t1="@jam#2>">=(C2-B2)*24</span></div>
 ${lembar(430,6,{C:'@selesai',B:'@mulai'})}
 <div class="abs" style="left:823px;top:596px;width:194px;height:84px;border:7px solid var(--green);z-index:12" data-i="@ngurangin" data-a="pop"></div>`},
{id:'s6',start:'@masalahnya',bg:'cream',html:`<div class="tag">ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@excel" style="font-size:112px">Excel cuma lihat</span></span><span class="row"><span class="st r" data-i="@nggak" data-a="stamp" data-r="-2" style="font-size:124px">jamnya</span></span></div>
 <svg class="abs" style="left:0;top:0;z-index:10" width="1080" height="1920" font-family="Inter" font-weight="800">
 <g data-i="s+.1" data-a="fade"><rect x="60" y="716" width="960" height="60" rx="30" fill="#ddd5c4"/><text x="60" y="830" font-size="34" fill="#77756d">00.00</text><text x="540" y="830" font-size="34" fill="#77756d" text-anchor="middle">satu hari</text><text x="1020" y="830" font-size="34" fill="#77756d" text-anchor="end">24.00</text></g>
 <g data-i="@excel" data-a="fade"><circle cx="100" cy="746" r="36" fill="#E6332D"/><text x="60" y="686" font-size="56" fill="#E6332D">pulang 01.00</text></g>
 <g data-i="@nggak" data-a="fade"><circle cx="900" cy="746" r="36" fill="#17181C"/><text x="1020" y="686" font-size="56" text-anchor="end">mulai 21.00</text></g></svg>
 <div class="abs" style="left:60px;top:872px;width:960px;height:374px;z-index:11" data-i="@itu" data-a="up"><svg width="960" height="374" font-family="Inter" font-weight="800"><rect width="960" height="374" rx="34" fill="#17181C"/><text x="44" y="70" font-size="38" fill="#b9b4a7">SEBENARNYA</text>
 <rect x="44" y="170" width="450" height="60" rx="14" fill="#4a4c54"/><rect x="506" y="170" width="410" height="60" rx="14" fill="#6b5a1c"/><text x="70" y="290" font-size="40" fill="#fff">hari kerja</text><text x="890" y="290" font-size="40" fill="#FFD23F" text-anchor="end">besoknya</text>
 <circle cx="420" cy="200" r="30" fill="#fff"/><text x="470" y="142" font-size="46" fill="#fff" text-anchor="end">21.00</text><circle cx="592" cy="200" r="30" fill="#1E9E5A"/><text x="532" y="142" font-size="46" fill="#5fe09b">01.00</text><text x="516" y="352" font-size="46" fill="#5fe09b" text-anchor="middle">4 jam</text></svg>
 <i class="abs" style="left:495px;top:96px;width:10px;height:210px;background:#FFD23F;box-shadow:0 0 30px 6px rgba(255,210,63,.8);border-radius:5px" data-i="@ganti" data-a="fade"></i></div>`},
{id:'s7',start:'@satu',bg:'cream',html:`<div class="tag">contoh data</div>
 <div class="abs" style="left:0;right:0;top:280px;text-align:center;font-family:Anton;font-size:290px;line-height:1.1;white-space:nowrap"><span style="display:inline-block" data-i="s" data-a="pop">1</span><span style="display:inline-block;margin-left:50px" data-i="@dikurang" data-a="pop">−</span><span style="display:inline-block;margin-left:50px" data-i="@dua" data-a="pop">21</span></div>
 <div class="abs" style="left:0;right:0;top:640px;text-align:center;font-family:Anton;font-size:350px;line-height:1.1;color:var(--red);white-space:nowrap" data-i="@minus" data-a="stamp">= −20</div>
 <div class="card" style="left:60px;top:1080px;width:960px;height:120px;border-radius:24px;overflow:hidden;border:3px solid var(--line);display:flex;align-items:center;font-weight:800;font-size:46px" data-i="s" data-a="up" data-d=".2"><span style="width:290px;padding-left:36px">Bayu</span><span style="width:200px">21.00</span><span style="width:210px">01.00</span><span style="position:relative;flex:1;height:120px;line-height:114px;text-align:center;border-left:3px solid #e6e1d5"><i class="abs" style="inset:0;font-style:normal;background:var(--red);color:#fff;font-size:60px" data-i="@minus" data-a="pop">−20</i></span></div>`},
{id:'s8',start:'@nadia',html:`${foto('H4.jpg','.5 .52 1.0 .52 .6 1.22','data-k0="s+.5" data-ke="io"')}
 <div class="abs" style="left:0;top:0;z-index:20" data-i="s" data-o="@eits" data-a="pop"><div class="abs kirim" style="left:80px;top:300px;width:560px;height:150px;background:#fff;border-radius:28px;box-shadow:0 14px 40px rgba(23,24,28,.35);display:flex;align-items:center;gap:24px;padding:0 30px;font-weight:800;font-size:44px;white-space:nowrap">${BERKAS}rekap-lembur</div></div>
 <div class="abs" style="left:820px;top:292px;width:170px;height:170px;border-radius:50%;background:var(--ink);color:#fff;font-family:Anton;font-size:84px;line-height:160px;text-align:center;border:6px solid #fff;z-index:19" data-i="s" data-o="@eits" data-a="pop">AI</div>
 <div class="stamp" style="left:252px;top:276px;font-size:220px" data-i="@eits" data-a="stamp" data-r="-5">Eits!</div>`,capY:1330,
 update(t,s){const a=at('@ngirim',s),b=at('@ai',s)+.3;s.el.querySelector('.kirim').style.transform=`translateX(${150*E3.io(clamp((t-a)/(b-a)))}px)`}},
{id:'s9',start:'@isinya',bg:'cream',html:`<div class="tag">contoh data, isinya diburamkan</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:96px">Ini data orang lain</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:800px;border-radius:26px;overflow:hidden;border:3px solid var(--line)" data-i="s" data-a="up" data-d=".2">
 ${[...Array(9)].map((_,r)=>`<div style="height:89px;display:flex;align-items:center;border-bottom:2px solid #e6e1d5;${r?'':'background:#e6e1d5;'}font-weight:800;font-size:42px"><span style="width:90px;text-align:center;color:#77756d;font-size:32px">${r+1}</span><span style="width:450px;padding-left:20px">${r?`<i style="display:block;width:${[300,220,340,260,310,240,330,280][r-1]}px;height:30px;border-radius:15px;background:#c9c1af;filter:blur(5px)"></i>`:'NAMA'}</span><span style="width:400px;padding-left:20px">${r?`<i style="display:block;width:${[240,280,220,260,230,270,250,240][r-1]}px;height:30px;border-radius:15px;background:#c9c1af;filter:blur(5px)"></i>`:'GAJI'}</span></div>`).join('')}
 <i class="abs" style="left:92px;top:0;width:446px;height:800px;border:12px solid var(--red);border-radius:16px;background:rgba(230,51,45,.1)" data-i="@nama" data-a="pop"></i><i class="abs" style="left:544px;top:0;width:400px;height:800px;border:12px solid var(--red);border-radius:16px;background:rgba(230,51,45,.1)" data-i="@gaji" data-a="pop"></i></div>
 <div class="stamp" style="left:136px;top:720px;font-size:124px" data-i="@orang" data-a="stamp" data-r="-6">Jangan dikirim</div>`},
{id:'s10',start:'@padahal',html:`${foto('H5.jpg','.5 .5 1.0 .54 .54 1.1')}
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@butuh" style="font-size:124px">Datanya</span></span><span class="row"><span class="st g" data-i="@ceritanya" data-a="stamp" data-r="-2" style="font-size:140px">Ceritanya</span></span></div>
 <svg class="abs" style="left:0;top:0;z-index:22" width="1080" height="1920"><path data-draw data-t0="@datanya+.1" data-dd=".3" d="M300 352C440 326 640 366 786 336" fill="none" stroke="#E6332D" stroke-width="20" stroke-linecap="round"/></svg>`,capY:1330},
{id:'s11',start:'@ketik',bg:'cream',html:`<div class="tag">${TGL}</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:104px">Ketik ini:</span></span></div>
 ${kartu(`<span data-type data-t0="@buatkan" data-t1="@lembur>">${P[0]}</span>`,470)}
 ${lembar(920,2,{},'data-i="s" data-a="up" data-d=".2"')}`},
{id:'s12',start:'@mulai',lead:.02,bg:'cream',html:`<div class="tag">${TGL}</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" style="font-size:104px">Ketik ini:</span></span></div>
 ${kartu(`${P[0]} <span data-type data-t0="@mulai" data-t1="@C>">${P[1]}</span>`,470)}
 ${lembar(920,2,{B:'@B-.1',C:'@C-.1'},'')}
 <div class="abs" style="left:433px;top:998px;width:190px;height:260px;border:8px solid var(--green);background:rgba(30,158,90,.12);z-index:12" data-i="@B-.1" data-a="pop"></div><div class="abs" style="left:623px;top:998px;width:200px;height:260px;border:8px solid var(--green);background:rgba(30,158,90,.12);z-index:12" data-i="@C-.1" data-a="pop"></div>`},
{id:'s13',start:'@ada',lead:.02,bg:'cream',html:`<div class="tag">${TGL}</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" style="font-size:104px">Ketik ini:</span></span></div>
 ${kartu(`${P[0]} ${P[1]} <span style="background:#FFD23F;box-shadow:0 0 0 7px #FFD23F;border-radius:4px;-webkit-box-decoration-break:clone" data-type data-t0="@ada" data-t1="@malam>">${P[2]}</span> <span data-type data-t0="@hasilnya" data-t1="@jam>">${P[3]}</span>`,470,`<div class="abs" style="right:36px;bottom:30px" data-i="@jam" data-a="pop">${ICON.send}</div>`)}
 ${lembar(920,2,{},'')}`},
{id:'s14',start:'@kalimat',html:`<div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@itu" data-a="stamp" data-r="-2" style="font-size:132px">Ini kuncinya!</span></span></div>
 <div class="abs" style="left:70px;top:560px;width:940px;text-align:center;font-weight:800;font-size:124px;line-height:1.34" data-i="s" data-a="pop">${stabilo('Ada yang pulang lewat tengah malam.')}</div>`},
{id:'s15',start:'@AI',html:`${foto('H5.jpg','.44 .48 1.35 .42 .46 1.55')}
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" style="font-size:112px">AI cuma sepintar</span></span><span class="row"><span class="st y" data-i="@cerita" data-a="stamp" data-r="-2" style="font-size:88px">cerita yang kamu kasih</span></span></div>`,capY:1330},
{id:'s16',start:'@rumusnya',bg:'cream',html:`<div class="tag">jawaban Gemini 28 Des 2026, digambar ulang · contoh data</div>
 <div class="abs" style="left:60px;top:270px;width:960px;height:216px;border-radius:44px;background:#17181C;color:#fff" data-i="s" data-a="up" data-d=".2"><div class="abs" style="left:46px;top:34px;font-weight:600;font-size:36px;color:#b9b4a7">excel</div><div class="abs" style="left:46px;top:100px">${kode('=MOD(C2-B2, 1)*24',64)}</div><div class="abs" style="right:46px;top:36px">${KOPI}</div></div>
 ${lembar(530,6,{},'data-i="s+.1" data-a="up" data-d=".2"')}
 <div class="abs" style="left:823px;top:696px;width:194px;height:84px;border:7px solid var(--green);z-index:12" data-i="@coba" data-a="pop"></div>
 <div class="abs" style="right:66px;top:800px;background:#17181C;color:#fff;border-radius:16px;padding:14px 24px 18px;z-index:13" data-i="@coba" data-o="@harusnya" data-a="pop">${kode('=MOD(C2-B2, 1)*24',42)}</div>
 <div class="stamp" style="left:500px;top:850px;font-size:170px;color:var(--green);border-color:var(--green)" data-i="@empat" data-a="stamp" data-r="-5">4 jam</div>
 <div class="src" style="top:1440px;font-size:34px">Muncul error? Ganti koma jadi titik koma.</div>`,
 update(t,s){s.el.querySelector('.d1').textContent=t>=at('@harusnya',s)?'4':''}},
{id:'s17',start:'@pas',bg:'cream',html:`<div class="tag">contoh data · untuk lembur di bawah 24 jam</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" data-o="@istirahatnya" style="font-size:104px">Pas? Baru tarik</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="@istirahatnya" data-a="stamp" style="font-size:84px">Istirahat belum dipotong</span></span></div>
 ${lembar(430,7,{},'')}
 <div class="abs kot" style="left:823px;top:596px;width:194px;height:84px;border:7px solid var(--green);z-index:12"></div><i class="abs geng" style="left:1000px;top:666px;width:30px;height:30px;background:var(--green);border:5px solid #fff;z-index:13"></i>`,
 update(t,s){const a=at('@tarik',s)-.05,b=at('@bawah>',s)+.1,p=E3.io(clamp((t-a)/(b-a)));for(let i=1;i<=7;i++)s.el.querySelector('.d'+i).textContent=i===1||p*6>=i-1.4?D[i-1][3]:'';s.el.querySelector('.kot').style.height=(84+p*6*RH)+'px';s.el.querySelector('.geng').style.top=(666+p*6*RH)+'px'}},
{id:'s18',start:'@simpan',html:`${foto('H6.jpg','.5 .5 1.06 .5 .5 1.0','data-ke="io"')}
 <div class="title" style="top:262px;right:150px"><span class="row"><span class="st y" data-i="s" style="font-size:108px">Simpan buat</span></span></div>
 <div class="title" style="top:410px"><span class="row"><span class="st y" data-i="@rekap" style="font-size:100px">rekap akhir bulan</span></span></div>
 <div class="abs" style="left:862px;top:250px" data-i="s" data-a="stamp">${SIMPAN}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@bulan" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'s19',start:'@biar',html:`${kertas('.56 .9 1.2 .56 .9 1.15',[['judul'],['empat','data-o="@minus"'],['min20','data-i="@minus" data-d=".15"'],['lingkar','data-i="@dua" data-d=".2"']],'data-ke="io" ')}`,capY:1515}
]};
