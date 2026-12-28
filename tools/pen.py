# The plate style: pale paper, fine ink line, stipple and figure letters, after old botanical and anatomical plates.
exec(open('lib2.py').read())
import base64
from scipy.spatial import cKDTree
F64={k:base64.b64encode(open(f'../fonts/fell-{k}.woff2','rb').read()).decode() for k in('italic','roman')}
CSS='<style>'+''.join(f"@font-face{{font-family:Fell;font-style:{'italic' if k=='italic' else 'normal'};src:url(data:font/woff2;base64,{v})}}" for k,v in F64.items())+'body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'
C=lambda x,y,r:Point(x,y).buffer(r,quad_segs=40)
def E_(x,y,a,b,r=0):return af.rotate(af.scale(Point(x,y).buffer(1,quad_segs=40),a,b),r,origin=(x,y))
def pen(g,p,w=2.6,sm=True,e=(.35,.15),c=K):
    p=A(p,float)
    if len(p)<2:return
    p=res(spl(p) if sm and len(p)>2 else p,3);t=np.linspace(0,1,len(p));g.ribs([(p,np.maximum(.5,w*np.minimum(1,np.minimum(e[0]+t*6,e[1]+(1-t)*6))))],c)
def pens(g,L,w=1.6,e=(.5,.15),c=K):
    O=[]
    for p in L:
        p=A(p,float)
        if len(p)<2:continue
        t=np.linspace(0,1,len(p));O.append((p,np.maximum(.45,w*np.minimum(1,np.minimum(e[0]+t*5,e[1]+(1-t)*5)))))
    g.ribs(O,c)
def stip(g,q,tone,n=6000,r=(1.5,3.4),gap=4.6,seed=1,c=K):
    R=R_(seed);x0,y0,x1,y1=q.bounds;p=np.c_[R.uniform(x0,x1,n*4),R.uniform(y0,y1,n*4)];shapely.prepare(q);p=p[shapely.contains_xy(q,p[:,0],p[:,1])];t=np.clip(tone(p),0,1);k=R.random(len(p))<t;p,t=p[k],t[k];seen={};O={}
    for (x,y),v in zip(p,t):
        s=gap*(1.5-.75*v);i=(int(x/s),int(y/s),int(v*3))
        if i in seen:continue
        seen[i]=1;d=round(r[0]+(r[1]-r[0])*v*R.uniform(.7,1.1),1);O.setdefault(d,[]).append(f'M{x:.1f} {y:.1f}h0')
        if len(seen)>=n:break
    for d,l in O.items():g.o.append(f'<path d="{"".join(l)}" stroke="{c}" stroke-width="{d}" stroke-linecap="round" fill="none"/>')
def txt(g,x,y,s,z=30,it=True,an='middle',c=K):g.o.append(f'<text x="{x}" y="{y}" font-family="Fell" font-style="{"italic" if it else "normal"}" font-size="{z}" text-anchor="{an}" fill="{c}">{s}</text>')
def lead(g,a,b,s,z=28,dx=0,dy=0):
    pen(g,[a,b],1.5,sm=False,e=(1,1));txt(g,b[0]+dx,b[1]+dy,s,z)
def frame(g,tab,name):
    r=R_(sum(map(ord,name)))
    for _ in range(120):x,y=r.uniform(20,980,2);g.o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(.5,2):.1f}" fill="{K}" opacity="{r.uniform(.06,.3):.2f}"/>')
    for m,w in((26,4.5),(38,1.5)):
        q=[(m,m),(1000-m,m+1),(1000-m-1,1000-m),(m+1,1000-m-1),(m,m)]
        for a,b in zip(q,q[1:]):pen(g,[a,b],w,sm=False,e=(1,1))
    txt(g,956,82,f'Tab. {tab}.',30,an='end');g.o.append(f'<rect x="{500-len(name)*8.6-20}" y="912" width="{len(name)*17.2+40}" height="44" fill="{S}"/>');txt(g,500,946,name,36)
def fig(g,x,y,n,z=27):txt(g,x,y,f'Fig. {n}.',z)
def paper(g,q,w=3.2):g.fill(q);g.contour(q,w,l=(.6,.6))
def lit(cx,cy,r,b=0,pw=1.6,L=(-.55,-.6)):
    def f(p):
        x,y=(p[:,0]-cx)/r,(p[:,1]-cy)/r;z=np.sqrt(np.clip(1-x*x-y*y,0,1));n=np.hypot(*L);d=(x*L[0]+y*L[1])/n*.75+z*.66;return b+np.clip(1-d,0,1.4)**pw*.75
    return f
def shoot(names,out=None,q=84):
    from playwright.sync_api import sync_playwright as PW
    ims=[]
    with PW() as p:
        b=p.chromium.launch()
        for f in names:
            z=800 if f[-1] in'ab' else 1200;pg=b.new_page(viewport={'width':z,'height':z});pg.set_content(CSS+open(f'art/{f}.svg').read());pg.evaluate('document.fonts.ready.then(()=>1)');pg.wait_for_timeout(120)
            im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im.save(f'../art/{f}.webp',quality=q,method=6);pg.close();ims.append(im)
    if out:
        c=3;W=Image.new('RGB',(c*640,640*-(-len(ims)//c)))
        for i,im in enumerate(ims):W.paste(im.resize((634,634),Image.LANCZOS),(i%c*640,i//c*640))
        W.save(out)
