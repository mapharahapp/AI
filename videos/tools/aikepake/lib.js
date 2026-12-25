/* Ikon dan pembantu gambar yang dipakai semua episode */
const ICON={
 heart:'<svg width="112" height="104" viewBox="0 0 24 22"><path fill="#E6332D" d="M12 21.4 10.3 19.9C4.3 14.4.5 10.9.5 6.6.5 3.1 3.2.4 6.7.4c2 0 3.9.9 5.3 2.4C13.4 1.3 15.3.4 17.3.4c3.5 0 6.2 2.7 6.2 6.2 0 4.3-3.8 7.8-9.8 13.3z"/></svg>',
 ok:(s=84)=>`<svg width="${s}" height="${s}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#1E9E5A"/><path d="M12 25l8.5 8.5L36 16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
 no:(s=84)=>`<svg width="${s}" height="${s}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#E6332D"/><path d="M15 15l18 18M33 15L15 33" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>`,
 send:'<svg width="92" height="92" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#17181C"/><path d="M24 35V14M15 22.5 24 13.5l9 9" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 plus:'<svg width="84" height="84" viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#eee7d8"/><path d="M24 13v22M13 24h22" fill="none" stroke="#17181C" stroke-width="4.5" stroke-linecap="round"/></svg>'};
const img=(f,kb,x='')=>`<img src="${A+f}" data-kb="${kb}" ${x}>`;
/* gambar yang digeser turun/naik dy piksel, sisi kosongnya diisi salinan buram supaya tidak ada garis */
const geser=(f,kb,dy,x='')=>`<div class="frame" style="left:-140px;top:-240px;right:-140px;bottom:-240px;filter:blur(40px)"><img src="${A+f}"></div><div class="frame full" style="top:${dy}px;bottom:${-dy}px;-webkit-mask-image:linear-gradient(${dy>0?'to bottom':'to top'},transparent 0,#000 160px)">${img(f,kb,x)}</div>`;
const sumber=(t,y=1440)=>`<div class="abs" style="left:0;right:0;top:${y}px;text-align:center;z-index:30"><span style="display:inline-block;background:rgba(23,24,28,.8);color:#fff;font-family:Plex;font-weight:500;font-size:30px;padding:10px 22px;border-radius:8px">${t}</span></div>`;
