# Night 56, the border page. The outline (step 2) keeps the middle empty on purpose. python3 border.py
_f=open('flame.py').read();exec(_f[:_f.rindex("if __name__==")])
import shutil
X0,X1,Y0,Y1=112,888,22,978;T=128;xi0,xi1,yi0,yi1=X0+T,X1-T,Y0+T,Y1-T;H=T/2
rect=lambda a,b,c,d:A([(a,c),(b,c),(b,d),(a,d)],float)
def edge(P,a,b,c,d,j=1.6):
    # a hand cut rectangle: straight, but not ruler straight
    q=[]
    for s,e in(((a,c),(b,c)),((b,c),(b,d)),((b,d),(a,d)),((a,d),(a,c))):
        s,e=A(s,float),A(e,float);t=np.linspace(0,1,40,endpoint=False);w=np.interp(t,np.linspace(0,1,8),np.r_[0,P.r.normal(0,j,6),0]);v=e-s;v=A([-v[1],v[0]])/np.hypot(*v);q+=[s+(e-s)*u+v*z for u,z in zip(t,w)]
    return A(q)
def vine(P,p,L=56,w=17,n=6):
    # white flames in pairs along a white stem, on the black
    p=cr(p,16);d=np.gradient(p,axis=0);ln=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];ln/=ln[-1];F=[rib(p,np.interp(ln,[0,1],[7,3.5]))];B=[]
    for k in np.linspace(.06,.84,n):
        j=np.searchsorted(ln,k);a=np.arctan2(*d[j][::-1])
        for s in(1,-1):l=L*(1.08-.3*k);F.append(fl(p[j],a+s*.82,l,w,-s*.62,0,.45));B.append(rib(spine(p[j],a+s*.82,l,-s*.62)[9:23],sn(14,3.4)))
    a=np.arctan2(*d[-1][::-1]);F.append(fl(p[-1]-U(a)*8,a,L*.72,w,0));P.put(F,B,gap=3)
def fern(P,p,n=9):
    # a fern made of nothing but the flame stroke
    p=cr(p,18);d=np.gradient(p,axis=0);ln=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];ln/=ln[-1];F=[rib(p,np.interp(ln,[0,1],[8,3]))]
    for k in np.linspace(.07,.9,n):
        j=np.searchsorted(ln,k);a=np.arctan2(*d[j][::-1])
        for s in(1,-1):F.append(fl(p[j],a+s*1.12,np.interp(k,[0,.2,.55,1],[44,60,56,20]),np.interp(k,[0,.6,1],[17,16,9]),-s*.55,0,.42))
    a=np.arctan2(*d[-1][::-1]);F.append(fl(p[-1]-U(a)*8,a,26,9,0));P.put(F,gap=2.6)
def lightshroom(P,x,y,h,r,lean=0):
    # pale cap with black spots, for black ground
    top=A([x+lean,y-h]);st=cr([(x,y),(x+lean*.35,y-h*.5),top],8);P.put([rib(st,np.interp(np.linspace(0,1,len(st)),[0,.2,1],[r*.62,r*.46,r*.34]))],[rib(st[3:-2]+A([k*r*.08,0]),sn(len(st)-5,2.6)) for k in((-1,1) if r>25 else ())],gap=3.5)
    t=np.linspace(pi,2*pi,30);C=np.vstack([np.c_[top[0]+r*np.cos(t),top[1]+r*.95*np.sin(t)],cr([(top[0]+r,top[1]),(top[0]+r*.55,top[1]+r*.2),(top[0],top[1]+r*.26),(top[0]-r*.55,top[1]+r*.2),(top[0]-r,top[1])],6)])
    P.put([C],[ell(top[0]+a*r,top[1]-b*r,s*r,s*r*.85) for a,b,s in((-.5,.3,.14),(-.05,.62,.15),(.12,.2,.12),(.52,.4,.14),(-.8,.1,.06),(.82,.12,.06))]+[rib(cr([top+A([-r*.96,-1]),top+A([0,r*.08]),top+A([r*.96,-1])],8),4)],gap=3.5)
def border():
    P=Print(56);out=edge(P,X0,X1,Y0,Y1);inn=edge(P,xi0,xi1,yi0,yi1);P.mass(out,1);P.mass(inn,0)
    cx,cy=(X0+X1)/2,(Y0+Y1)/2
    for z,x in((1,X0+H),(-1,X1-H)):moth(P,x,Y0+H+4,1.32,z*.32)
    for z,x in((1,X0+H),(-1,X1-H)):lightshroom(P,x-z*10,Y1-20,58,37,-z*4);lightshroom(P,x+z*31,Y1-18,30,19,z*3)
    # moon on top, star flowers on the sides, a sprouting seed at the bottom
    a=np.linspace(-2.2,2.2,40);P.put([np.vstack([np.c_[cx-40*np.cos(a),Y0+H+40*np.sin(a)],np.c_[cx-14-32*np.cos(a*.86),Y0+H+32*np.sin(a*.86)][::-1]+A([24,0])])],gap=3);P.put([star8(cx+20,Y0+H,19,8)],gap=3)
    for x,y in((X0+H,cy),(X1-H,cy),(cx,Y1-H)):P.put([fl((x+11*np.cos(q),y+11*np.sin(q)),q,38,25,0,0,.55) for q in np.linspace(0,2*pi,6,endpoint=False)+pi/6],[rib(A([(x+16*np.cos(q),y+16*np.sin(q)),(x+34*np.cos(q),y+34*np.sin(q))]),A([3.4,.8])) for q in np.linspace(0,2*pi,6,endpoint=False)+pi/6],gap=3);P.put([ell(x,y,8)],gap=3)
    w=9
    for z in(1,-1):
        for y in(Y0+H,Y1-H):o=-1 if y<500 else 1;vine(P,[(cx+z*62,y),(cx+z*140,y+5*o),(cx+z*222,y)],47,17,4)
        x=cx-z*(cx-X0-H)
        for q in(1,-1):e=250 if q<0 else 236;fern(P,[(x,cy+q*50),(x+z*7,cy+q*130),(x-z*5,cy+q*230),(x,cy+q*(e+62))])
    # thin line inside
    for g,h_ in((17,5.5),):
        q=edge(P,xi0+g,xi1-g,yi0+g,yi1-g,1.2);[P.mass(rib(np.vstack([q[i*40:(i+1)*40],q[((i+1)*40)%160]]),h_),1) for i in range(4)];P.mass([ell(*q[i*40],h_/2+.4) for i in range(4)],1)
    return P
def middle(P):
    a,b,c,d=xi0+20,xi1-20,yi0+20,yi1-20;R=P.mask(rect(a,b,c,d));keep=P.I.copy()
    frond(P,[(a-6,760),(a+50,640),(a+92,520),(a+80,400)],92,17,(10,3),3)
    frond(P,[(b+6,560),(b-40,440),(b-100,340),(b-190,292)],84,16,(10,3),3)
    grass(P,a+4,b-4,d+2,24,(20,50),7)
    fiddle(P,(b-62,d+4),176,14,44,1.7,-1,(25,9))
    for x,y,h,r,l in((a+88,d,104,62,6),(a+188,d+2,58,38,8),(a+30,d+2,46,27,-4)):shroom(P,x,y,h,r,.68,l)
    # the salamander: one bent line, thick in the middle
    sp=cr([(392,262),(424,300),(452,344),(508,392),(560,452),(560,528),(500,574),(432,606),(420,668),(470,706),(520,690)],16);k=np.linspace(0,1,len(sp));w=np.interp(k,[0,.05,.13,.2,.32,.46,.56,.75,1],[40,62,64,46,72,68,44,24,3]);n=nrm(sp);F=[rib(sp,w),ell(*(sp[3]),25)]
    for u,s,l in((.235,1,1),(.235,-1,1),(.5,1,1),(.5,-1,1)):
        i=int(u*len(sp));t_=np.arctan2(*(sp[i+2]-sp[i-2])[::-1]);b0=sp[i]+n[i]*s*w[i]*.3;fw=-1 if u<.4 else 1;e1=b0+U(t_+s*(1.45 if fw>0 else 1.75))*56;e2=e1+U(t_+s*(1.45+fw*-.75 if fw>0 else 2.5))*46;F.append(rib(cr([b0,e1,e2],8),np.linspace(26,13,17)));g=np.arctan2(*(e2-e1)[::-1]);F+=[fl(e2-U(g+q)*5,g+q,30,9.5,.1) for q in(-.75,-.25,.25,.75)]
    P.mass(F,1,7)
    sm=P.mask(rib(sp,w));sr=np.random.default_rng(3);sq=[]
    for i,(u,o,s) in enumerate(((.13,0,8),(.20,-.12,9),(.265,.18,12),(.31,-.2,12),(.36,.16,14),(.41,-.18,12),(.46,.15,12),(.51,-.1,10),(.565,.06,10),(.62,0,8),(.675,0,7),(.73,0,6),(.79,0,4.5))):
        j=int(u*len(sp));t_=np.arctan2(*(sp[j+2]-sp[j-2])[::-1]);c_=sp[j]+n[j]*o*w[j];sq.append(cr(ell(*c_,s*1.35,s*.85,t_,7)+sr.normal(0,.9,(7,2)),5,True))
    P.mark(sq,0,sm)
    for z in(1,-1):e=sp[9]+n[9]*z*17;P.mark([ell(*e,8)],0);P.mark([ell(*e,4)],1)
    fill(P,P.mask(rect(a+14,b-14,c+14,d-70)),15,9,14,big=19,seed=6,air=2.6)
    P.I=np.where(R==1,P.I,keep)
if __name__=='__main__':
    P=border();P.salt=0;P.save('56');shutil.copy('../art/56b.webp','/tmp/56b.webp');middle(P);P.save('56');shutil.copy('/tmp/56b.webp','../art/56b.webp')
    c=lambda p:A(p+p[:1],float);cx=500
    shapes('56',[(c([tuple(q) for q in rect(X0,X1,Y0,Y1)]),7),(c([tuple(q) for q in rect(xi0,xi1,yi0,yi1)]),7)]+[(ring(x,y,48),5) for x in(X0+H,X1-H) for y in(Y0+H,Y1-H)]+[(ring(x,y,44),5) for x,y in((500,Y0+H),(500,Y1-H),(X0+H,500),(X1-H,500))]+[(A([(500+z*60,y),(500+z*270,y)]),3) for z in(1,-1) for y in(Y0+H,Y1-H)]+[(A([(x,500+z*56),(x,500+z*350)]),3) for z in(1,-1) for x in(X0+H,X1-H)])
