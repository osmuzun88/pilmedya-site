/* Pil Medya ortak davranışlar: başlık, menü, imleç, mıknatıs butonlar, video oynatma, büyük oynatıcı */
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,FINE=matchMedia('(pointer:fine)').matches;
const $=id=>document.getElementById(id),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const vtag=(i,extra='')=>`<video src="v/${i}.mp4" poster="v/${i}.jpg" muted loop playsinline preload="none" ${extra}></video>`;
/* görünen videoyu oynat, görünmeyeni durdur */
const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting)v.play().catch(()=>{});else v.pause()}),{rootMargin:'120px'});
const watch=root=>(root||document).querySelectorAll('video:not([data-w])').forEach(v=>{v.dataset.w=1;vio.observe(v)});
/* başlık + menü */
(()=>{const h=$('hdr');const f=()=>h&&h.classList.toggle('s',scrollY>40);addEventListener('scroll',f,{passive:true});f();
 const m=$('menu'),o=$('mopen'),x=$('mclose');if(!m)return;
 const set=on=>{m.classList.toggle('on',on);document.documentElement.classList.toggle('mopen',on);m.setAttribute('aria-hidden',!on);o.setAttribute('aria-expanded',on);document.body.style.overflow=on?'hidden':'';if(!on)o.focus()};
 o.onclick=()=>set(!m.classList.contains('on'));x.onclick=()=>set(false);m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 const sm=m.querySelector('small');if(sm)sm.outerHTML='<div class="mfoot"><a class="mwa" href="https://wa.me/905550260311">WhatsApp</a><a class="mtel" href="tel:+905550260311">0555 026 03 11</a><a class="mig" href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener">Instagram ↗</a></div>';addEventListener('keydown',e=>{if(e.key=='Escape'&&m.classList.contains('on'))set(false)})})();
/* imleç */
const cu=$('cur');let mx=innerWidth/2,my=innerHeight/2,cx=mx,cy=my,nx=0,ny=0;
addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;nx=mx/innerWidth-.5;ny=my/innerHeight-.5;if(cu)cu.classList.toggle('big',!!e.target.closest('[data-v],.mon,.clip'))},{passive:true});
(function cl(){cx=lerp(cx,mx,.22);cy=lerp(cy,my,.22);if(cu)cu.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(cl)})();
/* mıknatıs */
const magnets=()=>{if(!FINE||RM)return;document.querySelectorAll('.mag').forEach(m=>{m.onpointermove=e=>{const r=m.getBoundingClientRect();m.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.3}px,${(e.clientY-r.top-r.height/2)*.4}px)`};m.onpointerleave=()=>m.style.transform=''})};
/* kart eğme */
function tilt(root){if(!FINE||RM)return;root.querySelectorAll('.card').forEach(c=>{
 c.onpointermove=e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`rotateY(${x*14}deg) rotateX(${-y*14}deg) scale(1.03)`};
 c.onpointerleave=()=>{c.style.transform=''}})}
const card=c=>`<div class="card" data-v data-k="${c[0]}" tabindex="0" role="button" aria-label="${c[1]} videosunu büyüt">${vtag(c[0])}<div class="cap"><b>${c[1]}</b><small>${c[2]}</small></div></div>`;
/* büyük oynatıcı */
let LBL=[],LBI=0;
function lbOpen(list,i){LBL=list;LBI=i;const lb=$('lb');if(!lb)return;lb.classList.add('on');lbShow();document.body.style.overflow='hidden';$('lbx').focus()}
function lbShow(){const c=LBL[LBI],v=$('lbv');v.src=`v/${c[0]}.mp4`;v.poster=`v/${c[0]}.jpg`;v.play().catch(()=>{});$('lbt').innerHTML=`<small>${String(LBI+1).padStart(2,'0')} / ${LBL.length} · ${c[2]}</small><b>${c[1]}</b>`}
function lbClose(){const lb=$('lb');lb.classList.remove('on');$('lbv').pause();document.body.style.overflow=''}
function cardsClick(root,listFn){root.addEventListener('click',e=>{const c=e.target.closest('.card');if(!c)return;const L=listFn();lbOpen(L,Math.max(0,L.findIndex(x=>x[0]==c.dataset.k)))});root.addEventListener('keydown',e=>{if(e.key=='Enter'&&e.target.classList.contains('card'))e.target.click()})}
(()=>{const lb=$('lb');if(!lb)return;$('lbx').onclick=lbClose;$('lbp').onclick=()=>{LBI=(LBI-1+LBL.length)%LBL.length;lbShow()};$('lbn').onclick=()=>{LBI=(LBI+1)%LBL.length;lbShow()};
 lb.addEventListener('click',e=>{if(e.target===lb)lbClose()});addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key=='Escape')lbClose();if(e.key=='ArrowRight')$('lbn').click();if(e.key=='ArrowLeft')$('lbp').click()})})();
/* site kartı */
const siteCard=s=>`<a class="site${MOCK.has(s[1])?' mock':''}" href="https://${s[1]}/" target="_blank" rel="noopener"><div class="bw"><i></i><span>${s[1]}</span></div><div class="shot"><img src="${SHOTS[s[1]]}" alt="${s[1]} web sitesi" loading="lazy"></div><div class="meta"><b>${s[1]}</b><small>${s[0]}</small><em aria-hidden="true">→</em></div></a>`;
const sio=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('auto',e.isIntersecting)),{threshold:.6});
const autoScroll=root=>{if(!FINE)root.querySelectorAll('.site:not(.mock)').forEach(x=>sio.observe(x))};
/* Instagram bandı */
(()=>{const s=$('igs');if(!s)return;const L=[...ALL].sort(()=>Math.random()-.5).slice(0,18);s.innerHTML=[...L,...L].map(c=>`<img src="v/${c[0]}.jpg" alt="" loading="lazy">`).join('');let x=0,ly=scrollY,v=0;(function t(){const y=scrollY;v=lerp(v,y-ly,.1);ly=y;if(!RM){const w=s.scrollWidth/2;x=(x+.5+Math.abs(v)*.5)%w;s.style.transform=`translateX(${-x}px)`}requestAnimationFrame(t)})()})();
addEventListener('DOMContentLoaded',()=>{watch();magnets()});
/* ses aç/kapat: tek seferde tek video sesli */
addEventListener('click',e=>{const b=e.target.closest('.snd');if(!b)return;const v=b.parentElement.querySelector('video'),on=v.muted;
 document.querySelectorAll('.snd').forEach(x=>{const xv=x.parentElement.querySelector('video');xv.muted=true;x.setAttribute('aria-pressed','false');x.textContent='Sesi aç'});
 if(on){v.muted=false;if(v.currentTime>1&&b.dataset.s!=1)v.currentTime=0;b.dataset.s=1;v.play().catch(()=>{});b.setAttribute('aria-pressed','true');b.textContent='Sesi kapat'}});
/* vitrin: öne çıkan siteler, otomatik gezinti + fareyle kaydırma */
function vitrin(root){if(!root)return;
 root.innerHTML=`<ol class="vl">${FEAT.map((f,i)=>`<li><button class="vi" type="button" data-i="${i}"><span class="vn">${String(i+1).padStart(2,'0')}</span><span><b>${f[2]}</b><small>${f[3]}</small></span><i class="vp"></i></button></li>`).join('')}</ol><div class="vw"><div class="vb"><i></i><span class="vu"></span><a class="vo" target="_blank" rel="noopener">Canlı siteyi aç ↗</a></div><div class="vs"><img alt=""><div class="vbar"><i></i></div><span class="vh">Fareyle gez</span></div></div>`;
 const btns=[...root.querySelectorAll('.vi')],vs=root.querySelector('.vs'),img=vs.querySelector('img'),bar=vs.querySelector('.vbar i'),vw=root.querySelector('.vw'),vu=root.querySelector('.vu'),vo=root.querySelector('.vo');
 let cur=-1,N=1,pos=0,tgt=0,hov=false,vis=false,t0=0,tok=0;const DUR=2600;
 function set(p){img.style.transform=`translateY(${-p/N*100}%)`;bar.style.height=100/N+'%';bar.style.top=p/N*100+'%'}
 function prog(){btns.forEach((b,i)=>b.style.setProperty('--p',i===cur?(Math.round(tgt)+1)/N:0))}
 function show(i){if(i===cur)return;cur=i;const f=FEAT[i],my=++tok;btns.forEach((b,j)=>{b.classList.toggle('on',j===i);b.setAttribute('aria-pressed',j===i)});
  vu.textContent=f[1];vo.href=`https://${f[1]}/`;img.alt=`${f[2]} web sitesi, ${f[1]}`;vs.classList.add('sw');
  const im=new Image();im.onload=()=>{if(my!==tok)return;setTimeout(()=>{if(my!==tok)return;N=f[4];pos=tgt=0;img.style.transition='opacity .3s';img.src=im.src;set(0);prog();requestAnimationFrame(()=>vs.classList.remove('sw'));t0=performance.now();new Image().src=`wd/${FEAT[(i+1)%FEAT.length][0]}/s.webp`},180)};im.src=`wd/${f[0]}/s.webp`}
 btns.forEach(b=>b.addEventListener('click',()=>{show(+b.dataset.i);t0=performance.now()}));
 if(FINE){vs.addEventListener('pointerenter',()=>hov=true);vs.addEventListener('pointerleave',()=>{hov=false;tgt=Math.round(tgt);t0=performance.now();vw.style.transform=''});
  vs.addEventListener('pointermove',e=>{const r=vs.getBoundingClientRect(),fy=clamp((e.clientY-r.top)/r.height,0,1),fx=(e.clientX-r.left)/r.width-.5;tgt=fy*(N-1);if(!RM)vw.style.transform=`perspective(1400px) rotateY(${fx*4}deg) rotateX(${(.5-fy)*3}deg)`})}
 vs.addEventListener('click',()=>{if(!FINE){tgt=(Math.round(tgt)+1)%N;t0=performance.now()}});
 new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)t0=performance.now()},{threshold:.35}).observe(root);
 (function loop(now){if(vis&&!hov&&!RM&&now-t0>DUR){t0=now;if(Math.round(tgt)+1>=N)show((cur+1)%FEAT.length);else tgt=Math.round(tgt)+1;prog()}
  pos=lerp(pos,tgt,hov?.14:.06);if(Math.abs(pos-tgt)<.001)pos=tgt;set(pos);if(hov)prog();requestAnimationFrame(loop)})(performance.now());
 show(0)}
addEventListener('DOMContentLoaded',()=>vitrin($('vit')));
;(()=>{const b=document.querySelector('.bar');if(!b)return;const f=()=>b.classList.toggle('on',scrollY>innerHeight*.9);addEventListener('scroll',f,{passive:true});f()})();
/* sinema modu: videoya/ikona dokununca öne gelir, arka karanlık, sesli oynar */
;(()=>{let th;const R=document.documentElement;
function close(){if(!th)return;const v=th.querySelector('video');v.pause();v.removeAttribute('src');v.load();th.classList.remove('on');R.classList.remove('thon')}
function open(src,poster){if(!th){th=document.createElement('div');th.className='th';th.setAttribute('role','dialog');th.setAttribute('aria-label','Video');th.innerHTML='<button class="thx" type="button" aria-label="Kapat"></button><video playsinline></video>';document.body.append(th);
 th.addEventListener('click',e=>{if(e.target.closest('.thx')||e.target===th){close();return}if(e.target.tagName=='VIDEO'){const v=e.target;v.paused?v.play():v.pause()}});
 addEventListener('keydown',e=>{if(e.key=='Escape')close()})}
 const v=th.querySelector('video');v.src=src;v.poster=poster||'';v.muted=false;th.classList.add('on');R.classList.add('thon');v.play().catch(()=>{})}
addEventListener('click',e=>{const d=e.target.closest('[data-th]');if(d){e.preventDefault();e.stopImmediatePropagation();open(d.dataset.th,d.dataset.poster);return}const b=e.target.closest('.snd');const box=b?b.parentElement:e.target.closest('.fr');if(!box)return;const v=box.querySelector('video');if(!v)return;e.preventDefault();e.stopImmediatePropagation();open(v.currentSrc||v.getAttribute('src'),v.poster)},true)})();
