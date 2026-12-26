/* Episode 04: Jangan Suruh AI Ngitung! (rumus Excel masa kerja) */
const hl=(t,w)=>`<span style="position:relative;white-space:nowrap"><i class="abs" style="left:-8px;right:-8px;top:14%;bottom:2%;background:#FFD23F" data-i="${w}" data-a="wipe" data-d=".2"></i><span style="position:relative">${t}</span></span>`;
const buram=(f,b=.42)=>`<div class="frame full" style="filter:blur(16px) brightness(${b})">${img(f,'.5 .5 1.12 .5 .5 1.2')}</div>`;
/* data contoh: 300 karyawan karangan. Hari ini di cerita = Senin 28 Desember 2026. */
const HARI=[2026,12,28],GENAP=8;
const masuk=i=>{if(i===GENAP)return[2021,12,29];const a=(i*7919+13)%97,b=(i*104729+7)%89;return[2012+a%14,1+b%12,1+(a*3+b)%28]};
const masa=([y,m,d])=>HARI[0]-y-((HARI[1]<m||(HARI[1]===m&&HARI[2]<d))?1:0);
const dua=n=>String(n).padStart(2,'0'),tgl=([y,m,d])=>`${dua(d)}/${dua(m)}/${y}`;
/* lembar Excel digambar ulang. isi(i,baris) mengembalikan isi kolom C */
const RH=88,KOL=[92,310,318,240];
const kepala=(x='')=>`<div class="abs" style="left:0;top:0;width:960px;height:64px;background:#e6e1d5;display:flex;font-weight:700;font-size:34px;color:#77756d;z-index:3">${['','A','B','C'].map((k,j)=>`<span style="width:${KOL[j]}px;height:64px;line-height:62px;text-align:center;border-right:2px solid #d3ccbb;${x&&k===x?'background:#1E9E5A;color:#fff':''}">${k}</span>`).join('')}</div>`;
const sel=(j,t,s='')=>`<span style="width:${KOL[j]}px;height:${RH}px;line-height:${RH-4}px;padding:0 20px;border-right:2px solid #e6e1d5;border-bottom:2px solid #e6e1d5;white-space:nowrap;flex:none;${j===0?'background:#efeade;color:#77756d;text-align:center;padding:0;font-size:32px;':''}${s}">${t}</span>`;
const judul=`<div style="display:flex;font-weight:800;font-size:38px">${sel(0,1)}${sel(1,'NAMA')}${sel(2,'TGL MASUK')}${sel(3,'MASA KERJA','font-size:29px')}</div>`;
const baris=(i,c='',x='')=>`<div class="b${i}" style="display:flex;font-weight:600;font-size:40px;${x}">${sel(0,i+1)}${sel(1,'Karyawan '+i,'font-size:36px')}${sel(2,tgl(masuk(i)),'font-variant-numeric:tabular-nums')}<span class="c${i}" style="width:${KOL[3]}px;height:${RH}px;line-height:${RH-4}px;text-align:center;font-weight:800;border-bottom:2px solid #e6e1d5;flex:none">${c}</span></div>`;
const lembar=(y,h,isi,k='',x='data-i="s" data-a="up"')=>`<div class="card" style="left:60px;top:${y}px;width:960px;height:${h}px;border-radius:26px;overflow:hidden;border:3px solid var(--line)" ${x}>${kepala(k)}<div class="abs gul" style="left:0;top:64px;width:960px">${isi}</div></div>`;
const deret=(a,b,f=()=>'')=>[...Array(b-a+1)].map((_,k)=>baris(a+k,f(a+k))).join('');
const kode=(t,s=46)=>`<div style="font-family:Plex;font-weight:700;font-size:${s}px;white-space:nowrap">${t}</div>`;
const R='=DATEDIF(B2, TODAY(), "Y")';
const KOPI='<svg width="58" height="66" viewBox="0 0 58 66"><rect x="16" y="4" width="38" height="46" rx="9" fill="none" stroke="#fff" stroke-width="6"/><path d="M8 16v36a10 10 0 0 0 10 10h24" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>';
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
window.EP={scenes:[
{id:'b1',start:'0',html:`${geser('H1.jpg','.5 .5 1.0 .5 .56 1.06',70)}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" style="font-size:112px">“300 karyawan.</span></span></div>
 <div class="title" style="top:414px;right:330px"><span class="st r" data-i="@sore" data-a="stamp" data-r="-2" style="font-size:104px">Sore ini, ya!”</span></div>`},
{id:'b2',start:'@kata',html:`<div class="frame full">${img('H2.jpg','.5 .5 1.0 .48 .5 1.12')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:270px"><span class="row"><span class="st y" data-i="@komentar" data-r="-2" style="font-size:112px">Gampang, katanya</span></span></div>`},
{id:'b3',start:'@kirim',html:`${buram('H2.jpg')}<div class="tag">komentar asli, nama disamarkan</div>
 <div class="card" style="left:60px;top:290px;width:960px;height:890px;padding:46px 56px" data-i="s" data-a="up"><div class="abs" style="left:56px;top:46px;width:92px;height:92px;border-radius:50%;background:#d9d2c3"></div><div class="abs" style="left:176px;top:60px;width:300px;height:26px;border-radius:13px;background:#d9d2c3"></div><div class="abs" style="left:176px;top:102px;width:180px;height:20px;border-radius:10px;background:#ebe5d8"></div>
 <div style="margin-top:122px;font-weight:700;font-size:60px;line-height:1.32">“tinggal di foto/${hl('kirim file','@kirim')}, ${hl('kirim ke ai','@ke')} ${hl('suruh hitung','@suruh')} ai + langsung jadiin file excel, ${hl('and finish','@beres')}...”</div>
 <div class="abs" style="left:56px;bottom:44px;display:flex;align-items:center;gap:26px"><span style="display:block" data-i="@suka" data-a="pop">${ICON.heart}</span><span style="font-family:Anton;font-size:150px;line-height:1" data-i="@suka" data-a="fade"><span data-count="0|205|0" data-c0="@dua" data-c1="@orang>"></span></span><span style="font-weight:700;font-size:54px;color:#77756d" data-i="@suka" data-a="fade">suka</span></div></div>`},
{id:'b4',start:'@eits',html:`<div class="frame full">${img('H3.jpg','.5 .48 1.0 .5 .46 1.14')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="stamp" style="left:180px;top:268px;font-size:140px" data-i="@eits" data-a="stamp" data-r="-4">Eits, tahan!</div>`},
{id:'b5',start:'@di',bg:'cream',html:`<div class="tag">data contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:88px">Data orang sekantor</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:810px;border-radius:26px;overflow:hidden;border:3px solid var(--line)" data-i="s" data-a="up">
 ${[...Array(9)].map((_,r)=>`<div class="abs" style="left:0;top:${r*90}px;width:960px;height:90px;display:flex;align-items:center;border-bottom:2px solid #e6e1d5;${r?'':'background:#e6e1d5;'}font-weight:${r?600:800};font-size:${r?34:38}px"><span style="width:270px;padding-left:26px">${r?'Karyawan '+r:'NAMA'}</span>${[['NIK',250],['GAJI',190],['NO. HP',230]].map(([k,w])=>`<span style="width:${w}px;padding-left:16px">${r?`<i style="display:block;width:${w-44}px;height:20px;border-radius:10px;background:#ddd5c4"></i>`:k}</span>`).join('')}</div>`).join('')}
 ${[[270,236,'@NIK','NIK'],[520,176,'@gaji','GAJI'],[710,226,'@nomor','NO. HP']].map(([x,w,t,k])=>`<div class="abs" style="left:${x}px;top:0;width:${w}px;height:810px;background:var(--red);border-radius:12px;color:#fff;font-family:Anton;font-size:64px;display:flex;align-items:center;justify-content:center" data-i="${t}" data-a="stamp"><span style="transform:rotate(-90deg);white-space:nowrap">${k}</span></div>`).join('')}</div>`},
{id:'b6',start:'@google',html:`<div class="tag" style="background:rgba(255,255,255,.14)">diringkas dari halaman resminya</div>
 <div class="title" style="top:262px"><span class="row"><span class="st c" data-i="@jangan" style="font-size:112px">Jangan masukkan</span></span><span class="row"><span class="st r" data-i="@info" data-a="stamp" data-r="-2" style="font-size:140px">Info rahasia</span></span></div>
 <div class="card" style="left:60px;top:640px;width:960px;height:490px;padding:52px 60px;background:var(--cream)" data-i="s" data-a="up"><div style="font-family:Plex;font-weight:700;font-size:42px;color:var(--red)">Google, Pusat Privasi Gemini</div>
 <div style="font-weight:700;font-size:56px;line-height:1.32;margin-top:26px">Jangan masukkan info rahasia yang kamu nggak mau dilihat peninjau.</div><div style="font-weight:600;font-size:38px;color:#77756d;margin-top:30px">Sebagian chat dibaca peninjau manusia.</div></div>
 <div class="src" style="top:1440px">Diperbarui 14 Desember 2026</div>`},
{id:'b7',start:'@lagian',bg:'cream',html:`<div class="tag">data contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="s" data-o="@kamu" style="font-size:100px">Kalau 1 baris salah?</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@kamu" style="font-size:100px">Yang salah yang mana?</span></span></div>
 ${lembar(430,810,deret(120,262,i=>masa(masuk(i))))}`,
 update(t,s){const g=s.el.querySelector('.gul'),l=t-s.t0,L=s.t1-s.t0,a=at('@satu',s)-s.t0,b=at('@salah',s)-s.t0+.45;
  /* gulir cepat, melambat di baris 187, lalu lanjut lagi */
  let p;const mid=187-120-3.6;if(l<a)p=mid*E3.out(l/a);else if(l<b)p=mid+(l-a)*.4;else p=mid+(b-a)*.4+(262-120-9-mid)*E3.io(clamp((l-b)/(L-b+.3)));
  g.style.transform=`translateY(${-p*RH}px)`;const m=g.querySelector('.c187'),on=l>a+.1&&l<b+.25;m.textContent=on?'?':masa(masuk(187));m.parentElement.style.background=on&&Math.floor((l-a)*6)%2===0?'#ffd6d3':'';m.style.color=on?'#E6332D':''}},
{id:'b8',start:'@jadi',bg:'cream',html:`<div class="tag">chat ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@jangan" data-o="@suruh#2" style="font-size:92px">Jangan suruh ngitung</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@suruh#2" data-a="stamp" style="font-size:124px" data-r="-1.5">Minta rumusnya!</span></span></div>
 <div class="bub me" style="right:60px;top:510px;font-size:70px;max-width:800px" data-i="s" data-a="up">Hitungin masa kerja 300 orang ini</div><div class="abs" style="left:70px;top:556px" data-i="@ngitung" data-a="stamp">${ICON.no(140)}</div>
 <div class="bub me" style="right:60px;top:1010px;font-size:70px;max-width:800px;border:6px solid var(--green)" data-i="@bikinin" data-a="up">Bikinin rumus Excel dong</div><div class="abs" style="left:70px;top:1056px" data-i="@rumusnya" data-a="pop">${ICON.ok(140)}</div>`},
{id:'b9',start:'@nggak',html:`<div class="frame full">${img('H4.jpg','.5 .55 1.0 .46 .6 1.14')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@kirim">Tanpa kirim file</span></span><span class="row"><span class="st y" data-i="@ketik" style="font-size:92px">Ketik aja</span></span></div>
 <div data-i="@ketik" data-a="fade">${sumber('Gemini versi gratis cukup')}</div>`,capY:1330},
{id:'b10',start:'@kolom',bg:'cream',html:`<div class="tag">tampilan digambar ulang, data contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:84px">Kolom B: tanggal masuk</span></span></div>
 ${lembar(430,790,judul+deret(1,8),'B')}
 <div class="abs" style="left:462px;top:426px;width:322px;height:798px;border:12px solid var(--green);border-radius:14px;background:rgba(30,158,90,.1)" data-i="@B" data-a="pop"></div>
 <div class="src" style="top:1440px;font-size:32px">Tanggalmu di kolom lain? Ganti hurufnya.</div>`},
{id:'b11',start:'@buatkan',bg:'cream',html:`<div class="tag">tampilan digambar ulang</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="s" style="font-size:100px">Ketik ini:</span></span></div>
 <div class="card" style="left:60px;top:430px;width:960px;height:800px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:44px;font-weight:700;font-size:40px;color:#77756d">Gemini</div>
 <div class="abs" style="left:52px;top:120px;width:860px;font-weight:700;font-size:64px;line-height:1.27">Kolom B isinya tanggal masuk. <span data-type data-t0="@buatkan" data-t1="@ini>">Buatkan rumus Excel buat masa kerja sampai hari ini,</span> <span data-type data-t0="@hitung" data-t1="@genap>">hitung tahun yang sudah genap.</span></div>
 <div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div><div class="abs" style="right:40px;bottom:32px" data-i="@genap" data-a="pop">${ICON.send}</div></div>`},
{id:'b12',start:'@salin',bg:'cream',html:`<div class="tag">jawaban Gemini 26 Des 2026 dan data contoh, digambar ulang</div>
 <div class="abs" style="left:60px;top:266px;width:960px;height:220px;border-radius:44px;background:#17181C;color:#fff" data-i="s" data-a="up"><div class="abs" style="left:44px;top:34px;font-weight:600;font-size:36px;color:#b9b4a7">excel</div><div class="abs" style="left:44px;top:104px">${kode(R,48)}</div><div class="abs" style="right:44px;top:34px" data-i="s+.1" data-a="pop">${KOPI}</div></div>
 <div class="abs" style="right:60px;top:236px;background:var(--yellow);font-weight:800;font-size:40px;padding:10px 24px 12px;border-radius:14px" data-i="@rumusnya" data-o="@tarik" data-a="pop">disalin</div>
 ${lembar(530,700,judul+deret(1,7),'C')}
 <div class="abs" style="left:780px;top:682px;width:240px;height:88px;border:8px solid var(--green)" data-i="@tempel" data-a="pop"></div><div class="abs geng" style="left:1002px;top:754px;width:28px;height:28px;background:var(--green);border:5px solid #fff" data-i="@tempel+.2" data-a="pop"></div>
 <div class="abs" style="left:300px;top:796px;background:#17181C;color:#fff;border-radius:16px;padding:14px 24px 18px" data-i="@tempel" data-o="@tarik" data-a="pop">${kode('=DATEDIF(B2, TODAY(), "Y")',36)}</div>
 <div class="src" style="top:1440px;font-size:32px">Muncul error? Ganti koma jadi titik koma.</div>`,
 update(t,s){const a=at('@tempel',s)+.45,b=at('@tarik',s),c=s.t1-.15,p=E3.io(clamp((t-b)/(c-b)));for(let i=1;i<=7;i++){const v=i===1?t>=a:p*6>=i-1.4;s.el.querySelector('.c'+i).textContent=v?masa(masuk(i)):''}
  s.el.querySelector('.geng').style.top=(754+p*4.95*RH)+'px'}},
{id:'b13',start:'@tiga',bg:'cream',html:`<div class="tag">tampilan digambar ulang, data contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="s" style="font-size:124px">300 baris</span></span></div>
 ${lembar(450,780,deret(8,300,i=>masa(masuk(i))),'C','')}
 <div class="stamp" style="left:330px;top:720px;font-size:170px;color:var(--green);border-color:var(--green)" data-i="@beres" data-a="stamp" data-r="-7">Beres!</div>`,
 update(t,s){const p=E3.io(clamp((t-s.t0+.1)/(at('@beres',s)-s.t0)));s.el.querySelector('.gul').style.transform=`translateY(${-p*(293*RH-716)}px)`}},
{id:'b14',start:'@tapi',html:`<div class="frame full">${img('H5.jpg','.5 .5 1.0 .5 .5 1.16')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@jangan" style="font-size:100px">Jangan langsung setor</span></span></div>`,capY:1330},
{id:'b15',start:'@cari',bg:'cream',html:`<div class="tag">data contoh</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s" style="font-size:100px">Cek baris ini dulu</span></span></div>
 ${lembar(430,600,deret(5,10,i=>masa(masuk(i))).replace(/(class="c8"[^>]*>)\d+/,'$1?'),'','data-i="s" data-a="up" data-d=".2"')}
 <svg class="abs" style="left:0;top:0;z-index:20" width="1080" height="1920"><path data-draw data-t0="@genap" data-dd=".45" d="M120 764C300 746 800 744 980 758C1044 772 1046 836 990 850C760 864 300 864 100 850C38 836 40 776 150 760" fill="none" stroke="#E6332D" stroke-width="14" stroke-linecap="round"/></svg>
 <div class="abs" style="left:60px;top:1066px;width:960px;display:flex;justify-content:space-between;text-align:center"><span style="width:466px;background:#fff;border-radius:24px;padding:18px 0 22px;font-weight:800;font-size:46px" data-i="@lima" data-a="pop"><i style="display:block;font-style:normal;font-weight:600;font-size:32px;color:#77756d">hari ini</i>28 Des 2026</span><span style="width:466px;background:var(--yellow);border-radius:24px;padding:18px 0 22px;font-weight:800;font-size:46px" data-i="@besok" data-a="pop"><i style="display:block;font-style:normal;font-weight:600;font-size:32px">genap 5 tahun</i>29 Des 2026</span></div>`},
{id:'b16',start:'@rumus',bg:'cream',html:`<div class="tag">masuk 29 Des 2021, dihitung 28 Des 2026</div>
 <div class="card" style="left:60px;top:290px;width:960px;height:430px;padding:40px 52px;border:8px solid var(--red)" data-i="s" data-a="up"><div style="font-weight:800;font-size:50px">Asal ngurangin tahun</div>
 <div style="font-family:Anton;font-size:130px;line-height:1.15;margin-top:84px;white-space:nowrap"><span data-i="@ngurangin" data-a="fade">2026 − 2021 =</span> <span style="color:var(--red);font-size:170px;line-height:.8;display:inline-block" data-i="@lima" data-a="stamp">5</span></div><div class="abs" style="right:36px;top:32px" data-i="@lima" data-a="pop">${ICON.no(110)}</div></div>
 <div class="card" style="left:60px;top:800px;width:960px;height:430px;padding:40px 52px;border:8px solid var(--green)" data-i="@padahal" data-a="up"><div style="font-weight:800;font-size:50px">Yang sudah genap</div>
 <div style="font-family:Anton;font-size:130px;line-height:1.15;margin-top:36px;white-space:nowrap;color:var(--green)" data-i="@empat" data-a="stamp"><span style="font-size:210px;line-height:.8">4</span> tahun</div><div class="abs" style="right:36px;top:32px" data-i="@empat" data-a="pop">${ICON.ok(110)}</div></div>`},
{id:'b17',start:'@kalau',bg:'cream',html:`<div class="tag">chat ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@lima" data-o="@dia" style="font-size:112px">Keluarnya 5?</span></span></div>
 <div class="title" style="top:262px"><span class="row"><span class="st k" data-i="@dia" style="font-size:112px">Balas ini:</span></span></div>
 <div class="bub ai" style="left:60px;top:460px;max-width:760px;font-size:50px" data-i="s" data-a="up"><span style="font-family:Plex;font-weight:700;font-size:42px;white-space:nowrap">=YEAR(TODAY())-YEAR(B2)</span><div style="font-weight:800;font-size:56px;margin-top:14px">Hasilnya <span style="color:var(--red)">5</span></div></div>
 <div class="card" style="left:60px;top:790px;width:960px;height:430px;border-radius:44px;border:3px solid var(--line)" data-i="@bilang" data-a="up"><div class="abs" style="left:52px;top:46px;width:860px;font-weight:700;font-size:70px;line-height:1.27"><span data-type data-t0="@dia" data-t1="@genap>">Dia belum genap,</span><br><span data-type data-t0="@perbaiki" data-t1="@rumusnya>">perbaiki rumusnya.</span></div>
 <div class="abs" style="left:44px;bottom:36px">${ICON.plus}</div><div class="abs" style="right:40px;bottom:32px" data-i="@rumusnya" data-a="pop">${ICON.send}</div></div>`},
{id:'b18',start:'@hasilnya',html:`<div class="frame full">${img('H6.jpg','.5 .5 1.0 .5 .45 1.1')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st g" data-i="@empat" style="font-size:96px">Hasilnya 4?</span></span><span class="row"><span class="st y" data-i="@baru" style="font-size:96px">Baru setor</span></span></div>`,capY:1330},
{id:'b19',start:'@simpan',html:`<div class="frame full">${img('H4.jpg','.44 .6 1.14 .5 .5 1.0')}</div><div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st y" data-i="s">Simpan buat</span></span><span class="row"><span class="st y" data-i="@hari">hari Senin</span></span></div>
 <div class="abs" style="left:850px;top:262px" data-i="@simpan" data-a="stamp">${SIMPAN}</div>
 <div class="abs" style="left:0;right:0;top:1480px;text-align:center" data-i="@hari" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:60px;padding:14px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1330},
{id:'b20',start:'@pas',html:`${geser('H1.jpg','.5 .58 1.14 .5 .5 1.0',70,'data-ke="io"')}<div class="tag">gambar AI, ilustrasi</div>
 <div class="title" style="top:262px"><span class="row"><span class="st r" data-i="@sore" data-a="stamp" style="font-size:112px">“Sore ini, ya!”</span></span></div>`}
]};
