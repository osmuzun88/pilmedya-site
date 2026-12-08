/* Proje sayfaları: görsel büyütme, canlı site kaydırma, YouTube */
(()=>{
const L=[...document.querySelectorAll('[data-full]')];
if(L.length){let i=0,z;
 const mk=()=>{z=document.createElement('div');z.className='zl';z.setAttribute('role','dialog');z.setAttribute('aria-modal','true');z.setAttribute('aria-label','Görsel');
  z.innerHTML='<img alt=""><button class="zx" type="button" aria-label="Kapat">✕</button><button class="zp" type="button" aria-label="Önceki">←</button><button class="zn" type="button" aria-label="Sonraki">→</button><div class="zc"></div>';document.body.append(z);
  z.addEventListener('click',e=>{if(e.target.closest('.zx')||e.target===z)cl();else if(e.target.closest('.zp'))go(-1);else if(e.target.closest('.zn'))go(1)});
  let sx=0;z.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});z.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>50)go(d<0?1:-1)})};
 const show=()=>{const b=L[i],im=z.querySelector('img');im.src=b.dataset.full;im.alt=b.querySelector('img').alt;z.querySelector('.zc').textContent=`${i+1} / ${L.length} · ${im.alt}`;const n=L[(i+1)%L.length];new Image().src=n.dataset.full};
 const go=d=>{i=(i+d+L.length)%L.length;show()};
 const cl=()=>{z.classList.remove('on');document.body.style.overflow='';L[i].focus()};
 document.addEventListener('click',e=>{const b=e.target.closest('[data-full]');if(!b)return;e.preventDefault();if(!z)mk();i=L.indexOf(b);show();z.classList.add('on');document.body.style.overflow='hidden';z.querySelector('.zx').focus()});
 document.addEventListener('keydown',e=>{if(!z||!z.classList.contains('on'))return;if(e.key=='Escape')cl();if(e.key=='ArrowRight')go(1);if(e.key=='ArrowLeft')go(-1)});
}
document.querySelectorAll('.scr').forEach(s=>{let raf,on=false,user=0;
 const step=()=>{if(!on)return;if(Date.now()-user>1500){s.scrollTop+=2.2;if(s.scrollTop+s.clientHeight>=s.scrollHeight-2){on=false;return}}raf=requestAnimationFrame(step)};
 s.addEventListener('mouseenter',()=>{on=true;cancelAnimationFrame(raf);step()});s.addEventListener('mouseleave',()=>{on=false});
 s.addEventListener('wheel',()=>user=Date.now(),{passive:true});s.addEventListener('touchstart',()=>user=Date.now(),{passive:true})});
document.addEventListener('click',e=>{const b=e.target.closest('.pv.yt');if(!b||b.classList.contains('on'))return;b.classList.add('on');b.querySelector('.vf').innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0" title="${b.querySelector('b').textContent}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`});
})();
