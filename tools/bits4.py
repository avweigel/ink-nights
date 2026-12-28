# Second story sheet: science history, alchemy and the zodiac. Close-ups of the plates plus new small drawings.
from shapely.geometry import LineString
import sys,base64
src0=open('bits.py').read();exec(src0[:src0.index('# --- render as one sheet')]);I.clear()
s3=open('cabinet.py').read();exec(s3[s3.index('arc=lambda'):s3.index('def sunface')].replace('ends=(1,1),sm=sm','ends=(1,1),sm=sm'))
pn=open('pen.py').read();exec(pn[pn.index('C=lambda'):pn.index('def txt')].replace('R_(','np.random.default_rng('))
CROP={}
def crop(name,f,x,y,s):I[name]=lambda g:None;CROP[name]=(f,x,y,s)
def rg(g,x,y,r,w=5,c=S):p=A(c_(x,y,r).exterior.coords);g.ribs([(p,np.full(len(p),float(w)))],c)
sl=lambda g,p,w=6,c=S:ln(g,p,w,c,sm=False)
def glyphs(g,i,x,y,k,w=8,c=S):glyph(g,i,x,y,k,w,c)
def tri(g,x,y,h,up=1,bar=0,w=7):
    q=[(x,y-h*up),(x+h*.95,y+h*.6*up),(x-h*.95,y+h*.6*up),(x,y-h*up)];sl(g,q,w)
    if bar:sl(g,[(x-h*.95,y+h*.05*up),(x+h*.95,y+h*.05*up)],w-1)
crop('galileo','1p',.17,.42,.34)
@ic
def lunasilver(g):moonc(g,82,100,58);[g.fill(c_(148+dx,dy,r)) for dx,dy,r in((0,70,13),(14,104,9),(-6,134,11))]
crop('prothallus','2p',.68,.5,.3)
crop('atkins','2p',.18,.2,.32)
@ic
def ironmars(g):rg(g,78,122,46,13);sl(g,[(112,88),(166,34)],13);sl(g,[(124,30),(170,30),(170,76)],13)
@ic
def woundman(g):
    g.fill(c_(100,36,17));g.fill(P([(80,56),(120,56),(122,116),(78,116)]));[ln(g,[(100+s*18,62),(100+s*44,84),(100+s*52,118)],12) for s in(1,-1)];[ln(g,[(100+s*11,114),(100+s*17,184)],15,sm=False) for s in(1,-1)]
    for p in([(150,26),(112,40)],[(174,66),(118,84)],[(26,70),(82,92)],[(32,30),(88,64)],[(30,150),(84,140)],[(170,156),(116,152)]):sl(g,p,4);a=A(p[0],float);d=A(p[1],float)-a;d/=np.hypot(*d);sl(g,[a+d*8+A([-d[1],d[0]])*9,a+d*8-A([-d[1],d[0]])*9],4)
crop('potter','4p',.07,.1,.5)
crop('micheli','4p',.76,.13,.17)
crop('cajaleye','5p',.68,.48,.3)
crop('alhazen','5p',.07,.24,.36)
@ic
def solomon(g):
    rg(g,100,64,50,6);[sl(g,[(100+42*np.cos(a),64+42*np.sin(a)) for a in np.arange(o,o+6.4,2*pi/3)],4) for o in(-pi/2,pi/2)];sl(g,[(100,114),(100,186)],11);sl(g,[(100,180),(128,180)],10);sl(g,[(100,158),(122,158)],10)
@ic
def twelvekeys(g):
    for s in(1,-1):
        a,b=A([100-s*56,40]),A([100+s*52,168]);rg(g,*a,18,8);sl(g,[a+(b-a)*.12,b],9);d=(b-a)/np.hypot(*(b-a));n=A([d[1]*s,-d[0]*s]);[sl(g,[b-d*k,b-d*k+n*20],8) for k in(4,24)]
crop('merian','7p',.08,.65,.33)
crop('peppered','7p',.58,.16,.34)
@ic
def cork(g):
    for r in range(7):
        for c in range(6):x=22+c*31+(r%2)*15;y=20+r*27;q=P([(x-13,y-11),(x+12,y-12),(x+14,y+10),(x-12,y+11)]).intersection(box(8,8,192,192));g.contour(q,4.2,S,(.3,.3)) if q.area>120 else None
@ic
def snowflake(g):
    for i in range(6):
        t=i*pi/3+pi/6;u=A([np.cos(t),np.sin(t)]);o=A([100,100]);sl(g,[o,o+u*84],5)
        for k,l in((28,16),(46,26),(64,16)):
            for s in(1,-1):sl(g,[o+u*k,o+u*k+A([np.cos(t+s*pi/3),np.sin(t+s*pi/3)])*l],4)
    g.fill(Polygon([(100+15*np.cos(a),100+15*np.sin(a)) for a in np.arange(0,6.2,pi/3)]),S);g.fill(c_(100,100,6),K)
crop('archaeo','9p',.36,.1,.3)
crop('hookefeather','9p',.6,.42,.3)
crop('nigredo','10c',.5,.28,.42)
@ic
def corvus(g):p=[(48,70),(86,58),(130,86),(110,140),(56,132)];[sl(g,[p[i],p[(i+1)%5]],2.4) for i in(1,2,3)];sl(g,[p[1],p[4]],2.4);sl(g,[p[1],p[0]],2.4);stars(g,[(*q,17) for q in p]);stars(g,[(160,40,9),(166,164,10),(24,176,8)])
@ic
def flowerclock(g):
    rg(g,100,100,84,5)
    for i in range(12):
        t=i*pi/6;x,y=100+64*np.cos(t),100+64*np.sin(t);op=(i%4)
        if op==0:sl(g,[(100+80*np.cos(t),100+80*np.sin(t)),(x,y)],3);g.fill(el_(x,y,6,9,i*30))
        else:[lf(g,x,y,a,8+op*3,3.4,v=False) for a in np.arange(0,6.2,pi/3)]
    sl(g,[(100,100),(100,58)],6);sl(g,[(100,100),(126,114)],6);g.fill(c_(100,100,6))
el_=lambda x,y,a,b,r=0:af.rotate(Polygon(ell(x,y,a,b)),r,origin=(x,y))
@ic
def halestube(g):
    ln(g,[(40,190),(60,150),(64,120)],15);sl(g,[(57,120),(57,18)],4);sl(g,[(79,120),(79,18)],4);g.fill(box(60,54,76,118));[sl(g,[(86,y),(96,y)],3) for y in range(24,118,12)];ln(g,[(58,154),(100,142),(150,150)],8);lf(g,116,144,-.9,54,17);lf(g,146,150,.3,42,14);lf(g,96,144,.9,44,14)
@ic
def ouroalch(g):
    for a,b,c in((-pi/2+.25,pi/2,S),(pi/2,3*pi/2-.1,S)):p=A(arc(100,104,62,62,a,b,60));w=np.linspace(6,24,60) if a<0 else np.linspace(24,26,60);g.ribs([(p,w)],S)
    p=A(arc(100,104,62,62,pi/2,3*pi/2-.1,60));g.ribs([(p,np.full(60,17.))],K);[g.fill(c_(*q,3)) for q in p[4:-4:5]];g.fill(el_(108,40,24,15,8));g.fill(c_(116,35,3.4),K);sl(g,[(124,44),(134,46)],4,K);tri(g,100,104,24,1,0,5)
@ic
def ophiuchus(g):ln(g,[(58,34),(60,104),(78,140),(100,148),(122,140),(140,104),(142,34)],13,e=(1,1));ln(g,[(30,92),(62,70),(100,92),(138,112),(172,84)],10,e=(1,1))
crop('tamefox','13c',.22,.26,.36)
@ic
def playdead(g):
    g.fill(P([(40,150),(60,128),(110,122),(150,130),(166,146),(150,162),(80,166),(46,162)]));foxf(g,150,136,.42);ln(g,[(48,150),(26,140),(12,152)],15,e=(1,.3));[ln(g,[(x,130),(x-6,106)],7) for x in(80,96,122)];raven(g,-28,-44,.42);raven(g,38,-52,.36,-1);sl(g,[(10,176),(190,176)],4)
crop('darwinbeetle','14p',.18,.04,.4)
crop('swammer','14p',.62,.54,.32)
@ic
def uraniborg(g):
    g.fill(box(56,112,144,184));g.fill(box(28,128,56,184));g.fill(box(144,128,172,184));[g.fill(P([(x-w,y),(x-w*.8,y-w*.8),(x,y-w*1.5),(x+w*.8,y-w*.8),(x+w,y)])) for x,y,w in((100,112,30),(42,128,16),(158,128,16))];sl(g,[(100,68),(100,46)],4);g.fill(P([(90,184),(90,158),(100,146),(110,158),(110,184)]),K);[g.fill(box(x,126,x+10,142),K) for x in(68,122)];stars(g,[(34,44,18),(160,40,13),(74,28,8),(140,84,7)])
@ic
def herschel(g):
    g.fill(Pg((44,120),(64,140),(172,46),(150,24)));sl(g,[(70,122),(90,142)],4,K);sl(g,[(132,64),(150,84)],4,K);[sl(g,[(96,104),(x,188)],7) for x in(64,102,140)];g.fill(c_(40,60,9));[ln(g,[(32,58+i*4),(12,40+i*8)],3,e=(1,.1)) for i in(-1,0,1)];stars(g,[(80,30,10),(176,120,9)])
crop('linnleaf','16p',.62,.08,.22)
@ic
def bubbles(g):
    g.contour(box(34,30,166,186),6,S,(0,0));sl(g,[(38,56),(162,56)],3.4);ln(g,[(100,184),(98,140),(100,96)],5);[lf(g,99,y,a,44,14) for y,a in((160,-.4),(156,pi+.4),(128,-.6),(124,pi+.6),(100,-pi/2))];[g.contour(c_(x,y,r),3,S,(0,0)) for x,y,r in((72,92,5),(128,86,6),(60,74,4),(140,66,4),(110,70,4))];g.fill(c_(174,22,10))
@ic
def pitcher(g):
    q=P([(76,74),(124,74),(120,100),(140,140),(126,184),(74,184),(60,140),(80,100)]);g.contour(q,6,S,(0,0));g.fill(q.buffer(-6).intersection(box(0,112,200,200)));[g.fill(c_(x,y,r),K) for x,y,r in((84,170,9),(106,172,10),(94,154,8),(116,154,8))];raven(g,24,-44,.62,-1);g.fill(c_(100,58,6))
@ic
def peacock(g):
    ln(g,[(100,192),(100,118)],5);[ln(g,[(100,170-i*7),(100+s*(24+i*3),150-i*11),(100+s*(38+i*3),128-i*13)],3,e=(1,.2)) for i in range(9) for s in(1,-1)];g.fill(P([(100,20),(134,56),(128,98),(100,118),(72,98),(66,56)]));g.fill(P([(100,42),(122,66),(116,96),(100,104),(84,96),(78,66)]),K);g.fill(P([(100,58),(112,74),(108,92),(100,96),(92,92),(88,74)]))
@ic
def humboldt(g):
    g.fill(Pg((10,184),(96,24),(190,184)));g.fill(Pg((96,24),(76,62),(88,70),(98,60),(110,72),(120,62)).buffer(0),S);[ln(g,[(96-(y-24)*.5,y),(96,y+5),(96+(y-24)*.55,y)],3.4,K) for y in(66,96,126,156)];[sl(g,[(x,176),(x,164)],3,K) for x in range(34,172,12)];[g.fill(c_(x,164,4.4),K) for x in range(34,172,12)];[g.fill(Pg((x-5,150),(x,134),(x+5,150)),K) for x in range(50,152,14)];[sl(g,[(x,119),(x,112)],3,K) for x in range(62,138,9)];ln(g,[(120,30),(150,26),(180,32)],3)
crop('carlowitz','18c',.28,.42,.4)
crop('faraday','19c',.3,.22,.38)
@ic
def phosphor(g):
    q=P([(88,40),(88,80),(56,120),(62,170),(100,182),(138,170),(144,120),(112,80),(112,40)]);ray(g,100,132,62,88,30,3);g.fill(q.buffer(8),K);g.contour(q,6,S,(0,0));g.fill(q.buffer(-8).intersection(box(0,112,200,200)));stip(g,q.buffer(-9).intersection(box(0,112,200,200)),lambda p:np.full(len(p),.35),120,(2,4),7);sl(g,[(80,38),(120,38)],8)
crop('paracelsus','20p',.2,.34,.32)
crop('blackwell','20p',.62,.1,.32)
crop('vesalius','21p',.2,.12,.44)
@ic
def caputmort(g):g.fill(c_(100,82,56));g.fill(P([(68,120),(132,120),(126,158),(74,158)]));[g.fill(c_(100+s*22,84,13),K) for s in(1,-1)];g.fill(Pg((100,100),(108,116),(92,116)),K);[sl(g,[(x,136),(x,158)],4,K) for x in(86,100,114)];sl(g,[(100,166),(100,192)],7);sl(g,[(84,180),(116,180)],7)
@ic
def helix(g):
    y=np.linspace(12,188,80);t=(y-12)/176*3.2*pi;[sl(g,[(100+42*np.sin(a),b),(100-42*np.sin(a),b)],3) for a,b in zip(t[2::5],y[2::5]) if abs(np.sin(a))>.2]
    for s in(1,-1):
        p=np.c_[100+s*42*np.sin(t),y]
        for i in range(0,79):
            pass
        g.ribs([(p,np.full(80,9.))],S)
@ic
def worm(g):
    y=np.linspace(50,150,140);t=(y-50)/100*8*pi;p=np.c_[118+38*np.cos(t),y+7*np.sin(t)];g.ribs([(np.vstack([[(40,40)],[(120,34)],p,[(170,176)]]),np.full(143,6.))],S);g.contour(box(66,44,176,162),4,S,(0,0));g.fill(P([(22,60),(40,30),(58,60),(62,96),(40,110),(18,96)]));flame(g,40,150,30)
@ic
def saturn(g):
    g.fill(c_(100,100,44));p=A(arc(0,0,86,24,0,2*pi,90));r=lambda p:p@A([[np.cos(-.35),np.sin(-.35)],[-np.sin(-.35),np.cos(-.35)]])+100;f=A(arc(0,0,86,24,-.1,pi+.1,50));b=A(arc(0,0,86,24,pi+.5,2*pi-.5,40));g.ribs([(r(A(arc(0,0,86,24,pi-.1,pi+1.02,20))),np.full(20,8.)),(r(A(arc(0,0,86,24,2*pi-1.02,2*pi+.1,20))),np.full(20,8.))],S);g.ribs([(r(f),np.full(50,17.))],K);g.ribs([(r(f),np.full(50,8.))],S);stars(g,[(36,34,11),(168,168,12)])
@ic
def kepler(g):
    rg(g,100,100,84,5);sl(g,[(100+84*np.cos(a),100+84*np.sin(a)) for a in np.arange(pi/4,7.2,pi/2)],4);rg(g,100,100,59,4);sl(g,[(100+59*np.cos(a),100+59*np.sin(a)) for a in np.arange(-pi/2,4.8,2*pi/3)],4);rg(g,100,100,29,4);g.fill(c_(100,100,9));[g.fill(c_(100+r*np.cos(a),100+r*np.sin(a),6)) for r,a in((84,.3),(59,2.4),(29,4.4))]
crop('mercurius','24c',.12,.1,.4)
@ic
def hydra7(g):
    g.fill(P([(60,186),(56,150),(80,128),(120,128),(144,150),(140,186)]))
    for i,a in enumerate(np.linspace(-1.15,1.15,7)):e=(100+78*np.sin(a),100-62*np.cos(a)*(1.05 if i%2 else .84));ln(g,[(100+a*16,142),(100+a*34,108),(e[0]-a*6,e[1]+22),e],8);d=1 if a>=0 else -1;g.fill(el_(e[0]+d*5,e[1]-2,11,6.6,d*12));g.fill(c_(e[0]+d*5,e[1]-4,2),K)
    ln(g,[(140,176),(170,170),(178,146),(166,136)],8,e=(1,.2))
@ic
def cipher(g):
    g.fill(P([(28,20),(172,24),(176,180),(30,184)]));sg=lambda x,y,f:f(x,y)
    rg(g,58,54,13,4,K);g.fill(c_(58,54,3.4),K);g.fill(c_(100,54,13).difference(c_(107,51,11)),K);rg(g,142,50,9,4,K);sl(g,[(142,59),(142,74)],4,K);sl(g,[(134,67),(150,67)],4,K);sl(g,[(48,112),(68,112),(58,92),(48,112)],4,K);sl(g,[(58,112),(58,126)],4,K);sl(g,[(51,119),(65,119)],4,K);rg(g,100,106,10,4,K);sl(g,[(86,106),(114,106)],4,K);sl(g,[(132,92),(152,92),(142,112),(132,92)],4,K);ln(g,[(46,152),(58,144),(70,156),(58,166),(48,158)],4,K);sl(g,[(90,146),(110,166)],4,K);sl(g,[(110,146),(90,166)],4,K);sl(g,[(130,146),(154,146),(130,166),(154,166),(130,146)],4,K)
crop('bureus','25c',.3,.3,.4)
@ic
def gemini(g):
    glyphs(g,2,100,118,88,11);stars(g,[(62,28,18),(138,28,14)])
crop('fixedvol','26c',.1,.22,.42)
@ic
def ithink(g):
    ln(g,[(96,186),(100,150),(92,120)],6);[ln(g,p,4.6,e=(1,.6)) for p in([(92,120),(60,96),(40,60)],[(92,120),(100,84),(92,44)],[(100,150),(140,126),(166,90)],[(60,96),(34,96),(18,84)],[(98,84),(126,70),(136,42)],[(140,126),(168,130),(184,120)],[(48,76),(64,54),(66,34)],[(152,110),(150,84),(156,62)])];[sl(g,[(x-7,y-3),(x+7,y+1)],4) for x,y in((40,58),(92,42),(166,88),(136,40),(66,32),(156,60))];rg(g,96,188,6,3)
@ic
def arbordianae(g):
    def br(x,y,a,L,n):
        if n<0:return
        e=(x+L*np.cos(a),y+L*np.sin(a));sl(g,[(x,y),e],1.6+n*1.1);[br(x+(e[0]-x)*k,y+(e[1]-y)*k,a+s*pi/3,L*.56,n-1) for k in(.4,.7,1) for s in(1,-1)];br(*e,a,L*.6,n-1)
    g.contour(P([(84,16),(84,40),(40,90),(44,166),(100,184),(156,166),(160,90),(116,40),(116,16)]),5,S,(0,0));br(100,170,-pi/2,52,3)
crop('greywolf','28c',.28,.3,.44)
@ic
def lupus(g):wolf(g,20,.62,0);moonc(g,150,40,20);stars(g,[(40,36,14),(28,110,9),(176,110,10),(100,26,8)])
@ic
def leonotes(g):
    g.fill(P([(26,24),(176,20),(178,178),(24,182)]));[ln(g,[(108,y),(136,y+1),(166,y-1)],2.6,K) for y in range(38,96,9)];[ln(g,[(36,y),(66,y+1),(94,y-1)],2.6,K) for y in range(128,172,9)];rg(g,64,72,30,3,K);sl(g,[(34,72),(94,72)],2,K);sl(g,[(64,42),(64,102)],2,K);b=P([(140,116),(162,128),(150,140),(170,156),(138,148),(118,164),(126,140),(112,128)]);g.contour(b,3,K,(0,0))
@ic
def mendeleev(g):
    for r in range(4):
        for c in range(5):
            if (r,c) in((2,3),(3,1)):g.contour(box(20+c*33,34+r*34,46+c*33,62+r*34),2.4,S,(0,0));continue
            q=box(20+c*33,34+r*34,46+c*33,62+r*34);g.fill(q);sl(g,[(26+c*33,43+r*34),(38+c*33,43+r*34)],4,K);sl(g,[(26+c*33,53+r*34),(34+c*33,53+r*34)],2.6,K)
@ic
def firmament(g):
    p=A(arc(98,170,86,130,pi,2*pi,70));g.ribs([(p,np.full(70,7.))],S);dome=Polygon(arc(98,170,82,126,pi,2*pi,60)).intersection(box(8,8,192,170));sl(g,[(10,170),(190,170)],5);stars(g,[(60,90,12),(100,72,10),(130,110,8),(40,130,8),(86,120,7)]);[ln(g,[(196,60+i*24),(170-i*0,40+i*20)],0.1) for i in(0,)];g.fill(P([(120,170),(128,148),(150,138),(166,144),(168,170)]));g.fill(c_(176,136,9));ln(g,[(166,150),(190,140)],6);[rg(g,184,60,r,3) for r in(6,14)];sl(g,[(150,34),(190,30)],3)
@ic
def zodiacman(g):
    g.fill(c_(100,34,15));g.fill(P([(82,52),(118,52),(116,112),(84,112)]));[ln(g,[(100+s*16,58),(100+s*46,76),(100+s*66,58)],11) for s in(1,-1)];[ln(g,[(100+s*9,110),(100+s*20,184)],14,sm=False) for s in(1,-1)]
    for i,x,y in((0,58,24),(1,142,30),(4,34,108),(7,166,112),(11,60,176),(9,146,170)):glyphs(g,i,x,y,20,3.6)
@ic
def pasteur(g):
    for s in(1,-1):q=Pg(*[(100+s*a,b) for a,b in((16,70),(52,40),(84,62),(84,140),(50,166),(16,142))]);g.fill(q);sl(g,[(100+s*16,70),(100+s*50,88),(100+s*84,62)],3.4,K);sl(g,[(100+s*50,88),(100+s*50,166)],3.4,K);g.fill(Pg(*[(100+s*a,b) for a,b in((16,70),(33,79),(16,96))]),K)
    [sl(g,[(100,y),(100,y+9)],3) for y in range(22,184,18)]
@ic
def asabove(g):tri(g,100,72,46,1,0,7);tri(g,100,132,46,-1,0,7);g.fill(c_(100,72,7));g.fill(c_(100,132,7));stars(g,[(34,36,12),(166,36,12),(34,166,12),(166,166,12)])
crop('cajal1','32c',.32,.1,.36)
crop('cajal2','32c',.34,.5,.3)
crop('golgi','32c',.06,.6,.32)
crop('purkinje','32c',.12,.12,.34)
crop('rad1','33c',.28,.26,.36)
crop('rad2','33c',.06,.06,.24)
@ic
def glassskel(g):
    rg(g,100,100,60,5);rg(g,100,100,36,4);rg(g,100,100,14,4);[sl(g,[(100+14*np.cos(a),100+14*np.sin(a)),(100+88*np.cos(a),100+88*np.sin(a))],4) for a in np.arange(0,6.2,pi/4)];[g.fill(c_(100+48*np.cos(a),100+48*np.sin(a),4.4)) for a in np.arange(pi/8,6.3,pi/8)]
@ic
def binetgate(g):
    g.fill(P([(28,186),(36,120),(60,78),(100,58),(140,78),(164,120),(172,186)]));g.fill(P([(66,186),(68,136),(100,104),(132,136),(134,186)]),K);g.fill(P([(86,62),(100,18),(114,62)]));[g.fill(c_(x,y,4.6),K) for x,y in((52,130),(148,130),(64,104),(136,104),(84,86),(116,86),(48,158),(152,158))];[ln(g,[(x,186),(x,150),(x+(4 if x<100 else -4),120)],8) for x in(16,184)]
crop('zod1','34c',.3,.02,.3)
crop('zod2','34c',.36,.34,.3)
@ic
def babylon(g):
    g.fill(P([(30,30),(168,24),(176,170),(100,182),(26,172)]));r=np.random.default_rng(6)
    for y in range(46,170,17):
        for x in range(42,160,15):
            if r.random()<.85:a=r.choice([0,pi/2,.8]);d=A([np.cos(a),np.sin(a)])*10;g.fill(Pg((x-4,y-4),(x+4,y-4),(x,y+2)),K);sl(g,[(x,y),(x+d[0]*.8,y+d[1]*.8)],2.2,K)
@ic
def precession(g):
    glyphs(g,0,62,92,44,8);glyphs(g,11,142,92,40,8);p=A(arc(100,124,56,44,.3,pi-.3,30));g.ribs([(p,np.full(30,5.))],S);g.fill(Pg((166,142),(142,132),(148,154)));stars(g,[(100,34,13)])
@ic
def alembic(g):
    g.fill(P([(30,150),(34,112),(56,96),(58,66),(74,40),(92,66),(94,96),(116,112),(120,150),(75,170)]));ln(g,[(88,56),(132,74),(164,124)],9,e=(1,.6));g.fill(P([(146,132),(182,132),(186,170),(142,170)]));sl(g,[(40,136),(112,136)],3.4,K);flame(g,75,196,22);g.fill(P([(162,118),(167,128),(162,132),(157,128)]))
@ic
def bainmarie(g):
    g.fill(P([(24,96),(176,96),(168,150),(140,166),(60,166),(32,150)]));g.fill(P([(66,60),(134,60),(128,122),(72,122)]).buffer(5),K);g.fill(P([(66,60),(134,60),(128,122),(72,122)]));sl(g,[(54,58),(146,58)],7);[ln(g,[(36,112),(48,108),(60,112)],3,K),ln(g,[(140,112),(152,108),(164,112)],3,K)];[flame(g,x,196,24) for x in(70,100,130)];[ln(g,[(x,46),(x-5,34),(x+5,24),(x,12)],3.4,e=(.3,.3)) for x in(86,114)]
@ic
def newton(g):
    g.fill(P([(20,36),(98,46),(98,176),(20,164)]));g.fill(P([(180,36),(102,46),(102,176),(180,164)]));[ln(g,[(30,y),(60,y+3),(90,y+6)],3,K) for y in range(56,158,13)];tri(g,0,0,.001,1,0,.1);q=[(141,70),(162,106),(120,108),(141,70)];sl(g,q,4,K);sl(g,[(141,108),(141,128)],4,K);sl(g,[(131,118),(151,118)],4,K);rg(g,141,146,9,4,K)
crop('elements','35c',.04,.04,.26)
crop('sungold','36c',.46,.22,.36)
@ic
def sevendays(g):
    for i in range(7):t=-pi/2+i*2*pi/7;x,y=100+66*np.cos(t),100+66*np.sin(t);rg(g,x,y,19,4.4)
    P7=[(100+66*np.cos(-pi/2+i*2*pi/7),100+66*np.sin(-pi/2+i*2*pi/7)) for i in range(7)];g.fill(c_(*P7[0],6));x,y=P7[1];g.fill(c_(x,y,10).difference(c_(x+5,y-2,8)));x,y=P7[2];sl(g,[(x-7,y+7),(x+7,y-7)],4);x,y=P7[3];sl(g,[(x,y-9),(x,y+9)],4);sl(g,[(x-8,y),(x+8,y)],4);x,y=P7[4];sl(g,[(x-7,y-6),(x+6,y-6),(x-6,y+7),(x+7,y+7)],4);x,y=P7[5];rg(g,x,y,7,4);x,y=P7[6];sl(g,[(x-5,y-9),(x-5,y+8)],4);sl(g,[(x-5,y),(x+7,y)],4);stars(g,[(100,100,26)])
@ic
def eclipse(g):ray(g,100,100,52,90,36,4);g.fill(c_(100,100,50));g.fill(c_(100,100,44),K);stars(g,[(26,40,10),(176,150,12)])
crop('sulfmerc','36c',.26,.69,.29)
crop('tychocomet','37c',.18,.1,.4)
@ic
def halley(g):
    p=af.rotate(Polygon(arc(100,100,86,40,0,2*pi,80)),-24,origin=(100,100));q=A(p.exterior.coords);g.ribs([(q,np.full(len(q),3.4))],S);g.fill(c_(166,70,11));ray(g,166,70,14,24,10,3);x,y=30,116;g.fill(c_(x,y,8));[ln(g,[(x-2,y+i*3),(x+30,y+14+i*9)],3,e=(1,.1)) for i in(-1,0,1)];rg(g,166,70,30,2)
@ic
def bayeux(g):
    [sl(g,[(10,y),(190,y)],4) for y in(22,178)];[sl(g,[(x,26),(x+8,34),(x+16,26)],3) for x in range(12,186,20)];[sl(g,[(x,174),(x+8,166),(x+16,174)],3) for x in range(12,186,20)];stars(g,[(140,66,24)]);[ln(g,[(126,66+i*5),(70,60+i*12)],4,e=(1,.2)) for i in(-1,0,1)]
    for x in(36,62,88):g.fill(c_(x,102,8));g.fill(P([(x-10,112),(x+10,112),(x+12,152),(x-12,152)]));ln(g,[(x+4,118),(x+24,96)],5)
@ic
def cometpills(g):
    g.fill(P([(66,62),(134,62),(142,84),(142,180),(58,180),(58,84)]));g.fill(box(70,38,130,60));g.fill(box(66,98,134,150),K);g.fill(c_(84,124,9));[ln(g,[(92,121+i*3),(126,116+i*8)],3,e=(1,.2)) for i in(-1,0,1)];[g.fill(c_(x,y,8)) for x,y in((164,174),(180,160),(36,176))]
names=list(I);N=8;rows=-(-len(names)//N);z=176;out=[]
for k in names:
    g=G()
    try:I[k](g)
    except Exception as e:print('FAIL',k,repr(e))
    out.append(''.join(g.o))
blob='M8 14Q60 6 104 10T192 9Q196 60 191 104T193 191Q140 195 98 191T9 192Q5 140 9 98T8 14Z'
def art(k):
    if k not in CROP:return ''
    n,x,y,s=CROP[k];im=Image.open(f'../art/{n}.webp').convert('RGB');W=im.width;im=im.crop((int(x*W),int(y*W),int((x+s)*W),int((y+s)*W))).resize((400,400),Image.LANCZOS);b=io.BytesIO();im.save(b,'PNG');return f'<clipPath id="c{k}"><path d="{blob}"/></clipPath><image clip-path="url(#c{k})" width="200" height="200" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'+(f'<path d="{blob}" fill="none" stroke="{K}" stroke-width="5"/>' if n[-1]=='p' or n=='32c' else '')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*200} {rows*200}" width="{N*z}" height="{rows*z}">'+''.join(f'<g transform="translate({i%N*200} {i//N*200})"><rect width="200" height="200" fill="{S}"/><path d="{blob}" fill="{K}"/>{art(names[i])}<g transform="translate(9 9) scale(.91)">{o}</g></g>' for i,o in enumerate(out))+'</svg>'
from playwright.sync_api import sync_playwright as PW
with PW() as p:
    b=p.chromium.launch();q=b.new_page(viewport={'width':N*z,'height':rows*z});q.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);q.wait_for_timeout(700);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
im.save('../art/bits-b1.webp',quality=80,method=6);h=rows*z//2;im.crop((0,0,N*z,h)).save('/tmp/x0.png');im.crop((0,h,N*z,rows*z)).save('/tmp/x1.png')
import json;json.dump(names,open('bits4.json','w'));print(len(names),rows,os.path.getsize('../art/bits-b1.webp'))
