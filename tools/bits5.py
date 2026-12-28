# Third story sheet: tarot. Close-ups of the cards and of the nights that match one.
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
crop('moongame','44c',.36,.09,.42)
crop('milkhare','44c',.5,.32,.3)
crop('moondog','44c',.2,.35,.3)
crop('framefirst','44c',.14,.72,.3)
crop('time','45c',.5,.6,.26)
crop('lamp','45c',.53,.62,.2)
crop('owlear','45c',.33,.09,.34)
crop('hermitcraft','45c',.4,.36,.26)
crop('noname','46c',.37,.02,.26)
crop('change','46c',.52,.32,.24)
crop('antler','46c',.64,.03,.32)
crop('starcarr','46c',.32,.28,.36)
crop('eight','47c',.2,.07,.32)
crop('smith','47c',.44,.17,.34)
crop('stella','47c',.62,.08,.22)
crop('heron','47c',.5,.28,.32)
crop('juggler','48c',.34,.08,.36)
crop('suits','48c',.2,.55,.3)
crop('updown','48c',.62,.55,.26)
crop('hat','48c',.36,.1,.28)
crop('lost','49c',.42,.03,.4)
crop('maison','49c',.38,.5,.26)
crop('sap','49c',.36,.2,.3)
crop('thunderstone','49c',.5,.02,.3)
crop('t1','1c',.18,.12,.36)
crop('t3','3c',.34,.22,.34)
crop('t6','6c',.3,.05,.36)
crop('t12','12c',.16,.13,.34)
crop('t21','21c',.3,.18,.4)
crop('t27','27c',.3,.55,.4)
crop('t29','44c',.14,.02,.4)
crop('t34','34c',.3,.02,.3)
crop('t35','35c',.3,.4,.38)
crop('t36','36c',.3,.25,.4)
names=list(I);N=8;rows=-(-len(names)//N);z=176;out=[]
for k in names:
    g=G()
    try:I[k](g)
    except Exception as e:print('FAIL',k,repr(e))
    out.append(''.join(g.o))
blob='M8 14Q60 6 104 10T192 9Q196 60 191 104T193 191Q140 195 98 191T9 192Q5 140 9 98T8 14Z'
def art(k):
    if k not in CROP:return ''
    n,x,y,s=CROP[k];im=Image.open(f'../art/{n}.webp').convert('RGB');W=im.width;im=im.crop((int(x*W),int(y*W),int((x+s)*W),int((y+s)*W))).resize((400,400),Image.LANCZOS);b=io.BytesIO();im.save(b,'PNG');return f'<clipPath id="c{k}"><path d="{blob}"/></clipPath><image clip-path="url(#c{k})" width="200" height="200" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'+(f'<path d="{blob}" fill="none" stroke="{K}" stroke-width="5"/>' if n[-1]=='p' or n[0] in '34' and len(n)==3 else '')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*200} {rows*200}" width="{N*z}" height="{rows*z}">'+''.join(f'<g transform="translate({i%N*200} {i//N*200})"><rect width="200" height="200" fill="{S}"/><path d="{blob}" fill="{K}"/>{art(names[i])}<g transform="translate(9 9) scale(.91)">{o}</g></g>' for i,o in enumerate(out))+'</svg>'
from playwright.sync_api import sync_playwright as PW
with PW() as p:
    b=p.chromium.launch();q=b.new_page(viewport={'width':N*z,'height':rows*z});q.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);q.wait_for_timeout(700);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
im.save('../art/bits-c1.webp',quality=80,method=6);h=rows*z//2;im.crop((0,0,N*z,h)).save('/tmp/x0.png');im.crop((0,h,N*z,rows*z)).save('/tmp/x1.png')
import json;json.dump(names,open('bits5.json','w'));print(len(names),rows,os.path.getsize('../art/bits-c1.webp'))
