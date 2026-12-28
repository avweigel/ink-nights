# The sacred geometry chapter. Nights 38 to 43. Every figure is constructed with compass and straightedge positions.
from scipy.spatial import ConvexHull
_s=open('cabinet.py').read();exec(_s[:_s.index("if __name__==")])
import itertools
O=A([500,500.]);pol=lambda r,t,c=O:A(c)+r*A([np.cos(t),np.sin(t)])
hexc=lambda r,m,c=(500,500):[A([c[0]+r*(a+b/2)*1.,c[1]+r*b*3**.5/2]) for a in range(-m,m+1) for b in range(-m,m+1) if abs(a+b)<=m]
rot=lambda p,t,c=O:(A(p)-c)@A([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])+c
ring_=lambda g,c,r,w,k=S:ringc(g,c[0],c[1],r,w,k)
con=lambda r,s=7,c=O:[A(arc(c[0],c[1],q,q,0,2*pi,max(24,int(q)))) for q in np.arange(s,r,s)]
crescent=lambda x,y,r,k:C(x,y,r).difference(C(x+r*k,y,r*1.0)) if k else C(x,y,r)
def n38():
    R=128;cs=hexc(R,2)
    def lens():
        o=[];ds=C(*O,3*R+2);big=hexc(R,4)
        for i,a in enumerate(big):
            for b in big[i+1:]:
                if abs(np.hypot(*(a-b))-R*3**.5)<1 and C(*a,R).intersection(C(*b,R)).within(ds):o.append((C(*a,R).intersection(C(*b,R)),(a+b)/2,np.arctan2(*(b-a)[::-1])))
        return o
    step(38,'a',lambda g:[ring_(g,c,R,4 if i else 9,K) for i,c in enumerate(sorted(cs,key=lambda c:np.hypot(*(c-O))))]+[ring_(g,O,3*R,9,K)])
    step(38,'b',lambda g:[g.contour(q,8,l=(0,0)) for q,_,_ in lens()]+[ring_(g,O,3*R,12,K),ring_(g,O,3*R+22,6,K)])
    g=G();black(g,21);rays(g,500,500,452,650,132,5,seed=3);g.fill(C(*O,456),K);g.fill(C(*O,3*R+10));ring_(g,O,3*R+22,4)
    disc=C(*O,3*R);L=lens();U=unary_union([q for q,_,_ in L])
    g.eng(disc.difference(U.buffer(5)),con(3*R,8.5),lambda p:np.clip(.05+.75*((p[:,0]-500)*.75+(p[:,1]-500)*.6+60)/330,0,.8),7)
    for q,m,t in L:
        g.fill(q.buffer(-3.5),K);n=A([-np.sin(t),np.cos(t)]);d=A([np.cos(t),np.sin(t)]);g.ribs([(A([m-n*R*.4,m+n*R*.4]),A([2.6,2.6]))],S)
        for k in np.linspace(-.38,.38,11):
            for s in(1,-1):
                b=m+n*R*k;w=R*.115*(1-(k/.47)**2);out=1 if n@(m-O)>=0 else -1;g.ribs([(A([b,b+d*s*w+n*out*9]),A([2.8,.7]))],S)
    for c in hexc(R,3):
        if np.hypot(*(c-O))<3*R-20:g.fill(C(*c,8.5),K);g.fill(C(*c,4.2))
    for i in range(12):
        x,y=pol(431,i*pi/6-pi/2);k=[0,.5,1,1.4][min(i,12-i)//2] if 0 else None
        g.fill(C(x,y,17),K);q=C(x,y,15);ph=i/12
        if ph==0:ring_(g,(x,y),13,2.4)
        elif ph==.5:g.fill(q)
        else:
            e=np.cos(2*pi*ph);h=q.intersection(box(x,y-20,x+20,y+20) if ph<.5 else box(x-20,y-20,x,y+20));el=E_(x,y,max(.1,15*abs(e)),15);g.fill(h.difference(el) if e>0 else h.union(el));ring_(g,(x,y),15,1.4)
    [star(g,x,y,30) for x,y in((90,90),(910,90),(90,910),(910,910))];g.save('38c')
def n39():
    a=165;cs=[O]+[pol(a,i*pi/3+pi/6) for i in range(6)]+[pol(2*a,i*pi/3+pi/6) for i in range(6)];r=50;P2=list(itertools.combinations(cs,2))
    step(39,'a',lambda g:[ring_(g,c,a/2,9,K) for c in cs])
    step(39,'b',lambda g:[g.ribs([(A([p,q]),A([3.4,3.4]))],K) for p,q in P2]+[(g.fill(C(*c,46)),ring_(g,c,46,9,K)) for c in cs])
    g=G();black(g,22);rays(g,500,500,425,650,120,5,seed=8);g.fill(Polygon(cs[7:]).buffer(96),K)
    H=cs[7:];T=[([O,H[4],H[5],H[0]],.18),([O,H[0],H[1],H[2]],.92),([O,H[2],H[3],H[4]],.5)]
    for j,(q,t) in enumerate(T):
        pq=Polygon(q);g.eng(pq,par([.0,.52,-.52][j],11,R=620),lambda p,t=t:np.full(len(p),1-t)*(.75+.25*np.sin(p[:,0]*.03)),6.4,S)
    for p,q in P2:g.ribs([(A([p,q]),A([10,10]))],K)
    for p,q in P2:g.ribs([(A([p,q]),A([3.2,3.2]))],S)
    I_=[H[0],H[2],H[4]],[H[1],H[3],H[5]]
    for tr in I_:sgn(g,[*tr,tr[0]],8)
    sgn(g,[*H,H[0]],10)
    for i,c in enumerate(cs):
        g.fill(C(*c,r+7),K);ring_(g,c,r,6);ring_(g,c,r-7,1.8);x,y=c
        if i==0:sunface(g,x,y,24,16,b=1.66)
        elif i<7:
            e=[.4,.7,1.2,3,1.2,.7][i-1];q=C(x,y,31);q=q if e>2 else q.difference(C(x+31*e*(1 if i<4 else -1),y-4,31));g.fill(q);g.eng(q,con(33,4.4,c),lambda p,x=x,y=y:np.clip((np.hypot(p[:,0]-x,p[:,1]-y)-16)/20,0,.55),2.6)
        else:star(g,x,y,38);[g.fill(C(*pol(27,j*pi/4+pi/8,c),2.4)) for j in range(8)]
    [star(g,x,y,26) for x,y in((90,90),(910,90),(90,910),(910,910))];g.save('39c')
def petal(t,r0,r1,w,c=O):
    s=np.linspace(0,1,40);p=A([pol(r0+(r1-r0)*u,t,c) for u in s]);h=w*np.sin(pi*s**.8)**.75;n=A([-np.sin(t),np.cos(t)]);return Polygon(np.vstack([p+h[:,None]*n,(p-h[:,None]*n)[::-1]])).buffer(0)
def n40():
    T=[i*pi/4+pi/8 for i in range(8)];M=[i*pi/4 for i in range(8)]
    step(40,'a',lambda g:[ring_(g,O,r,w,K) for r,w in((410,9),(300,5),(190,7),(92,7))]+[sgn(g,[pol(410,t),pol(410,t+pi)],3,K) for t in M[:4]]+[sgn(g,[pol(410,k+j*pi/2) for j in range(5)],5,K) for k in(0,pi/4)])
    step(40,'b',lambda g:[ring_(g,O,r,10,K) for r in(420,196,84)]+[g.contour(petal(t,206,408,56),10,l=(0,0)) for t in T]+[ring_(g,pol(352,t),42,8,K) for t in M]+[g.contour(petal(t,92,190,28),8,l=(0,0)) for t in M])
    g=G();black(g,23);rays(g,500,500,450,650,128,5,seed=4);g.fill(C(*O,452),K);ring_(g,O,440,10);ring_(g,O,424,3)
    for i in range(64):g.fill(C(*pol(432.5,i*pi/32),0.1))
    for t in T:
        q=petal(t,208,416,58);g.fill(q);iq=petal(t,228,396,49);u=A([np.cos(t),np.sin(t)]);n=A([-u[1],u[0]])
        g.eng(q,[A([O+u*rr+n*v+u*(-abs(v)*.55) for v in np.linspace(-80,80,60)]) for rr in np.arange(200,470,7.5)],lambda p,n=n:np.clip(.02+.62*((p-O)@n>0)*np.clip(np.abs((p-O)@n)/26,.3,1),0,.86),5.6)
        p=np.linspace(0,1,30);g.ribs([(A([pol(212+186*k,t) for k in p]),7*(1-p)+1.4)],K)
        for v in np.linspace(.14,.8,8):
            for z in(1,-1):b=pol(212+186*v,t);g.ribs([(A([b,b+u*24+n*z*38*np.sin(pi*v**.8)]),A([4.4,.6]))],K)
        g.fill(C(*pol(406,t),0.1))
    for t in M:
        c=pol(364,t);g.fill(C(*c,45),K);ring_(g,c,40,6);g.fill(C(*c,29));g.eng(C(*c,29),con(29,5,c),lambda p,c=c:np.clip(((p-c)@A([.6,.8])+16)/40,0,.75),3.6);[g.fill(C(*pol(k,t),s)) for k,s in((300,9),(276,6),(257,4))]
    g.fill(C(*O,204),K);ring_(g,O,200,8);ring_(g,O,187,2.6)
    for t in M:
        q=petal(t,92,182,30);g.fill(q);n=A([-np.sin(t),np.cos(t)]);g.eng(q,[A([pol(88,t)+n*v,pol(190,t)+n*v*1.0]) for v in np.arange(-30,31,6)],lambda p,n=n:np.clip(.25+((p-O)@n)/40,0,.8),4.6);g.fill(C(*pol(172,t+pi/8),9));ring_(g,pol(172,t+pi/8),14,2)
        for v in(-9,0,9):
            s=np.linspace(0,1,40);u=A([np.cos(t),np.sin(t)]);p=A([O+u*(88-54*k)+n*(v+6*np.sin(k*5+v+t)*k) for k in s]);g.ribs([(p,3.4*(1-s)+.6)],S)
    ring_(g,O,90,7);g.fill(C(*O,19));g.eng(C(*O,19),con(19,4),lambda p:np.clip((p[:,0]-496)/20,0,.7),3)
    for x,y in((90,90),(910,90),(90,910),(910,910)):star(g,x,y,30)
    g.save('40c')
def n41():
    c=A([548,520.]);b=.128;N=700;th=np.linspace(0,2*pi*3.6,N);R1=430;rad=lambda t:R1*np.exp(-b*t);fa=pi+.42
    pt=lambda t,f=1.:c+(rad(t)*f)[:,None]*np.c_[np.cos(fa+t),np.sin(fa+t)] if hasattr(t,'__len__') else c+rad(t)*f*A([np.cos(fa+t),np.sin(fa+t)])
    inn=np.exp(-b*2*pi)
    def gold(g,w,k):
        ph=(1+5**.5)/2;x,y,W,H=60,216,880,880/ph;L=[[(x,y),(x+W,y),(x+W,y+H),(x,y+H),(x,y)]];sp=[]
        for i in range(7):
            s=min(W,H);m=i%4
            if m==0:L.append([(x+s,y),(x+s,y+H)]);sp+=arc(x+s,y+s,s,s,pi,1.5*pi,20);x+=s;W-=s
            elif m==1:L.append([(x,y+s),(x+W,y+s)]);sp+=arc(x,y+s,s,s,-pi/2,0,20);y+=s;H-=s
            elif m==2:L.append([(x+W-s,y),(x+W-s,y+H)]);sp+=arc(x+W-s,y,s,s,0,pi/2,20);W-=s
            else:L.append([(x,y+H-s),(x+W,y+H-s)]);sp+=arc(x+W,y+H-s,s,s,pi/2,pi,20);H-=s
        [sgn(g,q,w*.7,k) for q in L];g.ribs([(A(sp),np.full(len(sp),w*1.3))],k)
    step(41,'a',lambda g:gold(g,7,K))
    def body(t0,t1,f=1.,fi=None):t=np.linspace(t0,t1,300);return Polygon(np.vstack([pt(t,f),pt(t,fi or inn)[::-1]])).buffer(0)
    ribs=np.arange(.12,2*pi*3.3,.122)
    def rib(t,k0=.04,k1=.97):
        s=np.linspace(k0,k1,18);return A([pt(t+.16*np.sin(pi*u*.9)-.10*u,inn+(1-inn)*u) for u in s])
    step(41,'b',lambda g:[g.ribs([(pt(th),np.linspace(13,3,N))],K),sgn(g,[pt(0.,1.),pt(0.,inn)],11,K)]+[pen(g,rib(t),7*np.exp(-b*t*.8),sm=False,e=(1,.6)) for t in ribs[::2] if t<2*pi*2.6])
    g=G();black(g,24);rays(g,*c,120,720,170,4.4,seed=9);g.fill(Polygon(pt(np.linspace(0,2*pi,200))).buffer(30).union(body(0,1.5).buffer(30)),K)
    for k in range(4):
        t0=k*2*pi;q=body(t0,t0+2*pi+.02);g.fill(q)
    g.fill(C(*pt(2*pi*3.6,0),9))
    ds=.018
    for j,t in enumerate(np.arange(.06,2*pi*3.4,ds)):
        pass
    LL=[];
    for t in ribs:
        for i,o in enumerate(np.linspace(-.05,.05,6)):
            p=rib(t+o*1.05,.02,.995);u=np.linspace(0,1,18);sc=np.exp(-b*t);w=sc*np.interp(i,[0,1,2,3,4,5],[7.4,5.6,3.4,1.6,.6,.4])*(.55+.75*np.abs(u-.45)**1.0*1.6)
            if w.max()>.5:LL.append((p,np.maximum(w,.35)))
    g.ribs(LL,K)
    LT=[]
    for t in ribs:
        sc=np.exp(-b*t);
    g.ribs([(pt(th),np.linspace(9,2,N))],K);g.ribs([(pt(th,.985),np.linspace(3,.8,N))],S)
    m=Polygon([*A([pt(-.0+.16*np.sin(pi*u*.9)-.10*u,inn+(1-inn)*u) for u in np.linspace(0,1,20)]),*A([pt(.16*np.sin(pi*u*.9)-.10*u+.13*np.sin(pi*u),inn+(1-inn)*u) for u in np.linspace(1,0,20)])]).buffer(0);g.fill(m.buffer(4),K);g.contour(m.buffer(4),4,l=(.2,.2),c=S)
    r=R_(3)
    for x,y in((100,110),(130,880),(900,890),(900,100),(110,640),(250,120),(290,900)):star(g,x,y,r.uniform(16,34))
    g.save('41c')
def leafp(a,d,L,w):
    d=d/np.hypot(*d);n=A([-d[1],d[0]]);s=np.linspace(0,1,14);h=w*np.sin(pi*s);p=a+np.outer(s*L,d);return Polygon(np.vstack([p+h[:,None]*n,(p-h[:,None]*n)[::-1]])).buffer(0)
def n42():
    r=276;c1,c2=A([500,500-r/2]),A([500,500+r/2]);A1,A2=C(*c1,r),C(*c2,r);le=A1.intersection(A2);up=A1.difference(A2);lo=A2.difference(A1)
    step(42,'a',lambda g:[ring_(g,c1,r,9,K),ring_(g,c2,r,9,K),ring_(g,O,r/2,7,K),sgn(g,[c1,c2],3,K),sgn(g,[(500-r*.866,500),(500+r*.866,500)],3,K)])
    step(42,'b',lambda g:[ring_(g,c1,r,10,K),ring_(g,c2,r,10,K),g.contour(le,14,l=(0,0)),ring_(g,O,112,12,K),g.fill(C(*O,46),K),g.contour(C(500,196,70).difference(C(500,170,62)),9,l=(0,0))]+[sgn(g,[pol(120,t),pol(134,t)],6,K) for t in np.linspace(0,2*pi,24,endpoint=False)])
    g=G();black(g,25);rays(g,500,500,300,700,150,5.4,seed=5);g.fill(A1.union(A2).buffer(26),K);[ring_(g,c,r+13,4) for c in(c1,c2)];g.fill(A1.union(A2).buffer(6),K);ring_(g,c1,r,8);ring_(g,c2,r,8)
    uq=up.buffer(-12);g.eng(uq,[A([pol(100,t),pol(520,t)]) for t in np.linspace(pi,2*pi,64)],lambda p:np.clip((np.hypot(p[:,0]-500,p[:,1]-500)-140)/300,.1,.8)*(np.hypot(p[:,0]-500,p[:,1]-205)>78),6,S)
    cr=C(500,205,58).difference(C(500,182,50));g.fill(cr);star(g,500,176,30)
    lq=lo.buffer(-12);g.eng(lq,[A([(x,y+9*np.sin(x*.05+y*.06)+3*np.sin(x*.021-y*.04)) for x in np.linspace(200,800,160)]) for y in np.arange(560,930,12)],lambda p:np.clip(.75-(np.abs(p[:,0]-500)/330)+.25*np.sin(p[:,0]*.03+p[:,1]*.12),.05,1),8.5,S)
    fl_=C(500,800,46);g.fill(fl_.buffer(9),K);g.fill(fl_);g.eng(fl_,[A([(440,y),(560,y)]) for y in np.arange(752,850,9)],lambda p:np.clip((p[:,1]-770)/70,0,.8),6)
    g.fill(le.buffer(5),K);g.fill(le.buffer(-9));il=le.buffer(-9);g.eng(il,con(300,8),lambda p:np.clip((np.hypot(p[:,0]-500,(p[:,1]-500)*1.5)-120)/160-.1*(p[:,1]>500)+.4*(p[:,1]<440),0,.85),6)
    g.fill(C(*O,124),K);g.fill(C(*O,113));L=[]
    rr=R_(6)
    for t in np.linspace(0,2*pi,150,endpoint=False):L.append((A([pol(110,t),pol(rr.uniform(70,88),t+.03)]),A([4.4,.5])));L.append((A([pol(50,t),pol(rr.uniform(60,76),t)]),A([3.6,.5])))
    g.ribs(L,K);ring_(g,O,82,2,K)
    for i in range(12):g.fill(petal(i*pi/6,50,82,6.4),K)
    g.fill(C(*O,50),K);sc=hexc(14,2)
    [ring_(g,c,14,1.7) for c in hexc(14,1)];g.fill(C(536,462,13));g.fill(C(468,540,6))
    for s in(1,-1):g.fill(petal(0 if s>0 else pi,250,330,13,O));star(g,500+s*372,500,40)
    for i in range(5):
        for s in(1,-1):x,y=500+s*(300+i*26),0
    [star(g,x,y,28) for x,y in((92,92),(908,92),(92,908),(908,908))];g.save('42c')
ph=(1+5**.5)/2
SOL={'tetra':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],'cube':list(itertools.product((1,-1),repeat=3)),'octa':[(s*(i==0),s*(i==1),s*(i==2)) for i in range(3) for s in(1,-1)],'icosa':[q for a in(1,-1) for b in(1,-1) for q in((0,a,b*ph),(a,b*ph,0),(b*ph,0,a))],'dodeca':list(itertools.product((1,-1),repeat=3))+[q for a in(1,-1) for b in(1,-1) for q in((0,a/ph,b*ph),(a/ph,b*ph,0),(b*ph,0,a/ph))]}
def solid(k,x,y,r,ax,ay,az=0):
    V=A(SOL[k],float);V/=np.linalg.norm(V[0]);cx,sx,cy,sy,cz,sz=np.cos(ax),np.sin(ax),np.cos(ay),np.sin(ay),np.cos(az),np.sin(az);V=V@A([[1,0,0],[0,cx,sx],[0,-sx,cx]])@A([[cy,0,sy],[0,1,0],[-sy,0,cy]])@A([[cz,sz,0],[-sz,cz,0],[0,0,1]]);h=ConvexHull(V);F={}
    for s,e in zip(h.simplices,h.equations):F.setdefault(tuple(np.round(e[:3],3)+0.),set()).update(s)
    o=[]
    for n,i in F.items():
        i=list(i);n=A(n);p=V[i];m=p.mean(0);u=p[0]-m;u/=np.linalg.norm(u);v=np.cross(n,u);i=[i[j] for j in np.argsort(np.arctan2((p-m)@v,(p-m)@u))];o.append((n,Polygon(A([x,y])+r*V[i][:,:2]*[1,-1])))
    return o
SP=[('icosa',500,486,262,.36,.0,0),('tetra',186,196,112,.5,.5,.2),('cube',814,196,108,.5,.62,0),('octa',186,790,112,.36,.42,0),('dodeca',814,790,108,.3,.35,0)]
def n43():
    F=[(k,x,y,r,solid(k,x,y,r,*a)) for k,x,y,r,*a in SP];sil=lambda q:unary_union([f for n,f in q if n[2]>1e-6])
    step(43,'a',lambda g:[ring_(g,(x,y),r,7,K) for _,x,y,r,_ in F]+[sgn(g,[*sil(q).exterior.coords],6,K) for *_,q in F]+[sgn(g,[(x-r,y),(x+r,y)],2.5,K) for _,x,y,r,_ in F])
    step(43,'b',lambda g:[g.contour(f,11 if r>200 else 8,l=(0,0)) for _,_,_,r,q in F for n,f in q if n[2]>1e-6])
    g=G();black(g,26);rays(g,500,486,290,700,140,5.4,seed=6)
    for k,x,y,r,q in F:
        g.fill(C(x,y,r+(26 if r>200 else 20)),K);ring_(g,(x,y),r+(14 if r>200 else 10),3.4)
        if r>200:ring_(g,(x,y),r+24,7)
        L=A([-.5,.65,.6]);L/=np.linalg.norm(L)
        for i,(n,f) in enumerate(q):
            if n[2]<=.04 or f.buffer(-4).is_empty:continue
            b=max(0,n@L);f2=f.buffer(-2.6 if r>200 else -2.2,join_style=2);t=np.clip(1.0-b*1.02,0,.9);an=np.arctan2(-n[1],n[0])+pi/2;m=f.centroid
            if t>.62:g.eng(f2,par(an,8 if r>200 else 6.5,cx=x,cy=y,R=r*1.3),lambda p,t=t:np.full(len(p),1.25-t),6.4 if r>200 else 4.6,S);g.contour(f2,2.6,l=(0,0),c=S)
            else:g.fill(f2);g.eng(f2,par(an,8 if r>200 else 6.5,cx=x,cy=y,R=r*1.3),lambda p,t=t,m=m:np.clip(t+.0025*((p[:,0]-m.x)+(p[:,1]-m.y)),0,.85),7.4 if r>200 else 5.4)
    for x in(420,460,500,540,580):pass
    [star(g,x,y,z) for x,y,z in((500,92,34),(500,900,34),(92,490,30),(908,490,30),(350,850,16),(650,850,16),(350,130,14),(650,130,14))];g.save('43c')
if __name__=='__main__':
    ks=sys.argv[1:] or [str(i) for i in range(38,44)]
    for k in ks:globals()['n'+k]()
    shoot([k+z for k in ks for z in 'abc'],'/tmp/geo.png')
