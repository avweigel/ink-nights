# Fourth story sheet: close-ups of nights 50 to 55.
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
crop('press','50c',.1,.03,.3)
crop('akantus','50c',.1,.42,.3)
crop('horror','50c',.6,.6,.36)
crop('drill','50c',.28,.6,.42)
crop('rootsfl','51c',.34,.7,.32)
crop('walkers','51c',.35,.08,.3)
crop('poppyseed','51c',.14,.34,.24)
crop('foldcut','51c',.5,.34,.36)
crop('dunhuang','52c',.32,.32,.36)
crop('tinners','52c',.42,.6,.26)
crop('trace','52c',.1,.5,.36)
crop('riddle','52c',.62,.28,.3)
crop('thistleleg','53c',.36,.1,.28)
crop('facing','53c',.28,.24,.44)
crop('goldfinch','53c',.38,.34,.24)
crop('halfonly','53c',.02,.24,.44)
crop('tuonela','54c',.4,.32,.3)
crop('blackswan','54c',.1,.14,.4)
crop('urd','54c',.1,.74,.34)
crop('longflames','54c',.6,.34,.34)
crop('backlight','55c',.34,.33,.32)
crop('visitor','55c',.3,.12,.4)
crop('sconce','55c',.36,.6,.28)
crop('leavewhite','55c',.26,.3,.24)
crop('firesal','56c',.33,.22,.34)
crop('regrow','56c',.4,.44,.28)
crop('borders','56c',.1,.0,.3)
crop('corners','56c',.1,.8,.2)
names=list(I);N=8;rows=-(-len(names)//N);z=176;out=[]
for k in names:
    g=G()
    try:I[k](g)
    except Exception as e:print('FAIL',k,repr(e))
    out.append(''.join(g.o))
blob='M8 14Q60 6 104 10T192 9Q196 60 191 104T193 191Q140 195 98 191T9 192Q5 140 9 98T8 14Z'
def art(k):
    if k not in CROP:return ''
    n,x,y,s=CROP[k];im=Image.open(f'../art/{n}.webp').convert('RGB');W=im.width;im=im.crop((int(x*W),int(y*W),int((x+s)*W),int((y+s)*W))).resize((400,400),Image.LANCZOS);b=io.BytesIO();im.save(b,'PNG');return f'<clipPath id="c{k}"><path d="{blob}"/></clipPath><image clip-path="url(#c{k})" width="200" height="200" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'+(f'<path d="{blob}" fill="none" stroke="{K}" stroke-width="5"/>' if n[-1]=='p' or n[0] in '345' and len(n)==3 else '')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*200} {rows*200}" width="{N*z}" height="{rows*z}">'+''.join(f'<g transform="translate({i%N*200} {i//N*200})"><rect width="200" height="200" fill="{S}"/><path d="{blob}" fill="{K}"/>{art(names[i])}<g transform="translate(9 9) scale(.91)">{o}</g></g>' for i,o in enumerate(out))+'</svg>'
from playwright.sync_api import sync_playwright as PW
with PW() as p:
    b=p.chromium.launch();q=b.new_page(viewport={'width':N*z,'height':rows*z});q.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);q.wait_for_timeout(700);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
im.save('../art/bits-d2.webp',quality=80,method=6);h=rows*z//2;im.crop((0,0,N*z,h)).save('/tmp/x0.png');im.crop((0,h,N*z,rows*z)).save('/tmp/x1.png')
import json;json.dump(names,open('bits6.json','w'));print(len(names),rows,os.path.getsize('../art/bits-d2.webp'))
