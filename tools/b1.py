exec(open('lib2.py').read())
def sampler():
    B=[(x,y) for y in(75,370,665) for x in(75,370,665)];W=260
    bx=lambda i,p=0:box(B[i][0]+p,B[i][1]+p,B[i][0]+W-p,B[i][1]+W-p)
    def tex(g,i,lv):
        x,y=B[i];q=bx(i,5);r=R_(i+3);cx,cy=x+W/2,y+W/2;gr=lambda p:np.clip((p[:,0]-x)/W,0,1)
        sub=q if lv else box(x+20,y+20,x+W*.55,y+W*.5)
        if i==0:g.eng(sub,par(pi/2,10,cx=cx,cy=cy,R=200),lambda p:.15+.8*gr(p),8.5)
        if i==1:
            for a,k in((.8,0),(-.8,.25),(0,.55)):g.eng(sub,par(a,12,cx=cx,cy=cy,R=220),lambda p,k=k:np.clip((gr(p)-k)*2+.12,0,1),5.5)
        if i==2:
            D=[]
            for _ in range(2600):
                a,b=r.uniform(x+8,x+W-8),r.uniform(y+8,y+W-8);f=np.hypot(a-x-W*.35,b-y-W*.35)/(W*.95)
                if r.random()<f**1.7 and sub.contains(Point(a,b)):D.append((a,b,r.uniform(2,4.2)))
            dots(g,D,K)
        if i==3:hair(g,sub,lambda p:np.sin((p[:,0]-x)/60)*.7+(p[:,1]-y)/200,lambda p:np.full(len(p),24.),lambda p:.2+.8*np.clip((p[:,1]-y)/W,0,1),620,6,bend=0)
        if i==4:
            g.fill(sub,K)
            for rr,v in enumerate(np.arange(y+W+20,y-30,-22)):
                for u in np.arange(x-20+(rr%2)*17,x+W+30,34):
                    c=Point(u,v).buffer(18.5,quad_segs=10);g.fill(c.intersection(sub),K);c2=Point(u,v-1).buffer(15.5,quad_segs=10).intersection(sub);g.fill(c2);g.eng(c2,par(pi/2,5,cx=u,cy=v,R=18),lambda p,v=v:np.clip(1-(p[:,1]-v+17)/16,0,1),3)
        if i==5:
            kx,ky=x+W*.55,y+W*.45;L=[]
            for o in np.arange(-150,150,11):
                u=np.linspace(-150,150,90);e=np.exp(-(u/62)**2);L.append(np.c_[kx+o+np.sign(o+.1)*30*e*np.exp(-abs(o)/70)+4*np.sin(u/40+o/30),ky+u*1.25])
            g.eng(sub,L,lambda p:.45+.35*np.sin(p[:,1]/23+p[:,0]/9),7)
            if lv:
                e0=Polygon(ell(kx,ky,30,46));g.fill(e0)
                for f in(1,.7,.42):g.ribs([(ell(kx,ky,30*f,46*f),np.full(70,5.))])
                g.fill(Polygon(ell(kx,ky,6,11)),K)
        if i==6:
            for rr,v in enumerate(np.arange(y-20,y+W+20,44)[::-1]):
                for u in np.arange(x+(rr%2)*24,x+W+30,48):
                    f=Polygon(tf(leafshape(86,23),u,v-20,pi/2));ff=f.intersection(sub)
                    if ff.is_empty:continue
                    g.fill(f.buffer(4).intersection(sub),K);g.fill(ff);g.eng(ff,[tf([(s,0),(s+20,z*24)],u,v-20,pi/2) for s in range(2,84,7) for z in(1,-1)],lambda p:np.full(len(p),.7),3.6);g.ribs([(tf(np.c_[np.linspace(0,80,6),np.zeros(6)],u,v-20,pi/2),np.linspace(4,1,6))]) if q.contains(Point(u,v+30)) and lv else None
        if i==7:
            L=[]
            for k in range(900 if lv else 0):
                a,b=r.uniform(x,x+W),r.uniform(y,y+W-24);d=pi/2+.55*np.sin(a/46+b/70);l=r.uniform(26,48);t=np.linspace(0,1,6);p=np.c_[a+t*l*np.cos(d),b+t*l*np.sin(d)]
                if sub.contains(Point(p[-1])) and sub.contains(Point(p[0])):
                    dk=.5+.5*np.sin(b/26+np.sin(a/30));
                    if r.random()<.35+.65*dk:L.append((p,np.linspace(4.6*dk+1.4,.4,6)))
            if not lv:hair(g,sub,lambda p:np.full(len(p),pi/2),lambda p:np.full(len(p),34.),lambda p:np.ones(len(p)),46,5)
            g.ribs(L)
        if i==8:
            if lv:g.fill(q,K)
            for k in range(130 if lv else 14):
                a,b=r.uniform(x+14,x+W-14),r.uniform(y+30,y+W-8)
                if not sub.contains(Point(a,b)):continue
                for z in np.linspace(-1.25,1.25,7):
                    lf_=Polygon(tf(leafshape(r.uniform(16,26),4.4),a,b,-pi/2+z)).intersection(sub);g.fill(lf_.buffer(1.6).intersection(sub),K if lv else K);g.fill(lf_)
    step(8,'a',lambda g:pencil(g,[A(bx(i).exterior.coords) for i in range(9)],o=.85,w=11))
    def b(g):
        for i in range(9):tex(g,i,0);g.contour(bx(i),11,l=(0,0))
    step(8,'b',b)
    g=G();ground(g,seed=21,n=0)
    for i in range(9):g.fill(bx(i,-4));g.fill(bx(i,3),K);g.fill(bx(i,5));tex(g,i,1)
    g.save('8c')
def feather():
    sh=res(spl([(255,930),(330,760),(450,540),(600,330),(760,120)]),3);N=len(sh);n=nrm(sh);tn=np.gradient(sh,axis=0);tn/=np.hypot(*tn.T)[:,None];t=np.linspace(0,1,N)
    wl=lambda u:150*np.sin(pi*np.clip((u-.13)/.87,0,1)**.82)**.62
    wr=lambda u:106*np.sin(pi*np.clip((u-.13)/.87,0,1)**.9)**.6
    split=[(.40,1),(.67,1),(.55,-1)]
    def barb(u,s):
        i=int(u*(N-1));w=(wl if s>0 else wr)(u);v=np.linspace(0,1,14);k=.62;p=sh[i]+np.outer(v*w,n[i]*s*1.0)+np.outer((v**1.35)*w*k,tn[i])
        return p
    def vane(s):
        U=np.linspace(.13,.995,260);e=A([barb(u,s)[-1] for u in U]);q=Polygon(np.vstack([sh[int(.13*N):],e[::-1]])).buffer(0)
        for u,z in split:
            if z==s:
                a,b=barb(u,s),barb(u+.05,s);q=q.difference(Polygon(np.vstack([a[4:],a[-1:]*1.0+(a[-1]-a[-3]),b[-1:]+(b[-1]-b[-3]),b[-1:]])).buffer(0))
        return q
    V=[vane(1),vane(-1)];Q=ribbon(sh,np.linspace(17,3,N));AL=unary_union(V+[Q])
    step(9,'a',lambda g:pencil(g,[sh[::8],A(unary_union([vane(1).buffer(3),vane(-1).buffer(3)]).buffer(14).buffer(-14).exterior.coords)],o=.85,w=11))
    def b(g):
        outline(g,V+[Q],12)
        for s in(1,-1):
            for u in np.linspace(.2,.94,15):g.ribs([(barb(u,s),np.linspace(5,1.5,14))])
    step(9,'b',b)
    g=G();ground(g,seed=22);moonc_=crescent(g,230,250,112);r=R_(2)
    g.fill(AL.buffer(7),K);
    for s,q in zip((1,-1),V):
        g.fill(q)
        L=[]
        for u in np.linspace(.13,.992,330):
            p=barb(u,s);v=np.linspace(0,1,14);band=.5+.5*np.sin(u*46+v*3.2);tone=np.clip(.25+.75*(band>.62)*1.0,0,1)*np.clip(.55+.6*v,0,1) if s>0 else np.clip(.35+.5*(band>.62)+.25*v,0,1)
            L.append((p,4.2*tone*np.clip(r.uniform(.8,1.15),0,1.2)))
        g.eng(q,[p for p,_ in L],lambda p,s=s:tonef(p,s),5.2)
        g.ribs([(barb(u,s)[2:],np.linspace(1,2.4,12)) for u in np.linspace(.17,.97,26)],S)
    L=[]
    for k in range(120):
        u=r.uniform(.07,.2);i=int(u*N);s=r.choice([-1,1]);l=r.uniform(30,95);v=np.linspace(0,1,10);L.append((sh[i]+np.outer(v*l,n[i]*s)+np.outer(np.sin(v*3+k)*9+v*l*r.uniform(-.2,.5),tn[i]),np.linspace(2.6,.5,10)))
    g.ribs(L,S);g.fill(Q.buffer(4),K);g.fill(Q);g.ribs([(sh+n*np.linspace(4,1,N)[:,None]*-.7,np.linspace(5,1,N))])
    sprig(g,[(960,950),(850,900),(740,890),(640,920)],8,78,16);sprig(g,[(958,930),(930,820),(900,730),(915,630)],8,74,15);sky(g,3,8,AL.buffer(30).union(box(560,560,1000,1000)).union(Point(230,250).buffer(150)));g.save('9c')
def _band(p,s):
    return None
def tonef(p,s):
    sh=_SH;d=((p[:,None,:]-sh[None,::6])**2).sum(2);i=d.argmin(1);u=i/len(sh[::6]);v=np.sqrt(d.min(1))/(150 if s>0 else 104);b=np.sin(u*44+v*2.6);return np.where(b>.25,.95,.34)*np.clip(.6+.7*v,0,1)
_SH=res(spl([(255,930),(330,760),(450,540),(600,330),(760,120)]),3)
def ravenhead():
    head=[(120,1000),(140,850),(172,700),(222,555),(300,430),(400,345),(505,305),(600,312),(664,345)]
    ub=[(664,362),(745,364),(830,382),(900,412),(948,456),(960,496)];lb=[(960,496),(905,480),(820,476),(730,480),(640,494)]
    lo=[(640,498),(740,488),(830,488),(925,498),(860,516),(775,534),(690,546),(640,556)]
    th=[(640,556),(628,630),(655,730),(700,820),(760,910),(800,1000)]
    HD=Polygon(np.vstack([spl(head),spl([(664,345),(668,420),(640,494),(640,556)])[1:],spl(th)])).buffer(0)
    UB=Polygon(np.vstack([spl(ub),spl(lb),[(655,420)]])).buffer(0);LB=Polygon(spl(lo)).buffer(0);ALL=unary_union([HD,UB,LB]).buffer(3).buffer(-3)
    ey=(588,425);FR=box(0,0,1000,975)
    step(10,'a',lambda g:pencil(g,[circ(500,480,178),[(664,352),(958,486),(650,556)],[(330,430),(200,620),(130,960)],[(640,600),(690,790),(790,960)],circ(*ey,28)],o=.85,w=11))
    def b(g):
        q=ALL.intersection(FR);outline(g,[q],14);g.fill(UB.buffer(-2),K);g.fill(LB.buffer(-2),K);g.ink([(955,494),(850,482),(740,484),(640,498)],7,S);g.ink([(690,372),(780,372),(860,398)],7,S,ends=(0,0));c=Point(ey).buffer(33);g.fill(c);g.contour(c,8,l=(0,0));g.fill(Point(ey).buffer(20),K);g.fill(Point(ey[0]+8,ey[1]-8).buffer(6));hair(g,Polygon([(650,356),(742,362),(735,420),(655,470)]),lambda p:.15+0*p[:,0],lambda p:np.full(len(p),52.),lambda p:np.ones(len(p)),16,5,S,seed=4,bend=.05)
        r=R_(3);
        for x,y,a in[(560,640,1.7),(520,720,1.8),(590,760,1.5),(430,620,2.0),(360,720,2.05),(470,820,1.8),(300,830,2.0),(600,880,1.4),(400,540,2.2),(300,560,2.2)]:g.ink([(x,y),(x+40*np.cos(a)+6,y+40*np.sin(a)),(x+80*np.cos(a),y+80*np.sin(a))],8,ends=(1,0))
    step(10,'b',b)
    g=G();ground(g,seed=23);M=bigmoon(g,500,470,395);g.fill(ALL.intersection(box(24,24,976,976)).buffer(9).intersection(box(24,24,976,976)),K)
    HH=HD.intersection(box(30,30,970,970))
    # flow of feathers: back from the bill, then down the neck
    def dr(p):
        x,y=p[:,0],p[:,1];a=np.arctan2(y-430,x-690);base=np.where(y<600,a+.12*np.clip((y-300)/300,0,1),0);k=np.clip((y-430)/260,0,1);down=pi/2+.42-.55*np.clip((x-250)/450,0,1);a0=np.where(a<0,a+2*pi,a);return a0*(1-k)+down*k
    ln_=lambda p:18+62*np.clip((p[:,1]-330)/420,0,1)+0*p[:,0]
    lit=lambda p:np.clip(.30+.55*np.clip(1-(p[:,0]-150-(p[:,1]>500)*0)/520,0,1)+.25*np.clip((430-p[:,1])/130,0,1),0,1)
    hair(g,HH.buffer(-7),dr,ln_,lambda p:lit(p)*.9,1700,5.6,S,seed=7,bend=.08)
    hair(g,Polygon(spl([(560,600),(640,600),(640,660),(700,790),(800,980),(520,980),(500,760)],True)).intersection(HH.buffer(-8)),lambda p:pi/2-.25+.002*(p[:,0]-600),lambda p:np.full(len(p),95.),lambda p:np.full(len(p),.8),85,9,S,seed=9,bend=.1)
    g.eng(UB.buffer(-5),[spl(ub)*[1,1]+A([0,d]) for d in(10,19,29,41,55,71,90)],lambda p:np.clip(.75-(p[:,1]-345)/190,.12,1),6,S);g.eng(LB.buffer(-5),[spl(lo[4:])+A([0,-d]) for d in(8,18)],lambda p:np.full(len(p),.4),4,S)
    g.ink([(957,495),(850,482),(740,484),(636,497)],4,S);hair(g,Polygon([(650,350),(772,360),(760,420),(655,470)]),lambda p:.12+0*p[:,0],lambda p:np.full(len(p),66.),lambda p:np.ones(len(p)),46,4.4,S,seed=4,bend=.05)
    c=Point(ey).buffer(41);g.fill(c.buffer(5),K);g.ribs([(circ(*ey,38),np.full(97,4.))],S);g.eng(Point(ey).buffer(33),[A([(ey[0]+r*np.cos(a),ey[1]+r*np.sin(a)) for r in np.linspace(17,33,6)]) for a in np.arange(0,2*pi,.24)],lambda p:np.full(len(p),.7),4,S);g.fill(Point(ey[0]+9,ey[1]-10).buffer(8))
    sky(g,5,8,M.buffer(20).union(ALL.buffer(20)));g.save('10c')
def branch():
    c=res(spl([(-70,960),(60,850),(200,740),(330,650),(480,560),(600,430),(700,330),(800,170),(850,40)]),3);N=len(c);t=np.linspace(0,1,N);w=170*(1-t)**.75+36+16*np.sin(t*19)*(1-t)+12*np.sin(t*41+1)*(1-t);B=ribbon(c,w);n=nrm(c)
    lim=[([(470,560),(420,430),(330,330),(290,200),(330,90)],74),([(610,430),(740,440),(850,520),(930,510)],60),([(335,335),(230,300),(150,230),(110,130)],38),([(790,470),(850,430),(930,400)],30),([(700,330),(640,220),(600,110)],38),([(300,240),(370,180),(440,120)],26),([(250,700),(200,600),(120,560)],40)]
    LM=[]
    for p,a in lim:q=res(spl(p),3);u=np.linspace(0,1,len(q));LM.append((q,a*(1-u)**.8+5+5*np.sin(u*17)*(1-u)))
    U=unary_union([B]+[ribbon(q,a) for q,a in LM]).buffer(10).buffer(-10);FR=box(28,28,972,972);U2=U.intersection(FR)
    kn=[(.24,.1,40),(.47,-.15,30),(.68,.1,20)]
    step(11,'a',lambda g:pencil(g,[c[::10]]+[q[::6] for q,_ in LM]+[ell(*(c[int(s*N)]+n[int(s*N)]*u*w[int(s*N)]),r*1.1,r*.8) for s,u,r in kn],o=.85,w=11))
    def flow(ct,wt,ks,m):
        nn=nrm(ct);M_=len(ct);s=np.linspace(0,1,M_);L=[]
        for u in np.linspace(-.47,.47,m):
            v=np.full(M_,u)+.02*np.sin(s*34+u*21)
            for a,b,r in ks:
                i=int(a*M_);R=r/wt[i];ds=(np.cumsum(np.r_[0,np.hypot(*np.diff(ct,axis=0).T)]));dd=(ds-ds[i])/r;e=np.exp(-(dd/1.25)**2);z=v-b;v=b+np.sign(z+1e-9)*np.sqrt(z*z+(R*1.12)**2*e)
            L.append(ct+nn*(v*wt)[:,None])
        return L
    ks=[(a,b,r) for a,b,r in kn]
    def knots(g,f=1):
        for a,b,r in kn:
            i=int(a*N);x,y=c[i]+n[i]*b*w[i];q=Polygon(ell(x,y,r*1.1,r*.86));g.fill(q);
            for k in((1,.7,.42) if f else (1,.5)):g.ribs([(ell(x,y,r*1.1*k,r*.86*k),np.full(70,5. if f else 7.))])
            g.fill(Polygon(ell(x,y,r*.2,r*.14)),K)
    def b(g):
        outline(g,[U2],14);g.eng(B.intersection(FR),flow(c,w,ks,7),lambda p:np.full(len(p),.6),7);knots(g,0)
    step(11,'b',b)
    g=G();ground(g,seed=24);crescent(g,800,745,98);g.fill(U2.buffer(9),K);g.fill(U2)
    sh=shade(U,(34,40),.0)
    for q,a in LM:g.eng(ribbon(q,a).difference(B.buffer(-6)).intersection(FR),flow(q,a,[],max(4,int(a.max()/8))),lambda p:np.clip(.16+.7*sh(p)+.07*np.sin(p[:,0]/17+p[:,1]/11),0,1),6)
    g.eng(B.intersection(FR),flow(c,w,ks,21),lambda p:np.clip(.28+.66*sh(p)+.07*np.sin(p[:,0]/21-p[:,1]/13),0,1),7.4);knots(g)
    r=R_(5)
    for q,a in LM:
        d=q[-1]-q[-6];th=np.arctan2(d[1],d[0])
        for z in(-.7,0,.7):leaf(g,*q[-1],th+z,62,15,.25)
        for u,z in((.62,1.1),(.78,-1.1)):
            i=int(u*len(q));d=q[i+1]-q[i];leaf(g,*q[i],np.arctan2(d[1],d[0])+z,54,13,.25,m=1 if z>0 else -1)
    for x,y in[(196,735),(350,615),(560,470),(420,600)]:   # lichen rosettes
        for k in range(12):a=k*pi/6;g.fill(Point(x+13*np.cos(a),y+13*np.sin(a)).buffer(5.4),K);g.fill(Point(x+13*np.cos(a),y+13*np.sin(a)).buffer(3.6))
        g.fill(Point(x,y).buffer(6),K);g.fill(Point(x,y).buffer(3.4))
    sky(g,8,8,U.buffer(46).union(Point(800,745).buffer(130)));g.save('11c')
def snake():
    p=res(spl([(330,225),(480,150),(660,180),(740,300),(650,420),(470,480),(310,560),(260,690),(360,810),(540,840),(700,790),(810,690),(870,560)]),3);N=len(p);t=np.linspace(0,1,N);w=np.interp(t,[0,.05,.12,.35,.6,.8,1],[58,54,70,112,108,66,6]);n=nrm(p);B=ribbon(p,w)
    d=p[0]-p[5];a=np.arctan2(d[1],d[0]);hd=tf(spl([(-20,-28),(18,-50),(62,-52),(104,-30),(128,0),(104,30),(62,52),(18,50),(-20,28)],n=8),*p[0],a);HD=Polygon(hd).buffer(0);T=lambda q:tf(q,*p[0],a);ALL=unary_union([B,HD])
    step(12,'a',lambda g:pencil(g,[np.vstack([T([(90,0)]),p[::12]]),A(HD.exterior.coords)]+[p[i]+np.outer([-.5,.5],n[i]*w[i]) for i in range(60,N,70)],o=.85,w=11))
    tong=[T(spl([(126,0),(160,4),(186,0)])),T(spl([(186,0),(202,-6),(216,-18)])),T(spl([(186,0),(204,4),(220,14)]))]
    def head(g,f):
        g.fill(HD.buffer(6),K);g.fill(HD)
        if f:
            for q in(T(spl([(20,-20),(56,-30),(88,-16),(100,0),(88,16),(56,30),(20,20)],n=6)),T([(20,0),(98,0)]),T([(56,-30),(56,30)]),T([(-18,-12),(20,-20)]),T([(-18,12),(20,20)])):g.ribs([(res(q),np.full(len(res(q)),4.))])
            g.eng(HD,[T([(x,-60),(x,60)]) for x in np.arange(-20,130,7)],lambda q:np.clip(1-shapely.distance(shapely.points(q),HD.exterior)/20,0,.9),4.6)
        g.contour(HD,8 if f else 13,l=(.1,.1))
        for s in(1,-1):
            e=T([(64,s*37)])[0];g.fill(Point(*e).buffer(14));g.fill(Point(*e).buffer(11),K);g.fill(Point(e[0]-3,e[1]-3).buffer(3.4))
        g.ribs([(q,np.full(len(q),6.)) for q in tong],K if not f else S)
    Z=[]  # the adder's zigzag back
    ds=np.cumsum(np.r_[0,np.hypot(*np.diff(p,axis=0).T)]);zz=np.interp((ds/52)%2,[0,1,2],[-1,1,-1]);zc=p+n*(zz*w*.13)[:,None]
    def b(g):
        g.fill(B);g.contour(B,14,l=(.1,.1));g.ribs([(zc[20:],np.interp(t,[0,.1,.6,1],[10,16,16,3])[20:])]);head(g,0)
    step(12,'b',b)
    g=G();ground(g,seed=25);
    for m in(0,1):sprig(g,(mirp if m else A)([(560,966),(690,945),(820,900),(905,800)]),10,80,18)
    crescent(g,505,668,78);g.fill(ALL.buffer(9),K);g.fill(B)
    # diamond scales in body coordinates
    s=30.
    while s<ds[-1]-16:
        i=np.searchsorted(ds,s);st=max(5.5,w[i]*.15);k=int(round(s*2/st))
        m=7
        row=int(getattr(snake,'r',0));snake.r=row+1
        for j in range(-m,m+1):
            u=(j+(row%2)*.5)/m*.5*1.02
            if abs(u)>.5:continue
            c=p[i]+n[i]*u*w[i];f=np.sqrt(max(0,1-(2*u)**2))*.8+.2;du=w[i]/m*.5*f*1.0;tt=(p[min(i+2,N-1)]-p[max(i-2,0)]);tt=tt/np.hypot(*tt);q=Polygon([c+tt*st*1.02,c+n[i]*du,c-tt*st*1.02,c-n[i]*du]).buffer(-1.0)
            zi=zz[i]*.13;dark=abs(u-zi)<.105 or (abs(abs(u)-.36)<.05 and row%8<3)
            g.fill(Polygon([c+tt*st*1.02,c+n[i]*du,c-tt*st*1.02,c-n[i]*du]),K)
            if dark:g.fill(Point(*c).buffer(1.5),S)
            elif not q.is_empty:
                g.fill(q)
                if u*1>.12:g.eng(q,par(np.arctan2(tt[1],tt[0]),4.5,cx=c[0],cy=c[1],R=16),lambda z,u=u:np.full(len(z),min(1,(u-.05)*2.2)),3)
        s+=st
    head(g,1);sky(g,9,8,ALL.buffer(26).union(Point(505,668).buffer(105)).union(box(0,760,1000,1000)));g.save('12c')
def fox():
    BD=P([(215,560),(232,430),(300,310),(420,228),(560,205),(700,240),(810,330),(862,460),(858,600),(800,720),(690,800),(520,830),(340,790),(245,690)])
    tc=res(spl([(770,430),(862,600),(800,760),(660,850),(490,868),(340,820),(236,728),(196,640)]),3);tt=np.linspace(0,1,len(tc));tw=np.interp(tt,[0,.15,.45,.75,.92,1],[40,110,176,150,80,8]);TL=ribbon(tc,tw).union(ribU(tc[::4],tw[::4]))
    HD=P([(262,505),(236,400),(250,352),(300,392),(352,440),(412,436),(470,384),(520,352),(530,410),(512,500),(500,560),(470,618),(440,680),(404,722),(376,690),(330,640),(282,590)],n=8)
    EL=Polygon([(252,378),(300,428),(276,478)]).buffer(3);ER=Polygon([(516,376),(464,420),(494,474)]).buffer(3)
    TP=TL.intersection(Point(196,640).buffer(150))
    step(13,'a',lambda g:pencil(g,[ell(540,520,325,312),tc[::10],A(P([(262,470),(400,430),(520,470),(490,580),(404,722),(318,620)]).exterior.coords),[(262,470),(250,352),(340,436)],[(450,436),(522,352),(524,470)]],o=.85,w=11))
    face=lambda g,w:[g.ink(z,w) for z in([(296,552),(326,574),(358,566)],[(430,566),(462,572),(490,546)])]
    def nose(g):g.fill(P([(384,694),(404,688),(424,694),(412,716),(404,722),(394,714)],n=6),K)
    def b(g):
        outline(g,[BD,TL,HD],14);g.fill(EL,K);g.fill(ER,K);face(g,9);nose(g);g.ink(np.c_[tc[-52:-30:4]]*1.0 if 0 else [(330,716),(356,770),(330,840)],8);g.ink([(640,330),(720,420),(730,540),(680,650)],9)
    step(13,'b',b)
    g=G();ground(g,seed=26);r=R_(3)
    # fox fires above
    for i in range(3):
        q=res(spl([(30,150+i*46),(220,86+i*40),(430,150+i*30),(640,80+i*42),(820,130+i*36),(975,70+i*50)]),9)
        g.ribs([(np.linspace(z,z+A([3,-62+i*10-18*np.sin(z[0]/41)]),6),np.linspace(5,.5,6)) for z in q],S)
    g.fill(unary_union([BD,TL,HD]).buffer(11),K);g.fill(BD)
    ctr=A([500,560])
    def db(p):a=np.arctan2(p[:,1]-ctr[1],p[:,0]-ctr[0]);return a+pi/2+.18
    sb=shade(BD,(70,60),0);nearT=lambda p,q,d:np.clip(1-shapely.distance(shapely.points(p),q)/d,0,1)
    hair(g,BD,db,lambda p:np.full(len(p),46.),lambda p:np.clip(.16+.75*sb(p)+.75*nearT(p,TL,95)+.6*nearT(p,HD,70)+.35*np.clip(np.sin(np.hypot(p[:,0]-500,p[:,1]-560)/17),0,1),0,1),3300,5,seed=2);g.contour(BD,6,l=(.6,.6))
    g.ink([(640,318),(724,410),(740,530),(690,650)],7,ends=(0,0))
    g.fill(TL.buffer(9),K);g.fill(TL);n=nrm(tc)
    def dt(p):i=((p[:,None]-tc[None,::5])**2).sum(2).argmin(1)*5;i=np.clip(i,3,len(tc)-4);d=tc[i+3]-tc[i-3];side=((p-tc[i])*n[i]).sum(1)/90;return np.arctan2(d[:,1],d[:,0])+side*.35
    st=shade(TL,(20,85),0)
    hair(g,TL.difference(TP.buffer(-8)),dt,lambda p:np.full(len(p),58.),lambda p:np.clip(.42+.6*st(p),0,1),1500,6,seed=5);hair(g,TP,dt,lambda p:np.full(len(p),46.),lambda p:np.clip(.05+.5*st(p),0,1),260,4,seed=6)
    g.fill(HD.buffer(9),K);g.fill(HD);g.fill(EL,K);g.fill(ER,K);hair(g,EL.union(ER),lambda p:np.full(len(p),-pi/2+.0),lambda p:np.full(len(p),30.),lambda p:np.ones(len(p)),16,4,S,seed=3)
    ck=unary_union([P([(275,560),(330,600),(372,690),(330,655),(286,600)],n=6),P([(500,540),(470,598),(430,690),(476,620),(505,560)],n=6)])
    def dh(p):return np.arctan2(p[:,1]-700,p[:,0]-404)
    hair(g,HD.difference(EL.buffer(5)).difference(ER.buffer(5)).difference(ck.buffer(4)),dh,lambda p:16+26*np.clip((640-p[:,1])/200,0,1),lambda p:np.clip(.62-.45*np.clip((p[:,1]-560)/120,0,1)-.35*np.exp(-((p[:,0]-404)/22)**2),0,1),760,4.4,seed=8)
    face(g,8);nose(g);g.contour(HD,6,l=(.5,.5))
    for z in range(5):g.ink([(296+z*13,556+10*np.sin(z*.8)),(290+z*13,576+10*np.sin(z*.8))],3,sm=False,ends=(1,0));g.ink([(438+z*12,570-2*z),(442+z*12,588-2*z)],3,sm=False,ends=(1,0))
    sprig(g,[(40,965),(160,935),(300,930),(420,955)],8,60,13);sprig(g,[(960,965),(850,935),(700,935),(590,958)],8,60,13);sky(g,4,5,unary_union([BD,TL,HD]).buffer(30).union(box(0,0,1000,250)).union(box(0,860,1000,1000)),nd=10);g.save('13c')
def beetle():
    EL=Polygon(np.vstack([[(500,400)],spl([(500,392),(600,388),(690,420),(742,520),(738,650),(680,770),(590,850),(500,886)])])).buffer(0)
    PR=halfP([(500,268),(590,274),(660,308),(684,360),(640,392),(500,400)]);HD=halfP([(500,196),(552,204),(576,240),(560,276),(500,284)])
    MD=Polygon(np.vstack([spl([(520,206),(560,150),(640,120),(680,60),(664,130),(690,150),(640,170),(600,196),(560,224)],n=8)])).buffer(0)
    lg=[([(660,330),(760,290),(810,230),(860,170)],24),([(726,520),(830,500),(890,540),(930,620)],24),([(690,730),(790,770),(840,850),(850,930)],24)]
    def leg(p,w):
        q=res(spl(p),3);u=np.linspace(0,1,len(q));ww=w*(1-.62*u)*(1+.28*np.sin(u*9)**2);return ribbon(q,ww)
    LG=[leg(*z) for z in lg];feet=[p for z,_ in lg for p in[z[-1]]]
    ALLh=unary_union([EL,MD]+LG);ALL=unary_union([sym(ALLh),PR,HD])
    step(14,'a',lambda g:pencil(g,[[(500,90),(500,930)],ell(500,640,244,248),ell(500,335,184,68),circ(500,238,62)]+[f(z) for z,_ in lg for f in(A,mirp)]+[f([(530,206),(610,140),(680,64)]) for f in(A,mirp)],o=.85,w=11))
    def b(g):
        for q in LG:outline(g,[q,fl(q)],11)
        outline(g,[MD,fl(MD),HD,EL,fl(EL),PR],14)
        for k in(.75,.5,.25):
            e=af.scale(EL,k,.55+.45*k,origin=(500,640));z=A(e.exterior.coords);z=z[z[:,0]>503];
            for f in(A,mirp):g.ribs([(res(f(z)),np.full(len(res(f(z))),6.))])
    step(14,'b',b)
    g=G();ground(g,seed=27);rays(g,500,560,330,640,130,3,avoid=ALL.buffer(18))
    g.fill(ALL.buffer(9),K)
    for q0 in LG+[MD]:
        for q in(q0,fl(q0)):g.fill(q);g.eng(q,par(1.2,7),shade(q,(14,10),.05),5);g.contour(q,5)
    for z,_ in lg:
        for f in(A,mirp):
            e=f(z)[-1];d=e-f(z)[-2];a=np.arctan2(d[1],d[0])
            for s in(.5,-.5):g.ink([e,e+20*A([np.cos(a+s),np.sin(a+s)]),e+36*A([np.cos(a+s*.5),np.sin(a+s*.5)])],7,S,ends=(1,.1))
            q=res(spl(f(z)),12)
            for i in range(len(q)//2,len(q)-1):m=nrm(q)[i];g.ink([q[i],q[i]+m*18*(1 if f is A else -1)+(q[i+1]-q[i])],3.4,S,sm=False,ends=(1,0))
    for f in(A,mirp):
        a=res(spl(f([(556,232),(620,214),(664,250),(700,240)])),8);g.ribs([(a,np.full(len(a),6.))],S);
        for q in a[-4:]:g.fill(Point(*q).buffer(8))
    # left wing case: nested curves. right wing case: a growing fern
    for side in(0,1):
        q=fl(EL) if side else EL;g.fill(q);i=q.buffer(-13);g.fill(i,K);i=q.buffer(-19)
        if side:
            for k in np.arange(0,1,.105):
                e=af.scale(fl(EL),1-k,1-k*.96,origin=(470,610)).buffer(0).intersection(i);b_=e.boundary;g.fill(b_.buffer(4.2-1.6*k).intersection(i))
            for x,y,r_ in((392,470,20),(400,640,26),(420,790,16)):g.fill(Point(x,y).buffer(r_+8),K);g.fill(Point(x,y).buffer(r_));g.fill(Point(x,y).buffer(r_*.55),K);star(g,x,y,r_*.5)
        else:
            st=res(spl([(530,850),(560,740),(620,600),(610,470),(560,430)]),4);nn=nrm(st);g.ribs([(st,np.linspace(7,3,len(st)))],S)
            for j in range(5,len(st)-2,6):
                for s in(1,-1):
                    d=st[j+1]-st[j];a=np.arctan2(d[1],d[0]);lf_=Polygon(tf(leafshape(92*np.sin(pi*(.2+.75*j/len(st)))+8,10),*st[j],a+s*1.0)).intersection(i);g.fill(lf_)
                    if not lf_.is_empty:g.ribs([(tf(np.c_[np.linspace(8,50,5),np.zeros(5)],*st[j],a+s*1.0),np.linspace(2.6,.6,5))])
    g.ribs([(A([(500,y) for y in np.linspace(400,884,20)]),np.full(20,9.))]);
    for q,v in((HD,8),(PR,9)):g.fill(q.buffer(7),K);g.fill(q)
    g.eng(PR,[np.c_[500+x*np.cos(np.linspace(0,pi,40))*1.0,300+90*np.sin(np.linspace(0,pi,40))*(x/190)] for x in range(20,220,11)],lambda p:np.clip(abs(p[:,0]-500)/190+.12,0,.95),7);g.eng(HD,par(0,9),shade(HD,(30,16),.1),5);g.contour(PR,8);g.contour(HD,7)
    m=Point(500,330).buffer(34).difference(Point(514,322).buffer(28));g.fill(Point(500,332).buffer(42));g.fill(m,K)
    for s in(1,-1):g.fill(Point(500+s*54,236).buffer(12),K);g.fill(Point(500+s*51,232).buffer(4))
    sky(g,12,6,ALL.buffer(40),nd=8,rmin=16);g.save('14c')
if __name__=='__main__':
    for f in(sampler,feather,ravenhead,branch,snake,fox,beetle):f()
    render(range(8,15),'r1.png')
