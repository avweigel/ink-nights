'use strict';
/* Sacred geometry. Every figure is worked out from circles and straight lines, in the order you would draw it.
   GEO holds the figures (radius 100, center 0,0). ON says where each figure sits on each night's print:
   [figure, x, y, size, turn], in percent of the picture. */
const GEO=(()=>{const f=n=>+n.toFixed(2),C=(x,y,r)=>`M${f(x-r)} ${f(y)}a${f(r)} ${f(r)} 0 1 0 ${f(2*r)} 0a${f(r)} ${f(r)} 0 1 0 ${f(-2*r)} 0`,
pt=(r,a)=>[r*Math.cos(a*Math.PI/180),r*Math.sin(a*Math.PI/180)],L=(...p)=>'M'+p.map(q=>f(q[0])+' '+f(q[1])).join('L'),
star=(n,k,r=100,o=-90)=>{const g=(a,b)=>b?g(b,a%b):a,m=g(n,k),out=[];for(let s=0;s<m;s++){const p=[];for(let i=0;i<=n/m;i++)p.push(pt(r,o+360/n*(s+i*k)));out.push(L(...p))}return out},
ring=(n,d,r,o=-90)=>[...Array(n)].map((_,i)=>C(...pt(d,o+360/n*i),r)),rays=(n,a,b,o=-90)=>[...Array(n)].map((_,i)=>L(pt(a,o+360/n*i),pt(b,o+360/n*i))).join(''),
hex=(R,m)=>{const o=[];for(let a=-m;a<=m;a++)for(let b=-m;b<=m;b++)if(Math.abs(a+b)<=m)o.push([R*(a+b/2),R*b*.866]);return o.sort((p,q)=>Math.hypot(...p)-Math.hypot(...q))};
const G={
seed:['Seed of life','Draw one circle. Put the point anywhere on its edge and draw another, same size. Keep moving to the next crossing, six times around.',()=>[C(0,0,50),...ring(6,50,50),C(0,0,100)]],
flower:['Flower of life','Start with the seed of life. Every new crossing is the center of the next circle. Stop at nineteen.',()=>[...hex(33.33,2).map(p=>C(...p,33.33)),C(0,0,100)]],
metatron:['Metatron’s cube','Thirteen circles: one, then six, then six more. Now join every center to every other center.',()=>{const c=[[0,0],...[...Array(6)].map((_,i)=>pt(40,i*60+30)),...[...Array(6)].map((_,i)=>pt(80,i*60+30))];let s='';c.forEach((a,i)=>c.slice(i+1).forEach(b=>s+=L(a,b)));return[...c.map(p=>C(...p,20)),s]}],
vesica:['Vesica','Two circles of the same size, each going through the other one’s center. The almond in the middle is the shape you want.',()=>[C(0,-33.33,66.67),C(0,33.33,66.67),C(0,0,33.33),L([-57.7,0],[57.7,0])+L([0,-100],[0,100])]],
penta:['Five pointed star','A circle and five even marks. Go to every second mark without lifting the pen, and you’re back where you started.',()=>[C(0,0,100),...star(5,2),...star(5,1),...star(5,2,38.2,90)]],
hexa:['Six pointed star','Walk the compass around the circle for six marks. Join every second one, up and then down.',()=>[C(0,0,100),...star(6,2),...star(6,1),C(0,0,50),rays(6,0,100)]],
octa:['Eight pointed star','A cross, then a cross halfway between. Two squares sit on the eight ends.',()=>[C(0,0,100),rays(8,0,100),...star(8,2),...star(8,3),C(0,0,38.3)]],
nona:['Nine pointed star','One triangle in a circle. Turn it a third of the way to the next corner, and once more.',()=>[C(0,0,100),...star(9,3),...star(9,1),C(0,0,50)]],
dodeca:['Twelve pointed star','Six marks around the circle, then six halfway between. Join every fifth mark.',()=>[C(0,0,100),...star(12,5),...star(12,4),C(0,0,50),C(0,0,25.9)]],
trio:['Three circles','One triangle with even sides. Put a circle on each corner, wide enough to cross the others.',()=>[L(...[0,1,2,3].map(i=>pt(46,-90+120*i))),...ring(3,46,54),C(0,0,100)]],
taiji:['Two in one','Split the big circle down the middle and put two half size circles inside. Follow one down and the other up for the S.',()=>[C(0,0,100),C(0,-50,50),C(0,50,50),C(0,-50,14),C(0,50,14),L([0,-100],[0,100])+L([-100,0],[100,0])]],
quad:['Square in the square','Join the middles of a square’s sides for a smaller, turned square. Do it again. Each one has half the area.',()=>{const o=[C(0,0,100)];let r=100,a=-45;for(let i=0;i<6;i++){o.push(...star(4,1,r,a));r*=.7071;a+=45}return o}],
golden:['Golden rectangle','Take a square off the end and the piece left over has the same shape. Do it again. A quarter circle in each square makes the spiral.',()=>{const p=(1+5**.5)/2;let x=-100,y=-100/p,w=200,h=200/p;const o=[L([x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y])];let s=`M${x} ${f(y+h)}`;for(let i=0;i<8;i++){const q=Math.min(w,h),m=i%4;let e;if(m===0){o.push(L([x+q,y],[x+q,y+h]));e=[x+q,y];x+=q;w-=q}else if(m===1){o.push(L([x,y+q],[x+w,y+q]));e=[x+w,y+q];y+=q;h-=q}else if(m===2){o.push(L([x+w-q,y],[x+w-q,y+h]));e=[x+w-q,y+h];w-=q}else{o.push(L([x,y+h-q],[x+w,y+h-q]));e=[x,y+h-q];h-=q}s+=`A${f(q)} ${f(q)} 0 0 1 ${f(e[0])} ${f(e[1])}`}return[...o,s]}],
phyllo:['Sunflower spiral','Put a dot down, turn 137.5 degrees, move out a little, put down the next one. The spirals show up without being drawn.',()=>{let s='';for(let i=1;i<170;i++)s+=C(...pt(7.5*Math.sqrt(i),i*137.508),1+i/110);return[s,C(0,0,100)]}],
kabbalah:['Tree of life','Four circles straight down with their centers on the edge of the one before. Ten points sit where they cross.',()=>{const w=32.6,u=22,X={k:[0,-88],c:[w,-60],b:[-w,-60],h:[w,-16],g:[-w,-16],t:[0,6],n:[w,28],o:[-w,28],y:[0,50],m:[0,88]},J='kc kb kt cb ct ch bt bg hg ht hn gt go tn to ty no ny nm oy om ym'.split(' ');return[[-60,-16+.4,28,72].slice(0,3).map(y=>C(0,y,44)).join(''),J.map(j=>L(X[j[0]],X[j[1]])).join(''),...Object.values(X).map(p=>C(...p,10))]}],
moon:['The moon’s edge','Draw the circle and a line straight through the middle. Both tips of the crescent sit on the ends of that line. The inside edge is half of a squashed circle.',()=>[C(0,0,90),L([0,-100],[0,100]),...[70,40].map(a=>`M0 -90A${a} 90 0 0 1 0 90`),...[70,40].map(a=>`M0 -90A${a} 90 0 0 0 0 90`)]],
fern:['Fern','',()=>{let o=[];const g=(x,y,a,l,n)=>{const e=pt(l,a);let s=L([x,y],[x+e[0],y+e[1]]);if(n)for(let i=1;i<11;i++){const t=i/11;for(const k of[-1,1])s+=g(x+e[0]*t,y+e[1]*t,a+k*58,l*.42*(1-t*.86),n-1)}return s};return[g(0,96,-90,190,2)]}],
fairy:['Fairy ring','',()=>[C(0,0,24),C(0,0,48),C(0,0,72),...ring(16,90,6),C(0,0,3)]],
comb:['Honeycomb','',()=>hex(48,2).map(([x,y])=>L(...[0,1,2,3,4,5,6].map(i=>{const q=pt(27.7,30+60*i);return[(x+q[0])*.86,(y+q[1])*.86]})))],
tiles:['Three tiles','',()=>{const P=(x,y,n,r,o)=>L(...[...Array(n+1)].map((_,i)=>{const q=pt(r,o+360/n*i);return[x+q[0],y+q[1]]}));return[P(0,-44,3,50,-90),P(-48,46,4,54,45),P(50,46,6,44,30)]}],
tree:['Branches','',()=>{const g=(x,y,a,l,n)=>{const e=pt(l,a),X=x+e[0],Y=y+e[1];return L([x,y],[X,Y])+(n?g(X,Y,a-24,l*.74,n-1)+g(X,Y,a+24,l*.74,n-1):'')};return[g(0,98,-90,56,6)]}],
arch:['Pointed arch','',()=>[L([-50,98],[-50,10],[50,10],[50,98],[-50,98]),'M-50 10A100 100 0 0 1 0 -76.600','M50 10A100 100 0 0 0 0 -76.600',L([-50,10],[0,-76.6],[50,10]),C(-50,10,4)+C(50,10,4)]],
path:['One point','',()=>[L([-100,-12],[100,-12]),...[-100,-66,-34,34,66,100].map(x=>L([x,100],[0,-12])+L([x,-100],[0,-12]))]],
light:['Light spreading','',()=>[C(0,0,7),C(0,0,30),C(0,0,60),C(0,0,95),L([0,0],[95,-32])+L([0,0],[95,32])]],
head:['Head','',()=>[C(0,-22,72),L([0,-98],[0,98]),L([-72,-22],[72,-22]),`M-72 -22Q-66 60 0 96Q66 60 72 -22`,L([-46,36],[46,36])]],
ten:['Ten petals','',()=>[...ring(10,48,44),C(0,0,96)]],
dots:['Knot grid','',()=>{let d='',l='';for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++)d+=C(x*42,y*42,3.4);for(let i=-3;i<=3;i+=2){l+=L([Math.max(-84,-84+(i*42-42)*0),0],[0,0]).slice(0,0)}for(let k=-126;k<=126;k+=42){const a=Math.max(-84,k-84),b=Math.min(84,k+84);l+=L([a,a-k],[b,b-k])+L([a,k-a],[b,k-b])}return[d,l]}],
benzene:['Benzene','',()=>[...star(6,1,92),C(0,0,54)]],
helm:['Helm of Awe','',()=>{let s='';for(let i=0;i<8;i++){const a=i*45,u=pt(1,a),v=[-u[1],u[0]],q=(r,w)=>[u[0]*r+v[0]*w,u[1]*r+v[1]*w];s+=L([0,0],q(96,0))+[40,52,64].map(r=>L(q(r,-9),q(r,9))).join('')+`M${q(94,-20).map(f)}Q${q(72,-18).map(f)} ${q(74,0).map(f)}Q${q(72,18).map(f)} ${q(94,20).map(f)}`}return[C(0,0,18),s]}],
a4:['Halves','',()=>{let x=-70.7,y=-100,w=141.4,h=200;const o=[L([x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y])];for(let i=0;i<7;i++){if(i%2){w/=2;o.push(L([x+w,y],[x+w,y+h]));x+=w}else{h/=2;o.push(L([x,y+h],[x+w,y+h]));y+=h}}return o}],
mirror:['Mirror pair','',()=>{const p=k=>{let q=[];for(let t=0;t<=17;t+=.25){const r=2+t*2.4;q.push([k*(50+r*Math.cos(t)),r*Math.sin(t)])}return L(...q)};return[L([0,-96],[0,96]),p(1),p(-1)]}],
ball:['Twelve pentagons','',()=>[C(0,0,98),...star(5,1,34),...[0,1,2,3,4].map(i=>{const a=-90+72*i;return L(pt(34,a),pt(66,a))+L(pt(66,a),pt(78,a+22),pt(78,a+50),pt(66,a+72))+L(pt(78,a+22),pt(97,a+24))+L(pt(78,a+50),pt(97,a+48))})]],
eclipse:['Same size in the sky','',()=>[C(70,0,29),C(-30,0,11.6),L([-97,0],[70,-29.500]),L([-97,0],[70,29.500]),C(-97,0,3)]],
ellipse:['Ellipse','Two pins, a loop of string and a pencil. Keep the string tight and go around.',()=>[`M-98 0a98 62 0 1 0 196 0a98 62 0 1 0 -196 0`,C(-75.9,0,4)+C(75.9,0,9),L([-75.9,0],[30,-59],[75.9,0])]],
coins:['Six around one','',()=>[C(0,0,32),...ring(6,64,32)]],
cube:['Cube','',()=>[...star(6,1,92),L([0,0],pt(92,-90+60))+L([0,0],pt(92,-90+180))+L([0,0],pt(92,-90-60))]],
icosa:['Twenty faces','',()=>{const a=[0,1,2].map(i=>pt(56,-90+120*i)),h=[0,1,2,3,4,5].map(i=>pt(94,-90+60*i));return[...star(6,1,94),...star(3,1,56),a.map((p,i)=>[-1,0,1].map(k=>L(p,h[(i*2+k+6)%6])).join('')).join('')]}],
dodecahedron:['Twelve faces','',()=>{const a=[0,1,2,3,4].map(i=>pt(56,-90+72*i));return[...star(10,1,94),...star(5,1,56),a.map((p,i)=>L(p,pt(94,-90+72*i))).join('')]}],
spiral:['Shell spiral','',()=>{const q=[];for(let t=0;t<=23;t+=.12)q.push(pt(96*Math.exp(-.128*t),190+t*57.3));return[L(...q)]}],
cilium:['Nine and two','',()=>[C(0,0,96),...[...Array(9)].map((_,i)=>{const p=pt(70,40*i-6),q=pt(70,40*i+10);return C(...p,12)+C(...q,12)}),C(-14,0,11)+C(14,0,11)]],
pupil:['Cat’s eye','',()=>[C(0,0,94),`M0 -80A92 92 0 0 1 0 80A92 92 0 0 1 0 -80`]],
stone:['Squared circle','A circle, a square around it, a triangle around that, and one last circle around everything.',()=>[C(0,14,29),L([-29,-15],[29,-15],[29,43],[-29,43],[-29,-15]),L([0,-100],[86.6,50],[-86.6,50],[0,-100]),C(0,0,100)]]};
return Object.fromEntries(Object.entries(G).map(([k,[n,how,p]])=>[k,{n,how,p:p()}]))})();
const ON={6:['trio',47.3,20,17],12:['taiji',50,50,43],26:['trio',50.2,81,17]};
// Nights where geometry belongs in the drawing, and what to do with it. The other nights leave it out.
const FITS={5:['flower','Fill the palm around the eye with this instead of dots.'],6:['trio','The handle is already this: three circles on a triangle.'],8:['flower','Give one of the nine squares to this pattern. It’s slow and calming, like a zentangle.'],12:['taiji','The snake’s body is this S. Draw two circles on top of each other and follow one side of each.'],14:['comb','Fill one wing case with honeycomb and leave the other one plain.'],15:['seed','Scratch this small flower into the window frame. People put it by doors and windows to keep witches out.'],26:['trio','The knot under the branch is three rings. Draw three circles, then decide which one goes over.'],27:['kabbalah','Hang ten small circles in the tree, in this order from crown to root.'],34:['dodeca','Put this star between the sun and the signs. The points show you where each sign goes.'],35:['stone','Draw this faintly behind the flask. It was the alchemists’ sign for the stone they were after.'],38:['flower',''],39:['metatron',''],40:['octa',''],41:['spiral','A shell gets bigger by the same proportion on every turn. Start in the middle and let the line open up slowly.'],42:['vesica',''],43:['cube','Start with the cube: a six sided outline and three lines from the middle.']};
// One figure as a drawing on its own.
const geoSvg=(k,o='')=>`<svg class="gfig" viewBox="-104 -104 208 208" ${o}>${GEO[k].p.map((d,i)=>`<path pathLength="1" style="--i:${i}" d="${d}"/>`).join('')}</svg>`;
// The same figure laid over a print, for the few nights that are built on it.
const geoOn=id=>{if(!ON[id])return'';const[k,x,y,s,r=0]=ON[id];return`<svg class="geo" viewBox="0 0 100 100" aria-hidden="true"><g transform="translate(${x} ${y}) rotate(${r}) scale(${s/100})" stroke-width="${(32/s).toFixed(2)}">${GEO[k].p.map((d,i)=>`<path pathLength="1" style="--i:${i}" d="${d}"/>`).join('')}</g></svg>`};
