from shapely.geometry import LineString
s2=open('bits2.py').read().split('\n',1)[1];exec(s2[:s2.index('names=list(I);N=8')])
N1=len(I);CROP={}
def crop(name,n,x,y,s):I[name]=lambda g:None;CROP[name]=(n,x,y,s)
def man(g,x,y,k=1,c=S,arms=((-16,-6),(16,-6))):
    g.fill(c_(x,y-34*k,9*k),c);g.fill(P([(x-8*k,y-24*k),(x+8*k,y-24*k),(x+10*k,y+4*k),(x-10*k,y+4*k)]),c)
    for a,b in arms:ln(g,[(x,y-20*k),(x+a*k,y+b*k)],5*k,c)
    for d in(-5,5):ln(g,[(x+d*k,y),(x+d*1.6*k,y+30*k)],6*k,c)
def rn_(g,x,y,h,seq,w=5,c=K):
    for i,p in enumerate(seq):
        for q in p:ln(g,[(x+i*h*.62+a*h,y+b*h) for a,b in q],w,c,sm=False)
RU=[[[(0,0),(0,1)],[(0,.3),(.3,.05)],[(0,.6),(.3,.35)]],[[(0,0),(0,1)],[(0,0),(.32,.35),(.32,1)]],[[(0,0),(0,1)],[(0,.25),(.3,.5),(0,.75)]],[[(0,0),(0,1)],[(-.18,.3),(.18,.6)]],[[(0,0),(0,1)],[(0,0),(.28,.25),(0,.5),(.3,1)]],[[(0,0),(0,1)],[(0,0),(-.2,.28)],[(0,0),(.2,.28)]]]
# 1 moon
crop('moonaway',1,.08,.1,.5)
@ic
def monday(g):
    g.fill(P([(32,40),(168,40),(168,180),(32,180)]).union(box(30,40,170,180)));g.fill(box(30,40,170,68),K);g.fill(box(34,44,166,64));[g.fill(box(x,26,x+10,52)) for x in(58,132)];moonx=c_(100,122,40);g.fill(moonx,K);g.fill(c_(100,122,34).difference(c_(116,114,30)))
@ic
def hjuki(g):
    man(g,54,112,1,arms=((22,-16),(-14,-4)));man(g,146,112,1,arms=((-22,-16),(14,-4)));ln(g,[(40,84),(160,84)],6,sm=False);ln(g,[(100,84),(100,100)],3);g.fill(Pg((82,102),(118,102),(112,136),(88,136)));ln(g,[(86,114),(114,114)],3,K);moonc(g,100,44,22);ln(g,[(14,150),(100,143),(186,150)],5)
# 2 fern
crop('koru',2,.02,.64,.34)
@ic
def ferncase(g):
    g.contour(P([(44,168),(44,80),(64,38),(100,24),(136,38),(156,80),(156,168)]),6,S,l=(0,0));g.fill(box(32,166,168,186));g.fill(c_(100,18,8))
    for a in(-2.3,-1.95,-1.57,-1.2,-.85):
        ln(g,[(100,166),(100+82*np.cos(a),166+92*np.sin(a))],3,e=(1,.3))
        for i in range(2,8):
            for s in(1,-1):lf(g,100+i*11*np.cos(a),166+i*12.5*np.sin(a),a+s*1,15-i,3.4,v=False)
@ic
def pixelfern(g):
    x=y=0.;r=np.random.default_rng(4);pts=[]
    for i in range(4200):
        k=r.random()
        if k<.01:x,y=0,.16*y
        elif k<.86:x,y=.85*x+.04*y,-.04*x+.85*y+1.6
        elif k<.93:x,y=.2*x-.26*y,.23*x+.22*y+1.6
        else:x,y=-.15*x+.28*y,.26*x+.24*y+.44
        pts.append((100+x*24,190-y*17.5))
    g.fill(unary_union([box(a-1.1,b-1.1,a+1.1,b+1.1) for a,b in pts[20:]]))
# 3 dagger
@ic
def otzi(g):
    g.fill(Polygon(tf(leafshape(92,24),92,104,-.8)));[ln(g,[(110+i*12,86-i*13),(118+i*12,94-i*11)],2.6,K) for i in range(4)];ln(g,[(98,98),(34,164)],17,sm=False);[ln(g,[(86-i*7,100+i*7),(98-i*7,112+i*7)],3,K,sm=False) for i in range(4)]
    g.fill(Pg((128,190),(188,130),(192,142),(142,192)));[ln(g,[(138+i*10,186-i*10),(146+i*10,190-i*10)],2.4,K,sm=False) for i in range(5)]
@ic
def swordtree(g):
    g.fill(P([(60,190),(76,140),(70,80),(78,10),(126,10),(132,80),(126,140),(142,190)]));[ln(g,[(x,20),(x+3,70),(x-2,130),(x,180)],2.6,K) for x in(84,116)];g.fill(box(94,96,106,150).buffer(5),K);g.fill(Pg((95,96),(105,96),(100,146)));g.fill(box(74,86,126,96).buffer(4),K);g.fill(box(74,86,126,96));g.fill(box(95,52,105,86).buffer(4),K);g.fill(box(95,52,105,86));g.fill(c_(100,46,12),K);g.fill(c_(100,46,8))
    for s in(1,-1):
        for y in(24,54):ln(g,[(100+s*26,y+18),(100+s*58,y),(100+s*84,y+4)],7,e=(1,.2));lf(g,100+s*70,y,-pi/2-.3*s,24,7)
@ic
def swallowdagger(g):
    g.fill(Pg((100,192),(112,170),(110,70),(90,70),(88,170)));ln(g,[(100,80),(100,176)],3,K,sm=False);g.fill(P([(62,60),(100,66),(138,60),(140,72),(100,78),(60,72)]));g.fill(box(94,26,106,60));g.fill(c_(100,20,9))
    q=P([(66,122),(100,108),(140,96),(150,104),(142,116),(108,130),(76,134)]);g.fill(q.buffer(4),K);g.fill(q);w=P([(112,112),(92,96),(56,84),(80,112),(96,120)]);g.fill(w.buffer(3),K);g.fill(w);g.fill(Pg((70,126),(28,120),(58,132),(30,146),(76,136)));g.fill(Pg((148,102),(162,102),(148,109)));g.fill(c_(140,104,2.4),K)
# 4 mushrooms
crop('mushkin',4,.24,.14,.5)
@ic
def flycap(g):
    mush(g,78,104,58,84);
    g.fill(el(152,54,13,20,30));g.fill(c_(162,32,9));g.fill(el(132,38,20,8,20));g.fill(el(168,70,8,20,-10));[ln(g,[(150+d,60+d),(134+d,76+d)],2.4) for d in(-6,2,10)];g.fill(c_(159,30,2),K);g.fill(c_(166,30,2),K)
@ic
def sporewind(g):
    mush(g,100,86,62,70);[ln(g,[(40+i*20,118),(34+i*18-(10 if i<3 else -10),140),(30+i*22-(8 if i<3 else -14),166)],3,e=(1,.2)) for i in range(7) if i!=3]
    for _ in range(40):g.fill(c_(rn.uniform(14,186),rn.uniform(126,190),rn.uniform(1.2,2.6)))
# 5 hamsa
@ic
def eyeboat(g):
    g.fill(P([(10,82),(40,104),(100,114),(160,104),(190,74),(178,134),(140,158),(60,158),(24,134)]));eyeb(g,150,118,.42) if 0 else (g.fill(el(148,120,22,14),K),g.fill(el(148,120,17,10)),g.fill(c_(148,120,7),K));ln(g,[(22,112),(70,128),(118,130)],4,K);[ln(g,[(14,y),(56,y-5),(100,y),(144,y-5),(186,y)],3.4) for y in(172,186)];ln(g,[(92,110),(92,34)],5,sm=False);g.fill(P([(92,34),(124,60),(130,96),(92,100)]))
@ic
def horus(g):
    ln(g,[(24,62),(70,38),(124,40),(178,58)],11);g.fill(P([(26,98),(62,74),(106,70),(150,84),(180,100),(140,112),(96,116),(56,110)]));g.fill(P([(44,98),(70,84),(104,80),(142,92),(158,100),(128,106),(92,108),(62,105)]),K);g.fill(c_(100,94,14));ln(g,[(92,114),(88,140),(74,164)],9,e=(1,.3));t=np.linspace(0,1.6*pi,30);r=np.linspace(24,7,30);ln(g,[(116,112),(134,134),(152,150)]+[(152+22-r[i]*np.cos(t[i])*1,150+r[i]*np.sin(t[i])*1) for i in range(30)],7,e=(1,.5))
crop('handdown',5,.3,.36,.42)
# 6 key
@ic
def cowslip(g):
    ln(g,[(96,192),(98,120),(104,70)],7)
    for a,L in((-2.7,44),(-2.2,34),(-1.2,26),(-.5,40),(.2,52),(-3.1,56)):
        x,y=104+L*np.cos(a),66+L*np.sin(a)*.6;ln(g,[(104,68),(x,y)],3.4);d=1 if x>104 else -1;q=P([(x-7,y),(x+7,y),(x+9+d*3,y+26),(x-9+d*3,y+26)]);g.fill(q.buffer(2),K);g.fill(q);[g.fill(el(x+d*4+e,y+32,6,8)) for e in(-10,0,10)]
    lf(g,96,186,-2.6,70,17);lf(g,96,186,-.5,70,17)
@ic
def antthorn(g):
    ln(g,[(100,190),(100,120)],12,sm=False)
    for s in(1,-1):g.fill(P([(100,124),(100+s*24,96),(100+s*52,50),(100+s*70,18),(100+s*66,64),(100+s*40,116),(100,142)]));
    g.fill(c_(140,76,7),K);
    for x,y,a in((62,150,-20),(150,142,15),(156,96,-60)):[g.fill(af.rotate(el(x+d,y,r,r*.8),a,origin=(x,y))) for d,r in((-13,7),(0,5),(12,8))];[ln(g,[(x+d,y-3),(x+d*1.6,y-14)],2.4) for d in(-5,2,8)];[ln(g,[(x+d,y+3),(x+d*1.6,y+14)],2.4) for d in(-5,2,8)]
@ic
def pinlock(g):
    g.fill(box(56,20,146,112).buffer(3));g.fill(box(30,58,170,84),K);g.fill(box(24,62,176,80));[g.fill(box(x,34,x+7,74),K) for x in(80,98,116)];[g.fill(box(x+1.6,38,x+5.4,72)) for x in(80,98,116)]
    g.fill(box(24,150,176,166).buffer(3));[g.fill(box(x,128,x+7,152)) for x in(120,138,156)];g.fill(c_(38,158,5),K)
# 7 moth
@ic
def cocoon(g):
    q=el(96,84,34,54,18);g.fill(q);[ln(g,[(62,50+i*13),(94,58+i*13),(130,40+i*13)],2.4,K) for i in range(8)];ln(g,[(104,136),(126,160),(80,176),(30,160),(18,186)],3.4);ln(g,[(150,20),(120,34),(96,30)],5);lf(g,150,20,1.2,50,15)
@ic
def mothbat(g):
    b=P([(0,0),(14,-8),(40,-26),(64,-16),(54,-8),(50,4),(36,-2),(26,10),(14,4),(6,16)]);bb=unary_union([b,af.scale(b,-1,1,origin=(0,0)),Pg((-9,-4),(-10,-22),(-3,-13),(3,-13),(10,-22),(9,-4))]);g.fill(af.translate(bb,86,60));g.fill(c_(82,50,2),K);g.fill(c_(90,50,2),K)
    m=both(P([(104,150),(134,130),(146,146),(124,160),(138,176),(108,168)]));g.fill(af.translate(af.scale(m,.8,.8,origin=(100,150)),46,4));g.fill(el(146,154,5,14))
    for r in(24,34,44):t=np.linspace(-2.7,-1.9,8);ln(g,[(142+r*np.cos(a),146+r*np.sin(a)) for a in t],3.4,e=(.3,.3))
crop('witchmoth',7,.06,.2,.44)
# 8 sampler
@ic
def oneline(g):
    t=np.linspace(0,15*2*pi/1.25,1500);r=t/t[-1]*88;x=100+r*np.cos(t);y=100+r*np.sin(t);w=2.0+1.6*(np.exp(-((x-68)**2+(y-82)**2)/190)+np.exp(-((x-132)**2+(y-82)**2)/190)+np.exp(-((x-100)**2/500+(y-138)**2/40)));g.ribs([(np.c_[x,y][i:i+80],w[i:i+80]) for i in range(20,1430,78)],S)
crop('rhino',8,.35,.34,.31)
@ic
def fingerprint(g):
    for i in range(9):
        a,b=8+i*8,10+i*9.5;t=np.linspace(pi*.92,2*pi+pi*.08,40);p=np.c_[100+a*np.cos(t),104+b*np.sin(t)];p=np.r_[[(p[0][0]-2,150+i*3)],p,[(p[-1][0]+2,150+i*3)]];g.ribs([(res(spl(p),3),np.full(len(res(spl(p),3)),4.2))],S)
# 9 feather
crop('dino',9,.3,.3,.44)
@ic
def quill(g):
    p=res(spl([(60,150),(88,100),(130,56),(182,18)]),4);q=Polygon(tf(leafshape(140,22),84,118,-.82));g.fill(q);ln(g,p,4,K);ln(g,[(84,118),(58,154)],6,sm=False);g.fill(P([(28,190),(24,166),(40,156),(40,148),(78,148),(78,156),(94,166),(90,190)]).buffer(2),K);g.fill(P([(28,190),(24,166),(40,156),(40,150),(78,150),(78,156),(94,166),(90,190)]));ln(g,[(110,186),(140,178),(150,188),(186,180)],3.4)
crop('jay',9,.5,.1,.36)
# 10 raven
@ic
def ravensay(g):
    raven(g,-20,14,.82);q=P([(118,22),(184,22),(188,56),(150,66),(132,80),(134,64),(116,54)]);g.fill(q);[g.fill(c_(x,43,5),K) for x in(134,152,170)]
@ic
def elijah(g):
    raven(g,-24,8,.88);g.fill(el(158,58,25,15,-10));[ln(g,[(146+i*10,50-i*2),(150+i*10,62-i*2)],3,K) for i in range(3)];[ln(g,[(120,y),(150,y-4),(190,y)],3.4) for y in(172,184)]
crop('ravenhide',10,.5,.32,.36)
# 11 branch
@ic
def vardtrad(g):
    ln(g,[(70,184),(68,120),(72,80)],16);[g.fill(c_(x,y,r)) for x,y,r in((70,56,38),(40,78,26),(102,76,28))];[ln(g,[(70,110),(70+s*28,78)],4,K,e=(1,.2)) for s in(1,-1)];ln(g,[(70,110),(70,46)],4,K,e=(1,.2));g.fill(Pg((118,140),(152,108),(188,140)));g.fill(box(124,140,182,184));g.fill(box(134,156,146,184),K);g.fill(box(156,150,170,164),K);ln(g,[(10,186),(190,186)],5)
@ic
def oakgall(g):
    ln(g,[(14,40),(70,56),(120,48)],7);lf(g,100,50,-.6,60,18);lf(g,60,54,-1.8,42,14);[g.fill(c_(x,y,r)) for x,y,r in((62,84,22),(104,78,17))];g.fill(c_(68,90,4),K);ln(g,[(62,62),(62,56)],4);g.fill(P([(70,190),(66,150),(84,138),(84,128),(130,128),(130,138),(148,150),(144,190)]));g.fill(P([(80,182),(78,160),(136,160),(134,182)]),K);ln(g,[(120,150),(168,84)],5,sm=False,e=(.4,1.6))
@ic
def ogham(g):
    g.fill(P([(70,188),(64,40),(88,12),(120,16),(138,44),(134,188)]));ln(g,[(100,24),(100,180)],3.4,K,sm=False);y=36
    for n,s in((1,1),(3,-1),(2,1),(5,1),(2,0),(4,-1),(1,0)):
        for i in range(n):ln(g,[(100-(24 if s<1 else 0),y),(100+(24 if s>-1 else 0),y)],3.6,K,sm=False);y+=7
        y+=6
# 12 snake
crop('tongue',12,.08,.12,.34)
@ic
def housesnake(g):
    p=res(spl([(20,170),(60,182),(96,160),(70,130),(40,110),(66,84),(104,92),(122,112)]),4);w=np.interp(np.linspace(0,1,len(p)),[0,.3,1],[3,14,14]);g.ribs([(p,w)],S);n=nrm(p);g.fill(el(128,118,19,12,38));g.fill(c_(128,112,3),K);g.fill(P([(108,142),(184,142),(172,176),(120,176)]));ln(g,[(116,150),(176,150)],4,K);g.fill(Pg((120,70),(154,34),(190,70)));g.fill(box(126,70,184,100));g.fill(box(148,78,162,100),K);ln(g,[(106,96),(120,100)],3.4,K)
@ic
def thorfish(g):
    g.fill(P([(18,70),(50,82),(120,82),(150,66),(136,104),(40,104)]));man(g,82,62,.8,arms=((26,-18),(18,-32)));ln(g,[(103,47),(122,60),(122,122)],3);g.fill(box(92,22,110,34));ln(g,[(98,36),(96,30)],4);p=res(spl([(10,170),(40,140),(72,170),(104,190),(140,168),(136,140)]),4);w=np.interp(np.linspace(0,1,len(p)),[0,.3,1],[3,15,17]);g.ribs([(p,w)],S);g.fill(P([(120,142),(118,118),(130,128),(144,116),(154,140),(140,154)]));g.fill(c_(140,136,3),K);[ln(g,[(150,y),(170,y-4),(192,y)],3.4) for y in(100,112)];ln(g,[(8,112),(26,108)],3.4);g.fill(c_(80,106,5))
# 13 fox
crop('scarf',13,.3,.16,.46)
@ic
def inari(g):
    foxf(g,100,82,.98);g.fill(c_(100,146,1),K);rg(g,60,152,14,7);ln(g,[(74,152),(158,152)],7,sm=False);[ln(g,[(x,152),(x,170)],7,sm=False) for x in(140,154)]
@ic
def vulpecula(g):
    pts=[(26,120),(60,96),(100,104),(140,72),(176,84)];[ln(g,[pts[i],pts[i+1]],2.4,sm=False) for i in range(4)];stars(g,[(*p,16) for p in pts]);foxf(g,60,44,.36) if 0 else None;stars(g,[(40,40,8),(150,30,9),(120,150,8)]);foxf(g,100,160,.44);
# 14 beetle
crop('bull',14,.26,.05,.46)
@ic
def stagbolt(g):
    g.fill(P([(76,96),(104,96),(122,130),(110,176),(90,186),(70,176),(58,130)]));ln(g,[(90,104),(90,180)],3.4,K,sm=False);g.fill(P([(70,72),(110,72),(116,94),(64,94)]))
    for s in(1,-1):
        ln(g,[(90+s*12,74),(90+s*34,54),(90+s*30,26),(90+s*14,16)],8,e=(1,.4));ln(g,[(90+s*32,44),(90+s*16,38)],5,e=(1,.2));[ln(g,[(90+s*28,y),(90+s*50,y-10),(90+s*60,y+14)],4.4,e=(1,.4)) for y in(108,134,160)]
    g.fill(Pg((176,14),(146,64),(164,64),(148,112),(188,52),(168,52),(188,14)))
@ic
def glowbeetle(g):
    for x,y,a in((60,60,20),(140,90,-24),(76,146,8)):
        ray(g,x,y+14,17,32,12,2.4);g.fill(af.rotate(el(x,y-8,9,15),a,origin=(x,y)));g.fill(af.rotate(el(x,y+13,11,12),a,origin=(x,y)));ln(g,[(x,y-20),(x,y+2)],2.4,K,sm=False)
    [ln(g,[(x,194),(x+4,170),(x+12,154)],3.4,e=(1,.1)) for x in(16,34,120,140,162,178)]
# 15 window
@ic
def advent(g):
    g.fill(P([(20,168),(100,164),(180,168),(180,186),(20,186)]))
    for i in range(7):
        x=34+i*22;h=[22,40,58,74,58,40,22][i];ln(g,[(x,166),(x,166-h)],5,sm=False);g.fill(box(x-5,150-h,x+5,168-h));flame(g,x,148-h,24)
    ln(g,[(34,146),(66,112),(100,96),(134,112),(166,146)],4)
crop('cateye',15,.5,.38,.34)
@ic
def andromeda(g):
    r=np.random.default_rng(8);T=lambda x,y:(100+(x*.94-y*.34*.42),100+(x*.34*-1*.9+y*.42))
    for s in(0,pi):
        for i in range(210):
            t=r.uniform(.4,4.4);q=16+t*15+r.normal(0,4.5);g.fill(c_(*T(q*np.cos(t+s),q*np.sin(t+s)),r.uniform(.8,2.7)))
    g.fill(af.rotate(el(100,100,24,13),-18,origin=(100,100)));stars(g,[(30,34,11),(172,164,11),(160,30,8)])
# 16 leaf
@ic
def goldenangle(g):
    for i in range(4,120):a=i*2.39996;r=7.8*i**.5;g.fill(c_(100+r*np.cos(a),100+r*np.sin(a),1.6+i*.026))
@ic
def leafbug(g):
    q=P([(100,40),(136,62),(146,104),(126,150),(100,176),(74,150),(54,104),(64,62)]);
    for s in(1,-1):
        for y,d in((62,-26),(96,0),(132,24)):ln(g,[(100+s*30,y),(100+s*64,y+d*.6),(100+s*84,y+d+12)],5);lf(g,100+s*52,y+d*.3,(0 if s>0 else pi)+d*.012*s,34,9)
    g.fill(q.buffer(3),K);g.fill(q);ln(g,[(100,46),(100,172)],4,K);[ln(g,[(100,y+12),(100+s*30,y-4)],3,K,e=(1,.2)) for y in(70,96,122) for s in(1,-1)];g.fill(c_(100,34,13));[ln(g,[(100+s*5,24),(100+s*22,8)],3) for s in(1,-1)];g.fill(c_(94,32,2.4),K);g.fill(c_(106,32,2.4),K)
@ic
def greenman(g):
    for a in np.linspace(0,2*pi,17)[:-1]:lf(g,100+44*np.cos(a),98+52*np.sin(a),a,44,15)
    q=P([(100,42),(138,60),(144,100),(126,140),(100,154),(74,140),(56,100),(62,60)]);g.fill(q.buffer(4),K);g.fill(q);g.fill(both(el(118,86,9,6)),K);g.fill(Pg((100,92),(108,114),(92,114)),K);g.fill(el(100,130,15,7),K);[lf(g,100+s*10,130,(.35 if s>0 else pi-.35),52,11) for s in(1,-1)];[ln(g,[(100+s*8,74),(100+s*28,72)],4,K) for s in(1,-1)]
# 17 crow
@ic
def hooktool(g):raven(g,-30,4,.84);ln(g,[(122,54),(182,70),(186,82),(176,86)],5);ln(g,[(150,104),(150,186)],20,sm=False);g.fill(c_(150,134,9),K);g.fill(el(150,136,4,7))
@ic
def nutcar(g):
    rg(g,64,116,46,18);rg(g,64,116,16,6);[ln(g,[(64+18*np.cos(a),116+18*np.sin(a)),(64+38*np.cos(a),116+38*np.sin(a))],4,sm=False) for a in np.arange(0,6.2,pi/3)];g.fill(c_(140,150,16));ln(g,[(140,134),(136,150),(143,166)],3.4,K);raven(g,48,-54,.5,-1);ln(g,[(8,172),(192,172)],6);[ln(g,[(x,184),(x+24,184)],4,sm=False) for x in(20,70,120,164)]
@ic
def magpies(g):
    ln(g,[(8,140),(192,132)],6)
    for x,f in((-52,1),(4,1),(56,-1)):raven(g,x,8,.46,f);ln(g,[(100+x-f*18,122),(100+x-f*34,168)],8,e=(1,.5))
# 18 forest
@ic
def onfim(g):
    g.fill(P([(12,34),(60,26),(140,34),(188,28),(190,170),(130,176),(60,168),(14,174)]));z=lambda p,w=5:ln(g,p,w,K);z([(40,108),(120,104)],7);[z([(x,108),(x-4+i%2*8,146)]) for i,x in enumerate((46,58,104,116))];z([(120,104),(140,82),(156,88)],6);z([(40,108),(26,124)]);z([(82,104),(82,74)],6);rg(g,82,62,11,4,K);z([(82,84),(110,70),(150,62)]);z([(82,84),(62,74)]);[z([(62,74),(54,66+i*6)],3) for i in range(3)];[z([(20,y),(28,y)],3) for y in(50,80,150)]
crop('myrk',18,.06,.05,.42)
@ic
def seventy(g):
    for i in range(10):
        x,y=34+(i%5)*33,92+(i//5)*88
        if i<7:tree(g,x,y,72,17,5)
        else:ln(g,[(x-11,y),(x+11,y)],4);g.fill(c_(x,y-12,3))
# 19 candle
@ic
def candleclock(g):
    g.fill(box(76,54,124,184));flame(g,100,50,40);[ln(g,[(76,y),(124,y)],3.6,K,sm=False) for y in(76,98,120,142,164)];[ln(g,[(132,y),(150,y)],4,sm=False) for y in(54,76,98,120,142,164)];ln(g,[(54,188),(146,188)],7,sm=False)
@ic
def mothlight(g):
    g.fill(box(88,128,112,190));flame(g,100,124,46);ray(g,100,102,40,56,16,2.4)
    for x,y,a in((38,56,40),(162,60,-40),(30,140,80)):m=unary_union([Pg((x,y-4),(x+22,y-16),(x+20,y+4),(x,y+6)),Pg((x,y-4),(x-22,y-16),(x-20,y+4),(x,y+6)),el(x,y,4,13)]);g.fill(af.rotate(m,a,origin=(x,y)))
crop('candela',19,.3,.16,.4)
# 20 poison
@ic
def ladyeye(g):
    eyeb(g,100,96,1.35);g.fill(c_(100,96,26),K);g.fill(c_(108,88,6));[ln(g,[(100+d,52+abs(d)*.18),(100+d*1.25,32+abs(d)*.2)],4,e=(1,.2)) for d in(-50,-30,-10,10,30,50)];ln(g,[(30,176),(100,168),(170,176)],4);[g.fill(c_(x,y,10)) for x,y in((60,160),(100,154),(140,160))];[ln(g,[(x-4,y-4),(x,y-7)],2.4,K) for x,y in((60,160),(100,154),(140,160))]
@ic
def poisongate(g):
    for s in(1,-1):
        [ln(g,[(100+s*x,184),(100+s*x,40+x*.5)],6,sm=False) for x in(8,30,52,74)];[ln(g,[(100+s*4,y),(100+s*80,y)],6,sm=False) for y in(96,170)];[g.fill(Pg((100+s*x-6,44+x*.5),(100+s*x,24+x*.5),(100+s*x+6,44+x*.5))) for x in(8,30,52,74)]
    q=P([(100,84),(126,94),(130,118),(116,136),(84,136),(70,118),(74,94)]);g.fill(q.buffer(6),K);g.fill(q);g.fill(both(c_(112,112,7)),K);g.fill(Pg((100,118),(105,127),(95,127)),K);[ln(g,[(x,130),(x,136)],2.4,K,sm=False) for x in(92,100,108)]
@ic
def mandrake(g):
    [lf(g,100,52,a,50,12) for a in(-2.7,-2.2,-1.57,-.95,-.45)];g.fill(P([(82,54),(118,54),(126,84),(120,116),(80,116),(74,84)]));[ln(g,p,11,e=(1.2,.15)) for p in([(90,110),(78,146),(64,190)],[(110,110),(120,148),(140,188)],[(80,80),(48,96),(30,128)],[(120,80),(152,92),(172,122)])];g.fill(both(c_(109,76,4)),K);g.fill(el(100,94,8,11),K)
# 21 skull
crop('memento',21,.28,.34,.44)
@ic
def skal(g):
    g.fill(P([(18,86),(182,86),(170,132),(134,164),(66,164),(30,132)]));g.fill(el(100,86,82,16));g.fill(el(100,86,70,10),K);g.fill(box(70,160,130,178));[ln(g,[(40+i*20,122),(50+i*20,112),(60+i*20,122)],3.4,K,sm=False) for i in range(6)];[ln(g,[(x,64),(x-6,50),(x+6,38),(x,22)],4,e=(.3,.3)) for x in(76,100,124)]
@ic
def drinkhorn(g):
    p=res(spl([(158,44),(142,96),(100,136),(48,146),(20,128)]),4);w=np.linspace(54,5,len(p));g.ribs([(p,w)],S);g.fill(el(160,42,30,10,-8));g.fill(el(160,42,23,6,-8),K);n=nrm(p)
    for i in(8,11,24,27):g.ribs([(np.array([p[i]+n[i]*w[i]*.5,p[i]-n[i]*w[i]*.5]),np.full(2,3.4))],K)
    g.fill(c_(18,126,7))
# 22 twist
crop('ropefibre',22,.1,.1,.36)
@ic
def cord(g):
    for i in range(9):g.fill(af.rotate(el(28+i*18,150-i*13,20,10),36,origin=(28+i*18,150-i*13)).buffer(2),K);g.fill(af.rotate(el(28+i*18,150-i*13,20,10),36,origin=(28+i*18,150-i*13)))
    [ln(g,[(20,158),(8,172-i*8)],2.6,e=(1,.2)) for i in range(3)];g.fill(P([(120,190),(112,160),(140,136),(172,150),(180,184)]));[ln(g,p,2.6,K) for p in([(140,140),(146,186)],[(116,166),(146,168),(176,162)])]
@ic
def trojaborg(g):
    # seven ring labyrinth, laid in stones
    pts=[]
    for r in range(14,92,11):
        for a in np.arange(pi/2+.32+(.0),pi/2+2*pi-.32,8.6/r):pts.append((100+r*np.cos(a),94+r*.98*np.sin(a)))
    for y in range(94,188,9):pts.append((100,y))
    for x in(-1,1):
        for r in(25,47,69):pts.append((100+x*14,94+r))
    [g.fill(el(x,y,4.3,3.5,(x*7)%90)) for x,y in pts]
# 23 rings
@ic
def oathring(g):
    rg(g,100,84,46,15);[ln(g,[(100+40*np.cos(a),84+40*np.sin(a)),(100+52*np.cos(a+.2),84+52*np.sin(a+.2))],3,K) for a in np.arange(0,6.2,.3)];g.fill(P([(14,150),(60,136),(86,118),(96,130),(84,146),(120,150),(120,164),(80,176),(40,182),(14,184)]).buffer(3),K);g.fill(P([(14,150),(60,136),(86,118),(96,130),(84,146),(120,150),(120,164),(80,176),(40,182),(14,184)]));[ln(g,[(88,y),(118,y-1)],2.6,K) for y in(157,166)]
@ic
def benzene(g):
    h=[(100+62*np.cos(a),100+62*np.sin(a)) for a in np.arange(pi/6,6.4,pi/3)];[ln(g,[h[i],h[(i+1)%6]],8,sm=False) for i in range(6)];[ln(g,[(100+(h[i][0]-100)*.76,100+(h[i][1]-100)*.76),(100+(h[i+1][0]-100)*.76,100+(h[i+1][1]-100)*.76)],4,sm=False) for i in(0,2,4)];[ln(g,[p,(100+(p[0]-100)*1.4,100+(p[1]-100)*1.4)],5,sm=False) for p in h];q=el(100,38,19,11,20);g.fill(q.buffer(4),K);g.fill(q);g.fill(c_(106,35,3),K)
@ic
def andvari(g):
    q=P([(14,110),(50,86),(110,82),(150,96),(186,76),(178,108),(188,138),(150,120),(110,134),(50,130)]);g.fill(q);g.fill(c_(40,102,5),K);ln(g,[(16,112),(42,116)],3,K);[ln(g,[(70+i*16,94),(64+i*16,107),(70+i*16,120)],3,K) for i in range(5)];rg(g,54,46,17,7);ray(g,54,46,26,36,10,2.6);[ln(g,[(14,y),(56,y-5),(100,y),(144,y-5),(186,y)],3.4) for y in(164,180)]
# 24 ribbon beast
@ic
def prow(g):
    p=res(spl([(40,190),(70,150),(104,110),(112,66),(84,40),(56,52)]),4);w=np.linspace(44,17,len(p));g.ribs([(p,w)],S);n=nrm(p);[ln(g,[p[i]+n[i]*w[i]*.3,p[i]-n[i]*w[i]*.3],3,K,sm=False) for i in range(3,len(p)-8,5)];g.fill(P([(72,34),(48,34),(16,50),(18,58),(42,58),(20,70),(26,78),(60,70),(80,58)]));g.fill(c_(52,46,4),K);ln(g,[(74,34),(92,14)],7,e=(1,.1));[ln(g,[(108+i*4,60+i*18),(134+i*2,52+i*20)],6,e=(1,.1)) for i in range(3)];[ln(g,[(110,y),(150,y-5),(190,y)],3.4) for y in(170,184)]
@ic
def wanted(g):
    g.fill(P([(30,20),(100,14),(170,22),(174,180),(100,186),(28,178)]));g.fill(box(46,40,154,130),K);p=res(spl([(58,120),(76,92),(100,112),(122,92),(108,66)]),4);w=np.linspace(3,14,len(p));g.ribs([(p,w)],S);g.fill(el(98,62,17,9,14));g.fill(c_(92,59,2.6),K);[ln(g,[(114+i*3,66+i*9),(130+i*2,60+i*10)],3.4,e=(1,.1)) for i in range(3)];[ln(g,[(52+d,y),(148-d,y)],5,K,sm=False) for y,d in((146,0),(160,16))];g.fill(c_(100,28,4),K)
@ic
def chisel(g):
    g.fill(Pg((20,150),(180,150),(184,190),(16,190)));rn_(g,34,158,24,RU[:4],4);ln(g,[(120,150),(142,88)],13,sm=False);ln(g,[(142,88),(150,66)],17,sm=False);g.fill(af.rotate(box(128,20,190,54),24,origin=(158,38)));ln(g,[(140,30),(70,14)],9,sm=False);[ln(g,[(112,146),(98-i*8,136+i*8)],3,e=(1,.1)) for i in range(3)]
# 25 runes
crop('futhark',25,.16,.62,.3)
@ic
def grain(g):
    g.fill(box(8,60,192,140));[ln(g,[(10,y),(60,y+3),(120,y-3),(190,y+2)],2,K) for y in(72,86,100,114,128)];rn_(g,34,70,58,[RU[0],RU[2],RU[4],RU[5]],7);g.fill(P([(8,60),(0,100),(8,140)]))
@ic
def rok(g):
    g.fill(P([(48,190),(40,60),(70,16),(130,10),(160,48),(154,190)]))
    for r in range(6):
        ln(g,[(48,46+r*25),(152,46+r*25)],2,K,sm=False)
        for i in range(8):[ln(g,[(56+i*12.4+a*16,50+r*25+b*17) for a,b in q],2.4,K,sm=False) for q in RU[(i*5+r*3)%6]]
# 26 two ravens
@ic
def ravencoin(g):
    g.fill(c_(100,100,86));[g.fill(c_(100+76*np.cos(a),100+76*np.sin(a),3),K) for a in np.arange(0,6.2,.21)];g.fill(c_(100,100,62),K);w=P([(100,62),(116,78),(150,84),(146,100),(120,112),(112,136),(122,150),(78,150),(88,136),(80,112),(54,100),(50,84),(84,78)]);g.fill(w);[ln(g,[(100+s*(24+i*8),88+i),(100+s*(18+i*8),104-i*2)],2.6,K) for i in range(3) for s in(1,-1)];g.fill(Pg((100,58),(118,56),(104,70)));g.fill(c_(101,66,2.4),K)
crop('unkind',26,.12,.24,.42)
@ic
def slide(g):
    g.fill(Pg((6,70),(194,170),(194,194),(6,194)));q=P([(38,150),(62,104),(92,76),(104,58),(124,50),(140,58),(166,68),(142,74),(136,96),(120,124),(92,138),(70,146),(52,172)]);q=af.translate(af.scale(q,.6,.6,origin=(100,100)),6,-8);q=af.rotate(q,120,origin=(106,92));g.fill(q);[ln(g,[(20+i*12,52+i*8),(44+i*12,65+i*8)],3.4,e=(.2,1)) for i in range(3)];[g.fill(c_(x,y,r)) for x,y,r in((150,120,5),(164,112,3),(160,130,4),(176,124,3))];moonc(g,160,40,20)
# 27 tree
@ic
def urdwell(g):
    g.fill(P([(40,120),(160,120),(152,180),(48,180)]));g.fill(el(100,120,60,14));g.fill(el(100,120,50,9),K);[ln(g,[(44,y),(156,y)],3,K,sm=False) for y in(144,162)];[ln(g,[(x,y),(x,y+18)],3,K,sm=False) for x,y in((74,126),(112,126),(92,144),(136,144),(70,162),(118,162))];[ln(g,p,9,e=(1,.3)) for p in([(100,10),(90,50),(60,80),(20,120)],[(108,10),(118,50),(150,76),(184,116)],[(104,10),(102,60),(100,112)])];[g.fill(P([(x,y-9),(x+5,y),(x,y+5),(x-5,y)])) for x,y in((78,96),(124,98),(136,84))]
crop('templetree',27,.27,.04,.46)
@ic
def bristlecone(g):
    ln(g,[(84,190),(76,140),(110,104),(92,64),(116,24)],22,e=(1.5,.3));[ln(g,p,9,e=(1,.15)) for p in([(104,106),(150,90),(170,54)],[(96,72),(56,56),(40,24)],[(82,140),(40,124),(20,96)])];[ln(g,[(80+d,184),(74+d,142),(104+d,106),(90+d,70)],2.4,K) for d in(-5,2,8)];[[ln(g,[(x,y),(x+15*np.cos(a),y+15*np.sin(a))],3.4,e=(1,.2)) for a in np.arange(0,6.2,.7)] for x,y in((170,50),(148,74))];ln(g,[(20,190),(180,190)],5)
# 28 wolf
@ic
def wolfwarrior(g):
    wolf(g,-46,.5,-18);g.fill(P([(66,82),(98,82),(108,130),(104,150),(60,150),(56,130)]));[ln(g,[(82+d,146),(82+d*1.5,190)],11,sm=False) for d in(-12,12)];ln(g,[(98,96),(138,108)],9);ln(g,[(140,20),(140,190)],5,sm=False);g.fill(Pg((140,4),(150,30),(140,42),(130,30)));ln(g,[(64,96),(36,120)],9);g.fill(Pg((24,72),(33,72),(36,132),(28,140)));[ln(g,[(62,y),(102,y-3)],3,K) for y in(112,128)]
crop('wolfpack',28,.2,.34,.5)
@ic
def vidar(g):
    q=P([(30,30),(86,26),(92,92),(130,116),(176,128),(182,158),(24,158)]);g.fill(q);g.fill(box(20,158,186,176));[ln(g,[(24+i*13,166),(31+i*13,166)],3,K,sm=False) for i in range(12)];[ln(g,p,3,K) for p in([(34,64),(88,60)],[(30,108),(98,98)],[(110,106),(98,156)],[(60,32),(58,156)])];[ln(g,[(80,44+i*14),(100,40+i*15)],3.4) for i in range(4)]
# 29 thumbnails
@ic
def fourhands(g):
    ln(g,[(30,22),(48,110)],7,sm=False);g.fill(Pg((44,108),(54,106),(56,138)));ln(g,[(80,22),(80,80)],15,sm=False);ln(g,[(80,80),(80,138)],7,sm=False);g.fill(c_(132,70,34));[ln(g,[(132-28*np.cos(a),70-28*np.sin(a)),(132+28*np.cos(a),70+28*np.sin(a))],2,K,sm=False) for a in(.3,1.35,2.4)];g.fill(box(24,154,176,190));g.fill(P([(120,182),(130,162),(150,160),(160,176)]),K);moonc(g,60,172,12) if 0 else g.fill(c_(58,172,10),K)
@ic
def nautilus(g):
    t=np.linspace(0,5.2*pi,240);r=78*np.exp(-t*.17);p=np.c_[104+r*np.cos(t),98-r*np.sin(t)];w=np.clip(r*.62,2,50);g.ribs([(p,w*.94)],S);n=nrm(p);[ln(g,[p[i]-n[i]*w[i]*.46,p[i]+n[i]*w[i]*.1,p[i+4]+n[i+4]*w[i+4]*.46],2.6,K) for i in range(30,190,10)]
@ic
def iceman(g):
    g.fill(P([(66,10),(132,10),(126,70),(134,120),(122,190),(80,190),(74,130),(60,70)]));[ln(g,[(82,y),(82+30,y)],4,K,sm=False) for y in(40,50,60,70)];ln(g,[(96,96),(96,122)],5,K,sm=False);ln(g,[(83,109),(109,109)],5,K,sm=False);[ln(g,[(90+i*8,144),(90+i*8,168)],4,K,sm=False) for i in range(3)]
# 30 drawing
crop('scythian',24,.1,.08,.42)
@ic
def pinecone(g):
    for r in range(8,-1,-1):
        y=36+r*17;n=[1,2,3,4,4,4,3,2,1][r]
        for i in range(n):x=100+(i-(n-1)/2)*30;q=P([(x-17,y-6),(x,y-14),(x+17,y-6),(x+11,y+14),(x,y+22),(x-11,y+14)]);g.fill(q.buffer(2.4),K);g.fill(q);ln(g,[(x-5,y+8),(x,y+12),(x+5,y+8)],2.4,K)
    ln(g,[(100,24),(100,8)],7);[ln(g,[(100,14),(100+s*d,4+i*7)],3,e=(1,.2)) for s in(1,-1) for i,d in enumerate((60,70,62))]
@ic
def kells(g):
    g.fill(P([(8,44),(52,34),(98,46),(98,172),(52,160),(8,170)]));g.fill(P([(192,44),(148,34),(102,46),(102,172),(148,160),(192,170)]));[ln(g,[(20,y),(52,y-5),(86,y)],3,K) for y in(66,82,98,114,130,146)];x=np.linspace(116,180,40);[ln(g,np.c_[x,100+s*22*np.sin((x-116)/64*3*pi)],4,K) for s in(1,-1)];[ln(g,[(116,y),(148,y-6),(180,y)],3,K) for y in(66,140)]
# 31 mirror
@ic
def ambulance(g):
    g.fill(P([(20,150),(20,56),(180,56),(180,150)]).union(box(20,54,180,150)));g.fill(box(34,66,166,96),K);L={'R':[[(0,0),(0,1)],[(0,0),(.5,.1),(.5,.4),(0,.5)],[(.2,.5),(.55,1)]],'E':[[(.5,0),(0,0),(0,1),(.5,1)],[(0,.5),(.4,.5)]],'D':[[(0,0),(0,1),(.4,.85),(.4,.15),(0,0)]]};
    for i,c in enumerate('RED'):[ln(g,[(138-i*34-a*26,70+b*22) for a,b in q],3.6,S,sm=False) for q in L[c]]
    g.fill(box(24,112,60,128),K);g.fill(box(140,112,176,128),K);[g.fill(c_(x,120,5)) for x in(42,158)];ln(g,[(74,120),(126,120)],5,K,sm=False);[g.fill(box(x,150,x+24,176)) for x in(32,144)];g.fill(P([(86,54),(88,40),(112,40),(114,54)]));ray(g,100,40,16,32,9,3,-2.9,-.24)
@ic
def reduction(g):
    for i,x in enumerate((14,74,134)):
        g.fill(box(x,60,x+52,130));q=[None,box(x+4,64,x+48,84),unary_union([box(x+4,64,x+48,96),box(x+4,96,x+16,126),box(x+36,96,x+48,126)])][i]
        if q is not None:g.fill(q,K)
        if i==0:pass
        if i>0:g.fill(c_(x+26,76,7))
    [ln(g,[(x,152),(x+16,152)],4) for x in(62,122)];[g.fill(Pg((x+16,145),(x+28,152),(x+16,159))) for x in(62,122)];ln(g,[(40,40),(100,30),(160,40)],3)
@ic
def cavehand(g):
    h=unary_union([P([(74,184),(66,140),(66,108),(100,98),(134,110),(130,150),(122,184)])]+[LineString([(x,112),(x2,y)]).buffer(8.5) for x,x2,y in((76,62,54),(92,90,36),(108,114,36),(124,138,54))]+[LineString([(70,142),(36,110)]).buffer(9)]);r=np.random.default_rng(5);dots=[]
    for _ in range(5200):
        a,q=r.uniform(0,2*pi),r.random()**.5;x,y=97+92*q*np.cos(a),106+92*q*np.sin(a);pt=Point(x,y);R=r.uniform(.9,2.5)
        if 5<x<195 and 5<y<195 and h.distance(pt)>R*.6 and r.random()>(q-.55)*1.7:dots.append(pt.buffer(R,quad_segs=3))
    g.fill(unary_union(dots))
names=list(I);N=8;rows=-(-len(names)//N);out=[]
for k in names:
    g=G()
    try:I[k](g)
    except Exception as e:print('FAIL',k,repr(e))
    out.append(''.join(g.o))
z=176;blob='M8 14Q60 6 104 10T192 9Q196 60 191 104T193 191Q140 195 98 191T9 192Q5 140 9 98T8 14Z'
import base64
def art(k):
    if k not in CROP:return ''
    n,x,y,s=CROP[k];im=Image.open(f'../art/{n}c.webp').convert('RGB');W=im.width;im=im.crop((int(x*W),int(y*W),int((x+s)*W),int((y+s)*W))).resize((400,400),Image.LANCZOS);b=io.BytesIO();im.save(b,'PNG');return f'<clipPath id="c{k}"><path d="{blob}"/></clipPath><image clip-path="url(#c{k})" width="200" height="200" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*200} {rows*200}" width="{N*z}" height="{rows*z}">'+''.join(f'<g transform="translate({i%N*200} {i//N*200})"><rect width="200" height="200" fill="{S}"/><path d="{blob}" fill="{K}"/>{art(names[i])}<g transform="translate(9 9) scale(.91)">{o}</g></g>' for i,o in enumerate(out))+'</svg>'
from playwright.sync_api import sync_playwright as PW
with PW() as p:
    b=p.chromium.launch();q=b.new_page(viewport={'width':N*z,'height':rows*z});q.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);q.wait_for_timeout(500);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
OUT='../art/bits3.webp';im.save(OUT,quality=80,method=6)
r0=N1//8
for j in range(3):im.crop((0,(r0+j*4)*z,N*z,min(rows,r0+j*4+4)*z)).save(f'/tmp/d{j}.png')
import json;json.dump(names,open('bits3.json','w'));print(N1,len(names),rows,os.path.getsize(OUT))
