import os,io,sys;os.makedirs('art',exist_ok=True)
src=open('art.py').read();exec(src[:src.index('def moon():')])
from PIL import Image
R_=lambda s=1:np.random.default_rng(s)
fl=lambda q:af.scale(q,-1,1,origin=(500,0))
sym=lambda q:unary_union([q,fl(q)])
halfP=lambda h,n=10:Polygon(np.vstack([spl(h,n=n),mirp(spl(h,n=n))[::-1]])).buffer(0)
def hair(g,q,dirf,lenf,tonef,n,w=4,c=K,seed=1,bend=.12,both=None):
    r=R_(seed);x0,y0,x1,y1=q.bounds;p=np.c_[r.uniform(x0,x1,n*3),r.uniform(y0,y1,n*3)];shapely.prepare(q);p=p[shapely.contains_xy(q,p[:,0],p[:,1])][:n]
    t=np.clip(tonef(p),0,1);k=r.random(len(p))<t;p,t=p[k],t[k];a=dirf(p)+r.normal(0,.09,len(p));l=lenf(p)*r.uniform(.75,1.25,len(p));L=[]
    o=np.argsort(p[:,1]);s=np.linspace(0,1,7)
    for i in o:
        d=A([np.cos(a[i]),np.sin(a[i])]);m=A([-d[1],d[0]]);b=r.choice([-1,1])*bend*l[i] if both is None else both*bend*l[i]
        L.append((p[i]+np.outer(s*l[i],d)+np.outer(np.sin(s*pi)*b,m),w*(.55+.6*t[i])*np.sin(np.linspace(.5,pi-.02,7))+.25))
    g.ribs(L,c)
    if both=='m':pass
    return L
def ribbon(p,w):  # polygon of a band with varying width
    n=nrm(p)*(np.asarray(w)[:,None]/2);return Polygon(np.vstack([p+n,(p-n)[::-1]])).buffer(0)
def ribU(p,w):return unary_union([Point(*a).buffer(max(b,.1)/2,quad_segs=10) for a,b in zip(p,w)])
def bigmoon(g,x,y,r,tone=.45,seed=4):
    q=Point(x,y).buffer(r,quad_segs=60);g.fill(q)
    g.eng(q,[A([(x+r*1.05*np.cos(t),y+o+.18*r*np.sin(t*1)*0) for t in np.linspace(pi,0,60)]) for o in np.arange(-r,r,11)],lambda p:np.clip((np.hypot(p[:,0]-x,p[:,1]-y)/r)**5*tone+.10*(np.sin(p[:,0]*.021+1)+np.sin(p[:,1]*.03+p[:,0]*.011))-.02,0,1),6);return q
def grass(g,y0=880,n=260,seed=5,hi=80,x0=40,x1=960):
    r=R_(seed);L=[]
    for _ in range(n):
        x=r.uniform(x0,x1);y=r.uniform(y0,965);h=r.uniform(.3,1)*hi;d=r.normal(0,20);t=np.linspace(0,1,9);L.append((np.c_[x+d*t*t,y-h*t],np.linspace(4.6,.5,9)))
    g.ribs([(p,w+5) for p,w in L[::3]],K);g.ribs(L,S)
def sky(g,seed=1,n=9,avoid=None,rmin=12,rmax=30,nd=16,ymax=960):
    r=R_(seed);o=[]
    for i in range(400):
        if len(o)>=n+nd:break
        x,y=r.uniform(75,925),r.uniform(75,ymax);R=r.uniform(rmin,rmax) if len(o)<n else 4
        if (avoid is None or avoid.distance(Point(x,y))>R+8) and all(np.hypot(x-a,y-b)>R+c+34 for a,b,c in o):o.append((x,y,R));(star(g,x,y,R) if R>4.1 else dots(g,[(x,y,r.uniform(3,4.4))]))
def step(n,k,f):
    g=G();f(g);g.save(f'{n}{k}')
def outline(g,shapes,w=13):
    for q in shapes:g.fill(q);g.contour(q,w,l=(.12,.12))
def render(ids,out):
    from playwright.sync_api import sync_playwright as PW
    W=Image.new('RGB',(1500,500*len(ids)),(27,52,37));
    with PW() as p:
        b=p.chromium.launch()
        for j,n in enumerate(ids):
            for i,k in enumerate('abc'):
                z=1200 if k=='c' else 800;q=b.new_page(viewport={'width':z,'height':z});q.set_content('<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+open(f'art/{n}{k}.svg').read())
                im=Image.open(io.BytesIO(q.screenshot())).convert('RGB');im.save(f'../art/{n}{k}.webp',quality=82,method=6);q.close();W.paste(im.resize((494,494)),(i*500+3,j*500+3))
    W.save(out)
