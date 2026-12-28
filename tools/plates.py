exec(open('pen.py').read())
def p1():  # the moon after Galileo
    g=G();frame(g,'I','Luna');cx,cy,R=390,430,290;q=C(cx,cy,R);r=R_(3);maria=unary_union([P([(300,260),(400,230),(470,290),(420,370),(330,370),(280,320)]),P([(470,300),(560,320),(580,400),(510,430),(450,380)]),P([(240,400),(330,420),(350,520),(280,560),(210,500)]),P([(420,520),(500,500),(540,560),(470,600)])])
    term=lambda p:1/(1+np.exp(-(p[:,0]-(cx+70-.0011*(p[:,1]-cy)**2))/38))
    cr=[(300,600,34),(420,650,26),(520,250,24),(250,330,18),(350,460,22),(560,480,30),(470,450,16),(390,320,15),(200,430,16),(330,210,17),(610,390,22),(520,610,20),(380,570,18),(270,500,13),(440,220,12),(590,560,18)]
    stip(g,q,lambda p:.05+.95*term(p)*.96+.2*(np.hypot(p[:,0]-cx,p[:,1]-cy)/R)**6,26000,(1.4,4.6),3.6);stip(g,maria.intersection(q),lambda p:np.full(len(p),.5),5000,(1.5,3),5,2)
    for x,y,a in cr:
        e=E_(x,y,a*(1-.25*abs(x-cx)/R),a);dk=term(A([[x,y]]))[0]>.6;g.fill(e,S if not dk else K);stip(g,e,lambda p:np.clip((x+a*.3-p[:,0])/a*.9+.2,0,1) if not dk else np.zeros(len(p)),500,(1.4,3.2),4,int(x));g.contour(e,3.4 if not dk else 2.4,S if dk else K,(-.9,-.1))
    for i in range(46):
        a=r.uniform(-1.3,1.3);b=r.uniform(8,60);x,y=300+0*a,600;t=i/46*2*pi;pens(g,[[(300+40*np.cos(t),600+40*np.sin(t)),(300+(50+b)*np.cos(t),600+(50+b)*np.sin(t))]],1.3)
    g.contour(q,3.6,l=(.7,.4));fig(g,390,770,1)
    for i in range(7):
        x=150+i*117;y=842;k=(i+1)/8;c=C(x,y,34);a=2*pi*k;lx=np.cos(a);t=np.linspace(-pi/2,pi/2,40);s=1 if k<=.5 else -1
        dark=Polygon(np.vstack([np.c_[x-s*34*np.cos(t),y+34*np.sin(t)],np.c_[x+s*34*lx*np.cos(t),y+34*np.sin(t)][::-1]])).buffer(0);g.fill(c)
        if i!=3:g.eng(dark,par(.9,4.2,cx=x,cy=y,R=60),lambda p:np.full(len(p),.9),3)
        g.contour(c,2)
    fig(g,812,570,2);sx,sy=812,360
    for rr in(52,100):pens(g,[np.c_[sx+rr*np.cos(t),sy+rr*np.sin(t)] for t in np.linspace(0,2*pi,49).reshape(-1,1)[:-1:2]+np.linspace(0,.08,5)],1.5,(1,1))
    e=C(sx,sy,24);g.fill(e);stip(g,e,lit(sx,sy,24,.05),300,(1.4,2.6),3.6);g.contour(e,2.4)
    for i in range(8):
        t=i*pi/4;c=C(sx+100*np.cos(t),sy+100*np.sin(t),13);g.fill(c);g.fill(c.intersection(box(0,sy+100*np.sin(t),1000,1000)),K);g.contour(c,1.8);txt(g,sx+124*np.cos(t),sy+124*np.sin(t)+8,'abcdefgh'[i],22)
    for i in range(-3,4):pen(g,[(sx+i*24,176),(sx+i*24,206)],1.6,sm=False)
    g.fill(C(sx,140,18));g.contour(C(sx,140,18),2.4);pens(g,[[(sx+22*np.cos(t),140+22*np.sin(t)),(sx+34*np.cos(t),140+34*np.sin(t))] for t in np.linspace(0,2*pi,17)[:-1]],2)
    g.save('1p')
def pinna(g,x,y,a,L,n,side=1,w=1.7,tone=.5):
    pen(g,tf([(0,0),(L*.5,L*.02),(L,L*.06)],x,y,a),w)
    for i in range(n):
        t=(i+.5)/n;s=L*t;l=L*.088*np.sin(pi*(.12+.86*(1-t)**.8))**.8+3
        for z in(1,-1):
            q=Polygon(tf(np.c_[[0,.2,.7,1,.95,.5,0],[-.33,-.42,-.36,-.05,.24,.38,.33]]*[l,l*.72],*tf([(s,L*.05*t*t)],x,y,a)[0],a+z*1.22)).buffer(0)
            q=Polygon(spl(A(q.exterior.coords)[:-1],True,6)).buffer(0);g.fill(q);g.contour(q,w*.9,l=(.5,.7))
            if l>8:
                b=tf([(s,L*.05*t*t)],x,y,a)[0];pens(g,[tf([(0,0),(l*.85,0)],*b,a+z*1.22)]+[tf([(l*k,0),(l*(k+.16),l*.22*m)],*b,a+z*1.22) for k in(.15,.35,.55) for m in(1,-1)],.9)
                if z>0:stip(g,q,lambda p:np.full(len(p),tone*.5),60,(1,1.9),4,i)
def p2():
    g=G();frame(g,'II','Filix mas');R=res(spl([(330,890),(345,700),(385,480),(450,280),(530,110)]),4);N=len(R);d=np.gradient(R,axis=0)
    for i in range(16):
        k=int(N*(.19+.79*(i/16)**.9));t=i/16;L=225*np.sin(pi*(.2+.78*t)**.8)**1.0*(1-t*.2)+10;a=np.arctan2(d[k,1],d[k,0])
        for z in(1,-1):pinna(g,*R[k],a+z*(1.18-.35*t),L,max(4,int(L/9.5)),z)
    g.ribs([(R,np.linspace(10,2,N))],K);g.ribs([(R[:-8]-A([1,0]),np.linspace(5,.6,N-8))],S)
    r=R_(2);hairs=[(R[k]+A([s*4,0]),R[k]+A([s*r.uniform(8,16),r.uniform(-9,5)])) for k in range(2,int(N*.2)) for s in(1,-1)];pens(g,hairs,1.2)
    fig(g,250,820,1)
    # a leaflet from below, with its spore cases
    q=P([(690,360),(660,270),(680,170),(740,110),(800,150),(840,240),(830,330),(770,372)]);
    for z in(1,-1):pass
    lob=unary_union([E_(752,240,44,132,8)]+[E_(752+s*48,140+i*44+s*6,46,22,s*-24) for i in range(5) for s in(1,-1)]);paper(g,lob,3.4);pen(g,[(745,390),(750,250),(766,112)],3.4)
    for i in range(5):
        for s in(1,-1):
            x,y=752+s*46,144+i*44+s*6;pen(g,[(751,y+18),(x-s*8,y+4),(x+s*34,y-8)],1.7);c=E_(x+s*2,y+1,14,12);g.fill(c);stip(g,c,lit(x,y,14,.25),200,(1.6,3),3.4,i);g.contour(c,2.2);stip(g,E_(x,y+13,40,9),lambda p:np.full(len(p),.3),60,(1.2,2),5,i)
    fig(g,752,430,2)
    t=np.linspace(0,4.6*pi,260);rr=88*np.exp(-t*.13);p=np.c_[770+rr*np.cos(t),600-rr*np.sin(t)];p=np.vstack([res(spl([(800,890),(850,780),(866,690),(858,600)]),4)[:-1],p]);w=np.interp(np.linspace(0,1,len(p)),[0,.4,1],[24,26,5]);b=ribU(p,w);n=nrm(p);g.fill(b);g.ribs([(p-n*(w[:,None]/2-1.4),np.full(len(p),2.6)),(p+n*(w[:,None]/2-1.4),np.full(len(p),3.4))],K);pens(g,[np.linspace(p[i]+n[i]*w[i]*.48,p[i]+n[i]*w[i]*.05,4) for i in range(0,len(p)-20,2)],1.3)
    pens(g,[np.linspace(p[i]-n[i]*w[i]*.5,p[i]-n[i]*(w[i]*.5+12)+A([3,-5]),4) for i in range(0,len(p)-60,4)],1.4);fig(g,700,800,3);
    for i,(x,y,a) in enumerate([(596,560,.2),(640,640,.6)]):
        c=E_(x,y,24,19);g.fill(c);g.contour(c,2);u=np.linspace(-2.6,1.4,17);pens(g,[[(x+16*np.cos(v),y+12*np.sin(v)),(x+25*np.cos(v),y+20*np.sin(v))] for v in u],2.2,(1,1));pen(g,[(x-20,y+14),(x-34,y+44)],3)
    dots(g,[(560+a,600+b,2.2) for a,b in((0,0),(9,12),(-10,18),(20,24),(-4,34))],K);fig(g,590,720,4);g.save('2p')
def gills(g,q,x,y,w,h,n=34,c=K):pens(g,[[(x+k*w*.12,y),(x+k*w*.6,y-h*.35*(1-k*k)**.5-4),(x+k*w*.98,y-h*.02-3)] for k in np.linspace(-1,1,n)],1.5,(1,.5))
def cap(x,y,w,h):return P([(x-w,y),(x-w*.96,y-h*.38),(x-w*.6,y-h*.84),(x,y-h),(x+w*.6,y-h*.84),(x+w*.96,y-h*.38),(x+w,y),(x+w*.5,y+h*.1),(x,y+h*.13),(x-w*.5,y+h*.1)])
def p4():
    g=G();frame(g,'IV','Amanita muscaria');x,y=340,380
    stem=P([(x-34,y),(x-36,y+170),(x-50,y+330),(x-76,y+400),(x-40,y+446),(x+40,y+446),(x+76,y+400),(x+50,y+330),(x+36,y+170),(x+34,y)]);paper(g,stem);stip(g,stem,lambda p:np.clip((p[:,0]-x+10)/70,0,1)**1.3*.9+.03,5000,(1.4,3.2),4.4);pens(g,[[(x+k,y+150),(x+k*1.1,y+250),(x+k*1.3,y+330)] for k in np.linspace(-26,30,9)],1.1)
    for i in range(4):yy=y+346+i*22;pen(g,[(x-60-i*5,yy),(x-20,yy+12),(x+30,yy+10),(x+62+i*4,yy-4)],2.4);pens(g,[[(x-56+k*12,yy+8),(x-58+k*12,yy+17)] for k in range(10)],1.2)
    ring=P([(x-38,y+70),(x-70,y+130),(x-40,y+146),(x,y+154),(x+44,y+146),(x+74,y+128),(x+38,y+70)]);paper(g,ring);pens(g,[[(x+k*30,y+76),(x+k*60,y+140)] for k in np.linspace(-1,1,20)],1.4)
    c=cap(x,y,220,250);paper(g,c,3.6);c0=E_(x,y+14,150,17);gills(g,c0,x,y+28,150,34,40)
    up=c.difference(E_(x,y+22,190,24));stip(g,up,lambda p:lit(x-20,y-60,235,.22,1.5)(p),15000,(1.6,4.6),4);r=R_(5)
    for a,b,s in((-.55,.5,22),(-.2,.75,26),(.2,.52,30),(.55,.66,20),(-.1,.3,24),(.62,.28,24),(-.75,.2,17),(.34,.86,16),(-.42,.24,13),(.05,.93,14),(.88,.1,12)):
        px,py=x+a*220,y-b*250;w=Polygon([(px+s*r.uniform(.75,1.15)*np.cos(t),py+s*.75*r.uniform(.75,1.15)*np.sin(t)) for t in np.linspace(0,2*pi,10)[:-1]]);w=Polygon(spl(A(w.exterior.coords)[:-1],True));g.fill(w);g.contour(w,3,l=(.7,.7));stip(g,w,lambda p:np.clip((p[:,1]-py)/s,0,1)*.7,80,(1.4,2.4),4.4)
    fig(g,470,780,1)
    x,y=720,520;st=P([(x-22,y),(x-24,y+160),(x-48,y+240),(x-24,y+276),(x+24,y+276),(x+48,y+240),(x+24,y+160),(x+22,y)]);paper(g,st);inn=st.buffer(-9);pens(g,[[(x+k,y+10),(x+k*.8,y+130),(x+k*1.5,y+250)] for k in(-8,-3,3,8)],1.2);stip(g,inn,lambda p:np.full(len(p),.16),500,(1.2,2),5)
    c=cap(x,y,150,160).difference(box(x-200,y+4,x+200,y+60));fl_=af.scale(c,.93,.86,origin=(x,y-10));paper(g,c);g.eng(c.difference(fl_),par(.8,5,cx=x,cy=y),lambda p:np.full(len(p),.9),2.6);
    for s in(1,-1):
        gl=P([(x+s*24,y-2),(x+s*30,y-54),(x+s*80,y-60),(x+s*132,y-22),(x+s*140,y-2),(x+s*80,y+8)]);g.fill(gl);g.contour(gl,2.2);pens(g,[[(x+s*(28+k*110),y-50+k*30),(x+s*(26+k*112),y+3)] for k in np.linspace(.02,.98,26)],1.3,(1,.6))
    fig(g,850,740,2);lead(g,(780,400),(850,340),'a',dx=12,dy=-2);lead(g,(820,505),(900,480),'b',dx=14,dy=8);lead(g,(742,640),(820,650),'c',dx=14,dy=8)
    x,y=640,250;b=P([(x-54,y+56),(x-62,y),(x-40,y-52),(x,y-68),(x+40,y-52),(x+62,y),(x+54,y+56),(x,y+76)]);paper(g,b);stip(g,b,lit(x,y,72,.08),1600,(1.4,3.4),4.4)
    for i in range(16):
        px,py=x+46*np.sin(i*2.1),y-52+i*5.6+0*r.random();w=E_(px,py,9,7,r.uniform(0,90));g.fill(w);g.contour(w,1.9)
    fig(g,640,362,3)
    for a,b,q in((780,180,10),(830,210,-20),(800,240,40),(860,166,80),(870,250,15)):e=E_(a,b,16,12,q);g.fill(e);stip(g,e,lit(a,b,16,.05),80,(1.2,2.2),3.6);g.contour(e,2.2);g.fill(C(a-13*np.cos(q/57),b-13*np.sin(q/57),3),K)
    fig(g,826,300,4);g.save('4p')
def p5():  # the eye, with Cajal's retina
    g=G();frame(g,'V','Oculus et retina');cx,cy=352,440;ro=215
    ball=C(cx,cy,ro);cor=P([(cx-ro*.86,cy-120),(cx-ro*1.16,cy-60),(cx-ro*1.24,cy),(cx-ro*1.16,cy+60),(cx-ro*.86,cy+120)]);ner=ribbon(res(spl([(cx+185,cy+46),(cx+230,cy+72),(cx+276,cy+116)]),5),np.linspace(74,62,len(res(spl([(cx+185,cy+46),(cx+230,cy+72),(cx+276,cy+116)]),5))))
    paper(g,ner);pens(g,[[(cx+192,cy+18+k),(cx+236,cy+44+k),(cx+280,cy+88+k)] for k in np.linspace(4,56,12)],1.5)
    paper(g,cor);g.fill(cor.buffer(-9));g.contour(cor.buffer(-9),1.8);paper(g,ball,4)
    for d,w in((14,2),(26,2.6),(42,1.6)):g.contour(C(cx,cy,ro-d),w,l=(0,0))
    ring=C(cx,cy,ro-14).difference(C(cx,cy,ro-26));g.eng(ring,par(.7,4.4,cx=cx,cy=cy),lambda p:np.full(len(p),1.),2.8);vit=C(cx,cy,ro-43);stip(g,vit,lambda p:.04+.5*np.clip((np.hypot(p[:,0]-cx,p[:,1]-cy)/(ro-43)),0,1)**7+.12*np.clip((p[:,1]-cy)/ro,0,1),5000,(1.2,2.8),4.8)
    # opening at the front, iris and lens
    g.fill(P([(cx-ro-6,cy-92),(cx-ro*.72,cy-104),(cx-ro*.66,cy),(cx-ro*.72,cy+104),(cx-ro-6,cy+92)]));g.contour(cor.buffer(-9).difference(box(cx-ro*.9,0,1000,1000)),2)
    for s in(1,-1):
        ir=P([(cx-ro*.78,cy+s*128),(cx-ro*.84,cy+s*90),(cx-ro*.86,cy+s*38),(cx-ro*.8,cy+s*40),(cx-ro*.74,cy+s*100),(cx-ro*.66,cy+s*134)]);g.fill(ir,K);cb=P([(cx-ro*.72,cy+s*132),(cx-ro*.7,cy+s*92),(cx-ro*.52,cy+s*112),(cx-ro*.56,cy+s*146)]);g.fill(cb);g.contour(cb,2.4);pens(g,[[(cx-ro*.6+k*5,cy+s*104),(cx-ro*.6+k*7,cy+s*136)] for k in range(-3,5)],1.6);pens(g,[[(cx-ro*.69,cy+s*(92-k*4)),(cx-ro*.6,cy+s*(70-k*5))] for k in range(4)],1.1)
    le=E_(cx-ro*.6,cy,48,88);paper(g,le,3.2)
    for k in(.82,.62,.42,.22):g.contour(af.scale(le,k,k),1.3,l=(.2,.2))
    for (a,b,s) in(((106,450),(76,560),'a'),((172,362),(110,290),'b'),((226,450),(250,600),'c'),((420,430),(440,360),'d'),((558,390),(610,320),'e'),((600,545),(560,640),'f')):lead(g,a,b,s,dx=-2,dy=-6 if b[1]<a[1] else 24)
    pens(g,[[(104,cy-40+i*20),(cx-ro*.66,cy-26+i*13)] for i in range(5)],1);fig(g,352,740,1)
    # retina: rods and cones, bipolar, ganglion cells
    x0=704;[pen(g,[(x0-20,y),(930,y)],1.1,sm=False,e=(1,1)) for y in(290,430,590,730)];r=R_(6)
    for i in range(17):
        x=x0-6+i*13.6;con=i%4==2
        if con:q=P([(x,160),(x+3,190),(x+6,232),(x,252),(x-6,232),(x-3,190)]);g.fill(q,K)
        else:g.fill(box(x-2.4,150,x+2.4,250),K)
        yb=r.uniform(300,350);pen(g,[(x,248),(x+r.uniform(-3,3),(248+yb)/2),(x,yb)],1.5);e=E_(x,yb+7,6,8.5);g.fill(e,K);pen(g,[(x,yb+14),(x+r.uniform(-5,5),400),(x,424)],1.4);pens(g,[[(x,422),(x+k,434)] for k in(-6,0,6)],1.3)
    def arb(x,y,a,L,n,w):
        if n<0 or L<4:return
        e=(x+L*np.cos(a),y+L*np.sin(a));m=((x+e[0])/2+r.normal(0,L*.09),(y+e[1])/2+r.normal(0,L*.09));pen(g,[(x,y),m,e],w,e=(1,.6))
        for s in(1,-1):arb(*e,a+s*r.uniform(.25,.6),L*r.uniform(.6,.85),n-1,w*.68)
    for i in range(8):
        x=x0+6+i*28;y=505+r.uniform(-24,24);g.fill(E_(x,y,8,12),K);arb(x,y-10,-pi/2,24,3,2.6);pen(g,[(x,y+10),(x+r.uniform(-5,5),550),(x,588)],2);arb(x,586,pi/2,10,2,1.8)
    for i,x in enumerate((x0+34,x0+108,x0+182)):
        y=700+r.uniform(-8,8);g.fill(P([(x-15,y+8),(x-10,y-10),(x,y-20),(x+10,y-10),(x+15,y+8),(x,y+16)]),K)
        for a in(-2.2,-1.57,-.95):arb(x+8*np.cos(a),y+10*np.sin(a),a,27,4,4.2)
        pen(g,[(x,y+12),(x+6,y+40),(x+34,y+58),(926,y+64+i*5)],2.4)
    for s,y in(('A',215),('B',365),('C',510),('D',670)):txt(g,x0-44,y,s,28,False)
    fig(g,806,836,2);g.save('5p')
def dead():pass
def snakeskel():
    g=G();frame(g,'XII','Vipera berus');th=np.linspace(0,1,900);p=res(spl([(250,215),(330,170),(470,170),(610,240),(640,360),(540,440),(390,480),(270,560),(270,690),(400,770),(580,760),(720,670),(820,540),(850,400),(830,260),(800,180)]),4);N=len(p);n=nrm(p);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];t=np.linspace(0,1,N);w=np.interp(t,[0,.06,.4,.72,.8,1],[10,34,62,34,10,2]);O=[]
    for i in range(12,int(N*.79),4):
        for s in(1,-1):
            u=np.linspace(0,1,9)[:,None];L=w[i];q=p[i]+n[i]*s*L*np.sin(u*1.75)+d[i]*L*.95*(1-np.cos(u*1.35));O.append(q)
    pens(g,[q+A([1.4,1.4]) for q in O],5,(1,.3),S);pens(g,O,2.7,(1,.25))
    for i in range(6,N-3,4):
        k=np.interp(t[i],[0,.4,1],[7,10,2.2]);v=Polygon([p[i]-d[i]*4-n[i]*k*.8,p[i]-d[i]*5,p[i]-d[i]*4+n[i]*k*.8,p[i]+d[i]*3+n[i]*k,p[i]+d[i]*5.5,p[i]+d[i]*3-n[i]*k]);g.fill(v);g.contour(v,1.9,l=(.4,.6));
        if k>5:pen(g,[p[i]-d[i]*3,p[i]+d[i]*4],1.6,sm=False)
    sk=P([(262,232),(262,190),(222,158),(172,150),(120,168),(96,196),(118,222),(170,240),(224,250)]);paper(g,sk,3.4);eye=E_(166,182,17,13,10);g.fill(eye,K);g.fill(E_(116,190,6,4),K);stip(g,sk.difference(eye),lambda q:np.clip((q[:,1]-196)/50,0,1)*.8+.06,900,(1.3,3),4.2)
    pen(g,[(200,160),(214,200),(206,240)],1.8);jw=P([(256,244),(222,262),(150,262),(104,240),(110,250),(152,276),(226,280),(262,260)]);paper(g,jw,2.6);pens(g,[[(106+i*13,222+i*3),(104+i*13,232+i*3.2)] for i in range(6)],2);f=[(112,216),(104,240),(122,262)];pen(g,f,5,e=(1,.1))
    fig(g,150,330,1)
    x,y=150,450
    sh=P([(x-60,y+60),(x-64,y),(x-40,y-46),(x,y-62),(x+40,y-46),(x+64,y),(x+60,y+60),(x,y+96)]);
    # scales
    for r_ in range(6):
        for c in range(4):
            a,b=108+c*30+(r_%2)*15,420+r_*22;q=P([(a,b-20),(a+13,b-4),(a+9,b+14),(a,b+20),(a-9,b+14),(a-13,b-4)]);g.fill(q);g.contour(q,2,l=(.6,.6));pen(g,[(a,b-14),(a,b+14)],1.4,sm=False);stip(g,q,lambda z,a=a:np.clip((z[:,0]-a)/13,0,1)*.6+(.7 if (r_+c)%3==0 else 0),70,(1.3,2.6),3.8)
    fig(g,164,590,2);x,y=462,590;c=E_(x,y,24,20);
    for s in(1,-1):pen(g,[(x+s*20,y-4),(x+s*76,y+6),(x+s*80,y+44),(x+s*56,y+76)],6,e=(1,.2));pen(g,[(x+s*20,y-10),(x+s*42,y-26)],6,e=(1,.3))
    pen(g,[(x,y-18),(x,y-52)],8,e=(1,.4));paper(g,c);g.fill(C(x,y-4,8),K);stip(g,c,lit(x,y,24,.1),200,(1.3,2.6),3.6);fig(g,462,672,3);txt(g,556,590,'a',26);txt(g,480,536,'b',26)
    g.save('12p')

def p7():
    g=G();frame(g,'VII','Phalaena');r=R_(4)
    fw=P([(500,330),(560,262),(700,190),(850,150),(905,170),(890,250),(842,350),(790,420),(680,432),(560,400)]);hw=P([(505,400),(600,412),(720,440),(782,500),(774,590),(700,650),(610,640),(545,560),(510,470)])
    def wing(W,root,vs,mir=False,spots=(),bands=(),dense=.35):
        T=(lambda q:af.scale(q,-1,1,origin=(500,0))) if mir else (lambda q:q);M=(lambda p:A([1000,0])+A(p)*A([-1,1])) if mir else A;q=T(W);paper(g,q,3.2)
        bb=[T(b).intersection(q) for b in bands]
        for i,b in enumerate(bb):stip(g,b,lambda p,i=i:np.full(len(p),(.75,.4)[i%2]),4000,(1.6,3.8),3.9,i);g.contour(b,1.4,l=(0,0))
        stip(g,q,lambda p:dense*np.clip(1-np.hypot(*(p-M([root])[0]).T)/260,0,1)+.05,3000,(1.3,3),4.6)
        rt=M([root])[0]
        for v in vs:v=M([v])[0];pen(g,LineString([rt,(rt+v)/2+A([0,-14]),v]).coords,2,e=(1,.5))
        x0,y0,x1,y1=q.bounds;ed=res(A(q.exterior.coords),7);pens(g,[[e,e+(e-A([q.centroid.x,q.centroid.y]))/90*4+r.normal(0,1,2)] for e in ed if abs(e[0]-500)>120],1.2)
        for x,y,a in spots:
            c=C(*M([(x,y)])[0],a);g.fill(c.buffer(5));g.contour(c.buffer(4),2,l=(0,0));g.fill(c,K);g.fill(C(*M([(x,y)])[0],a*.62));g.fill(C(*M([(x,y)])[0],a*.38),K);g.fill(C(*(M([(x,y)])[0]-A([a*.1,a*.14])),a*.1))
    fv=[(860,155),(900,200),(885,262),(860,316),(828,372),(788,418),(700,428)];hv=[(760,462),(782,520),(772,590),(706,646),(620,640),(560,580)]
    B1=[ribbon(res(spl([(770,150),(790,240),(742,330),(730,440)]),5),np.full(len(res(spl([(770,150),(790,240),(742,330),(730,440)]),5)),34.)),ribbon(res(spl([(846,140),(860,230),(812,330),(780,440)]),5),np.full(len(res(spl([(846,140),(860,230),(812,330),(780,440)]),5)),22.)),ribbon(res(spl([(630,200),(652,300),(630,430)]),5),np.full(len(res(spl([(630,200),(652,300),(630,430)]),5)),26.))]
    B2=[ribbon(res(spl([(770,470),(730,560),(640,610),(550,590)]),5),np.full(len(res(spl([(770,470),(730,560),(640,610),(550,590)]),5)),26.))]
    for m in(False,True):wing(hw,(512,420),hv,m,[(668,520,25)],B2,.5);wing(fw,(512,350),fv,m,[(712,300,24)],B1,.5)
    ab=P([(478,430),(472,500),(478,580),(500,640),(522,580),(528,500),(522,430)]);paper(g,ab);[g.ribs([(res(spl([(474+abs(i-3)*1.6,y),(500,y+9),(526-abs(i-3)*1.6,y)]),4),np.full(len(res(spl([(474+abs(i-3)*1.6,y),(500,y+9),(526-abs(i-3)*1.6,y)]),4)),2.6))],K) for i,y in enumerate(range(452,630,24))];stip(g,ab,lit(494,520,60,.1),1500,(1.3,3),4)
    th=P([(466,340),(460,390),(474,434),(500,446),(526,434),(540,390),(534,340),(500,316)]);paper(g,th);hair(g,th,lambda p:pi/2+(p[:,0]-500)*-.012,lambda p:np.full(len(p),24.),lambda p:np.full(len(p),.8),420,2.2)
    hd=C(500,312,21);paper(g,hd);[g.fill(C(500+s*17,308,9),K) for s in(1,-1)];ant=[]
    for s in(1,-1):
        p=res(spl([(500+s*8,296),(500+s*50,236),(500+s*110,196),(500+s*160,186)]),4);g.ribs([(p,np.linspace(4,1.6,len(p)))],K);n=nrm(p);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None]
        for i in range(4,len(p)-1,2):
            l=26*np.sin(pi*(.1+.85*i/len(p)))
            for z in(1,-1):ant.append([p[i],p[i]+n[i]*z*l*.6+d[i]*l*.3,p[i]+n[i]*z*l+d[i]*l*.9])
    pens(g,ant,1.7);pen(g,[(500,120),(500,322)],0.6) if 0 else None;fig(g,500,690,1)
    # caterpillar, pupa
    X=res(spl([(110,800),(170,770),(250,778),(330,800),(400,786)]),3);W=30+7*np.abs(np.sin(np.linspace(0,11*pi,len(X))));W[:6]*=np.linspace(.6,1,6);W[-6:]*=np.linspace(1,.5,6);b=ribU(X,W*1.15);paper(g,b,2.8);stip(g,b,lambda p:np.clip((p[:,1]-776)/30,0,1)*.9+.06,1500,(1.3,3),4);n=nrm(X)
    for i in range(9,len(X)-5,9):pens(g,[[X[i]+n[i]*k,X[i]+n[i]*k*.4+A([3,0]),X[i]-n[i]*k] for k in(17,)],1.6);pens(g,[[X[i]-n[i]*18*z,X[i]-n[i]*z*34+A([r.uniform(-9,9),0])] for z in(1,-1) for _ in range(5) if z<2],1.1)
    for i in(20,30,40,66,74,82):pen(g,[X[i]+A([0,16]),X[i]+A([-3,32])],5,e=(1,.5))
    g.fill(E_(404,784,15,17));g.contour(E_(404,784,15,17),2.6);g.fill(C(409,780,3),K);fig(g,256,866,2)
    q=P([(640,770),(700,746),(780,752),(850,790),(780,820),(700,824),(644,806)]);paper(g,q);[pen(g,[(730+i*20,752+i*3),(738+i*20,786),(730+i*20,820-i*3)],1.8) for i in range(5)];pen(g,[(646,780),(700,792),(728,812)],2);pen(g,[(664,764),(706,778),(730,790)],2);stip(g,q,lit(730,776,84,.02),1500,(1.3,3.2),4);fig(g,746,866,3);g.save('7p')
def p9():
    g=G();frame(g,'IX','Penna');R=res(spl([(270,880),(320,740),(400,540),(500,330),(610,130)]),3);N=len(R);d=np.gradient(R,axis=0);d/=np.hypot(*d.T)[:,None];n=nrm(R);r=R_(7);L=[];D=[]
    for i in range(int(N*.2),N-2,2):
        t=(i/N-.2)/.8
        for s in(1,-1):
            w=(118 if s>0 else 76)*np.sin(pi*min(1,(.1+.93*t))**.75)**.75+4;j=r.normal(0,3)
            if t<.13:w*=.8;j=r.normal(0,14)
            gapd=0
            for c in((.46,1),(.7,-1),(.3,-1)):
                if c[1]==s and abs(t-c[0])<.02:gapd=.35
            u=np.linspace(0,1,12)[:,None];q=R[i]+n[i]*s*w*(u**.9)*(1-gapd*.3)+d[i]*(w*.95*u**1.35+j*u+gapd*50*u**2);L.append(q)
            band=np.sin(t*25+.5*s*0)
            if t>=.13:
                a=np.clip((u[:,0]-.12)*3,0,1);wd=np.where(band+.5*np.sin(u[:,0]*5)>.15,3.9,1.25)*np.clip((1-u[:,0])*5,.3,1);D.append((q,wd))
            else:D.append((q,np.linspace(1.6,.5,12)))
    g.ribs(D,K);g.ribs([(R,np.linspace(17,2,N))],K);g.ribs([(R-A([1.4,.6]),np.linspace(12,.6,N))],S);k=int(N*.2);pens(g,[R[:k]+n[:k]*z for z in(3,5)],1.1);pen(g,[(268,884),(276,862),(286,846)],3);fig(g,210,800,1)
    # one barb and its hooks
    x,y,a=745,560,150;q=C(x,y,a);pens(g,[[(440,520),(620,500)],[(436,548),(610,620)]],1.1,(1,1));g.fill(q)
    sh=[];H=[]
    for i in range(3):
        p=res([(x-190,y-40+i*92-40),(x+190,y-110+i*92-40)],4);sh.append(p)
        for j in range(4,len(p)-2,5):
            e=p[j]+A([34,64]);H.append([p[j],p[j]+A([12,34]),e]);H.append([e,e+A([7,6]),e+A([10,-4])]);H.append([p[j],p[j]+A([20,-22]),p[j]+A([46,-44])])
    clip=lambda p:[A(z.coords) for z in getattr(LineString(p).intersection(q),'geoms',[LineString(p).intersection(q)]) if z.geom_type=='LineString' and z.length>3]
    for p in H:pens(g,clip(p),2.1,(1,.5))
    for p in sh:
        for z in clip(p):g.ribs([(z,np.full(len(z),17.)),],K);g.ribs([(z,np.full(len(z),11.))],S);z=res(z,4);pens(g,[z+A([0,3])],1.4)
    g.contour(q,4,l=(.6,.6));g.contour(C(x,y,a+9),1.4,l=(0,0));fig(g,x,y+a+48,2);lead(g,(760,470),(880,350),'a',dx=14,dy=0);lead(g,(700,600),(560,760),'b',dx=-4,dy=26)
    R2=res(spl([(830,330),(800,260),(790,170)]),3);O=[]
    for i in range(3,len(R2)):
        for s in(1,-1):
            for v in range(2):a=-pi/2+s*r.uniform(.5,1.5);l=r.uniform(26,56);o=R2[i];O.append([o,o+A([np.cos(a)*l*.5,np.sin(a)*l*.5])+r.normal(0,5,2),o+A([np.cos(a)*l,np.sin(a)*l+r.uniform(-4,12)])])
    pens(g,O,1.2);pen(g,R2,3.4);fig(g,740,330,3);g.save('9p')
def p14():
    g=G();frame(g,'XIV','Lucanus cervus');cx=400;mi=lambda q:af.scale(q,-1,1,origin=(cx,0));m=lambda p,s:[(cx+s*(a-cx),b) for a,b in p]
    for s in(1,-1):
        for P1 in([(cx+70,440),(cx+150,392),(cx+186,330),(cx+176,280)],[(cx+100,520),(cx+200,520),(cx+232,600),(cx+254,660)],[(cx+90,600),(cx+180,660),(cx+204,760),(cx+236,820)]):
            q=m(P1,s);pp=res(spl(q),4);k=len(pp)*5//10;pen(g,[pp[0],pp[k//2],pp[k]],19,e=(1,.8));pen(g,[pp[k],pp[(k+len(pp)*8//10)//2],pp[len(pp)*8//10]],11,e=(1,.7));pen(g,[pp[k//4],pp[k//2],pp[int(k*.9)]],5,c=S,e=(.4,.4))
            for i in range(k,int(len(pp)*.8),4):pen(g,[pp[i],pp[i]+A([s*7,-7])],2.2)
            e=pp[int(len(pp)*.8)+3*int(len(pp)*.05)]
            for z in range(4):f=pp[int(len(pp)*.8)+z*int(len(pp)*.05)];g.fill(E_(*f,6,5),K)
            pens(g,[[e,e+A([s*12,8])],[e,e+A([s*1,14])]],3)
    body=P([(cx,398),(cx+92,410),(cx+122,480),(cx+126,600),(cx+92,720),(cx,784),(cx-92,720),(cx-126,600),(cx-122,480),(cx-92,410)])
    el=body.intersection(box(cx-300,0,cx,1000));paper(g,body,3.6);stip(g,el,lambda p:lit(cx-46,560,150,.12,1.5)(p),9000,(1.5,4.2),4);
    for k in(20,44,68,92):pen(g,[(cx-k,424+k*.2),(cx-k*1.16,570),(cx-k*.72,770-k*.8)],1.6)
    # right side opened: folded wing over the abdomen
    rt=body.intersection(box(cx,0,1000,1000));[pen(g,[(cx,y),(cx+60,y+10),(cx+118-abs(y-560)*.12,y-2)],2.4) for y in range(450,760,34)];stip(g,rt,lambda p:.1+.55*np.clip((p[:,0]-cx-40)/90,0,1)+.25*(((p[:,1]-450)%34)>24),4000,(1.4,3.2),4.4)
    w=P([(cx+30,420),(cx+130,330),(cx+290,250),(cx+400,250),(cx+410,320),(cx+330,420),(cx+190,480),(cx+70,470)]);g.fill(w,S);g.contour(w,2.4);[pen(g,p,2.2,e=(1,.4)) for p in([(cx+40,424),(cx+150,350),(cx+300,280),(cx+400,266)],[(cx+44,434),(cx+190,372),(cx+400,320)],[(cx+50,444),(cx+180,410),(cx+330,416)],[(cx+190,372),(cx+240,410),(cx+262,446)],[(cx+150,350),(cx+180,410)],[(cx+290,284),(cx+310,346)])];stip(g,w,lambda p:np.full(len(p),.1),700,(1.2,2),5)
    v=P([(cx+20,410),(cx+92,384),(cx+168,430),(cx+212,520),(cx+214,610),(cx+176,590),(cx+110,500)]);vv=v
    pr=P([(cx,300),(cx+104,306),(cx+128,350),(cx+112,400),(cx,412),(cx-112,400),(cx-128,350),(cx-104,306)]);paper(g,pr,3.4);stip(g,pr,lit(cx-30,344,150,.08),3500,(1.4,3.8),4)
    hd=P([(cx,222),(cx+72,226),(cx+92,262),(cx+80,302),(cx,310),(cx-80,302),(cx-92,262),(cx-72,226)]);paper(g,hd,3.2);stip(g,hd,lit(cx-20,256,108,.08),2400,(1.4,3.6),4);[g.fill(E_(cx+s*82,262,11,14),K) for s in(1,-1)]
    for s in(1,-1):
        q=P(m([(cx+22,232),(cx+66,226),(cx+118,176),(cx+132,120),(cx+108,74),(cx+72,62),(cx+88,88),(cx+104,122),(cx+92,142),(cx+62,136),(cx+88,158),(cx+72,190)],s));paper(g,q,3.2);stip(g,q,lambda p:np.clip((p[:,0]-cx)/140*.9*s if s>0 else .25+0*p[:,0],0,1)+.05,1400,(1.4,3.4),4)
        pen(g,m([(cx+78,246),(cx+150,234),(cx+178,250)],s),4,e=(1,1));[pen(g,m([(cx+178+i*9,250+i*3),(cx+184+i*9,266+i*3)],s),7,e=(1,1)) for i in range(4)]
    fig(g,cx,868,1);lead(g,(cx-60,620),(150,690),'a',dx=-14,dy=8);lead(g,(730,300),(800,220),'b',dx=12,dy=0);lead(g,(cx-104,90),(200,110),'c',dx=-14,dy=8)
    # larva and leg
    X=res(spl([(700,800),(660,720),(700,630),(790,610),(860,660),(858,740)]),3);W=np.interp(np.linspace(0,1,len(X)),[0,.15,.6,1],[40,64,66,46])+5*np.abs(np.sin(np.linspace(0,11*pi,len(X))));b=ribU(X,W);paper(g,b,3);n=nrm(X);[pen(g,[X[i]+n[i]*W[i]*.5,X[i]+A([0,4]),X[i]-n[i]*W[i]*.5],1.8) for i in range(12,len(X)-6,14)];stip(g,b,lambda p:np.clip((np.hypot(p[:,0]-770,p[:,1]-720)-82)/50,0,1)*.75+.03,2500,(1.4,3),4.2)
    h=C(858,752,24);g.fill(h,K);g.fill(C(850,744,7));[pen(g,[(840-i*4,684+i*20),(812-i*4,690+i*19),(806-i*2,708+i*17)],5,e=(1,.4)) for i in range(3)];fig(g,770,868,2);g.save('14p')
def oak(g,x,y,a,k,tone=.5,back=False):
    q=unary_union([E_(205,0,212,44)]+[af.rotate(E_(u+52,z*h*.5,h*.62,30),z*48,origin=(u+52,z*h*.5)) for u,h in((36,56),(92,96),(158,134),(226,128),(290,96)) for z in(1,-1)]+[E_(392,0,36,40)]).buffer(9).buffer(-20).buffer(13)
    q=af.translate(af.rotate(af.scale(q,k,k,origin=(0,0)),a*180/pi,origin=(0,0)),x,y);paper(g,q,3)
    F=lambda p:tf(A(p,float)*k,x,y,a);pen(g,F([(-46,-6),(100,2),(300,0),(414,0)]),5*k+1,e=(1,.2));V=[]
    for u,l,h in((60,100,28),(100,128,74),(150,190,108),(210,262,114),(280,322,88),(340,392,42)):
        for s in(1,-1):
            pen(g,F([(u,0),((u+l)/2,s*h*.42),(l,s*h*.94)]),2.4,e=(1,.3));
            for t in(.3,.5,.7):b=A([u+(l-u)*t,s*h*.94*t*.96]);V+= [F([b,b+A([26,s*3])]),F([b,b+A([3,s*20])])]
    pens(g,V,1.1);cn=F([(0,0),(420,0)]);nv=A([-(cn[1]-cn[0])[1],(cn[1]-cn[0])[0]]);nv/=np.hypot(*nv);stip(g,q,lambda p:np.clip(((p-cn[0])@nv)/(90*k),0,1)*tone+.05+.0*p[:,0],5000,(1.3,2.9),4.4,int(x))
def acorn(g,x,y,a,k,cup=True):
    T=lambda q:af.rotate(af.scale(q,k,k,origin=(0,0)),a,origin=(0,0));tr=lambda q:af.translate(T(q),x,y);n_=tr(P([(-30,0),(-31,46),(-16,84),(0,96),(16,84),(31,46),(30,0)]));paper(g,n_,3);stip(g,n_,lambda p:lit(n_.centroid.x-8*k,n_.centroid.y-14*k,56*k,.02)(p),1500,(1.3,3),4)
    c=tr(P([(-40,10),(-38,-18),(-18,-34),(18,-34),(38,-18),(40,10),(0,16)]));paper(g,c,3)
    for r_ in range(4):
        for i in range(-3,4):
            q=tr(E_(i*11+(r_%2)*5.5,-26+r_*11,6.4,6)).intersection(c);g.fill(q);g.contour(q,1.7,l=(.7,.7))
    e=A(T(Point(0,-34)).coords[0])+A([x,y]);f=A(T(Point(4,-86)).coords[0])+A([x,y]);pen(g,[e,(e+f)/2+A([4,0]),f],6*k,e=(1,.8));return f
def p16():
    g=G();frame(g,'XVI','Quercus robur');tw=res(spl([(80,250),(230,300),(380,290),(520,220),(640,190)]),4);oak(g,560,212,-.12,.62,.5);oak(g,360,300,1.32,1.12,.5);oak(g,215,290,1.95,.76,.7);oak(g,300,290,-1.3,.5,.4)
    g.ribs([(tw,np.linspace(24,8,len(tw)))],K);g.ribs([(tw-A([0,1]),np.linspace(16,3.4,len(tw)))],S);pens(g,[tw[i:i+24]+A([0,k]) for i in range(0,len(tw)-26,17) for k in(-3,3)],1.3)
    for i in(40,90,128):g.fill(E_(*tw[i]-A([0,9]),6,9,20));g.contour(E_(*tw[i]-A([0,9]),6,9,20),2.2)
    f=acorn(g,560,430,-8,1.05);pen(g,[f,(590,300),(560,232)],5,e=(1,1));f=acorn(g,660,400,-22,.9);pen(g,[f,(610,290),(566,232)],5,e=(1,1));fig(g,250,840,1)
    x,y=790,600;n_=P([(x-46,y),(x-48,y+70),(x-24,y+130),(x,y+146),(x+24,y+130),(x+48,y+70),(x+46,y)]);paper(g,n_);g.contour(n_.buffer(-8),1.6,l=(0,0));pen(g,[(x,y+6),(x,y+136)],2.2);g.fill(P([(x,y+138),(x-7,y+116),(x,y+100),(x+7,y+116)]),K);stip(g,n_.buffer(-10),lambda p:.1+.5*np.clip(1-np.abs(p[:,0]-x)/12,0,1),900,(1.3,2.4),4.6);cu=P([(x-60,y+16),(x-58,y-26),(x-26,y-50),(x+26,y-50),(x+58,y-26),(x+60,y+16),(x+44,y+6),(x+40,y-16),(x,y-26),(x-40,y-16),(x-44,y+6)]);paper(g,cu);g.eng(cu,par(.8,5.4,cx=x,cy=y),lambda p:np.full(len(p),.9),2.4);fig(g,x,800,2);lead(g,(x+30,y+60),(890,640),'a',dx=14,dy=8);lead(g,(x,y+126),(880,740),'b',dx=14,dy=8)
    x,y=600,740;q=C(x,y,62);paper(g,q);g.contour(C(x,y,54),1.4,l=(0,0));pens(g,[[(x+16*np.cos(t),y+16*np.sin(t)),(x+52*np.cos(t),y+52*np.sin(t))] for t in np.linspace(0,2*pi,60)],1.2);g.fill(C(x,y,16));g.contour(C(x,y,16),2.4);pen(g,[(x-8,y+3),(x-2,y-6),(x+7,y-3),(x+6,y+5)],6,e=(1,.6));fig(g,x,840,3)
    x,y=840,440;q=ribbon(A([(x-4,y+40),(x+4,y-44)]),[10,16]);paper(g,q);oo=[(x+k*9,y-60-abs(k)*-3) for k in range(-3,4)];[g.contour(E_(a,b,8,11),1.8) for a,b in oo];fig(g,x+0,y+80,4) if 0 else None
    g.save('16p')
def bell(g,x,y,a,k,s=1,cut=False):
    T=lambda p:tf(A(p,float)*k*A([1,s]),x,y,a);q=Polygon(spl(T([(0,-9),(24,-22),(70,-32),(116,-37),(136,-47),(150,-26),(158,2),(150,27),(134,42),(114,34),(70,31),(24,19),(0,9)]),True)).buffer(0);paper(g,q,2.8)
    m=Polygon(spl(T([(122,-38),(140,-40),(148,0),(138,34),(120,32),(112,0)]),True)).buffer(0);c0=T([(70,-6)])[0];v=T([(0,1)])[0]-T([(0,0)])[0];v/=np.hypot(*v)
    if cut:
        inn=q.buffer(-5*k);g.contour(inn,1.5,l=(0,0));[pen(g,T(p),2.2,e=(1,1)) for p in([(8,2),(50,8),(108,-14)],[(8,0),(50,-6),(96,-20)],[(8,3),(60,16),(112,10)])];[g.fill(E_(*T([b])[0],7*k,4.4*k,a*57),K) for b in((108,-14),(96,-20),(112,10))];pen(g,T([(4,0),(60,0),(128,0)]),2.4,e=(1,1));e=E_(*T([(8,0)])[0],11*k,8*k,a*57);paper(g,e,2)
    else:
        stip(g,q,lambda p:np.clip(((p-c0)@v)/(34*k)*.8+.1,0.04,1),2200,(1.3,3),4,int(abs(x+y)));g.fill(m);g.contour(m,2);stip(g,m,lambda p:np.full(len(p),.5),300,(1.3,2.8),4.4);pens(g,[T([(20,j*4),(66,j*9),(108,j*10)]) for j in(-2,-1,0,1,2)],1)
    for z,b in(((118,14),5),((104,6),4.2),((90,16),3.6),((126,-4),4.6)):
        p=T([z])[0];g.fill(E_(*p,b*1.6*k,b*1.3*k));g.fill(E_(*p,b*k,b*.8*k),K)
    for j in(-1,0,1):lp=Polygon(tf(leafshape(30*k,8*k),*T([(-3,j*5)])[0],a+j*.5*s)).buffer(0);g.fill(lp);g.contour(lp,1.8)
def p20():
    g=G();frame(g,'XX','Digitalis purpurea');X=res(spl([(330,890),(338,700),(326,420),(330,120)]),4)
    def bl(x,y,a,L,W):
        q=Polygon(tf(leafshape(L,W,ser=.10),x,y,a)).buffer(0);paper(g,q,2.8);F=lambda p:tf(A(p,float),x,y,a);pen(g,F([(0,0),(L*.5,0),(L*.96,0)]),4,e=(1,.2));V=[];
        for t in np.linspace(.08,.86,10):
            w=W*np.sin(pi*(t+.08)**.8)**.9
            for s in(1,-1):V.append(F([(t*L,0),((t+.06)*L,s*w*.5),((t+.14)*L,s*w*.86)]));V+=[F([((t+.05)*L,s*w*.42),((t+.1)*L,s*w*.34)]),F([((t+.08)*L,s*w*.62),((t+.14)*L,s*w*.52)])]
        pens(g,V,1.5);stip(g,q,lambda p:np.clip((p[:,1]-(y+(p[:,0]-x)*np.tan(a)))/W,0,1)*.6+.05,2600,(1.3,2.8),4.4,int(L))
    bl(332,850,-2.86,220,46);bl(338,850,-.3,240,48);bl(334,790,-2.5,190,38);bl(338,770,-.66,190,36)
    g.ribs([(X,np.linspace(15,4,len(X)))],K);g.ribs([(X-A([1,0]),np.linspace(9.5,1.4,len(X)))],S)
    ys=np.linspace(170,640,13)
    for i,y in enumerate(ys):
        t=i/12;k=.2+.95*t**.8;s=1 if i%2 else -1;x0=X[np.argmin(abs(X[:,1]-y))][0]
        if k<.42:
            q=E_(x0+s*17*k*2,y+8,24*k*1.4,13*k*1.4,s*30);paper(g,q,2.2);stip(g,q,lit(x0+s*30*k,y,24*k,.1),60,(1.2,2.2),4)
        else:bell(g,x0+s*6,y,pi/2-s*(.95-.2*t),k,-s)
    [paper(g,E_(330+(-1)**i*7,150-i*13,7-i,9-i),1.8) for i in range(4)];fig(g,180,880,1)
    bell(g,640,290,.12,1.75,1,True);fig(g,770,420,2);lead(g,(830,262),(880,180),'a',dx=8,dy=-6);lead(g,(650,292),(610,210),'b',dx=0,dy=-8)
    x,y=700,590;q=P([(x,y-68),(x+36,y-30),(x+44,y+20),(x+22,y+50),(x-22,y+50),(x-44,y+20),(x-36,y-30)]);paper(g,q);pen(g,[(x,y-66),(x+2,y+48)],2.4);pen(g,[(x,y-66),(x-4,y-100)],3);stip(g,q,lit(x-10,y-8,62,.05),900,(1.3,3),4);[g.contour(Polygon(tf(leafshape(56,13),x,y+50,a)),2) for a in(.5,1.57,2.64)];fig(g,x,730,3)
    r=R_(3)
    for i in range(9):a,b=850+r.uniform(-50,50),600+r.uniform(-50,50);e=E_(a,b,9,6,r.uniform(0,180));g.fill(e);stip(g,e,lambda p:np.full(len(p),.5),30,(1.2,1.8),3.4);g.contour(e,1.8)
    fig(g,850,710,4);g.save('20p')
def p21():
    g=G();frame(g,'XXI','Calvaria');cx=430;m=lambda p,s:[(cx+s*(a-cx),b) for a,b in p];sy_=lambda h:P(h+[(2*cx-a,b) for a,b in h[::-1]][1:-1])
    sk=sy_([(cx,130),(cx+110,142),(cx+190,204),(cx+216,300),(cx+200,390),(cx+168,440),(cx+176,500),(cx+158,560),(cx+110,584),(cx+92,640),(cx,656)]);jaw=sy_([(cx,664),(cx+88,652),(cx+118,600),(cx+168,560),(cx+160,660),(cx+118,760),(cx+60,812),(cx,820)]);paper(g,jaw,3.6);paper(g,sk,3.8)
    stip(g,sk,lambda p:np.clip(lit(cx-50,390,350,-.05,1.9)(p)+.5*np.clip((np.abs(p[:,0]-cx)-140)/70,0,1)*np.exp(-((p[:,1]-410)/70)**2),0,1),16000,(1.4,3.8),4.1);stip(g,jaw,lambda p:.05+.5*np.clip((np.abs(p[:,0]-cx)-60)/80,0,1)+.35*(p[:,0]>cx+40),5000,(1.4,3.4),4.2,3)
    for s in(1,-1):
        o=P(m([(cx+34,392),(cx+60,346),(cx+118,340),(cx+154,376),(cx+146,428),(cx+98,452),(cx+48,440)],s));stip(g,o.buffer(16).difference(o),lambda p:np.full(len(p),.42),600,(1.4,3),4.4);g.fill(o,K);[pens(g,[m([(cx+60+k*9,430+k*2-abs(k-5)),(cx+64+k*9,412+k*1.5)],s) for k in range(9)],1.3,c=S)]
        ck=P(m([(cx+150,470),(cx+110,480),(cx+100,530),(cx+130,556)],s));stip(g,ck,lambda p:np.full(len(p),.6),600,(1.4,3.4),4.2);pen(g,m([(cx+206,372),(cx+168,410),(cx+160,452)],s),2.4)
    no=sy_([(cx,448),(cx+15,460),(cx+34,520),(cx+26,540),(cx+7,532),(cx,542)]);g.fill(no,K);pen(g,[(cx,466),(cx+2,536)],2.6,c=S)
    for r_,(y,h) in enumerate(((604,40),(662,40))):
        for i in range(-5,5):
            w=16.6;x=cx+i*w+w/2;hh=h-abs(i+.5)*2.4;q=P([(x-7.4,y),(x-7,y+hh*.6),(x-5.4,y+hh),(x+5.4,y+hh),(x+7,y+hh*.6),(x+7.4,y)]) if r_==0 else P([(x-5.4,y-3),(x-7,y+10),(x-6.6,y+hh-6),(x+6.6,y+hh-6),(x+7,y+10),(x+5.4,y-3)]);g.fill(q);g.contour(q,2.1);pens(g,[[(x+3,y+4),(x+3.6,y+hh-8)]],1.2);pen(g,[(x,y-4 if r_==0 else y+hh),(x,y-26 if r_==0 else y+hh+20)],1.3)
    def sut(a,b,n,amp=6):
        a,b=A(a,float),A(b,float);u=np.linspace(0,1,n)[:,None];d=(b-a)/np.hypot(*(b-a));v=A([-d[1],d[0]]);p=a+(b-a)*u+v*amp*A([(-1)**i for i in range(n)])[:,None]*(u>0)*(u<1);pen(g,p,2,sm=False,e=(1,1))
    sut((cx-196,220),(cx,196),26);sut((cx,196),(cx+196,220),26);sut((cx,132),(cx,196),9,5)
    for i,(a,b,s) in enumerate((((cx+70,250),(730,170),'a'),((cx+4,200),(700,110),'b'),((cx+150,390),(760,330),'c'),((cx+150,520),(760,500),'d'),((cx+24,520),(740,580),'e'),((cx+120,720),(730,730),'f'))):lead(g,a,b,s,dx=14,dy=8)
    fig(g,cx,872,1);y=660;x=850;q=P([(x-26,y-110),(x+26,y-110),(x+30,y-60),(x+26,y),(x+16,y+80),(x+8,y+96),(x+2,y+30),(x-4,y+96),(x-14,y+78),(x-26,y),(x-30,y-60)]);paper(g,q);cr=P([(x-26,y-110),(x+26,y-110),(x+30,y-60),(x+24,y-24),(x,y-14),(x-24,y-24),(x-30,y-60)]);g.contour(cr,2);pul=P([(x-9,y-74),(x+9,y-74),(x+8,y-20),(x+11,y+70),(x+4,y+10),(x-4,y+10),(x-9,y+70),(x-8,y-20)]);g.fill(pul,K);g.eng(cr.difference(pul.buffer(4)),par(pi/2,5,cx=x,cy=y),lambda p:np.full(len(p),.7),1.8);fig(g,x,810,2);g.save('21p')
J=dict(p1=p1,p2=p2,p4=p4,p5=p5,p12=snakeskel,p7=p7,p9=p9,p14=p14,p16=p16,p20=p20,p21=p21)
if __name__=='__main__':
    ks=sys.argv[1:] or list(J)
    for k in ks:J[k]()
    shoot([k[1:]+'p' for k in ks],'/tmp/pl1.png')
