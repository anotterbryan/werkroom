/* ---------- PLAY LAYER: tilt, glow-follow, scroll reveal, heart bursts, sparkle trail ---------- */
(function(){
  if(LP_REDUCED)return;
  /* pointer-following tilt + glow on tiles and cards */
  document.addEventListener('pointermove',e=>{
    const t=e.target.closest&&e.target.closest('.lp-tile,.card');if(!t||t.offsetHeight>420)return;
    const r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
    t.style.setProperty('--mx',(x*100)+'%');t.style.setProperty('--my',(y*100)+'%');
    t.style.setProperty('--ry',((x-.5)*6).toFixed(2)+'deg');t.style.setProperty('--rx',((.5-y)*6).toFixed(2)+'deg');
  },{passive:true});
  document.addEventListener('pointerout',e=>{const t=e.target.closest&&e.target.closest('.lp-tile,.card');
    if(t&&!t.contains(e.relatedTarget)){t.style.setProperty('--rx','0deg');t.style.setProperty('--ry','0deg');}},{passive:true});
  /* heart burst on clicks of tiles, chips, crowns, the mirror heart and kiss */
  const burst=(x,y,n=8,glyph='♥')=>{for(let i=0;i<n;i++){const a=Math.PI*2*i/n+Math.random()*.6,d=36+Math.random()*34;
    const s=document.createElement('span');s.className='lp-burst';s.textContent=Math.random()<.25?'✦':glyph;
    s.style.left=x+'px';s.style.top=y+'px';s.style.setProperty('--dx',Math.cos(a)*d+'px');s.style.setProperty('--dy',Math.sin(a)*d+'px');
    s.style.setProperty('--rot',(Math.random()*80-40)+'deg');s.style.fontSize=(12+Math.random()*10)+'px';
    document.body.append(s);setTimeout(()=>s.remove(),950);}};
  document.addEventListener('click',e=>{
    const t=e.target.closest&&e.target.closest('.lp-tile,.lp-chip,.lp-crown,.lp-search button,#mir-heart,#mir-kiss-print,.sp-hearts span,.lp-brand');
    if(t)burst(e.clientX,e.clientY,t.id==='mir-kiss-print'?12:8,t.id==='mir-kiss-print'?'💋':'♥');
  });
  /* soft sparkle trail over the mirror and the explore tiles */
  let last=0;
  document.addEventListener('pointermove',e=>{
    if(e.pointerType!=='mouse')return;const now=performance.now();if(now-last<45)return;
    if(!(e.target.closest&&e.target.closest('.lp-mirror,.lp-tile')))return;last=now;
    const s=document.createElement('span');s.className='lp-spark';s.style.left=e.clientX+'px';s.style.top=e.clientY+'px';
    document.body.append(s);setTimeout(()=>s.remove(),720);},{passive:true});
  /* scroll reveal: cards and tiles rise into view */
  const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}}),{rootMargin:'0px 0px -8% 0px'}):null;
  const arm=()=>{if(!io)return;document.querySelectorAll('#main .card:not(.lp-reveal),#main .lp-tile:not(.lp-reveal)').forEach((c,i)=>{
    const r=c.getBoundingClientRect();if(r.top<innerHeight*.92)return;   /* already on screen: leave as is */
    c.classList.add('lp-reveal');c.style.transitionDelay=Math.min(i%6,5)*45+'ms';io.observe(c);});};
  const _g=go;go=function(r){_g(r);requestAnimationFrame(arm);};
})();
