exec(open('lib2.py').read())
def bird(k=0):  # raven, facing right, standing at (430,790)
    B=Polygon(np.vstack([spl([(672,268),(615,236),(552,246),(500,290),(452,352),(380,430),(300,530),(226,640),(150,752),(118,812)],n=8),spl([(150,812),(190,806),(262,742),(338,700),(405,694),(470,674),(545,626),(606,556),(646,474),(664,402),(676,352)],n=8)])).buffer(0)
    U=Polygon(np.vstack([spl([(664,262),(715,262),(775,282),(826,322),(834,344)]),spl([(834,344),(780,332),(720,328),(664,330)])])).buffer(0);L_=Polygon(spl([(664,332),(720,332),(780,336),(816,346),(770,358),(712,362),(666,360)])).buffer(0)
    return unary_union([B,U,L_]).buffer(3).buffer(-3)
LEGS=[[(440,680),(452,740),(446,792)],[(372,694),(386,748),(382,800)]]
def legs(g,c,T=lambda p:A(p,float),w=1):
    for l in LEGS:
        g.ink(T(l),17*w,c,ends=(1,.7));x,y=l[-1]
        for d in((40,8),(24,18),(-26,12)):g.ink(T([(x,y),(x+d[0]*.6,y+d[1]*.3),(x+d[0],y+d[1])]),9*w,c,ends=(1,.3))
def window():
    ar=lambda i:Polygon(np.vstack([spl([(240+i,430),(262+i*.9,300),(350+i*.6,190),(500,96+i*1.25)],n=16),mirp(spl([(240+i,430),(262+i*.9,300),(350+i*.6,190),(500,96+i*1.25)],n=16))[::-1],[(760-i,790-i*.3),(240+i,790-i*.3)]])).buffer(0)
    O,Iw=ar(0),ar(42);sill=box(180,790,820,850)
    cat=Polygon(np.vstack([spl([(560,792),(548,730),(556,650),(582,590),(600,560),(592,520),(590,470),(596,426)],n=8),[(618,452)],spl([(622,452),(646,446),(670,452)]),spl([(696,426),(702,470),(700,520),(694,558),(716,600),(742,670),(748,740),(738,792)],n=8)])).buffer(0)
    tl=res(spl([(735,770),(790,780),(806,830),(792,890),(806,930),(830,922)]),3);TAIL=ribU(tl,np.linspace(30,17,len(tl)))
    mul=[box(492,60,508,800),box(200,452,800,468)]
    step(15,'a',lambda g:pencil(g,[A(O.exterior.coords),A(sill.exterior.coords),[(500,96),(500,790)],[(240,460),(760,460)],circ(384,340,62),ell(647,500,54,58),ell(650,690,100,110)],o=.85,w=11))
    def b(g):
        g.fill(O);g.contour(O,14,l=(0,0));g.contour(Iw,10,l=(0,0))
        for m in mul:q=m.intersection(Iw);g.fill(q.buffer(2));g.contour(q,8,l=(0,0))
        q=Point(384,340).buffer(62).difference(Point(412,330).buffer(52));g.fill(q);g.contour(q,8,l=(0,0));outline(g,[sill],14);g.fill(cat,K);g.fill(TAIL,K)
    step(15,'b',b)
    g=G();B=ground(g,seed=31);WL=box(30,30,970,790)
    r=R_(4);y=36;row=0          # stone wall
    while y<800:
        h=62;x=36-(row%2)*70
        while x<970:
            w=r.uniform(110,170);q=box(x+4,y+4,x+w-4,y+h-4).buffer(-6).buffer(6).intersection(box(34,34,966,788)).difference(O.buffer(16))
            for z in getattr(q,'geoms',[q]):
                if z.area>200:g.fill(z);g.eng(z,par(r.uniform(-.25,.25),8,cx=x+w/2,cy=y+h/2,R=140),lambda p,y=y,h=h,k=r.uniform(.25,.7):np.clip(k+.45*np.sin(p[:,0]/19+p[:,1]/7)+(p[:,1]-y-h*.6)/h,0,1),6)
            x+=w
        y+=h;row+=1
    g.fill(O.buffer(9),K);g.fill(O);g.eng(O.difference(Iw),[A(ar(i).exterior.coords) for i in range(5,42,8)],lambda p:np.clip((p[:,0]-300)/600,.15,.9),6);g.contour(O,7,l=(0,0));g.fill(Iw.buffer(-3),K)
    IN=Iw.buffer(-8);C=Point(384,340);rr=[]
    for i in range(46):
        a=2*pi*i/46;t=np.linspace(84,190+60*(i%2),20);p=np.c_[384+t*np.cos(a),340+t*np.sin(a)];k=shapely.contains_xy(IN,p[:,0],p[:,1]);p=p[k];
        if len(p)>4:rr.append((p,2.6*np.sin(np.linspace(.2,pi,len(p)))+.3))
    g.ribs(rr,S);crescent(g,384,340,62)
    for x,y_,z in((560,300,24),(610,262,24),(660,224,24),(560,170,14),(330,560,16),(430,620,18),(440,200,13),(320,700,12),(700,380,14)):star(g,x,y_,z)
    dots(g,[(530,400,3.5),(300,470,3.5),(360,640,3.5),(450,530,3.5),(450,730,3.5),(560,480,3.2)])
    for x,h in((300,120),(352,170),(406,110),(452,140)):   # far firs
        for i in range(7):
            v=784-h*.08-i*h/7;ww=30*(1-i/7.6)
            for s in(1,-1):g.ink([(x,v-10),(x+s*ww*.5,v-2),(x+s*ww,v+7)],6,S,ends=(1,.1))
    for m in mul:q=m.intersection(Iw.buffer(4));g.fill(q.buffer(6),K);g.fill(q);g.eng(q,par(pi/2 if q.bounds[3]-q.bounds[1]>100 else 0,6),lambda p:np.full(len(p),.35),4)
    g.fill(cat.buffer(8).difference(sill),S) if 0 else None
    g.fill(cat.buffer(7));g.fill(cat,K)
    for s in(1,-1):hair(g,cat.buffer(-9),lambda p:pi/2+.004*(p[:,0]-647),lambda p:np.full(len(p),30.),lambda p:np.clip((abs(p[:,0]-647)-52)/60,0,1)*(p[:,1]>560),260,3.4,S,seed=6+s,bend=.06)
    g.fill(sill.buffer(7),K);g.fill(sill);g.eng(sill,par(0,9,cy=820),lambda p:np.clip((p[:,1]-795)/60+.25*np.sin(p[:,0]/37),0,1),7);g.fill(box(30,860,970,966),K)
    g.fill(TAIL.buffer(7));g.fill(TAIL,K)
    for x in(260,340):pass
    fl_=box(250,742,330,792);g.fill(P([(246,740),(334,740),(322,792),(258,792)],n=4).buffer(6),K);g.fill(P([(246,740),(334,740),(322,792),(258,792)],n=4))
    for a in(-2.5,-2.0,-1.57,-1.1,-.65):leaf(g,290,742,a,86,18)
    r=R_(8);
    for _ in range(26):x=r.uniform(60,700);y_=r.uniform(880,950);g.ink([(x,y_),(x+r.uniform(30,90),y_+r.uniform(-4,4))],3.4,S,ends=(0,0))
    g.save('15c')
def oak(cx,cy,s,rot=0):
    h=[(0,-300),(40,-290),(74,-250),(66,-205),(52,-185),(96,-190),(140,-150),(134,-96),(76,-66),(130,-62),(168,-10),(150,46),(82,58),(116,72),(138,116),(112,156),(52,140),(66,170),(58,204),(24,214),(8,236)]
    p=spl(h,n=8);q=np.vstack([p,(p*[-1,1])[::-1]]);return af.translate(af.rotate(af.scale(Polygon(q).buffer(0),s,s,origin=(0,0)),rot,origin=(0,0)),cx,cy)
def leaf2():
    V=[((0,150),(56,140)),((0,96),(70,92),(112,112)),((0,30),(80,14),(142,-4)),((0,-60),(70,-92),(118,-138)),((0,-150),(34,-200),(52,-248))]
    def veins(g,cx,c,w):
        T=lambda p:A(p,float)*1.12+A([cx,470])
        g.ribs([(res(T([(0,330),(0,-300)])),np.linspace(15,2.5,len(res(T([(0,330),(0,-300)]))))*w)],c)
        for v in V:
            for s in(1,-1):
                q=res(spl(T([(s*x,y) for x,y in v])));g.ribs([(q,np.linspace(8,1.5,len(q))*w)],c)
                for f,l in((.45,26),(.72,20)):
                    i=int(f*len(q));d=q[min(i+1,len(q)-1)]-q[i-1];a=np.arctan2(d[1],d[0])
                    for z in(.75,-.75):
                        t=np.linspace(0,l,5);g.ribs([(q[i]+np.c_[t*np.cos(a+z),t*np.sin(a+z)],np.linspace(3.6,.8,5)*w)],c)
    L1,L2=oak(268,470,1.12*.98),oak(732,470,1.12*.98)
    st=lambda x:LineString([(x,690),(x-6,790),(x+8,860)]).buffer(8)
    step(16,'a',lambda g:pencil(g,[[(500,50),(500,950)]]+[z for x in(268,732) for z in([(x,130),(x,860)],ell(x,450,176,300))],o=.85,w=11))
    def b(g):
        g.ribs([(A([(500,y) for y in np.linspace(40,960,30)],float),np.full(30,8.))])
        for q,x in((L1,268),(L2,732)):q=q.union(st(x));outline(g,[q],13);veins(g,x,K,.9)
    step(16,'b',b)
    g=G();ground(g,seed=32);LH=box(58,58,500,942);g.fill(LH)
    r=R_(2);D=[]
    for _ in range(1500):
        x,y=r.uniform(66,492),r.uniform(66,934);d=min(x-58,500-x,y-58,942-y)
        if r.random()<np.clip(1-d/70,0,1)**2*.8:D.append((x,y,r.uniform(1.6,3.6)))
    dots(g,D,K);q=L1.union(st(268));g.fill(q,K);veins(g,268,S,1)
    rays(g,732,450,215,430,84,3,avoid=unary_union([box(0,0,506,1000),L2.buffer(20)]))
    q=L2.union(st(732));g.fill(q.buffer(8),K);g.fill(q);g.eng(L2,[A([(732+s*t,470+o+abs(t)*-.55) for t in np.linspace(0,210,30)]) for o in np.arange(-420,420,11) for s in(1,-1)],lambda p:np.clip(.75-abs(p[:,0]-732)/120,0,.8)*(p[:,0]>732)+np.clip(.35-abs(p[:,0]-732)/150,0,1),4.6);veins(g,732,K,1)
    for x,y,z in((560,110,16),(905,110,22),(560,880,20),(905,880,16)):star(g,x,y,z)
    for x,y in((110,880),(420,110)):   # acorn, printed positive
        pass
    ac=P([(400,842),(436,842),(440,872),(418,908),(396,872)],n=6);g.fill(ac,K);g.fill(P([(388,846),(398,822),(418,816),(438,822),(448,846)],n=6).buffer(5));g.fill(P([(388,846),(398,822),(418,816),(438,822),(448,846)],n=6),K);g.ink([(418,818),(424,800)],6)
    ac=af.translate(ac,166,0);ac=af.translate(ac,0,0);g.save('16c')
def crow():
    B=bird();br=res(spl([(40,846),(220,812),(430,806),(640,784),(820,800),(970,760)]),3);bw=np.linspace(46,20,len(br));BR=ribbon(br,bw)
    step(17,'a',lambda g:pencil(g,[ell(420,520,205,140)@A([[1,0],[0,1]]) if 0 else A(af.rotate(Polygon(ell(440,520,230,125)),-42).exterior.coords),circ(605,312,76),[(672,262),(834,342),(668,362)],[(330,640),(118,812)],br[::12]],o=.85,w=11))
    def b(g):outline(g,[B],14);legs(g,K);g.contour(BR,11,l=(.1,.1));g.fill(Point(640,292).buffer(9),K)
    step(17,'b',b)
    g=G();ground(g,seed=33);M=bigmoon(g,480,450,372,.6,seed=3)
    g.fill(B.buffer(5).union(ribU(br,bw+10)),K);g.fill(B,K);legs(g,K)
    W=[[(500,352),(440,440),(352,560),(250,690)],[(540,372),(486,464),(396,584),(286,706)],[(572,400),(520,494),(436,606),(330,694)],[(590,440),(546,530),(470,620)],[(486,520),(400,640)],[(230,660),(140,790)],[(262,690),(176,796)],[(600,268),(562,292),(536,330)],[(620,420),(596,500),(556,566)],[(690,300),(760,312),(812,334)]]
    for w in W:g.ink(w,9 if len(w)>3 else 7,S,ends=(.05,.05))
    g.fill(Point(640,292).buffer(9));g.fill(Point(642,292).buffer(4.6),K)
    g.eng(BR,[br+nrm(br)*(bw*u)[:,None] for u in np.linspace(-.42,.42,5)],lambda p:np.clip(.55+.4*np.sin(p[:,0]/23+p[:,1]),0,1),5,S)
    for i,s in((250,-1),(620,-1),(760,1),(860,-1)):
        k=np.argmin(abs(br[:,0]-i));tw=res(spl([br[k],br[k]+A([40,s*44]),br[k]+A([96,s*66])]),3);g.ribs([(tw,np.linspace(15,7,len(tw)))]);
        inm=lambda z:M.contains(Point(z))
        g.ribs([(tw,np.linspace(9,3,len(tw)))],S if not inm(tw[-1]) else K)
        for z in(-.6,.1,.8):
            a=np.arctan2(s*22,56)+z;leaf(g,*tw[-1],a,58,14,m=s)
    sky(g,5,8,M.buffer(24).union(BR.buffer(80)));g.save('17c')
def forest():
    r=R_(11);gy=800
    def trunk(x,w,top,bot,lean=0,root=1):
        l=[(x-w*2.1*root,bot+16),(x-w*.8,bot-40),(x-w*.55+lean*.3,(top+bot)/2),(x-w*.45+lean,top)];q=[(x+w*.45+lean,top),(x+w*.55+lean*.3,(top+bot)/2),(x+w*.8,bot-40),(x+w*2.1*root,bot+16)];return Polygon(np.vstack([spl(l),spl(q),[(x,bot+4)]])).buffer(0)
    F=[(110,64,24,900,-20),(405,46,24,880,14),(880,76,24,920,24)];Bk=[(215,24),(300,17),(520,20),(610,26),(700,18),(790,22),(48,18),(960,20)]
    FT=[trunk(*f) for f in F];BT=[trunk(x,w,24,770-(i%3)*18,0,.7) for i,(x,w) in enumerate(Bk)]
    step(18,'a',lambda g:pencil(g,[circ(590,270,112),[(40,800),(300,770),(640,775),(960,805)]]+[[(x+l,24),(x,b)] for x,w,t,b,l in F]+[[(x,24),(x,765)] for x,w in Bk[:6]],o=.85,w=11))
    def b(g):
        c=Point(590,270).buffer(112);g.fill(c);g.contour(c,12,l=(0,0))
        for q in BT:g.fill(q.intersection(box(24,24,976,900)));g.contour(q.intersection(box(24,24,976,900)),8,l=(0,0))
        for q in FT:g.fill(q.buffer(7));g.fill(q,K)
        g.ink([(30,800),(300,772),(640,776),(970,806)],10)
    step(18,'b',b)
    g=G();ground(g,seed=34);rays(g,590,270,130,420,100,3);bigmoon(g,590,270,112,.8)
    fr=box(26,26,974,974)
    for i,(q,(x,w)) in enumerate(zip(BT,Bk)):
        q=q.intersection(fr);g.fill(q.buffer(7),K);g.fill(q);g.eng(q,par(pi/2,6,cx=x),lambda p,x=x,w=w:np.clip((p[:,0]-x)/w*1.0+.12,0,.9),4.4)
        for _ in range(16):
            y=r.uniform(40,740);l=r.uniform(.4,1)*w;s=r.choice([-1,1]);g.ink([(x+s*w*.56,y),(x+s*(w*.56-l*.5),y+3),(x+s*(w*.56-l),y)],r.uniform(4,8),K,ends=(1,0))
    GD=Polygon(np.vstack([spl([(24,806),(200,776),(420,768),(640,772),(820,790),(976,808)]),[(976,976),(24,976)]])).buffer(0);g.fill(GD,K)
    pt=Polygon(np.vstack([spl([(604,770),(640,810),(590,860),(520,910),(450,975)]),spl([(690,975),(700,910),(716,860),(690,810),(622,770)])])).buffer(0);g.fill(pt);g.eng(pt,par(.02,9,cy=870),lambda p:np.clip(.2+.5*np.sin(p[:,0]/23+p[:,1]/9)+.3*(p[:,0]>640),0,1),5)
    grass(g,850,300,7,52);g.fill(pt.buffer(-6)) if 0 else None
    for (x,w,t,bt,l),q in zip(F,FT):
        q=q.intersection(fr);g.fill(q.buffer(9));g.fill(q,K);n=int(w/7);L=[]
        for u in np.linspace(-.5,.5,n+5):
            y=np.linspace(24,bt,90);L.append(np.c_[x+l*(1-(y-24)/(bt-24))+u*w*(1+.5*np.clip((y-bt+190)/190,0,1)**2*2.2)+3*np.sin(y/31+u*9),y])
        g.eng(q.buffer(-6),L,lambda p:np.clip(.22+.6*np.sin(p[:,1]/24+p[:,0]/5),0,1),4.6,S)
        for y,s,ln in((180,1,150),(330,-1,130),(110,-1,110)):
            if 60<x+s*ln<960:
                x0=x+l*(1-(y-24)/(bt-24));p=res(spl([(x0+s*w*.3,y+30),(x0+s*(w*.5+ln*.5),y-10),(x0+s*(w*.5+ln),y-66)]),3);wd=np.linspace(w*.36,4,len(p));g.fill(ribU(p,wd+13));g.fill(ribU(p,wd),K);g.fill(q.buffer(-4),K) if 0 else None
    # hollow with someone in it
    hx,hy=890,610;h=P([(hx,hy-62),(hx+24,hy-18),(hx+20,hy+40),(hx,hy+66),(hx-20,hy+40),(hx-24,hy-18)]);g.fill(h.buffer(6));g.fill(h,K)
    for s in(1,-1):g.fill(Polygon(tf(leafshape(15,5),hx+s*10-7.5,hy-8,0)))
    for x,y,k in((250,905,1),(300,930,.7),(770,935,.9)):
        c=P([(x-34*k,y),(x-26*k,y-24*k),(x,y-36*k),(x+26*k,y-24*k),(x+34*k,y),(x,y+5*k)],n=6);s=P([(x-7*k,y),(x-10*k,y+40*k),(x+10*k,y+40*k),(x+7*k,y)],n=4)
        for q in(s,c):g.fill(q.buffer(5),K);g.fill(q)
        for a,b_,z in((-.4,.3,5),(.3,.45,5),(0,.75,4),(.62,.16,3)):g.fill(Point(x+34*k*a,y-34*k*b_).buffer(z*k),K)
    g.save('18c')
def candle():
    CB=Polygon(np.vstack([spl([(432,560),(446,546),(500,540),(554,546),(568,560)]),spl([(568,560),(574,620),(566,700),(570,800)]),spl([(430,800),(434,700),(428,620),(432,560)])])).buffer(0)
    DR=[P([(556,556),(582,566),(588,640),(582,700),(570,716),(558,700),(556,620)],n=6),P([(430,556),(412,568),(406,610),(414,640),(426,630),(436,590)],n=6),P([(486,552),(476,590),(478,650),(490,664),(500,650),(502,590)],n=6)]
    TR=Polygon(ell(500,812,190,44));CUP=P([(400,786),(600,786),(588,824),(412,824)],n=6);HN=[A(c) for c in(circ(716,802,46),circ(716,802,24))]
    FLM=P([(500,262),(548,352),(562,420),(540,474),(500,494),(460,474),(438,420),(456,346)]);INr=P([(502,372),(526,420),(520,458),(500,474),(480,458),(474,420)])
    sm=res(spl([(500,250),(540,212),(520,168),(440,150),(400,190),(440,232),(560,238),(690,200),(720,130),(660,84),(590,96),(596,140),(650,140)]),3);sw=lambda:9+24*np.abs(np.sin(np.linspace(.15,3.3*pi,len(sm))))**1.2
    SM=ribU(sm,sw())
    step(19,'a',lambda g:pencil(g,[[(500,70),(500,900)],[(432,552),(432,800),(568,800),(568,552),(432,552)],A(FLM.exterior.coords),ell(500,812,190,44),circ(716,802,46),sm[::8]],o=.85,w=11))
    def b(g):
        g.fill(Point(716,802).buffer(46).difference(Point(716,802).buffer(24)));[g.ribs([(h,np.full(len(h),11.))]) for h in HN]
        outline(g,[TR,CUP,CB]+DR,12);g.ink([(500,546),(500,500)],10);outline(g,[FLM,INr],11);g.fill(SM);g.contour(SM,9,l=(0,0))
    step(19,'b',b)
    g=G();ground(g,seed=35);al=unary_union([FLM.buffer(34),CB.buffer(26),SM.buffer(22),TR.buffer(20),Point(716,802).buffer(60)]);rays(g,500,410,150,600,150,3.4,avoid=al)
    c=circ(500,410,118);g.ribs([(p,np.full(len(p),2.6)) for r_ in(104,126) for p in [np.array([q for q in circ(500,410,r_) if not CB.buffer(16).contains(Point(q))])[ : ]] if 0],S)
    g.fill(Point(716,802).buffer(54),K);rg=Point(716,802).buffer(46).difference(Point(716,802).buffer(22));g.fill(rg);g.eng(rg,[circ(716,802,r_) for r_ in range(26,46,6)],shade(rg,(16,12),.1),5)
    for q,v in((TR,(60,24)),(CUP,(70,8)),(CB,(74,0))):
        g.fill(q.buffer(8),K);g.fill(q)
        if q is TR:g.eng(q,[ell(500,812,190*k,44*k) for k in np.linspace(.3,.97,9)],lambda p:np.clip(.25+.6*np.clip((p[:,0]-430)/230,0,1)+.3*np.sin(p[:,0]/29),0,1),6)
        elif q is CUP:g.eng(q,par(pi/2,9),lambda p:np.clip((p[:,0]-470)/120,.05,.95),7)
        else:g.eng(q,[np.c_[np.linspace(424,580,30),y+7*np.sin(np.linspace(0,pi,30))] for y in range(545,810,8)],lambda p:np.clip((p[:,0]-505)/62,0,1)*.95+np.clip((448-p[:,0])/20,0,.6),6.5)
        g.contour(q,7)
    for q in DR:g.fill(q.buffer(5),K);g.fill(q);g.eng(q,par(0,7),shade(q,(14,4)),5);g.contour(q,4)
    g.ink([(500,552),(498,524),(502,492)],10,K);g.fill(FLM);g.eng(FLM,[spl([(500,494),(500+k*62,440),(500+k*46,350),(500+k*3,262)]) for k in np.linspace(-1,1,17)],lambda p:np.clip(abs(p[:,0]-500)/80+.15*(p[:,1]>440),0,.9)*np.clip((p[:,1]-262)/60,0,1),6);g.fill(INr.buffer(5),K);g.fill(INr);g.ink([(500,520),(499,480),(503,452)],8,K,ends=(1,.5))
    g.fill(SM.buffer(6),K);g.fill(SM);W=sw();n=nrm(sm);g.eng(SM.buffer(-2),[sm+n*(W*u)[:,None] for u in(-.3,-.1,.12,.32)],lambda p:np.clip(.5+.5*np.sin(p[:,0]/27+p[:,1]/19),0,1),3.6)
    for m in(0,1):sprig(g,(mirp if m else A)([(620,966),(730,945),(840,900),(910,810)]),9,78,17)
    sky(g,6,9,al.buffer(16).union(box(0,720,1000,1000)),nd=8);g.save('19c')
def foxglove():
    st=res(spl([(500,975),(492,760),(505,560),(498,360),(515,200),(560,100)]),3);N=len(st);sw=np.linspace(24,5,N)
    bells=[];r=R_(5)
    for i in range(15):
        u=.30+.64*(i/15)**.95;j=int(u*N);k=(1-i/16.5)**.8;s=1 if i%2 else -1;bells.append((*st[j],s,(.86*(1-i/15)**.7+.16)))
    bells=[b for b in bells]
    def bell(x,y,s,k):
        T=lambda p:np.c_[x+s*A(p,float)[:,0]*k,y+A(p,float)[:,1]*k]
        bd=T(spl([(0,-4),(30,-16),(62,0),(96,40),(128,92),(150,112),(140,132),(112,150),(80,160),(58,156),(50,136),(38,96),(16,44),(2,14)],n=6));mo=T(ell(100,128,44,20)@A([[.86,-.42],[.42,.86]]).T+A([0,0])) if 0 else T(A(af.rotate(Polygon(ell(100,131,46,19)),-29).exterior.coords));lp=T(spl([(58,154),(86,178),(124,172),(146,142),(150,112),(130,140),(96,156)],n=6))
        return Polygon(bd).buffer(0),Polygon(mo).buffer(0),Polygon(lp).buffer(0),T
    LV=[((495,930),-2.75,300,64),((497,935),-.4,300,64),((494,860),-2.35,230,50),((497,850),-.8,230,50)]
    step(20,'a',lambda g:pencil(g,[st[::10]]+[z for x,y,s,k in bells for z in([(x,y),(x+s*96*k,y+118*k)],np.c_[x+s*100*k+46*k*np.cos(np.linspace(0,2*pi,24)),y+131*k+22*k*np.sin(np.linspace(0,2*pi,24))])]+[[p,(p[0]+L*np.cos(a),p[1]+L*np.sin(a))] for p,a,L,W in LV],o=.85,w=9))
    def b(g):
        for p,a,L,W in LV:q=Polygon(tf(leafshape(L,W,ser=.1),*p,a)).buffer(1);outline(g,[q],10);g.ink(tf([(0,0),(L*.5,3),(L*.95,0)],*p,a),6)
        g.fill(ribbon(st,sw));g.contour(ribbon(st,sw),8)
        for bl in bells[::-1]:
            q,m,l,T=bell(*bl);outline(g,[l,q],9 if bl[3]>.6 else 7);g.fill(m);g.contour(m,6,l=(0,0));
            for x,y in((86,132),(104,136),(118,124)):g.fill(Point(*T([(x,y)])[0]).buffer(4.4*bl[3]),K)
    step(20,'b',b)
    g=G();ground(g,seed=36);cr=crescent(g,225,225,100);al=unary_union([bell(*x)[0].buffer(26) for x in bells]+[LineString(st).buffer(30)])
    for p,a,L,W in LV:leaf(g,*p,a,L,W,.12,m=1 if np.cos(a)<0 else -1,halo=9)
    Q=ribbon(st,sw);g.fill(Q.buffer(7),K);g.fill(Q);g.eng(Q,[st+nrm(st)*(sw*u)[:,None] for u in(-.1,.12,.34)],lambda p:np.full(len(p),.7),4.5)
    for i in range(6):
        a=-pi/2+.5+(-1)**i*(.5+.12*i);p=st[N-1-i*7];lf=Polygon(tf(leafshape(30+i*3,8+i),*p,a));g.fill(lf.buffer(4),K);g.fill(lf);g.eng(lf,par(a,5,cx=p[0],cy=p[1],R=60),lambda q:np.full(len(q),.4),3)
    for x,y,s,k in bells[::-1]:
        q,m,l,T=bell(x,y,s,k);sp=Polygon(tf(leafshape(48*k,12*k),x,y,-pi/2+s*.9));g.fill(sp.buffer(3),K);g.fill(sp)
        for z in(l,q):g.fill(z.buffer(7),K);g.fill(z)
        L=[T(spl([(4,4),(34+20*v,20-26*v),(74+34*v,86-46*v),(100+44*v,134-22*v)])) for v in np.linspace(-1.1,1.1,15)]
        g.eng(q,L,shade(q,(-s*34*k,30*k),.06),5.2*max(k,.7));g.fill(m,K);mm=m.buffer(-4*k);g.fill(mm);g.eng(mm,par(.5*s,6,cx=x,cy=y+130*k,R=300),lambda p:np.full(len(p),.45),4)
        for a,b_ in((74,134),(90,128),(106,122),(120,116),(84,143),(101,138),(117,130)):
            c=T([(a,b_)])[0];g.fill(Point(*c).buffer(5*k),K)
        g.contour(q,5.5,l=(-.5*s,.5))
        for sg in(l,):g.contour(sg,4)
    for z,(a,b_) in enumerate(((180,560),(830,600))):   # belladonna berries
        pass
    sky(g,7,10,al.union(Point(225,225).buffer(130)).union(box(120,700,880,1000)),nd=12);g.save('20c')
def skull():
    CR=halfP([(500,150),(600,158),(692,205),(744,300),(746,400),(716,480),(708,540),(726,580),(704,634),(650,660),(628,690),(622,736),(560,748),(500,750)])
    SO=P([(566,452),(630,428),(690,452),(700,510),(672,560),(612,574),(566,544),(552,498)]);NS=halfP([(500,556),(516,574),(540,628),(528,648),(500,634)],6)
    JW=halfP([(500,738),(618,730),(636,770),(610,830),(560,862),(500,870)])
    def anem(g,x,y,R,rot,lv):
        n=8
        for ring_,(k,off) in enumerate(((1,0),(.8,pi/n))):
            for i in range(n):
                a=rot+off+2*pi*i/n;p=Polygon(tf(spl([(0,-6),(R*.45,-R*.30),(R*.86,-R*.27),(R*1.0,-R*.06),(R*.95,R*.12),(R*.84,R*.28),(R*.45,R*.30),(0,6)],n=6)*k,x,y,a)).buffer(0);g.fill(p.buffer(5),K);g.fill(p)
                if lv:g.eng(p,[tf(spl([(0,0),(R*.5*k,v*R*.26*k),(R*1.02*k,v*R*.24*k)]),x,y,a) for v in np.linspace(-1,1,9)],lambda q:np.clip(1.25-np.hypot(q[:,0]-x,q[:,1]-y)/(R*.62*k),0,.95),R*.045)
                else:g.contour(p,8,l=(0,0))
        g.fill(Point(x,y).buffer(R*.24),K)
        for i in range(18):a=i*pi/9;g.fill(Point(x+R*.32*np.cos(a),y+R*.32*np.sin(a)).buffer(R*.03),K if not lv else K);g.fill(Point(x+R*.24*np.cos(a+.1)*.86,y+R*.24*np.sin(a+.1)*.86).buffer(R*.018))
    FL=[(262,250,104,.2),(170,420,76,.7),(395,150,72,.4),(742,770,112,.1),(860,630,76,.5),(300,800,84,.9)]
    step(21,'a',lambda g:pencil(g,[circ(500,390,240),[(500,120),(500,900)],[(330,560),(350,700),(400,850),(600,850),(650,700),(670,560)],ell(626,500,72,70),ell(374,500,72,70)]+[circ(x,y,r) for x,y,r,_ in FL],o=.85,w=11))
    LVS=[(262,250,-2.7,150),(262,250,2.2,140),(395,150,-1.2,110),(170,420,2.6,110),(742,770,.4,160),(742,770,1.3,140),(860,630,-1.0,130),(860,630,-.1,100),(300,800,2.5,140),(300,800,1.7,130),(742,770,2.4,130)]
    def teeth(g,w):
        for x in np.arange(-96,97,24):
            for y0,y1 in((700,742),(746,786)):
                q=box(500+x-10,y0,500+x+10,y1).buffer(-6).buffer(6);g.fill(q.buffer(4),K);g.fill(q)
    def b(g):
        for x,y,a,L in LVS:q=Polygon(tf(leafshape(L,L*.2),x,y,a));outline(g,[q],8)
        outline(g,[JW,CR],14);teeth(g,1)
        for q in(SO,fl(SO),NS):g.fill(q,K)
        for f in FL:anem(g,*f,0)
    step(21,'b',b)
    g=G();ground(g,seed=37);AL=unary_union([CR,JW]);rays(g,500,430,300,620,130,3,avoid=AL.buffer(16))
    for x,y,a,L in LVS:leaf(g,x,y,a,L,L*.2,.14)
    g.fill(AL.buffer(9),K);g.fill(JW);sj=shade(JW,(50,50),.1);g.eng(JW,[np.c_[500+x,y+26*(1-(x/140)**2)] for y in range(720,880,9) for x in[np.linspace(-140,140,40)]],lambda p:np.clip(sj(p)*.8+.35*np.clip((abs(p[:,0]-500)-70)/60,0,1),0,.95),6);g.contour(JW,6)
    g.fill(CR);sc=shade(CR,(90,56),0);sl=shade(CR,(-50,10),0);dS=unary_union([SO,fl(SO),NS])
    ns=lambda p,d:np.clip(1-shapely.distance(shapely.points(p),dS)/d,0,1)
    CL=[np.c_[500+x,y-150*np.sqrt(np.clip(1-(x/330)**2,0,1))+150] for y in range(60,800,9) for x in[np.linspace(-300,300,80)]]
    g.eng(CR,CL,lambda p:np.clip(.95*sc(p)**1.2+.45*sl(p)+.75*ns(p,30)-.05,0,1),7);g.eng(CR,par(.85,11),lambda p:np.clip(sc(p)*1.5-.8+.5*ns(p,18),0,1),5)
    for q in(SO,fl(SO),NS):g.fill(q,K)
    for s in(1,-1):g.ink([(500+s*58,430),(500+s*120,402),(500+s*196,430)],6,ends=(0,0));g.ink([(500+s*226,574),(500+s*180,600),(500+s*140,640)],6,ends=(0,0))
    g.ink([(505,152),(492,200),(512,240),(494,284),(508,330)],5,ends=(1,0));teeth(g,1);g.contour(CR,8)
    for x,y,z in((600,250,24),(560,320,15),(660,320,15),(430,300,18),(620,370,10)):star(g,x,y,z,K)
    for f in FL:anem(g,*f,1)
    sky(g,8,8,unary_union([AL.buffer(30)]+[Point(x,y).buffer(r+30) for x,y,r,_ in FL]+[Point(x+L*.6*np.cos(a),y+L*.6*np.sin(a)).buffer(80) for x,y,a,L in LVS]),nd=8);g.save('21c')
if __name__=='__main__':
    for f in(window,leaf2,crow,forest,candle,foxglove,skull):f()
    render(range(15,22),'r2.png')
