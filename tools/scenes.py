# Nights 8, 29 and 50 as one whole drawing each (they used to be a sampler, six thumbnails and a practice page).
# The story sheets still use close-ups of the old versions, so don't rebuild those from the new files. python3 scenes.py
_f=open('border.py').read();exec(_f[:_f.rindex("if __name__==")])
def panel(P,a,b,c,d):q=cr(edge(P,a,b,c,d,3)[::4],6,True);P.mass(q,1);return P.mask(q)
def flow(P,m,x0,x1,y0,y1,step,w,bend,c=1,ph=0):
    # long lines that gather and open up again
    o=[]
    for i,x in enumerate(np.arange(x0,x1,step)):
        t=np.linspace(0,1,26);k=np.sin(i*step/95+ph);p=np.c_[x+bend*t+34*k*np.sin(pi*t),y0+(y1-y0)*t];o.append(rib(p,w*(.45+.55*np.sin(pi*t)**.6)))
    P.mark(o,c,m)
def n8():
    P=Print(8);pm=panel(P,90,910,70,880);x=np.linspace(60,940,90)
    # moon first, a coil
    P.put([ell(655,235,104)],gap=5);t=np.linspace(0,1,150);r_=88*t**.8;P.mark([rib(np.c_[655+r_*np.cos(t*5.2*pi),235+r_*np.sin(t*5.2*pi)],np.interp(t,[0,.2,1],[4,9,4]))],1)
    H=[(430,46,.9,.4),(520,52,1.25,2.2),(622,44,1.0,4.2),(720,40,1.5,.6),(812,24,1.2,2.6)];ms=[]
    for i,(y,am,f,ph) in enumerate(H):
        c=np.c_[x,y+am*np.sin((x-60)/880*2*pi*f+ph)];poly_=np.vstack([c,[(940,905),(60,905)]]);m=P.mask(poly_)&pm
        ph_=np.vstack([c-A([0,11]),[(940,905),(60,905)]]);P.mark([ph_],0,pm);P.mark([poly_],1,pm);P.mark([np.vstack([c+A([0,7]),[(940,905),(60,905)]])],0,pm);P.guide([rib(c[4:-4],1)],7);ms.append((c,m))
        nxt=H[i+1] if i<4 else None;m2=m.copy()
        if nxt:y2,a2,f2,p2=nxt;m2&=1-P.mask(np.vstack([np.c_[x,y2-14+a2*np.sin((x-60)/880*2*pi*f2+p2)],[(940,905),(60,905)]]))
        e=cv2.erode(m2,np.ones((int(13*Z),)*2,np.uint8))
        if i==0:flow(P,e,20,960,380,580,15,6,52)
        elif i==1:
            q=[]
            for r in range(13):
                for k in range(26):a=np.linspace(.12,pi-.12,14);q.append(rib(np.c_[70+k*36+(r%2)*18+18*np.cos(a),452+r*21+21*np.sin(a)],sn(14,5)))
            P.mark(q,1,e)
        elif i==2:
            q=[]
            for r in range(12):
                yy=c[:,1]+12+r*13;b=0
                for kx,ky in((300,64),(690,60)):dd=(x-kx)/70;b=b+np.exp(-dd**2)*np.sign(r*13-ky)*np.maximum(0,30-abs(r*13-ky)*.35)
                q.append(rib(np.c_[x,yy+b],4.6))
            P.mark(q,1,e)
            for kx,ky in((300,64),(690,60)):
                yk=np.interp(kx,x,c[:,1])+12+ky;P.mark([ell(kx,yk,38,21)],1,e);P.mark([ell(kx,yk,29,14)],0,e);P.mark([ell(kx,yk,16,7)],1,e)
        elif i==3:fur(P,e,lambda X,Y:.25*np.sin(X/90),46,19,40,1,None,0,seed=3,bend=.4)
        else:
            r=np.random.default_rng(2);q=[]
            for r1 in range(5):
                for k in range(34):q.append(ell(80+k*26+(r1%2)*13,824+r1*17,7.2-r1*.6))
            P.mark(q,1,e)
    q=cr(edge(P,92,908,72,878,2)[40:160:4],6);P.mark([rib(q,9)],1);P.guide([rib(q,1)],7)
    # a tree that grows out over the frame, all curls
    base=(214,640);tr=cr([(208,668),(222,560),(196,440),(214,320),(206,214)],16);P.mass(rib(tr,np.linspace(48,16,len(tr))),0,0);P.mass(rib(tr,np.linspace(34,7,len(tr))),1,0)
    for b,a,L,w,h in(((203,235),-pi/2-.2,270,25,1),((204,300),-pi+.55,250,22,1),((210,330),-.75,270,24,-1),((203,420),-.55,210,19,-1),((198,440),-pi+.5,190,18,1)):
        g=curl(b,a,L,w,h,1.35);P.mass(curl(b,a,L,w+13,h,1.35),0);P.mass(g,1)
    P.mark([rib(tr[int(u*len(tr)):int(v*len(tr))]+A([o,0]),sn(int(v*len(tr))-int(u*len(tr)),4)) for u,v,o in((.05,.5,-7),(.1,.62,3),(.02,.35,10))],0)
    fill(P,P.mask(A([(110,92),(890,92),(890,380),(110,380)])),11,12,16,c=0,big=20,seed=5,air=2.6)
    for sx,h,r in((700,118,52),(790,76,33)):shroom(P,sx,936,h,r,.7,4)
    brush(P,'8')
    shapes('8',[(np.vstack([rect(90,910,70,880),[(90,70)]]),7),(ring(655,235,104),7)]+[(c[4:-4],6) for c,_ in ms]+[(tr,7)]+[(ring(700,812,52,34),5),(ring(790,856,33,22),5)])
WG=[[(506,404),(560,350),(640,318),(690,330),(684,392),(650,456),(590,492),(516,480)],[(506,470),(560,476),(620,520),(626,580),(590,622),(548,612),(520,560)]]
def n29():
    P=Print(29);pm=panel(P,210,790,75,945);f=lambda p,z:A([(500+z*(X-500)*1.1,(Y-470)*1.1+392) for X,Y in p])
    P.put([cr(f(w,z),8,True) for z in(1,-1) for w in WG]+[ell(500,398,23,124)],[ell(*f([(622,392)],z)[0],24) for z in(1,-1)]+[ell(*f([(584,562)],z)[0],14) for z in(1,-1)],gap=6)
    for z in(1,-1):P.put([rib(cr([(500+z*7,284),(500+z*34,226),(500+z*78,198)],8),sn(17,9)+2)],gap=5)
    a=np.linspace(-2.1,2.1,40);P.put([np.vstack([np.c_[286-42*np.cos(a),146+42*np.sin(a)],np.c_[294-34*np.cos(a*.9),146+33*np.sin(a*.9)][::-1]+A([14,0])])],gap=5)
    P.put([cr([(446,905),(446,742),(470,730),(500,740),(530,730),(554,742),(554,905)],1,True)],gap=6);P.put([cr([(500,712),(472,672),(486,634),(500,582),(514,634),(528,672)],8,True)],[ell(500,684,9,18)],gap=6)
    for z in(1,-1):
        for q in curl((500+z*150,900),-pi/2+z*.2,330,34,z,1.2)+[fl((500+z*150,900),-pi/2-z*.35,190,34,z*.5),fl((500+z*160,900),-pi/2+z*.95,150,30,-z*.5)]:P.put([q],gap=5)
    # the ground and one tail of ribbon that leaves the frame
    P.put([cr([(196,900),(330,884),(500,894),(680,882),(830,898),(822,918),(600,912),(400,916),(200,922)],6,True)],gap=5)
    brush(P,'29')
    shapes('29',[(np.vstack([rect(210,790,75,945),[(210,75)]]),7),(A([(500,75),(500,945)]),3)]+[(np.vstack([f(w,z),f(w[:1],z)]),6) for z in(1,-1) for w in WG]+[(ring(286,146,42),6),(A([(446,900),(446,740),(554,740),(554,900)]),6),(ring(500,650,28,64),6),(A([(196,902),(830,902)]),5)])
def n50():
    P=Print(50);c=A([500,455]);P.mass(ell(*c,236,n=120)*1.0,1)
    a=np.linspace(-2.25,2.25,60);C=np.vstack([np.c_[c[0]-22-160*np.cos(a),c[1]-18+160*np.sin(a)],np.c_[c[0]+18-128*np.cos(a*.93),c[1]-18+132*np.sin(a*.93)][::-1]+A([24,0])]);P.put([C],gap=5);m=cv2.erode(P.mask(C),np.ones((int(9*Z),)*2,np.uint8))
    P.mark([fl(c+A([-22,-18])+U(q+.10)*172,q+pi+.75,104,13,-1.05,0,.45) for q in np.linspace(pi-1.95,pi+2.0,27)],1,m)
    for i in range(19):
        q=pi/2+.62+i*(2*pi-1.5)/18;b=c+U(q)*300;P.mass(fl(b,q+1.0,150,42,.8,0,.42),1,4);P.mass(fl(b,q+2.3,82,24,-.75,0,.42),1,4);s_=spine(b,q+1.0,150,.8);P.mark([rib(s_[7:26],sn(19,6))],0)
    # a flower of flames climbs up through the wreath, roots below
    P.mass(rib(cr([(560,905),(552,800),(574,700),(560,610),(574,540)],14),24),0);st=cr([(560,905),(552,800),(574,700),(560,610),(574,540)],14);h=A([574,540])
    ds=P.mask(ell(*c,236));fl_=[fl(h+A([0,16]),-pi/2+q,128-22*abs(q),37,-q*.55,0,.48) for q in(-1.5,1.5,-1.0,1.0,-.5,.5,0)]
    sm=rib(st,12);P.mark([rib(st,20)],1,ds);P.mark([sm],0,ds);P.mark([sm],1,1-ds);P.guide([sm],5)
    for q in fl_:P.mark([q+(q-q.mean(0))*.13],1);P.mark([q],0);P.guide([q],6)
    for q_ in(-1.0,1.0,-.5,.5,0):P.mark([rib(spine(h+A([0,16]),-pi/2+q_,128-22*abs(q_),-q_*.55)[10:25],sn(15,6))],1)
    for z in(1,-1):
        for q in leafy((556,846),-pi/2+z*1.35,230,40,-z,5):P.mass(q,1,4)
    for q in roots((560,893),5,104,15,1.35):P.mass(q,1,3)
    fill(P,P.mask(ell(*c,214)),12,8,13,c=0,big=22,seed=3,air=2.2);fill(P,P.mask(A([(60,760),(940,760),(940,960),(60,960)])),8,13,20,big=22,seed=9,air=3.4);brush(P,'50')
    shapes('50',[(ring(*c,236),7),(ring(*c,300),5),(ring(*c,410),4),(ring(478,437,160),5),(ring(548,437,130),5),(st,6),(ring(574,488,84,78),5),(cr([(340,800),(556,846),(780,800)],8),5),(ring(560,930,96,26),4)])
if __name__=='__main__':
    for k in sys.argv[1:] or ['8','29','50']:globals()['n'+k]()
