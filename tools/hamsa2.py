import os,io;os.makedirs('art',exist_ok=True)
src=open('art.py').read();exec(src[:src.index('def moon():')])
from PIL import Image
rn=np.random.default_rng(5)
fl=lambda q:af.scale(q,-1,1,origin=(500,0))
def dome(x,y,w,b):return Point(x,y).buffer(w,quad_segs=40).union(box(x-w,y,x+w,b))
MF=dome(500,150,70,640);SF=dome(630,222,64,640);SG=fl(SF)
wing=np.vstack([spl([(694,392),(703,428),(734,452),(796,456),(882,420)],n=20)[:-1],spl([(882,420),(850,500),(828,590),(800,690),(732,798),(626,874),(500,902)],n=20)])
SHELL=Polygon(np.vstack([wing,mirp(wing)[::-1]])).buffer(0)
H=unary_union([MF,SF,SG,SHELL]).buffer(6,join_style=2).buffer(-6,join_style=2)
R1,R2,N=H.buffer(-12),H.buffer(-32),H.buffer(-40)
E=(500,640)
def edge_dots(g,q,gap,r):
    for h in[q.exterior]:
        n=int(round(h.length/gap))
        for i in range(n):g.fill(h.interpolate(i/n*h.length).buffer(r,quad_segs=5))
def petal(r0,r1,w,a):
    p=leafshape(r1-r0,w);p=tf(np.c_[p[:,0]+r0,p[:,1]],0,0,a);p[:,1]*=np.where(p[:,1]>0,.93,1.0);return Polygon(p+A(E)).buffer(0)
def ringp(n,r0,r1,w,off=0):return[(petal(r0,r1,w,-pi/2+off+2*pi*i/n),-pi/2+off+2*pi*i/n) for i in range(n)]
OUT=ringp(12,84,232,38,pi/12);MID=ringp(12,84,196,31);INN=ringp(24,84,132,12.5,pi/24)
def eye(g,k,full=1):
    e=lambda p:A(p,float)*k+A(E)
    u=spl(e([(-128,2),(-72,-50),(0,-74),(72,-50),(128,2)]));l=spl(e([(128,2),(72,54),(0,76),(-72,54),(-128,2)]));Y=Polygon(np.vstack([u,l])).buffer(0)
    g.fill(Y);I=Point(E[0],E[1]-1).buffer(60*k).intersection(Y)
    if full:g.eng(Y,[u+A([0,d]) for d in range(6,52,6)],lambda p:np.clip(1-shapely.distance(shapely.points(p),LineString(u))/36,0,.9),5)
    g.fill(I)
    if full:g.eng(I,[A([(E[0]+r*np.cos(a),E[1]+r*np.sin(a)) for r in np.linspace(22*k,64*k,10)]) for a in np.arange(0,2*pi,.115)],lambda p:.5+.45*np.clip((E[1]-p[:,1])/36,0,1),5.4)
    g.contour(I,6 if full else 9,l=(0,0));g.fill(Point(E).buffer(26*k),K);g.fill(Point(E[0]+14*k,E[1]-14*k).buffer(7.5*k));g.contour(Y,8 if full else 12,l=(0,0))
g=G();ground(g,seed=15);rays(g,500,560,430,670,150,3.2,avoid=H.buffer(22))
for m in(0,1):sprig(g,(mirp if m else A)([(560,966),(690,950),(805,895),(880,800),(915,690)]),13,84,19)
g.fill(H.buffer(9),K);g.fill(H);g.fill(R1,K)
edge_dots(g,H.buffer(-22),16.5,4.7);g.fill(R2);g.fill(N.buffer(4),K)
FN=N.difference(box(0,470,1000,1000))
# --- three fingers, each its own arched panel
def panel(q):g.fill(q.buffer(5.5));g.fill(q,K);return q
mq=panel(MF.intersection(H.buffer(-40)).buffer(0).intersection(box(446,0,554,620)))
s1=SF.intersection(H.buffer(-40)).intersection(box(584,0,1000,478)).buffer(0)
g.fill(box(559,190,579,620).intersection(R2));g.fill(box(421,190,441,620).intersection(R2))
g.ribs([(A([(x,y) for y in np.linspace(226,560,30)],float),np.full(30,4.)) for x in(569,431)],K)
sL=fl(s1)
# middle: leafy stem under a crescent
top=mq.bounds[1]
g.fill(Point(500,top+24).buffer(7));dots(g,[(486,top+46,3.2),(514,top+46,3.2)])
g.ribs([(A([(500,y) for y in np.linspace(560,top+88,40)],float),np.linspace(5.5,3,40))],S)
for i,y in enumerate(np.arange(548,top+118,-31)):
    for s in(1,-1):
        L=Polygon(tf(leafshape(43,10.5),500,y,-pi/2+s*.98)).intersection(mq.buffer(-2));g.fill(L);g.ribs([(tf(np.c_[np.linspace(4,34,6),np.zeros(6)],500,y,-pi/2+s*.98),np.linspace(3,1,6))],K)
g.fill(Polygon(tf(leafshape(40,9),500,top+100,-pi/2)))
# sides: scales rising to a star
for q in(s1,sL):
    z0=q.intersection(box(0,0,1000,340)).bounds;x=(z0[0]+z0[2])/2;t0=z0[1];qi=q.buffer(-3)
    for r,y in enumerate(np.arange(478,t0+112,-15.5)):
        for c in range(-3,4):
            u=x+c*24+(r%2)*12
            for a,b in((12.4,8.6),(4.4,0)):
                d=Point(u,y).buffer(a,quad_segs=10);d=d.difference(Point(u,y).buffer(b)) if b else d
                g.fill(d.intersection(box(0,0,1000,y+.6)).intersection(qi))
    star(g,x,t0+60,27);dots(g,[(x,t0+20,4),(x-19,t0+92,3.4),(x+19,t0+92,3.4)])
# --- palm ground: black, scattered seed dots that thin out toward the flower
PG=SHELL.intersection(N).intersection(box(0,440,1000,1000)).difference(box(424,0,576,560)).difference(unary_union([box(300,0,700,470)]))
allp=unary_union([p for p,_ in OUT+MID])
for r,y in enumerate(np.arange(452,860,13.5)):
    for x in np.arange(500-8-15.6*24,900,15.6):
        x=x+(r%2)*7.8;z=Point(x,y);dd=PG.boundary.distance(z)
        if PG.buffer(-5).contains(z) and not allp.buffer(9).contains(z):g.fill(z.buffer(np.clip(5.2-dd*.045,2,5),quad_segs=5))
# wing sprigs
for f in(A,mirp):
    p=res(spl([(716,560),(758,536),(794,512),(818,494)]),4);p=f(p);g.fill(LineString(p).buffer(24).intersection(N),K);g.fill(LineString(p).buffer(2).intersection(N.buffer(-3)))
    for i in range(5):
        j=int((.08+.15*i)*(len(p)-2));d=p[j+1]-p[j];a=np.arctan2(d[1],d[0])
        for s in(1,-1):
            L=Polygon(tf(leafshape(27-2*i,7-.5*i),*p[j],a+s*.85));L=L.intersection(N.buffer(-2)).difference(allp.buffer(6));g.fill(L.buffer(4).intersection(N),K);g.fill(L)
# --- lotus
def vein(q,a,r0,r1,w,c,mw=3.6,st=9):
    v=A([np.cos(a),np.sin(a)]);n=A([-v[1],v[0]]);L=[]
    for d in np.arange(r0,r1-8,st):
        for s in(1,-1):L.append(A([A(E)+v*d,A(E)+v*(d+w*.55)+n*s*w]))
    g.eng(q,L,lambda p:np.full(len(p),.95),mw,c=c)
for q,a in OUT:
    q=q.intersection(H.buffer(-43));g.fill(q.buffer(4.5).intersection(R2),K);g.fill(q);i=q.buffer(-7);g.fill(i,K);vein(i.buffer(-3),a,120,232,40,S,4.2,10)
    v=A([np.cos(a),np.sin(a)]);p=A(E)+np.outer(np.linspace(100,214,12),v*A([1,.93 if v[1]>0 else 1]));g.ribs([(p,np.linspace(5,1.4,12))],S)
for q,a in MID:
    g.fill(q.buffer(5),K);g.fill(q)
    v=A([np.cos(a),np.sin(a)]);n=A([-v[1],v[0]])
    L=[np.vstack([A(E)+v*(85+n0*0)+n*o*.35,A(E)+v*(140)+n*o,A(E)+v*(196)+n*o*.12]) for o in np.linspace(-34,34,15) for n0 in(0,)]
    g.eng(q.buffer(-4),[spl(z) for z in L],lambda p:np.clip(1.35-(np.hypot(p[:,0]-E[0],p[:,1]-E[1])-104)/52,0,1),4.6)
    p=A(E)+np.outer(np.linspace(100,176,10),v);g.ribs([(p,np.linspace(5,1,10))],K)
for q,a in INN:g.fill(q.buffer(3.5),K);g.fill(q)
g.fill(Point(E).buffer(112),K);g.ribs([(circ(*E,107),np.full(len(circ(*E,107)),4.))],S)
for t in np.arange(0,2*pi,pi/18):g.fill(Point(E[0]+97*np.cos(t),E[1]+97*np.sin(t)).buffer(3.6,quad_segs=5))
g.fill(Point(E).buffer(89));
kk=.70
g.eng(Point(E).buffer(88),[A([(E[0]+r*np.cos(a),E[1]+r*np.sin(a)) for r in np.linspace(40,90,10)]) for a in np.arange(0,2*pi,.075)],lambda p:np.clip((np.hypot(p[:,0]-E[0],p[:,1]-E[1])-60)/28,0,1),5)
eye(g,kk)
for x,y,r in[(120,130,36),(880,130,36),(240,250,20),(760,250,20),(90,330,16),(910,330,16),(330,85,14),(670,85,14)]:star(g,x,y,r)
dots(g,[(x,y,4) for a,y in[(170,240),(290,150),(75,480),(400,65),(200,350)] for x in(a,1000-a)])
g.save('5c')
def openarch(q,b):
    p=res(A(q.exterior.coords),3)[:-1];i=np.argmin(p[:,1]);p=np.roll(p,len(p)//2-i,axis=0);return p[p[:,1]<b]
a=G();sh=np.vstack([wing,mirp(wing)[::-1]]);pencil(a,[[(500,50),(500,935)],openarch(MF,470),(lambda z:z[z[:,0]>570])(openarch(SF,394)),(lambda z:z[z[:,0]<430])(openarch(SG,394)),sh],o=.85,w=11);a.save('5a')
b=G();b.fill(H);b.contour(H,16,l=(0,0));b.contour(H.buffer(-32),6,l=(0,0))
for x in(431,569):b.ink([(x,236),(x,480)],9,sm=False,ends=(1,1))
for q,_ in OUT:q=q.intersection(H.buffer(-40));b.fill(q);b.contour(q,8,l=(0,0))
for q,_ in MID:b.fill(q);b.contour(q,8,l=(0,0))
b.fill(Point(E).buffer(104));b.contour(Point(E).buffer(104),9,l=(0,0));eye(b,.72,0);b.save('5b')
from playwright.sync_api import sync_playwright as PW
S6=Image.new('RGB',(1500,500))
with PW() as p:
    br=p.chromium.launch()
    for i,n in enumerate('abc'):
        z=1200 if n=='c' else 800;q=br.new_page(viewport={'width':z,'height':z});q.set_content('<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+open(f'art/5{n}.svg').read())
        im=Image.open(io.BytesIO(q.screenshot())).convert('RGB');im.save(f'../art/5{n}.webp',quality=86,method=6);q.close();S6.paste(im.resize((495,495)),(i*500,0))
S6.save('h6.png')
