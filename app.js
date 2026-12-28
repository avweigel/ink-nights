'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const pick=a=>a[Math.random()*a.length|0],wait=ms=>new Promise(r=>setTimeout(r,ms));
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------- Saved on this phone ---------- */
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}};
// The backup in sync.js listens here.
let saveOK=true,onSave=()=>{},onPhoto=()=>{};
const save=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){if(saveOK)toast("This browser isn't letting me save your progress.");saveOK=false}onSave()};
const done=new Set(load('ink-nights',[]).filter(n=>n>=1&&n<=D.length)),main=()=>[...done].filter(n=>n<32).length;
const UI=Object.assign({ink:'',short:false,secrets:[],kept:[],wall:'go',mins:15,timer:true,raw:false,plate:false},load('ink-nights-ui',{}));
const keepUI=()=>save('ink-nights-ui',UI);
// Photos of her own pages, kept in the phone's database because they are big.
const db=new Promise(r=>{try{const q=indexedDB.open('ink-pages',1);q.onupgradeneeded=()=>q.result.createObjectStore('p');q.onsuccess=()=>r(q.result);q.onerror=()=>r(null)}catch(e){r(null)}});
const store=async(mode,f)=>{const d=await db;if(!d)throw 0;return new Promise((ok,no)=>{const t=d.transaction('p',mode),q=f(t.objectStore('p'));t.oncomplete=()=>ok(q.result);t.onerror=t.onabort=()=>no(t.error)})};
const pages={};
const loadPages=async()=>{try{const[k,v]=[await store('readonly',s=>s.getAllKeys()),await store('readonly',s=>s.getAll())];k.forEach((n,i)=>pages[n]=v[i])}catch(e){}};

/* ---------- Small pieces ---------- */
const I={
moon:'<path d="M17 2a11 11 0 1 0 5 16A9.5 9.5 0 0 1 17 2z"/><path d="M21 5l1 2.5L24.500 8.500 22 9.500 21 12l-1-2.500L17.500 8.500 20 7.500z"/>',
wall:'<path d="M3 3h9v11H3zM14 3h10v7H14zM3 16h9v8H3zM14 12h10v12H14z"/>',
book:'<path d="M2 5c4-2 8-2 10.500 0v18C10 21 6 21 2 23zM25 5c-4-2-8-2-10.500 0v18c2.500-2 6.500-2 10.500 0z"/>',
gouge:'<path d="M3 24l3-8 5 5zM8 14l5-5 5 5-5 5zM15 7c3-4 7-6 9-5s0 6-5 9z"/>',
key:'<path fill-rule="evenodd" d="M8 2a6 6 0 0 1 2 11.700V16h4v3h-4v2h4v3H7V13.700A6 6 0 0 1 8 2zm.500 3.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5z"/>',
pen:'<path d="M3 24l2-8L18 3l6 6L11 22zM6 19l2 2 2-1-3-3z" fill-rule="evenodd"/>',
cam:'<path fill-rule="evenodd" d="M9 5l2-3h6l2 3h5v18H3V5zm5 4a5 5 0 1 0 0 10 5 5 0 0 0 0-10z"/>'};
const ic=n=>`<svg viewBox="0 0 27 27" aria-hidden="true">${I[n]}</svg>`;
const st=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
const S={l:st('M15 4l-8 8 8 8'),r:st('M9 4l8 8-8 8'),x:st('M5 5l14 14M19 5L5 19'),minus:st('M5 12h14'),plus:st('M5 12h14M12 5v14'),idea:st('M9 21h6M9 18h6c0-3 3-5 3-9a6 6 0 1 0-12 0c0 4 3 6 3 9z'),geo:st('M9 3a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15 3a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM12 8.500a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13z'),grid:st('M9 3v18M15 3v18M3 9h18M3 15h18'),flip:st('M12 2v20M8 6v12L3 18zM16 6v12l5 0z'),zoom:st('M10 4a6 6 0 1 0 0 12 6 6 0 0 0 0-12zM15 15l6 6M10 7v6M7 10h6'),check:st('M4 13l5 5L20 6'),star:st('M12 2l2.400 7.600L22 12l-7.600 2.400L12 22l-2.400-7.600L2 12l7.600-2.400z')};
let tt;const toast=(t,ms=3200)=>{const e=$('#toast');($('#desk').open?$('#desk'):document.body).append(e);e.textContent=t;requestAnimationFrame(()=>e.classList.add('on'));clearTimeout(tt);tt=setTimeout(()=>e.classList.remove('on'),ms)};
const seg=(name,opts,val,cls='')=>`<div class="seg ${cls}" role="group" aria-label="${name}">${opts.map(([v,l])=>`<button data-seg="${name}" data-v="${v}" aria-pressed="${String(v)===String(val)}">${l}</button>`).join('')}</div>`;
const press=(name,v,r=document)=>$$(`[data-seg="${name}"]`,r).forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===String(v)));
// Story pictures: 0 to 223 sit on the first sheet, 224 to 309 on the second, and the geometry ones are drawn as lines.
const spr=n=>{if(n>370){const d=n>404,i=n-(d?405:371);return`<span class="ico ${d?'four':'three'}" style="--x:${i%8/7*100}%;--y:${Math.floor(i/8)/(d?3:4)*100}%"></span>`}if(n>309)return`<span class="ico fig">${geoSvg(tale(n).g)}</span>`;const b=n>223,i=b?n-224:n;return`<span class="ico ${b?'two':''}" style="--x:${i%8/7*100}%;--y:${Math.floor(i/8)/(b?10:27)*100}%"></span>`};
const TALES=Object.entries(BITS).flatMap(([id,l])=>l.map(([n,k,t,s,u,g])=>({id:+id,n,k,t,s,u,g}))),tale=n=>TALES.find(t=>t.n===n);
const src=t=>t.s?(t.u?`<a href="${t.u}" target="_blank" rel="noopener">${t.s}</a>`:t.s):'';
const star=n=>`<button class="round keep" data-keep="${n}" aria-label="Keep this story" aria-pressed="${UI.kept.includes(n)}">${S.star}</button>`;

/* ---------- Sky, trees and moon ---------- */
{let r=11;const R=()=>(r=r*16807%2147483647)/2147483647;
const tree=(x,y,h)=>{let l='',q='',w=h*.24,n=Math.max(4,h/9|0);for(let i=1;i<=n;i++){const Y=y-h+h*.92*i/n,W=w*i/n*(.85+R()*.3);l+=`L${(x-W).toFixed(1)} ${(Y+3).toFixed(1)}L${(x-W*.45).toFixed(1)} ${Y.toFixed(1)}`;q=`L${(x+W*.45).toFixed(1)} ${Y.toFixed(1)}L${(x+W).toFixed(1)} ${(Y+3).toFixed(1)}`+q}return`M${x} ${y-h}${l}L${x-2} ${y+30}L${x+2} ${y+30}${q}Z`};
const row=(y,a,b,g)=>{let d=`M0 ${y}`;for(let x=0;x<=1200;x+=50)d+=`L${x} ${y+4*Math.sin(x/70+y)}`;d+='V220H0Z';for(let x=-5;x<1210;x+=g*(.5+R()))d+=tree(Math.round(x),y+6,a+R()*(b-a));return d};
let s='';for(let i=0;i<120;i++){const x=R()*1200,y=R()*110,k=R();s+=k>.86?`<path class="tw" style="animation-delay:-${(R()*4).toFixed(1)}s" d="M${x} ${y-6}l1.200 4.800 4.800 1.200-4.800 1.200-1.200 4.800-1.200-4.800-4.800-1.200 4.800-1.200z"/>`:`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(.5+k*.7).toFixed(1)}"/>`}
$('#scene').innerHTML=`<svg viewBox="0 0 1200 150" preserveAspectRatio="xMidYMax slice"><g fill="var(--p)">${s}</g><path fill="color-mix(in srgb,var(--wood) 45%,var(--ink))" d="${row(128,28,62,17)}"/><g class="peek" fill="var(--p)"><ellipse cx="633" cy="121" rx="3" ry="2.200"/><ellipse cx="642" cy="121" rx="3" ry="2.200"/></g><path fill="var(--wood)" d="${row(142,16,46,24)}"/></svg>`}
// Low precision lunar phase (Meeus, main terms): good to a percent or two.
function realMoon(d=new Date()){const T=(d/864e5+2440587.5-2451545)/36525,q=Math.PI/180,D=297.8502+445267.1115*T,M=357.5291+35999.0503*T,m=134.9634+477198.8676*T,s=x=>Math.sin(x*q);
const e=D+6.289*s(m)-2.1*s(M)+1.274*s(2*D-m)+.658*s(2*D),lit=(1-Math.cos(e*q))/2,a=((e%360)+360)%360;
return{lit,wane:a>180,name:lit<.02?'new moon':lit>.98?'full moon':Math.abs(lit-.5)<.05?(a<180?'first quarter':'last quarter'):(a<180?'waxing ':'waning ')+(lit<.5?'crescent':'gibbous')}}
let moonReal=false,taps=0,tapT;
function drawMoon(){const m=moonReal?realMoon():{lit:Math.max(.05,main()/31),wane:false},f=m.lit,R=30,rx=Math.abs(R*(1-2*f)).toFixed(2);
let h='';for(let y=-27;y<30;y+=4.5)h+=`M${-Math.sqrt(900-y*y)+2} ${y}h${(5+9*Math.abs(Math.sin(y*3))).toFixed(1)}`;
$('#moon').innerHTML=`<svg viewBox="-36 -36 72 72"><circle r="31.500" fill="var(--ink)" stroke="var(--p)" stroke-width="1" stroke-opacity=".5"/><g transform="${m.wane?'scale(-1 1)':''}"><path class="lit" fill="var(--p)" d="M0 -30A30 30 0 0 1 0 30A${rx} 30 0 0 ${f<.5?0:1} 0 -30Z"/>${f>.55?`<g fill="var(--ink)" fill-opacity=".2"><circle cx="11" cy="-9" r="6"/><circle cx="14" cy="9" r="4"/><circle cx="3" cy="16" r="3"/></g>`:''}</g>${f>.97?`<path d="${h}" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.300"/>`:''}</svg><span id="hati"></span>`;
$('#moon').setAttribute('aria-label',moonText())}
const moonText=()=>{const m=realMoon();return moonReal?`The real moon now: ${m.name}, ${Math.round(m.lit*100)}% lit.`:main()>30?'Your moon is full. All 31 drawn.':main()?`Your moon: ${main()} of 31 drawn. It fills as you draw.`:'Your moon fills as you draw. Tap again for the real one.'};
$('#moon').onclick=async()=>{clearTimeout(tapT);tapT=setTimeout(()=>taps=0,1800);
if(++taps>=9){taps=0;$('#sky').classList.add('eaten');await wait(calm?0:1700);const isNew=!UI.secrets.includes('hati');setInk('blood');found('hati',isNew?'Hati caught the moon. Blood moon ink is yours.':'Hati caught the moon again.');await wait(1900);$('#sky').classList.remove('eaten');return}
moonReal=!moonReal;drawMoon();if(taps<4)toast(moonText());else if(taps===6)toast('Something is running behind it.')};

/* ---------- Ink colors ---------- */
const INKS=[['','Forest','#a9c0a2','#1b3425'],['bone','Bone','#d6cbb0','#2a2823'],['midnight','Midnight','#9fb8d0','#182a3f'],['blood','Blood moon','#dc9581','#431a1b','hati'],['aurora','Aurora','linear','#143a40','all']];
const unlocked=i=>!i[4]||(i[4]==='all'?UI.secrets.length>=9:UI.secrets.includes(i[4]));
function setInk(k){UI.ink=k;keepUI();applyInk()}
function applyInk(){const r=document.documentElement;UI.ink?r.dataset.ink=UI.ink:delete r.dataset.ink;$('meta[name=theme-color]').content=getComputedStyle(r).getPropertyValue('--ink').trim();paintBlock();$$('[data-ink-pick]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.inkPick===UI.ink))}

/* ---------- The big picture: three layers, swipe or tap ---------- */
const rough=id=>id in LINO&&!!LINO[id][0],layer=id=>UI.plate&&id in PLATES?'p':UI.lino&&rough(id)?'l':'c',isPlate=id=>layer(id)==='p',cap=(id,s)=>s===2&&layer(id)!=='c'?layer(id)==='p'?PLATES[id]:LINO[id][0]:ART[id-1][s];
const big=(id,step=2)=>`<div class="art " data-id="${id}" data-step="${step}"><div class="pr">${[...'abc'].map((k,i)=>`<img src="art/${id}${i===2?layer(id):k}.webp" alt="${i===step?`${D[id-1].t}, ${['basic shapes','outline','finished print'][i]}`:''}">`).join('')}${geoOn(id)}</div><div class="fx"></div><div class="grid"></div>${done.has(id)?'<div class="stamp">Drawn</div>':''}</div>`;
const STEPS=[[0,'1. Shapes'],[1,'2. Outline'],[2,'3. Finished']];
function setStep(root,s){const a=$('.art',root);s=Math.max(0,Math.min(2,s));a.dataset.step=s;a.classList.remove('pull');$('.brayer',a)?.remove();$('.fx',a).innerHTML='';
$$('img',a).forEach((im,i)=>im.alt=i===s?`${D[a.dataset.id-1].t}, step ${s+1}`:'');
$('.stamp',a)?.toggleAttribute('hidden',s<2);press('step',s,root);$('.cap',root).textContent=cap(a.dataset.id,s);}
// The same night as a woodcut, as a rougher lino cut or as an old scientific plate.
function look(v){UI.plate=v==='plate';UI.lino=v==='lino';keepUI();const a=$('#v-tonight .art'),y=scrollY,s=+a.dataset.step;tonight(cur);if(s<2)setStep($('#v-tonight'),2);scrollTo(0,y)}
let px=null;
document.addEventListener('pointerdown',e=>{const a=e.target.closest('.art');px=a&&{a,x:e.clientX,y:e.clientY}});
document.addEventListener('pointerup',e=>{if(!px)return;const{a,x,y}=px,dx=e.clientX-x,dy=e.clientY-y,root=a.closest('.desk,#v-tonight');px=null;
if(a.closest('.zoom'))return;
if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)*1.3)setStep(root,+a.dataset.step+(dx<0?1:-1));
else if(Math.abs(dx)<9&&Math.abs(dy)<9&&!e.target.closest('.stamp')){const b=a.getBoundingClientRect();let u=(e.clientX-b.left)/b.width*100;if(a.classList.contains('flip'))u=100-u;poke(a,+a.dataset.id,u,(e.clientY-b.top)/b.height*100)}});

/* ---------- Tonight ---------- */
let cur=1;const skipped=new Set();
const nextUp=()=>{const l=D.filter(d=>!done.has(d.id));let d=l.find(d=>!skipped.has(d.id));if(!d&&l.length){skipped.clear();d=l[0]}return d?d.id:0};
const actions=id=>done.has(id)?`${done.size<D.length?`<button class="btn go" data-do="next">Next drawing</button>`:`<button class="btn go" data-do="carve">All drawn. Go carve one</button>`}<button class="btn" data-do="desk">Draw it again</button><button class="btn" data-do="undo">Not drawn yet</button>`
:`<button class="btn go" data-do="desk">${ic('pen')}Start drawing${UI.timer?`, ${UI.mins} min`:''}</button><button class="btn" data-do="drew">I drew it</button><button class="btn" data-do="another">Show me another</button>`;
const geoBtn=(id,t=1)=>ON[id]&&!isPlate(id)?`<button class="tool" data-tog="geoon" aria-pressed="false" aria-label="Geometry">${S.geo}${t?'Geometry':''}</button>`:'';
// Tarot, science and alchemy first, then the rest.
const rank=t=>t.n>370?2:t.n>223&&t.n<310?1:0;
const LAY=['Flowing lines','Solid black','Over the edge'],words=d=>UI.short?d.q:d.x+`<span class="lay">${SCENE[d.id-1].map((t,i)=>`<span><b>${LAY[i]}.</b> ${t}</span>`).join('')}</span>`;
function tonight(id){cur=id;const d=D[id-1];
$('#v-tonight').innerHTML=`<div class="head"><button class="round" data-do="prev" aria-label="Previous drawing">${S.l}</button><div><p>${W[d.w][0]}, ${id<32?`night ${id} of 31`:'extra night'}</p><h2>${d.t}</h2></div><button class="round" data-do="fwd" aria-label="Following drawing">${S.r}</button></div>
${big(id)}<div style="margin-top:12px">${seg('step',STEPS,2)}</div>
${id in PLATES||rough(id)?`<div style="margin-top:8px">${seg('look',[['wood',id in LINO?'Flowing lines':'Woodcut'],...rough(id)?[['lino','Lino cut']]:[],...id in PLATES?[['plate','Old plate']]:[]],{c:'wood',l:'lino',p:'plate'}[layer(id)])}</div>`:''}
<p class="cap">${cap(id,2)}</p>${id in LINO?`<p class="from"><a href="${LINO[id][2]}" target="_blank" rel="noopener">${LINO[id][1]}</a></p>`:''}<div class="under tools">${geoBtn(id)}<button class="tool" data-tog="gridon" aria-pressed="false">${S.grid}Grid</button><button class="tool" data-tog="flip" aria-pressed="false">${S.flip}Flip</button></div>
${seg('short',[[false,'Full version'],[true,'Short version']],UI.short,'mini')}<p id="sayit">${words(d)}</p>
<div class="act">${actions(id)}</div>
${FITS[id]?`<h2 class="s">Geometry that fits</h2><div class="bones"><button data-do="redraw" aria-label="Draw it again, line by line">${geoSvg(FITS[id][0])}</button><div><h3>${GEO[FITS[id][0]].n}</h3><p>${[FITS[id][1],id>37||[5,8,15,27].includes(id)?GEO[FITS[id][0]].how:''].filter(Boolean).join(' ')}</p></div></div>`:''}
<h2 class="s">Stories to borrow</h2><p class="hintline">${BITS[id].length} for this one. Swipe through them.</p><div class="rail">${TALES.filter(t=>t.id===id).sort((a,b)=>rank(b)-rank(a)).map(t=>`<article class="tale"><div class="top">${spr(t.n)}${star(t.n)}</div><p><span class="k">${t.k}.</span> ${t.t}</p>${t.s?`<p class="src">${src(t)}</p>`:''}</article>`).join('')}</div>
<div class="work"><h3>Work it in</h3><ul>${WORK[id].map(w=>`<li>${w}</li>`).join('')}</ul></div>
<h2 class="s">Your page</h2><div class="page" id="page"></div>
<h2 class="s">More to look at</h2><a class="btn" style="width:100%;text-decoration:none" href="https://commons.wikimedia.org/w/index.php?title=Special:MediaSearch&amp;type=image&amp;search=${encodeURIComponent(FIND[id-1])}" target="_blank" rel="noopener">Photos and old prints</a>`;
page()}
function page(){const p=pages[cur],e=$('#page');if(!e)return;
e.innerHTML=p?`<div class="pr tint photo ${UI.raw?'raw':''}"><img src="${p}" alt="Your drawing for night ${cur}"></div>${seg('raw',[[false,'Match the ink'],[true,'As it is']],UI.raw)}<div class="row"><label class="tool"><input type="file" accept="image/*" data-photo>Change photo</label><button class="tool" data-do="unphoto">Remove</button></div>`
:`<label class="drop"><input type="file" accept="image/*" data-photo>${ic('cam')}<b>Add a photo of your drawing</b><span>It goes up on your wall.${window.backedUp?.()?'':' Sign in under More to back it up.'}</span></label>`}
async function addPhoto(f){try{const u=URL.createObjectURL(f),im=new Image;im.src=u;await im.decode();const k=Math.min(1,1100/Math.max(im.naturalWidth,im.naturalHeight)),c=document.createElement('canvas');c.width=im.naturalWidth*k;c.height=im.naturalHeight*k;c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);
const s=c.toDataURL('image/jpeg',.84);pages[cur]=s;page();try{await store('readwrite',o=>o.put(s,cur));onPhoto(cur);if(!done.has(cur))finish(cur);else toast('It’s up on your wall.')}catch(e){toast("I couldn't save that photo on this phone.")}}catch(e){toast("I couldn't open that picture. Try a JPEG or a screenshot.")}}
const CHEER=['One more in the dark.','The forest approves.','Good. Date it and keep it.','Odin gave an eye for less.','Ink on paper. That’s the whole trick.','The ravens will hear of this.'];
async function finish(id){done.add(id);save('ink-nights',[...done]);skipped.delete(id);
if($('#desk').open)closeDesk();go('tonight',id);const a=$('#v-tonight .art');scrollTo({top:Math.max(0,a.getBoundingClientRect().top+scrollY-70),behavior:calm?'auto':'smooth'});
if(!calm){$('.pr',a).insertAdjacentHTML('beforeend','<div class="brayer"></div>');a.classList.add('pull');$('.stamp',a).classList.add('new')}
moonReal=false;drawMoon();await wait(calm?0:1800);$('.brayer',a)?.remove();a.classList.remove('pull');
toast(id<32&&main()===31?'All 31. Your moon is full.':[7,14,21,28].includes(done.size)?`${done.size} drawings. That’s a whole week’s worth.`:pick(CHEER))}

/* ---------- Prints wall ---------- */
const groups=()=>W.map((w,i)=>D.filter(d=>d.w===i));
function wall(){$('#v-prints').innerHTML=`${seg('wall',[['go','As I go'],['all','All prints'],['mine','My pages']],UI.wall)}
${UI.wall==='mine'?'':`<div style="margin-top:8px">${seg('wlook',[['wood','Woodcuts'],['plate','Old plates']],UI.plate?'plate':'wood')}</div>`}
${groups().map((l,i)=>`<section class="chap"><div class="top"><h2>${W[i][0]}</h2><span>${l.filter(d=>done.has(d.id)).length} of ${l.length}</span></div><details class="how"><summary>The technique</summary>${SW[i]}</details><div class="wall">${l.map(tile).join('')}<p class="goal">${W[i][1]}</p></div></section>`).join('')}`}
function tile(d){const on=done.has(d.id),mine=UI.wall==='mine'&&pages[d.id],full=UI.wall==='all'||(UI.wall==='go'&&on);
return`<a class="tile ${on?'on':''}" href="#night-${d.id}"><div class="pr ${mine?`tint photo ${UI.raw?'raw':''}`:full?'':'tint line'}"><img src="${mine||`t/${d.id}${full?(isPlate(d.id)?'p':'c'):'b'}.webp`}" loading="lazy" alt="">${on?`<i>${S.check}</i>`:''}</div>${d.id}. ${d.t}${on?'<span style="position:absolute;clip-path:inset(50%)">, drawn</span>':''}</a>`}

/* ---------- Stories ---------- */
const KIND={tarot:['Tarot'],science:['Old science'],alchemy:['Alchemy','Zodiac','Night sky','Magic'],geo:['Geometry'],norse:['Norse','Viking Age','Runes','Gotland','Bronze Age'],nature:['Nature','Deep time','Night sky','Science','Math'],sweden:['Swedish','Sweden','Finland','Nordic','Norway','Close to home'],world:['Egypt','Japan','Greece','Aztec','Irish','Mexico','The name','Shared charm','Many places','Turkey','Carthage','Pacific Northwest','Medieval','England','Italy','New Zealand','Malta','Bible'],lore:['Folklore','Myth check','Craft','Puzzle','Tattoo','Words','Everyday','Birch bark']};
const FILT=[['all','All'],['science','Old science'],['alchemy','Alchemy and sky'],['tarot','Tarot'],['geo','Geometry'],['norse','Norse'],['nature','Nature and science'],['sweden','The North'],['world','Elsewhere'],['lore','Lore and craft'],['kept','Kept']];
let filt='all',dealt=null;
const BACK=(()=>{let s='';for(let a=0;a<360;a+=7.5)s+=`<path d="M150 182L${(150+190*Math.cos(a*Math.PI/180)).toFixed(1)} ${(182+230*Math.sin(a*Math.PI/180)).toFixed(1)}" stroke-width="${a%15?1:2.4}"/>`;let l='';for(let i=0;i<8;i++){const y=60+i*34;l+=`<path d="M24 ${y}q14-12 14-26q-15 6-14 26zM276 ${y}q-14-12-14-26q15 6 14 26z"/>`}
return`<svg viewBox="0 0 300 364" aria-hidden="true"><g stroke="var(--p)" stroke-opacity=".75">${s}</g><circle cx="150" cy="182" r="92" fill="var(--ink)"/><g transform="translate(150 182) scale(.86)" fill="none" stroke="var(--p)" stroke-width="1.300">${GEO.flower.p.map(d=>`<path d="${d}"/>`).join('')}</g><rect x="0" y="0" width="300" height="364" fill="none" stroke="var(--p)" stroke-width="5"/><rect x="5" y="30" width="38" height="304" fill="var(--ink)"/><rect x="257" y="30" width="38" height="304" fill="var(--ink)"/><g fill="var(--p)">${l}<path d="M84 182Q150 118 216 182Q150 246 84 182Z"/></g><circle cx="150" cy="182" r="29" fill="var(--ink)"/><path d="M158 162a20 20 0 1 0 12 26a17 17 0 0 1-12-26z" fill="var(--p)"/><g fill="var(--ink)"><rect x="66" y="318" width="168" height="34"/></g><text x="150" y="342" text-anchor="middle" fill="var(--p)" font-family="Almendra" font-weight="700" font-size="22">Tap to turn</text></svg>`})();
const face=t=>`${spr(t.n)}<span class="k">${t.k}</span><span class="t">${t.t}</span>`;
function stories(){$('#v-stories').innerHTML=`<div class="deck"><button class="card" data-do="deal" aria-label="Turn over a story card"><span class="face b">${BACK}</span><span class="face f" aria-live="polite"></span></button></div><div id="dealt" class="row" style="justify-content:center;min-height:50px"></div>
<h2 class="s">All the stories</h2><div class="chips">${FILT.map(([k,l])=>`<button class="tool" data-filt="${k}" aria-pressed="${k===filt}">${l}</button>`).join('')}</div><div class="list" id="list"></div>`;dealt=null;list()}
function list(){const l=TALES.filter(t=>filt==='all'||(filt==='kept'?UI.kept.includes(t.n):KIND[filt].includes(t.k)));
$('#list').innerHTML=l.length?l.map(t=>`<article class="item">${spr(t.n)}<div><p><span class="k">${t.k}.</span> ${t.t}</p><p class="src"><a href="#night-${t.id}">${t.id}. ${D[t.id-1].t}</a>${t.s?`<br>${src(t)}`:''}</p></div>${star(t.n)}</article>`).join(''):'<p>Nothing kept yet. Tap the star on any story and it waits here.</p>'}
async function deal(){const c=$('.deck .card');if(c.classList.contains('up')){c.classList.remove('up');await wait(calm?0:420)}
let t;do t=pick(TALES);while(t===dealt);dealt=t;$('.f',c).innerHTML=face(t);c.classList.add('up');
$('#dealt').innerHTML=`<a class="btn" style="text-decoration:none" href="#night-${t.id}">Draw it: ${D[t.id-1].t}</a>${star(t.n)}`}

/* ---------- Carving block ---------- */
const N=1000;let boneAt=0;const BONES=['','seed','flower','vesica','hexa','octa','nona','golden'],boneTxt=()=>`Geometry: ${boneAt?GEO[BONES[boneAt]].n:'off'}`;
let strokes=load('ink-nights-block',[]),undoAll=null,tool='u',fold=1,ghost=false,live=null,base;
const FOLDS=[[1,'Free'],[2,'Mirror'],[6,'Six'],[8,'Eight'],[9,'Nine']],TOOLS=[['v','Fine'],['u','Wide'],['c','Clear out']],WID={v:7,u:18,c:46};
const col=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
function carve(){$('#v-carve').innerHTML=`<p>Drag to cut into the block. What you cut away stays light, and what you leave prints dark, same as real lino.</p>
<div class="block" id="block"><canvas width="${N}" height="${N}" id="cb" role="img" aria-label="Carving block. Drag to carve."></canvas><canvas width="${N}" height="${N}" id="cl" aria-hidden="true"></canvas><div class="ghost" ${ghost?'':'hidden'}><img src="art/${cur}b.webp" alt=""></div><div id="bones">${boneAt?geoSvg(BONES[boneAt]):''}</div><div id="hint" ${strokes.length?'style="opacity:0"':''}>${ic('gouge')}<span>Drag to carve</span></div></div>
<div class="lab"><b>Gouge</b>${seg('tool',TOOLS,tool)}</div><div class="lab"><b>Symmetry</b>${seg('fold',FOLDS,fold)}</div>
<div class="row"><button class="tool" data-do="undoCut">Undo</button><button class="tool" data-do="fresh">New block</button><button class="tool" data-do="ghost" aria-pressed="${ghost}">Guide: ${D[cur-1].t}</button><button class="tool" data-do="bones">${boneTxt()}</button></div>
<button class="btn go" style="width:100%;margin-top:16px;min-height:58px;font-size:19px" data-do="pull">Pull a print</button><div id="pulled" class="row" style="margin-top:12px"></div>
<p style="margin-top:14px">Watch the print turn over: it comes out as a mirror image. That is why night 31 asks you to trace your drawing in reverse.</p>`;
base=$('#cb').getContext('2d');paintBlock();const c=$('#block');
const at=e=>{const b=c.getBoundingClientRect();return[Math.round((e.clientX-b.left)/b.width*N),Math.round((e.clientY-b.top)/b.height*N)]};
c.onpointerdown=e=>{if($('.sheet',c)){putAway();return}if(live)return;c.setPointerCapture(e.pointerId);live={id:e.pointerId,t:tool,f:fold,p:[at(e)]};$('#hint').style.opacity=0;liveDraw()};
c.onpointermove=e=>{if(!live||e.pointerId!==live.id)return;for(const v of e.getCoalescedEvents?.().length?e.getCoalescedEvents():[e]){const q=at(v),l=live.p.at(-1);if(Math.hypot(q[0]-l[0],q[1]-l[1])>5)live.p.push(q)}liveDraw()};
c.onpointerup=c.onpointercancel=e=>{if(!live||e.pointerId!==live.id)return;const s={t:live.t,f:live.f,p:live.p};live=null;$('#cl').getContext('2d').clearRect(0,0,N,N);strokes.push(s);undoAll=null;cut(base,s,strokes.length);save('ink-nights-block',strokes)}}
// A gouge mark: narrow where the blade goes in and comes out, slightly uneven in between.
function cut(g,s,seed=1,color=col('--p')){const p=s.p,n=p.length,w=WID[s.t];let q=seed*7919%2147483647||1;const rnd=()=>(q=q*16807%2147483647)/2147483647;
const L=[],R=[];if(n>1){let len=[0];for(let i=1;i<n;i++)len[i]=len[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);const T=len[n-1],ramp=Math.min(T/2,w*3.2)||1;
for(let i=0;i<n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/h,ny=(b[0]-a[0])/h,k=Math.min(1,len[i]/ramp,(T-len[i])/ramp),r=w/2*Math.sin(k*Math.PI/2),j=()=>r*(1+(rnd()-.5)*.22);const x=j(),y=j();L.push([p[i][0]+nx*x,p[i][1]+ny*x]);R.unshift([p[i][0]-nx*y,p[i][1]-ny*y])}}
g.fillStyle=color;const shape=()=>{g.beginPath();if(n<2)g.ellipse(p[0][0],p[0][1],w*.75,w*.32,-.6,0,7);else{const o=[...L,...R];g.moveTo(...o[0]);for(let i=1;i<o.length;i++){const a=o[i-1],b=o[i];g.quadraticCurveTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)}g.closePath()}g.fill()};
const H=N/2,turns=s.f<3?1:s.f;for(let i=0;i<turns;i++)for(const m of s.f===1?[1]:[1,-1]){g.save();g.translate(H,H);g.rotate(i*2*Math.PI/turns);g.scale(m,1);g.translate(-H,-H);shape();g.restore()}}
function liveDraw(){const g=$('#cl').getContext('2d');g.clearRect(0,0,N,N);cut(g,live,strokes.length+1)}
function paintBlock(){if(!base||!$('#cb'))return;base=$('#cb').getContext('2d');base.fillStyle=col('--ink');base.fillRect(0,0,N,N);strokes.forEach((s,i)=>cut(base,s,i+1))}
const putAway=()=>{$('.sheet')?.remove();$('#pulled').innerHTML=''};
let sheetCanvas;
async function pull(){if($('.sheet')){putAway();return}if(!strokes.length){toast('Carve something first. One line counts.');return}
const c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d');g.translate(N,0);g.scale(-1,1);g.drawImage($('#cb'),0,0);g.setTransform(1,0,0,1,0,0);
g.fillStyle=col('--p');for(let i=0;i<650;i++){g.globalAlpha=.25+Math.random()*.5;g.beginPath();g.arc(Math.random()*N,Math.random()*N,Math.random()*1.9,0,7);g.fill()}g.globalAlpha=1;g.strokeStyle=col('--p');g.lineWidth=34;g.strokeRect(0,0,N,N);
g.lineWidth=5;for(let i=0;i<150;i++){const t=Math.random()*N,o=17+Math.random()*7,e=i%4;g.beginPath();e<2?(g.moveTo(t,e?N-o:o),g.lineTo(t+30,e?N-o:o)):(g.moveTo(e>2?N-o:o,t),g.lineTo(e>2?N-o:o,t+30));g.stroke()}
sheetCanvas=c;const s=document.createElement('div');s.className='sheet';s.innerHTML='<div class="blank"><div class="baren"></div></div>';s.append(c);$('#block').append(s);$('#block').scrollIntoView({block:'center',behavior:calm?'auto':'smooth'});
await wait(calm?0:1850);s.classList.add('turn');await wait(calm?0:900);if($('.sheet')===s)$('#pulled').innerHTML='<button class="btn" data-do="savePrint">Save the print</button><button class="btn" data-do="putAway">Back to the block</button>'}
function savePrint(){sheetCanvas.toBlob(async b=>{const f=new File([b],'my-print.png',{type:'image/png'});try{if(navigator.canShare?.({files:[f]}))return await navigator.share({files:[f]})}catch(e){if(e.name==='AbortError')return}
const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3)})}

/* ---------- Drawing desk: big picture and a candle ---------- */
let endAt=0,left=0,tick,lock,ideaAt=0;
if(!UI.mins){UI.mins=15;UI.timer=false}
const total=()=>UI.timer?UI.mins*60:0;
// Changing the time while it burns adds or removes minutes, it doesn't start over.
function setMins(d){const was=UI.mins;UI.timer=true;UI.mins=Math.max(1,Math.min(120,d>0?(was<5?was+1:was-was%5+5):(was<=5?was-1:was-(was%5||5))));keepUI();const s=endAt?(endAt-Date.now())/1000:left;
if(endAt||left)left=Math.max(5,s+(UI.mins-was)*60);else left=total();if(endAt)endAt=Date.now()+left*1000;else if(!$('#desk').dataset.paused)light(left);burn()}
const mmss=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;
function openDesk(){const d=D[cur-1];$('#desk').innerHTML=`<div class="desk"><div class="row" style="flex-wrap:nowrap"><button class="round" data-do="closeDesk" aria-label="Close">${S.x}</button><h2>${d.t}</h2><span class="round"></span></div>
<div class="stage">${big(cur,0)}</div>${seg('step',STEPS,0)}<div class="under" style="margin:0"><p class="cap">${cap(cur,0)}</p>${geoBtn(cur,0)}<button class="tool" data-tog="gridon" aria-pressed="false" aria-label="Grid">${S.grid}</button><button class="tool" data-tog="flip" aria-pressed="false" aria-label="Flip">${S.flip}</button><button class="tool" data-tog="zoom" aria-pressed="false" aria-label="Zoom in">${S.zoom}</button><button class="tool" data-do="idea" aria-label="Give me an idea">${S.idea}</button></div>
<div class="burn"><button data-do="candle" aria-label="Pause or light the candle"><svg viewBox="0 0 58 104"><path d="M8 96h42l-6 7H14z" fill="var(--p)"/><rect id="wax" x="18" width="22" fill="var(--p)"/><g id="fl"><path d="M29 0v-6" stroke="var(--bone)" stroke-width="2"/><path class="flame" d="M29-4c-8-6-6-12 0-22c6 10 8 16 0 22z" fill="var(--bone)"/></g></svg></button><div class="r"><b id="clock" role="timer"></b><div class="step"><button class="round" data-do="less" aria-label="Less time">${S.minus}</button><b id="mins"></b><button class="round" data-do="more" aria-label="More time">${S.plus}</button><button class="tool" data-do="timer" id="tmr"></button></div></div></div>
<button class="btn go" data-do="drew">I drew it</button></div>`;$('.stamp',$('#desk'))?.remove();
$('#desk').showModal();document.documentElement.style.overflow='hidden';light(total());try{navigator.wakeLock?.request('screen').then(l=>{lock=l;if(!$('#desk').open)l.release()},()=>{})}catch(e){}}
function light(s){delete $('#desk').dataset.paused;left=s;endAt=s?Date.now()+s*1000:0;clearInterval(tick);tick=setInterval(burn,500);burn()}
function burn(){const s=endAt?Math.max(0,(endAt-Date.now())/1000):left,t=total();if(!$('#wax'))return;const h=t?8+44*Math.min(1,s/t):52;$('#mins').textContent=`${UI.mins} min`;$('#mins').style.opacity=t?1:.45;$('#tmr').textContent=t?'No timer':'Use timer';$('#wax').setAttribute('y',96-h);$('#wax').setAttribute('height',h);$('#fl').setAttribute('transform',`translate(0 ${96-h})`);
$('.burn').classList.toggle('off',!!t&&!endAt);$('#clock').textContent=!t?'Take as long as you like':endAt?`${mmss(s)} of candle left`:s?`Paused at ${mmss(s)}. Tap the candle to light it.`:'The candle is out. Stop here, or keep going.';
if(endAt&&s<=0){endAt=0;left=0;toast('The candle is out. That counts as a night.')}}
function closeDesk(){clearInterval(tick);lock?.release?.();lock=null;document.body.append($('#toast'));$('#desk').close();document.documentElement.style.overflow='';const a=$('#v-tonight .act');if(a)a.innerHTML=actions(cur)}
$('#desk').addEventListener('cancel',e=>{e.preventDefault();closeDesk()});
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&$('#desk').open)navigator.wakeLock?.request('screen').then(l=>lock=l,()=>{})});

/* ---------- Nine hidden things ---------- */
const SECRETS=[['hati','Hati caught the moon','Nine nights on the tree, nine quick taps for the wolf who wants the moon.',1],['spores','Spores in the dark','Something in the grass would like to spread.',4],['eye','It blinked','It has been watching you. Poke it.',5],['fox','Fox fires','Wake the sleeper and look at the sky.',13],['cat','Not looking away','Someone at the window only pretends to have their back turned.',15],['candle','Lights out','One of the prints can be blown out.',19],['skull','Ymir’s sky','The sky was made from one of these. Look into it.',21],['squirrel','Ratatoskr','The worst gossip in nine worlds lives in a tree.',27],['wolf','He looked back','Do not stare at the one in the frame.',28]];
function found(k,msg){const fresh=!UI.secrets.includes(k);if(fresh){UI.secrets.push(k);keepUI()}
if(fresh&&UI.secrets.length>=9){toast('All nine found. Aurora ink is yours.',5200);setInk('aurora')}else toast(fresh?`${msg} ${UI.secrets.length} of 9 hidden things found.`:msg,fresh?4200:2600)}
const GOSSIP=['“Tell the eagle his nest smells like wet troll.”','“Tell the dragon even moss has a better personality.”','“The eagle says you chew like a goat. I’m only the messenger.”','“The dragon says your wings are mostly fluff.”','“You didn’t hear this from me, but the raven draws better than both of you.”'];
const near=(x,y,a,b,r)=>Math.hypot(x-a,y-b)<r,vb=s=>`<svg viewBox="0 0 100 100">${s}</svg>`;
let fxT;
function poke(a,id,x,y){if(a.dataset.step!=='2'||layer(id)!=='c')return;const f=$('.fx',a),show=(h,ms)=>{clearTimeout(fxT);f.innerHTML=h;fxT=setTimeout(()=>f.innerHTML='',ms)};
if(id===4&&y>15&&y<75){let s='';for(let i=0;i<34;i++){const c=pick([[25,54,19],[39,36,17],[69,46,19],[52,64,16]]);s+=`<circle class="spore" cx="${c[0]+(Math.random()-.5)*2*c[2]}" cy="${c[1]+Math.random()*9}" r="${.35+Math.random()*.8}" fill="var(--bone)" style="--dx:${(Math.random()-.5)*34}px;--dy:${-30-Math.random()*50}px;animation-delay:${Math.random()}s"/>`}show(vb(s),4600);found('spores','Off they go.')}
else if(id===5&&near(x,y,50,64,14)){show(vb('<g class="lid"><path d="M39.500 64Q50 54 60.500 64Q50 74 39.500 64Z" fill="var(--p)" stroke="var(--ink)" stroke-width=".8"/><path d="M40 64.500Q50 72 60 64.500M44 67.500l-1 2M48 69l-.4 2.200M52 69l.4 2.200M56 67.500l1 2" fill="none" stroke="var(--ink)" stroke-width=".9"/></g>'),1600);found('eye','It blinked.')}
else if(id===13&&y>18){show('<div class="lights"></div>',7000);found('fox','Fox fires.')}
else if(id===15&&near(x,y,65,58,18)){show(vb('<g class="open" fill="var(--p)"><ellipse cx="62.700" cy="47.500" rx="1.300" ry="1.100"/><ellipse cx="66.900" cy="47.500" rx="1.300" ry="1.100"/><path d="M62.700 46.500v2M66.900 46.500v2" stroke="var(--ink)" stroke-width=".5"/></g>'),5000);found('cat','The cat was watching all along.')}
else if(id===19){if($('.dark',f)){f.innerHTML='';toast('Lit again.');return}clearTimeout(fxT);f.innerHTML=`<div class="dark"></div>${vb('<ellipse cx="50" cy="38" rx="8" ry="14" fill="var(--ink)"/><path d="M50 51v-3" stroke="var(--p)" stroke-width=".7"/><circle cx="50" cy="47.800" r=".7" fill="#e8784f"/>')}`;found('candle','Out. Tap to light it again.')}
else if(id===21&&(near(x,y,37.5,49,11)||near(x,y,62.5,49,11))){let s='';for(const c of[37.5,62.5])for(let i=0;i<9;i++){const u=c+(Math.random()-.5)*11,v=49+(Math.random()-.5)*11,r=i?.3+Math.random()*.9:2.6;s+=`<path d="M${u} ${v-r*1.6}L${u+r*.3} ${v-r*.3}L${u+r*1.6} ${v}L${u+r*.3} ${v+r*.3}L${u} ${v+r*1.6}L${u-r*.3} ${v+r*.3}L${u-r*1.6} ${v}L${u-r*.3} ${v-r*.3}Z"/>`}show(vb(`<g class="glow" fill="var(--bone)">${s}</g>`),5000);found('skull','There’s a whole sky in there.')}
else if(id===27&&x>28&&x<72){show('<span class="sq"><i></i></span>',4600);found('squirrel',pick(GOSSIP))}
else if(id===28&&y>25){show(`<div class="dark" style="opacity:1;background:color-mix(in srgb,var(--ink) 66%,transparent);animation:fade 4.5s both"></div>${vb('<g class="open" fill="var(--bone)" style="filter:drop-shadow(0 0 2px var(--p))"><path d="M30 46Q34 42 38.500 45Q34 49 30 46Z"/><path d="M45 45.500Q50 41 57 44.500Q51 49.500 45 45.500Z"/></g>')}`,4600);found('wolf','He looked back.')}}

/* ---------- More ---------- */
const fold2=(t,h)=>`<details class="fold"><summary>${t}</summary><div>${h}</div></details>`;
function more(){const c=UI.secrets.length;$('#v-more').innerHTML=`<h2 class="s" style="margin-top:8px">Ink color</h2><div class="inks">${INKS.map(i=>{const u=unlocked(i);return`<button data-ink-pick="${i[0]}" ${u?'':'data-locked="1"'} aria-pressed="${UI.ink===i[0]}"><i style="--a:${i[2]==='linear'?'#93d9b8':i[2]};--b:${i[3]};${i[2]==='linear'&&u?'background:linear-gradient(115deg,#9af0b4,#a9b4ee 50%,#143a40 50.500%)':''}${u?'':'filter:grayscale(1) brightness(.6)'}">${u?'':'?'}</i>${u?i[1]:'Hidden'}</button>`}).join('')}</div>
<div id="backup"></div>
<h2 class="s">Nine hidden things</h2><p style="margin-bottom:14px">${c>8?'You found them all.':`${c?`${c} found so far.`:'None found yet.'} Most of them are inside the finished prints, so touch things.`}</p><ul class="secrets">${SECRETS.map(([k,n,h,id])=>UI.secrets.includes(k)?`<li><div class="pr"><img src="t/${id}c.webp" alt=""></div><p><b class="k">${n}</b><br>${k==='hati'?'The moon at the top of the page':`Night ${id}, ${D[id-1].t}`}</p></li>`:`<li><div class="pr no">?</div><p>${h}</p></li>`).join('')}</ul>
<h2 class="s">The rest</h2>
${fold2('How it works','<ul><li>One drawing a night, never a page of small ones. Three or four nights a week is plenty.</li><li>If it grows, let it. Finish it the next night, or the one after that.</li><li><b>Flowing lines, Solid black</b> and <b>Over the edge</b> are ideas for making it yours. Use one, all or none.</li><li>Skip as many days as you want. Nothing is dated, so the next drawing waits for you.</li><li>Stuck on a blank page? Copy step 1. That already counts as starting.</li><li>Tired? The short version is the same drawing with less in it.</li><li>Not in the mood for a prompt? Tap Show me another. It stays on the list.</li><li>The finished prints show where to aim, not what to match. Skip the black background if you like.</li><li>Date every page and keep the bad ones.</li></ul>')}
${fold2('What you need','<ul><li>An A5 sketchbook, any smooth paper.</li><li>A 0.3 and a 0.8 fineliner.</li><li>A black brush pen for solid areas.</li><li>A pencil for loose layout. No carving tools yet.</li></ul>')}
${fold2('The tools','<ul><li><b>Geometry</b> shows up on the few nights that are built on circles, so you can see which ones.</li><li><b>Lino cut</b> shows some nights with fewer, rougher cuts, the way you’d carve them later.</li><li><b>Old plate</b> shows some nights as a scientific plate, drawn with thin lines and dots.</li><li><b>Grid</b> splits the picture in thirds. Draw the same light lines on your page and copy one square at a time.</li><li><b>Flip</b> mirrors the picture. Mistakes jump out in a mirror, and prints come out reversed anyway.</li><li><b>Swipe</b> the picture to move between shapes, outline and finished.</li><li><b>The candle</b> is your timer. Set it with plus and minus on the drawing screen, from 1 minute to 2 hours. Tap the candle to pause.</li><li><b>The lamp</b> gives you an idea to work in.</li><li><b>The moon</b> at the top fills as you draw. Tap it for the real one.</li></ul>')}
${fold2('About the stories','<p>Linked names go to a page that backs up the fact. Old texts such as the Prose Edda are named without a link. Facts with no source are widely known but were not looked up one by one.</p>')}
${fold2('After night 31','<p>You’ll have one finished design, already in solid black and white and already mirrored. There are 25 extra nights after that if you want them: The cabinet, Sacred geometry, Tarot, and Flame and root. This is also the point to buy a lino kit: a small soft block, a V gouge, a U gouge, a roller, and black block ink.</p>')}`;window.paintBackup?.()}

/* ---------- Getting around ---------- */
const TABS=[['tonight','Tonight','moon','31 nights<br>of ink'],['prints','Prints','wall','The wall'],['stories','Stories','book','Stories<br>to borrow'],['carve','Carve','gouge','The block'],['more','More','key','Odds<br>and ends']];
$('#tabs').innerHTML=TABS.map(t=>`<a href="#${t[0]}">${ic(t[2])}${t[1]}</a>`).join('');
let view='',pos={};
const go=(v,id)=>{const h=v==='tonight'&&id?`night-${id}`:v;if(location.hash.slice(1)!==h)history.pushState(null,'','#'+h);show()};
function show(){let h=location.hash.slice(1),id=+(h.match(/^night-(\d+)$/)||[])[1];if(id>=1&&id<=D.length)h='tonight';else id=0;const t=TABS.find(t=>t[0]===h)||TABS[0];
if($('#desk').open)closeDesk();if(view)pos[view]=scrollY;const same=view===t[0];view=t[0];
TABS.forEach(x=>$('#v-'+x[0]).hidden=x!==t);$$('#tabs a').forEach((a,i)=>TABS[i]===t?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));$('#title').innerHTML=t[3];
({tonight:()=>tonight(id||nextUp()||D.length),prints:wall,stories,carve,more})[view]();scrollTo(0,view==='prints'&&!same?pos.prints||0:0)}
addEventListener('popstate',show);addEventListener('hashchange',show);
const hop=k=>{location.replace(`#night-${(cur-1+k+D.length)%D.length+1}`)};
const DO={prev:()=>hop(-1),fwd:()=>hop(1),desk:openDesk,closeDesk,carve:()=>go('carve'),drew:()=>finish(cur),
undo(){done.delete(cur);save('ink-nights',[...done]);drawMoon();tonight(cur)},next(){go('tonight',nextUp())},
another(){skipped.add(cur);let n=nextUp();if(n===cur)n=D.find(d=>!done.has(d.id)&&d.id!==cur)?.id||cur;go('tonight',n)},
deal,pull,savePrint,putAway,candle(){if(!UI.timer)return;if(endAt){left=(endAt-Date.now())/1000;endAt=0;$('#desk').dataset.paused=1;burn()}else light(left||total())},
less:()=>setMins(-1),more:()=>setMins(1),timer(){UI.timer=!UI.timer;keepUI();light(total())},
idea(){const w=WORK[cur];toast(w[ideaAt++%w.length],5500)},
undoCut(){if($('.sheet'))putAway();if(undoAll){strokes=undoAll;undoAll=null}else strokes.pop();paintBlock();save('ink-nights-block',strokes);$('#hint').style.opacity=strokes.length?0:1},
fresh(){if(!strokes.length)return;putAway();undoAll=strokes;strokes=[];paintBlock();save('ink-nights-block',strokes);$('#hint').style.opacity=1;toast('Fresh block. Undo brings the old one back.')},
redraw(){const s=$('.bones .gfig');s.classList.remove('go');void s.getBoundingClientRect();s.classList.add('go')},
bones(){boneAt=(boneAt+1)%BONES.length;$('#bones').innerHTML=boneAt?geoSvg(BONES[boneAt]):'';$('[data-do=bones]').textContent=boneTxt()},
ghost(){ghost=!ghost;$('.ghost').hidden=!ghost;$('[data-do=ghost]').setAttribute('aria-pressed',ghost)},
async unphoto(){const n=cur;delete pages[n];page();onPhoto(n);try{await store('readwrite',o=>o.delete(n))}catch(e){}}};
const SEG={look,wlook(v){UI.plate=v==='plate';keepUI();const y=scrollY;wall();scrollTo(0,y)},step:(v,b)=>setStep(b.closest('.desk,#v-tonight'),+v),short(v){UI.short=v==='true';keepUI();$('#sayit').innerHTML=words(D[cur-1])},wall(v){UI.wall=v;keepUI();const y=scrollY;wall();scrollTo(0,y);if(v==='mine'&&!Object.keys(pages).length)toast('Add a photo on any night and it hangs here.')},raw(v){UI.raw=v==='true';keepUI();page()},tool:v=>tool=v,fold:v=>fold=+v};
document.addEventListener('click',e=>{let b;const t=e.target;
if(b=t.closest('[data-seg]')){press(b.dataset.seg,b.dataset.v,b.closest('.seg'));SEG[b.dataset.seg](b.dataset.v,b)}
else if(b=t.closest('[data-tog]')){const k=b.dataset.tog,r=b.closest('.desk,#v-tonight'),on=(k==='zoom'?$('.stage',r):$('.art',r)).classList.toggle(k);b.setAttribute('aria-pressed',on);if(k==='zoom'&&on){const s=$('.stage',r);s.scrollTo(s.clientWidth*.6,s.clientWidth*.6)}}
else if(b=t.closest('[data-keep]')){const n=+b.dataset.keep,i=UI.kept.indexOf(n);i<0?UI.kept.push(n):UI.kept.splice(i,1);keepUI();$$(`[data-keep="${n}"]`).forEach(x=>x.setAttribute('aria-pressed',i<0));if(i<0)toast('Kept. Find it under Stories.')}
else if(b=t.closest('[data-filt]')){filt=b.dataset.filt;$$('[data-filt]').forEach(x=>x.setAttribute('aria-pressed',x===b));list()}
else if(b=t.closest('[data-ink-pick]')){if(b.dataset.locked)toast(b.dataset.inkPick==='blood'?'A wolf has this one.':'Find all nine hidden things for this one.');else setInk(b.dataset.inkPick)}
else if(b=t.closest('[data-do]'))DO[b.dataset.do]()});
document.addEventListener('change',e=>{if(e.target.matches('[data-photo]')&&e.target.files[0])addPhoto(e.target.files[0])});
document.addEventListener('keydown',e=>{if(view!=='tonight'||e.target.matches('input')||!/^Arrow(Left|Right)$/.test(e.key))return;const r=$('#desk').open?$('.desk'):$('#v-tonight');setStep(r,+$('.art',r).dataset.step+(e.key==='ArrowRight'?1:-1))});

history.scrollRestoration='manual';
applyInk();drawMoon();show();const photosReady=loadPages().then(()=>{if(view==='tonight')page();else if(view==='prints')wall()});
navigator.storage?.persist?.();
if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js');
