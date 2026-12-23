"""drawing: places with the people in them, faces, libraries, brain, papers, jars"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/parkedcar']
from kit import *
from facepe import paint
A_='/home/claude/px/vid/parkedcar/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
WP,HP=640,520;RT=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];RW=RT(HP,WP);RIM=RT(H,W);X,Y=X_,Y_
GR=(20,150,138);AMB=(255,186,70)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def pasteL(im,a,m,x,y,al=1.,tint=None):
    """top-left paste with clipping; al dithers"""
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    s=im[y0:y1,x0:x1];q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(RT(H_,W_)[y0:y1,x0:x1]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=np.clip(b*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    s[q]=b[q]
def shad(im,x,y,rx,ry=9,k=.62):
    h,w=im.shape[:2];x0,x1=max(0,int(x-rx)),min(w,int(x+rx)+1);y0,y1=max(0,int(y-ry)),min(h,int(y+ry)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=((xx-x)/rx)**2+((yy-y)/ry)**2;q=RT(h,w)[y0:y1,x0:x1]>d**1.4;s=im[y0:y1,x0:x1];s[q]=(s[q]*(1-k*.75)).astype(np.uint8)
def person(im,s,dx=0,dy=0,rx=46,sh=True,al=1.,tint=None):
    f=s['pt'][-1]
    if sh:shad(im,f[0]+dx,f[1]+dy,rx)
    pasteL(im,s['im'],s['m'],s['o'][0]+dx,s['o'][1]+dy,al,tint)
DECK,LEV,BUS,LIB=pk('deck'),pk('lev2'),pk('bus'),pk('lib');HOOK,WALK,LA,SIT,LBR,KIT,ARM=pk('hook'),pk('walk'),pk('lev2A'),pk('sitB'),pk('libr'),pk('kitchen'),pk('arm')
FC,HD,FR,JR,CART,THY=pk('faces'),pk('heads'),pk('front'),pk('jars'),pk('cart'),pk('thy')
DK=DECK['im'];DUSTR=np.random.default_rng(5).uniform(0,1,(40,4))
def dust(im,t,n=26,col=(255,226,170),up=6):
    h,w=im.shape[:2]
    for a,b,c_,d in DUSTR[:n]:
        x=int((a*w+t*(6+10*c_)+8*math.sin(t*1.3+d*6))%w);y=int((b*h-t*up*(.4+c_))%h)
        if math.sin(t*2+d*20)>-.3:im[y,x]=np.clip(im[y,x]*.3+np.array(col)*.7,0,255)
def rings(v,x,y,q,col=(255,214,120),n=3,r1=70):
    """radio waves leaving the key"""
    for i in range(n):
        u=q*1.9-i*.18
        if 0<u<1:
            r=int(8+r1*u);c=tuple(int(a*(1-u*.55)) for a in col)
            for th,cc in((4,(30,12,30)),(2,c)):cv2.ellipse(v,(x,y),(r,r),0,-70,70,cc,th) if 0 else cv2.ellipse(v,(x,y),(r,r),0,0,360,cc,th)
def led(v,x,y,on,z=1.):
    r=max(2,int(1.6*z));cv2.circle(v,(x,y),r+1,(20,8,14),-1);cv2.circle(v,(x,y),r,(255,60,60) if on else (120,30,40),-1)
    if on:v[y-1:y+1,x-1:x+1]=(255,230,210)
# ---------------------------------------------------------------- faces
def _bg(o,box,pal):
    im=cv2.resize(o[box[1]:box[3],box[0]:box[2]],(W,H),interpolation=0);im=cv2.GaussianBlur(im,(0,0),7).astype(float)/255;return ramp(np.clip(im.mean(-1)*.85+.05+.04*noise(H,W,14,4),0,.99),hx(pal),.9).astype(np.uint8)
BGA=_bg(LEV['im'],(120,0,390,460),'1a1030 34204c 583468 864c7c b86c80 e2987c fccc90');BGB=_bg(BUS['im'],(330,0,600,460),'0e1030 1c1c4a 30306a 4c4a8c 7470aa a89cc2 dccadc');BGD=_bg(KIT[0]['im'],(60,0,330,460),'08201e 0e3432 184e4a 266a62 40887a 6aa892 a4ccac')
KXY=dict(A=(.95,1.05),B=(1.05,.955),D=(1.,1.))
_n0=np.random.default_rng(3).random((H,W))
def face(who,t=0.,eye=1.,worry=0.,gaze=(0,0),smile=0.,o=0,bg=None,dy=0,al=1.,im=None):
    """who A: gold glasses, long face; B: round face, deeper lines; both past seventy. D: the daughter"""
    d=FC[who][o];kx,ky=KXY[who];P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/kx-.006;P[...,1]=.70+(P[...,1]-.70)/ky;sk=d['face']&(P[...,2]>-.045);x,y=P[...,0],P[...,1]
    if (t*.31+dict(A=0,B=.4,D=.7)[who])%1<.035:eye=.05
    a=paint(d['im'],P,d['face'],eye,worry,gaze,.8 if who!='D' else 1.,0.,smile,0.,0.,.18 if who!='D' else 0.);g=(d['im']@np.array([.3,.59,.11]))/255.;mx,my=-.0075,.6985
    if who!='D':
        def ln(k,f=.72):a[k&sk]=(a[k&sk]*f).astype(np.uint8)
        for j,yy in enumerate((.7945,.8020,.8095)[:3 if who=='B' else 2]):ln((np.abs(y-yy-.0014*np.cos((x+.004)*120+j)+.9*(x+.004)**2)<.0006)&(np.abs(x+.004)<.030-.004*j),.78)
        for s,ex in((-1,-.0425),(1,.0305)):
            xx=(x-mx)*s;yy=np.clip((.7225-y)/.030,0,1);ln((np.abs(xx-(.0185+.0135*yy**.8+.002*smile))<.0009)&(y<.7225)&(y>.6935),.84 if who=='A' else .76);ln((np.abs(xx-(.0200+.0135*yy**.8))<.0016)&(y<.7215)&(y>.6945),.90)
            q=(x-ex)*s-.0195
            for k in(-1,0,1):ln((q>0)&(q<.0100)&(np.abs(y-.7625-k*(.0030+q*.35)+.1*q)<.0006),.72)
            ln((np.abs(y-(.7490-.0040*np.clip(1-((x-ex)/.0155)**2,0,1)))<.0008)&(np.abs(x-ex)<.0140),.74)
            if who=='B':ln((np.abs(y-(.7440-.0045*np.clip(1-((x-ex)/.0150)**2,0,1)))<.0007)&(np.abs(x-ex)<.0120),.84)
            if who=='B':ln((np.abs(xx-.0315)<.0009)&(y<.6900)&(y>.6760),.84)
            bu=(x-ex)/.0172*s+.10;by=.86+.10*worry*(1-bu)-.30*np.clip(bu,0,2)**2+.18*worry*np.clip(-bu,0,1);br=sk&(bu>-1.02)&(bu<1.18)&(np.abs((y-.7640)/.0172-by)<.14*np.clip(1.25-np.abs(bu)*.75,.25,1));n=((x*3000).astype(int)+(y*1900).astype(int))%3;a[br]=np.where((n[br]==0)[:,None],(112,98,100),np.where((n[br]==1)[:,None],(186,176,176),(146,132,134)))
        k=sk&(np.hypot((x-.030)/.0022,(y-.722)/.0018)<1)&(who=='B');a[k]=(110,60,44)
    if who=='D' and o>0:
        q=o/3.;u=(x-mx)/.0250;bot=my-.0004-.0165*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(44,8,18);a[z&(y<bot+.005*q)&(np.abs(u)<.6)]=(160,60,66);a[z&(y>my-.0034)&(np.abs(u)<.72)]=(240,232,222);k=sk&(np.abs(u)<1)&(y<=bot)&(y>bot-.0062*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.14,0,.99),hx('561420 7c2430 a03a42 bc5456 d27470 e8998e'),.7);a[k]=w[k]
    if who=='A':                                             # thin gold glasses
        for s,ex in((-1,-.0425),(1,.0305)):
            r=np.maximum(np.abs((x-ex)/.0212)**2.6+np.abs((y-.7600)/.0165)**2.6,0)**(1/2.6);k=sk&(np.abs(r-1)<.085);a[k]=(224,170,64);k=sk&(np.abs(r-1.07)<.03)&(y<.76);a[k]=(96,54,24);k=sk&(r<.93)&(np.abs((x-ex)*.8+(y-.760)*1.-.009)<.0011);a[k]=np.clip(a[k]*.55+np.array([255,250,240])*.45,0,255)
            k=sk&((x-ex)*s>.0212)&(np.abs(y-.7640)<.0012);a[k]=(204,146,50)
        k=sk&(np.abs(x+.006)<.0155)&(np.abs(y-.7665+30*(x+.006)**2)<.0014);a[k]=(224,170,64)
    im=(dict(A=BGA,B=BGB,D=BGD)[who] if bg is None else bg).copy() if im is None else im;m=d['m']
    if dy:m=np.roll(m,dy,0);a=np.roll(a,dy,0);m[:max(0,dy)]=False
    if al<1:m=m&(RIM<al)
    ol=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
    if al>=1:im[ol]=(14,6,20)
    im[m]=a[m];return im
def nighty(im,k=1.):f=im.astype(float);g=(f@np.array([.3,.59,.11]))[...,None];return np.clip(f*(1-.72*k)+(g*np.array([.44,.52,.92])+np.array([4,6,24]))*.72*k,0,255).astype(np.uint8)
# ---------------------------------------------------------------- books and the library
def book(v,x,y,s,rot=0.,al=1.,glow=1.,cover=True,txt_='LEVEL 2'):
    """today's memory: a red book with a car on it"""
    n=128;b=np.zeros((n,n,3),np.uint8);I=Image.fromarray(b);d=ImageDraw.Draw(I);d.fontmode='1'
    d.rectangle((28,16,102,112),fill=(236,222,190));d.rectangle((30,18,104,114),outline=(120,90,70));d.rectangle((22,12,96,108),fill=(196,40,46));d.rectangle((22,12,31,108),fill=(120,16,34));d.rectangle((36,18,91,102),outline=(250,196,84));d.rectangle((22,12,96,13),fill=(252,130,104))
    d.rounded_rectangle((44,46,84,62),4,fill=(255,236,190));d.polygon([(50,47),(56,36),(72,36),(79,47)],fill=(255,236,190));d.polygon([(54,46),(58,39),(63,39),(63,46)],fill=(70,110,170));d.polygon([(65,46),(65,39),(71,39),(75,46)],fill=(70,110,170))
    for a in(53,75):d.ellipse((a-5,56,a+5,66),fill=(40,16,30));d.ellipse((a-2,59,a+2,63),fill=(230,220,210))
    d.text((64,83),txt_,font=SK,fill=(255,226,150),anchor='mm');b=np.array(I);m=b.any(-1);h_,w_=v.shape[:2]
    if glow>0:
        r=s*.95;x0,x1,y0,y1=max(0,int(x-r)),min(w_,int(x+r)),max(0,int(y-r)),min(h_,int(y+r))
        if x1>x0 and y1>y0:yy,xx=np.mgrid[y0:y1,x0:x1];q=RT(h_,w_)[y0:y1,x0:x1]<.75*glow*al*np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)**.8;z=v[y0:y1,x0:x1];z[q]=np.clip(z[q]*.45+np.array([255,206,110])*.55,0,255)
    A=cv2.getRotationMatrix2D((62,62),rot,s/100.);A[0,2]+=x-62;A[1,2]+=y-62;mm=cv2.warpAffine(m.astype(np.uint8),A,(w_,h_),flags=0)>0;aa=cv2.warpAffine(b,A,(w_,h_),flags=0)
    if al<1:mm&=RT(h_,w_)<al
    else:o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;v[o]=(20,6,16)
    v[mm]=aa[mm]
SX,SYY=LIB['slot']
def spine(im,x,y,k=1.,al=1.):
    """the same book seen from its back, in the row"""
    w,h=13,40;x,y=int(x-w//2),int(y-h//2);q=RT(h,w)<al;s=im[y:y+h,x:x+w];b=np.zeros((h,w,3),np.uint8);b[:]=(206,44,48);b[:,:2]=(252,120,96);b[:,-3:]=(130,18,36);b[5:7]=(255,206,96);b[-8:-6]=(255,206,96);b[15:22,3:10]=(255,232,180);s[q]=b[q]
def sheen(im,x,y,r,t,k=.7,col=(255,214,120)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];q=RT(h,w)[y0:y1,x0:x1]<k*np.clip(1-np.hypot(xx-x,yy-y)/r,0,1);z=im[y0:y1,x0:x1];z[q]=np.clip(z[q]*.5+np.array(col)*.5,0,255)
def libA(t,wx=0.,reach=None,book_=True,pull=0.):
    im=LIB['warm'].copy();sheen(im,*LIB['lamp'],70+4*math.sin(t*9),t,.5)
    if book_:sheen(im,SX,SYY,34+4*math.sin(t*6),t,.75);spine(im,SX+0-12*pull,SYY)
    if reach is None:s=LBR['walk'][int(t*6.2)%8];person(im,s2(s),wx,0,40)
    else:person(im,s2(LBR['reach'][reach]),0,0,40)
    dust(im,t);return im
_s2={}
def s2(s):
    k=id(s)
    if k not in _s2:m=s['m'];ys=np.nonzero(m)[0].max();xs=np.nonzero(m[max(0,ys-26):ys+1])[1].mean();q=dict(s);q['pt']=[(s['o'][0]+xs,s['o'][1]+ys-3)];_s2[k]=q
    return _s2[k]
def libB(t,cx,q):
    """the book leaves the trolley and never arrives. q 0..1 flight"""
    im=LIB['cold'].copy();im=(im*.86).astype(np.uint8);h=CART[1]['m'].shape[0];y0=int(SYY+118);jig=int(round(math.sin(t*26)*.8)) if q<=0 else 0
    # the empty place
    k=.5+.5*math.sin(t*8);x,y=int(SX),int(SYY);cv2.rectangle(im,(x-7,y-21),(x+7,y+20),(14,8,26),-1);c_=(255,206,110) if k>.4 else (150,110,90)
    for i in range(-21,21,6):im[y+i:y+i+3,x-8]=c_;im[y+i:y+i+3,x+8]=c_
    im[y-21,x-8:x+9:3]=c_;im[y+21,x-8:x+9:3]=c_
    shad(im,cx+90,y0+176,74,8);pasteL(im,CART[1]['im'],CART[1]['m'],cx,y0+jig)
    if q<=0:book(im,cx+118,y0+48+jig,34,0,1.,.8)
    dust(im,t,20,(150,170,255));return im,(cx+118,y0+48)
# ---------------------------------------------------------------- heads and the brain
_yy,_xx=np.mgrid[0:H,0:W].astype(float)
HBG=bgd('0a0c20 121738 1d2550 2c3a6e 40548e',4,(150,200,120)).astype(np.uint8)
def _glass(d,pal):
    g=(d['im']@np.array([.3,.59,.11]))/255.;a=ramp(np.clip(g*.95,0,.99),hx(pal),.9).astype(np.uint8);m=d['m'];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a[e]=(230,250,255);return a
GLA=_glass(HD['A'],'0a2420 103a32 1a564a 2a7664 4a9c86 86c8b2 d0f0e2');GLB=_glass(HD['B'],'160c2c 2a1846 442864 653e84 8e60a4 bc8cc4 ecccea')
BRM=HD['br']['m'];_f=cv2.morphologyEx(BRM.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
BC=(np.nonzero(BRM)[1].mean(),np.nonzero(BRM)[0].mean())
HOFF=26
def headside(who,t,inside=None,k=0.,glow=0.):
    """see-through head from the side, near half of the brain; inside: picture that shows through the brain, k 0..1"""
    im=HBG.copy();dust(im,t,18,(150,190,255));d=HD[who];g=GLA if who=='A' else GLB;m=d['m'];b=int(round(1.2*math.sin(t*2)))+HOFF;R=lambda a:np.roll(a,b,0)
    q=R(m)&(RIM<.86);im[q]=R(g)[q];br=R(BRM);o=cv2.dilate(br.astype(np.uint8),np.ones((3,3)))>0;im[o]=(20,6,22);im[br]=R(HD['br']['im'])[br]
    if inside is not None and k>0:q=R(_f)&(RIM<k);im[q]=inside[q]
    if glow>0:h=R(HD['hp']['m']);z=cv2.dilate(h.astype(np.uint8),np.ones((5,5)))>0;im[z&(RIM<glow)]=(255,150,50);im[h]=R(HD['hp']['im'])[h]
    return im
FBM,FHM=FR['br']['m'],FR['hp']['m'];FC_=(np.nonzero(FHM)[1].mean(),np.nonzero(FHM)[0].mean());_lab=cv2.connectedComponentsWithStats(FHM.astype(np.uint8));HL=[_lab[3][i] for i in range(1,_lab[0]) if _lab[2][i][4]>60]
BDIM=np.clip(FR['br']['im']*.62+np.array([16,14,44]),0,255).astype(np.uint8)
FOFF=-14
def brainfront(t,k):
    """whole brain, goes see-through as k rises; both hippocampi inside"""
    im=HBG.copy();dust(im,t,22,(150,190,255));R=lambda a:np.roll(a,FOFF,0);m=R(FBM);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(20,6,22);im[m]=R(FR['br']['im'])[m];q=m&(RIM<k*1.2);im[q]=R(BDIM)[q]
    if k>.2:
        h=R(FHM);pu=.5+.5*math.sin(t*6);z=cv2.GaussianBlur(h.astype(np.float32),(0,0),7);q=(RIM<z*(1.1+.5*pu)*k)&m;im[q]=np.clip(im[q]*.4+np.array([255,150,50])*.6,0,255);z=cv2.dilate(h.astype(np.uint8),np.ones((3,3)))>0;im[z]=(40,10,10);im[h]=R(FR['hp']['im'])[h]
    return im
ONE=FR['one'];OM=ONE['m'];OH,OW=OM.shape
_ob=ramp(np.clip(.22+.10*noise(H,W,20,3)+.06*noise(H,W,7,5)+.03*noise(H,W,2,8),0,.99),hx('10081e 1e0f30 301a46 46285c 5e3a70'),.9).astype(np.uint8);OBG=cv2.resize(_ob,(OW,OH),interpolation=0)
_r=np.random.default_rng(14);_c=np.argwhere(cv2.erode(OM.astype(np.uint8),np.ones((19,19)))>0);CELL=[]
for _ in range(4000):
    p=_c[_r.integers(len(_c))]
    if all((p[0]-q[0])**2+(p[1]-q[1])**2>17**2 for q in CELL):CELL.append((int(p[0]),int(p[1])))
    if len(CELL)>=84:break
CELL=[(y,x,_r.uniform(0,6.3),_r.uniform(.0,1.),_r.integers(3,6)) for y,x in CELL]
OG=ramp(np.clip((ONE['im']@np.array([.3,.59,.11]))/255.*.62+.04,0,.99),hx('1a0a20 34163a 522650 743a5e 9a5464 c47c70 eab08a'),.9).astype(np.uint8)
def cellsout(t,q):
    """nerve cells in the filing part: lights that go out one after another. q = share lost (drawn, no number)"""
    im=OBG.copy();o=cv2.dilate(OM.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,4,16);im[OM]=OG[OM]
    for i,(y,x,ph,u,n) in enumerate(CELL):
        d=q*1.0-u*.92;on=d<0;die=cl(d/.10) if d>0 else 0
        col=(255,226,130) if on else tuple(int(lp(a,b,die)) for a,b in zip((255,240,220),(84,52,84)));r=3 if on or die<1 else 2;ln=7+1.4*math.sin(t*3+ph) if on else 7*(1-.45*die)
        for j in range(n):a=ph+j*6.283/n+.3*math.sin(j*3+ph);x1,y1=int(x+ln*math.cos(a)),int(y+ln*math.sin(a));cv2.line(im,(x,y),(x1,y1),(60,20,34) if on else (40,20,50),2);cv2.line(im,(x,y),(x1,y1),tuple(int(c*.86) for c in col),1)
        if on and (t*1.7+u*7)%1<.3:cv2.circle(im,(x,y),6,(255,190,90),1)
        cv2.circle(im,(x,y),r+1,(40,12,26),-1);cv2.circle(im,(x,y),r,col,-1)
        if on:im[y-1,x-1]=(255,255,240)
        if 0<die<1:cv2.circle(im,(x,y),int(5+7*die),(255,250,230),1)
    return im
# ---------------------------------------------------------------- the paper test
def _wood():return ramp(np.clip(.46+.10*noise(H,W,2,3)*0+.07*np.sin(Y/3.1+3*noise(H,W,24,7))+.04*noise(H,W,2,8)+.0004*(300-Y),0,.99),hx('1c0c10 34181a 502824 6e3a2e 8c503a a86a4a c48a62'),.9).astype(np.uint8)
WOOD=_wood()
def paper(t,q,low):
    """a memory test: three words, a clock face drawn wrong, shapes; the score comes out low"""
    im=WOOD.copy();I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';x,y=48,int(lp(560,84,q));d.rectangle((x+8,y+8,x+210,y+350),fill=(24,10,16));d.rectangle((x,y,x+204,y+344),fill=(244,238,220),outline=(60,40,50));d.rectangle((x+66,y-10,x+138,y+8),fill=(150,160,176),outline=(30,24,40));d.rectangle((x+80,y-16,x+124,y-8),fill=(110,120,140),outline=(30,24,40))
    ink=(52,56,110);d.text((x+102,y+28),'MEMORY TEST',font=VT(32),fill=(30,26,44),anchor='mm');d.line((x+14,y+44,x+190,y+44),fill=(150,140,150))
    for i in range(3):
        yy=y+60+i*22;d.rectangle((x+16,yy,x+30,yy+14),outline=(60,50,70));d.line((x+40,yy+12,x+118,yy+12),fill=(170,160,170))
        if i==0:d.line((x+18,yy+7,x+22,yy+12),fill=(20,140,110),width=2);d.line((x+22,yy+12,x+30,yy-2),fill=(20,140,110),width=2);d.line([(x+42+j*6,yy+6+(j%2)*4) for j in range(9)],fill=ink)
        else:
            d.line((x+18,yy+2,x+28,yy+12),fill=(206,40,56),width=2);d.line((x+28,yy+2,x+18,yy+12),fill=(206,40,56),width=2)
    cx,cy,r=x+158,y+92,32;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=ink)
    for i in range(12):a=-1.5+i*.36;d.rectangle((cx+(r-7)*math.cos(a)-1,cy+(r-7)*math.sin(a)-1,cx+(r-7)*math.cos(a)+1,cy+(r-7)*math.sin(a)+1),fill=ink)
    d.line((cx,cy,cx+17,cy+6),fill=ink,width=2);d.line((cx,cy,cx+8,cy+19),fill=ink)
    for ox in(0,26):p=[(x+42+ox+19*math.cos(-1.57+k*1.2566),y+158+19*math.sin(-1.57+k*1.2566)) for k in range(6)];d.line(p,fill=ink)
    yy=y+190;d.text((x+16,yy),'SCORE',font=VT(32),fill=(30,26,44));d.rectangle((x+88,yy+6,x+188,yy+24),outline=(60,50,70));n=int(lp(0,30,low))
    if n:d.rectangle((x+90,yy+8,x+90+n,yy+22),fill=(222,56,66));d.line((x+90,yy+9,x+90+n,yy+9),fill=(255,150,130))
    return np.array(I)
# ---------------------------------------------------------------- daily life: the score of the film
def icon(v,k,x,y,on):
    """bill, pot, key"""
    c=(255,236,196) if on else (96,84,112);l=(20,14,30)
    if k==0:
        cv2.rectangle(v,(x-8,y-9),(x+8,y+9),c,-1)
        for i in(-5,-1,3):v[y+i:y+i+2,x-5:x+(6 if i<3 else 1)]=l if on else (52,44,66)
    elif k==1:cv2.rectangle(v,(x-9,y-3),(x+9,y+8),c,-1);cv2.rectangle(v,(x-10,y-6),(x+10,y-5),c,-1);v[y-9:y-6,x-2:x+3]=c;v[y:y+2,x-13:x-9]=c;v[y:y+2,x+10:x+14]=c
    else:cv2.circle(v,(x-5,y),6,c,-1);cv2.circle(v,(x-5,y),2,l,-1);cv2.rectangle(v,(x,y-1),(x+12,y+1),c,-1);v[y+1:y+6,x+6:x+8]=c;v[y+1:y+6,x+10:x+12]=c
def life(v,t,val,t0=-9,y=24,x=12,w=246,name='DAILY LIFE'):
    """val: three numbers 0..1 (bills, cooking, driving)"""
    y=int(lp(-70,y,ss(t,t0,t0+.16)));h=54
    if y<1:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(236,220,190);v[y:y+h,x:x+w]=(18,13,30);txt(v,(x+7,y+3),name,SK,(236,214,180));cw=(w-10)//3
    for i,q in enumerate(val):
        a=x+7+i*cw;icon(v,i,a+14,y+32,q>.3)
        for j in range(4):
            on=q*4>j+.4;xx=a+32+j*10;c=(70,226,160) if q>.6 else (255,190,70) if q>.3 else (255,84,84);v[y+20:y+45,xx:xx+8]=c if on else (46,38,64)
            if on:v[y+20:y+23,xx:xx+8]=tuple(min(255,z+70) for z in c)
        if q<.12 and int(t*5)%2:v[y+18:y+19,a:a+cw-6]=(255,84,84);v[y+47:y+48,a:a+cw-6]=(255,84,84)
def clock10(v,t,q,x=214,y=108,r=34):
    """ten minutes go by"""
    for rr,c in((r+4,(10,8,18)),(r+2,(236,220,190)),(r-1,(250,246,234))):cv2.circle(v,(x,y),rr,c,-1)
    a1=2*math.pi*q*10/60;P=[(x,y)]+[(int(x+(r-4)*math.sin(a)),int(y-(r-4)*math.cos(a))) for a in np.linspace(0,a1+.001,16)];cv2.fillPoly(v,[np.array(P,np.int32)],(246,170,60))
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+(r-6)*math.sin(a)),int(y-(r-6)*math.cos(a))),(int(x+(r-3)*math.sin(a)),int(y-(r-3)*math.cos(a))),(40,30,50),1)
    cv2.line(v,(x,y),(int(x+r*.74*math.sin(a1)),int(y-r*.74*math.cos(a1))),(24,18,36),2);a2=2*math.pi*q*4;cv2.line(v,(x,y),(int(x+r*.8*math.sin(a2)),int(y-r*.8*math.cos(a2))),(224,60,70),1);cv2.circle(v,(x,y),3,(24,18,36),-1)
# ---------------------------------------------------------------- four jars
def _cab():
    im=ramp(np.clip(.20+.05*np.sin(X/2.7+2*noise(H,W,20,4))+.05*noise(H,W,3,3),0,.99),hx('120a16 241322 3a1e2c 543034 704640 90604e b48262'),.9).astype(np.uint8)
    for y in(262,478):
        b=ramp(np.clip(.62+.06*np.sin(X/9+3*noise(H,W,14,7))-.03*(Y-y),0,.99),hx('241010 44201a 6a3626 8e5034 b27046 d4965e f0c088'),.9).astype(np.uint8);im[y:y+18]=b[y:y+18];im[y:y+1]=(255,216,150);im[y+18:y+26]=(im[y+18:y+26]*.45).astype(np.uint8)
    return im
CAB=_cab();JP=[(82,170),(218,170),(82,386),(218,386)];JN=['THYROID','B12','DEPRESSION','TABLETS']
def jars(t,on):
    """on: four lights 0..1"""
    im=CAB.copy()
    for i,(x,y) in enumerate(JP):
        k=on[i];j=JR['jar'];h,w=j['m'].shape;x0,y0=x-w//2,y-h//2;bob=int(round(2.4*math.sin(t*2.6+i)))
        shad(im,x,y+80,62,8)
        if k>0:sheen(im,x,y+10,104,t,.75*k,(255,200,110))
        m=j['m'];s=im[y0:y0+h,x0:x0+w];s[m]=(j['im'][m]*(.50+.10*k)+np.array([12,16,34])).astype(np.uint8)
        def cont(a,mm,xx,yy,sc):
            A=np.float32([[sc,0,xx-mm.shape[1]/2*sc],[0,sc,yy-mm.shape[0]/2*sc]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);q=cv2.warpAffine(mm.astype(np.uint8),A,(W,H),flags=0)>0;o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,16);im[q]=(aa[q]*(.62+.42*k)).clip(0,255).astype(np.uint8)
        if i==0:cont(THY['im'],THY['m'],x,y+14+bob,.72)
        elif i==1:cont(JR['b12']['im'],JR['b12']['m'],x,y,1)
        elif i==3:cont(JR['tab']['im'],JR['tab']['m'],x,y,1)
        else:
            cont(JR['cloud']['im'],JR['cloud']['m'],x,y+2+bob//2,1.15)
            for r_ in range(9):
                xx=x-30+r_*7;q=(t*1.1+r_*.37)%1;yy=int(y+18+36*q);cv2.line(im,(xx,yy),(xx-1,yy+4),(120,170,240),1)
        # glass in front: two highlights, rim; then the lid
        for yy in range(y-46,y+56):
            if (yy//2)%2==0 or k>.3:im[yy,x-46:x-43]=np.clip(im[yy,x-46:x-43]*.4+np.array([220,240,255])*.55,0,255);im[yy,x+44:x+45]=np.clip(im[yy,x+44:x+45]*.5+np.array([150,190,230])*.45,0,255)
        im[y-52:y-49,x-40:x+18]=np.clip(im[y-52:y-49,x-40:x+18]*.5+np.array([230,245,255])*.5,0,255)
        l=JR['lid'];pasteL(im,(l['im']*(.7+.3*k)).astype(np.uint8),l['m'],x0,y0)
        # paper tag
        w_=len(JN[i])*6+8;cv2.rectangle(im,(x-w_//2-1,y+57),(x+w_//2+1,y+72),(24,12,20),-1);im[y+58:y+72,x-w_//2:x+w_//2]=(244,232,204) if k>.3 else (176,162,150);txt(im,(x,y+65),JN[i],SK,(40,20,34),'mm')
    dust(im,t,22);return im
def lens(v,x,y,r=34):
    """a magnifying glass, enlarges what is under it"""
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);k=d<r;s=np.clip((y+(yy-y)/1.5).astype(int),0,VH-1),np.clip((x+(xx-x)/1.5).astype(int),0,VW-1);z=v[s];v[k]=np.clip(z[k]*1.12+8,0,255).astype(np.uint8)
    cv2.line(v,(int(x+r*.75),int(y+r*.75)),(int(x+r*1.7),int(y+r*1.7)),(20,8,14),11);cv2.line(v,(int(x+r*.75),int(y+r*.75)),(int(x+r*1.7),int(y+r*1.7)),(150,80,50),7);cv2.line(v,(int(x+r*.73),int(y+r*.70)),(int(x+r*1.65),int(y+r*1.62)),(224,150,96),2)
    for rr,c,w in((r,(20,8,14),7),(r,(236,186,84),4),(r-1,(255,236,170),1)):cv2.circle(v,(int(x),int(y)),rr,c,w)
    cv2.ellipse(v,(int(x),int(y)),(r-9,r-9),0,200,250,(255,255,255),2)
