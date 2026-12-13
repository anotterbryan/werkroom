/* ================= LIPSTICK MIRROR REDESIGN (injected by scripts/make_lipstick.py) ================= */
const FEATURES={league:false,shop:false,ads:false};   /* flip to true when each is ready */
const LP_FEATURED=['assassin','snatch','placementgrid','perfectrun','connect','survivors','temperature','songreuse',
  'winners','trivia','nameology','birthdays','crossfranchise'];
const LP_REDUCED=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function lpMore(show){const m=document.querySelector('.lp-more');if(m)m.classList.toggle('show',!!show);}
function lpTabOf(route){
  const id=String(route||'home').split(':')[0];
  if(['home','league','shop','about','explore'].includes(id))return id;
  if(id==='season'||id==='region'||id==='atlas')return 'atlas';
  if(id==='queen'||id==='queens')return 'queens';
  const v=VIEWS.find(x=>x.id===id);const g=v&&v.group;
  if(g==='Seasons')return 'atlas';
  if(g==='Queens')return 'queens';
  if(g==='About')return 'about';
  return 'explore';
}
function lpSyncTabs(route){
  const t=lpTabOf(route);
  document.querySelectorAll('[data-tab]').forEach(a=>a.classList.toggle('on',a.dataset.tab===t));
  const more=document.querySelector('.lp-bottom [data-tab="more"]');
  if(more)more.classList.toggle('on',['league','shop','about'].includes(t));
  lpMore(false);
}
const _lpGo=go;
go=function(route){_lpGo(route);lpSyncTabs(route);};

/* ---------- Misua-style tribute: halo on the episode a queen passed away, Miss C in the finale ---------- */
let _TRIB=null;
function lpTributes(){
  if(_TRIB)return _TRIB;_TRIB={halo:{},honor:new Set()};
  (D.episode_moments||[]).forEach(mm=>{
    const r=/^(.+?) passed away during filming of episode (\d+)/.exec(mm.description||'');if(!r)return;
    const ep=D.episodes.find(e=>e.episode_id===mm.episode_id);if(!ep)return;
    const c=D.contestants.find(x=>x.season_id===ep.season_id&&(qname[x.queen_id]||'')===r[1]);if(!c)return;
    _TRIB.halo[c.queen_id+'|'+mm.episode_id]=1;_TRIB.honor.add(c.queen_id+'|'+ep.season_id);});
  return _TRIB;
}
function tributeCell(c,e,eps){
  const T=lpTributes();
  if(T.halo[c.queen_id+'|'+e.episode_id])
    return `<span class="halo" title="${String(qname[c.queen_id]||'').replace(/"/g,'&quot;')} passed away during filming of this episode"><svg viewBox="0 0 22 12"><ellipse cx="11" cy="6" rx="9" ry="4" fill="none" stroke="#c9a24a" stroke-width="2.2"/></svg></span>`;
  const last=eps&&eps.length&&eps[eps.length-1];
  if(last&&e.episode_id===last.episode_id&&T.honor.has(c.queen_id+'|'+e.season_id)&&c.miss_congeniality==='Yes')
    return `<span class="st st-MISSC" style="min-width:0;width:100%" title="Posthumously voted Miss Congeniality">Miss C</span>`;
  return '';
}

/* ---------- HOME: the lipstick mirror + question bar ---------- */
(function(){const hv=VIEWS.find(v=>v.id==='home');if(!hv)return;
 hv.render=function(m){
  m.innerHTML='';
  m.append(el('div',{class:'lp-mirror fade',html:`__MIRROR__`}));
  const f=el('form',{class:'lp-search'});
  const inp=el('input',{type:'text',name:'q',placeholder:'Who won season 5?',autocomplete:'off','aria-label':'Ask the Werkroom'});
  f.append(inp,el('button',{type:'submit','aria-label':'Ask'},'↑'));
  f.addEventListener('submit',ev=>{ev.preventDefault();const q=inp.value.trim();if(!q)return;window._ASK_PENDING=q;go('ask');});
  m.append(f);
  const chips=el('div',{class:'lp-chips'});
  ['Who won the latest All Stars?','Who won Canada’s Drag Race All Stars?','Who has the most lip sync wins?','Surprise me'].forEach(q=>{
    const b=el('button',{class:'lp-chip',type:'button'},q);b.addEventListener('click',()=>{window._ASK_PENDING=q;go('ask');});chips.append(b);});
  m.append(chips);
  m.append(el('div',{class:'lp-h2'},'Explore'));
  const g=el('div',{class:'lp-grid'});
  [['Seasons',D.seasons.length+' seasons across every franchise','atlas'],['Queens',D.queens.length+' queens and counting','queens'],
   ['Explore','Lip-sync assassins, nine lives, and more','explore'],['League','Fantasy Drag Race, coming soon','league'],
   ['Shop','Watch, listen, and slay, coming soon','shop'],['Trivia','Test your herstory','trivia']].forEach(([t,d,r])=>{
    const a=el('div',{class:'lp-tile'},el('div',{class:'t'},t),el('div',{class:'d'},d));a.addEventListener('click',()=>go(r));g.append(a);});
  m.append(g);
  m.append(el('div',{class:'lp-h2'},'Freshly crowned'));
  const cw=el('div',{class:'card'});
  D.seasons.filter(s=>s.winner_id&&s.winner_id!=='-'&&s.premiere_date&&s.premiere_date!=='-')
    .sort((a,b)=>b.premiere_date.localeCompare(a.premiere_date)).slice(0,6).forEach(s=>{
      const nm=qname[s.winner_id]||'';
      const r=el('div',{class:'lp-crown'},el('div',{class:'av'},nm.split(/\s+/).slice(0,2).map(w=>w[0]).join('').toUpperCase()),
        el('div',{style:'flex:1;min-width:0'},el('div',{class:'n'},nm),el('div',{class:'m'},seasonName(s.season_id)+' · '+s.premiere_date.slice(0,4))),
        el('span',{class:'pill'},'Winner'));
      r.addEventListener('click',()=>go('season:'+s.season_id));cw.append(r);});
  m.append(cw);
  m.append(el('div',{class:'lp-foot'},'Fan-made and unofficial. Not affiliated with RuPaul’s Drag Race, World of Wonder, or any network.'));
 };
})();

/* ---------- EXPLORE / LEAGUE / SHOP ---------- */
V({id:'explore',title:'<em>Explore</em>',kicker:'The good stuff',icon:'sparkle',group:null,hidden:true,
 desc:'Our favourite ways to dig into the data. Every other view is one tap away below.',
 render(m){m.innerHTML=head(this);
  const g=el('div',{class:'lp-grid'});
  LP_FEATURED.forEach(id=>{const v=VIEWS.find(x=>x.id===id);if(!v)return;
    const a=el('div',{class:'lp-tile'},el('div',{class:'t'},v.title.replace(/<[^>]+>/g,'').replace(/&amp;/g,'&')),
      el('div',{class:'d'},(v.desc||'').replace(/<[^>]+>/g,'').slice(0,110)+((v.desc||'').length>110?'…':'')));
    a.addEventListener('click',()=>go(id));g.append(a);});
  m.append(g);
  m.append(el('div',{class:'lp-h2'},'See every data view'));
  GROUPS.filter(gr=>gr!=='Home').forEach(gr=>{
    const vs=VIEWS.filter(v=>v.group===gr&&!v.hidden).sort((a,b)=>(a.ord||0)-(b.ord||0));if(!vs.length)return;
    const card=el('div',{class:'card',style:'margin-bottom:12px'});
    card.append(el('div',{class:'vkicker',style:'margin-bottom:10px'},gr));
    const row=el('div',{class:'lp-chips',style:'justify-content:flex-start;margin:0'});
    vs.forEach(v=>{const b=el('button',{class:'lp-chip',type:'button'},v.title.replace(/<[^>]+>/g,'').replace(/&amp;/g,'&'));
      b.addEventListener('click',()=>go(v.id));row.append(b);});
    card.append(row);m.append(card);});
 }});
function lpSoon(m,title,line){
  m.innerHTML='';
  m.append(el('div',{class:'lp-soon fade'},el('div',{class:'big'},title),
    el('p',{style:'font-size:17px;margin:14px auto 0;max-width:520px;color:#5a4a50;line-height:1.6'},line),
    el('p',{style:'font-size:15px;margin:10px auto 0;color:#993556'},'We’re werking on something fabulous. Coming soon!')));
}
V({id:'league',title:'Fantasy <em>League</em>',kicker:'Play',icon:'crown',group:null,hidden:true,desc:'',
 render(m){if(!FEATURES.league)return lpSoon(m,'Fantasy League','Draft your queens, call the top and bottom every week, and battle your friends all season long.');}});
V({id:'shop',title:'The <em>Shop</em>',kicker:'Shop',icon:'heart',group:null,hidden:true,desc:'',
 render(m){if(!FEATURES.shop)return lpSoon(m,'The Shop','Where to watch every season, the queens’ own music and merch, and Werkroom originals.');}});

/* ---------- SHOWPIECES: wrap the existing views, keep every table below ---------- */
function lpAfterHead(m,node){const hd=m.querySelector('.vhead');if(hd&&hd.nextSibling)m.insertBefore(node,hd.nextSibling);else m.append(node);}
function lpWrap(id,fn){const v=VIEWS.find(x=>x.id===id);if(!v)return;const orig=v.render;
  v.render=function(m){orig.call(this,m);try{fn(m);}catch(e){console.warn('showpiece',id,e);}};}
lpWrap('assassin',m=>{
  const board=(X.assassin_board||[]).filter(a=>a.ls_wins>=1).slice(0,10);if(!board.length)return;
  const max=Math.max(...board.map(a=>a.ls_wins));
  const card=el('div',{class:'card fade',style:'margin-bottom:16px'});
  card.append(el('div',{class:'vtitle',style:'font-size:30px'},'The deadliest ten'),
    el('div',{class:'sp-cap'},'Lip syncs won across every franchise. Tap a queen for her profile.'));
  const fills=[];
  board.forEach(a=>{const fill=el('div',{class:'sp-fill'});fills.push([fill,100*a.ls_wins/max]);
    const r=el('div',{class:'sp-row'},el('span',{},a.drag_name),el('div',{class:'sp-track'},fill),el('span',{class:'sp-n'},String(a.ls_wins)));
    r.addEventListener('click',()=>go('queen:'+a.queen_id));card.append(r);});
  const replay=el('button',{class:'tab',type:'button',style:'margin-top:8px'},'Replay');
  const play=()=>{fills.forEach(([f])=>{f.style.transition='none';f.style.width='0';});
    requestAnimationFrame(()=>requestAnimationFrame(()=>fills.forEach(([f,w],i)=>{f.style.transition='';
      if(LP_REDUCED)f.style.width=w+'%';else setTimeout(()=>f.style.width=w+'%',i*110);})));};
  replay.addEventListener('click',play);card.append(replay);lpAfterHead(m,card);play();
});
lpWrap('survivors',m=>{
  const tot={};D.contestants.forEach(c=>{const b=+c.bottoms||0;if(b)tot[c.queen_id]=(tot[c.queen_id]||0)+b;});
  const top=Object.entries(tot).sort((a,b)=>b[1]-a[1]).slice(0,8);if(!top.length)return;
  const card=el('div',{class:'card fade',style:'margin-bottom:16px'});
  card.append(el('div',{class:'vtitle',style:'font-size:30px'},'Nine lives (and then some)'),
    el('div',{class:'sp-cap'},'Times in the bottom across every season she competed in. Point at a heart to count her lives.'));
  const all=[];
  top.forEach(([q,n],row)=>{
    const cap=el('div',{class:'sp-cap',style:'grid-column:1/-1;margin:-4px 0 4px'});
    const hearts=el('div',{class:'sp-hearts'});
    const spans=[];for(let i=0;i<n;i++){const s=el('span',{html:'&#9829;'});spans.push(s);hearts.append(s);}
    spans.forEach((s,i)=>{
      s.addEventListener('mouseenter',()=>{spans.forEach((x,j)=>x.classList.toggle('hollow',j>i));cap.textContent=`Life ${i+1} of ${n}`;});
      s.addEventListener('click',()=>{spans.forEach((x,j)=>x.classList.toggle('hollow',j>i));cap.textContent=`Life ${i+1} of ${n}`;});});
    hearts.addEventListener('mouseleave',()=>{spans.forEach(x=>x.classList.remove('hollow'));cap.textContent='';});
    const name=el('span',{style:'cursor:pointer'},qname[q]||q);name.addEventListener('click',()=>go('queen:'+q));
    card.append(el('div',{class:'sp-row',style:'cursor:default'},name,hearts,el('span',{class:'sp-n'},String(n))),cap);
    all.push([spans,row]);});
  lpAfterHead(m,card);
  all.forEach(([spans,row])=>spans.forEach((s,i)=>{if(LP_REDUCED)s.classList.add('on');else setTimeout(()=>s.classList.add('on'),300+row*90+i*60);}));
});
