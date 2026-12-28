# Nights 1, 11, 12, 14, 26, 27 and 28 in the meadow style. python3 redraw2.py 1 12 ...
_s=open('redraw.py').read();exec(_s[:_s.index("if __name__==")])
mir=lambda p:A([(1000-x,y) for x,y in p]);sn=lambda n,w:np.sin(np.linspace(.12,3.02,n))**.8*w
def star(P,x,y,r,n=8,c=0):
    P.mark([np.vstack([[x+(r if i%4==0 else r*.55 if i%2==0 else r*.13)*np.sin(i*pi/n),y-(r if i%4==0 else r*.55 if i%2==0 else r*.13)*np.cos(i*pi/n)] for i in range(2*n)])],c)
def daisy(P,x,y,r,n=9,a0=0,gap=3.4):
    F=[];B=[]
    for i in range(n):a=a0+i*2*pi/n;F+=leaf((x+np.cos(a)*r*.2,y+np.sin(a)*r*.2),a,r*.82,r*.17,0,0,False)[0];B.append(rib(np.linspace(A([x,y])+U(a)*r*.38,A([x,y])+U(a)*r*.7,4),A([2,2.4,1.6,.6])*r/40))
    P.put(F,B,gap=gap);P.put([ell(x,y,r*.25)],[ell(x+r*.08*np.cos(q),y+r*.08*np.sin(q),r*.03+.8) for q in(0,2.1,4.2)],gap=2.6)
def oakleaf(b,a,L,bend=.2):
    n=60;t=np.linspace(0,1,n);p=A(b)+np.cumsum(A([U(a+bend*u) for u in t])*L/n,0);h=L*.27*np.sin(pi*t**.72)**.7*(.66+.34*np.cos(t*2*pi*4.1+2.6))*np.minimum(1,t*3);nn=nrm(p);v=[rib(p[2:-6],np.linspace(3.4,1.2,n-8))]
    for k in(.3,.48,.66,.82):
        i=int(k*n)
        for s in(1,-1):v.append(rib(np.linspace(p[i-4],p[i]+nn[i]*s*h[i]*.62+U(a+bend*k)*L*.04,5),np.linspace(2.6,.9,5)))
    return [np.vstack([p+nn*h[:,None],(p-nn*h[:,None])[::-1]]),rib(A([A(b)-U(a)*L*.1,p[3]]),5)],v
def n1():
    P=Print(11);bl=blob(65,55,935,880,P,.045);sm=P.mask(bl);P.mass(bl);c=A([500,405]);R=315;ro=-.34
    disc=ell(*c,R);rings(P,*c,R+30,900,17,sm&(1-P.mask(ell(*c,R+22))),w=5.4,br=.18)
    f=lambda x,y:c+A([x*np.cos(ro)-y*np.sin(ro),x*np.sin(ro)+y*np.cos(ro)]);e=.50;t=np.linspace(-pi/2,pi/2,60)
    cres=np.vstack([A([f(-R*np.cos(u),R*np.sin(u)) for u in t]),A([f(-R*e*np.cos(u),R*np.sin(u)) for u in t[::-1]])]);P.mass(cres,0);cm=P.mask(cres)
    P.guide([A([f(R*np.cos(u),R*np.sin(u)) for u in np.linspace(-pi/2,pi/2,60)])[[*range(60),*range(58,0,-1)]]],5)
    # a vine that fills the crescent, leaves as long as the moon is wide there
    k=(1+e)/2;mid=lambda u:f(-R*k*np.cos(u),R*np.sin(u));W=lambda u:R*(1-e)*np.cos(u);us=np.linspace(1.32,-1.36,90);v=A([mid(u)+U(ro+pi*0)*0+(f(1,0)-c)*W(u)*.10*np.sin(u*7) for u in us]);P.put([rib(v,np.linspace(10,2.4,90))],gap=3)
    for i,u in enumerate(np.linspace(1.16,-1.2,17)):
        j=np.argmin(abs(us-u));a=np.arctan2(*(v[min(89,j+2)]-v[max(0,j-2)])[::-1]);s=1 if i%2 else -1;l=W(u)*.66
        if i in(4,9,13):
            q=v[j]+U(a+s*1.35)*l*.52;P.put([rib(A([v[j],(v[j]+q)/2+U(a)*6,q]),4)],gap=2.4);daisy(P,*q,l*.42,9,u)
        else:g,b=leaf(v[j],a+s*.95,l*.98,l*.22,-s*.35,5 if l>50 else 3);P.put(g,b,gap=3.4)
        if l>40:
            j2=min(89,j+3);z=v[j2]+U(a-s*1.25)*l*.62;P.put([rib(cr([v[j2],(v[j2]+z)/2+U(a)*8,z],5),2.6),ell(*z,l*.075+1.5)],gap=2.4);z=v[j2]+U(a-s*.8)*l*.5;P.put([rib(A([v[j2],z]),2.4),ell(*z,l*.06+1.3)],gap=2.2)
    for x,y,r in((590,330,36),(700,470,17),(500,440,14),(650,205,13),(560,560,19),(745,345,10),(690,590,9),(450,280,10)):star(P,x,y,r)
    P.mark([ell(x,y,3) for x,y in((520,370),(640,420),(675,300),(625,500),(540,240),(760,440),(470,520),(650,650),(430,360))],0)
    ground(P,[(60,820),(220,785),(400,815),(600,790),(790,810),(945,780)],950)
    umbel(P,[(210,900),(190,760),(225,640)],70,11);umbel(P,[(140,900),(120,800),(140,730)],46,9);foxglove(P,[(810,900),(830,740),(800,600),(740,480)],8,58,0,(9,3));frond(P,[(690,900),(680,800),(720,700),(790,640)],70,12,(8,2.4));fiddle(P,(890,900),200,10,38,side=-1,w=(20,7));sprig(P,[(300,890),(310,800),(280,725)],42,15,.28,6);daisy(P,430,742,40,10,.2);P.put([rib(cr([(440,900),(425,840),(430,778)],8),6)],gap=3);daisy(P,360,800,30,9,.5);P.put([rib(cr([(372,900),(366,860),(361,828)],8),5)],gap=3)
    shroom(P,560,890,72,40);shroom(P,610,896,46,26);grass(P,75,930,886,84,(36,96),yf=lambda x:886);leafs(P,[(480,912,-2.7),(505,912,-.45)],80,20);moth(P,820,190,1.35,.25);P.save('1')
    L=lambda x0,y0,x1,y1:A([f(x0,y0),f(x1,y1)]);shapes('1',[(ring(*c,R),9),(L(0,-R-40,0,R+40),4),(A([f(-R*e*np.cos(u),R*np.sin(u)) for u in t]),9),(cr([(60,820),(220,785),(400,815),(600,790),(945,785)],12),6)])
def n11():
    P=Print(12);bl=blob(60,60,940,900,P,.05);sm=P.mask(bl);P.mass(bl);r=P.r
    # wind
    o=[]
    for y in np.arange(-300,1300,17):
        x=40
        while x<960:
            l=r.uniform(50,200);t=np.linspace(x,x+l,12);o.append(rib(np.c_[t,y+.35*t+40*np.sin(t*.008+y*.004)],sn(12,5)*r.uniform(.6,1.1)));x+=l+r.uniform(14,40)
    P.mark(o,0,sm)
    sp=cr([(-40,930),(200,770),(330,640),(480,560),(600,440),(720,330),(830,170),(880,60)],18);k=np.linspace(0,1,len(sp));w=np.interp(k,[0,.2,.33,.42,.55,.68,.85,1],[190,176,196,140,150,96,56,10])
    tw=[([(300,680),(290,520),(210,410),(230,280),(170,170)],[70,44,34,22,5]),([(214,372),(290,280),(330,170)],[26,15,4]),([(570,480),(520,350),(560,240),(520,120)],[62,38,24,5]),([(548,270),(630,190),(650,110)],[22,12,4]),([(660,390),(790,420),(850,500),(930,520)],[56,34,22,5]),([(830,470),(850,570),(820,650)],[20,12,4]),([(420,600),(560,680),(610,790),(700,830)],[60,36,22,5])]
    ribs=[]
    for p,q in tw:c=cr(p,14);ribs.append((c,np.interp(np.linspace(0,1,len(c)),np.linspace(0,1,len(q)),q)))
    al=[rib(c,q) for c,q in ribs]+[rib(sp,w+7*np.sin(k*46))];P.mass(al,0,0);full=P.mask(al);P.mass(al,0,0);d=cv2.dilate(full,np.ones((15,15),np.uint8));P.I[(d==1)&(full==0)]=1
    kn=[(285,690,58,40,-.65),(505,535,44,30,-.75),(690,352,27,19,-.85)]
    def near(x,y):
        i=np.argmin((sp[:,0]-x)**2+(sp[:,1]-y)**2);return i
    # bark: long lines that open around each knot, heavier on the shaded side
    n=nrm(sp);B=[]
    for u in np.linspace(-.46,.46,17):
        j=0;L=len(sp)
        while j<L-10:
            e=min(L-1,j+int(r.uniform(22,60)));q=sp[j:e]+n[j:e]*(u*w[j:e])[:,None]
            for a,b,A1,B1,ro in kn:
                dx=q-A([a,b]);R=np.hypot(*dx.T);R0=A1*1.12;f=np.exp(-(R/(R0*1.5))**2);q=q+dx/(R[:,None]+1e-6)*(f*R0*.95)[:,None]
            sh=.45+.85*(u+.5) ;B.append(rib(q,sn(len(q),max(1.6,7.5*sh*np.mean(w[j:e])/150*(.6 if j<70 else 1)))));j=e+int(r.uniform(2,6))
    m0=P.mask(rib(sp,w+7*np.sin(k*46)));BB=B
    for c,q in ribs:
        nn=nrm(c);P.mark([rib(c[a:a+22]+nn[a:a+22]*(u*q[a:a+22])[:,None],sn(len(c[a:a+22]),max(1.5,np.mean(q[a:a+22])*.10*(.5+u+.5)))) for u in(-.25,.02,.24,.4) for a in range(3,len(c)-12,24)],1,P.mask(rib(c,q)))
    P.mark([rib(sp,w+7*np.sin(k*46))],0);P.mark(BB,1,m0);X=(sm==0);P.I[X]=0;P.L[X]=0;P.V[X]=0
    for a,b,A1,B1,ro in kn:
        P.mark([ell(a,b,A1,B1,ro)],1,m0);P.mark([ell(a,b,A1*.84,B1*.80,ro)],0);P.mark([ell(a,b,A1*.62,B1*.58,ro)],1);P.mark([ell(a,b,A1*.46,B1*.40,ro)],0);P.mark([ell(a+2,b,A1*.24,B1*.22,ro)],1);P.guide([ell(a,b,A1,B1,ro),ell(a,b,A1*.62,B1*.58,ro),ell(a,b,A1*.28,B1*.24,ro)])
    for (x,y),a,l in(((172,172),-2.2,120),((176,190),-3.0,110),((180,176),-1.2,110),((330,172),-1.5,115),((332,184),-.6,105),((522,122),-2.3,110),((524,124),-1.2,112),((650,112),-1.0,115),((648,130),-.1,105),((928,520),.5,100),((915,518),-.8,96),((822,648),2.0,112),((824,640),1.0,110),((698,830),.3,115),((690,826),1.5,108),((205,402),-2.9,96),((604,776),2.4,110)):g,b=oakleaf((x,y),a,l,.25 if np.cos(a)>0 else -.25);P.put(g,b,gap=4.5)
    # what lives on it
    frond(P,[(150,820),(120,700),(60,600),(90,480)],70,12,(8,2.4));fiddle(P,(395,610),130,-14,28,side=-1,w=(15,5));shroom(P,182,792,70,40,lean=-10);shroom(P,236,752,52,29,lean=-8)
    for x,y,s in((610,452,34),(640,424,26)):P.mass(np.vstack([ell(x+20,y+44,s,s*.42,-.5,40)]),1,3.4);P.mark([rib(np.c_[x+20+s*q*np.cos(np.linspace(.2,2.6,14)),y+44+s*q*.42*np.sin(np.linspace(.2,2.6,14))-2],sn(14,3)) for q in(.5,.75)],0)
    moth(P,420,190,1.35,-.25);P.save('11')
    shapes('11',[(sp,12),(sp+n*(w/2)[:,None],5),(sp-n*(w/2)[:,None],5)]+[(c,8) for c,_ in ribs]+[(ring(a,b,A1,B1,ro),6) for a,b,A1,B1,ro in kn])
def snakepath():
    a=np.linspace(pi*1.02,2.5*pi,130);b=np.linspace(-pi/2,-1.94*pi,130);p=np.vstack([np.c_[500+200*np.cos(a)*.93,270+200*np.sin(a)*.93+7],np.c_[500+200*np.cos(b)*.93,670+200*np.sin(b)*.93-7]]);t=np.linspace(0,1,320);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];d/=d[-1]
    p=np.c_[np.interp(t,d,p[:,0]),np.interp(t,d,p[:,1])];return np.c_[cv2.GaussianBlur(p[:,:1].astype(np.float32),(1,41),0),cv2.GaussianBlur(p[:,1:].astype(np.float32),(1,41),0)].astype(float)
def n12():
    P=Print(13);P.mass(cr([(110,880),(70,640),(120,420),(90,220),(240,90),(480,60),(720,80),(900,200),(880,420),(935,640),(895,880)],12,True));ground(P,[(55,880),(230,860),(430,880),(640,862),(820,876),(945,855)],968)
    frond(P,[(150,880),(80,640),(130,380),(260,170)],120,20,(11,2.6));frond(P,[(870,880),(935,640),(880,400),(730,170)],120,20,(11,2.6));frond(P,[(500,880),(470,760),(500,640),(560,560)],80,12,(8,2.4));umbel(P,[(330,880),(330,640),(385,440)],62,11);sprig(P,[(760,890),(740,700),(700,560),(720,420)],58,18,.28,9,veins=3);sprig(P,[(450,470),(430,380),(480,300)],38,14,.3,5)
    p=snakepath();k=np.linspace(0,1,320);w=np.interp(k,[0,.05,.12,.45,.7,.9,1],[52,46,62,104,86,40,3]);n=nrm(p);b=rib(p,w);P.mass(b,0,5);bm=P.mask(b);P.mass(b,0);P.mark([rib(p+n*(s*w/2)[:,None],4) for s in(1,-1)],1)
    # scales: rows of small arcs, then the zigzag of an adder
    S_=[];L=0;d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    for r_i,q in enumerate(np.arange(14,d[-1]-30,11.5)):
        i=min(318,np.searchsorted(d,q));ww=w[i];m=max(2,int(ww/13));T=p[i+1]-p[i];T/=np.hypot(*T)
        for j in range(m+1):
            u=(j+(.5 if r_i%2 else 0))/m-.5
            if abs(u)>.47:continue
            c=p[i]+n[i]*u*ww;h=ww/m*.52;S_.append(rib(A([c+n[i]*h*np.sin(z)-T*0+T*h*.95*np.cos(z) for z in np.linspace(-1.35,1.35,7)]),sn(7,2.9)))
    P.mark(S_,1,bm)
    zz=[];per=46;f=d/per;tri=2*np.abs(2*(f-np.floor(f+.5)))-1;c=p+n*(tri*w*.17)[:,None];z=rib(c[14:-16],(w*.24)[14:-16]);P.mark([rib(c[14:-16],(w*.24+7)[14:-16])],0,bm);P.mark([z],1,bm);P.guide([rib(c[14:-16],(w*.24)[14:-16])],7)
    P.mark([ell(*(p[i]+n[i]*s*w[i]*.37),w[i]*.055) for i in range(24,290,11) for s in(1,-1)],1,bm)
    # head
    hx,hy=p[0];a=np.arctan2(*(p[0]-p[7])[::-1])*.6+pi*.36;q=lambda l,m:A([hx,hy])+U(a)*l+A([-np.sin(a),np.cos(a)])*m
    hd=cr([q(-26,-24),q(10,-40),q(52,-33),q(92,-15),q(100,0),q(92,15),q(52,33),q(10,40),q(-26,24)],7,True);tg=[rib(cr([q(96,0),q(126,2),q(142,-1)],6),5),rib(cr([q(140,-1),q(158,-9),q(172,-24)],6),np.linspace(4,1.5,13)),rib(cr([q(140,-1),q(160,6),q(178,20)],6),np.linspace(4,1.5,13))];P.put(tg,gap=3);P.mass(hd,0,5);P.mark([rib(np.vstack([hd,hd[:2]]),5)],1);P.mark([ell(*q(50,s*21),8.5) for s in(1,-1)],1);P.mark([ell(*q(53,s*21+1),2.6) for s in(1,-1)],0)
    vv=[rib(cr([q(-14,s*20),q(14,s*8),q(40,s*3)],6),sn(13,7)) for s in(1,-1)]+[rib(A([q(8,s*30),q(36,s*31)]),A([1,4])) for s in(1,-1)]+[ell(*q(88,s*6),2.6) for s in(1,-1)];P.mark(vv,1);P.guide([ell(*q(50,s*21),8.5) for s in(1,-1)]+vv[:2],5)
    # plants in front, black where they cross the snake
    sprig(P,[(215,935),(235,840),(300,760),(300,690)],44,15,.27,7,veins=0);fiddle(P,(800,935),190,-14,36,side=1,w=(19,6));shroom(P,480,926,62,38);shroom(P,530,932,40,24);shroom(P,840,908,92,48,lean=5);foxglove(P,[(140,915),(150,820),(130,720)],4,46)
    grass(P,72,932,930,84,(24,58),yf=lambda x:932);leafs(P,[(340,940,-2.7),(362,940,-.4),(690,940,-2.6),(712,940,-.5)],70,18);moth(P,480,290,1.0,.3);P.save('12')
    shapes('12',[(ring(500,270,200),4),(ring(500,670,200),4),(p,12),(ring(*q(36,0),66,38,a),8)]+[(A([p[i]-n[i]*w[i]/2,p[i]+n[i]*w[i]/2]),5) for i in range(20,310,24)])
def n14():
    P=Print(14);c=500;r=P.r
    # wreath
    cc=A([500,500]);R=408
    for m in(0,1):
        z=-1 if m else 1;tt=np.linspace(pi/2-z*.05,pi/2-z*2.72,90);st=np.c_[cc[0]+R*np.cos(tt),cc[1]+R*np.sin(tt)];P.put([rib(st,np.linspace(10,5,90))],gap=3)
        for i,k in enumerate(np.linspace(.03,.99,21)):
            j=int(k*89);a=tt[j]-z*pi/2;o=1 if i%2 else -1;b=st[j]
            if i%4==1 or i==20:g,v=oakleaf(b,a-z*o*(.62 if i<20 else 0),124,.25*z*o);P.put(g,v,gap=4)
            elif i%4==3:
                e=b+U(tt[j])*(30 if o>0 else -30);P.put([rib(A([b,e]),4)],gap=2.4);u=a;P.mass(ell(*(e+U(u)*9),19,14,u),1,3.6);P.mark([rib(A([e+U(u)*8+U(u+pi/2)*-5,e+U(u)*20+U(u+pi/2)*-4]),A([4,1]))],0);cp=np.vstack([e+U(u)*2+U(u+pi/2)*17,*[e+U(u)*2-U(u)*14*np.sin(q)+U(u+pi/2)*17*np.cos(q) for q in np.linspace(0,pi,14)]]);P.mass(cp,1,3);P.mark([ell(*(e-U(u)*x+U(u+pi/2)*y),1.9) for x,y in((2,-9),(2,0),(2,9),(7,-4),(7,5))],0)
            else:g,v=leaf(b,a-z*o*.75,90,22,.3*z*o,4);P.put(g,v,gap=4)
            if i%4==2:
                for q in(-.5,.5):e=b+U(a+z*o*(1.2+q))*34;P.put([rib(A([b,e]),2.6)],gap=2);P.put([ell(*e,8.5)],[ell(e[0]-2.5,e[1]-3,2.4)],gap=2.6)
    # legs, then body
    leg=[([(610,410),(700,360),(722,280),(760,238)],[24,20,13,6]),([(630,540),(735,520),(790,570),(812,640)],[26,21,13,6]),([(610,650),(700,690),(716,790),(752,846)],[26,21,13,6])]
    jaw=[(545,228),(610,190),(632,120),(590,62),(560,50),(588,100),(578,124),(552,118),(574,150),(556,186),(522,206)]
    for p,w in leg:
        for m in(0,1):
            q=cr(mir(p) if m else p,10);ww=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,4),w);nn=nrm(q);sp=[rib(A([q[i],q[i]+nn[i]*z*ww[i]*1.1]),A([5,.8])) for i in range(14,29,4) for z in(1,-1)];e=q[-1];d=np.arctan2(*(q[-1]-q[-4])[::-1]);P.mass([rib(q,ww)]+sp+[rib(cr([e,e+U(d+z)*12,e+U(d+z*.4)*24],5),np.linspace(5,1.5,11)) for z in(.8,-.8)],1,6);P.mark([rib(q[3:12],sn(9,3.4)),rib(q[14:26],sn(12,2.6))],0)
    for m in(0,1):
        f=(lambda p:mir(p)) if m else (lambda p:A(p));P.mass([cr(f(jaw),7,True)],1,6);P.mark([rib(cr(f([(548,216),(606,180),(620,126),(596,82)]),8),sn(25,5))],0);an=cr(f([(566,250),(630,232),(660,262)]),8);P.mass([rib(an,6)]+[ell(*(an[-1]+A([z*(-1 if m else 1)*6,z*7])),8,5,.6) for z in(0,1,2)],1,4)
    hd=cr([(440,232),(470,208),(530,208),(560,232),(566,268),(540,292),(460,292),(434,268)],7,True);P.mass(hd,1,6);P.mark([ell(500+z*48,254,9) for z in(1,-1)],0);P.mark([ell(500+z*49,254,4) for z in(1,-1)],1);P.mark([rib(cr([(474,232),(500,222),(526,232)],8),sn(17,4))]+[rib(A([(500+z*10,240),(500+z*16,276)]),A([4,1])) for z in(1,-1)],0)
    th=cr([(402,318),(420,292),(500,284),(580,292),(598,318),(606,362),(576,388),(500,396),(424,388),(394,362)],7,True);P.mass(th,1,6);tm=P.mask(th)
    P.mark([rib(cr([(500+z*(20+i*22),298+i*2),(500+z*(28+i*23),340),(500+z*(22+i*21),382-i*3)],8),sn(17,5.2)) for i in range(4) for z in(1,-1)],0,tm);star(P,500,340,20)
    wing=[(504,404),(560,400),(606,428),(634,500),(640,600),(616,700),(566,780),(506,828)];W=cr(wing,12);Wr=np.vstack([W,[(504,828)]]);Wl=mir(Wr);P.mass(Wl,1,6);P.mass(Wr,1,6);L_=P.mask(Wl);R_m=P.mask(Wr);er=lambda m,k:cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    for m in(L_,R_m):b=er(m,19)&(1-er(m,31));P.I[b==1]=0
    # left: honeycomb. right: one sprig
    li=er(L_,49);H=[]
    for j in range(-1,22):
        for i in range(-1,9):
            x=360+i*31+(j%2)*15.5;y=400+j*26.8;H.append(cr(ell(x,y,12.6,12.6,pi/6,6)+r.normal(0,.5,(6,2)),2,True))
    P.mark(H,0,li);P.guide(H[::1],4) if 0 else None
    ri=er(R_m,45);sp=cr([(530,790),(552,680),(566,560),(556,450)],14);P.mark([rib(sp,np.linspace(6,2,len(sp)))],0,ri);F=[];V=[]
    for i,kk in enumerate(np.linspace(.1,.93,9)):
        j=int(kk*(len(sp)-1));l=66*np.sin(pi*(.22+.68*kk))
        for s in(1,-1):g,b=leaf(sp[j],-pi/2+s*.78,l*(1 if s>0 else .74),l*.2,-s*.3,3);F+=g;V+=b
    P.mark(F,0,ri);P.mark(V,1,ri);P.guide([F_ for F_ in F],4);P.save('14')
    shapes('14',[(A([(500,40),(500,850)]),4),(ring(500,250,66,46),8),(ring(500,340,106,56),8),(ring(500,610,142,216),9)]+[(cr(mir(p) if m else p,8),7) for p,_ in leg for m in(0,1)]+[(cr(mir(jaw[:5]) if m else jaw[:5],8),7) for m in(0,1)]+[(ring(500,500,408),4)])
def n26():
    P=Print(15);bl=blob(60,45,940,730,P,.045);sm=P.mask(bl);P.mass(bl);P.mass(ell(500,335,255),0);rings(P,500,335,282,900,17,sm&(1-P.mask(ell(500,335,274))),w=5.4,br=.18)
    P.mass(cr([(60,720),(200,690),(330,650),(500,640),(670,650),(800,690),(940,720),(930,930),(700,955),(500,950),(300,955),(70,930)],10,True))
    br=cr([(45,600),(200,622),(350,600),(500,622),(650,600),(800,622),(955,600)],14);k=np.linspace(0,1,len(br))
    frond(P,[(130,900),(70,740),(100,560),(190,430)],84,14,(9,2.5));frond(P,[(870,900),(930,740),(900,560),(810,430)],84,14,(9,2.5))
    bb=rib(br,34+7*np.sin(k*38));P.mass(bb,0,0);P.mark([rib(np.vstack([bb,bb[:2]]),5)],1);bm=P.mask(bb);P.ticks(bm,lambda x,y:.03,lambda x,y:.75,54,4,12,c=1)
    for m in(0,1):
        f=(lambda p:mir(p)) if m else (lambda p:A(p));T=lambda p:f(A(p)*A([.60,.60])+A([-52,112]))
        sg=-1 if m else 1
        P.mass([rib(cr(T([(x,560),(x+6,690),(x-4,790)]),8),np.interp(np.linspace(0,1,17),[0,.35,1],[22,8,7])) for x in(500,572)]+[rib(cr(T([(x-6,790),(x+dx*.6,786),(x+dx,812)]),6),np.linspace(7,2.5,13)) for x in(500,572) for dx in(-46,20,54)],1,4)
        c=cr(T(CROW),9,True);P.mass(c,1,6);cm=P.mask(c);P.mark([ell(*T([(708,240)])[0],6.4)],0);P.mark([ell(*T([(710,240)])[0],3.3)],1);P.mark([rib(cr(T([(760,254),(800,256),(842,262)]),7),np.linspace(1,2.6,15))],0);P.guide([ell(*T([(708,240)])[0],6.4)],7)
        if not m:
            o=[]
            for i in range(17):
                for j in range(-5,6):
                    q=A([645,365])+A([-.62,.78])*i*27+A([.78,.62])*(j+.5*(i%2))*31
                    o.append(rib(T([q+A([-.62,.78])*15*np.cos(z)+A([.78,.62])*15*np.sin(z) for z in np.linspace(-1.5,1.5,9)]),sn(9,4.4)))
            bo=P.mask(cr(T([(600,300),(690,320),(712,400),(640,540),(520,620),(380,700),(262,800),(320,680),(430,480)]),9,True));P.mark(o,0,cm&bo);P.guide(o[::3],3) if 0 else None
        else:
            W=[[(560,372),(500,470),(410,600),(318,722)],[(596,392),(545,495),(450,618),(348,722)],[(628,420),(580,515),(490,622),(390,700)],[(652,456),(608,540),(530,618),(440,668)],[(500,420),(440,530),(370,640),(296,744)],[(664,500),(626,560),(566,606),(500,636)]];P.mark([rib(cr(T(w),12),sn(37,6)) for w in W],0,cm);P.guide([rib(cr(T(w),12),1) for w in W],6);P.mark([rib(cr(T(w),12),sn(25,4.4)) for w in([(612,300),(650,330),(700,322)],[(604,340),(648,366),(690,360)],[(640,282),(672,296),(704,290)],[(700,330),(690,390),(660,440)])],0,cm)
    star(P,500,190,34,c=1);star(P,430,150,13,c=1);star(P,575,142,11,c=1)
    for x,y,a in((90,610,1.3),(130,618,.4),(300,612,1.9),(350,606,1.1),(650,606,2.0),(700,612,1.2),(870,618,2.7),(912,610,1.8),(180,604,-.9),(820,604,-2.2)):g,b=leaf((x,y),a,70,18,.25,4);P.put(g,b,gap=4)
    # three rings, none linked, all held
    C=A([502,810]);cs=[C+U(-pi/2+i*2*pi/3)*170*.46 for i in range(3)];R=170*.54
    def arc(i,a0,a1):
        t=np.linspace(a0,a1,60);p=np.c_[cs[i][0]+R*np.cos(t),cs[i][1]+R*np.sin(t)];rr=rib(p,20);P.mark([rib(p,31)],1);P.mark([rr],0);P.mark([rib(p,4.4)],1)
    def cross(i,j):
        d=cs[j]-cs[i];D=np.hypot(*d);b=np.arctan2(d[1],d[0]);h=np.arccos(D/2/R);return b+h,b-h
    for i in range(3):arc(i,0,2*pi)
    # ring i goes over ring i+1 at both of their crossings
    for i in range(3):
        for a in cross(i,(i+1)%3):arc(i,a-.30,a+.30)
    P.guide([ell(*c,R+10,None,0,80) for c in cs]+[ell(*c,R-10,None,0,80) for c in cs],6)
    shroom(P,250,905,92,50,lean=-4);shroom(P,310,912,54,31);shroom(P,745,905,82,45);sprig(P,[(180,915),(170,830),(205,770)],38,14,.3,5);sprig(P,[(820,915),(835,830),(800,770)],38,14,.3,5);fiddle(P,(690,912),130,-10,28,side=1,w=(15,5));umbel(P,[(365,912),(372,850),(350,790)],36,8)
    grass(P,75,350,912,28,(30,74),yf=lambda x:914);grass(P,650,930,912,28,(30,74),yf=lambda x:914);P.save('26')
    e=lambda x,y,a,b,r:(ring(*(A([x,y])*.6+A([-52,112])),a*.6,b*.6,r));E=[(e(545,480,235,120,-.98),8),(e(706,250,54,54,0),7),(A([(752,226),(848,262),(758,286)])*.6+A([-52,112]),7),(A([(330,640),(232,815),(420,690)])*.6+A([-52,112]),7)];shapes('26',[(ring(500,335,255),5),(br,8)]+E+[(mir(p),w) for p,w in E]+[(ring(*c,R),6) for c in cs])
def n27():
    P=Print(16);c=(500,508);R=432;t=np.linspace(0,2*pi,140);d=np.c_[c[0]+R*np.cos(t)*(1+.008*np.sin(t*7)),c[1]+R*np.sin(t)*(1+.008*np.sin(t*5))];P.mass(d);dm=P.mask(d);G=640
    soil=cr([(0,655),(180,640),(330,632),(500,622),(670,632),(820,640),(1000,655)],12);sm=P.mask(np.vstack([soil,[(1000,1000),(0,1000)]]))&dm;inn=P.mask(ell(*c,R-16));sm&=inn;P.M[sm==1]=0;P.I[sm==1]=0;P.L[sm==1]=9999
    r=P.r;rings(P,500,620,250,900,19,dm&(1-sm)&P.mask(ell(*c,R-10)),w=4.6,br=.4)
    T=[([(486,660),(478,520),(470,430),(400,330),(300,290),(210,330),(190,420),(240,480),(310,470)],[84,62,54,40,32,26,20,15,5]),([(500,660),(496,500),(480,360),(440,230),(350,160),(250,180),(220,260),(280,320),(350,300)],[80,58,46,34,26,21,17,13,5]),([(478,600),(440,500),(340,450),(230,480),(130,560),(110,470),(140,370)],[60,46,38,30,22,16,5]),([(500,560),(500,400),(500,250),(470,150),(500,95)],[60,44,30,18,5])]
    Q=[([(478,620),(440,700),(340,740),(220,720),(170,780),(240,840),(330,820)],[70,54,40,30,22,15,5]),([(490,620),(476,740),(400,830),(300,870),(290,800),(370,760),(430,800)],[66,48,36,27,20,14,5]),([(470,620),(390,660),(260,660),(130,690),(110,620)],[50,40,30,20,5]),([(500,620),(500,760),(470,850),(500,905)],[60,40,24,5])]
    trunk=np.vstack([cr([(452,650),(462,590),(462,500),(456,420)],10),cr([(544,420),(538,500),(538,590),(548,650)],10)])
    def limb(p,w,flip,g=5.5):
        q=cr(mir(p) if flip else p,14);ww=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(w)),w);P.put([rib(q,ww),ell(*q[-1],3)],gap=g);n=nrm(q);o=[]
        for u in(-.26,.03,.27):
            j=2
            while j<len(q)-14:
                e=j+int(r.uniform(12,26));e=min(e,len(q)-6);o.append(rib(q[j:e]+n[j:e]*(u*ww[j:e])[:,None],sn(e-j,max(1.4,np.mean(ww[j:e])*.105))));j=e+2
        for h in o:
            x,y=h.mean(0);X,Y=(int(np.clip(x*Z,0,N-1)),int(np.clip(y*Z,0,N-1)));P.mark([h],int(P.M[Y,X]))
        return q
    tips=[]
    for i,(p,w) in enumerate(T[:3]):
        for f in((0,1) if i%2 else (1,0)):tips.append(limb(p,w,f))
    tips.append(limb(*T[3],0));rt=[]
    for i,(p,w) in enumerate(Q[:3]):
        for f in((0,1) if i%2 else (1,0)):rt.append(limb(p,w,f))
    limb(*Q[3],0)
    P.put([trunk],gap=0)
    for x in np.linspace(462,538,9):
        y=430
        while y<640:
            l=r.uniform(40,110);yy=np.linspace(y,min(646,y+l),12);h=rib(np.c_[x+(x-500)*.0+4*np.sin(yy*.03+x)+(x-500)*np.clip((yy-600)/300,0,.3),yy],sn(12,5));s=yy.mean()>628;P.mark([h],0 if s else 1);y+=l+8
    P.mark([ell(502,520,11,19,.1)],1);P.mark([ell(502,520,6,12,.1)],0);P.guide([ell(502,520,11,19,.1)],7)
    # leaves along every branch
    for q in tips:
        for i in range(26,len(q)-2,9):
            s=1 if (i//9)%2 else -1;a=np.arctan2(*(q[min(i+2,len(q)-1)]-q[i-2])[::-1])
            if np.hypot(*(q[i]-A(c)))<R-50:g,b=leaf(q[i]+U(a+s*1.4)*8,a+s*.95,r.uniform(34,48),10.5,-s*.3,3,True);P.put(g,b,gap=2.8)
    star(P,360,240,15);star(P,640,240,15);star(P,500,330,12) if 0 else None;P.mark([ell(x,y,3) for x,y in((410,150),(590,150),(160,300),(840,300),(330,390),(670,390),(420,400),(580,400))],0)
    for _ in range(170):
        x,y=r.uniform(90,910),r.uniform(660,925);X,Y=int(x*Z),int(y*Z)
        if sm[Y,X] and not P.I[max(0,Y-22):Y+22,max(0,X-22):X+22].any():P.mark([ell(x,y,r.uniform(1.8,5),r.uniform(1.8,4),r.uniform(0,3),9)],1)
    for x,h,w in((215,62,34),(262,40,23),(790,58,32),(742,38,22)):shroom(P,x,648,h,w)
    grass(P,120,430,650,30,(20,52),5,yf=lambda x:652-14*(x-120)/310);grass(P,570,880,650,30,(20,52),5,yf=lambda x:638+14*(x-570)/310)
    for a in np.linspace(0,2*pi,30,endpoint=False):
        q=A(c)+U(a)*(R+4);g,b=leaf(q,a+1.0,64,15,.3,4);P.put(g,b,gap=4)
    P.save('27')
    shapes('27',[(ring(*c,R),8),(cr([(80,655),(330,632),(500,622),(670,632),(920,655)],10),5)]+[(cr(mir(p) if f else p,10),6) for p,_ in T[:3]+Q[:3] for f in(0,1)]+[(A([(456,420),(462,600),(446,690)]),9),(A([(544,420),(538,600),(554,690)]),9)])
def n28():
    P=Print(17);r=P.r;bl=blob(60,80,940,920,P,.03);P.mass(bl)
    # border of two twisted strands
    pr=np.vstack([cr([(120,900),(112,700),(118,480),(112,260),(140,150)],16),cr([(150,140),(330,130),(500,136),(670,130),(850,140)],16),cr([(860,150),(888,260),(882,480),(888,700),(880,900)],16)]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];q=np.linspace(0,d[-1],1400);pr=np.c_[np.interp(q,d,pr[:,0]),np.interp(q,d,pr[:,1])];pr=np.c_[cv2.GaussianBlur(pr[:,:1].astype(np.float32),(1,61),0),cv2.GaussianBlur(pr[:,1:].astype(np.float32),(1,61),0)].astype(float);n=nrm(pr);ph=q/96*2*pi;A_=pr+n*(17*np.sin(ph))[:,None];B_=pr-n*(17*np.sin(ph))[:,None]
    def seg(p,a,b):P.mark([rib(p[a:b],21)],1);P.mark([rib(p[a:b],12.5)],0)
    seg(A_,0,1400);seg(B_,0,1400);cx=np.where(np.diff(np.sign(np.sin(ph))))[0]
    for i,z in enumerate(cx):seg(A_ if i%2 else B_,max(0,z-9),z+10)
    P.guide([rib(A_[::4],1)],4);P.guide([rib(B_[::4],1)],4)
    # head
    H=[(500,322),(540,312),(566,280),(604,190),(652,78),(690,160),(718,268),(722,350),(762,412),(742,418),(790,500),(752,500),(786,584),(744,576),(762,652),(712,634),(716,704),(662,676),(646,740),(612,722),(588,790),(554,832),(500,844)]
    hd=np.vstack([cr(H,5),cr(mir(H)[::-1],5)]);hp=np.vstack([A(H),mir(H)[::-1]]);P.mass(cr(H[:9],8).tolist() and hp,1,8);hm=P.mask(hp)
    fl=lambda x,y:np.arctan2((y-470)*.9+40,(x-500)*1.0+1e-6) if y>330 else -pi/2+(.18 if x>500 else -.18)
    pale=[(536,546),(560,528),(600,520),(650,484),(700,440),(730,480),(742,540),(734,600),(706,640),(664,662),(630,700),(598,750),(576,792),(546,806),(520,800),(542,776),(568,746),(566,712),(540,690),(532,620)]
    def jag(p,amp=20,seed=0):
        c=cr(p,6,True);nn=nrm(np.vstack([c,c[:1]]))[:-1];z=np.where(np.arange(len(c))%3==0,1,-.35)*amp*r.uniform(.6,1.2,len(c));return c+nn*z[:,None]
    for m in(0,1):
        f=(lambda p:mir(p)) if m else (lambda p:A(p))
        P.mark([jag(f(pale),11)],0,hm);P.guide([cr(f(pale),6,True)],6)
        ear=cr(f([(592,290),(616,216),(650,124),(680,196),(696,272),(690,334),(640,330)]),6,True);P.mark([ear],0,hm);em=P.mask(ear);P.guide([ear],6)
        s=-1 if m else 1;P.mark([rib(cr(f([(606+i*14,342),(622+i*11,280-i*2),(645+i*4,218+i*9)]),7),np.linspace(12,1,15)) for i in range(6)],1,em)
    P.ticks(hm,fl,lambda x,y:0 if abs(x-500)<74 else .34 if 300<y<500 and P.I[int(y*Z),int(x*Z)] else (.5 if P.I[int(y*Z),int(x*Z)] and abs(x-500)>150 else (.12 if y>470 and P.I[int(y*Z),int(x*Z)] else 0)),40,5,13)
    pm=(P.I==0).astype(np.uint8)&hm;P.ticks(pm,fl,lambda x,y:(.62 if abs(x-500)>120 else .25) if y>420 else 0,38,4.6,14,c=1)
    # brow spots, eyes, muzzle
    for m in(0,1):
        f=(lambda p:mir(p)) if m else (lambda p:A(p))
        P.mark([cr(f([(552,520),(566,470),(612,418),(676,410),(668,452),(622,496),(574,512)]),7,True)],1,hm);P.mark([cr(f([(562,484),(592,446),(662,428),(642,466),(604,490)]),7,True)],0);P.mark([ell(*f([(610,461)])[0],17)],1);P.mark([ell(*f([(616 if not m else 604,455)])[0],4.6)],0);P.guide([cr(f([(562,484),(592,446),(662,428),(642,466),(604,490)]),7,True),ell(*f([(610,461)])[0],15)],7)
        P.mark([rib(cr(f([(560,404),(600,376),(650,378)]),8),sn(17,13))],0,hm);P.mark([rib(cr(f([(500,806),(530,818),(566,800),(590,764)]),8),sn(25,8))],1);P.mark([ell(*f([z])[0],3.4) for z in((548,752),(562,736),(570,760),(540,772))],1)
    br=[(500,540),(530,552),(526,620),(532,690),(530,700),(500,700)];P.mark([np.vstack([cr(br,6),cr(mir(br)[::-1],6)])],1);P.mark([ell(500,742,72,50)],0,hm);ns=cr([(500,704),(540,706),(560,726),(544,756),(516,776),(500,780),(484,776),(456,756),(440,726),(460,706)],7,True);P.mark([ns],1);P.mark([rib(cr([(462,718),(500,712),(538,718)],8),sn(17,6))],0);P.mark([ell(500+z*24,746,8,5,z*.5) for z in(1,-1)],0);P.guide([ns,ell(524,746,8,5,.5),ell(476,746,8,5,-.5),rib(cr([(410,764),(434,800),(470,818),(500,806),(530,818),(566,800),(590,764)],6),1)],7)
    P.mark([rib(A([(500,780),(500,808)]),A([6,7]))],1);P.mark([rib(cr([(500+z*d,346),(500+z*d*.75,440),(500+z*(d*.4+3),540+(44-d)*2)],8),sn(17,5)) for z in(1,-1) for d in(12,34,58)],0,hm);P.mark([cr([(470,818),(500,822),(530,818),(520,836),(500,840),(480,836)],6,True)],0,hm);P.mark([rib(A([(500+z,822),(500+z*1.2,836)]),A([3,1])) for z in(-12,0,12)],1)
    ground(P,[(55,850),(230,835),(430,866),(570,866),(770,835),(945,850)],965)
    frond(P,[(230,930),(180,800),(220,680),(310,620)],84,14,(9,2.5));frond(P,[(770,930),(820,800),(780,680),(690,620)],84,14,(9,2.5));foxglove(P,[(110,925),(105,780),(130,640),(180,540)],7,54,0,(8,3));foxglove(P,[(890,925),(895,780),(870,640),(820,540)],7,54,0,(8,3));fiddle(P,(300,934),150,-10,32,side=-1,w=(18,6));fiddle(P,(700,934),150,10,32,side=1,w=(18,6));sprig(P,[(420,930),(410,870),(440,810)],36,14,.3,5) if 0 else None
    shroom(P,400,934,48,30);shroom(P,610,934,52,32);grass(P,72,932,930,90,(26,64),yf=lambda x:932);leafs(P,[(480,938,-2.7),(505,938,-.4)],76,19);P.save('28')
    shapes('28',[(ring(500,520,232,220),8),(A([(440,640),(560,640),(560,830),(440,830),(440,640)]),7),(A([(556,300),(668,46),(724,330)]),8),(A([(444,300),(332,46),(276,330)]),8),(pr[::20],6),(A([(500,300),(500,860)]),4)]+[(ring(500+z*110,461,52,22,-z*.35),6) for z in(1,-1)])
if __name__=='__main__':
    ks=sys.argv[1:] or ['1','11','12','14','26','27','28'];ok=[]
    import traceback
    for k in ks:
        try:globals()['n'+k]();ok.append(k)
        except Exception:traceback.print_exc()
    im=Image.new('RGB',(1500,((len(ok)+1)//2)*750))
    for i,k in enumerate(ok):im.paste(Image.open(f'../art/{k}c.webp').resize((744,744)),(i%2*750,i//2*750))
    im.save('/tmp/re.png')
