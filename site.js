{
const $=id=>document.getElementById(id);
const HEROES=[
  ['ruvo','Ruvo','Ember, fox with a sword','#ff9a5c'],['emra','Emra','Ember, cat with daggers','#ff9a5c'],
  ['zyla','Zyla','Storm, dragon with a spear','#8fc4ff'],['tavi','Tavi','Storm, bird with a bow','#8fc4ff'],
  ['mossa','Mossa','Wildwood, rabbit with a staff','#8be27f'],['brano','Brano','Wildwood, deer with a hammer','#8be27f'],
  ['nerra','Nerra','Tide, fish with a trident','#56e0c0'],['koro','Koro','Tide, shark with a sword','#56e0c0'],
  ['bruk','Bruk','Iron, bear with a hammer','#ded6c4'],['varka','Varka','Iron, bull with an axe','#ded6c4'],
  ['velune','Velune','Dusk, bat with a staff','#cdb0ff'],['nocto','Nocto','Dusk, owl with a scythe','#cdb0ff']];
const FORMS=[['0','Recruit'],['1','Veteran'],['e','Elite'],['2','Legend'],['3','Master']];
const ACTS=[
  ['Act 1, The Awakening',[['gorath','Gorath','Stone giant'],['nyxara','Nyxara','The maw of the vault'],['vhoruk','Vhoruk','Dragon with glowing cracks'],['skarn','Skarn','The frozen crown'],['sylvorn','Sylvorn','The weeping oak'],['celestor','Celestor','Watcher of falling stars']]],
  ['Act 2, The Blight',[['drevak','Drevak','The first to rot'],['morrowen','Morrowen','Tide wraith'],['cindraal','Cindraal','Feeds on old fire'],['hrimgaunt','Hrimgaunt','Jaw of black ice'],['thornmother','Thornmother','Grown from thorns'],['aurex','Aurex','The fallen light'],['heart','The Heart','It keeps beating']]],
  ['Act 3, The First Titans',[['ymrath','Ymrath','The First Root'],['ossarion','Ossarion','Bone leviathan'],['thrumgar','Thrumgar','The thunder smith'],['ur','Ur','The first of them all']]]];
let hero=HEROES[0],form='0',timer;
const pic=(h,f,move)=>`url(anim/${h}-${f}-${move}.webp)`;
const button=(key,label,image)=>`<button type="button" data-k="${key}"><span class="still" style="background-image:${image}"></span>${label}</button>`;
function show(){
  clearTimeout(timer);
  $('hname').textContent=hero[1]; $('hinfo').textContent=hero[2]; $('hname').parentNode.style.setProperty('--c',hero[3]);
  $('big').style.backgroundImage=pic(hero[0],form,'idle');
  $('forms').innerHTML=FORMS.map(f=>button(f[0],f[1],pic(hero[0],f[0],'idle'))).join('');
  mark();
}
function mark(){
  for(const b of $('forms').children) b.setAttribute('aria-pressed',b.dataset.k===form);
  for(const b of $('grid').children) b.setAttribute('aria-pressed',b.dataset.k===hero[0]);
}
$('grid').innerHTML=HEROES.map(h=>button(h[0],h[1],pic(h[0],'0','idle'))).join('');
$('grid').onclick=e=>{ const b=e.target.closest('button'); if(b){ hero=HEROES.find(h=>h[0]===b.dataset.k); show(); } };
$('forms').onclick=e=>{ const b=e.target.closest('button'); if(b){ clearTimeout(timer); form=b.dataset.k; $('big').style.backgroundImage=pic(hero[0],form,'idle'); mark(); } };
$('hit').onclick=()=>{
  const s=$('big'),src=pic(hero[0],form,'atk'),im=new Image(),h=hero,f=form;
  im.onload=()=>{ if(h!==hero||f!==form) return; clearTimeout(timer); s.style.animation='none'; void s.offsetWidth; s.style.backgroundImage=src; s.style.animation='';
    timer=setTimeout(()=>{ s.style.backgroundImage=pic(hero[0],form,'idle'); },1100); };
  im.src=src.slice(4,-1);
};
$('acts').innerHTML=ACTS.map(a=>`<h3>${a[0]}</h3><div class="row">${a[1].map(t=>`<div class="t"><span class="spr px" data-bg="anim/${t[0]}.webp"></span><b>${t[1]}</b>${t[2]}</div>`).join('')}</div>`).join('');
// titans are far down the page: fetch each picture only when it comes near
const near=new IntersectionObserver(l=>l.forEach(e=>{ if(!e.isIntersecting) return; near.unobserve(e.target); e.target.style.backgroundImage=`url(${e.target.dataset.bg})`; }),{rootMargin:'600px'});
document.querySelectorAll('[data-bg]').forEach(e=>near.observe(e));
show();
}
