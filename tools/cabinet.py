# The extra chapter: old science, alchemy and the sky. Nights 32 to 37.
exec(open('pen.py').read())
def sgn(g,p,w=11,c=S,sm=False):g.ink([tuple(map(float,z)) for z in p],w,c,ends=(1,1),sm=sm)
def ringc(g,x,y,r,w,c=S):p=A(C(x,y,r).exterior.coords);g.ribs([(p,np.full(len(p),float(w)))],c)
def rays(g,x,y,a,b,n,w=5,keep=None,seed=1,c=S):
    r=R_(seed);L=[]
    for t in np.linspace(0,2*pi,n,endpoint=False):
        e=b*r.uniform(.86,1.1);q=[(x+a*np.cos(t),y+a*np.sin(t)),(x+e*np.cos(t),y+e*np.sin(t))]
        if keep is None or keep(t):L.append((A(q),A([w,.6])))
    g.ribs(L,c)
def black(g,seed=1):
    r=R_(seed+50);o=lambda n:np.repeat(r.normal(0,3.4,n),2)[:n];n=70;u=np.linspace(26,974,n);e=[np.c_[u,26+o(n)],np.c_[974+o(n),u],np.c_[u[::-1],974+o(n)],np.c_[26+o(n),u[::-1]]]
    g.fill(box(0,0,1000,1000),S);g.fill(Polygon(np.vstack(e)).buffer(0),K);r=R_(seed);L=[]
    for _ in range(210):
        s=r.integers(4);u=r.uniform(40,960);d=34+abs(r.normal(0,9));l=r.uniform(10,46);p=[(u,d),(u+l,d+r.normal(0,2))];q=[(a,b) if s==0 else (a,1000-b) if s==1 else (b,a) if s==2 else (1000-b,a) for a,b in p];L.append((A(q),A([3.4,.8])))
    g.ribs(L,S)
# 32 a Purkinje cell after Cajal, grown with a space filling rule
def grow(root,pts,step=5,inf=60,kill=7.5,it=400,start=()):
    nodes=[A(root,float)];par_=[-1]
    for s in start:
        prev=0
        for q in res([root,s],step)[1:]:nodes.append(q);par_.append(prev);prev=len(nodes)-1
    pts=A(pts,float)
    for _ in range(it):
        if not len(pts):break
        T=cKDTree(nodes);d,i=T.query(pts);k=d<inf
        if not k.any():inf*=1.3;continue
        new={}
        for q,n,dd in zip(pts[k],i[k],d[k]):new.setdefault(n,[]).append((q-nodes[n])/dd)
        add=[]
        for n,v in new.items():
            u=np.sum(v,0);m=np.hypot(*u)
            if m<.35:continue
            q=nodes[n]+u/m*step
            if T.query(q)[0]>step*.55:add.append((q,n))
        if not add:break
        for q,n in add:nodes.append(q);par_.append(n)
        d,_i=cKDTree(nodes).query(pts);pts=pts[d>kill]
    return A(nodes),par_
def tree_(g,nodes,par_,w0=1.5,pw=.42,mx=30,c=K,jit=.0):
    n=len(nodes);ch=[[] for _ in range(n)];cnt=np.ones(n)
    for i in range(n-1,0,-1):cnt[par_[i]]+=cnt[i];ch[par_[i]].append(i)
    w=np.minimum(mx,w0*cnt**pw);L=[];st=[(0,c_) for c_ in ch[0]]
    while st:
        a,b=st.pop();q=[a,b]
        while ch[q[-1]]:
            k=sorted(ch[q[-1]],key=lambda z:-cnt[z]);st+= [(q[-1],z) for z in k[1:]];q.append(k[0])
        P_=nodes[q];ww=w[q].copy();ww[0]=min(ww[0],ww[1]*1.25)
        if len(q)>3:
            sp=spl(P_,n=3);ww=np.interp(np.linspace(0,1,len(sp)),np.linspace(0,1,len(q)),ww);L.append((sp,ww))
        else:L.append((P_,ww))
    g.ribs(L,c);return L
def fan(r,n):
    o=[]
    while len(o)<n:
        x,y=r.uniform(130,870),r.uniform(100,600);u=(x-500)/370;top=110+90*u*u+22*np.sin(x*.03);bot=560-150*abs(u)**1.4+20*np.sin(x*.05)
        if top<y<bot:o.append((x,y))
    return o
def neuron(ab=None):
    r=R_(12);nodes,pr=grow((500,640),fan(r,9000),start=((490,560),(400,500),(600,505)));return nodes,pr
def n32():
    nodes,pr=neuron();soma=P([(500,612),(526,640),(540,690),(526,734),(500,752),(474,734),(460,690),(474,640)])
    def a(g):
        for y in(560,770):sgn(g,[(120,y),(880,y)],5,K)
        g.contour(P([(500,600),(300,520),(130,330),(170,170),(500,100),(830,170),(870,330),(700,520)]),9,l=(0,0));g.contour(C(500,690,62),9,l=(0,0));[sgn(g,q,8,K) for q in([(500,630),(500,120)],[(500,630),(230,250)],[(500,630),(770,250)],[(500,752),(500,930)])]
    step(32,'a',a)
    def b(g):
        r=R_(5);N,p=grow((500,640),fan(r,230),step=16,inf=130,kill=34,start=((490,560),(400,500),(600,505)));tree_(g,N,p,7,.3,34);tree_(g,N,p,1.2,.62,20,S) if 0 else None;g.fill(soma);g.contour(soma,12,l=(0,0));pen(g,[(500,752),(502,840),(490,940)],10,e=(1,.6))
    step(32,'b',b)
    g=G();frame(g,'XXXII','Cellula nervosa');L=tree_(g,nodes,pr,1.15,.42,30);R=R_(8);sp=[]
    for p,w in L:
        if w.max()<3 and len(p)>4:
            q=res(p,5);n=nrm(q)
            for i in range(1,len(q)):
                for s in(1,-1):
                    if R.random()<.55:sp.append([q[i],q[i]+n[i]*s*R.uniform(3.4,5.6)])
    pens(g,sp,1.1,(1,1));g.fill(soma,K);[pen(g,[(z,650),(z-3,690),(z,730)],1.4,c=S) for z in(478,484)]
    ax=res(spl([(500,745),(503,790),(494,840),(500,890)]),4);g.ribs([(ax,np.linspace(12,4,len(ax)))],K);[pen(g,p,2.2,e=(1,.3)) for p in([(498,822),(440,800),(380,818),(300,800)],[(500,860),(580,836),(660,850),(730,828)])]
    for x,y,s in((170,720,1),(230,770,2),(800,730,3),(860,780,4),(720,770,5),(140,810,6)):
        R=R_(s);g.fill(E_(x,y,9,8),K)
        for a_ in(.5,2.1,3.6,5.2):
            e=(x+34*np.cos(a_),y+26*np.sin(a_));pen(g,[(x,y),((x+e[0])/2+4,(y+e[1])/2-4),e],2.4,e=(1,.6));[pen(g,[e,(e[0]+9*np.cos(a_+z),e[1]+9*np.sin(a_+z))],1.6,e=(1,.6)) for z in(-.9,-.3,.3,.9)]
        pen(g,[(x,y),(x+R.uniform(-8,8),y-90),(x+R.uniform(-14,14),620)],1.1,e=(1,1))
    pen(g,[(70,612),(220,606),(380,612)],1,e=(1,1));pen(g,[(620,612),(800,606),(930,612)],1,e=(1,1))
    lead(g,(528,700),(640,680),'a',dx=14,dy=8);lead(g,(300,330),(110,400),'b',dx=-14,dy=8);lead(g,(502,880),(570,892),'c',dx=14,dy=8);txt(g,84,176,'A',34,False);txt(g,84,740,'B',34,False);g.save('32c')
def n33():
    from scipy.spatial import SphericalVoronoi
    N=150;i=np.arange(N)+.5;ph=np.arccos(1-2*i/N);th=pi*(1+5**.5)*i;V=np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)];a,b=.5,.35;Rx=A([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Ry=A([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);V=V@Rx@Ry;sv=SphericalVoronoi(V,1,[0,0,0]);sv.sort_vertices_of_regions()
    cx,cy,R=500,480,235;spk=[t for t in np.linspace(0,2*pi,12,endpoint=False)]
    def a(g):
        g.contour(C(cx,cy,R),9,l=(0,0));g.contour(C(cx,cy,96),6,l=(0,0));[sgn(g,[(cx+R*np.cos(t),cy+R*np.sin(t)),(cx+400*np.cos(t),cy+400*np.sin(t))],7,K) for t in spk[::2]]
        for r_ in(-2,-1,0,1,2):
            for c in(-2,-1,0,1,2):
                x,y=cx+c*78+(r_%2)*39,cy+r_*68
                if np.hypot(x-cx,y-cy)<R-34:g.contour(Point(x,y).buffer(38,quad_segs=1.5 if 0 else 2),4,l=(0,0))
    step(33,'a',a)
    def cells(sh,mx,zmin=.02):
        o=[]
        for r_ in sv.regions:
            v=sv.vertices[r_];z=v[:,2].mean()
            if z<zmin:continue
            q=Polygon(np.c_[cx+v[:,0]*R,cy-v[:,1]*R]);q=af.scale(q,sh,sh).buffer(-1.5)
            q=q.buffer(-2).buffer(2)
            if q.area>90 and q.geom_type=="Polygon":o.append((z,q))
        return o
    def spines(g,c,o):
        for j,t in enumerate(spk):
            L=(400,300)[j%2];p=A([(cx+(R-6)*np.cos(t),cy+(R-6)*np.sin(t)),(cx+L*np.cos(t),cy+L*np.sin(t))]);p=res(p,6);w=np.interp(np.linspace(0,1,len(p)),[0,.12,.2,1],[46,26,24,1]);
            if o:g.ribs([(p,w+9)],K)
            g.ribs([(p,w)],c);
            if c==S or o:g.ribs([(p[2:-6]+A([-np.sin(t),np.cos(t)])*3.4,w[2:-6]*.26)],K)
            if L==400:
                m=p[len(p)//2];[pen(g,[m,m+A([np.cos(t+s*.9),np.sin(t+s*.9)])*46],9,c=c,e=(1,.1)) for s in(1,-1)]
    def b(g):spines(g,S,True);g.fill(C(cx,cy,R));g.contour(C(cx,cy,R),13,l=(0,0));[g.contour(q,7,l=(0,0)) for z,q in cells(.78,0,.1)]
    step(33,'b',b)
    g=G();black(g,3);rays(g,cx,cy,300,470,120,3,seed=3);g.fill(C(cx,cy,268),K);[g.fill(ribbon(A([(cx+230*np.cos(t),cy+230*np.sin(t)),(cx+(420,320)[j%2]*np.cos(t),cy+(420,320)[j%2]*np.sin(t))]),[70,16]),K) for j,t in enumerate(spk)];spines(g,S,False)
    q=C(cx,cy,R);g.fill(q);g.contour(q,3)
    for z,c in cells(.74,0):
        g.fill(c,K);ce=c.centroid;inn=af.translate(af.scale(c,.72,.72),2,3)
        if c.area>240:g.contour(inn,2.2,S,(-.7,-.7));stip(g,af.translate(af.scale(c,.45,.45),1,2),lambda p:np.full(len(p),.5),20,(1.3,2.6),5,int(ce.x),S)
    stip(g,q,lambda p:lit(cx-10,cy-10,R*1.02,-.12,1.7)(p),9000,(1.6,4),4.2)
    r=R_(4)
    for i in range(34):
        x,y=r.uniform(70,930,2)
        if np.hypot(x-cx,y-cy)>440:s=r.uniform(4,9);g.contour(C(x,y,s),2,S,(0,0))
    for x,y in((130,150),(870,150),(130,850),(870,850)):
        k=C(x,y,48);g.fill(k.buffer(6),K);ringc(g,x,y,46,5);ringc(g,x,y,16,4);[sgn(g,[(x+16*np.cos(t),y+16*np.sin(t)),(x+45*np.cos(t),y+45*np.sin(t))],3.4) for t in np.linspace(0,2*pi,12,endpoint=False)];[g.fill(C(x+31*np.cos(t+.26),y+31*np.sin(t+.26),4)) for t in np.linspace(0,2*pi,12,endpoint=False)]
    g.save('33c')
arc=lambda x,y,rx,ry,a,b,n=24:[(x+rx*np.cos(t),y+ry*np.sin(t)) for t in np.linspace(a,b,n)]
GL=[# glyphs in a unit box, y down
 [arc(-.24,-.2,.24,.24,pi*.9,2*pi)+[(0,.6)],arc(.24,-.2,.24,.24,pi*.1,-pi)+[(0,.6)]],
 [arc(0,.2,.36,.36,0,2*pi),arc(0,-.52,.42,.36,.15,pi-.15)],
 [arc(0,-.95,.6,.45,.7,pi-.7),arc(0,.95,.6,.45,-.7,-pi+.7),[(-.2,-.52),(-.2,.52)],[(.2,-.52),(.2,.52)]],
 [arc(-.26,-.14,.17,.17,0,2*pi),arc(0,.1,.46,.42,-2.75,-.5),arc(.26,.14,.17,.17,0,2*pi),arc(0,-.1,.46,.42,.4,2.65)],
 [arc(-.26,.12,.19,.19,0,2*pi),[(-.12,0),(-.3,-.3),(-.1,-.56),(.2,-.5),(.26,-.2),(.1,.2),(.14,.5),(.38,.5)]],
 [[(-.5,-.45),(-.4,-.35),(-.4,.45)],[(-.4,-.3),(-.24,-.48),(-.12,-.34),(-.12,.45)],[(-.12,-.3),(.04,-.48),(.16,-.34),(.16,.36),(.4,.62)],[(.16,-.1),(.4,-.2),(.42,.1),(.02,.58)]],
 [[(-.5,.46),(.5,.46)],[(-.5,.2),(-.16,.2)]+arc(0,-.08,.3,.3,2.2,2*pi+.94)+[(.16,.2),(.5,.2)]],
 [[(-.52,-.45),(-.42,-.35),(-.42,.42)],[(-.42,-.3),(-.27,-.48),(-.14,-.34),(-.14,.42)],[(-.14,-.3),(.02,-.48),(.15,-.34),(.15,.36),(.3,.5),(.52,.36)],[(.36,.3),(.54,.33),(.5,.52)]],
 [[(-.45,.5),(.45,-.48)],[(.05,-.48),(.45,-.48),(.45,-.08)],[(-.3,-.02),(.06,.36)]],
 [[(-.5,-.4),(-.3,-.44),(-.22,.2),(-.2,.34)],[(-.22,-.1),(-.02,-.44),(.1,-.2),(.1,.3),(-.06,.6)],arc(.28,.26,.18,.18,-pi,pi)],
 [[(-.5,-.08),(-.28,-.3),(-.12,-.06),(.08,-.3),(.24,-.06),(.46,-.3)],[(-.5,.32),(-.28,.1),(-.12,.34),(.08,.1),(.24,.34),(.46,.1)]],
 [arc(-.72,0,.42,.6,-1.1,1.1),arc(.72,0,.42,.6,pi-1.1,pi+1.1),[(-.42,0),(.42,0)]]]
ZN='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
def glyph(g,i,x,y,k,w=9,c=S,rot=0):
    ca,sa=np.cos(rot),np.sin(rot)
    for p in GL[i]:
        q=A(p)*k;q=np.c_[x+q[:,0]*ca-q[:,1]*sa,y+q[:,0]*sa+q[:,1]*ca];q=res(q,3);g.ribs([(q,np.full(len(q),float(w)))],c);[g.fill(C(*e,w/2),c) for e in(q[0],q[-1])]
def sunface(g,x,y,r,rayn=16,face=True,b=1.62):
    for i in range(rayn):
        t=2*pi*i/rayn;u=A([np.cos(t),np.sin(t)]);v=A([-u[1],u[0]])
        if i%2==0:q=Polygon([A([x,y])+u*r*1.08+v*r*.17,A([x,y])+u*r*b,A([x,y])+u*r*1.08-v*r*.17]);g.fill(q);g.fill(Polygon([A([x,y])+u*r*1.1+v*r*.12,A([x,y])+u*r*(b-.1),A([x,y])+u*r*1.1]),K)
        else:
            s=np.linspace(0,1,30);p=A([x,y])+np.outer(r*(1.08+(b-1.12)*s),u)+np.outer(r*.075*np.sin(s*2.2*pi),v);g.ribs([(p,r*.15*(1-s)+.6)],S)
    q=C(x,y,r);g.fill(q);
    if face:facef(g,x,y,r)
def facef(g,x,y,r,c=K,d=S):
    T=lambda p:[(x+a*r,y+b*r) for a,b in p];w=r*.045
    for s in(1,-1):
        g.ink(T([(s*.14,-.22),(s*.3,-.34),(s*.52,-.27)]),w*1.3,c,ends=(1,.2));e=P(T([(s*.16,-.1),(s*.3,-.18),(s*.46,-.1),(s*.3,-.03)]));g.fill(e,c);g.fill(C(x+s*.3*r,y-.105*r,r*.045),d);g.ink(T([(s*.18,.02),(s*.32,.06),(s*.46,.0)]),w*.6,c,ends=(.2,.2))
        g.eng(C(x+s*.5*r,y+.2*r,r*.19),par(.8*s,r*.055,cx=x+s*.5*r,cy=y+.2*r,R=r*.4),lambda p:np.full(len(p),.6),r*.03,c)
    g.ink(T([(.12,-.22),(.07,.02),(.13,.2),(.0,.25),(-.12,.2)]),w,c,ends=(.2,.6));g.fill(P(T([(-.27,.44),(-.1,.39),(0,.42),(.1,.39),(.27,.44),(.1,.55),(-.1,.55)])),c);g.ink(T([(-.24,.445),(0,.46),(.24,.445)]),w*.5,d,ends=(.2,.2));g.ink(T([(-.12,.68),(0,.72),(.12,.68)]),w*.8,c,ends=(.1,.1))
def n34():
    cx=cy=500
    def a(g):[g.contour(C(cx,cy,r),8,l=(0,0)) for r in(430,320,150)];[sgn(g,[(cx+320*np.cos(t),cy+320*np.sin(t)),(cx+430*np.cos(t),cy+430*np.sin(t))],7,K) for t in np.linspace(0,2*pi,12,endpoint=False)];[sgn(g,[(cx-430*np.cos(t),cy-430*np.sin(t)),(cx+430*np.cos(t),cy+430*np.sin(t))],2.5,K) for t in(0,pi/2)]
    step(34,'a',a)
    def b(g):
        [g.contour(C(cx,cy,r),w,l=(0,0)) for r,w in((430,12),(320,10),(118,10))];[sgn(g,[(cx+320*np.cos(t),cy+320*np.sin(t)),(cx+430*np.cos(t),cy+430*np.sin(t))],9,K) for t in np.linspace(0,2*pi,12,endpoint=False)]
        for i in range(12):t=-pi/2-(i+.5)*pi/6;glyph(g,i,cx+375*np.cos(t),cy+375*np.sin(t),62,8,K)
        [sgn(g,[(cx+130*np.cos(t),cy+130*np.sin(t)),(cx+190*np.cos(t),cy+190*np.sin(t))],10,K) for t in np.linspace(0,2*pi,16,endpoint=False)];facef(g,cx,cy,118)
    step(34,'b',b)
    g=G();black(g,5);r=R_(9);rays(g,cx,cy,462,640,150,4,seed=5);g.fill(C(cx,cy,458),K)
    ringc(g,cx,cy,446,9);ringc(g,cx,cy,430,3);ringc(g,cx,cy,318,4);ringc(g,cx,cy,304,8);[sgn(g,[(cx+431*np.cos(t),cy+431*np.sin(t)),(cx+(441 if i%5 else 446)*np.cos(t),cy+(441 if i%5 else 446)*np.sin(t))],2) for i,t in enumerate(np.linspace(0,2*pi,180,endpoint=False))]
    an=C(cx,cy,424).difference(C(cx,cy,324))
    for i in range(12):
        t0=-pi/2-i*pi/6;sec=Polygon([(cx,cy)]+arc(cx,cy,700,700,t0,t0-pi/6,12)).intersection(an).buffer(-5);t=t0-pi/12;x,y=cx+374*np.cos(t),cy+374*np.sin(t);inv=i%2==0
        if inv:g.fill(sec);g.eng(sec.difference(C(x,y,47)),[A(arc(cx,cy,q,q,t0,t0-pi/6,30)) for q in np.arange(326,424,6)],lambda p:np.clip((np.hypot(p[:,0]-x,p[:,1]-y)-44)/40,0,.75),4.6);glyph(g,i,x,y,58,9,K)
        else:g.contour(sec,3,l=(0,0),c=S);stip(g,sec.difference(C(x,y,46)),lambda p:np.clip((np.hypot(p[:,0]-x,p[:,1]-y)-40)/60,0,1)*.6,160,(2,4),9,i,S);glyph(g,i,x,y,58,8.5,S)
    sunface(g,cx,cy,112,16,b=1.7)
    CON=[[(0,0),(34,-14),(58,-2),(70,18)],[(0,0),(22,16),(46,20),(70,4),(22,16),(10,44)],[(0,0),(8,30),(14,62),(40,58),(36,26),(30,-4)],[(0,0),(24,20),(22,48),(24,20),(52,10)],[(0,0),(14,-22),(36,-26),(40,-2),(24,14),(66,20),(58,48),(24,14)],[(0,0),(24,14),(48,8),(66,28),(24,14),(20,44),(44,60)]]
    for i in range(12):
        t=-pi/2-(i+.5)*pi/6;x,y=cx+252*np.cos(t),cy+252*np.sin(t);p=A(CON[i%6],float)*.86;p=(p-p.mean(0))*(1 if i<6 else -1);p=p@A([[np.cos(i),-np.sin(i)],[np.sin(i),np.cos(i)]])+A([x,y]);sgn(g,p,1.6);[star(g,*q,r.uniform(8,15)) for q in p]
    for x,y in((92,92),(908,92),(92,908),(908,908)):g.fill(C(x,y,52),K);[star(g,x+a,y+b,k) for a,b,k in((0,0,40),(30,26,12),(-28,20,10))]
    g.save('34c')
def flaskq():
    return P([(500,238),(458,250),(456,330),(440,380),(340,440),(270,560),(290,690),(390,784),(500,800),(610,784),(710,690),(730,560),(660,440),(560,380),(544,330),(542,250)])
def n35():
    fq=flaskq();cx=500
    def a(g):
        g.contour(C(500,590,220),9,l=(0,0));[sgn(g,[(500+s*46,200),(500+s*46,390)],8,K) for s in(1,-1)];sgn(g,[(440,200),(560,200)],8,K);sgn(g,[(320,640),(680,640)],6,K);sgn(g,[(500,120),(500,860)],2.5,K);[sgn(g,[(500+s*150,770),(500+s*210,920)],8,K) for s in(1,-1)];sgn(g,[(250,920),(750,920)],8,K)
    step(35,'a',a)
    def b(g):
        g.fill(fq);g.contour(fq,13,l=(0,0));li=P([(444,204),(556,204),(566,222),(556,242),(444,242),(434,222)]);g.fill(li);g.contour(li,11,l=(0,0));pen(g,[(276,620),(380,634),(500,622),(620,636),(726,622)],8,e=(1,1))
        pen(g,[(500,740),(502,600),(498,470)],8,e=(1,.6));[g.contour(Polygon(tf(leafshape(74,20),500,y,a_)),7,l=(0,0)) for y,a_ in((680,-.6),(680,pi+.6),(610,-.7),(610,pi+.7),(545,-.9),(545,pi+.9),(480,-pi/2))];[pen(g,[(500+s*140,772),(500+s*200,920)],13,e=(1,1)) for s in(1,-1)];pen(g,[(250,920),(750,920)],13,e=(1,1))
        fl_=P([(500,826),(526,862),(520,896),(500,908),(480,896),(474,862)]);g.contour(fl_,8,l=(0,0))
    step(35,'b',b)
    g=G();black(g,7);rays(g,500,560,250,640,170,5,seed=7);g.fill(fq.buffer(26),K);g.contour(fq,11,S,(.3,.3));g.contour(fq.buffer(-15),3,S,(.6,.4))
    li=P([(440,200),(560,200),(572,220),(560,242),(440,242),(428,220)]);g.fill(li.buffer(6),K);g.fill(li);g.eng(li,par(pi/2,7,cx=500,cy=220),shade(li,(-50,8),.1),5)
    ins=fq.buffer(-17);liq=ins.intersection(P([(200,632),(300,622),(400,640),(500,626),(600,642),(700,624),(800,634),(800,900),(200,900)]));g.fill(liq);g.eng(liq,[A([(x,y+5*np.sin(x*.03+y*.1)) for x in np.linspace(240,760,90)]) for y in np.arange(624,800,9)],lambda p:.15+.75*np.clip((p[:,1]-640)/150,0,1)**1.4+.3*np.clip((np.abs(p[:,0]-500)-150)/60,0,1),7.5)
    ro=[];r=R_(3)
    for a_ in np.linspace(.3,pi-.3,9):p=res(spl([(500,652),(500+50*np.cos(a_),652+44*np.sin(a_)),(500+(120+r.uniform(-10,20))*np.cos(a_+.1),650+(116)*np.sin(a_+.1)*.95)]),4);ro.append((p,np.linspace(8,1.2,len(p))))
    g.ribs([(p,w+6) for p,w in ro],S);g.ribs(ro,K)
    st_=res(spl([(500,660),(506,590),(496,520),(500,450)]),4);g.ribs([(st_,np.linspace(10,4,len(st_)))],S);[leaf(g,x,y,a_,L,L*.24,halo=5,m=m) for x,y,a_,L,m in((503,610,-.5,96,1),(503,606,pi+.5,96,-1),(501,566,-.7,82,1),(500,560,pi+.7,82,-1),(498,520,-.95,62,1),(498,516,pi+.95,62,-1))]
    g.fill(C(500,420,30),K);moon_=C(500,418,27).difference(C(512,412,22));g.fill(moon_)
    for x,y,k in((420,520,6),(590,470,5),(610,560,8),(396,590,7),(452,470,4),(556,430,4),(640,600,4)):g.contour(C(x,y,k),2.6,S,(0,0))
    hl=res(spl([(306,560),(320,500),(372,440)]),4);g.ribs([(hl,9*np.sin(np.linspace(.1,pi-.1,len(hl))))],S)
    for i,(x,y) in enumerate(((500,170),(488,140),(512,112),(496,84))):g.contour(C(x,y,11-i*1.5),3,S,(0,0))
    [ (g.ribs([(res([(500+s*146,784),(500+s*204,922)],4),np.full(len(res([(500+s*146,784),(500+s*204,922)],4)),30.))],K),sgn(g,[(500+s*146,784),(500+s*204,922)],15)) for s in(1,-1)];g.fill(box(230,908,770,940),K);sgn(g,[(240,924),(760,924)],16);rgp=res(arc(500,560,252,252,.62,pi-.62,60),4);g.ribs([(rgp,np.full(len(rgp),20.))],K);g.ribs([(rgp,np.full(len(rgp),10.))],S)
    f=P([(500,828),(532,872),(524,904),(500,912),(476,904),(468,872)]);g.fill(f.buffer(6),K);g.fill(f);g.fill(P([(500,864),(513,886),(500,904),(487,886)]),K)
    for x,y,up,bar in((130,150,1,0),(870,150,1,1),(130,850,0,0),(870,850,0,1)):
        g.fill(C(x,y,76),K);ringc(g,x,y,70,5);h=42;q=[(x,y-h),(x+h*.95,y+h*.62),(x-h*.95,y+h*.62),(x,y-h)] if up else [(x,y+h),(x+h*.95,y-h*.62),(x-h*.95,y-h*.62),(x,y+h)];sgn(g,q,8);
        if bar:yy=y+(6 if up else -6);sgn(g,[(x-44,yy),(x+44,yy)],7)
    g.save('35c')
def n36():
    cx,cy,R=500,480,210;half=P([(500,270),(540,330),(520,400),(560,470),(536,520),(560,570),(530,620),(500,690),(300,760),(200,480),(300,200)]).intersection(C(cx,cy,R))
    def a(g):g.contour(C(cx,cy,R),9,l=(0,0));g.contour(C(cx,cy,350),4,l=(0,0));sgn(g,[(500,100),(500,860)],3,K);sgn(g,[(260,450),(740,450)],3,K);pen(g,[(500,270),(540,380),(500,480),(460,580),(500,690)],7,e=(1,1));[sgn(g,[(cx+R*np.cos(t),cy+R*np.sin(t)),(cx+350*np.cos(t),cy+350*np.sin(t))],6,K) for t in np.linspace(-pi/2,pi/2,9)]
    step(36,'a',a)
    cres=C(cx,cy,R).difference(C(cx+86,cy,R*.98)) 
    def b(g):
        for i in range(9):
            t=-pi/2+i*pi/8;u=A([np.cos(t),np.sin(t)]);v=A([-u[1],u[0]]);c=A([cx,cy]);q=Polygon([c+u*226+v*34,c+u*350,c+u*226-v*34])
            if i%2==0:g.contour(q,9,l=(0,0))
            else:s=np.linspace(0,1,30);pen(g,c+np.outer(226+124*s,u)+np.outer(14*np.sin(s*2*pi),v),10,e=(1,.4))
        g.contour(C(cx,cy,R),13,l=(0,0));pen(g,[(520,272),(556,370),(536,450),(570,540),(536,620),(520,690)],10,e=(1,1));facef(g,cx,cy,R);[star(g,x,y,k) if 0 else g.contour(C(x,y,k*.3),6,l=(0,0)) for x,y,k in((180,300,30),(130,480,24),(190,660,28))]
    step(36,'b',b)
    g=G();black(g,9);rays(g,cx,cy,370,640,190,5,keep=lambda t:np.cos(t)>-.02,seed=2);sky(g,4,12,avoid=C(cx,cy,300).union(box(520,0,1000,1000)),nd=40)
    g.fill(C(cx,cy,R+18),K)
    for i in range(17):
        t=-pi/2+i*pi/16;u=A([np.cos(t),np.sin(t)]);v=A([-u[1],u[0]]);c=A([cx,cy])
        if i%2==0:
            q=Polygon([c+u*230+v*26,c+u*388,c+u*230-v*26]);g.fill(q.buffer(7),K);g.fill(q);g.fill(Polygon([c+u*234+v*18,c+u*360,c+u*234]),K)
        else:s=np.linspace(0,1,40);p=c+np.outer(230+124*s,u)+np.outer(13*np.sin(s*2.3*pi),v);g.ribs([(p,30*(1-s)+7)],K);g.ribs([(p,21*(1-s)+.8)],S)
    al=[]
    for i in range(1,17):
        t=pi/2+i*pi/17;u=A([np.cos(t),np.sin(t)]);p=A([cx,cy])+A([u*234,u*(268 if i%2 else 290)]);al.append((p,A([6,2.])));g.fill(C(*(A([cx,cy])+u*(280 if i%2 else 304)),5 if i%2 else 7))
    g.ribs(al,S);full=C(cx,cy,R);g.fill(full);div=P([(520,250),(556,350),(538,440),(572,530),(540,620),(520,710),(250,800),(180,480),(250,180)]);mo=full.intersection(div);su=full.difference(div)
    g.fill(mo,K);g.eng(mo,[A(arc(cx+60,cy,q,q,pi*.55,pi*1.45,60)) for q in np.arange(20,300,9)],lambda p:.12+.95*np.clip((np.hypot(p[:,0]-cx-60,p[:,1]-cy)-120)/140,0,1)**1.2,8,S);g.contour(full,6,S,(0,0))
    ed=res(A(mo.boundary.intersection(full.buffer(-3)).coords) if mo.boundary.intersection(full.buffer(-3)).geom_type=='LineString' else [(530,270),(530,690)],4);g.ribs([(ed,np.full(len(ed),7.))],K)
    g.eng(su,[A(arc(cx-60,cy,q,q,-1.2,1.2,60)) for q in np.arange(120,300,8)],lambda p:np.clip((np.hypot(p[:,0]-cx+60,p[:,1]-cy)-200)/70,0,1)*.7,6)
    # a face shared by both
    def half_(q,c,d):
        h=G();facef(h,cx,cy,R,c,d);i=id(q)%9999;g.o.append(f'<clipPath id="h{i}"><path d="{g.d(q)}"/></clipPath><g clip-path="url(#h{i})">'+''.join(h.o)+'</g>')
    fz=C(cx+0,cy,150).intersection(mo);half_(mo,S,K);half_(su,K,S)
    ban=P([(210,846),(300,824),(500,836),(700,824),(790,846),(780,906),(700,890),(500,900),(300,890),(220,906)]);g.fill(ban.buffer(7),K);g.fill(ban);
    pts=[('sun',330),('moon',415),('mer',500),('ven',585),('mar',670)]
    y=864;ringc(g,330,y,17,4.5,K);g.fill(C(330,y,4),K);g.fill(C(412,y,18).difference(C(422,y-3,16)),K);ringc(g,500,y-3,10,4,K);g.ink(arc(500,y-23,11,10,.2,pi-.2),4,K,ends=(1,1));sgn(g,[(500,y+7),(500,y+25)],4,K);sgn(g,[(491,y+16),(509,y+16)],4,K);ringc(g,588,y-7,11,4,K);sgn(g,[(588,y+4),(588,y+24)],4,K);sgn(g,[(578,y+14),(598,y+14)],4,K);ringc(g,668,y+5,12,4,K);sgn(g,[(677,y-4),(692,y-19)],4,K);sgn(g,[(680,y-20),(693,y-20),(693,y-7)],4,K)
    g.save('36c')
def n37():
    hx,hy=290,250
    def tail(k,s0=0):
        t=np.linspace(0,1,60);return np.c_[hx+640*t,hy+ (150*t+250*t**1.8)*0+90*t+190*t**2+k*(20+150*t)*(1-.15*t)]
    def a(g):g.contour(C(hx,hy,62),9,l=(0,0));pen(g,tail(-1),8,e=(1,.4));pen(g,tail(1),8,e=(1,.4));sgn(g,[(60,780),(940,780)],7,K);[sgn(g,[(x,780),(x,y),(x+w/2,y-w*.6),(x+w,y),(x+w,780)],7,K) for x,y,w in((180,680,110),(620,700,120))];sgn(g,[(420,780),(420,600),(455,470),(490,600),(490,780)],7,K)
    step(37,'a',a)
    def town(g,c,o,fillc,det):
        r=R_(6)
        for x,w,h,rf in((90,84,64,50),(180,100,92,66),(290,86,70,56),(600,96,84,66),(700,86,64,56),(790,104,96,60)):
            y=790;b=box(x,y-h,x+w,y+30);rr=Pg_((x-10,y-h),(x+w/2,y-h-rf),(x+w+10,y-h))
            for q in(b,rr):g.fill(q,fillc);g.contour(q,o,c,(.2,.2))
            if det:g.eng(rr,par(.95,8,cx=x+w/2,cy=y-h-20),lambda p:np.full(len(p),.7),4,c)
            for i in(0,1):g.fill(box(x+w*.2+i*w*.36,y-h*.66,x+w*.2+i*w*.36+w*.2,y-h*.66+20),c)
        q=box(416,600,494,820);sp=Pg_((406,600),(455,430),(504,600));n=box(494,690,580,820);nr=Pg_((488,692),(520,630),(590,630) if 0 else (560,630),(592,692))
        for z in(n,nr,q,sp):g.fill(z,fillc);g.contour(z,o,c,(.2,.2))
        g.fill(P([(440,680),(440,650),(455,632),(470,650),(470,680)]),c);g.fill(box(514,720,526,760),c);g.fill(box(548,720,560,760),c);sgn(g,[(455,430),(455,384)],6,c);sgn(g,[(441,402),(469,402)],6,c)
        if det:g.eng(sp,par(.3,8,cx=455,cy=520),lambda p:.15+.9*(p[:,0]>455),4,c);g.eng(q,par(0,9,cx=455,cy=700),lambda p:.8*(p[:,0]>470),4,c)
    def b(g):
        for k in(-1,-.5,0,.5,1):pen(g,tail(k),11 if abs(k)==1 else 6,e=(1,.3))
        g.fill(C(hx,hy,62));g.contour(C(hx,hy,62),12,l=(0,0));town(g,K,9,S,False);pen(g,[(50,812),(300,800),(700,804),(950,812)],11,e=(1,1))
    step(37,'b',b)
    g=G();black(g,11);r=R_(4);L=[]
    for k in np.linspace(-1,1,64):
        p=tail(k+r.normal(0,.02));n=int(60*r.uniform(.55,1));L.append((p[:n],np.linspace(8.5*(1-.45*abs(k)),.6,n)))
    tp=Polygon(np.vstack([tail(-1.05),tail(1.05)[::-1]]));sky(g,8,16,avoid=tp.union(C(hx,hy,150)).union(box(0,560,1000,1000)),nd=46,ymax=560);g.ribs(L,S)
    g.fill(C(hx,hy,86),K);rays(g,hx,hy,76,150,44,8,seed=6);g.fill(C(hx,hy,68),K)
    for i in range(8):t=i*pi/4+.2;u=A([np.cos(t),np.sin(t)]);v=A([-u[1],u[0]]);c=A([hx,hy]);g.fill(Polygon([c+u*30+v*17,c+u*(74 if i%2 else 66),c+u*30-v*17]))
    g.fill(C(hx,hy,36));g.contour(C(hx,hy,24),2.6,l=(.7,.7))
    hill=P([(0,760),(160,730),(330,752),(520,742),(700,730),(860,748),(1000,720),(1100,1100),(-100,1100)]).intersection(box(28,0,972,970));g.fill(hill,K);town(g,S,5,K,True)
    gr=P([(20,812),(300,798),(700,804),(980,812),(980,972),(20,972)]).intersection(box(28,0,972,970));g.fill(gr,K);g.eng(gr,[A([(x,y+14*np.sin(x*.006+y*.02)+4*np.sin(x*.03)) for x in np.linspace(20,980,160)]) for y in np.arange(816,980,11)],lambda p:.25+.6*(np.sin(p[:,0]*.02+p[:,1]*.09)>-.2)*np.clip((p[:,1]-800)/60,.3,1),7,S)
    for x,k,s in((250,1,1),(330,.92,1),(690,1,-1)):
        y=884;bd=P([(x-20*k,y+66*k),(x-15*k,y-8*k),(x-6*k,y-26*k),(x+8*k,y-26*k),(x+15*k,y-6*k),(x+22*k,y+66*k)]);hd=C(x+2*s,y-41*k,13*k);arm=ribbon(A([(x+s*8*k,y-16*k),(x+s*50*k,y-62*k)]),[12*k,7*k]);q=unary_union([bd,hd,arm,P([(x-20*k,y-49*k),(x+22*k,y-49*k),(x+11*k,y-60*k),(x+7*k,y-73*k),(x-7*k,y-72*k),(x-10*k,y-60*k)])]);g.fill(q.buffer(6),K);g.fill(q);g.eng(bd,par(pi/2-.1,7,cx=x,cy=y),lambda p:.1+.8*np.clip((p[:,0]-x+4)/14,0,1),4)
    g.save('37c')
Pg_=lambda *p:Polygon(p).buffer(0)
if __name__=='__main__':
    ks=sys.argv[1:] or [str(i) for i in range(32,38)]
    for k in ks:globals()['n'+k]()
    shoot([k+z for k in ks for z in 'abc'],'/tmp/cab.png')
