/* Episode 20: Bu, Kata AI Ideku Jenius! (es krim sambal terasi, AI gampang mengiyakan, cara nanya yang jujur) */
const TAG='<div class="tag">gambar AI, ilustrasi</div>';
const tag=t=>`<div class="tag">${t}</div>`;
const SERI='<div class="abs" style="right:60px;top:196px;z-index:31;background:var(--yellow);font-family:Anton;font-size:34px;letter-spacing:1px;padding:8px 20px 10px;border-radius:8px" data-o="3">AI YANG KEPAKE</div>';
const svg=(isi,x='')=>`<svg class="abs" style="left:0;top:0;z-index:21" width="1080" height="1920" ${x}>${isi}</svg>`;
const SIMPAN='<svg width="120" height="150" viewBox="0 0 48 60"><path d="M4 3h40v52L24 41 4 55z" fill="#FFD23F" stroke="#17181C" stroke-width="5" stroke-linejoin="round"/></svg>';
const judul=(isi,y=262)=>`<div class="title" style="top:${y}px">${isi}</div>`;
const st=(c,t,fs,x='')=>`<span class="row"><span class="st ${c}" ${x} style="font-size:${fs}px">${t}</span></span>`;
const tengah=(y,t,a,bg='var(--ink)',fs=54,c='#fff',an='pop')=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:22" data-i="${a}" data-a="${an}"><span style="display:inline-block;background:${bg};color:${c};font-weight:800;font-size:${fs}px;line-height:1.1;padding:14px 36px 18px;border-radius:50px;white-space:nowrap">${t}</span></div>`;
const stabilo=c=>`background:linear-gradient(transparent 56%,${c} 56%)`,KN=stabilo('#FFD23F'),HL=stabilo('#a9e2bf'),MR=stabilo('#ffb3ac');
const penuh=(f,kb)=>`<div class="frame full">${img(f,kb)}</div>`;
const kartu=(isi,h=800)=>`<div class="card" style="left:60px;top:440px;width:960px;height:${h}px;border-radius:44px;border:3px solid var(--line)"><div class="abs" style="left:52px;top:36px;font-weight:700;font-size:40px;color:#77756d">Gemini</div><div class="abs" style="left:52px;top:110px;width:856px;font-weight:700;font-size:54px;line-height:1.32">${isi}</div><div class="abs" style="left:44px;bottom:26px">${ICON.plus}</div><div class="abs kirim" style="right:40px;bottom:24px">${ICON.send}</div></div>`;
const kirim=(t,s,a)=>{const n=s.el.querySelector('.kirim');n.style.transform=t>a?`scale(${1+.25*Math.sin(clamp((t-a)/.35)*Math.PI)})`:''};
const Q1='Temanku mau jualan es krim rasa sambal terasi, modalnya Rp5 juta.',Q2='Apa 3 alasan paling kuat ini bisa gagal?',Q3='Dan cara paling murah buat ngetesnya gimana?';
const KECIL='<div class="src" style="top:1440px;font-size:34px">Gemini gratis bisa, ada batas pakai</div>';
const KUTIP='jawaban Gemini 1 Jan 2027, dipendekkan';
/* cup es krim sambal terasi */
const cup=(s,x='')=>`<svg width="${s}" height="${s*1.2}" viewBox="0 0 100 120" ${x}><g stroke="#17181C" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"><path d="M62 40 84 6c4-5 12 0 9 6L72 46z" fill="#E3B77E"/><path d="M18 62a32 32 0 0 1 64 0z" fill="#F7A9C0"/><path d="M26 42c6-14 42-16 50 2 4 10-2 12-4 20-4 6-8 0-10-6-4 2-6 14-12 10-3-4 0-10-6-10-6 2-22 2-18-16z" fill="#B3261E"/><path d="M12 62h76l-9 50a5 5 0 0 1-5 4H26a5 5 0 0 1-5-4z" fill="#fff"/><path d="M10 58h80v9H10z" fill="#fff"/></g><g fill="#FFD23F"><circle cx="40" cy="44" r="2.4"/><circle cx="56" cy="40" r="2.4"/><circle cx="66" cy="50" r="2.4"/></g></svg>`;
/* kepala robot yang mengangguk */
const robot=(s)=>`<svg width="${s}" height="${s}" viewBox="0 0 100 100"><g stroke="#17181C" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="M50 22V10" fill="none"/><circle cx="50" cy="9" r="6" fill="#FFD23F"/><rect x="14" y="22" width="72" height="62" rx="20" fill="#fff"/><path d="M6 46v18M94 46v18" fill="none"/><path d="M34 64c8 9 24 9 32 0" fill="none"/></g><circle cx="35" cy="48" r="7" fill="#17181C"/><circle cx="65" cy="48" r="7" fill="#17181C"/></svg>`;
const POS=[0,1,2,3,4,5,6,7,8,9,10].map(i=>{const r=i<4?0:i<8?1:2,n=r<2?4:3,k=i-(r*4);return [540+(k-(n-1)/2)*232-92,560+r*216]});
const pujian=(x,y,t,fs,c)=>`<div class="abs" style="left:${x}px;top:${y}px;background:${c||'#fff'};border:5px solid var(--ink);border-radius:30px;padding:6px 20px 11px;font-weight:800;font-size:${fs}px;white-space:nowrap">${t}</div>`;
const jawab=(y,kpl,bg,isi,a)=>`<div class="abs" style="left:60px;top:${y}px;width:960px;background:#fff;border-radius:36px;box-shadow:0 10px 34px rgba(23,24,28,.16);overflow:hidden" data-i="${a}" data-a="up"><div style="background:${bg};color:#fff;font-weight:800;font-size:44px;padding:14px 40px 20px">${kpl}</div><div style="font-weight:600;font-size:48px;line-height:1.3;padding:22px 40px 32px;color:var(--ink)">${isi}</div></div>`;
/* jawaban pertama: pujian di atas, "tapi"-nya di bawah */
const J1=`<div style="font-weight:700;font-size:40px;color:#77756d">Gemini</div><div style="font-weight:700;font-size:62px;line-height:1.3;margin-top:22px">Jujur? Dari sisi marketing dan viralitas, <span style="${KN}">ide ini jenius.</span></div>`;
const J2=`<div class="tapi" style="font-weight:700;font-size:62px;line-height:1.3;margin-top:130px">Tapi, dari sisi bisnis jangka panjang dan <i>repeat order</i>, <span style="${MR}">ini berisiko tinggi banget.</span></div>`;
const layar=(y,isi)=>`<div class="abs" style="left:60px;top:440px;width:960px;height:800px;background:#fff;border-radius:44px;border:3px solid var(--line);box-shadow:0 18px 50px rgba(23,24,28,.16);overflow:hidden"><div class="gulir" style="position:absolute;left:52px;width:856px;top:0;transform:translateY(${y}px)">${isi}</div></div>`;
const H1K='.42 .6 1.1';
const AWAL=`${penuh('H1.jpg',H1K+' .46 .5 1.0')}${TAG}${judul(st('c','Kata AI',92)+st('y','Ideku jenius!',150))}`;
window.EP={scenes:[
{id:'f1',start:'0',html:`${AWAL}${SERI}<div class="title" style="left:590px;right:30px;top:1318px"><span class="st r" style="font-size:112px" data-i="@lima" data-a="stamp" data-r="-4">Rp5 juta</span></div>`,capY:1500},
{id:'f2',start:'@idenya',html:`${penuh('H2.jpg','.5 .56 1.16 .5 .5 1.0')}${TAG}
 ${judul(st('c','Es krim',132,'data-i="@es"')+st('r','Sambal terasi',150,'data-i="@sambal" data-a="stamp" data-r="-2"'))}`,capY:1500},
{id:'f3',start:'@bu',html:`${penuh('H3.jpg','.5 .5 1.0 .52 .45 1.16')}${TAG}
 ${judul(st('k','Terus diem',118,'data-i="@terus"')+`<span class="row" style="margin-top:34px">${[0,.35,.7].map(d=>`<span style="display:inline-block;width:52px;height:52px;border-radius:50%;background:#17181C;margin:0 16px" data-i="@diem+${d}"></span>`).join('')}</span>`)}`,capY:1500},
{id:'f4',start:'@nah',html:`${penuh('H4.jpg','.5 .5 1.0 .62 .55 1.3')}${TAG}
 ${judul(st('y','Cara nanyanya',138,'data-i="@cara" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'f5',start:'@aku',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('r','Cara nanya Rani',112,'data-i="s"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<span data-type data-t0="@aku" data-t1="@aku>">Aku </span><span style="${MR}" data-type data-t0="@yakin" data-t1="@banget>">yakin banget</span><span data-type data-t0="@ideku" data-t1="@laku>"> ideku ini bakal laku: es krim rasa sambal terasi. </span><span style="${MR}" data-type data-t0="@bagus" data-t1="@kan>">Bagus, kan?</span>`,720)}</div>`,
 update(t,s){kirim(t,s,at('@kan>',s)+.05)}},
{id:'f6',start:'@kata',bg:'cream',html:`${tag(KUTIP)}
 ${judul(st('y','&ldquo;Ide ini jenius&rdquo;',118,'data-i="@jeniusnya" data-a="stamp" data-r="-1"'))}
 ${layar(36,J1+J2)}
 <div class="abs" style="left:60px;right:60px;top:846px;height:0;border-top:10px dashed var(--red);z-index:12" data-i="@berhenti" data-a="wipe"></div>
 <div class="abs" style="left:0;right:0;top:812px;text-align:center;z-index:13" data-i="@berhenti" data-a="pop"><span style="display:inline-block;background:var(--red);color:#fff;font-weight:800;font-size:46px;padding:10px 32px 15px;border-radius:40px">Rani berhenti baca di sini</span></div>`,
 update(t,s){s.el.querySelector('.tapi').style.filter='blur(11px)'}},
{id:'f7',start:'@padahal',bg:'cream',html:`${tag(KUTIP)}
 ${judul(st('k','Padahal di bawahnya',104,'data-i="s"'))}
 ${layar(36,J1+J2)}
 ${tengah(1115,'baca sampai bawah','@tinggi','var(--ink)',48)}`,
 update(t,s){const q=E3.io(clamp((t-at('@bawahnya',s))/.55));s.el.querySelector('.gulir').style.transform=`translateY(${36-q*330}px)`;s.el.querySelector('.tapi').style.filter=`blur(${11*(1-q)}px)`}},
{id:'f8',start:'@soalnya',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('k','AI gampang ngiyain',112,'data-i="s" data-o="@peneliti"'))}${judul(st('y','11 AI diuji',150,'data-i="@peneliti" data-a="stamp" data-r="-1"'))}
 ${POS.map(([x,y],i)=>`<div class="abs rb" style="left:${x}px;top:${y}px;width:184px;height:184px;transform-origin:50% 90%">${robot(184)}</div>`).join('')}
 <div class="abs" style="left:640px;top:470px;z-index:15" data-i="@ngiyain" data-a="pop">${pujian(0,0,'iya, bener!',50,'#a9e2bf')}</div>
 <div class="abs" style="left:80px;top:470px;z-index:15" data-i="@gampang" data-a="pop">${pujian(0,0,'setuju!',50,'#a9e2bf')}</div>
 <div class="src" style="top:1440px;font-size:34px" data-i="@stanford" data-a="fade">Stanford, jurnal Science, Maret 2026</div>`,capY:1290,
 update(t,s){s.el.querySelectorAll('.rb').forEach((n,i)=>{const p=Math.sin((t-s.t0)*9-i*.55);n.style.transform=`rotate(${p*5}deg) translateY(${Math.max(0,p)*16}px)`})}},
{id:'f9',start:'@hasilnya',bg:'cream',html:`${tag('skema dari angka penelitian')}
 ${judul(st('k','Bilang &ldquo;kamu benar&rdquo;',104,'data-i="s"'))}
 <div class="abs" style="left:90px;right:90px;top:1120px;height:8px;background:var(--ink)"></div>
 <div class="abs b1" style="left:150px;bottom:800px;width:330px;background:#c9c0ac;border-radius:20px 20px 0 0"></div><div class="abs b2" style="left:600px;bottom:800px;width:330px;background:var(--red);border-radius:20px 20px 0 0"></div>
 <div class="abs" style="left:550px;top:452px;width:430px;text-align:center;font-family:Anton;font-size:150px;line-height:1;color:var(--red)" data-i="@lima" data-a="stamp" data-r="-2">+49%</div>
 <div class="abs" style="left:600px;top:800px;width:330px;text-align:center;z-index:5">${robot(190).replace('<svg','<svg style="margin:0 auto"')}</div>
 <div class="abs" style="left:150px;top:860px;width:330px;text-align:center;z-index:5"><svg style="margin:0 auto" width="170" height="190" viewBox="0 0 100 110"><g stroke="#17181C" stroke-width="5"><path d="M10 106c0-34 18-46 40-46s40 12 40 46z" fill="#fff"/><circle cx="50" cy="34" r="26" fill="#E9B98F"/><path d="M24 32c0-34 52-34 52 0-14-4-38-4-52 0z" fill="#17181C"/></g></svg></div>
 <div class="abs" style="left:100px;top:1142px;width:430px;text-align:center;font-weight:800;font-size:50px">Manusia</div><div class="abs" style="left:550px;top:1142px;width:430px;text-align:center;font-weight:800;font-size:50px">AI</div>
 <div class="src" style="top:1440px;font-size:34px">Stanford, jurnal Science, Maret 2026.<br>Yang diuji: orang curhat dan minta saran</div>`,capY:1310,
 update(t,s){const a=E3.out(clamp((t-s.t0-.1)/.7)),b=E3.out(clamp((t-at('@hampir',s))/.9));s.el.querySelector('.b1').style.height=a*330+'px';s.el.querySelector('.b2').style.height=(a*330+b*162)+'px'}},
{id:'f10',start:'@jadi',html:`${penuh('H5.jpg','.5 .5 1.0 .46 .55 1.14')}${TAG}
 ${judul(st('r','Jangan bilang',124,'data-i="@jangan"')+st('c','itu idemu',150,'data-i="@itu" data-a="stamp" data-r="-1"'))}`,capY:1500},
{id:'f11',start:'@ketik',lead:.05,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('k','Ketik di Gemini',104,'data-i="s" data-o="@temanku"'))}${judul(st('g','Pakai &ldquo;temanku&rdquo;',118,'data-i="@temanku" data-a="stamp" data-r="-1"'))}
 <div class="abs" style="inset:0" data-i="s" data-a="up">${kartu(`<span style="${HL}" data-type data-t0="@temanku" data-t1="@temanku>">Temanku</span><span data-type data-t0="@mau" data-t1="@juta>">${Q1.slice(7)}</span>`)}</div>${KECIL}`},
{id:'f12',start:'@apa',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','Minta alasan gagal',112,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`<span style="${HL}">Temanku</span>${Q1.slice(7)} <span style="${KN}" data-type data-t0="@apa" data-t1="@gagal>">${Q2}</span>`)}${KECIL}`},
{id:'f13',start:'@dan',lead:.02,bg:'cream',html:`${tag('tampilan digambar ulang')}
 ${judul(st('y','Minta cara ngetes',116,'data-i="s" data-a="stamp" data-r="-1"'))}
 ${kartu(`<span style="${HL}">Temanku</span>${Q1.slice(7)} ${Q2} <span style="${KN}" data-type data-t0="@dan" data-t1="@gimana>-0.25">${Q3}</span>`)}${KECIL}`,
 update(t,s){kirim(t,s,at('@gimana>',s)-.2)}},
{id:'f14',start:'@jawabannya',bg:'cream',html:`${tag(KUTIP)}
 ${judul(st('g','Jawabannya beda',124,'data-i="@langsung" data-a="stamp" data-r="-1"'))}
 ${jawab(450,'3 alasan paling kuat ini bisa gagal','var(--red)','1. Penasaran doang, nggak beli lagi<br>2. Rasanya bentrok<br>3. Rp5 juta nggak cukup','s')}
 ${jawab(850,'Cara paling murah buat ngetes','var(--green)',`<span style="font-size:58px;font-weight:800"><span style="${HL}">&ldquo;tahan dulu modal Rp5 jutanya&rdquo;</span></span><br>bikin porsi kecil, tanya mau beli lagi atau nggak`,'@tahan-0.1')}`,capY:1330},
{id:'f15',start:'@bikin',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('k','Bikin sedikit dulu',112,'data-i="s"'))}
 <div class="abs uang" style="left:240px;top:600px;width:600px;height:330px;background:#E6332D;border:8px solid var(--ink);border-radius:30px;font-family:Anton;font-size:150px;line-height:300px;text-align:center;color:#fff;z-index:6">Rp5 juta</div>
 ${[0,1,2,3,4,5,6,7,8,9].map(i=>`<div class="abs" style="left:${78+(i%5)*188}px;top:${510+(i/5|0)*270}px" data-i="@sedikit+${(0.1+i*.05).toFixed(2)}" data-a="pop">${cup(172)}</div>`).join('')}
 ${tengah(1085,'ada yang beli nggak?','@ada','var(--green)',62)}`,
 update(t,s){const q=E3.in(clamp((t-at('@sedikit',s)+.15)/.3)),n=s.el.querySelector('.uang');n.style.transform=`scale(${1-q}) rotate(${q*20}deg)`;n.style.opacity=q<1?1:0}},
{id:'f16',start:'@rani',html:`${geser('H6.jpg','.45 .5 1.0 .45 .7 1.14',-150)}${TAG}
 ${judul(st('y','10 cup',190,'data-i="@sepuluh" data-a="stamp" data-r="-2"')+st('k','ditaruh di warung',88,'data-i="@ditaruh"'))}`,capY:1520},
{id:'f17',start:'@yang',html:`${geser('H7.jpg','.5 .5 1.0 .42 .6 1.14',-230)}${TAG}
 ${judul(st('y','Laku: 2',190,'data-i="@dua" data-a="stamp" data-r="-2"')+st('r','1 dibeli ibunya',104,'data-i="@dibeli"'))}`,capY:1500},
{id:'f18',start:'@menurutku',bg:'cream',html:`${tag('ilustrasi')}
 ${judul(st('g','1 orang yang mau bayar',92,'data-i="@satu" data-a="stamp"')+st('k','&gt; 1.000 pujian AI',104,'data-i="@seribu" data-a="stamp"'))}
 ${svg('<path d="M540 640V1170M380 1180h320" stroke="#17181C" stroke-width="20" stroke-linecap="round" fill="none"/><g class="lengan"><path d="M200 660H880" stroke="#17181C" stroke-width="20" stroke-linecap="round"/></g><circle cx="540" cy="660" r="26" fill="#FFD23F" stroke="#17181C" stroke-width="10"/>','data-z="1" ')}
 <div class="abs p1" style="left:60px;top:660px;width:280px;height:400px;z-index:22"><svg style="position:absolute;left:0;top:0" width="280" height="400"><path d="M140 0 20 260M140 0 260 260" stroke="#17181C" stroke-width="6"/><path d="M0 260h280c-10 60-60 80-140 80S10 320 0 260z" fill="#fff" stroke="#17181C" stroke-width="8"/></svg><svg style="position:absolute;left:62px;top:96px" width="156" height="156" viewBox="0 0 100 100"><circle cx="50" cy="50" r="45" fill="#FFD23F" stroke="#17181C" stroke-width="7"/><text x="50" y="66" text-anchor="middle" font-family="Anton" font-size="44" fill="#17181C">Rp</text></svg></div>
 <div class="abs p2" style="left:740px;top:660px;width:280px;height:400px;z-index:22"><svg style="position:absolute;left:0;top:0" width="280" height="400"><path d="M140 0 20 260M140 0 260 260" stroke="#17181C" stroke-width="6"/></svg>${pujian(6,112,'jenius!',34,'#FFD23F')}${pujian(130,76,'keren!',32)}${pujian(150,132,'mantap!',32,'#a9e2bf')}${pujian(10,172,'bagus!',34)}${pujian(112,194,'setuju!',36,'#FFD23F')}<svg style="position:absolute;left:0;top:0" width="280" height="400"><path d="M0 260h280c-10 60-60 80-140 80S10 320 0 260z" fill="#fff" stroke="#17181C" stroke-width="8"/></svg></div>`,
 update(t,s){const q=E3.io(clamp((t-at('@bayar',s))/.7)),k=10-20*q+1.2*Math.sin((t-s.t0)*3),r=k*Math.PI/180;s.el.querySelector('.lengan').setAttribute('transform',`rotate(${k} 540 660)`);
  const pos=(n,sgn)=>{n.style.transform=`translate(${sgn*340*(Math.cos(r)-1)}px,${sgn*340*Math.sin(r)}px)`};pos(s.el.querySelector('.p1'),-1);pos(s.el.querySelector('.p2'),1)}},
{id:'f19',start:'@simpan',html:`${penuh('H4.jpg','.5 .5 1.0 .55 .5 1.06')}${TAG}
 <div class="abs" style="right:60px;top:180px;z-index:32" data-i="s+.05" data-a="down">${SIMPAN}</div>
 <div class="abs" style="left:60px;top:346px;width:960px;background:#fff;border-radius:40px;padding:26px 42px 36px;z-index:18;box-shadow:0 14px 40px rgba(0,0,0,.4)" data-i="s" data-a="up"><div style="font-weight:700;font-size:34px;color:#77756d">ketik di Gemini:</div><div style="font-weight:800;font-size:46px;line-height:1.27;margin-top:4px"><span style="${HL}">Temanku</span> mau jualan <span style="color:#77756d">[idemu]</span>, modalnya <span style="color:#77756d">[berapa]</span>. ${Q2} ${Q3}</div></div>
 <div class="abs" style="left:0;right:0;top:1660px;text-align:center;z-index:30" data-i="@cara" data-a="pop"><span style="display:inline-block;background:var(--ink);color:#fff;font-weight:800;font-size:56px;padding:12px 34px 18px;border-radius:60px">@aikepake</span></div>`,capY:1500},
{id:'f20',start:'@besok',html:`${geser('H8.jpg','.5 .45 1.0 .48 .3 1.3',300,'data-ke="in"')}${TAG}
 ${judul(st('y','Besok bisa jadi',112,'data-i="s"')+st('r','giliran anakmu',118,'data-i="@anakmu" data-a="stamp"'))}
 <div class="abs" style="inset:0;z-index:40" data-i="e-.3" data-a="fade" data-d=".04">${AWAL.replace(' .46 .5 1.0',' '+H1K)}${SERI.replace('data-o="3"','')}</div>`,capY:1500}
]};
