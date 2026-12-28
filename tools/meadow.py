# Hand cut lino look: no frame, overlapping plants that turn white where they cross the dark ("counterchange").
# Every shape is a cut in one block. M is the big light and dark plan, I is the print, L remembers which shape is on top.
import numpy as np,cv2,sys,os
from PIL import Image
A=np.array;pi=np.pi;N=2400;Z=N/1000;K=(10,15,12);S=(169,192,162)
def cr(p,n=14,close=False):
    p=A(p,float);q=np.vstack([p[-1],p,p[:2]]) if close else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[];t=np.linspace(0,1,n,endpoint=False)[:,None]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    r=np.vstack(o);return r if close else np.vstack([r,p[-1]])
def nrm(p):d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;return np.c_[-d[:,1],d[:,0]]
def rib(p,w):p=A(p,float);w=np.broadcast_to(w,len(p))/2;n=nrm(p);return np.vstack([p+n*w[:,None],(p-n*w[:,None])[::-1]])
def ell(x,y,a,b=None,r=0,n=60):
    b=b or a;t=np.linspace(0,2*pi,n,endpoint=False);X,Y=a*np.cos(t),b*np.sin(t);return np.c_[x+X*np.cos(r)-Y*np.sin(r),y+X*np.sin(r)+Y*np.cos(r)]
taper=lambda a,b,n:np.linspace(a,b,n)*np.minimum(1,np.linspace(0,14,n)**.8+.12)
U=lambda a:A([np.cos(a),np.sin(a)])
class Print:
    def __init__(s,seed=1):s.M=np.zeros((N,N),np.uint8);s.I=s.M.copy();s.L=np.zeros((N,N),np.int32);s.n=0;s.r=np.random.default_rng(seed);s.V=s.M.copy();s.E=s.M.copy()
    def _roi(s,ps,pad):
        q=np.vstack(ps)*Z;a=np.maximum(np.floor(q.min(0)).astype(int)-pad,0);b=np.minimum(np.ceil(q.max(0)).astype(int)+pad,N);return a,b
    def _fill(s,ps,a,b,union=True):
        m=np.zeros((b[1]-a[1],b[0]-a[0]),np.uint8)
        for p in ps:cv2.fillPoly(m,[np.round((p*Z-a)*16).astype(np.int32)],1,cv2.LINE_8,4)
        return m
    def mass(s,p,dark=1,gap=0):
        ps=p if isinstance(p,list) else [p];a,b=s._roi(ps,8+int(gap*Z));
        if (b<=a).any():return
        m=s._fill(ps,a,b);R=np.s_[a[1]:b[1],a[0]:b[0]];s.n+=1
        if gap:k=int(gap*Z)*2+1;d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)));s.I[R][d==1]=1-dark
        s.M[R][m==1]=dark;s.I[R][m==1]=dark;s.L[R][m==1]=s.n;s.V[R][m==1]=0;s.E[R][m==1]=0
    def put(s,fg,bg=(),fg2=(),gap=4.2,line=True):
        a,b=s._roi(fg,10+int(gap*Z))
        if (b<=a+2).any():return
        R=np.s_[a[1]:b[1],a[0]:b[0]];m=s._fill(fg,a,b);k=int(gap*Z)*2+1;d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)));M=s.M[R];I=s.I[R];s.n+=1
        I[d==1]=M[d==1];I[m==1]=1-M[m==1];s.V[R][m==1]=0
        if len(bg):v=s._fill(bg,a,b)&m;I[v==1]=M[v==1];s.V[R][v==1]=1
        if len(fg2):v=s._fill(fg2,a,b)&m;I[v==1]=1-M[v==1]
        if line:s.L[R][m==1]=s.n;s.E[R][m==1]=0
    def guide(s,ps,w=10):
        # extra lines for the step 2 outline: faces, spots, wings
        for p in ps:cv2.polylines(s.E,[np.round(np.asarray(p)*Z*16).astype(np.int32)],True,1,w,cv2.LINE_8,4)
    def mark(s,ps,c=0,inside=None):
        if not len(ps):return
        a,b=s._roi(ps,4)
        if (b<=a).any():return
        R=np.s_[a[1]:b[1],a[0]:b[0]];m=s._fill(ps,a,b)
        if inside is not None:m&=inside[R]
        s.I[R][m==1]=c
    def mask(s,ps):m=np.zeros((N,N),np.uint8);[cv2.fillPoly(m,[np.round(p*Z*16).astype(np.int32)],1,cv2.LINE_8,4) for p in (ps if isinstance(ps,list) else [ps])];return m
    def ticks(s,m,flow,dens,L=26,w=4,step=11,c=0,curve=.0):
        # short knife cuts that follow the form
        o=[];r=s.r
        for y in np.arange(0,1000,step):
            for x in np.arange(0,1000,step):
                p=A([x+r.uniform(-.6,.6)*step,y+r.uniform(-.6,.6)*step]);q=(p*Z).astype(int)
                if (q<0).any() or (q>=N).any() or not m[q[1],q[0]]:continue
                d=dens(*p)
                if r.random()>d:continue
                a=flow(*p)+r.normal(0,.1);l=L*r.uniform(.6,1.3)*(.6+.6*d);t=np.linspace(0,1,7);k=curve*r.uniform(.4,1.3);pts=A([p+U(a+k*(u-.5))*(u-.5)*l for u in t]);o.append(rib(pts,w*r.uniform(.6,1.2)*(np.sin(pi*(t*.93+.05))**.8)))
        s.mark(o,c,m)
    def save(s,name,chat=0):
        r=s.r
        def noise(k,amp):q=r.normal(0,1,(N//k+3,N//k+3)).astype(np.float32);q=cv2.resize(q,(N,N),interpolation=cv2.INTER_CUBIC);return q*amp
        yy,xx=np.mgrid[0:N,0:N].astype(np.float32);dx=noise(60,1.5)+noise(18,.6);dy=noise(60,1.5)+noise(18,.6);f=cv2.remap(s.I.astype(np.float32),xx+dx,yy+dy,cv2.INTER_LINEAR)
        f=cv2.GaussianBlur(f,(0,0),3.0);grain=cv2.GaussianBlur(r.random((N,N)).astype(np.float32),(0,0),1.3)
        t=.5+noise(30,.035);f=np.clip((f-t)*3.4+.5,0,1);salt=(grain<.372);f[salt&(f>.9)]=.0 if getattr(s,"salt",1) else f[salt&(f>.9)];f=cv2.GaussianBlur(f,(0,0),.8);f=cv2.resize(f,(1200,1200),interpolation=cv2.INTER_AREA)[...,None]
        im=A(K)*f+A(S)*(1-f);Image.fromarray(im.astype(np.uint8)).save(f'../art/{name}c.webp',quality=86,method=6)
        e=np.zeros((N,N),np.uint8);L=s.L;e[:,1:]|=L[:,1:]!=L[:,:-1];e[1:]|=L[1:]!=L[:-1];e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));v=s.V*255;v=cv2.morphologyEx(v,cv2.MORPH_ERODE,np.ones((2,2),np.uint8))//255
        e=np.maximum(np.maximum(e,s.E).astype(np.float32),v*.8);e=cv2.GaussianBlur(e,(0,0),2);e=np.clip((e-.35)*4,0,1);e=cv2.resize(e,(800,800),interpolation=cv2.INTER_AREA)[...,None];Image.fromarray((A(K)*e+A(S)*(1-e)).astype(np.uint8)).save(f'../art/{name}b.webp',quality=84,method=6)
def shapes(name,ls):
    # step 1: only the big shapes. (points, width) as lines
    m=np.zeros((1600,1600),np.uint8)
    for p,w in ls:cv2.fillPoly(m,[np.round(rib(p,w)*1.6*16).astype(np.int32)],255,cv2.LINE_AA,4)
    f=cv2.resize(m,(800,800),interpolation=cv2.INTER_AREA)[...,None]/255.;Image.fromarray((A(K)*f+A(S)*(1-f)).astype(np.uint8)).save(f'../art/{name}a.webp',quality=84,method=6)
ring=lambda x,y,a,b=None,r=0:np.vstack([ell(x,y,a,b,r,90),ell(x,y,a,b,r,90)[:2]])
# ---- plants. Each returns (shape, cuts back to the ground tone, marks again)
def leaf(b,a,L,w,bend=.0,veins=5,rib_=True):
    t=np.linspace(0,1,24);p=A(b)+np.cumsum(A([U(a+bend*u) for u in t])*L/24,0);h=2*w*np.sin(pi*t**.82)**.9*(1-.12*t);v=[rib(p[1:-2],np.linspace(3.2,1.1,21))] if rib_ else []
    n=nrm(p)
    for k in np.linspace(.2,.78,veins):
        i=int(k*23)
        for s in(1,-1):e=p[i]+(n[i]*s*h[i]*.40+U(a+bend*k)*L*.10);v.append(rib(np.linspace(p[i],e,5),np.linspace(2.4,.8,5)))
    return [rib(p,h+.4)],v
def sprig(P,p,l0=46,l1=16,w=.24,n=9,sw=(7,2.4),ang=.85,veins=0,tip=True,start=.16,gap=4.2,alt=0):
    p=cr(p,16);d=np.gradient(p,axis=0);ln=np.cumsum(np.hypot(*d.T));ln/=ln[-1];F=[rib(p,taper(*sw,len(p)))];B=[]
    for i,k in enumerate(np.linspace(start,.95,n)):
        for s in(1,-1):
            j=np.searchsorted(ln,min(.98,k+(alt*.5*(s>0)/n)));a=np.arctan2(*d[j][::-1]);L=(l0+(l1-l0)*k)*P.r.uniform(.9,1.1);f,v=leaf(p[j],a+s*ang*(1-.25*k),L,L*w,-s*.35,veins,L>24);F+=f;B+=v
    if tip:a=np.arctan2(*d[-1][::-1]);F+=leaf(p[-1],a,l1*1.4,l1*w*1.3,0,0,False)[0]
    P.put(F,B,gap=gap)
def frond(P,p,L=110,n=17,sw=(11,2.5),gap=4,k0=.12,prof=lambda k:np.sin(pi*(.16+.84*k)**.75)):
    # fern: a stem, side branches, small round leaflets along each
    p=cr(p,18);d=np.gradient(p,axis=0);ln=np.cumsum(np.hypot(*d.T));ln/=ln[-1];T=[]
    for k in np.linspace(k0,.97,n)[::-1]:
        j=np.searchsorted(ln,k);a=np.arctan2(*d[j][::-1])
        for s in(1,-1):
            l=L*prof(k)*P.r.uniform(.95,1.05)
            if l<9:continue
            m=max(3,int(l/12));t=np.linspace(0,1,m*4+1);q=p[j]+np.cumsum(A([U(a+s*(1.2-.3*k)-s*.5*u) for u in t])*l/len(t),0);nn=nrm(q);w=l*.15*(1-t)**.6*np.minimum(1,t*9+.25)+1.2;saw=np.tile([.42,1.0,1.06,.78],m+1)[:len(t)]
            P.put([np.vstack([q+nn*(w*saw)[:,None],(q-nn*(w*saw)[:,None])[::-1]])],[rib(q[1:-2],np.linspace(2.6,.9,len(q)-3))] if l>34 else [],gap=2.8)
    P.put([rib(p,taper(*sw,len(p)))],gap=2.8)
def fiddle(P,base,h,lean=0,R=60,turns=1.75,side=1,w=(30,9),gap=5):
    b=A(base,float);c=b+A([lean,-h]);t=np.linspace(0,turns*2*pi,130);rr=R*np.exp(-t*.21);sp=c+np.c_[-side*np.cos(t)*rr,-np.sin(t)*rr];st=cr([b,b+A([lean*.1-side*R*.35,-h*.4]),b+A([lean*.6-side*R*1.02,-h*.8]),sp[0]],20)[:-1];p=np.vstack([st,sp]);d=np.hypot(*np.gradient(p,axis=0).T);ln=np.cumsum(d);W=np.interp(ln/ln[-1],[0,.08,.55,1],[3,w[0]*.75,w[0],w[1]]);n=nrm(p);B=[];tot=ln[-1]
    for q in np.arange(26,tot-8,13.5):
        i=min(len(p)-1,np.searchsorted(ln,q));s=side;e0=p[i]+n[i]*s*W[i]*.05;e1=p[i]+n[i]*s*W[i]*.62;B.append(rib(np.linspace(e0,e1,4),A([1.6,3.6,5.6,7.4])*W[i]/w[0]*1.05))
    P.put([rib(p,W),ell(*p[-1],w[1]*.75)],B,gap=gap)
def bell(b,a,L):
    t=A([0,.1,.3,.6,.84,1]);h=A([.10,.2,.3,.34,.42,.52])*L*.56;u=U(a);n=A([-u[1],u[0]]);c=A(b)+np.outer(t*L,u);x=cr(np.vstack([c+h[:,None]*n,(c-h[:,None]*n)[::-1]]),6,True);e=A(b)+u*L*1.0;lip=ell(*e,L*.17,L*.31,a);inn=ell(*(e+u*L*.02),L*.105,L*.225,a)
    v=[rib(cr([A(b)+u*L*.16+n*k*L*.07,A(b)+u*L*.5+n*k*L*.155,A(b)+u*L*.80+n*k*L*.21],5),A([1,1.6,2.4,3,3.2,3,2.6,2,1.6,1.3,1])*L/60) for k in(-.9,.1,.95)]
    return [x,lip],[inn]+v,[ell(*(e+u*L*.02+n*q*L),L*.026,L*.034,0,10) for q in(-.12,0,.12)]
def foxglove(P,p,n=9,L=74,side=0,sw=(11,3),down=.95):
    p=cr(p,20);d=np.gradient(p,axis=0);ln=np.cumsum(np.hypot(*d.T));ln/=ln[-1];P.put([rib(p,taper(*sw,len(p)))],gap=5)
    for i,k in enumerate(np.linspace(.99,.42,n+6)):
        j=np.searchsorted(ln,k);s=side or (1 if i%2 else -1);g=max(0,(i-1)/(n+4));l=16+(L-16)*g**.75;a=pi/2-s*(down*(1-.25*g))
        if i<4:P.put(leaf(p[min(j,len(p)-1)],a-s*.5,l*.95,l*.24,0,0,False)[0],gap=3)
        else:f,b,f2=bell(p[j]+U(a)*4,a,l);P.put(f,b,f2,gap=4)
def umbel(P,p,R=80,n=11,sw=(6,3),spread=1.15,sub=1):
    p=cr(p,14);a=np.arctan2(*(p[-1]-p[-3])[::-1]);F=[rib(p,taper(*sw,len(p)))];D=[]
    for i,q in enumerate(np.linspace(-spread,spread,n)):
        e=p[-1]+U(a+q)*R*(1-.16*abs(q/spread)**2)*P.r.uniform(.93,1.06);m=(p[-1]+e)/2+U(a)*R*.05;F.append(rib(cr([p[-1],m,e],5),2.5))
        for z in np.linspace(-1.5,1.5,5 if sub else 0):
            f=e+U(a+q*.7+z)*R*.145*P.r.uniform(.8,1.15);F.append(rib(A([e,(e+f)/2,f]),1.8));F.append(ell(*f,R*.026+1.5,None,0,10))
    P.put(F,gap=2.6)
def grass(P,x0,x1,y,n=40,h=(50,120),w=7,lean=.35,gap=2.6,yf=None):
    for x in P.r.permutation(np.linspace(x0,x1,n)):
        l=P.r.uniform(*h);a=-pi/2+P.r.normal(0,lean*.6);b=P.r.normal(0,lean*1.3);t=np.linspace(0,1,12);y0=(yf(x) if yf else y)+P.r.uniform(-4,10);p=A([x,y0])+np.cumsum(A([U(a+b*u*u) for u in t])*l/12,0);P.put([rib(p,w*P.r.uniform(.6,1.15)*(1-t)**.75*np.minimum(1,t*5+.1)+.5)],gap=gap,line=P.r.random()<.3)
def shroom(P,x,y,h,r,cap=.62,lean=0,dots=1,skirt=0):
    # cap is always dark with pale spots, the stem always pale with a dark outline
    top=A([x+lean,y-h]);st=cr([(x,y),(x+lean*.4,y-h*.5),top],8);w=np.interp(np.linspace(0,1,len(st)),[0,.18,.5,1],[r*.56,r*.42,r*.27,r*.24]);P.mass(rib(st,w+5.5),1);P.mass(rib(st,w),0);nn=nrm(st)
    P.mark([rib(st[2:-3]+nn[2:-3]*k*r*.09,np.sin(np.linspace(.2,3,len(st)-5))*2.3) for k in(-1.05,-.55,.8)],1)
    if skirt:
        c=st[int(len(st)*.66)];q=np.linspace(-1,1,9);sk=np.vstack([[(c[0]-r*.13,c[1]-r*.16)],[(c[0]+r*.13,c[1]-r*.16)],[(c[0]+z*r*.36,c[1]+r*.26*(1-.22*z*z)+(r*.035 if i%2 else 0)) for i,z in enumerate(q[::-1])]]);P.mass(sk+0,0,2.6);P.mass([rib(np.vstack([sk,sk[:1]]),3)],1);P.mark([rib(A([(c[0]+z*r*.13,c[1]-r*.1),(c[0]+z*r*.33,c[1]+r*.2)]),A([1,3])) for z in q[1:-1]],1)
    t=np.linspace(pi,2*pi,30);C=np.vstack([np.c_[top[0]+r*np.cos(t),top[1]+r*cap*1.35*np.sin(t)*np.abs(np.sin(t))**.12],cr([(top[0]+r,top[1]),(top[0]+r*.6,top[1]+r*.24),(top[0],top[1]+r*.31),(top[0]-r*.6,top[1]+r*.24),(top[0]-r,top[1])],6)]);P.mass(C,1,3.4)
    g=[];
    for q in np.linspace(-.93,.93,int(r/4.2)):g.append(rib(np.linspace((top[0]+q*r*.26,top[1]+r*.03),(top[0]+q*r*.95,top[1]+r*.27*np.sqrt(1-q*q)+r*.004),5),A([.9,1.6,2.2,2.4,1.9])*max(.7,r/110)))
    P.mark(g,0);P.mark([rib(cr([(top[0]-r*.985,top[1]-r*.01),(top[0]-r*.5,top[1]+r*.075),(top[0],top[1]+r*.10),(top[0]+r*.5,top[1]+r*.075),(top[0]+r*.985,top[1]-r*.01)],6),2.8)],0)
    if dots:
        for a,b,s in((-.62,.28,.10),(-.3,.62,.12),(.05,.36,.135),(.12,.86,.1),(.42,.62,.1),(.66,.25,.10),(-.32,.13,.07),(.36,.12,.075),(-.86,.1,.05),(.88,.08,.05)):d=cr(ell(top[0]+a*r,top[1]-b*r*cap*1.2,s*r*(1-.35*abs(a)),s*r*.72,a*.7,7)+P.r.normal(0,r*.012,(7,2)),5,True);P.mark([d],0);P.guide([d] if r>60 else [])
        P.mark([rib(A([(top[0]+r*.97*np.cos(u),top[1]+r*cap*1.3*np.sin(u)) for u in np.linspace(a0,a0+.42,9)]),np.sin(np.linspace(.1,3.05,9))*2.6)+A([dx,6+dx*0]) for a0,dx in((pi+.35,8),(pi+.9,4),(1.62*pi,-4))],0)
def moth(P,x,y,s=1,r=0):
    c,si=np.cos(r),np.sin(r);f=lambda q:A([[x+s*(a*c-b*si),y+s*(a*si+b*c)] for a,b in q])
    W=[cr(f([(0,-4),(z*22,-26),(z*40,-24),(z*34,-4),(z*14,4)]),6,True) for z in(1,-1)]+[cr(f([(z*2,2),(z*24,2),(z*26,20),(z*12,24)]),6,True) for z in(1,-1)];P.put(W+[ell(x,y,3.4*s,14*s,r)]+[rib(cr(f([(0,-12),(z*6,-24),(z*14,-32)]),5),2*s) for z in(1,-1)],[ell(*f([(z*27,-15)])[0],5*s) for z in(1,-1)]+[ell(*f([(z*17,12)])[0],3.6*s) for z in(1,-1)],[ell(*f([(z*27,-15)])[0],2.2*s) for z in(1,-1)],gap=4)
def stars(P,ps):
    for x,y,s in ps:P.mark([rib(A([[x-s*np.cos(a),y-s*np.sin(a)],[x,y],[x+s*np.cos(a),y+s*np.sin(a)]]),A([.6,2.8,.6])) for a in(0,pi/2,pi/4,-pi/4)] if s>7 else [ell(x,y,s,None,0,9)],0)
def blob(x0,y0,x1,y1,P,k=.045,n=9):
    # the uneven edge of a hand cut block
    e=[];W,H=x1-x0,y1-y0;c=.1
    for a,b in(((x0+W*c,y0),(x1-W*c,y0)),((x1,y0+H*c),(x1,y1-H*c)),((x1-W*c,y1),(x0+W*c,y1)),((x0,y1-H*c),(x0,y0+H*c))):e+=[A(a)*(1-t)+A(b)*t for t in np.linspace(0,1,n//2+1)]
    e=A(e);return cr(e+P.r.normal(0,1,e.shape)*k*min(W,H)*.32,10,True)
def rings(P,x,y,r0,r1,step,m,c=0,w=5,br=.16,a0=0,a1=2*pi):
    o=[];r=r0;i=0
    while r<r1:
        a=a0+P.r.uniform(0,.3)
        while a<a1:
            l=P.r.uniform(60,230)/r;b=min(a1,a+l);t=np.linspace(a,b,max(5,int(l*r/9)));o.append(rib(np.c_[x+(r+P.r.uniform(-1.5,1.5))*np.cos(t),y+r*np.sin(t)],w*(.5+.5*P.r.random())*np.sin(np.linspace(.12,pi-.12,len(t)))**.5));a=b+P.r.uniform(.6,1.6)*br*60/r
        r+=step*(1+.012*i);i+=1
    P.mark(o,c,m)
