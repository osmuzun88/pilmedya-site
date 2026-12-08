def build(G):
    page=G['page'];wa=G['wa'];TEL=G['TEL'];TELH=G['TELH'];ADR=G['ADR'];MAP=G['MAP']

    # ---------------- ANA SAYFA ----------------
    css_i='''
.pin{position:relative}
.stick{position:sticky;top:0;height:100svh;overflow:hidden}
#hero{height:260svh}
#hero .stick{perspective:1100px;background:radial-gradient(120% 80% at 70% 20%,#2a1466 0,var(--bg) 60%)}
.wall{position:absolute;left:50%;top:50%;width:150vw;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:14px;transform-origin:50% 50%;will-change:transform}
.col{display:flex;flex-direction:column;gap:14px}
.col:nth-child(even){margin-top:-18%}
.wall video{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:12px;display:block;background:#1a1530}
.veil{position:absolute;inset:0;background:linear-gradient(90deg,#0c0a14f0 0,#0c0a14b0 38%,#0c0a1420 70%);pointer-events:none}
.ht{position:absolute;left:max(5vw,16px);right:max(5vw,16px);bottom:max(9svh,44px);max-width:800px;will-change:transform,opacity}
.ht h1{font-size:clamp(76px,11vw,196px);line-height:1}
.ht h1 span{display:block;color:var(--pis)}
.ht p{font-size:19px;max-width:46ch;margin:26px 0 30px;color:#ddd8f0}
.hint{position:absolute;right:max(5vw,16px);bottom:max(9svh,44px);font-size:14px;color:#fff;background:#0c0a14cc;padding:8px 16px 8px 10px;border-radius:999px;display:flex;align-items:center;gap:10px}
.hint i{width:22px;height:36px;border:1.5px solid var(--mute);border-radius:12px;position:relative}
.hint i::after{content:"";position:absolute;left:50%;top:7px;width:3px;height:7px;margin-left:-1.5px;border-radius:2px;background:var(--pis);animation:wheel 1.6s infinite}
@keyframes wheel{to{transform:translateY(12px);opacity:0}}
.man{padding-block:clamp(80px,14vw,200px)}
.man p{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(44px,6.4vw,112px);line-height:1.1;margin:0;max-width:16ch}
.man span{color:#3a3352;transition:color .25s}
.man span.on{color:var(--ink)}
.man span.on.k{color:var(--pis)}
#edit{height:340svh;background:var(--pur)}
#edit .stick{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto minmax(0,1fr) auto;gap:22px 48px;padding-top:calc(var(--hh) + 20px + env(safe-area-inset-top,0px));padding-bottom:28px;background:var(--pur)}
#edit .hd{grid-column:1;grid-row:1}
#edit h2{font-size:clamp(52px,6.4vw,112px);color:#fff}
#edit .sub{color:#e9e2ff;max-width:44ch;margin:14px 0 0;font-size:18px}
#edit .sub b{color:var(--pis)}
#edit .big{grid-column:1;grid-row:2;align-self:center;margin:0;color:#ffffff7a;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(56px,7.2vw,140px);line-height:1.08;overflow-wrap:anywhere}
#edit .big b{display:block;color:var(--pis);font-size:clamp(20px,2vw,32px);line-height:1.3;font-weight:800;letter-spacing:.02em;margin-bottom:.5em}
.mon{grid-column:2;grid-row:1/3;height:100%;max-height:60svh;aspect-ratio:9/16;position:relative;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 30px 80px #1b0a4d99,0 0 0 2px #0c0a14;align-self:center}
.mon video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0}
.mon video.on{opacity:1}
.mon .tc span:first-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.mon .tc{position:absolute;left:12px;right:12px;bottom:12px;display:flex;justify-content:space-between;gap:8px;font:600 13px/1.3 Inter,sans-serif;font-variant-numeric:tabular-nums;text-shadow:0 1px 4px #000c}
.tl{grid-column:1/3;background:#0c0a14;border-radius:14px;padding:12px;position:relative}
.trk{display:grid;grid-template-columns:120px minmax(0,1fr);height:44px;align-items:center}
.trk+.trk{border-top:1px solid #241e36}
.trk .lab{font-size:13px;font-weight:600;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:8px}
.lane{position:relative;height:32px}
.clip{position:absolute;top:0;bottom:0;border-radius:6px;background:#2b2445 center/cover;border:0;padding:0;cursor:pointer;overflow:hidden}
.clip::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#6326edcc,#6326ed33)}
.clip.act::after{background:linear-gradient(90deg,#bfff00cc,#bfff0022)}
.clip.act{box-shadow:0 0 0 2px var(--pis)}
.ph{position:absolute;top:4px;bottom:4px;width:2px;background:var(--pis);z-index:3;pointer-events:none}
.ph::before{content:"";position:absolute;top:-4px;left:-6px;border:7px solid transparent;border-top:10px solid var(--pis)}
.tlcap{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:var(--mute);padding:10px 2px 0 122px}
.tlcap b{color:#fff}
.card:nth-child(4n+2),.card:nth-child(4n+4){margin-top:48px}
.more{margin-top:44px;display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.more span{color:var(--mute)}
#ring{height:300svh;background:radial-gradient(90% 60% at 50% 55%,#24125c 0,var(--bg) 70%)}
#ring .stick{display:flex;flex-direction:column;justify-content:space-between;padding-top:calc(var(--hh) + 10px);padding-bottom:30px}
.rhead h2{font-size:clamp(46px,5.6vw,96px)}.rhead h2 span{color:var(--pis)}.rhead .eye{margin-bottom:10px}
.stage3{flex:1;position:relative;perspective:1700px;min-height:0}
.ring{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d;will-change:transform}
.ring a{position:absolute;left:calc(var(--w)/-2);top:calc(var(--w)*-0.889);width:var(--w);aspect-ratio:9/16;border-radius:14px;overflow:hidden;backface-visibility:hidden;box-shadow:0 30px 60px #0009;transition:filter .3s}
.ring a img{width:100%;height:100%;object-fit:cover;display:block}
.rcap{position:relative;z-index:2;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px}
.rcap b{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(30px,3vw,48px);line-height:1.1;color:#fff}
#svc{height:420svh}
#svc .stick{display:flex;flex-direction:column;justify-content:center;gap:34px;padding-top:var(--hh)}
#svc h2{font-size:clamp(52px,7vw,120px)}
.rail{display:flex;gap:22px;width:max-content;will-change:transform}
.sv{width:min(78vw,440px);min-height:min(54svh,460px);border-radius:16px;padding:30px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;background:#18132a;border:1px solid var(--line);text-decoration:none;transition:transform .3s}
.sv:hover{transform:translateY(-8px)}
.sv:nth-child(3n+1){background:var(--pur);border-color:var(--pur)}
.sv:nth-child(3n+2){background:var(--pis);color:#120d1f;border-color:var(--pis)}
.sv .n{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:110px;line-height:.9;opacity:.25}
.sv h3{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(38px,3.6vw,56px);line-height:1.05;margin:0 0 14px}
.sv p{margin:0 0 18px;font-size:17px;max-width:32ch}
.sv u{font-weight:600;text-underline-offset:4px}
/* web tasarım */
.web{background:var(--bg2);overflow:hidden}
.wtop{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px 60px;align-items:end}
.wtop h2{font-size:clamp(60px,8.5vw,150px)}
.wtop h2 span{color:var(--pis)}
.wtop p{font-size:19px;color:#ddd8f0;margin:0;max-width:44ch}
.wstage{position:relative;height:clamp(340px,44vw,620px);margin-top:60px;perspective:1200px}
.mk{position:absolute;margin:0;border-radius:16px;overflow:hidden;box-shadow:0 40px 90px #000a;will-change:transform;background:#fff}
.mk img{display:block;width:100%;height:100%;object-fit:cover}
.mk.a{left:0;top:8%;width:40%;aspect-ratio:4/3}
.mk.b{left:31%;top:0;width:40%;aspect-ratio:4/3;z-index:2}
.mk.c{right:0;top:14%;width:36%;aspect-ratio:4/3}
.mk figcaption{position:absolute;left:12px;bottom:12px;background:#0c0a14d9;color:#fff;font-size:13px;font-weight:600;padding:6px 12px;border-radius:999px}
.wlist{margin-top:70px}
.wrow{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:20px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line);text-decoration:none;transition:padding .25s,color .25s}
.wrow b{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(30px,3.6vw,56px);line-height:1.1;overflow-wrap:anywhere}
.wrow span{color:var(--mute);font-size:15px;white-space:nowrap}
.wrow i{font-style:normal;color:var(--pis);font-size:24px;transition:transform .25s}
.wrow:hover{padding-left:18px;color:var(--pis)}
.wrow:hover i{transform:translateX(6px) rotate(-45deg)}
.wprev{position:fixed;left:0;top:0;z-index:30;width:340px;aspect-ratio:4/3;border-radius:14px;overflow:hidden;pointer-events:none;opacity:0;transform:scale(.8);transition:opacity .2s,scale .2s;background:var(--pur);box-shadow:0 30px 70px #000b}
.wprev.on{opacity:1}
.wprev img{width:100%;height:100%;object-fit:cover;display:block}
.wprev .fr{position:absolute;inset:0;display:flex;flex-direction:column}
.wprev .fr i{display:flex;gap:6px;padding:12px;background:#0c0a14}
.wprev .fr i::before{content:"";width:10px;height:10px;border-radius:50%;background:var(--pis);box-shadow:16px 0 0 #fff6,32px 0 0 #fff3}
.wprev .fr b{flex:1;display:grid;place-items:center;padding:20px;text-align:center;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:34px;line-height:1.1;color:#fff;overflow-wrap:anywhere}
.wprev .fr small{padding:0 20px 18px;color:var(--pis);font-weight:600;text-align:center}
.rsub{margin:14px 0 0;max-width:46ch;color:var(--mute)}
.film{padding-block:clamp(70px,10vw,150px)}
.fhead .d{font-size:clamp(46px,6vw,100px);line-height:1.04;margin:0}
.fhead{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px;align-items:end;margin-bottom:40px}.fhead p{color:var(--mute);margin:0;max-width:44ch}
.fr{position:relative;aspect-ratio:16/9;border-radius:22px;overflow:hidden;background:#000;box-shadow:0 40px 100px #1b0a4d99;will-change:clip-path}
.fr video{width:100%;height:100%;object-fit:cover;display:block;will-change:transform}
@media(max-width:760px){.fhead{grid-template-columns:minmax(0,1fr);gap:16px}.fr{border-radius:14px}}
.brands{overflow:hidden;padding-block:40px;border-block:1px solid var(--line)}
.track{display:flex;align-items:center;gap:64px;width:max-content;will-change:transform}
.track img{height:56px;width:auto;max-width:170px;object-fit:contain;filter:brightness(0) invert(1);opacity:.75}
.track img:nth-child(5n+2){filter:brightness(0) saturate(100%) invert(87%) sepia(68%) saturate(1000%) hue-rotate(28deg);opacity:1}
@media(max-width:1000px){.card:nth-child(n){margin-top:0}.card:nth-child(3n+2){margin-top:40px}.wall{grid-template-columns:repeat(6,minmax(0,1fr))}.col:nth-child(n+7){display:none}.wtop{grid-template-columns:minmax(0,1fr)}}
@media(max-width:760px){
 #edit .stick{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr) auto;gap:14px}#edit h2{font-size:48px}#edit .sub{font-size:15px;margin-top:8px}#edit .big{display:none}.mon{grid-column:1;grid-row:2;justify-self:center;max-height:none}.tl{grid-column:1}
 .trk{grid-template-columns:84px minmax(0,1fr)}.tlcap{padding-left:0;flex-direction:column}
 .wstage{height:auto;display:grid;gap:14px}.mk{position:relative;inset:auto!important;width:100%!important}.mk.a,.mk.c{display:none}
 #ring .stick{padding-bottom:96px}
 .wrow{grid-template-columns:minmax(0,1fr) auto}.wrow span{display:none}.wprev{display:none}}
@media(max-width:600px){
 .wall{width:190vw;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}.col{gap:8px}.col:nth-child(n+6){display:none}
 .veil{background:linear-gradient(0deg,#0c0a14f5 0,#0c0a14a0 45%,#0c0a1430 80%)}
 .ht h1{font-size:74px}.ht p{font-size:16px;margin:18px 0 24px}.hint{display:none}
 .card:nth-child(n){margin-top:0}.card:nth-child(2n){margin-top:30px}
 .sv .n{font-size:80px}}
@media(prefers-reduced-motion:reduce){.wall,.ht,.rail,.track,.card,.mk{transform:none!important}}
'''
    body_i=f'''<div class="pin" id="hero"><div class="stick">
  <div class="wall" id="wall" aria-hidden="true"></div>
  <div class="veil"></div>
  <div class="ht" id="ht">
    <h1 class="d">Anlatma,<span>izlet.</span></h1>
    <p>Bolu merkezli ajansımızla markalar için reklam filmi, Reels, sosyal medya, drone, ürün fotoğrafı, kurumsal kimlik ve web tasarım yapıyoruz. Arkadaki duvarın her karesi bizim çekimimiz.</p>
    <div class="acts"><a class="btn p" href="isler.html">İşleri izle</a><a class="btn" href="{wa('Merhaba, çekim için bilgi almak istiyorum.')}">Çekim konuşalım</a></div>
  </div>
  <div class="hint"><i></i>Kaydır, duvar yaklaşsın</div>
</div></div>

<div class="man g"><p id="man">Restoranın, otelin, kliniğin, butiğin. Herkes sosyal medyada kendini anlatıyor. Biz izletiyoruz.</p></div>

<div class="pin" id="edit"><div class="stick g">
  <div class="hd"><h2 class="d">Kurgu masası</h2><p class="sub">Tekerleği çevir, oynatma kafası ilerlesin. <b>Her klip gerçek bir müşteri çekimi.</b></p></div>
  <p class="big" id="big" aria-hidden="true"></p>
  <div class="mon" id="mon"><div class="tc"><span id="tcN"></span><span id="tcT">00:00:00:00</span></div></div>
  <div class="tl" id="tl"><div id="tracks"></div><div class="ph" id="ph"></div><div class="tlcap"><span>Monitörde: <b id="now"></b></span><span>Scroll ile ileri geri sar ya da klibe tıkla</span></div></div>
</div></div>

<section class="g" id="isler">
  <div class="head"><h2 class="d">Sektörünü seç</h2><p>150'den fazla memnun firma. Hangi işte olduğunu seç, benzer markalar için ne çektiğimizi izle. Videoya tıkla, büyüsün.</p></div>
  <div class="chips" id="chips" role="group" aria-label="Sektöre göre filtrele"></div>
  <div class="grid" id="grid"></div>
  <div class="more"><a class="btn p" href="isler.html">Tüm işleri izle</a><a class="btn" href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener">Yüzlercesi Instagram'da</a></div>
</section>

<div class="pin" id="ring"><div class="stick">
  <div class="rhead g"><p class="eye">@pilmedya</p><h2 class="d">Yüzlercesi<br><span>Instagram'da.</span></h2><p class="rsub">Sitede seçtiklerimiz var. Her hafta yeni çekim, tamamı Instagram hesabımızda.</p></div>
  <div class="stage3"><div class="ring" id="ringE"></div></div>
  <div class="rcap g"><b id="rname"></b><a class="btn p" href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener">Videoları Instagram'da izle</a></div>
</div></div>

<div class="pin" id="svc"><div class="stick">
  <h2 class="d g">Ne yapıyoruz</h2>
  <div class="g"><div class="rail" id="rail"></div></div>
</div></div>

<section class="web g" id="web">
  <div class="wtop"><div><p class="eye">Web tasarım</p><h2 class="d">Siteye giren<br><span>seni arasın.</span></h2></div>
  <p>Hızlı açılan, telefonda düzgün duran, ziyaretçiyi tek dokunuşla aramaya ve WhatsApp'a götüren siteler kuruyoruz. Restoran menüsünden e-ticarete, klinik randevusundan kurumsal tanıtıma 20'den fazla sitemiz yayında.</p></div>
  <div class="vit" id="vit" aria-label="Öne çıkan web siteleri"></div>
  <div class="more"><a class="btn p" href="web-tasarim.html">Web tasarımı incele</a><a class="btn" href="{wa('Merhaba, web sitesi için bilgi almak istiyorum.')}">Site için yaz</a></div>

</section>

<section class="film g" id="film">
  <div class="fhead"><div><p class="eye">Pil Medya reklam filmi</p><h2 class="d">Bizi 48 saniyede<br><span>tanı.</span></h2></div><p>Müşterimize ne yapıyorsak kendimize de onu yaptık. Senaryo, çekim, kurgu, renk ve ses aynı ekipten. 48 saniye, sesini aç.</p></div>
  <div class="fr" id="fr"><video src="v/reklam2.mp4" poster="v/reklam2.jpg" muted loop playsinline preload="none"></video><button class="snd" type="button" aria-pressed="false">Sesi aç</button></div>
</section>

<div class="brands" aria-label="Çalıştığımız markalar"><div class="track" id="track"></div></div>
'''
    js_i='''
const C=['k09','k35','k14','n29','k21','k24','k11','k17','k18','k05','k29','k12','k16'].map(k=>ALL.find(x=>x[0]==k));
/* hero duvarı: 7 sütun x 4, hepsi video */
const W=['n07','k21','n39','k35','n27','n30','k24','n12','n28','n16','k14','n40','k13','n61','k11','n46','k18','n37','k36','n59','k09','n43','k05','n22','k32','n33','k31','n54'];let cols='';
const VS=innerWidth<760?'s/':'';for(let c=0;c<7;c++){let s='';for(let k=0;k<4;k++)s+=`<video src="v/${VS}${W[c*4+k]}.mp4" poster="v/${VS}${W[c*4+k]}.jpg" muted loop playsinline autoplay preload="auto"></video>`;cols+=`<div class="col">${s}</div>`}
$('wall').innerHTML=cols;$('wall').querySelectorAll('video').forEach(v=>{v.dataset.w=1;v.play().catch(()=>{})});
/* kurgu masası */
const D=1/C.length;
const TS=SECT.filter(s=>C.some(c=>c[2]==s));$('tracks').innerHTML=TS.map(s=>`<div class="trk"><div class="lab">${s}</div><div class="lane">${C.map((c,ci)=>c[2]!=s?'':`<button class="clip" id="clip-${ci}" data-i="${ci}" style="left:${ci*D*100}%;width:calc(${D*100}% - 3px);background-image:url(v/${c[0]}.jpg)" aria-label="${c[1]}"></button>`).join('')}</div></div>`).join('');
$('mon').insertAdjacentHTML('afterbegin',C.map((c,ci)=>`<video src="v/${c[0]}.mp4" poster="v/${c[0]}.jpg" muted loop playsinline preload="none" id="mv-${ci}"></video>`).join(''));
let cur=-1;
function show(i){if(i===cur)return;const o=$('mv-'+cur);if(o){o.classList.remove('on');o.pause()}const a=$('clip-'+cur);a&&a.classList.remove('act');cur=i;const v=$('mv-'+i);v.classList.add('on');v.play().catch(()=>{});$('clip-'+i).classList.add('act');$('now').textContent=C[i][1]+' · '+C[i][2];$('tcN').textContent=C[i][1];$('big').innerHTML=`<b>${String(i+1).padStart(2,'0')} / ${C.length} · ${C[i][2]}</b>${C[i][1]}`}
$('tracks').addEventListener('click',e=>{const b=e.target.closest('.clip');if(!b)return;const ed=$('edit'),top=ed.offsetTop,len=ed.offsetHeight-innerHeight;scrollTo({top:top+(+b.dataset.i+.5)*D*len,behavior:'smooth'})});
/* manifesto */
const KEY=['izletiyoruz.'];$('man').innerHTML=$('man').textContent.split(' ').map(w=>`<span class="${KEY.includes(w)?'k':''}">${w} </span>`).join('');
const words=[...$('man').children];
/* işler */
const chips=$('chips'),grid=$('grid'),tabs=['Tümü',...SECT];let curL=[];
chips.innerHTML=tabs.map((s,i)=>`<button class="chip" aria-pressed="${i==0}" data-s="${s}">${s}<span>${s=='Tümü'?ALL.length:ALL.filter(c=>c[2]==s).length}</span></button>`).join('');
function drawGrid(s){curL=s=='Tümü'?ALL.slice(0,16):ALL.filter(c=>c[2]==s);grid.innerHTML=curL.map(card).join('');watch(grid);tilt(grid)}
chips.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;chips.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===b));drawGrid(b.dataset.s)});
cardsClick(grid,()=>curL);drawGrid('Tümü');
/* marka kapak halkası */
const RN=COVERS.length,re=$('ringE');let RW=innerWidth<600?140:innerWidth<1000?180:205;
re.style.setProperty('--w',RW+'px');const RR=Math.round((RW+26)*RN/(2*Math.PI));
re.innerHTML=COVERS.map((c,i)=>`<a href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener" style="transform:rotateY(${i*360/RN}deg) translateZ(${RR}px)"><img src="${c[0]}" alt="${c[1]} kapak görseli" loading="lazy"></a>`).join('');
const ra=[...re.children];let rot=0,drag=0,dragging=false,dx0=0;
let moved=0;re.parentElement.addEventListener('pointerdown',e=>{dragging=true;moved=0;dx0=e.clientX});addEventListener('pointerup',()=>dragging=false);
addEventListener('pointermove',e=>{if(dragging){drag+=(e.clientX-dx0)*.25;moved+=Math.abs(e.clientX-dx0);dx0=e.clientX}});re.addEventListener('click',e=>{if(moved>6)e.preventDefault()},true);re.addEventListener('dragstart',e=>e.preventDefault());
/* hizmetler */
const S=[['reklam-filmi','Reklam ve tanıtım filmi','Senaryodan renk düzenlemesine, markanı 30 saniyede anlatan filmler.'],['reels','Reels ve kısa video','İlk saniyede durduran dikey seriler. Aylık çekim günleriyle.'],['sosyal-medya','Sosyal medya yönetimi','Plan, çekim, paylaşım ve reklam aynı ekipte. Hedef beğeni değil, müşteri.'],['drone','Drone çekimi','Otel, kamp, inşaat ve şehir tanıtımı için havadan görüntü.'],['urun-fotograf','Ürün fotoğraf çekimi','E-ticaret, katalog ve menü için satan ürün fotoğrafı.'],['kurumsal-kimlik','Kurumsal kimlik','Logodan tabelaya, markanın her yerde aynı görünmesi.'],['web-tasarim','Web tasarım','Videolarını taşıyan, hızlı açılan, telefon getiren siteler.']];
$('rail').innerHTML=S.map((s,i)=>`<a class="sv" href="${s[0]=='web-tasarim'?'web-tasarim.html':'hizmetler.html#'+s[0]}"><div class="n">0${i+1}</div><div><h3>${s[1]}</h3><p>${s[2]}</p><u>Detaylar</u></div></a>`).join('');




/* logolar */
$('track').innerHTML=[...LOGO,...LOGO].map(l=>`<img src="logo/${l}" alt="" loading="lazy">`).join('');
watch();
/* scroll motoru */
const prog=el=>{const r=el.getBoundingClientRect(),len=el.offsetHeight-innerHeight;return clamp(-r.top/len,0,1)};
let lastY=scrollY,vel=0,tx=0;const mks=[...document.querySelectorAll('.mk')],dv=[...document.querySelectorAll('.lap,.ph1,.ph2')];
function tick(){
 const y=scrollY;vel=lerp(vel,y-lastY,.12);lastY=y;
 if(!RM){
  const p=prog($('hero')),e=p*p*(3-2*p);
  $('wall').style.transform=`translate(-50%,-50%) rotateX(${lerp(32,0,e)+ny*-6}deg) rotateZ(${lerp(-10,0,e)}deg) rotateY(${nx*8}deg) scale(${lerp(1,1.9,e)}) translate(${nx*-30}px,${lerp(0,-12,e)}%)`;
  $('ht').style.transform=`translateY(${-p*160}px) scale(${1-p*.15})`;$('ht').style.opacity=1-clamp((p-.35)*2.2,0,1);
  const rp=prog($('ring'));rot=lerp(rot,-rp*360*1.15+drag+nx*12,.12);re.style.transform=`translateZ(${-RR}px) rotateX(${-6+ny*6}deg) rotateY(${rot}deg)`;
  let best=0,bd=1e9;ra.forEach((a,i)=>{let ang=((i*360/RN+rot)%360+540)%360-180;const d=Math.abs(ang);if(d<bd){bd=d;best=i}a.style.filter=`brightness(${clamp(1.15-d/150,.35,1)})`});$('rname').textContent=COVERS[best][1];
  const sp=prog($('svc')),rail=$('rail');rail.style.transform=`translateX(${-sp*Math.max(0,rail.scrollWidth-innerWidth*.9)}px)`;
  const tw=$('track').scrollWidth/2;tx=(tx+(vel>=0?1:-1)*(1+Math.abs(vel)*.5))%tw;$('track').style.transform=`translateX(${-(tx<0?tx+tw:tx)}px)`;
  {const fr=$('fr').getBoundingClientRect(),fp=clamp((innerHeight-fr.top)/(innerHeight*.85),0,1),f=1-fp*(2-fp);$('fr').style.clipPath=`inset(${f*10}% ${f*14}% round 22px)`;$('fr').firstElementChild.style.transform=`scale(${1+f*.25})`}

 }
 const mr=$('man').getBoundingClientRect(),mp=clamp((innerHeight*.85-mr.top)/(mr.height+innerHeight*.35),0,1);const lit=Math.floor(mp*words.length*1.05);words.forEach((w,i)=>w.classList.toggle('on',i<lit));
 const ep=prog($('edit')),tl=$('tl'),lane=tl.querySelector('.lane');
 if(lane){const lr=lane.getBoundingClientRect(),tr=tl.getBoundingClientRect();$('ph').style.left=(lr.left-tr.left+ep*lr.width)+'px'}
 show(Math.min(C.length-1,Math.floor(ep*C.length)));const t=ep*C.length*3;$('tcT').textContent=`00:00:${String(Math.floor(t)).padStart(2,'0')}:${String(Math.floor(t%1*25)).padStart(2,'0')}`;
 requestAnimationFrame(tick)}
requestAnimationFrame(tick);
'''
    page('index.html','index.html','Pil Medya · Bolu dijital reklam ajansı','Bolu merkezli dijital reklam ajansı. Reklam filmi, Reels, sosyal medya yönetimi, drone, ürün fotoğrafı, kurumsal kimlik ve web tasarım. 150+ memnun firma.','Merhaba, web sitenizden yazıyorum.',body_i,css_i,js_i,full=False)

    # ---------------- İŞLER ----------------
    css_w='''
.strip{display:flex;gap:12px;width:max-content;margin-top:50px;will-change:transform}
.strip a{display:block;transition:transform .3s}.strip a:hover{transform:translateY(-10px) rotate(-2deg)}
.strip img{height:clamp(180px,20vw,300px);aspect-ratio:9/16;object-fit:cover;border-radius:10px;display:block}
.cnt{font-family:"Big Shoulders Display",sans-serif;font-weight:900;color:var(--pis)}
.grid .card:nth-child(4n+2),.grid .card:nth-child(4n+4){margin-top:48px}
.logos{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid var(--line);border-left:1px solid var(--line)}
.logos div{aspect-ratio:3/2;display:grid;place-items:center;border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:22px;transition:background .25s}
.logos img{max-height:62px;width:auto;max-width:100%;object-fit:contain;filter:brightness(0) invert(1);opacity:.75;transition:filter .25s,opacity .25s}
.logos div:hover{background:var(--pur)}.logos div:hover img{opacity:1}
@media(max-width:1000px){.grid .card:nth-child(n){margin-top:0}.grid .card:nth-child(3n+2){margin-top:40px}.logos{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:600px){.grid .card:nth-child(n){margin-top:0}.grid .card:nth-child(2n){margin-top:30px}.logos{grid-template-columns:repeat(3,minmax(0,1fr))}.logos div{padding:12px}}
.ytg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px 20px}
.yt{all:unset;cursor:pointer;display:block;min-width:0}
.yt .yf{position:relative;display:block;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#1a1530}
.yt img,.yt iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0;display:block;transition:transform .5s}
.yt:hover img{transform:scale(1.05)}
.yt i{position:absolute;left:50%;top:50%;width:62px;height:62px;margin:-31px;border-radius:50%;background:var(--pis);box-shadow:0 10px 30px #0008;transition:transform .3s}
.yt i::after{content:"";position:absolute;left:25px;top:20px;border-left:17px solid #12081f;border-block:11px solid transparent}
.yt:hover i{transform:scale(1.12)}
.yt:focus-visible .yf{outline:3px solid var(--pis);outline-offset:3px}
.yt small{display:block;margin-top:14px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--pis)}
.yt b{display:block;margin-top:4px;font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(26px,2.2vw,34px);line-height:1.15}
@media(max-width:1000px){.ytg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.ytg{grid-template-columns:minmax(0,1fr)}}
'''
    body_w='''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / İşler</p>
  <h1 class="d">Tüm <span>işler.</span></h1>
  <p class="lead">Seçtiğimiz <span class="cnt" id="cnt"></span> iş, yedi başlık. Hepsi bu kadar değil; yüzlercesi <a href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener" style="color:var(--pis)">Instagram'da</a>. Sektörünü seç, videoya tıkla, büyüsün. Klavyede ← → ile gezebilirsin.</p>
  <div class="strip" id="strip"></div>
</div>
<section class="g" style="padding-top:20px">
  <div class="chips" id="chips" role="group" aria-label="Sektöre göre filtrele"></div>
  <div class="grid" id="grid"></div>
</section>
<section class="g" id="filmler" style="padding-top:0">
  <div class="head"><h2 class="d">Tanıtım filmleri</h2><p>Yatay, uzun soluklu marka filmleri. Kapağa tıkla, film burada oynasın. Tamamı <a href="https://www.youtube.com/@pilmedya" target="_blank" rel="noopener" style="color:var(--pis)">YouTube kanalımızda</a>.</p></div>
  <div class="ytg" id="ytg"></div>
</section>
<section class="g" style="padding-top:0">
  <div class="head"><h2 class="d">Çalıştığımız markalar</h2><p>Restorandan kliniğe, otelden mağazaya. Logoların hepsi bizimle çalışmış ya da çalışan markalar.</p></div>
  <div class="logos" id="logos"></div>
</section>
'''
    js_w='''
const YTL=[['aUDPtNSJrc8','Abant Pelit','Restoran'],['VKL1gvzkchg','Mobeva Kurulum','Üretim'],['5qQaJaP203o','Dent374 Tanıtım','Klinik'],['JoI2Tx4mLE0','Mobeva SS. 24','Ürün'],['lNzL1zaIlUw','Akademinik','Eğitim'],['ZRb8vVc91E8','Esanadolu','Kurumsal'],['wvpamyo9YdU','RoadSnail Camper','Turizm'],['ho6IkBahlJ8','Modelsan','Üretim']];
$('ytg').innerHTML=YTL.map((y,i)=>`<button class="yt" type="button" data-id="${y[0]}" aria-label="${y[1]} filmini oynat"><span class="yf"><img src="yt/y${i+1}.webp" alt="${y[1]} tanıtım filmi kapağı" loading="lazy" width="800" height="533"><i aria-hidden="true"></i></span><small>${y[2]}</small><b>${y[1]}</b></button>`).join('');
$('ytg').addEventListener('click',e=>{const b=e.target.closest('.yt');if(!b||b.classList.contains('on'))return;b.classList.add('on');b.querySelector('.yf').innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0" title="${b.querySelector('b').textContent}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`});
$('cnt').textContent=ALL.length;
$('strip').innerHTML=[...COVERS,...COVERS].map(c=>`<a href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener" tabindex="-1"><img src="${c[0]}" alt="${c[1]}" loading="lazy"></a>`).join('');
const chips=$('chips'),grid=$('grid'),tabs=['Tümü',...SECT];let curL=[];
chips.innerHTML=tabs.map((s,i)=>`<button class="chip" aria-pressed="${i==0}" data-s="${s}">${s}<span>${s=='Tümü'?ALL.length:ALL.filter(c=>c[2]==s).length}</span></button>`).join('');
function drawGrid(s){curL=s=='Tümü'?ALL:ALL.filter(c=>c[2]==s);grid.innerHTML=curL.map(card).join('');watch(grid);tilt(grid)}
chips.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;chips.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===b));drawGrid(b.dataset.s)});
cardsClick(grid,()=>curL);drawGrid('Tümü');
$('logos').innerHTML=LOGO.map(l=>`<div><img src="logo/${l}" alt="" loading="lazy"></div>`).join('');
let ly=scrollY,v=0,x=0;(function t(){const y=scrollY;v=lerp(v,y-ly,.1);ly=y;if(!RM){const s=$('strip'),w=s.scrollWidth/2;x=(x+.6+Math.abs(v)*.6)%w;s.style.transform=`translateX(${-x}px)`}requestAnimationFrame(t)})();
'''
    page('isler.html','isler.html','İşler · Pil Medya','Restoran, otel, klinik, moda, emlak ve mağaza markaları için çektiğimiz Reels, tanıtım filmleri ve drone çekimleri. Sektörünü seç, izle.','Merhaba, işlerinizi gördüm, çekim için bilgi almak istiyorum.',body_w,css_w,js_w)

    # ---------------- HİZMETLER ----------------
    SV=[('reklam-filmi','Reklam ve tanıtım filmi','Markanı 30 ile 60 saniye arasında anlatan yatay ve dikey filmler. Fikri, senaryoyu, çekim gününü ve kurguyu biz planlıyoruz; sen sadece mekânı hazırlıyorsun.',['Fikir ve senaryo','Çekim planı ve mekân keşfi','Çekim ekibi ve ışık','Kurgu, renk ve ses','Yatay ve dikey teslim'],'Otel, restoran, klinik, inşaat, üretici',['k21','k18']),
        ('reels','Reels ve kısa video','İlk saniyede durduran dikey videolar. Aylık çekim gününde bir ayın içeriğini tek seferde çekiyor, haftaya yayıyoruz.',['Aylık içerik planı','Çekim günü','Trend ve ses seçimi','Altyazı ve kapak','Paylaşıma hazır teslim'],'Restoran, kafe, butik, güzellik, mağaza',['k09','n29']),
        ('sosyal-medya','Sosyal medya yönetimi','Plan, çekim, paylaşım ve reklam aynı ekipte. Ölçtüğümüz şey beğeni değil; gelen mesaj, arama ve rezervasyon.',['Aylık plan ve takvim','Çekim ve tasarım','Paylaşım ve yorum takibi','Meta reklam yönetimi','Aylık rapor ve toplantı'],'Bölgesinde müşteri arayan her işletme',['k24','k17']),
        ('drone','Drone çekimi','Otel, kamp alanı, inşaat ve şehir tanıtımı için havadan görüntü. Tanıtım filminin içinde ya da tek başına.',['Uçuş planı','Havadan video ve fotoğraf','Yatay ve dikey kurgu','Tanıtım filmine entegre'],'Otel, kamp, inşaat, belediye ve etkinlik',['n30','n16']),
        ('urun-fotograf','Ürün fotoğraf çekimi','Stüdyoda ya da mekânında; e-ticaret, katalog, menü ve sosyal medya için ürün fotoğrafı. Beyaz fonlu satış görselinden kurgulu konsept çekime.',['Beyaz fon e-ticaret çekimi','Konsept ve dekorlu çekim','Menü ve yemek fotoğrafı','Rötuş ve renk düzenleme','Web ve katalog için teslim'],'E-ticaret, üretici, restoran, mağaza',['n50','n25']),
        ('kurumsal-kimlik','Kurumsal kimlik tasarımı','Logodan kartvizite, tabeladan sosyal medya şablonuna kadar markanın her yerde aynı görünmesini sağlayan kimlik sistemi.',['Logo tasarımı','Renk ve yazı karakteri','Kartvizit, antetli, dosya','Tabela ve araç giydirme','Sosyal medya şablonları'],'Yeni açılan ya da yenilenen işletmeler',['n23','webtanitim2'])]
    rows=''
    for i,(sid,t,p,inc,who,vk) in enumerate(SV):
        vids=''.join(f'<div class="sv-v" data-v>{"<video src=\"v/%s.mp4\" poster=\"v/%s.jpg\" muted loop playsinline preload=\"none\"></video>"%(k,k)}</div>' for k in vk)
        rows+=f'''<article class="srv" id="{sid}" data-i="{i}"><div class="srv-t"><p class="num">0{i+1}</p><h2 class="d">{t}</h2><p class="lead2">{p}</p>
<div class="cols"><div><h3>Neler dahil</h3><ul>{''.join(f'<li>{x}</li>' for x in inc)}</ul></div><div><h3>Kimler için</h3><p>{who}</p></div></div>
<a class="btn p" href="{wa('Merhaba, '+t.lower()+' için bilgi almak istiyorum.')}">{t} için yaz</a>{'<a class="btn" style="margin-left:10px" href="isler.html#filmler">Tanıtım filmlerini izle</a>' if sid=='reklam-filmi' else ''}</div><div class="srv-m">{vids}</div></article>'''
        if sid=='urun-fotograf':
            rows+='''<figure class="bts"><video src="v/mobeva.mp4" poster="v/mobeva.jpg" muted loop playsinline preload="none"></video><figcaption><b>Kamera arkası</b> Mobeva için stüdyoda bir günlük ürün çekimi, hızlandırılmış.</figcaption></figure>'''
    rows+=f'''<article class="srv web" id="web-tasarim" data-i="{len(SV)}"><div class="srv-t"><p class="num">0{len(SV)+1}</p><h2 class="d">Web tasarım</h2><p class="lead2">Videolarını taşıyan, hızlı açılan, telefonda düzgün duran ve ziyaretçiyi aramaya ya da WhatsApp'a götüren siteler. Kurumsal tanıtımdan e-ticarete.</p>
<div class="cols"><div><h3>Neler dahil</h3><ul><li>Tasarım ve metin</li><li>Telefona göre kurgu</li><li>Arama ve WhatsApp butonları</li><li>Temel Google ayarları</li><li>Yayın ve bakım</li></ul></div><div><h3>Kimler için</h3><p>Restoran, klinik, avukat, inşaat, mağaza</p></div></div>
<a class="btn p" href="web-tasarim.html">Web tasarımı incele</a></div><div class="srv-m"><div class="sv-v" data-v><video src="v/n58.mp4" poster="v/n58.jpg" muted loop playsinline preload="none"></video></div><div class="sv-v sh"><img src="wd/yahya/p.webp" alt="Uzm. Dt. Yahya Güven web sitesi" loading="lazy"></div></div></article>'''
    css_s='''
.slayout{display:grid;grid-template-columns:240px minmax(0,1fr);gap:60px;align-items:start}
.sidx{position:sticky;top:calc(var(--hh) + 40px);display:flex;flex-direction:column;gap:4px;padding-top:8px}
.sidx a{text-decoration:none;color:var(--mute);font-weight:500;padding:10px 0 10px 18px;border-left:2px solid var(--line);transition:color .2s,border-color .2s,padding .2s;line-height:1.35}
.sidx a.on{color:var(--ink);border-left-color:var(--pis);padding-left:24px}
.srv{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:50px;align-items:center;padding-block:70px;border-top:1px solid var(--line)}
.srv:first-child{border-top:0;padding-top:0}
.num{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:24px;color:var(--pis);margin:0 0 10px}
.srv h2{font-size:clamp(48px,5.4vw,92px)}
.lead2{font-size:18px;color:#ddd8f0;margin:22px 0 28px;max-width:46ch}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-bottom:30px}
.cols h3{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin:0 0 10px}
.cols ul{margin:0;padding:0;list-style:none}
.cols li{padding:6px 0 6px 22px;position:relative;line-height:1.45}
.cols li::before{content:"";position:absolute;left:0;top:14px;width:10px;height:2px;background:var(--pis)}
.cols p{margin:0;line-height:1.5}
.srv-m{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.sv-v{border-radius:14px;overflow:hidden;background:#1a1530;will-change:transform}
.sv-v:nth-child(2){margin-top:70px}
.sv-v video{width:100%;aspect-ratio:9/16;object-fit:cover;display:block}
.sv-v.sh img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.bts{margin:-20px 0 70px;position:relative;border-radius:18px;overflow:hidden;background:#000;aspect-ratio:16/9}
.bts video{width:100%;height:100%;object-fit:cover;display:block}
.bts figcaption{position:absolute;left:16px;bottom:16px;right:16px;max-width:520px;background:#0c0a14d9;backdrop-filter:blur(8px);border-radius:12px;padding:12px 16px;font-size:15px;line-height:1.45;color:#ddd8f0}
.bts figcaption b{display:block;color:var(--pis);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:2px}
@media(max-width:760px){.bts{margin:-10px 0 50px;border-radius:12px}.bts figcaption{position:static;max-width:none;border-radius:0;background:var(--bg2)}.bts{aspect-ratio:auto}.bts video{aspect-ratio:16/9;height:auto}}
.how{background:var(--pur)}
.how h2{font-size:clamp(52px,7vw,120px);color:#fff}
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:44px}
.step{background:#0c0a14;border-radius:16px;padding:28px;min-height:250px;display:flex;flex-direction:column;justify-content:space-between;gap:18px;transition:transform .3s}
.step:hover{transform:translateY(-8px) rotate(-1deg)}
.step b{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:64px;line-height:1;color:var(--pis)}
.step h3{font-family:"Big Shoulders Display",sans-serif;font-size:32px;line-height:1.1;margin:0 0 10px}
.step p{margin:0;color:#cfc8e8}
@media(max-width:1000px){.slayout{grid-template-columns:minmax(0,1fr)}.sidx{display:none}.steps{grid-template-columns:1fr 1fr}}
@media(max-width:760px){.srv{grid-template-columns:minmax(0,1fr);gap:30px;padding-block:50px}.cols{grid-template-columns:minmax(0,1fr)}.sv-v:nth-child(2){margin-top:40px}}
@media(max-width:560px){.steps{grid-template-columns:minmax(0,1fr)}.step{min-height:0}}
'''
    idx=''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in SV)+'<a href="#web-tasarim">Web tasarım</a>'
    body_s=f'''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / Hizmetler</p>
  <h1 class="d">Çekiyoruz,<br><span>yayınlıyoruz.</span></h1>
  <p class="lead">Fikirden çekime, kurgudan reklama ve web sitesine kadar aynı ekip. Hepsini tek masada yapıyoruz; o yüzden mesaj dağılmıyor.</p>
</div>
<section class="g" style="padding-top:30px"><div class="slayout"><nav class="sidx" id="sidx" aria-label="Hizmetler">{idx}</nav><div>{rows}</div></div></section>
<section class="how g"><h2 class="d">Nasıl çalışıyoruz</h2>
<div class="steps"><div class="step"><b>01</b><div><h3>Tanışma</h3><p>İşletmeni, müşterini ve hedefini dinliyoruz. Ne satmak istediğini netleştiriyoruz.</p></div></div>
<div class="step"><b>02</b><div><h3>Plan</h3><p>Fikir, senaryo ve çekim takvimini çıkarıyoruz. Onayın olmadan çekime geçmiyoruz.</p></div></div>
<div class="step"><b>03</b><div><h3>Çekim ve kurgu</h3><p>Ekip, ışık ve ses bizden. Kurgu, renk ve altyazıyla teslim ediyoruz.</p></div></div>
<div class="step"><b>04</b><div><h3>Yayın ve ölçüm</h3><p>Paylaşıyor, gerekirse reklamla büyütüyor, gelen mesaj ve aramaya bakıyoruz.</p></div></div></div></section>
'''
    js_s='''
const links=[...$('sidx').querySelectorAll('a')],arts=[...document.querySelectorAll('.srv')];
const so=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')=='#'+e.target.id))}}),{rootMargin:'-45% 0px -50% 0px'});arts.forEach(a=>so.observe(a));
const vv=[...document.querySelectorAll('.sv-v')];
(function t(){if(!RM&&innerWidth>760)vv.forEach((v,i)=>{const r=v.getBoundingClientRect(),p=(r.top+r.height/2)/innerHeight-.5;v.style.transform=`translateY(${p*(i%2?-60:40)}px) rotate(${nx*(i%2?2:-2)}deg)`});requestAnimationFrame(t)})();
'''
    page('hizmetler.html','hizmetler.html','Hizmetler · Pil Medya','Reklam ve tanıtım filmi, Reels, sosyal medya yönetimi, drone, ürün fotoğraf çekimi, kurumsal kimlik ve web tasarım. Hepsi aynı ekipte, Bolu merkezli.','Merhaba, hizmetleriniz hakkında bilgi almak istiyorum.',body_s,css_s,js_s)

    # ---------------- WEB TASARIM ----------------
    css_d='''
.dstage{position:relative;height:clamp(360px,46vw,660px);margin-top:60px;perspective:1300px}
.mk{position:absolute;border-radius:16px;overflow:hidden;box-shadow:0 40px 90px #000a;will-change:transform;margin:0;background:#fff}
.mk img{display:block;width:100%;height:100%;object-fit:cover}
.mk.a{left:0;top:10%;width:40%;aspect-ratio:4/3}
.mk.b{left:30%;top:0;width:41%;aspect-ratio:4/3;z-index:2}
.mk.c{right:0;top:16%;width:36%;aspect-ratio:4/3}
.mk figcaption{position:absolute;left:12px;bottom:12px;background:#0c0a14d9;color:#fff;font-size:13px;font-weight:600;padding:6px 12px;border-radius:999px}
.feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ft{border:1px solid var(--line);border-radius:16px;padding:28px;background:var(--bg2);position:relative;overflow:hidden}
.ft::before{content:"";position:absolute;inset:auto -40% -60% auto;width:240px;height:240px;border-radius:50%;background:radial-gradient(var(--pur) 0,transparent 70%);opacity:0;transition:opacity .3s}
.ft:hover::before{opacity:.7}
.ft h3{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:34px;line-height:1.1;margin:0 0 12px;position:relative}
.ft p{margin:0;color:#cfc8e8;position:relative}
.ft b{display:block;color:var(--pis);font:700 13px Inter,sans-serif;letter-spacing:.12em;margin-bottom:22px;position:relative}
.types{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px;margin-bottom:26px}
.ty{border:1px solid #3a3352;border-radius:14px;padding:16px;text-align:left;background:transparent;color:var(--ink);font:inherit;cursor:pointer;transition:background .2s,border-color .2s}
.ty strong{display:block;font-family:"Big Shoulders Display",sans-serif;font-size:44px;line-height:1;color:var(--pis)}
.ty span{font-size:14px;line-height:1.35;display:block;margin-top:6px}
.ty[aria-pressed=true]{background:var(--pur);border-color:var(--pur)}
.ty[aria-pressed=true] strong{color:#fff}

.wrow{display:grid;grid-template-columns:50px minmax(0,1fr) auto auto;gap:20px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line);text-decoration:none;transition:padding .25s,color .25s}
.wrow em{font-style:normal;color:var(--mute);font-variant-numeric:tabular-nums}
.wrow b{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(30px,3.6vw,56px);line-height:1.1;overflow-wrap:anywhere}
.wrow span{color:var(--mute);font-size:15px;white-space:nowrap}
.wrow i{font-style:normal;color:var(--pis);font-size:24px;transition:transform .25s}
.wrow:hover{padding-left:18px;color:var(--pis)}
.wrow:hover i{transform:translateX(6px) rotate(-45deg)}
.wprev{position:fixed;left:0;top:0;z-index:30;width:340px;aspect-ratio:4/3;border-radius:14px;overflow:hidden;pointer-events:none;opacity:0;transition:opacity .2s;background:var(--pur);box-shadow:0 30px 70px #000b}
.wprev.on{opacity:1}
.wprev img{width:100%;height:100%;object-fit:cover;display:block}
.wprev .fr{position:absolute;inset:0;display:flex;flex-direction:column}
.wprev .fr i{display:flex;padding:12px;background:#0c0a14}
.wprev .fr i::before{content:"";width:10px;height:10px;border-radius:50%;background:var(--pis);box-shadow:16px 0 0 #fff6,32px 0 0 #fff3}
.wprev .fr b{flex:1;display:grid;place-items:center;padding:20px;text-align:center;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:34px;line-height:1.1;color:#fff;overflow-wrap:anywhere}
.wprev .fr small{padding:0 20px 18px;color:var(--pis);font-weight:600;text-align:center}
.woo{background:#100c1c;border-block:1px solid var(--line);overflow:hidden}
.woo .in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:50px 70px;align-items:center}
.woo h2{font-size:clamp(52px,6.4vw,110px)}
.woo h2 span{color:var(--pis)}
.woo p:not(.eye){font-size:18px;color:#ddd8f0;margin:24px 0 20px;max-width:48ch}
.wl{list-style:none;margin:0 0 30px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 20px}
.wl li{padding-left:22px;position:relative;line-height:1.45}
.wl li::before{content:"";position:absolute;left:0;top:11px;width:10px;height:2px;background:var(--pis)}
.devs{position:relative;aspect-ratio:5/4;perspective:1200px}
.lap{position:absolute;left:0;top:6%;width:80%;will-change:transform}
.lap .scr{aspect-ratio:16/10;border:10px solid #1d1a25;border-bottom-width:12px;border-radius:14px 14px 0 0;overflow:hidden;background:#fff}
.lap i{display:block;height:14px;margin:0 -7%;background:linear-gradient(#cfcdd6,#8d8a96);border-radius:0 0 14px 14px}
.ph1,.ph2{position:absolute;width:26%;will-change:transform}
.ph1{right:12%;bottom:0;z-index:2}.ph2{right:0;top:8%;z-index:1}
.ph1 .scr,.ph2 .scr{aspect-ratio:9/19;border:7px solid #1d1a25;border-radius:26px;overflow:hidden;background:#fff;box-shadow:0 30px 60px #000a}
.devs .scr img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;animation:pan 14s ease-in-out infinite alternate}
.ph1 .scr img{animation-duration:11s}.ph2 .scr img{animation-duration:16s;animation-delay:-4s}
@keyframes pan{0%,8%{object-position:top}92%,100%{object-position:bottom}}
.wbadge{position:absolute;left:4%;bottom:6%;z-index:3;width:clamp(80px,9vw,124px);aspect-ratio:1;border-radius:50%;background:var(--pur);color:#fff;display:grid;place-items:center;font:900 clamp(28px,3vw,42px)/1 "Big Shoulders Display",sans-serif;box-shadow:0 20px 50px #6326ed80;animation:bob 4s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-10px) rotate(-6deg)}}
.wfilm{padding-block:clamp(60px,8vw,120px)}
.vwrap{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,.8fr) minmax(0,1.3fr);gap:clamp(14px,2vw,28px);align-items:center}
.vv{position:relative;aspect-ratio:9/16;border-radius:20px;overflow:hidden;background:#000;box-shadow:0 30px 70px #000a}
.vv video{width:100%;height:100%;object-fit:cover;display:block}
.vv:nth-child(2){transform:translateY(40px)}
.vt p{color:var(--mute);max-width:40ch}
.vt .d{font-size:clamp(42px,4.8vw,80px);line-height:1.04;margin:0 0 22px}
@media(max-width:900px){.vwrap{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.vt{grid-column:1/-1;order:-1}.vv:nth-child(2){transform:none}}
.mail{margin-top:22px;color:var(--mute)}.mail a{color:var(--ink);font-weight:600}
@media(max-width:1000px){.feat{grid-template-columns:1fr 1fr}.types{grid-template-columns:repeat(4,minmax(0,1fr))}.woo .in{grid-template-columns:minmax(0,1fr)}.wl{grid-template-columns:minmax(0,1fr)}}
@media(max-width:760px){.dstage{height:auto;display:grid;gap:14px}.mk{position:relative;inset:auto!important;width:100%!important}.feat{grid-template-columns:minmax(0,1fr)}.wrow{grid-template-columns:34px minmax(0,1fr) auto}.wrow span{display:none}.wprev{display:none}.types{display:flex;overflow-x:auto;scrollbar-width:none;margin-inline:-16px;padding-inline:16px}.ty{flex:none;padding:10px 14px;display:flex;align-items:baseline;gap:8px}.ty strong{font-size:26px}.ty span{margin:0;white-space:nowrap}}
'''
    body_d=f'''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / Web tasarım</p>
  <h1 class="d">Siteniz de<br><span>izletsin.</span></h1>
  <p class="lead">Ziyaretçi sitene telefondan, birkaç saniyeliğine girer. O birkaç saniyede ne yaptığını görmeli ve tek dokunuşla seni arayabilmeli. Biz siteyi bunun için kuruyoruz.</p>
  <div class="acts" style="margin-top:30px"><a class="btn p" href="{wa('Merhaba, web sitesi için bilgi almak istiyorum.')}">Site için yaz</a><a class="btn" href="#siteler">Yayındaki siteler</a></div>
  <div class="vit" id="vit" aria-label="Öne çıkan web siteleri"></div>
</div>
<section class="g">
  <div class="head"><h2 class="d">Her sitede olanlar</h2><p>Şablon değil, işletmeye göre kurgu. Ama şu altısı her sitede standart.</p></div>
  <div class="feat">
    <div class="ft"><b>01</b><h3>Önce telefon</h3><p>Tasarıma telefondan başlıyoruz. Ziyaretçinin çoğu oradan geliyor.</p></div>
    <div class="ft"><b>02</b><h3>Hızlı açılış</h3><p>Görseller ve videolar sıkıştırılmış, sayfa beklemeden açılıyor.</p></div>
    <div class="ft"><b>03</b><h3>Tek dokunuşla arama</h3><p>Ara ve WhatsApp butonları her ekranda elinin altında.</p></div>
    <div class="ft"><b>04</b><h3>Google'da bulunma</h3><p>Başlıklar, açıklamalar ve Google İşletme Profili bağlantısı baştan doğru kuruluyor.</p></div>
    <div class="ft"><b>05</b><h3>Video sitede oynar</h3><p>Reels ve tanıtım filmlerin sitede de çalışıyor; sadece Instagram'da kalmıyor.</p></div>
    <div class="ft"><b>06</b><h3>Kolay yönetim</h3><p>Menü, ürün ya da fiyat değişikliğini kendin yapabileceğin bir panel.</p></div>
  </div>
</section>
<section class="g" id="siteler" style="padding-top:0">
  <div class="head"><h2 class="d">Yayındaki siteler</h2><p>Türüne göre seç. Fareyi sitenin üstüne getir, sayfa aşağı kaysın; tıkla, canlı siteyi aç.</p></div>
  <div class="types" id="types" role="group" aria-label="Site türüne göre filtrele"></div>
  <div class="wlist" id="wlist"></div>

</section>
<section class="woo g"><div class="in">
  <div class="devs" aria-hidden="true">
    <div class="lap"><div class="scr"><img src="ss/ayseoztabag.webp" alt=""></div><i></i></div>
    <div class="ph1"><div class="scr"><img src="ss/semrakiyakbutik.webp" alt=""></div></div>
    <div class="ph2"><div class="scr"><img src="ss/mertmanti.webp" alt=""></div></div>
    <b class="wbadge">Woo</b>
  </div>
  <div><p class="eye">WooCommerce altyapısı</p><h2 class="d">E-ticaret<br>sitesi de <span>kuruyoruz.</span></h2>
  <p>Her işletme farklı, e-ticaret altyapısı da öyle olmalı. WooCommerce ile markana özel, hızlı ve kendin yönetebileceğin bir satış sistemi kuruyoruz. Ürün girişinden kargo ve ödeme ayarlarına kadar her şeyi planlıyor, satışa hazır teslim ediyoruz.</p>
  <ul class="wl"><li>Ürün, kategori ve varyant kurulumu</li><li>Kredi kartı ve havale ile ödeme</li><li>Kargo ve stok ayarları</li><li>Telefonda rahat alışveriş</li></ul>
  <div class="acts"><a class="btn p" href="{wa('Merhaba, e-ticaret sitesi için bilgi almak istiyorum.')}">E-ticaret için yaz</a><a class="btn" href="https://ayseoztabag.com/" target="_blank" rel="noopener">Örnek: ayseoztabag.com</a></div></div>
</div></section>
<section class="g wfilm"><div class="vwrap">
  <div class="vv"><video src="v/webtanitim.mp4" poster="v/webtanitim.jpg" muted loop playsinline preload="none"></video><button class="snd" type="button" aria-pressed="false">Sesi aç</button></div>
  <div class="vv"><video src="v/webtanitim2.mp4" poster="v/webtanitim2.jpg" muted loop playsinline preload="none"></video><button class="snd" type="button" aria-pressed="false">Sesi aç</button></div>
  <div class="vt"><p class="eye">Web tanıtım filmlerimiz</p><h2 class="d">Siteyi kuran ekip<br><span>videosunu da çeker.</span></h2><p>Ürünün, mekânın ya da ekibin sitede gerçek görüntüyle durur, stok fotoğrafla değil. Bu iki film de bizim web tasarım tanıtımımız.</p><p class="mail">Web projeleri için: <a href="mailto:web@pilmedya.com">web@pilmedya.com</a></p></div>
</div></section>
'''
    js_d='''
watch();
const T=['Tümü',...new Set(SITES.map(s=>s[0]))];
$('types').innerHTML=T.map((t,i)=>`<button class="ty" aria-pressed="${i==0}" data-t="${t}"><strong>${t=='Tümü'?SITES.length:SITES.filter(s=>s[0]==t).length}</strong><span>${t}</span></button>`).join('');
function draw(t){const L=t=='Tümü'?SITES:SITES.filter(s=>s[0]==t);$('wlist').innerHTML=L.map(siteCard).join('');autoScroll($('wlist'))}
$('types').addEventListener('click',e=>{const b=e.target.closest('.ty');if(!b)return;$('types').querySelectorAll('.ty').forEach(x=>x.setAttribute('aria-pressed',x===b));draw(b.dataset.t)});draw('Tümü');
let ly=scrollY,vel=0;


const mks=[...document.querySelectorAll('.mk')],dv=[...document.querySelectorAll('.lap,.ph1,.ph2')];
(function t(){const y=scrollY;vel=lerp(vel,y-ly,.12);ly=y;if(!RM){if(innerWidth>760){dv.forEach((m,i)=>{const d=[.6,-1,1.4][i];m.style.transform=`translate(${nx*d*24}px,${ny*d*18}px)`})}
 }requestAnimationFrame(t)})();
'''
    page('web-tasarim.html','web-tasarim.html','Web tasarım · Pil Medya','Telefonda hızlı açılan, arama ve WhatsApp getiren web siteleri ve WooCommerce e-ticaret. 20\'den fazla site yayında.','Merhaba, web sitesi için bilgi almak istiyorum.',body_d,css_d,js_d,contact_title='Sitene<br><span>başlayalım.</span>')

    # ---------------- HAKKIMIZDA ----------------
    css_h='''
.big2{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(40px,5.4vw,92px);line-height:1.12;margin:0;max-width:20ch}
.big2 span{color:#3a3352;transition:color .3s}
.big2 span.on{color:var(--ink)}.big2 span.on.k{color:var(--pis)}
.pr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pc{border-radius:18px;padding:32px;min-height:340px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;transform-style:preserve-3d;transition:transform .25s ease-out}
.pc:nth-child(1){background:var(--pur)}.pc:nth-child(2){background:var(--pis);color:#120d1f}.pc:nth-child(3){background:var(--bg2);border:1px solid var(--line)}
.pc h3{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(40px,3.6vw,58px);line-height:1.05;margin:0 0 12px}
.pc p{margin:0;font-size:17px}
.pc b{font-family:"Big Shoulders Display",sans-serif;font-size:90px;line-height:.9;opacity:.3}
.mosaic{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}
.mosaic video{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:10px;display:block;background:#1a1530;will-change:transform}
.sect{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0;border-top:1px solid var(--line)}
.sect div{padding:26px 18px 26px 0;border-bottom:1px solid var(--line)}
.sect strong{display:block;font-family:"Big Shoulders Display",sans-serif;font-size:64px;line-height:1;color:var(--pis)}
.sect span{color:#cfc8e8}
.hfilm{padding-top:0}
.hwrap{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,.8fr) minmax(0,1.3fr);gap:clamp(14px,2vw,28px);align-items:center}
.hv{position:relative;aspect-ratio:9/16;border-radius:20px;overflow:hidden;background:#000;box-shadow:0 30px 70px #000a}
.hv video{width:100%;height:100%;object-fit:cover;display:block}
.hv:nth-child(2){transform:translateY(40px)}
.ht2 .d{font-size:clamp(42px,4.8vw,80px);line-height:1.04;margin:0 0 22px}.ht2 .d span{color:var(--pis)}
.ht2 p{color:var(--mute);max-width:40ch}
@media(max-width:900px){.hwrap{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.ht2{grid-column:1/-1;order:-1}.hv:nth-child(2){transform:none}}
.own h2 span{color:var(--pis)}
.ownr{grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){.ownr{grid-template-columns:repeat(4,minmax(0,1fr))}}@media(max-width:600px){.ownr{grid-template-columns:repeat(2,minmax(0,1fr))}}
.track2{overflow:hidden;padding-block:34px;border-block:1px solid var(--line)}
.tr2{display:flex;gap:60px;width:max-content;align-items:center}
.tr2 img{height:54px;width:auto;max-width:170px;object-fit:contain;filter:brightness(0) invert(1);opacity:.75}
@media(max-width:1000px){.pr{grid-template-columns:minmax(0,1fr)}.pc{min-height:0}.mosaic{grid-template-columns:repeat(4,minmax(0,1fr))}.mosaic video:nth-child(n+9){display:none}}
@media(max-width:600px){.mosaic{grid-template-columns:repeat(3,minmax(0,1fr))}.mosaic video:nth-child(n+7){display:none}}
'''
    body_h='''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / Hakkımızda</p>
  <h1 class="d">Bolu'dan,<br><span>kamerayla.</span></h1>
  <p class="lead">Pil Medya, Bolu merkezli bir dijital reklam ajansı. Çekimi, kurguyu, sosyal medyayı, reklamı ve web sitesini aynı masada yapıyoruz.</p>
</div>
<section class="g" style="padding-top:20px"><div class="mosaic" id="mosaic" aria-hidden="true"><video src="v/k21.mp4" poster="v/k21.jpg" muted loop playsinline preload="none"></video><video src="v/k09.mp4" poster="v/k09.jpg" muted loop playsinline preload="none"></video><video src="v/k24.mp4" poster="v/k24.jpg" muted loop playsinline preload="none"></video><video src="v/k35.mp4" poster="v/k35.jpg" muted loop playsinline preload="none"></video><video src="v/k11.mp4" poster="v/k11.jpg" muted loop playsinline preload="none"></video><video src="v/n32.mp4" poster="v/n32.jpg" muted loop playsinline preload="none"></video><video src="v/k14.mp4" poster="v/k14.jpg" muted loop playsinline preload="none"></video><video src="v/k18.mp4" poster="v/k18.jpg" muted loop playsinline preload="none"></video><video src="v/k17.mp4" poster="v/k17.jpg" muted loop playsinline preload="none"></video><video src="v/k05.mp4" poster="v/k05.jpg" muted loop playsinline preload="none"></video><video src="v/k13.mp4" poster="v/k13.jpg" muted loop playsinline preload="none"></video><video src="v/k22.mp4" poster="v/k22.jpg" muted loop playsinline preload="none"></video></div></section>
<section class="g"><p class="big2" id="big2">Bir işletmeyi en iyi, içindeki insanlar ve yaptığı iş anlatır. Biz kamerayı oraya çeviriyor, kalanını kurguda hallediyoruz.</p></section>
<section class="g hfilm"><div class="hwrap">
  <div class="hv"><video src="v/tanitim.mp4" poster="v/tanitim.jpg" muted loop playsinline preload="none"></video><button class="snd" type="button" aria-pressed="false">Sesi aç</button></div>
  <div class="hv"><video src="v/ofis.mp4" poster="v/ofis.jpg" muted loop playsinline preload="none"></video><button class="snd" type="button" aria-pressed="false">Sesi aç</button></div>
  <div class="ht2"><p class="eye">Pil Medya tanıtımı</p><h2 class="d">Ne yaptığımızı<br><span>40 saniyede izle.</span></h2><p>Solda bütün hizmetlerimiz tek filmde. Sağda ofisimiz, ekibimiz ve işin mutfağı.</p></div>
</div></section>
<section class="g" style="padding-top:0">
  <div class="head"><h2 class="d">Nasıl düşünüyoruz</h2></div>
  <div class="pr" id="pr">
    <div class="pc"><b>01</b><div><h3>Önce izlet</h3><p>Uzun açıklama yerine birkaç saniyelik görüntü. Müşteri ne aldığını görürse soruyu kendisi soruyor.</p></div></div>
    <div class="pc"><b>02</b><div><h3>Beğeni değil, müşteri</h3><p>Başarıyı izlenmeyle değil, gelen mesaj, arama ve rezervasyonla ölçüyoruz.</p></div></div>
    <div class="pc"><b>03</b><div><h3>Tek ekip</h3><p>Çeken, kurgulayan, yayınlayan ve siteyi kuran aynı ekip. Mesaj yolda değişmiyor.</p></div></div>
  </div>
</section>
<section class="g" style="padding-top:0">
  <div class="head"><h2 class="d">Kimlerle çalışıyoruz</h2><p>Sitedeki seçkinin başlıklara göre dağılımı.</p></div>
  <div class="sect" id="sect"></div>
</section>
<section class="g own"><div class="head"><h2 class="d">Kendi reklamımızı<br>da <span>biz çekiyoruz.</span></h2><p>Müşteriye önerdiğimiz her şeyi önce kendi hesabımızda deniyoruz. Videoya tıkla, büyüsün.</p></div><div class="grid ownr" id="own"></div></section>
<div class="track2" aria-label="Çalıştığımız markalar"><div class="tr2" id="tr2"></div></div>
'''
    js_h='''
const M=['k21','k09','k24','k35','k11','n32','k14','k18','k17','k05','k13','k22'];
watch($('mosaic'));
$('big2').innerHTML=$('big2').textContent.split(' ').map(w=>`<span class="${['kurguda','hallediyoruz.'].includes(w)?'k':''}">${w} </span>`).join('');const words=[...$('big2').children];
$('sect').innerHTML=SECT.map(s=>`<div><strong>${ALL.filter(c=>c[2]==s).length}</strong><span>${s}</span></div>`).join('');
const PL=PROMO.map(p=>[p[0],p[1],'Pil Medya']);$('own').innerHTML=PL.map(card).join('');watch($('own'));tilt($('own'));cardsClick($('own'),()=>PL);
$('tr2').innerHTML=[...LOGO,...LOGO].map(l=>`<img src="logo/${l}" alt="" loading="lazy">`).join('');
if(FINE&&!RM)document.querySelectorAll('.pc').forEach(c=>{c.onpointermove=e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`rotateY(${x*10}deg) rotateX(${-y*10}deg)`};c.onpointerleave=()=>c.style.transform=''});
const mv=[...$('mosaic').children];let x=0,ly=scrollY,vel=0;
(function t(){const y=scrollY;vel=lerp(vel,y-ly,.1);ly=y;
 const r=$('big2').getBoundingClientRect(),p=clamp((innerHeight*.85-r.top)/(r.height+innerHeight*.35),0,1),lit=Math.floor(p*words.length*1.05);words.forEach((w,i)=>w.classList.toggle('on',i<lit));
 if(!RM){mv.forEach((v,i)=>{const rr=v.getBoundingClientRect(),q=(rr.top+rr.height/2)/innerHeight-.5;v.style.transform=`translateY(${q*(i%2?-50:30)}px)`});const s=$('tr2'),w=s.scrollWidth/2;x=(x+(vel>=0?1:-1)*(1+Math.abs(vel)*.5))%w;s.style.transform=`translateX(${-(x<0?x+w:x)}px)`}
 requestAnimationFrame(t)})();
'''
    page('hakkimizda.html','hakkimizda.html','Hakkımızda · Pil Medya','Pil Medya, Bolu merkezli dijital reklam ajansı. Çekim, kurgu, sosyal medya, reklam ve web tasarım aynı ekipte; 150+ memnun firma.','Merhaba, ajansınızla tanışmak istiyorum.',body_h,css_h,js_h)

    # ---------------- İLETİŞİM ----------------
    css_c='''
.cwrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px 70px;align-items:start}
.bigtel{display:block;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(48px,5.2vw,92px);line-height:1.05;text-decoration:none;color:var(--pis);margin:6px 0 26px;white-space:nowrap}
.bigtel:hover{color:#fff}
.info{display:grid;gap:26px;margin-top:40px}
.info h4{margin:0 0 8px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.info p{margin:0;font-size:18px;line-height:1.5}
.info a{font-weight:600;border-bottom:2px solid var(--pis);text-decoration:none}
form{background:var(--pur);border-radius:20px;padding:clamp(24px,3vw,40px);display:grid;gap:20px}
form h2{font-size:clamp(40px,4vw,64px);color:#fff}
form p.s{margin:-6px 0 0;color:#e4dbff}
label{display:grid;gap:8px;font-weight:600;font-size:15px;color:#fff}
input,textarea{font:inherit;font-size:17px;color:#120d1f;background:#fff;border:0;border-radius:12px;padding:14px 16px;width:100%}
textarea{min-height:110px;resize:vertical}
fieldset{border:0;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px}
legend{font-weight:600;font-size:15px;color:#fff;margin-bottom:10px;padding:0}
.kv{font-size:13px;color:var(--mute);margin:14px 0 0}.kv a{color:var(--ink)}
fieldset label{position:relative}
fieldset input{position:absolute;left:0;top:0;width:1px;height:1px;opacity:0;pointer-events:none}
fieldset label{display:inline-flex;font-weight:500;border:1.5px solid #ffffff80;border-radius:999px;padding:10px 16px;cursor:pointer}
fieldset input:checked+span{color:#120d1f}
fieldset label:has(input:checked){background:var(--pis);border-color:var(--pis);color:#120d1f}
fieldset input:focus-visible+span{outline:3px solid var(--pis);outline-offset:4px}
form .btn{justify-self:start}
form small{color:#e4dbff}
@media(max-width:900px){.cwrap{grid-template-columns:minmax(0,1fr)}.bigtel{font-size:min(13.5vw,92px)}}
'''
    body_c=f'''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / İletişim</p>
  <h1 class="d">Konuşalım.</h1>
  <p class="lead">En hızlısı WhatsApp. Aşağıdaki kısa formu doldur, mesajın hazır şekilde WhatsApp'ta açılsın.</p>
</div>
<section class="g" style="padding-top:10px"><div class="cwrap">
  <div>
    <p class="eye">Telefon ve WhatsApp</p>
    <a class="bigtel" href="{TELH}">{TEL}</a>
    <div class="acts"><span class="mag"><a class="btn p" href="{wa('Merhaba, web sitenizden yazıyorum.')}">WhatsApp'tan yaz</a></span><span class="mag"><a class="btn" href="{TELH}">Hemen ara</a></span></div>
    <div class="info">
      <div><h4>Ofis</h4><p>{ADR}</p><p style="margin-top:10px"><a href="{MAP}">Haritada aç ve yol tarifi al</a></p></div>
      <div><h4>E-posta</h4><p><a href="mailto:hello@pilmedya.com">hello@pilmedya.com</a></p><p style="margin-top:6px">Web projeleri: <a href="mailto:web@pilmedya.com">web@pilmedya.com</a></p></div>
      <div><h4>Sosyal medya</h4><p><a href="https://www.instagram.com/pilmedya/">Instagram</a> · <a href="https://www.youtube.com/@pilmedya">YouTube</a> · <a href="https://www.linkedin.com/company/pilmedia/">LinkedIn</a></p></div>
    </div>
  </div>
  <form id="f" novalidate>
    <h2 class="d">Ne çekelim?</h2>
    <p class="s">İki dakikanı alır. Gönder'e basınca WhatsApp açılır, mesajı sen gönderirsin.</p>
    <label>Adın<input name="ad" autocomplete="name" required></label>
    <label>İşletmen<input name="is" autocomplete="organization" placeholder="Örn. Bolu'da bir restoran"></label>
    <fieldset><legend>Ne lazım?</legend>
      <label><input type="checkbox" name="h" value="Reklam filmi"><span>Reklam filmi</span></label>
      <label><input type="checkbox" name="h" value="Reels"><span>Reels</span></label>
      <label><input type="checkbox" name="h" value="Sosyal medya yönetimi"><span>Sosyal medya</span></label>
      <label><input type="checkbox" name="h" value="Drone çekimi"><span>Drone</span></label>
      <label><input type="checkbox" name="h" value="Ürün fotoğrafı"><span>Ürün fotoğrafı</span></label>
      <label><input type="checkbox" name="h" value="Kurumsal kimlik"><span>Kurumsal kimlik</span></label>
      <label><input type="checkbox" name="h" value="Web sitesi"><span>Web sitesi</span></label>
    </fieldset>
    <label>Kısaca anlat<textarea name="not" placeholder="Ne zaman, nerede, ne amaçla?"></textarea></label>
    <button class="btn p" type="submit">WhatsApp'ta aç</button>
    <small id="ferr" role="status"></small>
    <p class="kv">Bu form bilgiyi bize göndermez, sadece WhatsApp mesajını hazırlar. Kişisel veriler için <a href="kvkk.html">KVKK aydınlatma metni</a>.</p>
  </form>
</div></section>
'''
    js_c='''
magnets();
$('f').addEventListener('submit',e=>{e.preventDefault();const f=e.target,ad=f.ad.value.trim();if(!ad){$('ferr').textContent='Adını yazar mısın?';f.ad.focus();return}
 const h=[...f.querySelectorAll('input[name=h]:checked')].map(x=>x.value);
 let m=`Merhaba, ben ${ad}.`;if(f.is.value.trim())m+=` İşletmem: ${f.is.value.trim()}.`;if(h.length)m+=` İlgilendiğim: ${h.join(', ')}.`;if(f.not.value.trim())m+=` ${f.not.value.trim()}`;
 window.open('https://wa.me/905550260311?text='+encodeURIComponent(m),'_blank','noopener')});
'''
    page('iletisim.html','iletisim.html','İletişim · Pil Medya','Pil Medya iletişim: 0555 026 03 11, WhatsApp ve ofis adresi. Astra Konutları, Paşaköy Mah. 2261. Sk. B/19, 14200 Bolu Merkez.','Merhaba, web sitenizden yazıyorum.',body_c,css_c,js_c,contact_title="Bolu'da<br>bir <span>kahve?</span>")

    page('404.html','','Sayfa bulunamadı · Pil Medya','Aradığın sayfa taşınmış ya da kaldırılmış olabilir.','Merhaba, sitenizde bir sayfayı bulamadım.','<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / 404</p><h1 class="d">Bu kare<br><span>kurguda kaldı.</span></h1><p class="lead">Aradığın sayfa taşınmış ya da kaldırılmış olabilir.</p><div class="acts" style="margin-top:30px"><a class="btn p" href="index.html">Ana sayfaya dön</a><a class="btn" href="isler.html">İşleri izle</a></div></div>','','')
    # ---------------- KVKK ----------------
    body_k='''<div class="phero g"><p class="crumb"><a href="index.html">Ana sayfa</a> / KVKK</p>
  <h1 class="d">KVKK ve <span>çerezler.</span></h1>
  <p class="lead">6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında aydınlatma metni.</p>
</div>
<section class="g legal" style="padding-top:20px">
<h2>Veri sorumlusu</h2><p>Pil Medya, Astra Konutları, Paşaköy Mah. 2261. Sk. B/19, 14200 Bolu Merkez. Telefon 0555 026 03 11, e-posta <a href="mailto:hello@pilmedya.com">hello@pilmedya.com</a>.</p>
<h2>Hangi verileri işliyoruz?</h2><p>Bu site form verisi saklamaz. İletişim sayfasındaki form yalnızca WhatsApp mesajı hazırlar; mesajı gönderip göndermemek sizin elinizdedir. WhatsApp, telefon ya da e-posta ile bize ulaştığınızda adınız, telefon numaranız, işletme bilginiz ve mesaj içeriğiniz işlenir.</p>
<h2>Amaç ve hukuki sebep</h2><p>Verileriniz teklif hazırlamak, talebinize dönmek ve hizmet sözleşmesini yürütmek amacıyla, KVKK madde 5/2 (c) sözleşmenin kurulması ve (f) meşru menfaat hukuki sebeplerine dayanarak işlenir.</p>
<h2>Aktarım</h2><p>Verileriniz üçüncü kişilerle paylaşılmaz. Yasal zorunluluk hâlinde yetkili kamu kurumlarına aktarılabilir. WhatsApp ve e-posta altyapısı ilgili hizmet sağlayıcıların sunucularında işlenir.</p>
<h2>Saklama süresi</h2><p>Talep ve yazışmalar, ilgili mevzuattaki süreler boyunca, sözleşme kurulmazsa en fazla 2 yıl saklanır.</p>
<h2>Haklarınız</h2><p>KVKK madde 11 kapsamında verilerinizin işlenip işlenmediğini öğrenme, düzeltilmesini ya da silinmesini isteme haklarına sahipsiniz. Başvurularınızı <a href="mailto:hello@pilmedya.com">hello@pilmedya.com</a> adresine iletebilirsiniz.</p>
<h2>Çerezler</h2><p>Bu site reklam ya da takip çerezi kullanmaz. Tanıtım filmleri, siz oynat tuşuna basana kadar YouTube'dan yüklenmez; bastığınızda gizlilik odaklı youtube-nocookie.com adresinden açılır.</p>
</section>
'''
    css_k='''.legal{max-width:820px}.legal h2{font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:32px;line-height:1.15;margin:40px 0 10px}.legal p{color:#ddd8f0;line-height:1.7;margin:0}.legal a{color:var(--pis)}'''
    page('kvkk.html','','KVKK ve çerezler · Pil Medya','Pil Medya KVKK aydınlatma metni ve çerez politikası. Hangi verileri neden işlediğimiz ve haklarınız.','Merhaba, KVKK hakkında bilgi almak istiyorum.',body_k,css_k,'')

