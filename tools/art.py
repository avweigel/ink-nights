import os;os.makedirs('art',exist_ok=True)
import numpy as np, shapely, sys
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity as af
K='#0a0f0c';S='#a9c0a2'
rng=np.random.default_rng(4)
A=np.array;pi=np.pi
def spl(p,closed=False,n=10):
    p=A(p,float);q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
    o=[];t=np.linspace(0,1,n,endpoint=False)[:,None]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.vstack(o);return o if closed else np.vstack([o,p[-1]])
def P(p,**k):return Polygon(spl(p,True,**k)).buffer(0)
def res(p,s=4):
    l=LineString(p);n=max(2,int(l.length/s));return shapely.get_coordinates(shapely.line_interpolate_point(l,np.linspace(0,l.length,n)))
def nrm(p):
    d=np.gradient(p,axis=0);return np.c_[-d[:,1],d[:,0]]/(np.hypot(*d.T)[:,None]+1e-9)
class G:
    def __init__(s):s.o=[]
    def d(s,g):
        r=''
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon' or q.is_empty:continue
            for c in [q.exterior,*q.interiors]:r+='M'+'L'.join('%.1f %.1f'%tuple(v) for v in c.coords[:-1])+'Z'
        return r
    def fill(s,g,c=S):s.o.append(f'<path fill="{c}" fill-rule="evenodd" d="{s.d(g)}"/>')
    def ribs(s,L,c=K):
        r=''
        for p,w in L:
            if len(p)<2:continue
            n=nrm(p)*(w[:,None]/2);v=np.vstack([p+n,(p-n)[::-1]]);r+='M'+'L'.join('%.1f %.1f'%tuple(x) for x in v)+'Z'
        if r:s.o.append(f'<path fill="{c}" d="{r}"/>')
    def ink(s,p,w=6,c=K,ends=(0,0),sm=True):
        p=res(spl(p) if sm else p);t=np.linspace(0,1,len(p));e=np.minimum(1,np.minimum(ends[0]+t*5,ends[1]+(1-t)*5))
        s.ribs([(p,w*e*(1+.12*np.sin(t*23+rng.random()*6)))],c)
    def contour(s,g,w=6,c=K,l=(.7,.7)):
        for q in getattr(g,'geoms',[g]):
            for h in [q.exterior,*q.interiors]:
                p=res(A(h.coords));n=nrm(p);sg=1 if shapely.is_ccw(h) else -1
                k=np.clip(-(n@A(l))*sg,-1,1);s.ribs([(np.vstack([p,p[1]]),np.append(w*(.75+.55*k),w*(.75+.55*k[0])))],c)
    def eng(s,g,lines,tone,mw=7,c=K,mn=.9):
        shapely.prepare(g);L=[]
        for p in lines:
            p=res(p,4);i=shapely.contains_xy(g,p[:,0],p[:,1])
            if not i.any():continue
            w=np.where(i,np.clip(tone(p),0,1)*mw,0);ok=w>mn
            e=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]))
            for a,b in zip(e[::2],e[1::2]):
                if b-a>2:
                    t=np.arange(b-a);L.append((p[a:b],w[a:b]*np.clip(np.minimum(t+1,b-a-t)/4,.15,1)))
        s.ribs(L,c)
    def save(s,n,bg=None):
        open(f'art/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">'+(f'<rect width="1000" height="1000" fill="{S}"/>')+''.join(s.o)+'</svg>')
def shade(g,v=(60,30),b=.0,k=8,pw=1.2):
    shapely.prepare(g)
    def f(p):
        return b+(1-sum(shapely.contains_xy(g,p[:,0]+v[0]*i/k,p[:,1]+v[1]*i/k) for i in range(1,k+1))/k)**pw
    return f
def par(ang,gap,bend=0,cx=500,cy=500,R=760):
    u=A([np.cos(ang),np.sin(ang)]);v=A([-u[1],u[0]]);x=np.linspace(-R,R,60)
    return [A([cx,cy])+np.outer(x,u)+np.outer(o+bend*(x/R)**2,v) for o in np.arange(-R,R,gap)]
def leafshape(L,W,tip=.45,ser=0):
    t=np.linspace(0,1,40);w=W*np.sin(pi*t**.8)**(.9)*(1+ser*((t*11)%1-.5));w[0]=w[-1]=0
    return np.vstack([np.c_[t*L,w],np.c_[t*L,-w][::-1][1:-1]])
def tf(p,x,y,a,m=1):
    p=A(p,float);c,s=np.cos(a),np.sin(a);return np.c_[x+p[:,0]*c-m*p[:,1]*s,y+p[:,0]*s+m*p[:,1]*c]
def leaf(g,x,y,a,L,W,ser=0,m=1,halo=6):
    q=Polygon(tf(leafshape(L,W,ser=ser),x,y,a)).buffer(0)
    if halo:g.fill(q.buffer(halo),K)
    g.fill(q)
    half=Polygon(tf([(0,0),(L,0),(L,W*2),(0,W*2)],x,y,a,m)).intersection(q)
    ln=[tf(spl([(t*L,0),(t*L+L*.12,W*.55*k),(t*L+L*.2,W*1.1*k)]),x,y,a,m) for t in np.arange(.02,.95,.045) for k in(1,)]
    g.eng(half,ln,lambda p:np.full(len(p),.85),mw=max(2.6,W*.13))
    ln=[tf(spl([(t*L,0),(t*L+L*.12,-W*.55),(t*L+L*.2,-W*1.1)]),x,y,a,m) for t in np.arange(.08,.95,.13)]
    g.eng(q,ln,lambda p:np.full(len(p),.6),mw=max(2.2,W*.09));g.ribs([(tf(np.c_[np.linspace(0,L*.95,20),np.zeros(20)],x,y,a),np.linspace(max(3,W*.16),1,20))])
def sprig(g,pts,n,L,W,ser=0,sw=7,sp=.75,t0=.12):
    p=res(spl(pts),4);g.ribs([(p,np.linspace(sw*2.2,6,len(p)))],K);g.ribs([(p,np.linspace(sw,2,len(p)))],S)
    for i in range(n):
        t=t0+(1-t0)*i/n;j=int(t*(len(p)-2));d=p[j+1]-p[j];a=np.arctan2(d[1],d[0]);k=.65+.5*np.sin(pi*(.2+.7*t))
        s=1 if i%2 else -1;leaf(g,*p[j],a+s*sp,L*k,W*k,ser,m=s)
    d=p[-1]-p[-4];leaf(g,*p[-1],np.arctan2(d[1],d[0]),L*.75,W*.7,ser)
def star(g,x,y,r,c=S,n=8):
    a=np.arange(2*n)*pi/n;q=np.where(np.arange(2*n)%2,r*.13,np.where(np.arange(2*n)%4,r*.45,r));g.fill(Polygon(np.c_[x+q*np.sin(a),y-q*np.cos(a)]),c)
def dots(g,L,c=S):
    for x,y,r in L:g.fill(Point(x,y).buffer(r,quad_segs=5),c)
def ground(g,keep=None,n=170,cx=500,cy=500,seed=1):
    r=np.random.default_rng(seed);e=[]
    for a,b in [((22,22),(978,22)),((978,22),(978,978)),((978,978),(22,978)),((22,978),(22,22))]:
        t=np.linspace(0,1,40)[:-1,None];q=A(a)+(A(b)-A(a))*t;e.append(q+r.normal(0,2.6,q.shape))
    B=Polygon(np.vstack(e));g.fill(B,K);L=[]   # carved flecks at the border, like leftover lino ridges
    for _ in range(n):
        s=r.integers(4);u=r.uniform(40,960);o=26+abs(r.normal(0,16));x,y=[(u,o),(1000-o,u),(u,1000-o),(o,u)][s];h=r.uniform(12,46);al=[0,pi/2,0,pi/2][s]+r.normal(0,.12)
        t=np.linspace(-.5,.5,8);L.append((np.c_[x+h*t*np.cos(al),y+h*t*np.sin(al)],3.4*np.cos(t*pi)+.2))
    g.ribs(L,S);return B
def rays(g,cx,cy,r0,r1,n,w=3,avoid=None,a0=0,a1=2*pi):
    r=np.random.default_rng(9);L=[]
    for i in range(n):
        a=a0+(a1-a0)*i/n;b=r1*(1 if i%2 else .82)*r.uniform(.92,1.04);t=np.linspace(r0,b,30);p=np.c_[cx+t*np.cos(a),cy+t*np.sin(a)]
        if avoid is not None:p=p[~shapely.contains_xy(avoid,p[:,0],p[:,1])]
        if len(p)>3:L.append((p,w*np.sin(np.linspace(.1,pi,len(p)))+.3))
    g.ribs(L,S)
def crescent(g,x,y,r,rot=0):
    q=af.rotate(Point(x,y).buffer(r,quad_segs=40).difference(Point(x+r*.42,y-r*.12).buffer(r*.82,quad_segs=40)),rot,origin=(x,y));g.fill(q)
    g.eng(q,[A(Point(x+r*.42,y-r*.12).buffer(R,quad_segs=30).exterior.coords) for R in np.arange(r*.86,r*1.7,r*.085)] if not rot else par(.6,r*.09,cx=x,cy=y,R=r*1.3),shade(q,(-r*.35,r*.2)),mw=r*.06);return q
def pencil(g,L,c=K,o=.6,w=5):
    g.o.append(f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}">'+''.join('<path d="M'+'L'.join('%.1f %.1f'%tuple(v) for v in A(p,float))+'"/>' for p in L)+'</g>')
def steps(n,guide,shapes,lines=(),w=9):
    a=G();pencil(a,guide,o=.85,w=11);a.save(f'{n}a');b=G();pencil(b,guide,o=.22)
    for q in shapes:b.fill(q);b.contour(q,w*1.6,l=(.2,.2))
    for p in lines:b.ink(p,w*.7,sm=False,ends=(.5,.5))
    b.save(f'{n}b')
circ=lambda x,y,r:A(Point(x,y).buffer(r,quad_segs=24).exterior.coords)
ell=lambda x,y,a,b:np.c_[x+a*np.cos(np.linspace(0,2*pi,70)),y+b*np.sin(np.linspace(0,2*pi,70))]
mirp=lambda p:np.c_[1000-A(p)[:,0],A(p)[:,1]]

def moon():
    c,k=(455,480),(590,405);M=Point(c).buffer(345,quad_segs=60).difference(Point(k).buffer(272,quad_segs=60))
    g=G();ground(g);rays(g,*c,372,520,120,3.2,avoid=Point(k).buffer(262))
    g.fill(M.buffer(9),K);g.fill(M)
    pol=lambda t,r:A([k[0]+r*np.cos(np.radians(t)),k[1]+r*np.sin(np.radians(t))])
    sec=lambda a,b:Polygon([k,*[pol(t,900) for t in np.linspace(a,b,12)]]).intersection(M)
    arcs=lambda gap:[A([pol(t,r) for t in np.linspace(20,300,240)]) for r in np.arange(276,520,gap)]
    ray=lambda gap:[A([pol(t,r) for r in np.linspace(262,520,40)]) for t in np.arange(20,310,gap)]
    ed=[30,72,96,124,150,178,204,232,300]
    s=[sec(a,b) for a,b in zip(ed,ed[1:])];sh=shade(M,(-70,50),.28)
    g.eng(s[0],arcs(11),sh,8);g.eng(s[7],arcs(11),sh,8)
    # scales
    g.fill(s[1],K)
    for r in np.arange(272,470,24):
        for t in np.arange(70+(r//24%2)*2.4,100,4.8):
            q=Point(pol(t,r)).buffer(13,quad_segs=8).difference(Point(pol(t,r-17)).buffer(13)).intersection(s[1]);g.fill(q)
    # leaf vine
    q=s[2]
    v=[pol(110+5*np.sin((r-270)/22),r) for r in np.linspace(274,480,30)];g.ink(v,6)
    for i,r in enumerate(np.arange(290,470,19)):
        p=pol(110+5*np.sin((r-270)/22),r);d=np.radians(110+(38 if i%2 else -38));L=Polygon(tf(leafshape(42,10),*p,d)).intersection(q);g.fill(L,K)
    # stipple
    rr=np.random.default_rng(3);D=[]
    for _ in range(900):
        t,r=rr.uniform(124,150),rr.uniform(272,490);f=(r-272)/200
        if rr.random()<f*.9+.06 and M.buffer(-6).contains(Point(pol(t,r))):D.append((*pol(t,r),rr.uniform(1.8,3.8)))
    dots(g,D,K)
    # diamonds with eyes
    q=s[4];g.eng(q,ray(3.2),sh,9)
    for r in (300,352,404,456):
        e=Polygon([pol(164,r-24),pol(170,r),pol(164,r+24),pol(158,r)]).intersection(M);g.fill(e.buffer(4));g.contour(e,6);g.fill(Point(pol(164,r)).buffer(8).intersection(M),K)
    g.eng(s[5],arcs(13),lambda p:np.full(len(p),.55),9);g.eng(s[5],ray(2.6),shade(M,(-60,30)),7)
    g.eng(s[6],arcs(9),lambda p:np.full(len(p),.22),6)
    for i,r in enumerate(range(280,480,26)):
        for t in range(206+(i%2)*3,232,6):
            if s[6].buffer(-5).contains(Point(pol(t,r))):star(g,*pol(t,r),15,K)
    for t in ed[1:-1]:
        l=LineString([k,pol(t,900)]).intersection(M)
        if l.length:g.ink(A(l.coords),11,sm=False,ends=(1,1))
    g.contour(M,12)
    for x,y,r in[(665,330,52),(560,470,26),(775,470,30),(735,215,20),(640,560,16),(860,300,22),(120,130,24),(890,120,30),(130,870,16)]:star(g,x,y,r)
    dots(g,[(600,250,4),(700,420,5),(520,360,4),(830,390,4),(590,390,3),(720,560,4),(800,160,5),(650,450,3)])
    sprig(g,[(960,935),(840,900),(720,905),(600,945)],8,84,17);sprig(g,[(960,925),(925,820),(900,730),(910,620)],8,78,16)
    g.save('1c');steps(1,[circ(*c,345),circ(*k,272)],[M])

def fern():
    st=spl([(330,960),(345,760),(430,520),(590,300),(770,150)]);g=G();ground(g,seed=2);out=[];gd=[st]
    m=A([(760,300)]);crescent(g,215,215,115)
    p=res(st,4);N=len(p);X=[]
    for i in range(27):
        t=.17+.8*(i/27)**.93;j=int(t*(N-2));d=p[j+1]-p[j];a=np.arctan2(d[1],d[0]);u=(t-.17)/.83
        Lh=265*min(1,.62+1.9*u)*(1-u)**.72+9
        for s in(1,-1):
            q=res(spl(tf([(0,0),(Lh*.5,-s*Lh*.05),(Lh,-s*Lh*.2)],*p[j],a+s*(1.2-.35*u))),3);X.append((q,Lh,s))
            if i%2==0:gd.append(q)
            out.append(Polygon(tf(leafshape(Lh,Lh*.13+5),*p[j],a+s*(1.15-.35*u))))
    for q,Lh,s in X:
        n=int(Lh/11)+2;H=[]
        for h in range(n):
            f=h/n;j=int(f*(len(q)-2));d=q[j+1]-q[j];a=np.arctan2(d[1],d[0]);l=(Lh*.17+7)*(1-f)**.6
            for z in(1,-1):H.append(Polygon(tf(leafshape(l,l*.27+1.5),*q[j],a+z*1.05)).buffer(0))
        U=unary_union(H);g.fill(U.buffer(4),K);g.fill(U)
        g.ribs([(q,np.linspace(4.5,1,len(q)))],K)
        L=[]
        for h in range(n):
            f=h/n;j=int(f*(len(q)-2));d=q[j+1]-q[j];a=np.arctan2(d[1],d[0]);l=(Lh*.17+7)*(1-f)**.6*.7
            if l>9:
                for z in(1,-1):L.append((tf(np.c_[np.linspace(0,l,6),np.zeros(6)],*q[j],a+z*1.05),np.linspace(2.6,.6,6)))
        g.ribs(L)
    g.ribs([(p,np.linspace(22,7,N))],K);g.ribs([(p,np.linspace(13,3,N))],S);g.ribs([(p[:N//2]+nrm(p[:N//2])*-2.5,np.linspace(4,1,N//2))],K)
    for x,y,b,r,f in[(800,640,(700,975),92,1),(905,790,(850,975),58,1),(140,760,(235,975),66,-1)]:
        t=np.linspace(0,4.6*pi,130);R=r*(1-t/(4.9*pi))**.85;c=np.c_[x+f*R*np.cos(t),y-R*np.sin(t)];c=c if f>0 else c
        z=res(np.vstack([spl([b,(b[0]+(c[0,0]-b[0])*.7,(b[1]+c[0,1])/2+40),c[0]]),c[1:]]),4);w=np.linspace(24,7,len(z))*r/80
        g.ribs([(z,w+9)],K);g.ribs([(z,w)],S);nn=nrm(z)*f
        g.ribs([(np.linspace(z[i]+nn[i]*w[i]*.48,z[i]-nn[i]*w[i]*.12,5),np.linspace(3.4,.6,5)) for i in range(2,len(z)-2,2)],K)
        H=[(np.linspace(z[i]-nn[i]*w[i]*.5,z[i]-nn[i]*(w[i]*.5+9)+(z[i+1]-z[i])*1.5,4),np.linspace(3,.5,4)) for i in range(4,len(z)//2,4)];g.ribs(H,S)
    for x,y,r in[(380,120,24),(120,430,20),(900,420,28),(500,90,14),(905,70,16)]:star(g,x,y,r)
    dots(g,[(300,350,4),(180,540,4),(860,520,4),(640,120,4),(440,210,4),(90,330,3),(620,820,4),(540,900,3)])
    g.save('2c');steps(2,gd,out,[st],6)

def dagger():
    half=[(500,40),(516,110),(532,230),(545,380),(551,520),(549,585)];h=spl(half);B=Polygon(np.vstack([h,mirp(h)[::-1]]))
    gr=spl([(500,582),(560,586),(630,600),(700,590),(748,552),(764,506),(748,488),(738,512),(745,470),(778,470),(800,512),(786,578),(738,634),(660,652),(570,640),(500,646)]);
    gr=spl([(500,586),(580,588),(650,600),(710,586),(748,548),(756,500),(790,486),(806,530),(790,590),(742,640),(660,660),(570,646),(500,650)])
    GU=Polygon(np.vstack([gr,mirp(gr)[::-1]])).buffer(0).union(Point(762,494).buffer(24)).union(Point(238,494).buffer(24))
    H=P([(468,640),(532,640),(540,740),(530,850),(470,850),(460,740)],n=8);PO=Point(500,896).buffer(48);CO=box(456,838,544,858).buffer(6)
    g=G();ground(g,seed=3);rays(g,500,330,120,420,90,2.8,avoid=unary_union([B.buffer(14)]))
    g.fill(Point(500,330).buffer(118),K);crescent(g,500,330,0.1)
    for s in(0,1):
        f=(lambda q:mirp(q)) if s else (lambda q:A(q))
        sprig(g,f([(500,760),(640,800),(780,770),(880,660),(900,520)]),12,96,22);sprig(g,f([(520,790),(620,880),(740,920),(880,900)]),8,80,18)
    for q in(B,H,GU,CO,PO):g.fill(q.buffer(8),K);
    g.fill(B);R=B.intersection(box(500,0,1000,1000));Lf=B.intersection(box(0,0,500,1000))
    g.eng(R,par(-.5,8.5),lambda p:.45+.45*np.clip((p[:,0]-500)/50,0,1),8);g.eng(Lf,par(.5,11),shade(B,(-34,0),0),5)
    F=Polygon(np.vstack([[(500,190)],[(511,300)],[(513,560)],[(487,560)],[(489,300)]]));g.fill(F,K);g.ribs([(A([(496,y) for y in np.linspace(240,545,20)],float),np.full(20,3.))],S)
    g.contour(B,8);g.fill(H)
    for y in range(640,860,19):
        q=Polygon([(450,y+26),(550,y),(550,y+11),(450,y+37)]).intersection(H);g.fill(q,K);g.eng(H.intersection(Polygon([(450,y+37),(550,y+11),(550,y+19),(450,y+45)])),par(1.3,6),shade(H,(40,0)),4.5)
    g.contour(H,7);g.fill(GU);g.eng(GU,par(pi/2+.1,8),shade(GU,(12,46),.06),7);g.contour(GU,8)
    for s in(1,-1):
        g.ink([(500+s*70,617),(500+s*150,630),(500+s*215,606),(500+s*254,560),(500+s*270,520)],5)
        g.contour(Point(500+s*262,494).buffer(12),5)
    J=Polygon([(500,588),(532,617),(500,648),(468,617)]);g.fill(J.buffer(6),K);g.fill(J);g.ribs([(A([(500,590),(500,646)],float),A([3.,3.])),(A([(470,617),(530,617)],float),A([3.,3.]))]);g.fill(Polygon([(500,617),(530,617),(500,646)]),K)
    g.fill(CO);g.eng(CO,par(pi/2,8),shade(CO,(50,0),.1),6);g.contour(CO,6);g.fill(PO);g.eng(PO,[circ(488,884,r) for r in range(8,80,7)],shade(PO,(50,40),.08),7);g.contour(PO,8);g.fill(Point(500,896).buffer(17),K);star(g,500,896,14)
    for x,y,r in[(170,170,34),(830,170,34),(300,90,16),(700,90,16),(90,360,18),(910,360,18)]:star(g,x,y,r)
    dots(g,[(x,y,4) for a,y in[(240,260),(120,270),(200,420),(330,200)] for x in(a,1000-a)])
    g.save('3c');steps(3,[[(500,30),(500,960)],[(449,590),(449,240),(500,40),(551,240),(551,590)],[(210,590),(790,590),(790,650),(210,650),(210,590)],[(462,650),(462,850),(538,850),(538,650)],circ(500,896,48)],[B,H,GU,CO,PO],[[(500,60),(500,580)]])

def mush():
    g=G();ground(g,seed=4)
    r=np.random.default_rng(5)
    # far trees, white line on black
    for x,w in[(95,34),(205,22),(330,16),(655,18),(905,40),(980,20)]:
        T=P([(x-w,900),(x-w*.7,500),(x-w*.6,40),(x+w*.6,40),(x+w*.7,500),(x+w*1.1,900)]);g.eng(T,par(pi/2,9,cx=x),lambda p,x=x,w=w:np.clip((p[:,0]-x)/w*.5+.5,0,1)*(.5+.5*np.sin(p[:,1]/19+p[:,0])),5,S)
    g.fill(Point(790,190).buffer(125),K);crescent(g,790,190,95)
    def one(x,y,w,h,b,sw,ln=0):
        cap=P([(x-w,y),(x-w*.93,y-h*.42),(x-w*.6,y-h*.82),(x,y-h),(x+w*.6,y-h*.82),(x+w*.93,y-h*.42),(x+w,y),(x+w*.6,y+h*.13),(x,y+h*.18),(x-w*.6,y+h*.13)])
        gi=Polygon(ell(x,y+h*.04,w*.93,h*.15));st=P([(x-sw,y),(x-sw*.85,(y+b)/2),(x-sw*1.5,b-20),(x-sw*1.2,b+12),(x+sw*1.2,b+12),(x+sw*1.5,b-20),(x+sw*.85,(y+b)/2),(x+sw,y)])
        for q in(st,cap):g.fill(q.buffer(9),K)
        g.fill(st);g.eng(st,par(pi/2,7.5,cx=x),lambda p:shade(st,(sw*1.1,0),.12)(p)*(.75+.35*np.sin(p[:,1]/13+p[:,0]*2)),6.5);g.contour(st,7)
        sk=P([(x-sw*.9,y+h*.35),(x-sw*1.9,y+h*.62),(x-sw*1.1,y+h*.6),(x-sw*.3,y+h*.68),(x+sw*.5,y+h*.6),(x+sw*1.2,y+h*.68),(x+sw*1.9,y+h*.58),(x+sw*.9,y+h*.35)]);g.fill(sk);g.eng(sk,[A([(x+a*sw*.5,y+h*.33),(x+a*sw*1.1,y+h*.72)]) for a in np.linspace(-1.8,1.8,17)],lambda p:np.clip((p[:,1]-y-h*.3)/(h*.3),.35,.8),5);g.contour(sk,5)
        g.fill(cap)
        W=[(x+w*a,y-h*c,w*d) for a,c,d in[(-.05,.72,.13),(-.42,.55,.11),(.36,.58,.12),(-.12,.4,.1),(-.7,.25,.075),(.62,.27,.09),(.2,.25,.07),(-.38,.18,.06),(.8,.1,.05),(.18,.9,.06),(-.3,.86,.05)]]
        F=[]
        for a in np.linspace(-1,1,int(w/3.4)):
            t=np.linspace(0,1,30);F.append(np.c_[x+w*1.02*a*np.sin(t*pi/2)**.8,y-h*(1.02-t*1.02)-h*.0*t+(1-a*a)*h*.15*t])
        sh=shade(cap,(w*.55,h*.45),.36);g.eng(cap,F,lambda p:np.minimum(sh(p),.97)*np.clip(.12+(p[:,1]-y+h)/h*1.25,.1,1),6.6)
        gd=[A([(x+a*sw*.8,y+h*.02),(x+a*w*.96,y+h*.1*(1.2-abs(a)))]) for a in np.linspace(-1,1,40)]
        for u,v,q in W:
            z=P([(u+q*(1+.2*r.normal())*np.cos(t),v+q*.72*(1+.2*r.normal())*np.sin(t)) for t in np.linspace(0,2*pi,9)[:-1]]);g.fill(z.buffer(4),K);g.fill(z);g.eng(z,par(.8,6),shade(z,(q*.7,q*.6)),4)
        g.contour(cap,9)
        rim=[(x+w*a,y+h*.18*(1-a*a)-3) for a in np.linspace(-.97,.97,15)]
        g.ribs([(A([(px,py-1),(px,py-h*.05)],float),A([4.,1.])) for px,py in [(x+w*a,y+h*.18*(1-a*a)) for a in np.linspace(-.95,.95,int(w/5))]],S)
        return cap,st
    a=one(725,560,150,175,860,27);b=one(270,650,140,150,880,25);c=one(490,450,235,270,890,42)
    base=P([(24,880),(200,850),(420,872),(640,850),(860,866),(976,850),(976,976),(24,976)]).intersection(box(24,800,976,976));g.fill(base,K)
    L=[]
    for _ in range(420):
        x=r.uniform(40,960);y=r.uniform(860,960);h=r.uniform(24,95)*(1.15-(960-y)/200);d=r.normal(0,24);t=np.linspace(0,1,9);L.append((np.c_[x+d*t*t,y-h*t],np.linspace(5,.5,9)))
    g.ribs([(p,w+5) for p,w in L[::3]],K);g.ribs(L,S)
    sprig(g,[(60,965),(90,860),(80,740),(120,630)],13,62,12);sprig(g,[(930,965),(905,880),(925,790),(890,690)],12,58,11);sprig(g,[(590,970),(610,900),(600,830),(620,770)],9,40,8)
    for x,y,q in[(560,110,24),(420,90,14),(640,240,16),(265,300,20),(130,180,12)]:star(g,x,y,q)
    g.save('4c')
    gd=[];sp=[]
    for x,y,w,h,bb in[(725,560,150,175,860),(270,650,140,150,880),(490,450,235,270,890)]:gd+=[ell(x,y-h*.4,w,h*.6),[(x,y-h),(x,bb)]]
    steps(4,gd+[[(60,895),(940,895)]],[a[1],a[0],b[1],b[0],c[1],c[0]])

def hand():
    H=P([(405,1010),(405,870),(376,780),(322,700),(264,612),(212,532),(178,466),(172,428),(196,408),(228,428),(268,492),(318,548),(356,566),(372,540),(366,480),(352,390),(338,290),(331,215),(340,176),(362,163),(385,178),(396,222),(410,310),(426,400),(435,440),(442,440),(446,400),(445,290),(446,180),(452,130),(475,107),(499,128),(505,190),(509,300),(512,400),(516,436),(523,437),(531,400),(545,300),(560,205),(568,166),(592,147),(613,170),(611,215),(601,310),(590,410),(588,456),(596,464),(612,430),(640,350),(664,285),(676,255),(700,243),(715,268),(707,315),(685,400),(661,490),(645,570),(637,650),(618,750),(592,850),(590,1010)],n=6)
    H=af.scale(H,1.12,.98,origin=(480,960));H=af.translate(H,20,-20)
    H=H.intersection(box(0,0,1000,905))
    T=lambda p:np.c_[(A(p,float)[:,0]-480)*1.12+500,(A(p,float)[:,1]-960)*.98+940]
    g=G();ground(g,seed=6);rays(g,500,640,300,560,110,3,avoid=H.buffer(16),a0=pi*.97,a1=pi*2.03)
    for s in(0,1):
        f=mirp if s else A
        sprig(g,f([(540,960),(690,930),(810,850),(875,730),(880,600)]),13,100,23)
    g.fill(H.buffer(9),K);g.fill(H);sh=shade(H,(46,16),0,pw=1.0);sl=shade(H,(-22,10),0)
    g.eng(H,par(-.25,8.5,40),lambda p:np.maximum(sh(p),.55*sl(p)),7.5)
    g.eng(H,par(.55,10,30),lambda p:np.clip(shade(H,(26,14))(p)-.3,0,1),6)
    E=(505,650);PB=Point(T([(345,690)])[0]).buffer(90)
    # creases
    for p,w in[([(610,520),(560,545),(490,540),(420,505)],0),([(400,560),(470,590),(530,585),(590,560)],0),([(378,590),(430,640),(450,720),(440,810)],0),([(395,575),(470,592),(560,640),(612,700)],0)]:
        if w:g.ink(T(p),w)
    for a,b in[((343,300),(402,290)),((358,385),(420,372)),((447,250),(505,248)),((447,335),(508,333)),((548,285),(603,290)),((536,365),(594,372)),((642,350),(694,362)),((622,415),(676,428)),((225,540),(262,505)),((285,630),(330,580))]:
        a,b=T([a,b]);m=(a+b)/2+A([0,7]);g.ink([a,m,b],5);g.ink([a+A([6,9]),m+A([0,8]),b-A([14,-9])],2.6)
    g.contour(H,9)
    ey=spl([(388,650),(440,598),(505,580),(570,598),(622,650)]);el=spl([(622,650),(570,696),(505,712),(440,696),(388,650)]);EY=Polygon(np.vstack([ey,el])).buffer(0)
    g.fill(EY.buffer(24));g.fill(EY);I=Point(505,645).buffer(52).intersection(EY)
    g.eng(EY,[ey+A([0,d]) for d in range(6,60,8)],lambda p:np.clip(1-(p[:,1]-585)/70,0,.8),6)
    g.fill(I);g.eng(I,[A([(505+15*np.cos(t),645+15*np.sin(t)),(505+56*np.cos(t),645+56*np.sin(t))]) for t in np.arange(0,2*pi,.11)],lambda p:.45+.5*np.clip((640-p[:,1])/40,0,1),6);g.contour(I,6);g.fill(Point(505,645).buffer(22),K);g.fill(Point(516,634).buffer(7))
    g.contour(EY,10);g.ink([(396,622),(446,574),(505,557),(564,574),(614,622)],5)
    for t in np.linspace(-1.15,1.15,13):
        a=A([505+118*np.sin(t),650-70*np.cos(t)-8]);g.ink([a,a+34*A([np.sin(t*.9),-np.cos(t*.9)])],5.5,sm=False,ends=(1,0))
    for t in np.linspace(-.9,.9,9):
        a=A([505+112*np.sin(t),650+66*np.cos(t)]);g.ink([a,a+22*A([np.sin(t),np.cos(t)])],4,sm=False,ends=(1,0))
    C=P([(385,850),(505,866),(640,850),(655,960),(505,976),(372,960)],n=8);g.fill(C.buffer(8),K);g.fill(C)
    for i in range(9):
        x=398+i*27;g.fill(Point(x,912).buffer(9).difference(Point(x,912).buffer(3)),K);g.ribs([(circ(x,884,9),np.full(len(circ(x,884,9)),3.))])
    for d in(0,12,78,92):g.ink([(380,856+d),(505,871+d),(646,856+d)],5,ends=(1,1))
    g.contour(C,8)
    for x,y,r in[(120,150,34),(880,170,30),(200,300,18),(840,330,22),(110,560,18),(250,110,14),(770,90,16)]:star(g,x,y,r)
    dots(g,[(150,240,4),(270,220,4),(90,430,4),(800,250,4),(910,260,4),(900,440,4),(300,60,4),(180,90,3)])
    g.save('5c');tips=T([(196,430),(362,185),(474,128),(592,168),(698,262)]);ro=T([(350,680),(405,530),(475,520),(548,530),(615,560)])
    steps(5,[*[A([a,b]) for a,b in zip(tips,ro)],*[circ(*t,26) for t in tips],T([(375,520),(640,520),(625,760),(395,760),(375,520)]),T([(410,760),(410,910)]),T([(588,760),(588,910)])],[H],[ey,el,circ(505,645,30)])

def key():
    cx=470;g=G();ground(g,seed=7);rays(g,cx,235,215,420,100,2.8)
    lob=[Point(cx,140).buffer(78),Point(cx-92,265).buffer(78),Point(cx+92,265).buffer(78)]
    hol=[Point(cx,140).buffer(45),Point(cx-92,265).buffer(45),Point(cx+92,265).buffer(45)]
    BO=unary_union(lob+[Point(cx,225).buffer(60)]).difference(unary_union(hol+[Point(cx,222).buffer(17)]))
    rg=[box(cx-w,y,cx+w,y+h).buffer(6) for w,y,h in[(34,338,12),(48,360,16),(34,388,12),(40,830,14)]]
    SH=box(cx-21,330,cx+21,930).union(Point(cx,930).buffer(25))
    bt=box(cx+15,735,cx+170,905).difference(unary_union([box(cx+120,760,cx+175,785),box(cx+120,855,cx+175,880),box(cx+62,795,cx+175,843).difference(box(cx+120,808,cx+145,830)),box(cx+45,735,cx+70,770),box(cx+45,870,cx+70,905)])).buffer(3)
    BODY=[bt,SH,BO,*rg]
    g.fill(unary_union(BODY).buffer(10),K)
    wx=lambda y:cx+92*np.sin((y-420)*pi/118);wav=lambda a,b:np.c_[wx(np.linspace(a,b,60)),np.linspace(a,b,60)]
    def vine(a,b,cap=1):
        p=res(wav(a,b),4);n=len(p);w=np.full(n,17.);g.ribs([(p,w+14)],K);g.ribs([(p,w)],S);nn=nrm(p);g.ribs([(np.linspace(p[i]+nn[i]*8.5,p[i]+nn[i]*-1,4),np.linspace(4,.6,4)) for i in range(0,n,2)],K)
        for y in np.arange(a+22,b-10,41):
            j=np.argmin(abs(p[:,1]-y));s=1 if wx(y)>cx else -1
            if abs(wx(y)-cx)<45:continue
            q=p[j]+A([s*7,0]);t=Polygon([q+A([0,-13]),q+A([s*30,-15]),q+A([0,12])]);g.fill(t.buffer(4),K);g.fill(t);g.contour(t,2.5)
    def lv(y,s,a,L=120):
        q=(wx(y),y)
        for d,k in((0,1),(.75,.72),(-.75,.72)):leaf(g,q[0]+38*np.cos(a),q[1]+38*np.sin(a),a+d,L*k,L*.27*k,.3,m=1 if d>=0 else -1)
        g.ink([q,(q[0]+42*np.cos(a),q[1]+42*np.sin(a))],8,S,sm=False,ends=(1,1))
    for y,a in[(478,-.35),(600,pi+.3),(655,pi-.5),(714,.05),(845,pi+.1),(520,.65)]:lv(y,1,a)
    lv(425,1,pi+.35,105)
    vine(410,960)
    g.fill(unary_union(BODY).buffer(5),K)
    g.fill(bt);g.eng(bt,par(.8,9),shade(bt,(34,34),.12),7);g.contour(bt,7)
    g.fill(SH);g.eng(SH,[A([(cx-22,y),(cx,y+5),(cx+22,y)]) for y in np.arange(330,960,7)],lambda p:np.clip((p[:,0]-cx+4)/24,.0,1),6.5);g.contour(SH,7)
    g.fill(BO);tb=shade(BO,(20,20),.0)
    for (x,y) in[(cx,140),(cx-92,265),(cx+92,265)]:pass
    g.eng(BO,[A([(x+44*np.cos(t),y+44*np.sin(t)),(x+80*np.cos(t),y+80*np.sin(t))]) for x,y in[(cx,140),(cx-92,265),(cx+92,265)] for t in np.arange(0,2*pi,.1)],lambda p:tb(p)*.95,6);g.contour(BO,9)
    for x,y in[(cx,140),(cx-92,265),(cx+92,265)]:star(g,x,y,30)
    for q in rg:g.fill(q);g.eng(q,par(pi/2,7),shade(q,(50,0),.05),6);g.contour(q,6)
    for a,b in[(505,570),(741,806)]:pass
    # crossings where the vine passes in front
    for y0 in(538,774):vine(y0-46,y0+46)
    for x,y,r in[(140,140,32),(840,140,34),(860,420,22),(120,420,20),(230,90,14),(740,80,14),(880,900,22),(110,930,18)]:star(g,x,y,r)
    dots(g,[(200,200,4),(100,250,4),(800,240,4),(900,250,4),(840,320,4),(150,330,4),(780,890,4)])
    g.save('6c')
    steps(6,[*[circ(x,y,62) for x,y in[(cx,140),(cx-92,265),(cx+92,265)]],[(cx,330),(cx,950)],[(cx,740),(cx+165,740),(cx+165,900),(cx,900)],wav(410,960)],[bt,SH,BO,*rg],[])
    s=open('art/6b.svg').read();b=G();
    for a,c in((410,492),(538+48,774-46),(774+46,960)):pass
    p=res(wav(410,960),4);d=abs(p[:,1]);over=((d>492)&(d<584))|((d>728)&(d<820));hide=(~over)&(abs(p[:,0]-cx)<36)
    ok=~hide;e=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]))
    for i,j in zip(e[::2],e[1::2]):b.ribs([(p[i:j],np.full(j-i,26.))],K);b.ribs([(p[i:j],np.full(j-i,14.))],S)
    open('art/6b.svg','w').write(s.replace('</svg>',''.join(b.o)+'</svg>'))

def moth():
    FW=P([(520,372),(600,300),(700,235),(810,195),(905,185),(945,205),(938,260),(905,330),(880,400),(850,465),(790,505),(700,515),(600,495),(525,450)])
    HW=P([(522,440),(600,480),(700,500),(785,520),(812,580),(800,650),(762,715),(715,760),(672,770),(650,735),(612,690),(560,610),(525,530)])
    BD=P([(500,330),(535,350),(546,400),(538,455),(532,520),(526,600),(514,680),(500,730),(486,680),(474,600),(468,520),(462,455),(454,400),(465,350)])
    g=G();ground(g,seed=8);rays(g,500,430,150,520,140,2.6,avoid=unary_union([FW,HW,af.scale(FW,-1,1,origin=(500,0)),af.scale(HW,-1,1,origin=(500,0))]).buffer(16))
    g.fill(Point(500,130).buffer(118),K);crescent(g,500,120,82,-52)
    for f in(A,mirp):sprig(g,f([(545,935),(640,895),(750,875),(850,800),(885,690)]),13,92,20)
    root=A([515,420])
    def wing(W,hub,bands,eye,er,m,a0,a1):
        M=lambda p:mirp(p) if m else A(p)
        q=af.scale(W,-1,1,origin=(500,0)) if m else W
        g.fill(q.buffer(9),K);g.fill(q)
        F=[]
        for a in np.arange(a0,a1,.0135):
            t=np.linspace(0,1,50);r=560*t;b=a+.1*np.sin(t*3);F.append(M(np.c_[hub[0]+r*np.cos(b),hub[1]+r*np.sin(b)]))
        ln=LineString(W.exterior.coords)
        def tone(p):
            z=M(p);r=np.hypot(z[:,0]-hub[0],z[:,1]-hub[1]);e=shapely.distance(shapely.points(z),ln);v=np.zeros(len(z))+.3
            an=np.arctan2(z[:,1]-hub[1],z[:,0]-hub[0]);r=r+9*np.sin(an*34)
            for lo,hi,x in bands:v=np.where((r>lo)&(r<hi),x,v)
            de=np.hypot(z[:,0]-eye[0],z[:,1]-eye[1]);v=np.where(de<er*1.5,.95,v);return v
        g.eng(q,F,tone,8.2,mn=.8)
        V=[]
        for a in np.linspace(a0+.09,a1-.09,8):
            t=np.linspace(0,1,50);b=a+.1*np.sin(t*3);V.append(M(np.c_[hub[0]+560*t*np.cos(b),hub[1]+560*t*np.sin(b)]))
        g.eng(q,V,lambda p:np.full(len(p),1.),7,S);g.eng(q,V,lambda p:np.full(len(p),1.),3)
        x,y=M([eye])[0]
        for r,c in[(er*1.35,K),(er*1.18,S),(er,K),(er*.62,S),(er*.42,K)]:g.fill(Point(x,y).buffer(r),c)
        g.eng(Point(x,y).buffer(er*1.18).difference(Point(x,y).buffer(er)),[A([(x+er*np.cos(t),y+er*np.sin(t)),(x+er*1.2*np.cos(t),y+er*1.2*np.sin(t))]) for t in np.arange(0,2*pi,.16)],lambda p:np.full(len(p),.8),3.5);g.fill(Point(x-er*.12,y-er*.14).buffer(er*.13))
        # scalloped edge
        ed=res(A(W.exterior.coords),4);n=nrm(ed);L=[];
        g.contour(q.buffer(-9),3);g.contour(q,10)
    fb=[(0,70,.95),(70,150,.35),(150,172,1),(172,186,.0),(186,300,.42),(300,318,1),(318,336,0),(336,384,.95),(384,398,.12),(398,440,.6),(440,600,.55)]
    hb=[(0,60,.9),(60,170,.3),(170,190,1),(190,206,0),(206,262,.45),(262,300,1),(300,314,0),(314,600,.5)]
    for m in(0,1):wing(HW,(500,430),hb,(690,615),30,m,.05,1.45)
    for m in(0,1):wing(FW,(500,415),fb,(742,365),36,m,-.72,.45)
    r=np.random.default_rng(2);g.fill(BD.buffer(8),K);g.fill(BD)
    L=[]
    for y in np.arange(345,725,3.2):
        for _ in range(5):
            x=r.uniform(455,545)
            if BD.contains(Point(x,y)):
                s=(x-500)/45;h=r.uniform(16,30);t=np.linspace(0,1,6);seg=(y-470)%36<13 and y>470;L.append((np.c_[x+s*14*t,y+h*t],np.linspace(5.5 if seg or abs(s)>.55 else 2.4,.5,6)))
    g.ribs(L)
    L=[]
    for i in range(110):
        t=r.uniform(-1,1);x=500+t*44;y=350+abs(t)*40+r.uniform(0,60);L.append((np.c_[np.linspace(x,x+t*24,6),np.linspace(y,y+28,6)],np.linspace(5,.5,6)))
    g.ribs([(p,w+3) for p,w in L],K);g.ribs(L,S)
    HD=Point(500,338).buffer(24);g.fill(HD.buffer(5),K);g.fill(HD);g.eng(HD,par(1.2,6),shade(HD,(20,16),.2),5);dots(g,[(484,334,8),(516,334,8)],K)
    ants=[]
    for f in(A,mirp):
        p=res(spl([(508,320),(530,270),(580,228),(650,205)]),5);p=f(p);ants.append(p);g.ribs([(p,np.linspace(14,6,len(p)))],K);g.ribs([(p,np.linspace(6,2,len(p)))],S);n=nrm(p);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];Q=[]
        for i in range(3,len(p)-1,2):
            l=34*np.sin(pi*(.15+.8*i/len(p)))
            for z in(1,-1):Q.append((np.linspace(p[i],p[i]+n[i]*z*l+d[i]*l*.7,6),np.linspace(4,.7,6)))
        g.ribs([(a,b+3) for a,b in Q],K);g.ribs(Q,S)
    for x,y,q in[(120,130,30),(880,110,26),(250,90,18),(740,90,16),(100,560,22),(900,560,22),(500,835,34),(330,820,14),(670,820,14)]:star(g,x,y,q)
    dots(g,[(x,y,4) for a,y in[(200,170),(320,120),(130,470),(400,800),(420,870)] for x in(a,1000-a)])
    g.save('7c');fl=lambda q:af.scale(q,-1,1,origin=(500,0));w1=A([(520,390),(930,190),(850,480),(525,450),(520,390)]);w2=A([(522,450),(810,540),(680,770),(525,530)])
    steps(7,[[(500,250),(500,800)],w1,mirp(w1),w2,mirp(w2)],[HW,fl(HW),FW,fl(FW),BD],[*ants,circ(742,365,36),circ(258,365,36),circ(690,615,30),circ(310,615,30)])
for f in(moon,fern,dagger,mush,hand,key,moth):f()

from playwright.sync_api import sync_playwright as PW
from PIL import Image
import glob,io,os
os.makedirs('art',exist_ok=True)
with PW() as p:
    b=p.chromium.launch()
    for f in sorted(glob.glob('art/[1-7][abc].svg')):
        z=1200 if f[-5]=='c' else 800;q=b.new_page(viewport={'width':z,'height':z});q.set_content('<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+open(f).read())
        Image.open(io.BytesIO(q.screenshot())).convert('RGB').save('../'+f[:-3]+'webp',quality=84,method=6);q.close()
