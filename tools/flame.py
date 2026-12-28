# The brush pen chapter, nights 50 to 55. One stroke does almost everything: thin, fat, thin, with a curl. python3 flame.py 50 ...
_s=open('redraw2.py').read();exec(_s[:_s.rindex("if __name__==")])
def spine(b,a,L,bend=.6,hook=0,n=30):
    t=np.linspace(0,1,n);return A(b)+np.vstack([[0,0],np.cumsum(A([U(a+bend*u+hook*u**4) for u in t[1:]])*L/(n-1),0)])
def fl(b,a,L,w,bend=.6,hook=0,fat=.38):
    # one flame: starts as a point, swells, ends as a point
    p=spine(b,a,L,bend,hook);t=np.linspace(0,1,len(p));k=np.log(.5)/np.log(fat);return rib(p,w*np.sin(pi*t**k)**1.15+.7)
def curl(b,a,L,w,hand=1,turns=1.15):
    # a flame that ends in a spiral
    n=70;t=np.linspace(0,1,n);ang=a+hand*(turns*2*pi*np.clip((t-.38)/.62,0,1)**1.35-.55*t);st=L/n*np.where(t<.4,1.35,1.35*(1-.66*(t-.4)/.6));p=A(b)+np.cumsum(A([U(q) for q in ang])*st[:,None],0);return [rib(p,w*np.sin(pi*np.clip(t,0,1)**.62)**1.0*(1-.2*t)+np.interp(t,[0,.3,1],[.5,2,w*.2])),ell(*p[-1],w*.24+1.6)]
def star8(x,y,R,n=8,rot=0,k=.36,long=.72):
    q=[]
    for i in range(2*n):a=rot+i*pi/n-pi/2;q.append(A([x,y])+U(a)*(R*k if i%2 else R if (i//2)%2==0 else R*long))
    return A(q)
def aster(x,y,r,n=3,rot=.3):return [rib(A([A([x,y])-U(rot+i*pi/n)*r,A([x,y]),A([x,y])+U(rot+i*pi/n)*r]),A([1.6,3.8,1.6])) for i in range(n)]
def fur(P,m,flow,L=46,w=12,step=30,c=0,dens=None,edge=0,seed=2,bend=.35):
    # rows of small flames that follow the body
    r=np.random.default_rng(seed);o=[]
    if edge:m=cv2.erode(m,np.ones((int(edge*Z),)*2,np.uint8))
    for j,y in enumerate(np.arange(0,1000,step*.62)):
        for x in np.arange(0,1000,step):
            p=A([x+(j%2)*step/2+r.normal(0,step*.09),y+r.normal(0,step*.09)]);q=(p*Z).astype(int)
            if (q<0).any() or (q>=N).any() or not m[q[1],q[0]] or (dens and r.random()>dens(*p)):continue
            a=flow(*p);l=L*r.uniform(.8,1.15);o.append(fl(p-U(a)*l*.45,a-bend/2,l,w*r.uniform(.8,1.1),bend,0,.62))
    P.mark(o,c,m)
def fill(P,region,k=60,smin=7,gap=9,c=1,seed=4,big=34,air=1.9):
    # look for the emptiest spot, put a star there, look again
    r=np.random.default_rng(seed);f=4;reg=cv2.resize(region,(N//f,N//f),interpolation=cv2.INTER_NEAREST)
    occ=np.zeros_like(reg)
    for i in range(k):
        I=cv2.resize(P.I,(N//f,N//f),interpolation=cv2.INTER_AREA);e=((I!=c)&(reg==1)&(occ==0)).astype(np.uint8);e[0]=e[-1]=0;e[:,0]=e[:,-1]=0;d=cv2.distanceTransform(e,cv2.DIST_L2,5);_,R,_,(x,y)=cv2.minMaxLoc(d);R=R*f/Z-gap;x,y=x*f/Z,y*f/Z
        if R<smin:break
        if R>21:q=[star8(x,y,min(R,big),8,r.uniform(0,.3))]
        elif R>12:q=aster(x,y,R*.92,3,r.uniform(0,1)) if i%3 else [star8(x,y,R,6,r.uniform(0,.5))]
        else:q=[ell(x,y,min(5,R*.55))]
        cv2.circle(occ,(int(x*Z/f),int(y*Z/f)),int(min(R,big)*air*Z/f),1,-1);P.mark(q,c);P.guide(q,3)
def flowring(P,c,R,n,L,w,hand=1,inout=(1,-1),c_=1,a0=0):
    F=[]
    for i in range(n):
        a=a0+i*2*pi/n;b=A(c)+U(a)*R
        for s in inout:F.append(fl(b,a+hand*(pi/2-s*.62),L,w,-hand*s*-.75*-1,0))
    return F
def brush(P,name):P.salt=0;P.save(name)
def poly(P,ps,c=1,gap=0,lab=1):
    # a group of strokes as one drawn thing
    if gap:P.mass(ps,c,gap)
    else:P.mass(ps,c)
def leafy(b,a,L,w,hand,n=4,vein=1):
    # a big leaf made of flames: a spine with flames peeling off one side
    p=spine(b,a,L,.55*hand,.5*hand);o=[rib(p,w*.5*np.sin(pi*np.linspace(0.06,1,30)**.5)+1)]
    for i,k in enumerate(np.linspace(.12,.78,n)):
        j=int(k*29);d=np.arctan2(*(p[min(29,j+1)]-p[j-1])[::-1])
        for s in(1,-1):o.append(fl(p[j],d+s*.35,L*(.42-.16*k),w*.62,s*.75,0,.45))
    return o
def roots(c,n,L,w,spread=1.25):
    o=[]
    for q in np.linspace(-1,1,n):
        s=1 if q>=0 else -1
        if abs(q)<.05:o.append(fl(c,pi/2,L*.8,w,.25,-.3,.25))
        else:o+=curl(c,pi/2-q*spread,L*(1.25-.35*abs(q)),w,-s,.8)
    return o
def garland(P,p,L=70,w=20,n=9,sw=6,hand=1,sides=(1,-1)):
    p=cr(p,14);d=np.gradient(p,axis=0);ln=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];ln/=ln[-1];P.mass(rib(p,sw*np.interp(ln,[0,1],[1.3,.5])),1,3)
    for k in np.linspace(.08,.97,n):
        j=np.searchsorted(ln,k);a=np.arctan2(*d[j][::-1])
        for s_ in sides:P.mass(fl(p[j],a+s_*.75,L*(1.1-.45*k),w*(1.1-.4*k),-s_*.7,0,.42),1,2.4)
def n50():
    P=Print(50);T=[]
    # row 1: the one stroke, bending more each time
    for i,(b,h) in enumerate(((0,0),(.5,0),(1.0,0),(1.0,1.3))):T.append([fl((130+i*140,245),-pi/2-.25*b,175,44,b,h,.42)])
    T.append(curl((735,250),-pi/2-.1,290,34,1,1.15))
    for t in T:P.mass(t);P.V[P.mask(t)==1]=0
    P.mark([ell(x,268,5) for x in(130,270,410,550,735)],1)
    # row 2: a vine, flames in pairs
    v=np.c_[np.linspace(90,910,120),372+16*np.sin(np.linspace(0,4*pi,120))];P.mass(rib(v,8));vv=[]
    for i,x in enumerate(np.linspace(8,108,10)):
        p=v[int(x)]
        for s in(1,-1):vv.append(fl(p,s*-.95,92,24,s*.8,0,.42))
    for q in vv:P.mass(q,1,2)
    P.mark([rib(spine(v[int(x)],s*-.95,62,s*.8)[6:24],sn(18,4)) for x in np.linspace(8,108,10) for s in(1,-1)],0)
    # row 3: a running wave, one flame peeling off every turn
    x=np.linspace(80,920,240);w3=np.c_[x,516+20*np.sin((x-80)/840*8*pi)];P.mass(rib(w3,7))
    for i in range(8):
        u=int((i+.5)/8*239);z=1 if i%2 else -1
        for q in curl(w3[max(0,u-12)],z*.5,150,20,z*-1,1.3):P.mass(q,1,2.4)
    # the wreath and a star
    c=(500,785);F=[]
    for i in range(18):a=i*2*pi/18;b=A(c)+U(a)*150;F.append(fl(b,a+.95,112,30,.75,0,.42));F.append(fl(b,a+2.35,64,17,-.7,0,.42))
    for q in F:P.mass(q,1,3)
    P.mass(star8(*c,104,10,0,.34,.70));P.mark([rib(A([c,A(c)+U(-pi/2+i*2*pi/10)*(82 if i%2==0 else 56)]),A([4.6,.8])) for i in range(10)],0);P.mark([ell(*c,9)],0)
    for z in(1,-1):
        x=500+z*335;P.mass(rib(cr([(x,905),(x-z*8,840),(x,770)],8),7));[P.mass(q,1,3) for q in [fl((x,768),-pi/2+q,86*(1-.12*abs(q)),28,-q*.5,0,.45) for q in(-1.15,1.15,-.6,.6,0)]+[fl((x-z*2,850),-pi/2+s*.9,80,22,s*.6) for s in(1,-1)]];[P.mass(q,1,2) for q in roots((x,900),5,58,9)]
    fill(P,P.mask(A([(60,640),(940,640),(940,955),(60,955)])),12,8,14,big=20);brush(P,'50')
    L=[(A([(130+i*140,245),(130+i*140,75)]),4) for i in range(4)]+[(A([(90,372),(910,372)]),5)]+[(A([(80,470),(920,470)]),3),(A([(80,590),(920,590)]),3),(ring(500,785,150),6),(ring(500,785,250),3),(ring(500,785,104),4)]+[(A([(165,900),(165,680)]),4),(A([(835,900),(835,680)]),4),(ring(735,170,72),5)];shapes('50',L)
def n51():
    P=Print(51);st=cr([(500,800),(494,640),(504,480),(500,330)],16);P.mass(rib(st,np.linspace(17,12,len(st))))
    c=A([500,250])
    # the poppy: petals of flames around a seed crown
    for i,q in enumerate((-1.75,1.75,-1.3,1.3,-.82,.82,-.38,.38,0)):
        p=fl(c+A([0,46]),-pi/2+q,205-26*abs(q),74,(-q)*.42 if q else 0,0,.5);P.mass(p,1,6);sp=spine(c+A([0,46]),-pi/2+q,205-26*abs(q),(-q)*.42 if q else 0);P.mark([rib(sp[9:26],sn(17,8))]+[rib(sp[11:22]+nrm(sp)[11:22]*z*15,sn(11,5)) for z in(1,-1)],0)
    P.mass(cr([(500,190),(536,214),(544,254),(524,292),(500,302),(476,292),(456,254),(464,214)],8,True),1,6);P.mark([rib(A([c+A([0,-4]),c+A([0,-4])+U(a)*38]),A([1,6])) for a in np.linspace(0,2*pi,10,endpoint=False)]+[ell(500,246,7)],0)
    # side stems with buds and seed heads
    for z in(1,-1):
        s1=cr([(500,560),(500+z*92,470),(500+z*170,400),(500+z*196,310)],14);P.mass(rib(s1,np.linspace(12,7,len(s1))),1,0);e=s1[-1]
        for q in(-.75,.75,-.38,.38,0):P.mass(fl(e+A([0,14]),-pi/2+q,104-18*abs(q),30,-q*.7,0,.46),1,3.6)
        s2=cr([(500,640),(500+z*140,590),(500+z*250,560),(500+z*290,470)],14);P.mass(rib(s2,np.linspace(11,7,len(s2))),1,0);e=s2[-1];P.mass(ell(e[0],e[1]-32,30,35),1,3);P.mass(np.vstack([[(e[0]+x*36,e[1]-70+(8 if i%2 else -8)) for i,x in enumerate(np.linspace(-1,1,9))],[(e[0]+24,e[1]-52),(e[0]-24,e[1]-52)]]),1,3);P.mark([rib(cr([(e[0]+k*9,e[1]-60),(e[0]+k*15,e[1]-32),(e[0]+k*7,e[1]-4)],6),sn(13,5)) for k in(-1,0,1)],0)
        for b,a,L,w,h in(((500,690),-pi/2+z*1.18,300,58,-z),((500,520),-pi/2+z*.55,150,34,z),((500,742),-pi/2+z*1.62,250,48,-z)):
            for q in leafy(b,a,L,w,h,5):P.mass(q,1,3.2)
    for q in roots((500,792),7,170,17,1.35):P.mass(q,1,3.4)
    fill(P,P.mask(ell(500,505,440,450)),16,14,14,big=30,air=2.6);brush(P,'51')
    shapes('51',[(A([(500,60),(500,950)]),4),(ring(500,240,150,140),8),(ring(500,246,44),6),(ring(304,280,44,58),6),(ring(696,280,44,58),6),(ring(210,440,32),6),(ring(790,440,32),6)]+[(cr([(500,560),(500+z*92,470),(500+z*170,400),(500+z*196,310)],8),6) for z in(1,-1)]+[(cr([(500,640),(500+z*140,590),(500+z*250,560),(500+z*290,470)],8),6) for z in(1,-1)]+[(cr([(500,690),(500+z*150,640),(500+z*270,690)],8),5) for z in(1,-1)]+[(ring(500,860,170,70),5)])
HR=[(-6,246),(34,250),(74,236),(112,204),(140,172),(136,152),(108,142),(70,140),(46,134),(50,110),(34,86),(0,82),(-50,92),(-104,100),(-146,86),(-176,58),(-212,44),(-250,56),(-292,48),(-336,22),(-378,2),(-404,2),(-402,18),(-362,46),(-322,80),(-288,112),(-268,148),(-272,172),(-304,180),(-326,204),(-316,228),(-286,230),(-258,212),(-210,226),(-152,230),(-96,216),(-54,196),(-36,212),(-22,236)]
LG=[([(20,116),(84,96),(140,92),(196,70)],[40,26,16,9]),([(6,100),(58,58),(104,36),(150,8)],[36,24,15,9]),([(-196,84),(-232,34),(-276,16),(-330,-22)],[40,26,16,9])]
def n52():
    P=Print(52);C=A([500,500]);R0=396;Rm=292;ph=pi/2
    def mp(p,k):p=A(p,float);a=ph+k*2*pi/3-(p[:,0]-20)/Rm;r=R0-p[:,1];return C+np.c_[np.cos(a),np.sin(a)]*r[:,None]
    V=[C+U(ph+k*2*pi/3)*170 for k in range(3)]
    for k in range(3):
        for p,w in LG[1:]:q=mp(cr(p,8),k);P.mass(rib(q,np.interp(np.linspace(0,1,len(q)),[0,.35,.7,1],w)),1,5)
        q=mp(cr(LG[0][0],8),k);ww=np.interp(np.linspace(0,1,len(q)),[0,.35,.7,1],LG[0][1]);h=mp(cr(HR,8,True),k);P.mass([h,rib(q,ww)],1,6)
    # three ears, three sides of a triangle, joined to both heads
    ear=[]
    for k in range(3):
        a,b=V[k],V[(k+1)%3];d=b-a;t=np.linspace(0,1,30);e=rib(A([a+d*u for u in t]),78*np.sin(pi*np.clip(t*.98+.01,0,1))**.75);ear.append(e);P.mass(e,1,0);P.mark([rib(A([a+d*u for u in np.linspace(.17,.83,16)]),sn(16,34))],0);P.guide([rib(A([a+d*u for u in np.linspace(.17,.83,16)]),sn(16,34))],5)
    for k in range(3):
        m=P.mask(mp(cr(HR,8,True),k))
        def sh(x,y,k=k):a=np.arctan2(y-500,x-500);return -((a-ph-k*2*pi/3+pi)%(2*pi)-pi)*Rm+20,R0-np.hypot(x-500,y-500)
        def flow(x,y):s_,h=sh(x,y);return np.arctan2(y-500,x-500)+pi/2-(.35 if h<130 else .1)
        def dn(x,y):s_,h=sh(x,y);return 0 if (s_>-66 or s_<-150 or h<112) else 1
        fur(P,m,flow,60,15,36,0,dn,5,seed=5+k)
        e=mp([(64,204)],k)[0];P.mark([ell(*e,14,12)],0);P.mark([ell(*e,6.5)],1);P.guide([ell(*e,12)],6)
        P.mark([rib(mp(cr(q,8),k),w) for q,w in(([(-152,206),(-212,190),(-232,134),(-190,92)],sn(25,11)),([(130,164),(110,162),(92,170)],sn(17,5)),([(-6,218),(-12,176),(10,132)],sn(17,11)),([(-36,192),(-42,150),(-18,112)],sn(17,12)),([(-68,192),(-76,156),(-54,122)],sn(17,11)),([(-240,88),(-290,78),(-350,34)],sn(17,8)),([(-296,204),(-280,196),(-268,186)],sn(17,5)))],0);P.guide([rib(mp(cr([(-152,206),(-212,190),(-232,134),(-190,92)],8),k),1)],6)
    P.mass(star8(500,500,52,6,pi/6,.4,.8))
    for i in range(36):a=i*2*pi/36;P.mass(fl(C+U(a)*424,a+pi/2-.5,84,20,.55,0,.42),1,2.6)
    fill(P,P.mask(ell(500,500,404)),18,13,12,big=27,seed=7,air=2.2);brush(P,'52')
    shapes('52',[(ring(500,500,404),6),(A([*V,V[0]]),7)]+[(mp(ring(-120,150,150,70),k),7) for k in range(3)]+[(mp(ring(56,194,74,46,-.5),k),7) for k in range(3)]+[(mp(p,k),5) for p,_ in LG for k in range(3)])
def n53():
    P=Print(53)
    for z in(0,1):
        f=(lambda p:mir(p)) if z else (lambda p:A(p));sg=-1 if z else 1
        # tail: one big flame with smaller ones peeling off
        tp=cr([(262,792),(170,800),(96,730),(98,620),(150,540),(140,440),(92,372)],16);k=np.linspace(0,1,len(tp));tw=np.interp(k,[0,.2,.45,.7,1],[22,84,104,74,3]);n=nrm(tp);pe=[]
        for u,s in((.3,1),(.42,1),(.55,1),(.68,1),(.5,-1),(.64,-1),(.78,-1)):
            i=int(u*(len(tp)-1));d=np.arctan2(*(tp[i+2]-tp[i-2])[::-1]);b=tp[i]+n[i]*s*tw[i]*.34;pe.append(fl(b,d+s*.15,120,34,s*.7,0,.4))
        P.mass([f(rib(tp,tw))]+[f(q) for q in pe],1,6);P.mark([f(rib(tp[int(a*len(tp)):int(b*len(tp))]+n[int(a*len(tp)):int(b*len(tp))]*o,sn(int(b*len(tp))-int(a*len(tp)),9))) for a,b,o in((.10,.42,8),(.2,.55,-18),(.36,.78,16),(.5,.92,-3))],0)
        bd=f(cr(FX,9,True));P.mass(bd,1,6);m=P.mask(bd)
        def fw(x,y,z=z):
            X=1000-x if z else x;a=np.arctan2(.9,-.32) if y>430 else np.arctan2(.75,-.7);return pi-a if z else a
        fur(P,m,fw,66,16,42,0,lambda x,y,z=z:0 if (y<430 or (1000-x if z else x)>(300 if y>590 else 338) or y>740) else 1,8,seed=9)
        bb=f(cr([(424,470),(398,470),(372,500),(360,560),(370,620),(392,676),(406,650),(414,590),(406,540),(418,506)],7,True));P.mark([bb],0,m);P.mark([f(fl(b_,1.75+.1*q_,62,11,.3)) for q_,b_ in enumerate(((404,484),(384,520),(402,540),(380,580),(396,600)))],1,P.mask(bb));P.guide([bb],6);P.mark([f(cr([(446,440),(420,436),(396,424),(380,430),(404,450),(424,458)],6,True))],0,m)
        P.mark([f(rib(cr(q,8),w)) for q,w in(([(338,776),(272,760),(262,690),(318,636)],sn(25,11)),([(380,262),(378,300),(362,334)],sn(17,12)),([(396,700),(394,750),(400,800)],sn(17,7)),([(316,366),(292,404),(280,446)],sn(17,9)))],0)
        e=f([(386,386)])[0];P.mark([cr(f([(366,388),(384,374),(404,392),(384,398)]),5,True)],0);P.mark([ell(*e,5)],1);P.guide([cr(f([(366,388),(384,374),(404,392),(384,398)]),5,True),f(rib(cr([(338,776),(272,760),(262,690),(318,636)],8),1))],6)
    # the thistle
    st=cr([(500,840),(496,680),(504,520),(500,360)],14);P.mass(rib(st,13),1,4);c=(500,300)
    for i,q in enumerate(np.linspace(-1,1,11)):P.mass(fl((500+q*22,270),-pi/2+q*.62,140-30*abs(q),19,-q*.2,q*.5,.55),1,2.6)
    P.mass(ell(500,310,50,54),1,5);P.mark([rib(A([(500+x-26,310+y),(500+x,310+y+16),(500+x+26,310+y)]),A([1,5,1])) for x,y in((0,-26),(-20,-6),(20,-6),(0,12),(-18,28),(18,28))],0,P.mask(ell(500,310,46,50)))
    for z in(1,-1):
        for y,L,w,a in((476,60,20,.8),(600,84,28,.95),(716,118,36,1.15)):
            for q in leafy((500,y),-pi/2+z*a,L,w,-z,3):P.mass(q,1,2.6)
    for q in roots((500,832),7,112,13,1.4):P.mass(q,1,3)
    P.mass(star8(500,108,56,8),1,6)
    for z in(1,-1):
        garland(P,[(500+z*92,92),(500+z*200,120),(500+z*320,190),(500+z*404,300)],78,24,7,6)
    fill(P,P.mask(ell(500,510,440,450)),14,12,13,big=25,seed=3,air=2.4);brush(P,'53')
    shapes('53',[(A([(500,50),(500,950)]),4),(ring(500,300,52,60),7)]+[(f(q),w) for f in(A,mir) for q,w in((ring(300,640,92,180,.16),7),(ring(372,386,60,48,.3),7),(cr([(262,792),(170,800),(96,730),(98,620),(150,540),(140,440),(92,372)],8),8),(A([(340,330),(386,238),(396,336)]),5))]+[(ring(500,870,120,46),5)])
def n54():
    P=Print(54)
    nk=cr([(560,716),(430,722),(300,676),(206,570),(176,430),(222,290),(340,200),(476,196),(562,276),(560,372),(512,440)],16);k=np.linspace(0,1,len(nk));nw=np.interp(k,[0,.12,.3,.7,.9,1],[90,128,104,54,46,52]);n=nrm(nk)
    # long flames sweep round the page like the arms of a whirlpool
    W=[]
    for i in range(8):W.append(((470+i*13,752-i*26),.50-.035*i,760-84*i,72-4*i,-2.35-.03*i))
    for b,a,L,w,bd in W:
        q=fl(b,a,L,w,bd,0,.5);P.mass(q,1,5);sp=spine(b,a,L,bd,0,60);nn=nrm(sp);P.mark([rib(sp[16:56],sn(40,w*.17))]+[rib(sp[u:u+13]+nn[u:u+13]*z*w*.25,sn(13,w*.11)) for u in(12,26,38) for z in(1,-1)],0)
    P.mass(rib(nk,nw),1,6);m=P.mask(rib(nk,nw));L=len(nk);o=[]
    for r_,i in enumerate(range(8,L-22,10)):
        a=np.arctan2(*(nk[i+2]-nk[i-2])[::-1])+pi
        for u in((-.3,.02,.34) if nw[i]>84 else (-.16,.2) if r_%2 else (.02,)):b=nk[i]+n[i]*u*nw[i];o.append(fl(b+U(a-pi)*22,a-.15,50*(.7+nw[i]/260),max(8,nw[i]*.13),.3,0,.6))
    P.mark(o,0,m)
    hd=cr([(566,392),(572,428),(552,462),(520,486),(484,512),(440,552),(424,560),(430,540),(456,502),(474,464),(486,426),(512,400),(540,384)],8,True);P.mass(hd,1,5);P.mark([rib(cr([(478,470),(500,474),(508,496)],7),sn(15,7)),rib(cr([(486,494),(462,516),(438,544)],7),sn(15,5)),ell(526,434,11,10)],0);P.mark([ell(525,435,5)],1);P.guide([ell(526,434,11,10),rib(cr([(478,470),(500,474),(508,496)],7),1)],6)
    P.mass(ell(350,410,66));P.mark([ell(378,394,58)],0);P.guide([ell(378,394,58)],5)
    for z,b,a,q in((1,(120,842),-.25,250),(1,(250,900),-.2,230),(1,(410,930),-.2,200)):
        for c_ in curl(b,a,q,22,-z,1.15):P.mass(c_,1,3)
    fill(P,P.mask(ell(500,500,450)),18,11,14,big=30,seed=11,air=2.3);brush(P,'54')
    shapes('54',[(ring(500,480,400),4),(nk,9),(ring(510,440,62,46,-.6),7),(A([(486,480),(424,560),(510,500)]),5)]+[(spine(b,a,L,bd),4) for b,a,L,w,bd in W[::2]]+[(ring(350,410,66),6)])
def n55():
    P=Print(55);c=500
    ar=np.vstack([cr([(300,850),(286,640),(292,420),(360,240),(500,150)],14),cr([(500,150),(640,240),(708,420),(714,640),(700,850)],14)[1:]]);ar=np.vstack([ar,[(300,850)]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(ar[:-1],axis=0).T))];T=d[-1]
    # flames all the way round, growing toward the top
    for z in(1,-1):
        for i in range(11):
            q=(i+.4)/11*T/2;j=np.searchsorted(d,q);p=ar[j].copy()
            if z<0:p[0]=1000-p[0]
            t=i/10;P.mass(fl(p+A([z*16,10]),-pi/2+(-z)*(1.05-.72*t),118+34*t,42,z*.95,-z*.35*(i%2),.36),1,4)
    P.mass(fl((500,166),-pi/2,130,50,0,0,.4),1,4)
    P.mass(ar+(ar-A([500,520]))*.10,1,0);P.mark([ar+(ar-A([500,520]))*.035],0);P.mass(ar,1,0);P.guide([ar],8);m=P.mask(ar)
    # moth, white on black
    f=lambda p,z:A([(500+z*(x-500),y) for x,y in p])
    for z in(1,-1):
        hw=cr(f([(506,470),(560,476),(620,520),(626,580),(590,622),(548,612),(520,560)],z),8,True);fw=cr(f([(506,404),(560,350),(640,318),(690,330),(684,392),(650,456),(590,492),(516,480)],z),8,True)
        for w_ in(hw,fw):P.mark([w_ + (w_-w_.mean(0))*.06],1);P.mark([w_],0,m);P.guide([w_],7)
        P.mark([ell(*f([(622,392)],z)[0],27)],1);P.mark([ell(*f([(622,392)],z)[0],18)],0);P.mark([ell(*f([(622,392)],z)[0],10)],1);P.guide([ell(*f([(622,392)],z)[0],27)],5);P.mark([ell(*f([(584,562)],z)[0],15)],1);P.mark([ell(*f([(584,562)],z)[0],7)],0)
        for b,a,L,w in(((520,438),-.62,80,11),((522,456),-.12,72,11),((530,470),.16,110,9),((662,346),2.6,60,8),((676,372),2.2,46,7),((524,500),.62,60,9),((536,540),.95,52,8)):P.mark([f(fl(b,a,L,w,.3),z)],1,m)
        P.mark([f(rib(np.linspace((622+x,600-abs(x)*.2),(616+x*.9,584),3),A([1,4,1])),z) for x in(-46,-30,-14)],1,m)
        an=cr(f([(508,372),(530,320),(572,286)],z),8);P.mark([rib(an,5)]+[rib(A([an[i],an[i]+U(np.arctan2(*(an[i]-an[i-1])[::-1])+s*.9)*(22-i*.6)]),A([3.6,1])) for i in range(4,16,2) for s in(1,-1)],0,m)
    bd=cr([(500,372),(520,392),(522,450),(516,540),(500,610),(484,540),(478,450),(480,392)],8,True);P.mark([bd+(bd-bd.mean(0))*.16],1);P.mark([bd],0);P.mark([rib(cr([(482,y),(500,y+9),(518,y)],5),sn(11,6)) for y in(424,450,476,502,528,554)],1,P.mask(bd));P.guide([bd],6)
    # candle
    P.mark([cr([(462,850),(462,752),(480,744),(500,752),(520,742),(538,752),(538,850)],1,True)],0,m);P.mark([rib(A([(524,764),(524,846)]),A([7,3])),rib(cr([(474,752),(478,784),(474,802)],6),sn(13,7))],1);fm=cr([(500,736),(478,704),(490,674),(500,634),(512,676),(522,704)],8,True);P.mark([fm+(fm-fm.mean(0))*.22],1);P.mark([fm],0);P.mark([cr([(500,730),(491,706),(500,680),(509,706)],6,True)],1);P.guide([fm,A([(462,850),(462,752),(538,752),(538,850)])],6)
    P.mark([rib(A([A([500,700])+U(a)*46,A([500,700])+U(a)*(82 if i%2 else 66)]),A([5,1])) for i,a in enumerate(np.linspace(-pi-.25,.25,13)) if abs(a+pi/2)>.5],0,m)
    for z in(1,-1):
        for b,a,L,w,h in(((500+z*62,852),-pi/2+z*.12,150,22,.7),((500+z*92,852),-pi/2+z*.22,206,28,.45),((500+z*132,852),-pi/2+z*.16,150,24,.4),((500+z*160,852),-pi/2+z*.1,100,18,.4)):P.mark([fl(b,a,L,w,z*h*(1 if L>120 else -1),0,.4)],0,m)
    inn=cv2.erode(m,np.ones((int(14*Z),)*2,np.uint8));P.I^=0
    fill(P,inn,30,7,11,c=0,big=22,seed=5)
    # a ledge
    P.mass(cr([(236,846),(764,846),(744,886),(620,894),(500,936),(380,894),(256,886)],1,True),1,6);P.mark([rib(A([(268,866),(732,866)]),5)]+[ell(500+x,884,6) for x in(-60,0,60)],0)
    for z in(1,-1):
        for q in curl((500+z*300,850),-pi/2+z*.75,300,26,-z,1.1)+[fl((500+z*300,850),-pi/2+z*.1,150,30,z*.7,0,.4),fl((500+z*300,850),-pi/2+z*1.35,130,24,-z*.7,0,.4)]:P.mass(q,1,3)
    fill(P,1-P.mask(ell(500,560,330,440))&P.mask(A([(70,70),(930,70),(930,930),(70,930)])),10,14,20,big=26,seed=8,air=4);brush(P,'55')
    shapes('55',[(ar[::4],8),(A([(500,60),(500,940)]),4)]+[(ring(500+z*110,405,92,72,-z*.5),6) for z in(1,-1)]+[(ring(500+z*66,560,56,56),6) for z in(1,-1)]+[(ring(500,490,22,120),6),(A([(462,850),(462,752),(538,752),(538,850)]),6),(ring(500,694,24,54),5),(A([(236,846),(764,846)]),6)])
if __name__=='__main__':
    import traceback
    ks=sys.argv[1:] or [str(i) for i in range(50,56)];ok=[]
    for k in ks:
        try:globals()['n'+k]();ok.append(k)
        except Exception:traceback.print_exc()
    im=Image.new('RGB',(1500,((len(ok)+1)//2)*750))
    for i,k in enumerate(ok):im.paste(Image.open(f'../art/{k}c.webp').resize((744,744)),(i%2*750,i//2*750))
    im.save('/tmp/re.png')
