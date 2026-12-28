'use strict';
/* Backup to Supabase. The phone stays the main copy: everything is saved here first,
   then sent when there is a connection. Every item carries the time it changed and the newest one wins.
   The key below is the public one, made to be seen. The database only lets you reach your own rows and photos. */
const CLOUD='https://ztnnmpnphedmpvwdqkya.supabase.co',PUBKEY='sb_publishable_fRAmRHgwtgIB3_TFr-KrXw_RD0Fa-XS';
const M=Object.assign({t:{},dirty:{},path:{},old:[],since:null,uid:null,at:0},load('ink-nights-sync',{}));
const keepM=()=>{try{localStorage.setItem('ink-nights-sync',JSON.stringify(M))}catch(e){}};
let cloud=null,me=null,state='',busy=false,again=false,soon,cloudReady=false;

// Everything worth keeping, as a flat list of small items.
function flat(){const o={};for(let i=1;i<=D.length;i++)o['n'+i]=done.has(i)?1:0;TALES.forEach(t=>o['k'+t.n]=UI.kept.includes(t.n)?1:0);SECRETS.forEach(s=>o['s:'+s[0]]=UI.secrets.includes(s[0])?1:0);
const{kept,secrets,...ui}=UI;o.ui=ui;o.block=strokes;return o}
const str=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,JSON.stringify(v)]));
let snap=str(flat());
const mark=k=>{M.t[k]=Math.max(Date.now(),(M.t[k]||0)+1);M.dirty[k]=1};
// First run: whatever is already on this phone counts as changed now.
for(const[k,v]of Object.entries(snap))if(!M.t[k]&&(k==='ui'?localStorage.getItem('ink-nights-ui'):k==='block'?strokes.length:v==='1'))mark(k);
keepM();
onSave=()=>{const now=str(flat());let n=0;for(const k in now)if(now[k]!==snap[k]){mark(k);n++}snap=now;if(n){keepM();later()}};
window.backedUp=()=>!!me;
onPhoto=n=>{mark('p'+n);keepM();later()};
const later=(ms=1500)=>{if(!me)return;clearTimeout(soon);soon=setTimeout(sync,ms);if(state!=='busy'){state='wait';paintBackup()}};

const blobOf=async d=>(await fetch(d)).blob(),bucket=()=>cloud.storage.from('ink-pages');
const dataURL=b=>new Promise((ok,no)=>{const r=new FileReader;r.onload=()=>ok(r.result);r.onerror=no;r.readAsDataURL(b)});
async function sync(){if(!me||!cloud)return;if(busy){again=true;return}if(!navigator.onLine){state='off';paintBackup();return}
busy=true;state='busy';paintBackup();
try{await photosReady;for(const n in pages)if(!M.t['p'+n])mark('p'+n);
// Photos go up before the item that points to them.
const sent={},items=[];for(const k of Object.keys(M.dirty)){const t=M.t[k];let v;
if(k[0]==='p'){const n=k.slice(1);if(pages[n]){const p=`${me.id}/${n}-${t}.jpg`,{error}=await bucket().upload(p,await blobOf(pages[n]),{contentType:'image/jpeg'});if(error&&!/exist|duplicate/i.test(error.message))throw error;if(M.path[n]&&M.path[n]!==p)M.old.push(M.path[n]);v=M.path[n]=p}else{v=null;if(M.path[n])M.old.push(M.path[n]);delete M.path[n]}keepM()}
else{v=flat()[k];if(v===undefined){delete M.dirty[k];continue}}
sent[k]=t;items.push({key:k,value:v,t})}
const{data,error}=await cloud.rpc('ink_sync',{items,since:M.since});if(error)throw error;
for(const k in sent)if(M.t[k]===sent[k])delete M.dirty[k];
await take(data.items);M.since=data.now;M.at=Date.now();keepM();
if(M.old.length){const o=M.old.splice(0);const{error}=await bucket().remove(o);if(error)M.old.push(...o);keepM()}
state='ok'}catch(e){console.warn('backup',e);state=navigator.onLine?'bad':'off';const failed=again;again=failed;clearTimeout(soon);soon=setTimeout(sync,60000)}
busy=false;paintBackup();if(again){again=false;later(300)}}

// Bring in anything newer from another device.
async function take(items){let n=0,ph=0;for(const{key:k,value:v,t}of items){if(t<=(M.t[k]||0))continue;
if(k[0]==='p'){const i=k.slice(1);if(v){const{data,error}=await bucket().download(v);if(error)throw error;const d=await dataURL(data);pages[i]=d;M.path[i]=v;await store('readwrite',s=>s.put(d,+i))}else{delete pages[i];delete M.path[i];await store('readwrite',s=>s.delete(+i))}ph++}
else if(k[0]==='n')v?done.add(+k.slice(1)):done.delete(+k.slice(1));
else if(k[0]==='k'||k[0]==='s'){const a=k[0]==='k'?UI.kept:UI.secrets,x=k[0]==='k'?+k.slice(1):k.slice(2),i=a.indexOf(x);v?i<0&&a.push(x):i>=0&&a.splice(i,1)}
else if(k==='ui'&&v)Object.assign(UI,v);
else if(k==='block'&&Array.isArray(v)&&!live)strokes=v;else continue;
M.t[k]=t;delete M.dirty[k];n++}
if(!n)return;snap=str(flat());try{localStorage.setItem('ink-nights',JSON.stringify([...done]));localStorage.setItem('ink-nights-ui',JSON.stringify(UI));localStorage.setItem('ink-nights-block',JSON.stringify(strokes))}catch(e){}
applyInk();drawMoon();if($('#desk').open)return;const y=scrollY;if(view==='tonight'){if(!$('.pull'))ph&&n===ph?page():tonight(cur)}else if(view==='prints')wall();else if(view==='more')more();else if(view==='stories')list();else if(view==='carve'&&$('#hint'))$('#hint').style.opacity=strokes.length?0:1;scrollTo(0,y)}

/* ---------- The card under More ---------- */
const ago=t=>{const m=Math.round((Date.now()-t)/6e4);return!t?'':m<1?'just now':m<60?`${m} min ago`:m<1440?`${Math.round(m/60)} h ago`:new Date(t).toLocaleDateString()};
function paintBackup(){const e=$('#backup');if(!e)return;const n=Object.keys(M.dirty).length;
e.innerHTML=!me?`<h2 class="s">Backup</h2><p>Right now everything lives on this phone only. Sign in and your drawings, photos, block and settings get a safe copy.</p><button class="btn go" data-cloud="in" ${cloudReady?'':'disabled'}>Sign in with Google</button>`
:`<h2 class="s">Backup</h2><p role="status"><b>${{busy:'Saving a copy...',off:'No connection. It will catch up later.',bad:'That didn’t go through. I’ll try again in a minute.',wait:'Saving in a moment...'}[state]||(n?'Waiting to save.':`Everything is backed up${M.at?`, ${ago(M.at)}`:''}.`)}</b><br>Signed in as ${me.email||'you'}.</p><div class="row"><button class="tool" data-cloud="now">Back up now</button><button class="tool" data-cloud="out">Sign out</button></div>`}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-cloud]');if(!b)return;
if(b.dataset.cloud==='in'){if(!navigator.onLine){toast('You need a connection to sign in.');return}b.disabled=true;const{error}=await cloud.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+'/'}});if(error){b.disabled=false;toast('Sign in didn’t start. Try again in a moment.')}}
else if(b.dataset.cloud==='now')sync();
else{await cloud.auth.signOut({scope:'local'});toast('Signed out. Everything stays on this phone.')}});

function who(s,ev){const was=me;me=s?.user||null;cloudReady=true;
if(me){if(M.uid!==me.id){// A new account on this phone: send everything there and fetch all it has.
if(M.uid){M.path={};M.old=[];for(const k in M.t)M.dirty[k]=1}M.uid=me.id;M.since=null;keepM()}if(!was||ev==='SIGNED_IN'&&was.id!==me.id)setTimeout(sync,0)}else state='';paintBackup()}
{const q=new URLSearchParams(location.search),back=q.has('code'),bad=q.get('error_description');
if(bad){history.replaceState(null,'',location.pathname+'#more');show();toast('Sign in didn’t work: '+bad.slice(0,90),6000)}
if(window.supabase){cloud=window.supabase.createClient(CLOUD,PUBKEY,{auth:{flowType:'pkce',storageKey:'ink-nights-auth',detectSessionInUrl:true}});
cloud.auth.onAuthStateChange((ev,s)=>who(s,ev));
cloud.auth.getSession().then(({data,error})=>{who(data.session);if(back){history.replaceState(null,'',location.pathname+'#more');show();toast(data.session?'You’re signed in. Backing up now.':'Sign in didn’t finish. Try once more.',4500)}})}}
addEventListener('online',()=>later(500));document.addEventListener('visibilitychange',()=>{if(me&&(!document.hidden||Object.keys(M.dirty).length))sync()});
paintBackup();
