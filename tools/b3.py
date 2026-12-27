exec(open('lib2.py').read())
NS={}
def grab(name,fn):   # reuse an earlier drawing without its background
    out={}
    env=dict(globals());code=open(name).read()
    code=code[code.index('def '):code.rindex("if __name__")] if '__main__' in code else code[code.index('def moon():'):code.index('for f in(moon,')]
    env.update(ground=lambda g,*a,**k:None,rays=lambda *a,**k:None,sprig=lambda *a,**k:None,sky=lambda *a,**k:None,star=lambda *a,**k:None,crescent=lambda g,*a,**k:Point(0,0).buffer(1),bigmoon=lambda g,*a,**k:Point(0,0).buffer(1),step=lambda n,k,f:out.__setitem__(k,(lambda gg:(f(gg),''.join(gg.o))[1])(G())),steps=lambda *a,**k:None)
    class H(G):
        def save(s,n,bg=None):out[n[-1]]=''.join(s.o)
    env['G']=H;exec(code,env);env[fn]();return out,env
def crossings(ST):
    X=[]
    ls=[(i,j) for i,s in enumerate(ST) for j in range(len(s[0])-1)];P0=A([ST[i][0][j] for i,j in ls]);P1=A([ST[i][0][j+1] for i,j in ls])
    tr=shapely.STRtree([LineString([a,b]) for a,b in zip(P0,P1)]);Q=tr.query([LineString([a,b]) for a,b in zip(P0,P1)],predicate='intersects').T
    for a,b in Q:
        if a>=b:continue
        (i,j),(k,l)=ls[a],ls[b]
        n=len(ST[i][0])-1
        if i==k and (abs(j-l)<4 or (ST[i][2] and n-abs(j-l)<4)):continue
        q=LineString([P0[a],P1[a]]).intersection(LineString([P0[b],P1[b]]))
        if q.is_empty:continue
        c=q.centroid
        if all(np.hypot(c.x-x[4],c.y-x[5])>5 for x in X):X.append((i,j,k,l,c.x,c.y))
    vis={};al={}
    for x,(i,j,k,l,*_) in enumerate(X):al.setdefault(i,[]).append((j,x,0));al.setdefault(k,[]).append((l,x,1))
    for v in al.values():v.sort()
    over={}
    for s in range(len(X)):
        if s in over:continue
        over[s]=0;st=[s]
        while st:
            x=st.pop()
            for i,v in al.items():
                for a,(j,y,w) in enumerate(v):
                    if y!=x:continue
                    up=over[x]==w
                    for d in(1,-1):
                        b=a+d
                        if ST[i][2]:b%=len(v)
                        if 0<=b<len(v):
                            _,z,wz=v[b]
                            if z not in over:over[z]=wz if not up else 1-wz;st.append(z)
    return X,al,over
def weave(g,ST,deco,halo=8,edge=6):
    # ST: list of (points, widths, closed). deco(g,i,poly,pts,w) shades one stretch.
    X,al,over=crossings(ST)
    def draw(i,a,b,mode=2):
        p,w,c=ST[i];n=len(p)-1
        idx=(np.arange(a,b+1)%n if c else np.arange(max(a,0),min(b,n)+1))
        if len(idx)<3:return
        q=ribbon(p[idx],w[idx]);k=idx if mode==0 else idx[2:-2]
        if mode!=1 and len(k)>2:g.fill(ribbon(p[k],w[k]+2*halo+2*edge),K)
        if mode!=0:g.fill(q);deco(g,i,q,p[idx],w[idx],idx/n)
    for i,(p,w,c) in enumerate(ST):
        n=len(p)-1;L=60
        for a in range(0,n,L):draw(i,a,min(a+L+2,n) if not c else a+L+2,0)
    for i,(p,w,c) in enumerate(ST):
        n=len(p)-1;L=60
        for a in range(0,n,L):draw(i,a,min(a+L+2,n) if not c else a+L+2,1)
        q=ribU(p[[0,-1]],w[[0,-1]]) if not c else None
    for x,(i,j,k,l,cx,cy) in enumerate(X):
        o=over[x];s,t=(i,j) if o==0 else (k,l);wo=(ST[k] if o==0 else ST[i])[1][l if o==0 else j];p,w,c=ST[s];sp=np.hypot(*(p[2]-p[1]))
        v=[a for a in al[s]];js=[a[0] for a in v];me=min(range(len(js)),key=lambda z:(v[z][1]!=x,abs(js[z]-t)));n=len(p)-1
        r=wo*.5+halo+edge+6;gap=1e9
        for d in(1,-1):
            z=me+d
            if c:z%=len(js)
            if 0<=z<len(js) and z!=me:
                q=abs(js[z]-t);q=min(q,n-q) if c else q;gap=min(gap,q*sp)
        r=min(r*1.15,gap*.5) if gap<1e8 else r*1.15;m=max(4,int(r/sp));draw(s,t-m,t+m)
    return X
def edges(g,q,p,w,k=6):
    n=nrm(p)
    for s in(1,-1):g.ribs([(p+n*(w[:,None]*.5*s),np.full(len(p),float(k)))])
def cl(p,s=3):q=res(p,s);q[-1]=q[0];return q
def twist():
    N=1600;t=np.linspace(0,2*pi,N);k=7;R0,Am=300,66
    P=[np.c_[500+(R0+s*Am*np.sin(k*t))*np.cos(t-pi/2),500+(R0+s*Am*np.sin(k*t))*np.sin(t-pi/2)] for s in(1,-1)]
    ST=[(cl(p),np.full(len(cl(p)),62.),True) for p in P]
    step(22,'a',lambda g:pencil(g,[circ(500,500,300),*[p[::6] for p in P]],o=.85,w=11))
    def d0(g,i,q,p,w,u):edges(g,q,p,w,11)
    def b(g):weave(g,ST,d0,2,4)
    step(22,'b',b)
    g=G();ground(g,seed=41);rays(g,500,500,398,640,150,3)
    def d1(g,i,q,p,w,u):
        n=nrm(p)
        if i==0:   # spun thread
            d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];ds=np.round(u*(len(ST[0][0])-1)).astype(int);L=[]
            for a in range(len(p)):
                if ds[a]%4==0:
                    v=np.linspace(-.5,.5,9);L.append((p[a]+np.outer(v*w[a],n[a])+np.outer(np.sin(v*pi)*17,d[a]),np.full(9,4.4)*np.clip(1.15-abs(v+.12)*1.3,.3,1)))
            g.ribs(L)
        else:      # snake
            g.ribs([(p+n*(w*.0)[:,None],w*.62)]);ds=np.round(u*(len(ST[1][0])-1)).astype(int);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None]
            for a in range(len(p)):
                if ds[a]%9==4 and 2<a<len(p)-2:
                    g.fill(Polygon([p[a]+d[a]*11,p[a]+n[a]*15,p[a]-d[a]*11,p[a]-n[a]*15]))
                if ds[a]%5==0:
                    for s in(1,-1):g.ribs([(A([p[a]+n[a]*s*w[a]*.33,p[a]+n[a]*s*w[a]*.5+d[a]*4]),A([3.,3.]))])
        edges(g,q,p,w,5)
    weave(g,ST,d1,7,3)
    M=Point(500,500).buffer(150);ray_=[];crescent(g,470,500,112)
    star(g,545,470,40);star(g,600,560,18);star(g,560,400,14);dots(g,[(590,510,4),(530,540,4),(620,480,3.5)])
    for x,y in((95,95),(905,95),(95,905),(905,905)):star(g,x,y,40)
    g.save('22c')
def chain():
    ys=np.linspace(70,930,1200);nn=4;yk=[286.8,500,713.3]
    f=np.sin(pi*(ys-73.5)/213.3);am=132*np.clip((ys-70)/50,0,1)**.5*np.clip((930-ys)/50,0,1)**.5
    l=np.c_[500+am*f,ys];r=np.c_[500-am*f,ys]
    band=np.vstack([l,r[::-1]]);band=cl(np.vstack([band,band[:1]]))
    ST=[(band,np.full(len(band),40.),True)]
    for y in yk:q=cl(np.c_[500+104*np.cos(np.linspace(0,2*pi,300)),y+104*np.sin(np.linspace(0,2*pi,300))]);ST.append((q,np.full(len(q),34.),True))
    step(23,'a',lambda g:pencil(g,[circ(500,y,104) for y in yk]+[l[::12],r[::12]],o=.85,w=11))
    step(23,'b',lambda g:weave(g,ST,lambda g,i,q,p,w,u:edges(g,q,p,w,10),1,4))
    g=G();ground(g,seed=42)
    rays(g,500,500,190,640,150,3,avoid=box(320,30,680,970))
    def d(g,i,q,p,w,u):
        n=nrm(p);dd=np.gradient(p,axis=0);dd/=np.hypot(*dd.T)[:,None];ds=np.round(u*(len(ST[i][0])-1)).astype(int)
        if i==0:
            g.ribs([(p,w*.52)]);[g.fill(Point(*p[a]).buffer(6.2,quad_segs=6)) for a in range(len(p)) if ds[a]%7==0 and 1<a<len(p)-1]
        else:
            L=[(np.linspace(p[a]+n[a]*w[a]*.5,p[a]-n[a]*w[a]*.5,6)+np.outer(np.linspace(0,14,6),dd[a]),np.full(6,4.4)*np.linspace(1,.55,6)) for a in range(len(p)) if ds[a]%3==0];g.ribs(L)
        edges(g,q,p,w,5)
    weave(g,ST,d,7,3)
    for i,y in enumerate((150,360,570,780)):   # eight small rings dripping away
        for s in(1,-1):
            x=500+s*(250+(i%2)*70);c=Point(x,y+40);g.fill(c.buffer(60),K);rg=c.buffer(44).difference(c.buffer(25));g.fill(rg);g.eng(rg,[A([(x+rr*np.cos(a),y+40+rr*np.sin(a)) for rr in(24,46)]) for a in np.arange(0,2*pi,.17)],shade(rg,(16,12),.3),4.4)
            P0=P([(x,y-62),(x+9,y-34),(x,y-24),(x-9,y-34)],n=4);g.fill(P0.buffer(6),K);g.fill(P0)
    for x,y in((90,100),(910,100),(90,905),(910,905),(330,65),(670,65)):star(g,x,y,30 if x in(90,910) else 14)
    g.save('23c')
def beast():
    sp=res(spl([(318,262),(420,196),(560,180),(700,232),(778,340),(740,460),(610,520),(450,540),(300,600),(222,712),(270,830),(400,874),(540,820),(610,690),(600,540),(520,410),(400,370),(280,420),(170,520),(120,650)],n=20),3);t=np.linspace(0,1,len(sp));w=np.interp(t,[0,.06,.2,.45,.6,.8,.93,1],[56,62,74,66,60,40,18,6])
    leg=res(spl([(752,292),(850,300),(905,420),(850,560),(740,640),(690,760),(760,860),(860,850)],n=20),3);u=np.linspace(0,1,len(leg));lw=np.interp(u,[0,.1,.6,1],[44,40,24,16])
    rib=res(spl([(100,770),(150,690),(230,560),(370,480),(500,600),(480,750),(360,750),(330,630),(420,450),(560,330),(700,300),(850,170)],n=20),3);v=np.linspace(0,1,len(rib));rw=np.interp(v,[0,.1,.9,1],[8,22,20,6])
    ST=[(rib,rw,False),(leg,lw,False),(sp,w,False)]
    d=sp[0]-sp[6];a=np.arctan2(d[1],d[0]);T=lambda p:tf(p,*sp[0],a,m=-1)
    HD=Polygon(T(spl([(-14,-32),(26,-52),(72,-50),(120,-30),(168,-22),(196,-6),(186,14),(150,16),(118,30),(70,44),(24,40),(-14,28)],n=8))).buffer(0)
    LP=[T(spl([(186,8),(200,34),(182,62),(150,64)])),T(spl([(40,-46),(10,-84),(-40,-96),(-86,-74)]))]
    step(24,'a',lambda g:pencil(g,[sp[::9],leg[::9],A(HD.exterior.coords)],o=.85,w=11))
    def head(g,f):
        for p in LP:g.ribs([(p,np.linspace(24,10,len(p))+14)],K);g.ribs([(p,np.linspace(20,7,len(p)))],S)
        if not f:
            for p in LP:
                n=nrm(p);W=np.linspace(20,7,len(p))[:,None]/2;g.ribs([(p+n*W*s,np.full(len(p),6.)) for s in(1,-1)])
        g.fill(HD.buffer(9),K);g.fill(HD)
        e=Polygon(T(leafshape(92,21)*[1,1]+[34,-4])).buffer(0);g.fill(e.buffer(8),K) if f else None;g.fill(e);g.contour(e,7,l=(0,0));g.fill(Point(*T([(72,-4)])[0]).buffer(10),K)
        if f:g.eng(HD.difference(e.buffer(12)),[T([(x,-60),(x+10,60)]) for x in np.arange(-20,210,8)],lambda q:np.clip(1-shapely.distance(shapely.points(q),HD.exterior)/15,0,.85),4.4);
        g.contour(HD,6 if f else 11,l=(0,0))
    def foot(g,f):
        x,y=leg[-1]
        for z in((44,-26),(56,2),(40,28)):g.ink([(x-6,y),(x+z[0]*.6,y+z[1]*.5),(x+z[0],y+z[1])],22,K,ends=(1,.5));g.ink([(x-6,y),(x+z[0]*.6,y+z[1]*.5),(x+z[0],y+z[1])],12,S,ends=(1,.4))
    def b(g):weave(g,ST,lambda g,i,q,p,w,u:edges(g,q,p,w,9),1,4);head(g,0);foot(g,0)
    step(24,'b',b)
    g=G();ground(g,seed=43)
    ST1=P([(88,968),(70,640),(86,330),(190,120),(420,48),(640,58),(850,150),(930,380),(938,680),(914,968)],n=14).intersection(box(26,26,974,974))
    r=R_(6);D=[]
    for _ in range(5200):
        x,y=r.uniform(60,945),r.uniform(40,970);z=Point(x,y)
        if not ST1.contains(z):continue
        e=ST1.exterior.distance(z)
        if r.random()<.10+.8*np.clip(1-e/70,0,1)**1.5:D.append((x,y,r.uniform(1.2,2.9)))
    rays(g,500,460,440,640,130,3,avoid=ST1.buffer(16))
    dots(g,D,S);g.contour(ST1,7,S,l=(0,0))
    def dd(g,i,q,p,w,u):
        n=nrm(p);ds=np.round(u*(len(ST[i][0])-1)).astype(int);h=np.gradient(p,axis=0);h/=np.hypot(*h.T)[:,None]
        if i==2:
            g.ribs([(p+n*(w*s)[:,None],np.full(len(p),3.6)) for s in(.30,-.30)]);L=[]
            for a in range(len(p)):
                if ds[a]%3==0:
                    L.append((np.linspace(p[a]-n[a]*w[a]*.5,p[a]-n[a]*w[a]*.31,4)+np.outer(np.linspace(0,4,4),h[a]),np.full(4,3.4)))
                    L.append((np.linspace(p[a]+n[a]*w[a]*.29,p[a]-n[a]*w[a]*.02,5)+np.outer(np.sin(np.linspace(0,pi/2,5))*7,h[a]),np.linspace(3.8,.6,5)))
            g.ribs(L)
        elif i==1:g.ribs([(np.linspace(p[a]-n[a]*w[a]*.5,p[a]+n[a]*w[a]*.1,5),np.linspace(4,.7,5)) for a in range(len(p)) if ds[a]%3==0])
        else:g.ribs([(p,w*.22)])
        edges(g,q,p,w,4)
    weave(g,ST,dd,7,3);head(g,1);foot(g,1)
    for q,z in((sp[np.argmin(((sp-A([752,292]))**2).sum(1))],1),(sp[int(.62*len(sp))],-1)):   # hip spirals
        t_=np.linspace(0,3.4*pi,70);R=27*(1-t_/(3.7*pi));g.fill(Point(*q).buffer(33),K);g.fill(Point(*q).buffer(29));g.ribs([(np.c_[q[0]+R*np.cos(t_),q[1]+z*R*np.sin(t_)],np.full(70,4.6))])
    g.save('24c')
E8={'f':[[(0,0),(0,1)],[(0,.38),(.38,.05)],[(0,.68),(.38,.35)]],'u':[[(0,0),(0,1)],[(0,0),(.4,.3)],[(.4,.3),(.4,1)]],'th':[[(0,0),(0,1)],[(0,.25),(.34,.48)],[(.34,.48),(0,.72)]],'a':[[(0,0),(0,1)],[(0,0),(.38,.28)],[(0,.32),(.38,.6)]],'r':[[(0,0),(0,1)],[(0,0),(.34,.22)],[(.34,.22),(0,.46)],[(0,.46),(.38,1)]],'k':[[(.36,.2),(0,.5)],[(0,.5),(.36,.8)]],'g':[[(0,0),(.45,1)],[(.45,0),(0,1)]],'w':[[(0,0),(0,1)],[(0,0),(.34,.24)],[(.34,.24),(0,.48)]],'h':[[(0,0),(0,1)],[(.44,0),(.44,1)],[(0,.36),(.44,.62)]],'n':[[(.2,0),(.2,1)],[(0,.36),(.42,.62)]],'i':[[(.1,0),(.1,1)]],'t':[[(.22,0),(.22,1)],[(.22,0),(0,.3)],[(.22,0),(.44,.3)]],'b':[[(0,0),(0,1)],[(0,0),(.32,.25)],[(.32,.25),(0,.5)],[(0,.5),(.32,.75)],[(.32,.75),(0,1)]],'l':[[(0,0),(0,1)],[(0,0),(.36,.3)]],'m':[[(0,0),(0,1)],[(.46,0),(.46,1)],[(0,0),(.46,.42)],[(.46,0),(0,.42)]],'e':[[(0,0),(0,1)],[(.46,0),(.46,1)],[(0,0),(.23,.28)],[(.23,.28),(.46,0)]]}
def runes():
    SX=P([(262,905),(248,640),(262,360),(330,180),(470,96),(610,108),(716,220),(752,420),(748,680),(738,905)],n=14);IN=SX.buffer(-74)
    x,y,h=500,300,440;SG=[[(x,y),(x,y+h)],[(x,y+4),(x-118,y+112)],[(x,y+140),(x-118,y+248)],[(x,y+4),(x+112,y+108)],[(x+112,y+108),(x,y+212)]]
    AFF=lambda p:(A(p,float)-A([500,905]))*.86+A([500,905]);SX=Polygon(AFF(A(SX.exterior.coords)));IN=SX.buffer(-66);SG=[AFF(q) for q in SG];x,y=SG[0][0];TP=AFF([(612,408)])[0]
    step(25,'a',lambda g:pencil(g,[A(SX.exterior.coords),*SG],o=.85,w=11))
    def cut(g,w,c=K):
        for s in SG:g.fill(LineString(s).buffer(w/2,cap_style=2,join_style=2),c)
        g.fill(Point(x,y+4).buffer(w/2),c);g.fill(Point(*TP).buffer(w/2),c)
    step(25,'b',lambda g:(outline(g,[SX],15),g.contour(IN,9,l=(0,0)),cut(g,34)))
    g=G();ground(g,seed=44);rays(g,500,520,300,660,140,3,avoid=SX.buffer(20).union(unary_union([Point(500+400*np.cos(pi*1.10+i*pi*.1),510+410*np.sin(pi*1.10+i*pi*.1)).buffer(44) for i in range(9)])))
    for i in range(9):
        a=pi*1.10+i*pi*.8/8;crescent(g,500+400*np.cos(a),510+410*np.sin(a),29)
    g.fill(SX.buffer(10),K);g.fill(SX);ss=shade(SX,(70,40),0);BND=SX.buffer(-12).difference(SX.buffer(-62))
    r=R_(8);L=[]
    for o in np.arange(-420,480,10):
        q=np.linspace(60,930,140);L.append(np.c_[500+o+14*np.sin(q/70+o/50)+6*np.sin(q/23+o/17),q])
    g.eng(IN.buffer(2),L,lambda p:np.clip(.22+.55*np.sin(p[:,1]/31+p[:,0]/17)*np.sin(p[:,0]/29)+.5*ss(p),0,.8),5.6)
    g.fill(SX.buffer(-10).difference(IN.buffer(3)),K);g.contour(IN.buffer(3),5,S,l=(0,0))
    path=SX.buffer(-41).exterior;ks=list(E8);n=int(path.length/44);r=R_(12)
    for i in range(n):
        s=(i+.5)/n*path.length;c=path.interpolate(s);e=path.interpolate((s+3)%path.length);d=A([e.x-c.x,e.y-c.y]);d/=np.hypot(*d);m=A([-d[1],d[0]]);
        sg=1 if shapely.is_ccw(path) else -1;inn=Point(c.x+m[0]*20,c.y+m[1]*20);s_=1 if IN.distance(inn)<IN.distance(c) else -1;dn=m*s_   # feet point inward
        rt=A([dn[1],-dn[0]]);K_=ks[r.integers(len(ks))]
        for a,b in E8[K_]:
            q=[A([c.x,c.y])+rt*(px-.2)*42+dn*(py-.5)*42 for px,py in(a,b)];g.ribs([(A(q),A([6.4,6.4]))],S)
    cut(g,60,S);cut(g,40)
    for s in SG:
        p=A(s,float);d=p[1]-p[0];d/=np.hypot(*d);m=A([-d[1],d[0]]);m=m if m@A([-.6,-.8])>0 else -m;g.ribs([(np.linspace(p[0]+m*9+d*16,p[1]+m*9-d*16,12),np.full(12,4.))],S)
    g.contour(SX,8);gs=box(26,880,974,974);g.fill(gs,K);grass(g,880,420,9,92);mush_(g,196,905,1.25);mush_(g,820,915,1);mush_(g,866,930,.7);sky(g,6,6,SX.buffer(170).union(box(0,800,1000,1000)),nd=10);g.save('25c')
def mush_(g,x,y,k):
    c=P([(x-34*k,y),(x-26*k,y-24*k),(x,y-36*k),(x+26*k,y-24*k),(x+34*k,y),(x,y+5*k)],n=6);s=P([(x-7*k,y),(x-10*k,y+40*k),(x+10*k,y+40*k),(x+7*k,y)],n=4)
    for q in(s,c):g.fill(q.buffer(5),K);g.fill(q)
    for a,b_,z in((-.4,.3,5),(.3,.45,5),(0,.75,4),(.62,.16,3)):g.fill(Point(x+34*k*a,y-34*k*b_).buffer(z*k),K)
b2=dict(globals());_c=open('b2.py').read();exec(_c[_c.index('def bird('):_c.index('def window():')],b2)
def ravens():
    B=b2['bird']();k=.585;T=lambda p:(A(p,float)-A([834,344]))*k+A([470,372]);BL=af.translate(af.scale(B,k,k,origin=(834,344)),470-834,372-344);BR_=fl(BL)
    br=res(spl([(30,690),(180,652),(330,640),(500,664),(670,640),(820,652),(970,690)]),3);bw=np.full(len(br),36.)
    step(26,'a',lambda g:pencil(g,[[(500,60),(500,930)],circ(500,430,330)]+[f(z) for f in(A,mirp) for z in(T(A(af.rotate(Polygon(ell(440,520,230,125)),-42).exterior.coords)),T(circ(605,312,76)),T([(672,262),(834,342),(668,362)]),T([(330,640),(118,812)]))]+[br[::12]],o=.85,w=9))
    def lg(g,m):
        for l in b2['LEGS']:
            p=T(l);p=mirp(p) if m else p;g.ink(p,12,K,ends=(1,.7));x,y=p[-1];s=-1 if m else 1
            for d in((30,4),(16,12),(-20,8)):g.ink([(x,y),(x+s*d[0]*.6,y+d[1]*.3),(x+s*d[0],y+d[1])],7,K,ends=(1,.3))
    step(26,'b',lambda g:(outline(g,[BL,BR_],12),lg(g,0),lg(g,1),g.contour(ribbon(br,bw),10,l=(0,0)),[g.fill(Point(*f(T([(640,292)]))[0]).buffer(6.5),K) for f in(A,mirp)]))
    g=G();ground(g,seed=45);M=bigmoon(g,500,420,372,.7,seed=5);g.fill(ribU(br,bw+16),K);lg(g,0);lg(g,1);g.fill(BL,K);g.fill(BR_,K)
    # left raven: rows of scale feathers and long wing blades
    ax=T([(600,300)])[0];ti=T([(130,800)])[0];d=(ti-ax)/np.hypot(*(ti-ax));m=A([-d[1],d[0]]);Lb=np.hypot(*(ti-ax));a0=np.arctan2(d[1],d[0]);IB=BL.buffer(-5)
    for i,s in list(enumerate(np.arange(Lb*.60,30,-19))):
        for o in np.arange(-120,121,25):
            c=ax+d*s+m*(o+(i%2)*12.5);f=Polygon(tf(leafshape(40,11.5),*c,a0));f=f.intersection(IB)
            if f.is_empty or f.area<120:continue
            g.fill(f.buffer(3).intersection(IB),K);r_=f.difference(af.translate(f,-d[0]*6,-d[1]*6));g.fill(r_)
            g.ribs([(tf(np.c_[np.linspace(6,30,5),np.zeros(5)],*c,a0),np.linspace(2.4,.8,5))],S)
    for o in np.linspace(-34,40,6):
        c=ax+d*Lb*.50+m*o;f=Polygon(tf(leafshape(Lb*.52,10),*c,a0+(.02-o*.0022))).intersection(IB);g.fill(f.buffer(3).intersection(IB),K);g.fill(f.boundary.buffer(1.9).intersection(IB));
    # right raven: fine hair-like strokes
    def dr(p):return np.full(len(p),pi-a0)+.22*np.sin(p[:,1]/60)
    hair(g,BR_.buffer(-6).intersection(box(560,0,1000,1000)),dr,lambda p:26+30*np.clip((p[:,1]-300)/200,0,1),lambda p:np.clip(.62+.12*np.sin((p[:,0]+p[:,1]*1.3)/34),0,1),760,4.4,S,seed=4,bend=.05)
    for f in(A,mirp):
        e=f(T([(640,292)]))[0];g.fill(Point(*e).buffer(8));g.fill(Point(*e).buffer(4.4),K);g.ink(f(T([(690,300),(760,312),(812,334)])),4.4,S,ends=(.1,.1));g.ink(f(T([(664,331),(740,331),(826,344)])),2.6,S)
    BRR=ribbon(br,bw);g.fill(BRR);g.eng(BRR,[br+nrm(br)*(bw*u)[:,None] for u in np.linspace(-.42,.42,6)],lambda p:np.clip(.35+.3*np.sin(p[:,0]/21)+(p[:,1]-650)/60,0,.9),5);g.contour(BRR,5)
    # below: a hanging knot
    t=np.linspace(0,2*pi,900);kn=np.c_[500+(96+44*np.cos(3*t))*np.cos(2*t+pi/2),806+(96+44*np.cos(3*t))*np.sin(2*t+pi/2)*.86];kn=cl(kn);ST=[(kn,np.full(len(kn),25.),True)]
    g.fill(Point(500,806).buffer(150),K);weave(g,ST,lambda g,i,q,p,w,u:(edges(g,q,p,w,3),g.ribs([(p,w*.2)])),6,2)
    for f in(A,mirp):
        for x,a in((120,1.2),(200,1.9),(300,1.3)):
            y=br[np.argmin(abs(br[:,0]-x)),1]+16
            for z in(-.6,0,.6):p=f([(x,y)])[0];leaf(g,*p,(a+z) if f is A else pi-(a+z),76,16)
    star(g,500,150,44,K);star(g,430,205,13,K);star(g,570,205,13,K);sky(g,9,8,M.buffer(22).union(box(0,630,1000,800)).union(Point(500,806).buffer(165)),nd=12);g.save('26c')
def tree():
    R=[]
    up=[[(516,600),(530,440),(600,350),(720,330),(800,240),(740,130),(620,120),(560,190),(600,270)],[(508,600),(512,400),(560,250),(680,190),(820,200),(890,330),(860,460),(770,470),(730,400),(790,340)],[(526,610),(560,500),(660,430),(780,420),(900,440),(935,520)]]
    dn=[[(518,640),(560,740),(660,770),(770,720),(880,640),(935,520)],[(508,650),(530,790),(620,880),(740,880),(830,800),(800,700),(700,690),(660,760)],[(514,650),(540,830),(640,820),(720,790),(860,770)]]
    ST=[]
    for g_ in(up,dn):
        for i,p in enumerate(g_):
            for f in(A,mirp):
                q=res(spl(f(p),n=20),3);u=np.linspace(0,1,len(q));w=np.interp(u,[0,.15,1],[46,36,9 if (i<2 or g_ is dn and i==2) else 26]);
                if i==2 and g_ is up or i==0 and g_ is dn:w=np.interp(u,[0,.15,1],[46,34,24])
                ST.append((q,w,False))
    J=[]
    for f in(A,mirp):
        q=res(np.vstack([spl(f(up[2]),n=20)[:-1],spl(f(dn[0]),n=20)[::-1]]),3);u=np.linspace(0,1,len(q));J.append((q,np.interp(u,[0,.1,.45,.55,.9,1],[46,34,25,25,34,46]),False))
    ST=[z for z in ST if np.hypot(*(z[0][-1]-A([935,520])))>8 and np.hypot(*(z[0][-1]-A([65,520])))>8]+J
    TRK=halfP([(500,440),(526,446),(545,510),(548,590),(566,650),(622,708),(566,724),(530,716),(500,745)],12)
    starts=[ribU(q[:46],w[:46]) for q,w,c in ST]+[ribU(q[-46:],w[-46:]) for q,w,c in J]
    TB=unary_union([TRK]+starts).buffer(7).buffer(-7)
    SR=unary_union([ribbon(q,w-3) for q,w,c in ST])
    def trunk(g,k,f):
        g.fill(TB);
        if f:
            L=[]
            for o in np.linspace(-1,1,17):
                y=np.linspace(435,750,70);L.append(np.c_[500+o*(44+74*np.clip((y-600)/115,0,1)**2)+3.5*np.sin(y/17+o*5),y])
            g.eng(TRK,L,lambda p:np.clip(.34+.3*np.sin(p[:,1]/14+p[:,0]/6)+.5*np.clip((p[:,0]-508)/34,0,1),0,1),5.6)
            for q,w,c in ST:
                for a in((q[:46],w[:46]),)+(((q[-46:],w[-46:]),) if any(q is z[0] for z in J) else ()):
                    n=nrm(a[0]);g.eng(ribbon(*a).difference(TRK),[a[0]+n*(a[1]*z)[:,None] for z in(-.28,-.05,.2,.38)],lambda z:np.clip(.45+.4*np.sin(z[:,0]/17+z[:,1]/13),0,1),4)
        e=TB.boundary.difference(SR)
        for z in getattr(e,'geoms',[e]):
            if z.length>14:p=res(A(z.coords),3);g.ribs([(p,np.full(len(p),float(k)))])
    step(27,'a',lambda g:pencil(g,[circ(500,510,436),[(470,480),(470,680)],[(530,480),(530,680)]]+[s[0][::10] for s in ST],o=.85,w=9))
    ed=lambda g,i,q,p,w,u:edges(g,q,p,w,7)
    step(27,'b',lambda g:(weave(g,ST,ed,1,3),trunk(g,7,0),g.ink([(500,500),(495,590),(505,690)],5),g.ink([(522,530),(526,600),(540,660)],5),g.ink([(478,530),(474,600),(460,660)],5),g.contour(Point(500,510).buffer(436),12,l=(0,0))))
    g=G();ground(g,seed=46);g.ribs([(circ(500,510,452),np.full(97,5.)),(circ(500,510,436),np.full(97,2.6))],S)
    C=Point(500,510).buffer(434);low=C.intersection(box(0,662,1000,1000));r=R_(3);D=[(500+0*1.,0,0)][:0]
    for _ in range(900):
        x,y=r.uniform(60,940),r.uniform(670,950)
        if low.contains(Point(x,y)):D.append((x,y,r.uniform(1.4,3)))
    dots(g,D);[star(g,x,y,z) for x,y,z in((500,130,34),(440,230,14),(560,232,14),(150,300,16),(850,300,16),(330,250,11),(670,250,11))]
    def d(g,i,q,p,w,u):
        n=nrm(p);g.eng(q,[p+n*(w*z)[:,None] for z in(-.28,-.05,.2,.38)],lambda z:np.clip(.45+.4*np.sin(z[:,0]/17+z[:,1]/13),0,1),4);edges(g,q,p,w,3.4)
    weave(g,ST,d,5,2);trunk(g,4,1)
    kh=P([(500,560),(512,584),(500,610),(488,584)],n=5);g.fill(kh.buffer(4),S);g.fill(kh,K)
    for s in ST[:4]+[(q[:len(q)//2],w,c) for q,w,c in J]:
        q=s[0];nq=len(q)
        for j,u in enumerate(np.linspace(.34,1,9)):
            i=min(int(u*nq),nq-3);dd=q[i+2]-q[i-2];a=np.arctan2(dd[1],dd[0]);z=(1 if j%2 else -1)*.9 if u<1 else 0
            if np.hypot(*(q[i]-A([500,510])))<400:leaf(g,*q[i],a+z,40,10,.1,halo=5)
    # the squirrel with its gossip
    sx,sy=590,560
    g.save('27c')
def wolf():
    h=[(500,322),(548,312),(588,322),(622,250),(668,168),(700,112),(722,190),(738,290),(736,372),(772,440),(752,456),(776,520),(744,524),(752,590),(712,590),(706,660),(664,652),(640,722),(604,712),(586,790),(548,836),(500,848)]
    W=Polygon(np.vstack([A(h,float),mirp(h)[::-1]])).buffer(0).buffer(4).buffer(-4);W=unary_union([halfP(h,6)]).buffer(2)
    EI=Polygon([(628,318),(664,232),(694,168),(712,250),(708,330),(672,358)]).buffer(-3).buffer(3)
    ye=P([(556,478),(590,452),(634,444),(652,452),(628,476),(588,492)],n=6);NO=halfP([(500,700),(528,702),(546,718),(534,742),(512,756),(500,760)],6)
    fr=[box(70,70,930,930)]
    # twisted border, broken by one ear
    def side(p0,p1,k):
        n=int(np.hypot(*(A(p1)-A(p0)))/2);u=np.linspace(0,1,n);d=(A(p1)-A(p0))/np.hypot(*(A(p1)-A(p0)));m=A([-d[1],d[0]]);b=A(p0)+np.outer(u,A(p1)-A(p0));return [b+np.outer(s*20*np.sin(u*k*pi),m) for s in(1,-1)]
    co=[(100,100),(900,100),(900,900),(100,900),(100,100)];ST=[]
    for a,b_ in zip(co,co[1:]):
        for q in side(a,b_,11):ST.append((q,np.full(len(q),17.),False))
    def border(g,e):
        weave(g,ST,lambda g,i,q,p,w,u:edges(g,q,p,w,e),3 if e<6 else 0,2)
        for x,y in co[:4]:
            q=box(x-32,y-32,x+32,y+32);g.fill(q.buffer(5),K);g.fill(q);g.contour(q,6,l=(0,0));g.fill(Polygon([(x,y-18),(x+18,y),(x,y+18),(x-18,y)]),K)
    sh=A([[1.0,0],[0,1.0]])
    up=lambda q:af.translate(af.scale(q,1.06,1.06,origin=(500,600)),0,-6)
    W,EI_,ye_,NO_=up(W),up(EI),up(ye),up(NO);UT=lambda p:(A(p,float)-A([500,600]))*1.06+A([500,594])
    step(28,'a',lambda g:pencil(g,[A(fr[0].exterior.coords),A(box(130,130,870,870).exterior.coords),[(500,150),(500,870)],circ(500,520,240),UT([(400,680),(450,840),(550,840),(600,680)])]+[f(UT([(590,320),(700,112),(738,370)])) for f in(A,mirp)]+[UT([(340,440),(660,440)]),ell(500,770,46,34)],o=.85,w=11))
    def face(g,lv):
        for f in(0,1):
            m=fl if f else (lambda q:q);g.fill(m(ye_).buffer(7),K);g.fill(m(ye_));g.contour(m(ye_),6,l=(0,0));c=UT([(600,466)])[0];c=mirp([c])[0] if f else c;g.fill(Point(*c).buffer(14.5),K);g.fill(Point(c[0]+4,c[1]-5).buffer(3.6))
        g.fill(NO_,K);g.ink(UT([(488,716),(500,711),(512,716)]),4,S)
        for f in(A,mirp):g.ink(f(UT([(500,760),(512,790),(546,796),(580,776)])),7,ends=(1,0))
    def b(g):
        border(g,8);outline(g,[W],14);g.fill(EI_,K);g.fill(fl(EI_),K);face(g,0)
        for f in(A,mirp):
            for z in([(540,500),(548,590),(556,680)],[(700,440),(660,540),(610,610)],[(530,350),(560,400),(640,410)]):g.ink(f(UT(z)),7,ends=(0,0))
    step(28,'b',b)
    g=G();ground(g,seed=47,n=0);q=box(140,140,860,860);
    crescent(g,212,226,50);[star(g,x,y,z) for x,y,z in((500,196,30),(420,240,13),(580,240,13),(800,700,18),(200,700,18),(210,800,12),(790,800,12))];dots(g,[(x,y,3.6) for x,y in((180,420),(820,430),(360,180),(640,170),(250,620),(760,620),(330,830),(670,830))])
    border(g,3.6);g.fill(W.buffer(10),K);g.fill(W)
    H=W.intersection(box(500,0,1000,1000));mk=unary_union([up(P(z,n=6)) for z in([(556,350),(640,340),(716,420),(700,470),(660,430),(590,430),(540,470),(520,420)],[(700,470),(716,560),(660,640),(620,640),(668,560),(676,500)],[(500,290),(600,300),(650,330),(600,372),(530,420),(530,560),(516,690),(500,690)])])
    lt=up(P([(560,500),(650,500),(664,560),(620,630),(590,700),(560,690),(548,600)],n=6))
    def dirw(p):
        x,y=p[:,0]-500,p[:,1]-600;a=np.arctan2(y-(-10),x);ear=y<-270;return np.where(ear,-1.35,np.where(y<-60,np.arctan2(y*.55-60,x+14),np.arctan2(y*.9+10,x*.9+4)))
    def tone(p):
        k=shapely.contains_xy(mk,p[:,0],p[:,1]);l=shapely.contains_xy(lt,p[:,0],p[:,1]);e=shapely.distance(shapely.points(p),W.exterior);return np.clip(np.where(k,1.,.42)-np.where(l&~k,.3,0)+.35*np.clip(1-e/26,0,1),0,1)
    L=[]
    HR=H.difference(EI_.buffer(6)).difference(ye_.buffer(12)).difference(NO_.buffer(6))
    L=hair(g,HR,dirw,lambda p:24+24*np.clip(abs(p[:,0]-500)/220,0,1),tone,2300,5.4,seed=5,bend=.07)
    g.ribs([(mirp(p),w) for p,w in L])
    for z,f in((EI_,0),(fl(EI_),1)):
        g.fill(z,K);hair(g,z,lambda p,f=f:np.full(len(p),-1.25 if not f else -1.9),lambda p:np.full(len(p),46.),lambda p:np.ones(len(p)),26,5,S,seed=3,bend=.1)
    face(g,1);g.contour(W,4,l=(.3,.3))
    for f in(A,mirp):
        for i in range(5):g.fill(Point(*f(UT([(540+i*9,742+((i*7)%3)*8)]))[0]).buffer(3),K)
    # the thin ribbon that holds him
    p=res(spl([(262,742),(360,800),(500,836),(640,800),(738,742)]),3) if 0 else res(spl([(230,690),(330,790),(500,868),(670,790),(770,690)]),3)
    g.save('28c')
def thumbs():
    m,_=grab('art.py','moth')
    import re
    cells=[(80,70,250,390),(375,70,250,390),(670,70,250,390),(80,535,250,390),(375,535,250,390),(670,535,250,390)]
    bx=[box(x,y,x+w,y+h) for x,y,w,h in cells]
    MW=[P([(520,372),(600,300),(700,235),(905,185),(945,205),(880,400),(790,505),(700,515),(525,450)]),P([(522,440),(700,500),(812,580),(762,715),(672,770),(560,610)]),P([(500,330),(540,400),(526,600),(500,730),(486,600)],n=6)]
    MS=unary_union([sym(MW[0]),sym(MW[1]),sym(MW[2])]);put=lambda q,x,y,k,a=0:af.translate(af.rotate(af.scale(q,k,k,origin=(500,440)),a,origin=(500,440)),x-500,y-440)
    def cres(x,y,r):return Point(x,y).buffer(r).difference(Point(x+r*.42,y-r*.12).buffer(r*.84))
    def fir(x,y,h):return unary_union([Polygon([(x-h*.24*(1-i/4.6),y-h*i/4.6),(x+h*.24*(1-i/4.6),y-h*i/4.6),(x,y-h*(i+1.9)/5)]) for i in range(4)])
    def msh(x,y,k):return P([(x-34*k,y),(x-26*k,y-24*k),(x,y-36*k),(x+26*k,y-24*k),(x+34*k,y),(x,y+5*k)],n=6).union(P([(x-7*k,y-3),(x-10*k,y+44*k),(x+10*k,y+44*k),(x+7*k,y-3)],n=4))
    def flm(x,y,h):return P([(x,y-h),(x+h*.24,y-h*.45),(x+h*.2,y-h*.1),(x,y),(x-h*.2,y-h*.1),(x-h*.24,y-h*.45)],n=6)
    D=[(1,[put(MS,205,190,.25),flm(205,345,60),box(190,352,220,440)],[]),
    (0,[Point(500,210).buffer(92),*[fir(x,455,h) for x,h in((400,120),(445,160),(560,150),(604,110))]],[put(MS,500,220,.17)]),
    (1,[cres(795,150,54),put(MS,800,276,.23,-10),*[msh(x,400,k) for x,k in((722,.9),(872,.8))]],[]),
    (0,[],[put(MS,205,700,.25),*[box(80,y,330,y+8) for y in range(860,920,20)],Point(205,590).buffer(26)]),
    (1,[put(MS,470,650,.22,20),flm(540,830,80),box(520,838,560,915)],[]),
    (1,[Point(795,730).buffer(104),*[Polygon(tf(leafshape(88,13),795+110*np.cos(a),730+110*np.sin(a),a)) for a in np.arange(0,2*pi,pi/8)]],[put(MS,795,735,.2)])]
    step(29,'a',lambda g:pencil(g,[A(q.exterior.coords) for q in bx],o=.85,w=11))
    def b(g):
        for q,(bk,wh,bl) in zip(bx,D):
            g.contour(q,10,l=(0,0))
            for z in wh+bl:
                z=z.intersection(q.buffer(-6))
                for y in getattr(z,'geoms',[z]):
                    if y.geom_type=='Polygon' and y.area>50:g.contour(y,5,l=(0,0))
    step(29,'b',b)
    g=G();ground(g,seed=48,n=0);g.fill(box(40,36,960,964));r=R_(3)
    for i,(q,(bk,wh,bl)) in enumerate(zip(bx,D)):
        e=q.buffer(4);co=A(e.exterior.coords)[:-1]
        if bk:g.fill(q,K)
        c=S if bk else K
        for z in wh:g.fill(z.intersection(q.buffer(-7)),S if bk else K)
        for z in bl:
            z=z.intersection(q.buffer(-7));g.fill(z,(K if bk else (S if i==1 else K)))
        if bk:
            x0,y0,x1,y1=q.bounds;av=unary_union(wh).buffer(14)
            for _ in range(60):
                x,y=r.uniform(x0+14,x1-14),r.uniform(y0+14,y1-14)
                if not av.contains(Point(x,y)):dots(g,[(x,y,r.uniform(1.2,2.8))])
        if i==0:
            for a in np.arange(pi*1.02,pi*1.99,.16):
                p=A([(205+t*np.cos(a),318+t*np.sin(a)) for t in np.linspace(44,215,14)]);k=shapely.contains_xy(q.buffer(-8).difference(put(MS,205,190,.25).buffer(9)),p[:,0],p[:,1]);L=p[k]
                if len(L)>3:g.ribs([(L,np.full(len(L),2.6))],S)
        if i==1:g.eng(q.difference(Point(500,210).buffer(102)).difference(unary_union(wh)),par(0,11,cx=500,cy=260,R=200),lambda p:np.full(len(p),.45),6)
        g.contour(q,8,l=(0,0))
    # the chosen one
    t=np.linspace(0.2,2*pi+.55,120);R=1+.03*np.sin(t*2);g.ribs([(np.c_[205+148*np.cos(t)*R,265+212*np.sin(t)*R],9+4*np.sin(t*1.5))]);g.ribs([(np.c_[205+148*np.cos(t)*R,265+212*np.sin(t)*R],np.full(120,2.2))],S) if 0 else None
    g.save('29c')
def design():
    mo,_=grab('art.py','moth');cd,_=grab('b2.py','candle')
    X0,Y0,X1,Y1=208,64,792,936;FR=box(X0,Y0,X1,Y1)
    T1='translate(500 300) scale(.5) translate(-500 -440)';T2='translate(500 742) scale(.60) translate(-500 -560)'
    pt=lambda p,s,cx,cy,x,y:(A(p,float)-A([cx,cy]))*s+A([x,y])
    M=lambda p:pt(p,.5,500,440,500,300);C=lambda p:pt(p,.60,500,560,500,742)
    env=_
    FW=P([(520,372),(600,300),(700,235),(810,195),(905,185),(945,205),(938,260),(905,330),(880,400),(850,465),(790,505),(700,515),(600,495),(525,450)]);HW=P([(522,440),(600,480),(700,500),(785,520),(812,580),(800,650),(762,715),(715,760),(672,770),(650,735),(612,690),(560,610),(525,530)]);BD=P([(500,330),(535,350),(546,400),(538,455),(532,520),(526,600),(514,680),(500,730),(486,680),(474,600),(468,520),(462,455),(454,400),(465,350)])
    AF=lambda q,f:Polygon(f(A(q.exterior.coords))).buffer(0)
    MOq=[AF(z,M) for z in(HW,fl(HW),FW,fl(FW),BD)];MO=unary_union(MOq)
    CB=AF(Polygon([(432,560),(446,546),(500,540),(554,546),(568,560),(570,800),(430,800)]),C);FL=AF(P([(500,262),(548,352),(562,420),(540,474),(500,494),(460,474),(438,420),(456,346)]),C);TR=AF(Polygon(ell(500,812,190,44)),C);HN=AF(Point(716,802).buffer(46),C)
    moon_=lambda:Point(272,118).buffer(38).difference(Point(272+16,118-5).buffer(31))
    LS=[(700,905),(735,840),(745,760),(728,690)];LS2=[(262,560),(250,620),(262,690),(250,760)]
    AL=unary_union([MO,CB,FL,TR,HN])
    def frame(g,w=12):g.contour(FR,w,l=(0,0))
    def ticks(g):
        for x,y,a in((500,Y0-24,0),(X0-24,500,1)):
            L=[(X0,Y0-26),(X1,Y0-26)] if not a else [(X0-26,Y0),(X0-26,Y1)];g.ink(L,5,ends=(1,1),sm=False)
            for p in L:g.ink([(p[0],p[1]-12),(p[0],p[1]+12)] if not a else [(p[0]-12,p[1]),(p[0]+12,p[1])],5,ends=(1,1),sm=False)
        for k in range(1,10):x=X0+(X1-X0)*k/10;g.ink([(x,Y0-26),(x,Y0-18)],3,ends=(1,1),sm=False)
        for k in range(1,15):y=Y0+(Y1-Y0)*k/15;g.ink([(X0-26,y),(X0-18,y)],3,ends=(1,1),sm=False)
    def guide(g):pencil(g,[[(500,Y0),(500,Y1)],[(X0,300),(X1,300)],circ(272,118,38)]+[M(z) for f in(A,mirp) for z in(f([(520,390),(930,190),(850,480),(525,450),(520,390)]),f([(522,450),(810,540),(680,770),(525,530)]))]+[A(z.exterior.coords) for z in(CB,FL,TR,HN)]+[spl(LS)],o=.85,w=9)
    step(30,'a',lambda g:(frame(g),ticks(g),guide(g)))
    def big(g):   # outline and big blacks
        frame(g);ticks(g);q=FR.difference(AL.buffer(16)).difference(moon_().buffer(6)).difference(LineString(spl(LS)).buffer(40));g.fill(q.intersection(FR.buffer(-8)),K);outline(g,MOq,7);outline(g,[HN,TR,CB,FL],7);g.contour(moon_(),6,l=(0,0));g.ink(LS,8)
    step(30,'b',big)
    def art(g):
        g.fill(FR,K);rays_(g);g.o.append(f'<g transform="{T2}">{cd["c"]}</g>');g.o.append(f'<g transform="{T1}">{mo["c"]}</g>');g.fill(Point(272,118).buffer(48),K);crescent(g,272,118,38);sprig(g,LS,8,46,10);
        for x,y,z in((716,130,22),(640,112,11),(262,520,15),(300,600,10),(700,560,13),(255,820,16),(745,640,9),(380,110,10)):star(g,x,y,z)
        dots(g,[(x,y,3) for x,y in((240,240),(330,560),(690,600),(300,880),(240,700),(610,130),(757,240),(330,720))])
    def rays_(g):
        L=[]
        for i,a in enumerate(np.linspace(0,2*pi,120,endpoint=False)):
            u=np.linspace(78,560,70);p=np.c_[500+u*np.cos(a),652+u*np.sin(a)];k=shapely.contains_xy(FR.buffer(-10).difference(MO.convex_hull.union(box(300,64,700,300)).buffer(14)).difference(CB.buffer(12)).difference(TR.buffer(12)).difference(HN.buffer(12)),p[:,0],p[:,1])
            e=np.flatnonzero(np.diff(np.r_[0,k.astype(int),0]))
            for s,t in zip(e[::2],e[1::2]):
                if t-s>5 and (i%2 or u[s]<330):L.append((p[s:t],np.full(t-s,2.7)*np.sin(np.linspace(.3,pi-.1,t-s))+.4))
        g.ribs(L,S)
    g=G();art(g);frame(g,8);ticks(g);g.save('30c')
    # 31: ink, trace in reverse, mark what gets cut
    a=G();a.o.append(f'<g>');art(a);frame(a,8);a.o.append('</g>');a.save('31a')
    b=G();b.o.append('<g transform="matrix(-1 0 0 1 1000 0)">');big2=lambda g:(frame(g,8),[g.contour(q,6,l=(0,0)) for q in MOq+[HN,TR,CB,FL,moon_()]],g.ink(LS,6),[g.contour(Polygon(M(circ(x,y,r))),4,l=(0,0)) for f in(1,-1) for x,y,r in((500+f*242,365,36),(500+f*190,615,30))]);big2(b);b.o.append('</g>')
    # turned page corner
    b.o.insert(0,f'<rect x="150" y="30" width="700" height="940" fill="#c3d6bc"/>');b.fill(Polygon([(150,30),(150,150),(270,30)]),S);b.fill(Polygon([(270,30),(150,150),(258,140)]),K);b.contour(box(150,30,850,970),5,l=(0,0));b.save('31b')
    c=G();ground(c,seed=49,n=0);c.fill(FR.buffer(26));c.o.append('<g transform="matrix(-1 0 0 1 1000 0)">');art(c);c.o.append('</g>')
    # curls of cut lino and a gouge
    r=R_(7)
    for _ in range(26):
        x=r.choice([r.uniform(60,160),r.uniform(840,940)]);y=r.uniform(80,930);a_=r.uniform(0,6.28);t=np.linspace(0,r.uniform(2,4.4),14);R=r.uniform(9,17);c.ribs([(np.c_[x+R*np.cos(t+a_)+t*5,y+R*np.sin(t+a_)],5*np.sin(np.linspace(.25,pi-.1,14))+.6)],S)
    GX=lambda p:tf(p,905,560,-1.92)
    hd=Polygon(GX(spl([(0,-30),(60,-40),(130,-30),(190,-14),(190,14),(130,30),(60,40),(0,30),(-22,0)],n=8))).buffer(0);bl=Polygon(GX([(188,-11),(330,-8),(356,-13),(372,0),(356,13),(330,8),(188,11)])).buffer(0)
    for q in(bl,hd):c.fill(q.buffer(9),K);c.fill(q)
    c.eng(hd,[GX([(x,-45),(x,45)]) for x in np.arange(-25,195,8)],shade(hd,(26,10),.05),5.5);c.eng(bl,[GX([(188,z),(372,z)]) for z in(-4,3)],lambda p:np.full(len(p),.6),4);c.save('31c')
if __name__=='__main__':
    for f in(twist,chain,beast,runes,ravens,tree,wolf,thumbs,design):f()
    render([27,31],'r4.png');render([k for k in range(22,32) if k not in(27,31)],'r3.png')
