import os,io;os.makedirs('art',exist_ok=True)
src=open('art.py').read();exec(src[:src.index('def moon():')])
from PIL import Image
rn=np.random.default_rng(3)
# every icon is drawn on a 200 x 200 black block, light on dark
c_=lambda x,y,r:Point(x,y).buffer(r,quad_segs=20)
Pg=lambda *p:Polygon(p).buffer(0)
fl2=lambda q:af.scale(q,-1,1,origin=(100,0))
both=lambda q:unary_union([q,fl2(q)])
def ln(g,p,w=4,c=S,sm=True,e=(1,1)):g.ink([tuple(map(float,z)) for z in p],w,c,ends=e,sm=sm)
def lf(g,x,y,a,L,W,c=S,v=True):
    g.fill(Polygon(tf(leafshape(L,W),x,y,a)),c)
    if v:g.ribs([(tf(np.c_[np.linspace(3,L*.85,8),np.zeros(8)],x,y,a),np.linspace(2.6,.8,8))],K if c==S else S)
def ray(g,x,y,a,b,n,w=3,a0=0,a1=2*pi):
    for t in np.linspace(a0,a1,n,endpoint=a1-a0<6):ln(g,[(x+a*np.cos(t),y+a*np.sin(t)),(x+b*np.cos(t),y+b*np.sin(t))],w,sm=False,e=(1,.2))
def moonc(g,x,y,r,k=.42):g.fill(c_(x,y,r).difference(c_(x+r*k,y-r*.12,r*.84)))
def stars(g,L):
    for x,y,r in L:star(g,x,y,r)
def raven(g,x=0,y=0,s=1,f=1):
    b=P([(38,150),(62,104),(92,76),(104,58),(124,50),(140,58),(166,68),(142,74),(136,96),(120,124),(92,138),(70,146),(52,172)])
    b=af.translate(af.scale(b,f*s,s,origin=(100,100)),x,y);g.fill(b)
    q=lambda p:[((a-100)*f*s+100+x,(d-100)*s+100+y) for a,d in p]
    for d in range(4):ln(g,q([(66+d*9,140-d*5),(90+d*6,116-d*5),(112+d*3,84-d*2)]),3*s,K,e=(.2,1))
    z=q([(127,62)])[0];g.fill(c_(*z,4*s),K)
    for d in(94,108):ln(g,q([(d,134),(d+2,160)]),3.5*s)
def wolf(g,y=0,s=1,x=0):
    h=Pg((100,176),(78,150),(52,128),(34,96),(42,24),(74,62),(100,58),(126,62),(158,24),(166,96),(148,128),(122,150))
    T=lambda q:af.translate(af.scale(q,s,s,origin=(100,100)),x,y);g.fill(T(h))
    g.fill(T(both(Pg((50,44),(66,66),(50,82)))),K);g.fill(T(both(Pg((62,96),(88,106),(72,110)))),K);g.fill(T(Pg((88,150),(112,150),(100,164))),K)
    g.fill(T(both(Pg((48,112),(76,122),(92,146),(70,134)))),K)
    for a in(0,1):
        for i in range(4):
            p=[(100+(1 if a else -1)*(6+i*7),70+i*3),(100+(1 if a else -1)*(4+i*5),94+i*2)];ln(g,[((u-100)*s+100+x,(v-100)*s+100+y) for u,v in p],2.4*s,K,sm=False,e=(1,.2))
def mush(g,x,y,w,h):
    g.fill(P([(x-w*.18,y),(x-w*.24,y+h),(x+w*.24,y+h),(x+w*.18,y)]));cp=P([(x-w,y+4),(x-w*.7,y-h*.55),(x,y-h*.9),(x+w*.7,y-h*.55),(x+w,y+4),(x,y+10)]);g.fill(cp.buffer(2),K);g.fill(cp)
    for a,b,r in((-.4,.35,.13),(.3,.5,.12),(0,.15,.1),(.65,.12,.08)):g.fill(c_(x+a*w,y-b*h,r*w),K)
def tree(g,x,y,h,w,n=6):
    ln(g,[(x,y),(x,y-h)],5,sm=False)
    for i in range(n):
        v=y-h*.12-i*h*.8/n;ww=w*(1-i/(n+.6))
        for s in(1,-1):ln(g,[(x,v-10),(x+s*ww*.5,v-3),(x+s*ww,v+6)],6,e=(1,.1))
def rune(g,x,y,h,segs,w=9):
    for p in segs:ln(g,[(x+a*h,y+b*h) for a,b in p],w,sm=False,e=(1,1))
def eyeb(g,x,y,k):
    q=P([(x-60*k,y),(x-30*k,y-24*k),(x,y-32*k),(x+30*k,y-24*k),(x+60*k,y),(x+30*k,y+24*k),(x,y+32*k),(x-30*k,y+24*k)]);g.fill(q);g.fill(c_(x,y,22*k),K);g.fill(c_(x,y,15*k));g.fill(c_(x,y,9*k),K)
def flame(g,x,y,h):
    g.fill(P([(x,y-h),(x+h*.24,y-h*.45),(x+h*.2,y-h*.1),(x,y),(x-h*.2,y-h*.1),(x-h*.24,y-h*.45)]));g.fill(P([(x,y-h*.5),(x+h*.09,y-h*.2),(x,y-h*.06),(x-h*.09,y-h*.2)]),K)
I={}
def ic(f):I[f.__name__]=f;return f
@ic
def wolfmoon(g):moonc(g,138,58,36);wolf(g,24,.74,-20)
@ic
def phases(g):
    for i,k in enumerate((.35,.9,3,.9,.35)):
        x=26+i*37;q=c_(x,100,16);m=q if k==3 else q.difference(c_(x+(1 if i<2 else -1)*16*k,100,15.5));g.fill(m)
    ln(g,[(20,132),(100,142),(180,132)],3);ln(g,[(20,68),(100,58),(180,68)],3)
@ic
def earthshine(g):
    q=c_(100,100,62);g.eng(q,par(.6,9,cx=100,cy=100,R=120),lambda p:np.full(len(p),.4),4,S);g.fill(q.difference(c_(118,90,58)));stars(g,[(34,40,12),(172,160,10)])
@ic
def fernflower(g):
    for a in(-2.5,-2.05,-1.1,-.65):
        for i in range(1,8):
            x,y=100+i*13*np.cos(a),150+i*13*np.sin(a)
            for s in(1,-1):lf(g,x,y,a+s*.9,20-i*1.7,4,v=False)
        ln(g,[(100,150),(100+105*np.cos(a),150+105*np.sin(a))],3,sm=False,e=(1,.2))
    ln(g,[(100,170),(100,90)],4,sm=False)
    for a in np.arange(0,2*pi,pi/4):lf(g,100,76,a,30,8)
    g.fill(c_(100,76,8),K);g.fill(c_(100,76,5));ray(g,100,76,38,48,16,2.4)
@ic
def spores(g):
    q=Polygon(tf(leafshape(150,34),25,110,-.08));g.fill(q);ln(g,[(25,110),(172,98)],4,K,sm=False)
    for i in range(7):
        for s in(1,-1):g.fill(c_(46+i*17,108-i*1.6+s*14,5.5),K)
    for _ in range(26):g.fill(c_(rn.uniform(30,170),rn.uniform(148,184),rn.uniform(1.4,3)))
@ic
def ammonite(g):
    t=np.linspace(0,5*pi,220);r=72*np.exp(-t*.115);p=np.c_[100+r*np.cos(t),104-r*np.sin(t)];g.ribs([(p,np.linspace(30,3,220))],S);n=nrm(p);w=np.linspace(30,3,220)
    g.ribs([(np.linspace(p[i]+n[i]*w[i]*.46,p[i]-n[i]*w[i]*.4,4),np.linspace(3,.8,4)) for i in range(4,190,6)],K)
@ic
def meteor(g):
    g.fill(P([(120,112),(150,104),(168,124),(160,152),(134,164),(110,150),(108,128)]))
    for x,y,r in((132,128,6),(150,140,8),(128,148,4)):g.fill(c_(x,y,r),K)
    for a,b in((0,0),(16,-14),(-14,16),(30,-24),(-26,30)):ln(g,[(104+a*.7,108+b*.7),(28+a,34+b)],5,sm=False,e=(1,.1))
    stars(g,[(166,40,13),(44,156,11)])
@ic
def sword(g):
    g.fill(Pg((100,16),(110,34),(108,126),(92,126),(90,34)));ln(g,[(100,34),(100,118)],3,K,sm=False);g.fill(P([(58,126),(100,130),(142,126),(144,138),(100,140),(56,138)]));g.fill(box(94,138,106,168));g.fill(P([(80,170),(100,164),(120,170),(112,184),(88,184)]))
    for y in(146,154,162):ln(g,[(93,y+2),(107,y-2)],2.6,K,sm=False)
    ray(g,100,60,34,60,14,2.4)
@ic
def crystal(g):
    q=P([(40,60),(90,28),(150,44),(172,100),(150,156),(92,172),(38,144),(26,100)]);g.fill(q);
    for a in(.3,1.35,2.4):g.eng(q.buffer(-6),par(a,19,cx=100,cy=100,R=130),lambda p:.35+.6*(np.sin(p[:,0]*.09+p[:,1]*.07+a*5)>0),7)
@ic
def fairyring(g):
    for t in np.linspace(0,2*pi,11,endpoint=False):
        x,y=100+66*np.cos(t),112+34*np.sin(t);k=.8+.25*np.sin(t);mush(g,x,y,13*k,20*k)
    stars(g,[(100,44,16),(52,34,8),(148,34,8)]);g.fill(c_(100,104,3))
@ic
def roots(g):
    mush(g,58,74,30,38);ln(g,[(146,108),(146,16)],9,sm=False)
    for s,y in((1,40),(-1,56),(1,70)):ln(g,[(146,y+16),(146+s*18,y),(146+s*30,y-14)],4,e=(1,.2))
    ln(g,[(14,112),(186,112)],3)
    for p in([(146,112),(120,140),(84,146),(58,112)],[(146,112),(150,150),(118,176),(70,170)],[(58,112),(44,142),(24,160)],[(146,112),(172,140),(184,170)],[(84,146),(76,166),(52,180)]):ln(g,p,4.5,e=(1,.2))
@ic
def shield(g):
    g.fill(c_(100,100,74));g.fill(c_(100,100,66),K);g.fill(c_(100,100,61))
    for i in range(6):
        a=i*pi/3;q=P([(100,100),(100+58*np.cos(a),100+58*np.sin(a)),(100+66*np.cos(a+.45),100+66*np.sin(a+.45)),(100+34*np.cos(a+.75),100+34*np.sin(a+.75))]).intersection(c_(100,100,58));g.fill(q,K)
    g.fill(c_(100,100,20),K);g.fill(c_(100,100,15))
@ic
def hand5(g):
    q=unary_union([box(82,44,118,120).union(c_(100,44,18)),both(box(120,62,150,120).union(c_(135,62,15))),P([(30,96),(52,106),(100,100),(148,106),(170,96),(156,134),(130,166),(100,176),(70,166),(44,134)])]);g.fill(q);
    for x in(81,119):ln(g,[(x,54),(x,104)],3,K,sm=False)
    q2=c_(100,134,26);g.fill(q2,K);eyeb(g,100,134,.38)
@ic
def threefaith(g):
    for x,y in((100,64),(62,130),(138,130)):g.fill(c_(x,y,36));g.fill(c_(x,y,30),K)
    eyeb(g,100,64,.38);eyeb(g,62,130,.38);eyeb(g,138,130,.38)
@ic
def eyecup(g):
    g.fill(P([(30,70),(100,62),(170,70),(150,116),(112,134),(88,134),(50,116)]));g.fill(P([(92,132),(108,132),(112,152),(138,164),(62,164),(88,152)]))
    for s in(-1,1):
        x=100+s*34;g.fill(c_(x,96,17),K);g.fill(c_(x,96,12));g.fill(c_(x,96,7),K);ln(g,[(x-22,78),(x,70),(x+22,78)],4,K);ln(g,[(100+s*70,80),(100+s*90,84),(100+s*66,106)],6)
@ic
def thorn(g):
    ln(g,[(24,166),(80,120),(130,90),(178,40)],8);
    for x,y,a in((60,138,-2.3),(96,110,.9),(132,88,-2.2),(156,64,.8)):g.fill(Polygon(tf([(0,-9),(36,0),(0,9)],x,y,a)))
    moonc(g,52,56,24);stars(g,[(144,150,13)])
@ic
def runethorn(g):g.fill(P([(60,18),(100,10),(142,20),(154,100),(148,184),(52,184),(46,96)]));[ln(g,p,10,K,sm=False) for p in([(84,42),(84,160)],[(84,70),(122,100)],[(122,100),(84,130)])]
@ic
def prickle(g):
    ln(g,[(62,186),(78,120),(96,70),(110,16)],14)
    for x,y,s in((76,130,-1),(92,96,1),(98,56,-1),(68,164,1)):g.fill(P([(x,y-12),(x+s*30,y+8),(x,y+12)]))
    lf(g,104,40,-.2,66,17);lf(g,84,108,.3,74,18)
@ic
def moth(g):
    w=P([(104,86),(140,46),(180,40),(178,76),(146,104),(108,102)]);h=P([(104,100),(146,106),(152,136),(136,160),(140,184),(118,150)]);g.fill(both(h));g.fill(both(w).buffer(2),K);g.fill(both(w));g.fill(both(c_(150,74,9)),K);g.fill(both(c_(150,74,4)));g.fill(both(c_(134,130,6)),K)
    g.fill(P([(100,70),(108,90),(104,130),(100,146),(96,130),(92,90)]).buffer(2),K);g.fill(P([(100,70),(108,90),(104,130),(100,146),(96,130),(92,90)]))
    for s in(1,-1):
        ln(g,[(100+s*3,72),(100+s*14,48),(100+s*32,32)],3)
        for d in(1.1,1.35,1.6):ln(g,[(108 if s>0 else 92,96),(100+s*(8+64*np.cos(d-1.6+.2)),96-50*np.sin(d-.4)+0)],2,K,sm=False,e=(1,.2)) if 0 else None
@ic
def antenna(g):
    p=res(spl([(30,170),(70,120),(120,80),(176,30)]),9);ln(g,p,5,sm=False);n=nrm(p);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None]
    for i in range(2,len(p)-1):
        l=46*np.sin(pi*(.12+.8*i/len(p)))
        for s in(1,-1):g.ribs([(np.linspace(p[i],p[i]+n[i]*s*l+d[i]*l*.6,6),np.linspace(4.4,.8,6))],S)
    for x,y in((150,140),(166,122),(136,164),(176,154)):g.fill(c_(x,y,3.4))
@ic
def obsidian(g):
    q=P([(100,14),(128,70),(130,120),(100,186),(70,120),(72,70)]);g.fill(q)
    for y in range(40,170,17):
        for s in(1,-1):ln(g,[(100+s*30,y-6),(100+s*16,y+4),(100+s*4,y+2)],3,K,e=(1,.2))
    g.fill(both(Pg((140,64),(182,44),(172,86),(146,96))));g.fill(both(Pg((154,66),(170,58),(166,76))),K)
@ic
def loom(g):
    for x in(38,162):ln(g,[(x,20),(x,184)],8,sm=False)
    for y in(28,):ln(g,[(26,y),(174,y)],9,sm=False)
    for i in range(10):x=52+i*10.7;ln(g,[(x,34),(x,148)],2.6,sm=False);
    for i in range(5):
        x=57+i*21.4;g.fill(c_(x,160,9));g.fill(c_(x,160,3.4),K)
    q=box(48,36,152,92)
    for j in range(7):
        for i in range(10):
            if(i+j)%2:g.fill(box(47+i*10.7,38+j*8,57+i*10.7,44+j*8))
@ic
def moss(g):
    g.fill(P([(14,186),(24,150),(70,134),(130,138),(178,152),(186,186)]))
    for i,x in enumerate(range(30,176,15)):
        h=[60,84,70,96,66,88,74,92,64,78][i];ln(g,[(x,150),(x+3,150-h)],3.4,sm=False)
        for k in range(5):
            for s in(1,-1):lf(g,x+k*.4,146-k*9,-pi/2+s*.8,12,3,v=False)
        g.fill(P([(x+3,140-h),(x+8,152-h),(x+3,160-h),(x-2,152-h)]))
@ic
def wing(g):
    for i in range(9):
        a=1.9-i*.2;L=128-i*8;q=Polygon(tf(leafshape(L,11),46+i*3,40+i*2,a));g.fill(q.buffer(2),K);g.fill(q);g.ribs([(tf(np.c_[np.linspace(6,L*.9,8),np.zeros(8)],46+i*3,40+i*2,a),np.linspace(3,.8,8))],K)
    g.fill(P([(30,34),(60,20),(110,34),(160,52),(120,60),(60,58)]))
@ic
def scales(g):
    ln(g,[(100,24),(100,170)],6,sm=False);ln(g,[(36,50),(100,42),(164,50)],6);g.fill(P([(66,180),(100,164),(134,180)]))
    for x in(38,162):
        ln(g,[(x,50),(x-22,108)],2.6,sm=False);ln(g,[(x,50),(x+22,108)],2.6,sm=False);g.fill(P([(x-26,108),(x+26,108),(x+14,124),(x-14,124)]))
    lf(g,150,104,-1.1,44,9);g.fill(P([(38,104),(22,90),(24,78),(34,78),(38,84),(42,78),(52,78),(54,90)]))
@ic
def ravenlone(g):raven(g);stars(g,[(44,46,13),(172,140,10)])
@ic
def banner(g):
    ln(g,[(36,16),(36,188)],7,sm=False);q=Pg((40,28),(176,28),(160,60),(172,96),(140,122),(40,128));g.fill(q)
    b=P([(66,104),(84,76),(106,62),(118,50),(130,52),(146,60),(130,64),(122,82),(98,98)]);g.fill(b,K)
    for x,y in((58,128),(80,126),(102,125),(124,123)):g.fill(Pg((x-7,y),(x+7,y),(x,y+26)))
@ic
def spruce(g):
    ln(g,[(14,104),(186,104)],3);tree(g,100,104,84,30)
    for p in([(100,104),(70,132),(26,140)],[(100,104),(130,130),(176,136)],[(100,104),(98,150),(110,184)],[(80,124),(62,156),(40,178)],[(122,124),(142,152),(160,180)],[(98,140),(80,166),(76,186)]):ln(g,p,5.5,e=(1,.15))
@ic
def twotrees(g):
    for x,s in((64,1),(136,-1)):
        ln(g,[(x,180),(x-s*4,120),(x+s*4,76)],12);g.fill(c_(x+s*4,66,17));g.fill(both(c_(0,0,1)))if 0 else None
        for a in(-2.3,-1.9,-1.57,-1.25,-.85):lf(g,x+s*4+13*np.cos(a),62+13*np.sin(a),a,34,7)
        ln(g,[(x,110),(x+s*18,96),(x+s*34,104)],6,e=(1,.6));ln(g,[(x,110),(x-s*18,100),(x-s*30,80)],6,e=(1,.3))
        g.fill(c_(x+s*4-5,66,2.4),K);g.fill(c_(x+s*4+5,66,2.4),K)
@ic
def ouroboros(g):
    t=np.linspace(-1.25,4.75,160);p=np.c_[100+62*np.cos(t),104+62*np.sin(t)];w=np.interp(np.linspace(0,1,160),[0,.12,.8,1],[4,14,24,24]);g.ribs([(p,w)],S);n=nrm(p)
    g.ribs([(np.linspace(p[i]+n[i]*w[i]*.4,p[i]-n[i]*w[i]*.4,5)+np.outer(np.sin(np.linspace(0,pi,5)),(p[i+2]-p[i])*1.4),np.full(5,2.4)) for i in range(8,150,5)],K)
    h=Polygon(tf([(-16,-14),(10,-18),(34,-6),(34,6),(10,18),(-16,14)],100+62*np.cos(4.75),104+62*np.sin(4.75),4.75+pi/2)).buffer(3);g.fill(h.buffer(3),K);g.fill(h);g.fill(c_(106,38,3.6),K);g.fill(c_(100,104,20));ln(g,[(82,100),(100,108),(118,100)],3,K)
@ic
def snakeeye(g):
    q=box(14,40,186,160)
    for r in range(7):
        for c in range(7):
            x=22+c*28+(r%2)*14;y=44+r*20;g.fill(Pg((x,y-16),(x+13,y),(x,y+16),(x-13,y)).buffer(-1))
    g.fill(c_(100,102,48),K);g.fill(c_(100,102,42));g.eng(c_(100,102,40),[A([(100+r*np.cos(a),102+r*np.sin(a)) for r in np.linspace(14,42,6)]) for a in np.arange(0,2*pi,.2)],lambda p:np.full(len(p),.6),4);g.fill(Polygon(tf(leafshape(76,9),100,140,-pi/2)),K)
def foxf(g,x,y,s):
    T=lambda q:af.translate(af.scale(q,s,s,origin=(0,0)),x,y);h=Pg((0,60),(-20,34),(-52,10),(-56,-56),(-24,-22),(24,-22),(56,-56),(52,10),(20,34));g.fill(T(h));b=lambda q:unary_union([q,af.scale(q,-1,1,origin=(0,0))])
    g.fill(T(b(Pg((-46,-38),(-30,-20),(-46,-8)))),K);g.fill(T(b(Pg((-30,4),(-12,10),(-24,13)))),K);g.fill(T(c_(0,50,7)),K);g.fill(T(b(P([(-46,14),(-22,20),(-6,44),(-22,32)]))),K)
@ic
def foxfire(g):
    for i in range(3):
        p=[(10,50+i*22),(60,26+i*20),(110,58+i*18),(190,20+i*22)];q=res(spl(p),7);g.ribs([(np.linspace(z,z+A([0,-26]),4),np.linspace(4,.6,4)) for z in q],S)
    foxf(g,100,132,.8)
@ic
def ninetails(g):
    for i in range(9):
        a=-pi/2+(i-4)*.36;q=Polygon(tf(leafshape(104,15),100,132,a));g.fill(q.buffer(2),K);g.fill(q);g.fill(q.intersection(c_(100+104*np.cos(a),132+104*np.sin(a),26)).buffer(-3),K)
    foxf(g,100,136,.66) if 0 else (g.fill(c_(100,136,40),K),foxf(g,100,136,.62))
@ic
def milkyway(g):
    for _ in range(170):
        t=rn.uniform(-90,90);o=rn.normal(0,15);g.fill(c_(100+t*.8-o*.6,86+t*-.6-o*.8,rn.uniform(.8,2.6)))
    g.fill(P([(66,176),(70,156),(88,148),(104,158),(104,176)]));g.fill(c_(134,156,24));ln(g,[(86,150),(86,174)],2.4,K,sm=False);g.eng(c_(134,156,22),par(.7,8,cx=134,cy=156,R=40),lambda p:np.full(len(p),.6),4)
    for x in(70,84,98):ln(g,[(x,172),(x-6,186)],3,sm=False)
@ic
def scarab(g):
    g.fill(c_(100,40,24));ray(g,100,40,29,40,14,3);g.fill(P([(100,78),(136,92),(144,134),(100,178),(56,134),(64,92)]));ln(g,[(100,104),(100,174)],3.4,K,sm=False);ln(g,[(62,106),(100,100),(138,106)],4,K)
    for i in range(1,4):
        for s in(1,-1):ln(g,[(100+s*i*10,106),(100+s*i*11,136),(100+s*i*6,162)],2.6,K)
    for s in(1,-1):
        for p in([(62,98),(40,80),(52,56)],[(56,128),(32,124),(20,140)],[(66,150),(44,164),(40,184)]):ln(g,[(x if s<0 else 200-x,y) for x,y in p],5,e=(1,.5))
@ic
def distaff(g):
    stars(g,[(64,122,20),(100,100,20),(136,78,20),(48,36,13),(158,24,11),(38,172,11),(160,164,15)]);ln(g,[(52,130),(148,71)],2.4,sm=False);ln(g,[(100,100),(108,130),(104,166)],2.4);g.fill(P([(104,150),(112,164),(104,184),(96,164)]))
@ic
def aurora(g):
    for i in range(3):
        q=res(spl([(8,84+i*30),(60,50+i*30),(110,96+i*26),(192,46+i*32)]),6);g.ribs([(np.linspace(z,z+A([2,-40+i*6]),5),np.linspace(4,.5,5)) for z in q],S)
    for x,h in((20,34),(44,46),(66,30),(140,40),(164,52),(184,34)):tree(g,x,194,h,11,4)
@ic
def mistletoe(g):
    ln(g,[(100,14),(100,66)],5,sm=False)
    for s in(1,-1):
        ln(g,[(100,66),(100+s*30,96),(100+s*40,126)],4.4);lf(g,100+s*40,126,pi/2-s*.5,56,11);lf(g,100+s*40,126,pi/2+s*.3,54,11);lf(g,100,66,pi/2-s*1.25,66,12)
    for x,y in((92,88),(108,86),(100,102)):g.fill(c_(x,y,11),K);g.fill(c_(x,y,8.5))
@ic
def leafhalf(g):
    q=P([(100,12),(150,60),(156,110),(100,166),(44,110),(50,60)]);r=q.intersection(box(100,0,200,200));l=q.intersection(box(0,0,100,200));g.fill(l);g.contour(r,4,S,l=(0,0));ln(g,[(100,14),(100,190)],5,sm=False)
    for y in(60,84,108,132):ln(g,[(98,y+10),(74,y-4),(58,y-6)],3.4,K,e=(1,.2));ln(g,[(102,y+10),(126,y-4),(142,y-6)],3.4,e=(1,.2))
@ic
def mask(g):
    g.fill(P([(100,20),(148,36),(156,90),(136,146),(100,172),(64,146),(44,90),(52,36)]));g.fill(both(P([(112,78),(130,68),(144,80),(128,90)])),K);g.fill(P([(100,88),(112,120),(88,120)]),K);g.fill(P([(74,138),(100,132),(126,138),(100,150)]),K);ln(g,[(66,60),(88,66)],6,K,sm=False);ln(g,[(134,60),(112,66)],6,K,sm=False)
    ln(g,[(48,80),(24,70)],3,sm=False);ln(g,[(152,80),(176,70)],3,sm=False)
@ic
def crow(g):raven(g,0,-8,.92,-1);ln(g,[(20,160),(90,150),(180,158)],6);moonc(g,150,44,22)
@ic
def hollow(g):
    q=P([(66,186),(76,120),(68,60),(74,14),(126,14),(134,60),(124,120),(136,186)]);g.fill(q);g.fill(P([(100,54),(118,86),(116,130),(100,152),(84,130),(82,86)]),K);g.fill(c_(100,84,10));g.fill(P([(100,94),(112,112),(106,144),(94,144),(88,112)]))
    for x in(76,124):
        for y in(28,60,150):ln(g,[(x,y),(x+2,y+22)],3,K,sm=False,e=(.3,.3))
    for s in(1,-1):ln(g,[(100+s*28,50),(100+s*56,30),(100+s*76,34)],6,e=(1,.2))
@ic
def wolfpups(g):
    wolf(g,-16,.62)
    for x in(40,160):wolf(g,50,.34,x-100)
    for x,h in((14,110),(186,110)):tree(g,x,150,h,14,6)
@ic
def crown(g):
    for i,x in enumerate((44,72,100,128,156)):
        y=112-14*np.sin(i/4*pi);g.fill(box(x-6,y-34,x+6,y));flame(g,x,y-36,34)
    g.ribs([(ell(100,128,74,24),np.full(70,14.))],S)
    for t in np.arange(0,2*pi,.42):lf(g,100+74*np.cos(t),128+24*np.sin(t),t+1.2,22,6)
@ic
def ballflame(g):
    g.fill(c_(100,78,42));g.eng(c_(100,78,40),[circ(100,78,r) for r in(20,27,34)],lambda p:np.full(len(p),.7),4);g.fill(c_(100,78,9),K);ln(g,[(100,78),(100,134)],3.4,K,sm=False);g.fill(box(84,134,116,188));ln(g,[(92,142),(92,182)],2.6,K,sm=False);ray(g,100,78,50,62,18,2.6)
@ic
def henbane(g):
    ln(g,[(100,188),(98,120),(104,40)],6)
    for x,y,s in((104,44,1),(100,78,-1),(100,110,1)):
        q=P([(x,y),(x+s*24,y-26),(x+s*48,y-20),(x+s*54,y+2),(x+s*40,y+20),(x+s*20,y+16)]);g.fill(q);g.fill(c_(x+s*36,y-2,8),K)
        for a in np.arange(-1.6,1.7,.5):ln(g,[(x+s*(36+8*np.cos(a)),y-2+8*np.sin(a)),(x+s*(36+17*np.cos(a)),y-2+17*np.sin(a))],2,K,sm=False)
    lf(g,98,140,2.7,66,15);lf(g,98,150,.4,64,15)
    for i in range(9):g.fill(c_(24+rn.uniform(0,46),24+rn.uniform(0,40),3))
@ic
def shears(g):
    g.fill(Pg((92,96),(52,18),(108,92)));g.fill(Pg((108,96),(148,18),(92,92)));g.fill(c_(100,98,7));g.fill(c_(100,98,3),K)
    for s in(1,-1):
        ln(g,[(100,100),(100+s*18,130)],7,sm=False);g.ribs([(circ(100+s*28,150,19),np.full(97,7.))],S)
    ln(g,[(12,50),(60,62),(100,56),(150,64),(190,46)],3)
@ic
def skydome(g):
    q=P([(100,20),(152,42),(162,96),(142,122),(138,150),(62,150),(58,122),(38,96),(48,42)]);g.fill(q);g.fill(both(P([(112,92),(132,86),(144,102),(130,116),(114,110)])),K);g.fill(Pg((100,114),(108,132),(92,132)),K)
    for x in(76,88,100,112,124):ln(g,[(x,138),(x,156)],3,K,sm=False)
    for x,y,r in((78,56,11),(120,50,13),(100,72,8)):star(g,x,y,r,K)
    ln(g,[(18,178),(100,168),(182,178)],5)
@ic
def marigold(g):
    for r,n,L in((52,18,26),(34,14,24),(16,10,20)):
        for i in range(n):
            a=2*pi*i/n+r;q=Polygon(tf(leafshape(L,8),100+(r-8)*np.cos(a),88+(r-8)*np.sin(a),a));g.fill(q.buffer(2),K);g.fill(q)
    g.fill(c_(100,88,10),K);g.fill(c_(100,88,6));ln(g,[(100,158),(100,190)],5,sm=False);lf(g,100,182,-.4,50,11);lf(g,100,182,pi+.4,50,11)
@ic
def spindle(g):
    ln(g,[(100,14),(100,186)],5,sm=False);g.fill(P([(100,44),(124,84),(118,126),(82,126),(76,84)]))
    for y in range(58,124,9):ln(g,[(78,y+7),(122,y-3)],2.8,K,sm=False)
    g.fill(P([(66,134),(134,134),(126,150),(74,150)]));ln(g,[(100,24),(140,30),(168,70),(186,60)],3)
@ic
def helix(g):
    y=np.linspace(14,186,90);a=100+38*np.sin((y-14)/172*3*pi);b=200-a
    for i in range(3,88,6):ln(g,[(a[i],y[i]),(b[i],y[i])],3,sm=False)
    for lo in range(0,90,30):
        f=(lo//30)%2
        for p in((a,b) if f else (b,a)):g.ribs([(np.c_[p,y][max(0,lo-2):lo+32],np.full(len(y[max(0,lo-2):lo+32]),15.))],K);g.ribs([(np.c_[p,y][max(0,lo-2):lo+32],np.full(len(y[max(0,lo-2):lo+32]),9.))],S)
@ic
def ninerings(g):
    for i in range(8):
        a=i*pi/4;c=circ(100+62*np.cos(a),100+62*np.sin(a),15);g.ribs([(c,np.full(len(c),6.))],S)
    c=circ(100,100,30);g.ribs([(c,np.full(len(c),12.))],S);g.ribs([(np.linspace((100+25*np.cos(a),100+25*np.sin(a)),(100+35*np.cos(a+.2),100+35*np.sin(a+.2)),3),np.full(3,2.)) for a in np.arange(0,2*pi,.35)],K)
@ic
def saturn(g):
    r=lambda k:af.rotate(Polygon(ell(100,100,88*k,26*k)),-18,origin=(100,100));g.fill(r(1).difference(r(.86)));g.fill(r(.82).difference(r(.66)));q=c_(100,100,42);g.fill(q.buffer(4).intersection(af.rotate(box(0,0,200,100),-18,origin=(100,100))),K);g.fill(q.intersection(af.rotate(box(0,0,200,98),-18,origin=(100,100))));g.fill(q.difference(r(1)));g.eng(q.difference(r(1)),par(-.31,10,cx=100,cy=100,R=60),lambda p:np.full(len(p),.55),4);stars(g,[(34,40,12),(168,160,12)])
@ic
def runestone(g):
    q=P([(50,186),(40,110),(54,44),(100,14),(148,46),(160,112),(150,186)]);g.fill(q);t=np.linspace(2.2,8.2,120);p=np.c_[100+42*np.cos(t),104+58*np.sin(t)];g.ribs([(p,np.full(120,22.))],K);g.ribs([(p,np.full(120,17.))],S);n=nrm(p)
    for i in range(8,114,9):g.ribs([(np.linspace(p[i]+n[i]*6,p[i]-n[i]*6,3),np.full(3,2.6)),(np.linspace(p[i]+n[i]*4,p[i+3]+n[i+3]*-1,3),np.full(3,2.2))],K)
    ln(g,[(100,74),(100,134)],6,K,sm=False);ln(g,[(82,94),(118,94)],6,K,sm=False)
@ic
def heartbird(g):
    raven(g,14,-26,.62);h=P([(66,170),(40,146),(42,126),(56,124),(66,136),(76,124),(90,126),(92,146)]);g.fill(h);ln(g,[(20,182),(66,150),(120,118)],4,sm=False)
    for x in(130,150,170):flame(g,x,186,36)
@ic
def ninenights(g):
    for i in range(9):moonc(g,28+(i%5)*36+(18 if i>4 else 0),38 if i<5 else 72,12)
    rune(g,100,100,80,[[(0,0),(0,1)],[(0,.05),(.34,.35)],[(0,.38),(.34,.68)]],9);rune(g,48,108,64,[[(0,0),(0,1)],[(-.3,.3),(.3,.7)]],7);rune(g,162,108,64,[[(0,0),(0,1)],[(0,.1),(.3,.4)],[(.3,.4),(0,.6)]],7)
@ic
def runerow(g):
    g.fill(P([(12,74),(100,64),(188,74),(188,130),(100,140),(12,130)]))
    R=[[[(0,0),(0,1)],[(0,.4),(.3,.1)],[(0,.7),(.34,.36)]],[[(0,0),(0,1)],[(0,0),(.36,.4)],[(.36,.4),(.36,1)]],[[(0,0),(0,1)],[(0,.2),(.34,.5)],[(.34,.5),(0,.8)]],[[(.15,0),(.15,1)],[(-.1,.3),(.4,.7)]],[[(0,0),(0,1)],[(0,0),(.3,.24)],[(.3,.24),(0,.5)],[(0,.5),(.34,1)]]]
    for i,r in enumerate(R):
        for p in r:ln(g,[(28+i*32+a*46,80+b*46) for a,b in p],6,K,sm=False)
@ic
def tworavens(g):raven(g,-44,6,.62);raven(g,44,6,.62,-1);g.fill(c_(100,56,13));ray(g,100,56,17,26,12,2.6)
@ic
def paw(g):
    for x,y,k in((66,132,1),(136,66,.8)):
        g.fill(P([(x,y-6*k),(x+20*k,y+10*k),(x+14*k,y+28*k),(x,y+22*k),(x-14*k,y+28*k),(x-20*k,y+10*k)]))
        for dx,dy in((-24,-10),(-9,-26),(9,-26),(24,-10)):g.fill(Polygon(ell(x+dx*k,y+dy*k,7*k,11*k)));g.fill(Pg((x+dx*k-2,y+dy*k-11*k),(x+dx*k+2,y+dy*k-11*k),(x+dx*k,y+dy*k-18*k)))
    raven(g,-54,-56,.34);
@ic
def squirrel(g):
    g.fill(P([(120,176),(150,150),(168,104),(150,56),(118,46),(104,68),(122,78),(130,104),(112,140)]));g.fill(P([(110,178),(118,140),(96,108),(76,92),(60,108),(66,140),(60,178)]).buffer(2),K);g.fill(P([(110,178),(118,140),(96,108),(78,96),(62,112),(66,140),(60,178)]))
    g.fill(P([(40,86),(56,64),(80,62),(92,82),(80,104),(56,102)]));g.fill(Pg((66,66),(72,38),(84,68)));g.fill(c_(62,82,4),K);g.fill(c_(48,124,9));ln(g,[(74,122),(56,126)],6,sm=False)
    for i in range(4):ln(g,[(140-i*6,64+i*10),(150-i*2,100+i*6),(130,146)],2.6,K,e=(.2,.2))
@ic
def aspen(g):
    ln(g,[(10,132),(190,132)],3)
    for i,x in enumerate((28,64,100,136,172)):
        h=[86,100,112,98,84][i];ln(g,[(x,132),(x,132-h)],7,sm=False);
        for y in range(130-h+34,128,17):ln(g,[(x-3,y),(x+2,y+1)],2.6,K,sm=False)
        for a in np.arange(0,2*pi,.8):lf(g,x+7*np.cos(a),132-h+8*np.sin(a),a,15,6,v=False)
        ln(g,[(x,132),((x+100)/2,154),(100,168)],4)
    ln(g,[(28,156),(100,172),(172,156)],5)
@ic
def ribbon(g):
    x=np.linspace(14,186,120);a=100+34*np.sin((x-14)/172*4*pi);b=200-a
    for k in range(4):
        s=slice(k*30,k*30+31)
        for p in((a,b) if k%2 else (b,a)):g.ribs([(np.c_[x,p][s],np.full(len(x[s]),26.))],K);g.ribs([(np.c_[x,p][s],np.full(len(x[s]),18.))],S);g.ribs([(np.c_[x,p][s],np.full(len(x[s]),2.4))],K)
    stars(g,[(40,34,11),(160,166,11)])
@ic
def howl(g):
    wolf(g,26,.78)
    for k,rr in enumerate((74,92,110)):
        for sg in(1,-1):
            t=np.linspace(-1.05,-.62,10);ln(g,[(100+sg*rr*np.cos(a)*1.0,120+rr*np.sin(a)) for a in t],4.4,e=(.3,.3))
    stars(g,[(100,28,13)])
@ic
def vegv(g):
    for i in range(8):
        a=i*pi/4;d=A([np.cos(a),np.sin(a)]);n=A([-d[1],d[0]]);c=A([100,100]);ln(g,[c+d*8,c+d*82],5,sm=False)
        for r,w in((40,12),(56,(14,9,16,10)[i%4])):ln(g,[c+d*r-n*w,c+d*r+n*w],4,sm=False)
        if i%2:ln(g,[c+d*82-n*13+d*9,c+d*76,c+d*82+n*13+d*9],4)
        else:g.fill(c_(*(c+d*82),6))
    g.ribs([(circ(100,100,20),np.full(97,3.))],S)
@ic
def shipstone(g):
    g.fill(P([(18,104),(34,96),(60,130),(100,140),(140,130),(166,96),(182,104),(150,156),(100,166),(50,156)]));ln(g,[(100,136),(100,24)],5,sm=False);q=P([(50,34),(100,28),(150,34),(154,104),(100,112),(46,104)]);g.fill(q)
    for a in(.75,-.75):g.eng(q.buffer(-4),par(a,17,cx=100,cy=70,R=90),lambda p:np.full(len(p),.7),4)
    for p in([(18,104),(10,84),(22,74),(32,82)],[(182,104),(190,84),(178,74),(168,82)]):ln(g,p,6)
    for y in(178,188):ln(g,[(14,y),(56,y-5),(100,y),(144,y-5),(186,y)],3.4)
@ic
def sunhorse(g):
    c=circ(146,62,30);g.ribs([(c,np.full(len(c),7.))],S);ln(g,[(146,32),(146,92)],5,sm=False);ln(g,[(116,62),(176,62)],5,sm=False);ln(g,[(120,82),(96,104)],3.6,sm=False)
    ln(g,[(104,110),(70,108),(46,112)],13);ln(g,[(48,112),(38,92),(30,76)],10);g.fill(P([(36,66),(14,82),(18,90),(40,86)]));g.fill(Pg((34,72),(38,54),(44,72)))
    for x in(50,60,92,102):ln(g,[(x,112),(x-3,142),(x+2,164)],5)
    ln(g,[(108,108),(122,120),(120,142)],4);ln(g,[(12,176),(100,182),(188,176)],4)
@ic
def comb(g):
    for r in range(4):
        for c in range(4):
            x=36+c*42+(r%2)*21;y=42+r*37
            if x>176:continue
            h=Polygon([(x+22*np.cos(t),y+22*np.sin(t)) for t in np.arange(pi/6,2*pi,pi/3)]);g.fill(h.difference(h.buffer(-5)));
            if (r*3+c)%4==0:g.fill(h.buffer(-8))
@ic
def flax(g):
    for x,t,h in((70,60,1),(104,34,1.15),(138,72,.9)):
        ln(g,[(100,188),((x+100)/2,130),(x,t+12)],3.6)
        for a in np.arange(-pi/2,1.5*pi-.1,2*pi/5):q=Polygon(tf([(0,0),(12,-11),(25*h,-9),(28*h,0),(25*h,9),(12,11)],x,t,a)).buffer(1);g.fill(q.buffer(1.5),K);g.fill(q);g.ribs([(tf(np.c_[np.linspace(5,19,4),np.zeros(4)],x,t,a),np.linspace(2.4,.8,4))],K)
        g.fill(c_(x,t,4),K)
    for y in(112,134,156):lf(g,96,y,-2.5,32,5);lf(g,104,y+6,-.6,32,5)
@ic
def scroll(g):
    g.fill(box(40,46,160,154));
    for x in(34,166):g.fill(box(x-10,34,x+10,166).buffer(3).buffer(1),K);g.fill(box(x-8,34,x+8,166).buffer(3));g.fill(box(x-3,20,x+3,180))
    for i in range(6):
        x=142-i*17
        for y in range(58,146,13):
            if rn.random()<.9:g.fill(box(x-5,y,x+4,y+8),K);g.fill(box(x-2,y+2,x+1,y+5))
# --- render as one sheet, 8 across
names=list(I);N=8;rows=-(-len(names)//N);out=[]
for k in names:
    g=G();I[k](g);out.append(''.join(g.o))
z=176;blob='M8 14Q60 6 104 10T192 9Q196 60 191 104T193 191Q140 195 98 191T9 192Q5 140 9 98T8 14Z'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*200} {rows*200}" width="{N*z}" height="{rows*z}">'+''.join(f'<g transform="translate({i%N*200} {i//N*200})"><rect width="200" height="200" fill="{S}"/><path d="{blob}" fill="{K}"/><g transform="translate(9 9) scale(.91)">{o}</g></g>' for i,o in enumerate(out))+'</svg>'
from playwright.sync_api import sync_playwright as PW
with PW() as p:
    b=p.chromium.launch();q=b.new_page(viewport={'width':N*z,'height':rows*z});q.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
im.save('../art/bits.webp',quality=82,method=6);im.save('bits.png')
import json;json.dump(names,open('bits.json','w'));print(len(names),rows,os.path.getsize('../art/bits.webp'))
