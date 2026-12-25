"""Acid bucket: hyperemesis and the alkali that stays behind. Drawing functions."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/acidbucket']
from kit import *
import kit
from facepe import paint as fpaint
A_='/home/claude/px/vid/acidbucket/a/';X,Y=X_,Y_;pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'));RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
spr=M.spr;VIO=(150,70,215);LIM=(140,190,30)
WIDE=pk('wide');BUC=pk('buck');ARM=pk('arm');FACE=pk('face');STO=pk('sto');CELL=pk('cell');GUT=pk('gut');TUB=pk('tub');KID=pk('kid');VES=pk('ves');PR=pk('prop')
LP=hx('1c3004 345408 588410 88b81c a8d42c c8ec4c defa7a f0ffae fbffd8');BP=hx('081040 122070 1e3aa4 305cd0 4a84ee 74aafc a4ccff d4e8ff ffffff');KP=hx('1e0634 401064 6a1e98 9234c4 b454e2 cc80f0 e2acf8 f4d8ff ffffff');WP=hx('0c3a5a 1c6890 3a98c0 6cc4e0 a4e4f4 dcf8ff ffffff');SP=hx('4a5068 7a829c a8b0c4 ccd4e0 e8ecf4 ffffff ffffff')
def rgba(n):return np.zeros((n,n,4),np.uint8)
def ballS(r,p,line=(8,6,24),drop=False,txt_=None,cube=False):
    n=int(2*r+8);yy,xx=np.mgrid[0:n,0:n]-(n-1)/2.;o=rgba(n)
    if cube:
        a=r*.95;u=(xx+yy*.0);k=(np.abs(xx)<=a*.86)&(np.abs(yy)<=a*.86);top=k&(yy<-a*.40);sd=k&(xx>a*.42)&~top;v=np.where(top,.95,np.where(sd,.35,.68));m=k
    else:
        if drop:q=np.where(yy<0,np.clip((-yy)/(r*1.55),0,1),0);w=r*np.sqrt(np.clip(1-np.where(yy<0,q**1.25,(yy/r)**2),0,1));m=(np.abs(xx)<=w)&(yy<=r)&(yy>=-r*1.5);d=np.clip(np.hypot(xx/np.maximum(w,1.),np.where(yy>0,yy/r,yy/(1.6*r))),0,1)
        else:d=np.hypot(xx,yy)/r;m=d<=1
        nz=np.sqrt(np.clip(1-d*d,0,1));v=.12+.62*np.clip(-.45*xx/r-.50*yy/r+.72*nz,0,1)+.12*nz;v+=.55*(np.hypot(xx/r+.36,yy/r+.36)<.22)
    bb=np.tile(B8,(n//8+1,n//8+1))[:n,:n];c=p[np.clip((np.clip(v,0,.999)*len(p)+bb*.6).astype(int),0,len(p)-1)];e=dil(m,3)&~m;o[e]=(*line,255);o[m,:3]=c[m];o[m,3]=255
    if txt_:
        im=o[...,:3].copy();txt(im,(n//2,n//2+1),txt_,VT(16) if r<9 else VT(32),(30,6,50),'mm');o[m,:3]=im[m]
    return o
dil=lambda k,n:cv2.dilate(k.astype(np.uint8),np.ones((n,n)))>0
AC={r:ballS(r,LP,(20,34,4),drop=True) for r in range(2,17)};AL={r:ballS(r,BP) for r in range(2,17)};KA={r:ballS(r,KP,(24,4,40),txt_='K' if r>=9 else None) for r in range(2,17)};SA_={r:ballS(r,SP,(24,28,44),cube=True) for r in range(2,17)};WA={r:ballS(r,WP,(6,30,52),drop=True) for r in range(2,17)}
def put_s(im,S,r,x,y):spr(im,S[int(cl(round(r),2,16))],x,y)
def glow(im,x,y,r,c,k=.5):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(im.shape[1],x+r)),int(max(0,y-r)),int(min(im.shape[0],y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];a=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)**1.6*k;a=np.floor(a*8+np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0])/8;im[y0:y1,x0:x1]=np.clip(im[y0:y1,x0:x1]+a[...,None]*np.array(c),0,255).astype(np.uint8)
def spark_(im,x,y,q,c=(240,252,255),n=8,R=26):
    if not 0<=q<=1:return
    for i in range(n):
        a=i*6.283/n+.3;r=4+R*q;x1,y1=x+r*math.cos(a),y+r*math.sin(a);L=int(3*(1-q))+1;im[int(cl(y1,0,H-L)):int(cl(y1,0,H-L))+L,int(cl(x1,0,W-L)):int(cl(x1,0,W-L))+L]=c
    if q<.6:cv2.circle(im,(int(x),int(y)),int(3+R*.7*q),c,1)
# ---------------------------------------------------------------- the bedroom
def flat(o,s=.42,g=0.):return np.clip(o['f'].astype(np.int16)+(o['s']*s).astype(np.int16)+(o['g']*g).astype(np.int16),0,255).astype(np.uint8)
def sky(o):
    q=o['win'];y0,y1=q[:,1].min(),q[:,1].max();u=np.clip((Y-y0)/(y1-y0+1e-6),0,1);im=ramp(np.clip(.12+.80*u+.10*noise(H,W,20,3)+.05*noise(H,W,7,4),0,.99),hx('5a8ac4 7aa8d8 a0c6e6 c4def0 e4eef0 fceedc ffe4bc'),.9);r=np.random.default_rng(2);b=y0+(y1-y0)*(.80+.10*np.repeat(r.random(60),5)[:W]);k=Y>b[None,:];im[k]=(150,150,186);im[k&(RIM<.3)]=(176,172,200);return im
for o_ in WIDE+BUC+ARM:o_['skyim']=sky(o_)
_ph=noise(H,W,9,21);_ph2=noise(H,W,4,22)
def acid(im,o,lv,t,dx=0,dy=0,drops=()):
    """glowing acid inside the bucket at level lv (0..1)"""
    if lv<=.03:return
    R=o['rings'];i=cl(lv*(len(R)-1),0,len(R)-1.001);a=R[int(i)]*(1-i%1)+R[int(i)+1]*(i%1)+np.array([dx,dy]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(a).astype(np.int32)],1);b=o['bin']
    if dx or dy:b=cv2.warpAffine(b.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=0)>0
    m=(m>0)&b;c=a.mean(0);rx=(a[:,0].max()-a[:,0].min())/2;ry=(a[:,1].max()-a[:,1].min())/2;d=np.hypot((X-c[0])/rx,(Y-c[1])/ry)
    v=.50+.10*np.sin(d*15-t*7)*(1-d)+.13*np.sin(_ph*4+t*2.2)+.10*np.sin(_ph2*3-t*3)+.16*np.clip(-(X-c[0])/rx*.6-(Y-c[1])/ry*.6,-1,1)
    for x,y,q in drops:e=np.hypot((X-x-dx)/rx,(Y-y-dy)/ry);v+=.34*np.exp(-((e-q*.9)/.07)**2)*(1-q)
    im[m]=ramp(np.clip(v,.05,.99),LP,.8)[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(238,255,160)
    w=np.clip(1-(c[1]-Y)/(ry*2.2),0,1);k=b&~m&(RIM<w*.8);im[k]=np.clip(im[k]*np.array([.84,1.,.62])+np.array([10,24,0]),0,255).astype(np.uint8)
def droplets(t,o,seq,lv,y0=-20):
    """seq of (time of splash, x offset -1..1): returns falling drops and live rings"""
    R=o['rings'][int(cl(lv*23,0,23))];c=R.mean(0);rx=(R[:,0].max()-R[:,0].min())/2;F,S=[],[]
    for ts,u in seq:
        x=c[0]+u*rx*.62;y=c[1]-.12*rx+.06*rx*math.sin(u*7);q=(t-(ts-.30))/.30
        if 0<=q<1:F.append((x,lp(y0,y,q*q)))
        q=(t-ts)/.55
        if 0<=q<1:S.append((x,y,q))
    return F,S
def crown(im,S,k=1.):
    for x,y,q in S:
        for i in range(9):
            z_=np.random.default_rng(int(abs(x)*13)+i).random(3);a=(z_[0]-.5)*2.4;v0=(22+34*z_[1])*k;px=x+math.sin(a)*v0*1.15*q;py=y+(math.cos(i*2.1)*5*k)-(v0*3.4*q*math.cos(a*.8)-v0*4.2*q*q)
            if q<.72 and py<y+6*k:put_s(im,AC,(3.2+1.8*z_[2]-3.5*q)*k,px,py)
def bucket_room(o1,o0,t,lv,dy=0.,g=1.,seq=(),s=.42,k=1.,y0=-20,sh=True):
    """dy: bucket lifted this many pixels"""
    gg=g*(.18+.5*lv)*(1+.06*math.sin(t*5)) if lv>.03 else 0.
    if dy<=.5:im=flat(o1,s,gg)
    else:
        im=flat(o0,s,gg*.5);b=flat(o1,s,gg);m=o1['bk'];c=o1['bc'][0]
        w=np.exp(-(((X-c[0])/(60*k+dy*.3))**2+((Y-c[1])/(22*k+dy*.1))**2));im[w>.35+RIM*.3]=(im[w>.35+RIM*.3]*.55).astype(np.uint8);A=np.float32([[1,0,0],[0,1,-dy]]);bb=cv2.warpAffine(b,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=bb[mm]
    F,S=droplets(t,o1,seq,lv,y0);acid(im,o1,lv,t,0,-dy if dy>.5 else 0,S);kk=o1['sky'];im[kk]=o1['skyim'][kk]
    for x,y in F:glow(im,x,y,20*k,(90,130,10),.8);put_s(im,AC,7*k+1,x,y)
    front=o1['bk']&~o1['bin']&(Y>np.nonzero(o1['bin'])[0].mean());keep=im[front].copy();crown(im,S,k);im[front]=keep   # splashes stay behind the near wall
    if lv>.03:
        R=o1['rings'][int(cl(lv*23,0,23))];c=R.mean(0);r=np.ptp(R[:,0])/2
        for i in range(int(9)):q=(t*.45+i*.137)%1;x=c[0]+r*.9*math.sin(i*2.4)+4*math.sin(t*2+i);y=c[1]-(70*k+20)*q-(dy if dy>.5 else 0);z=int(1+1.6*(1-q)*k);im[int(cl(y,0,H-z)):int(cl(y,0,H-z))+z,int(cl(x,0,W-z)):int(cl(x,0,W-z))+z]=(226,255,120)
    return im
def dustmote(im,t,n=14):
    for i in range(n):x=(41*i+t*(5+i%4))%295;y=(67*i-t*(3+i%3)+16*math.sin(t*.5+i))%330;im[int(y),int(x)]=np.minimum(255,im[int(y),int(x)].astype(int)+55)
def drops_sweat(im,t,pts):
    for i,(x,y) in enumerate(pts):q=(t*.35+i*.31)%1;spr(im,WA[3],x+math.sin(i)*1,y+14*q)
# ---------------------------------------------------------------- her face
def facebg():
    im=bgd('3a1c30 5a2e40 7e4450 a05c60 bc7672',7,(210,120,130));k=(X-150)**2/190**2+(Y-300)**2/250**2<1.35;v=.70-.18*((X-90)/300)-.0006*(Y-150)+.05*noise(H,W,9,4)+.10*np.sin((X*.6+Y)/31+noise(H,W,30,5)*2);im[k]=ramp(np.clip(v,0,.99),hx('4a4a66 66688a 8486a6 a0a4be b8bcd2 cccfe0 dcdfea e9ebf3'),.9)[k];e=dil(k,3)&~k;im[e]=(40,20,44);return im
FBG=facebg()
_fc={}
def face(t,i=0,o=.8,worry=.7,gaze=(0,0),smile=0.,pale=.55,sweat=1.,dy=0.):
    key=(i,round(o,2),round(worry,2),round(gaze[0],2),round(gaze[1],2),round(smile,2),round(pale,2))
    if key not in _fc:
        if len(_fc)>24:_fc.clear()
        d=FACE[i];a=fpaint(d['im'],d['P'],d['face'],o,worry,gaze,1.,0.,smile,pale=pale);_fc[key]=a
    im=FBG.copy();m=FACE[i]['m'];a=_fc[key]
    A=np.float32([[1,0,0],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;s_=np.roll(np.roll(m,8,0),7,1)&~m;im[s_]=(im[s_]*.6).astype(np.uint8);im[dil(m,3)&~m]=(20,6,16);im[m]=a[m]
    if sweat:
        for j,(x,y) in enumerate(((112,112),(176,104),(196,122),(136,100))):q=(t*.30+j*.27)%1;spr(im,WA[3+(j%2)],x,y+dy+9*q)
    return im
def blink(t,o):return .06 if (t+.7)%2.1<.11 else o
# ---------------------------------------------------------------- inside
def tissue(seed,pal,gl=(150,240,170)):
    a,_,_=cells(H,W,19,15,hx(pal),(10,4,20),seed=seed,jit=.42,nuc=(2.6,2.2,hx('1a1440 3a2c70 6a58a4'),.5));k=.45+.55*np.exp(-(((X-gl[0])**2+(Y-gl[1])**2)/(2*gl[2]**2)));return np.clip(a*k[...,None],0,255).astype(np.uint8)
def comp(d,bg):im=bg.copy();m=d['m'];s=np.roll(np.roll(m,9,0),7,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=d['im'][m];return im
STB=comp(STO,bgd('0a0c26 141a3e 1e2a5a 2c3e78 3c5492',4,(170,230,150)))
CEB=comp(CELL,tissue(5,'2a0a2c 4a1642 6e2856 923e68 b45e7c'));CEB[Y<100]=np.where(((Y<100-6*np.sin(X/21.))&~CELL['m'])[...,None],bgd('16240a 24380e 345012 486a18 5e8620',9,(150,60,130)),CEB)[Y<100]
_c=~CELL['m']&(Y<112);CEB[_c]=bgd('142008 22360c 324e10 466816 5c841e',9,(150,70,120))[_c]
GUB=comp(GUT,tissue(8,'0c1430 16244c 223a6a 34548a 4a70a4'));TUBB=comp(TUB,tissue(6,'1c1034 2e1c50 442c6e 5e4290 7a5cae'));KIB=comp(KID,bgd('06141e 0a2230 103446 184a5e 226276',11,(150,240,170)));VEB=comp(VES,tissue(9,'2a0a24 48163a 6a2850 8e4066 b05e7e'))
_v=VES['pid']==0;VEB[_v]=np.clip(VEB[_v]*np.array([.62,.46,.54]),0,255).astype(np.uint8)
STLIN=np.array([n=='m_lin' for n in STO['names']]+[False])[STO['pid']]&STO['m']
def stomach(t,lv=.5,wave=1.,seq=(),calm=0.):
    im=STB.copy();y0=lp(334,150,lv);s=Y>y0+2.2*wave*np.sin(X/8+t*5)+1.5*wave*np.sin(X/4.3-t*7);k=STLIN&s;v=.46+.12*np.sin(_ph*4+t*2)+.10*np.sin(_ph2*3-t*2.6)-.0010*(Y-y0);im[k]=ramp(np.clip(v,.05,.99),LP,.8)[k];im[k]=(im[k]*.86+STB[k]*.14).astype(np.uint8);e=k&~np.roll(s,1,0);im[e|np.roll(e,1,0)&k]=(240,255,170)
    r=np.random.default_rng(4);ys,xs=np.nonzero(STLIN&(Y>y0+8))
    if len(ys):
        for i in range(16):j=int(r.integers(len(ys)));q=(t*.8+r.random())%1;yy=ys[j]-14*q;R=1+i%3;cv2.circle(im,(int(xs[j]),int(yy)),R,(236,255,160),1) if yy>y0+3 else None
    # acid seeps out of the wall and falls into the pool
    for i,(x,y) in enumerate(((178,96),(262,92),(186,170),(280,160),(236,80),(168,190))):
        q=(t*.75+i*.19)%1;yy=lp(y,y0,q*q) if y<y0 else None
        if yy is not None:put_s(im,AC,2+4*min(1,q*4),x,yy)
    return im
RCB=[[cv2.resize(q,None,fx=1.35,fy=1.35,interpolation=0) for q in L] for L in RB]
_vr=np.random.default_rng(9);VC=[(_vr.uniform(-1,1),_vr.uniform(),_vr.uniform(.75,1.2),int(_vr.integers(8)),i) for i in range(40)]
def cellv(t):return 366                              # centre line of the vessel in the cell picture
def cell(t,pairs,ambient=1.):
    """pairs: list of (split time, size). one drop of each, always together"""
    im=CEB.copy()
    # vessel contents, flowing right
    for x0,q,s,ph,i in VC[:22]:x=(q*380+t*42*s)%380-40;y=373+34*x0-.0*x;spr(im,RB[i%5==0][(ph+int(t*3+i))%8],x,y)
    for ts,big in pairs:
        q=t-ts
        if q<-.35 or q>4:continue
        if q<0:                                            # a white bead swells in the cell
            k=ss(q,-.35,0);glow(im,150,196,34*k,(120,110,60),.8);r=int(2+big*.85*k);cv2.circle(im,(150,196),r+1,(40,20,10),-1);cv2.circle(im,(150,196),r,(255,250,226),-1);continue
        if q<.3:spark_(im,150,196,q/.3,(255,246,190),8,20)
        u=ss(q,0,.75);xa,ya=150,lp(192,78,u);w=cl((q-.75)/3.);xa+=26*math.sin(ts*9)*w;ya-=70*w
        if ya>-20:glow(im,xa,ya,big*2.4,(80,120,10),.7);put_s(im,AC,big,xa,ya)
        u=ss(q,.10,1.15);yb=lp(200,366,u);xb=150+(max(0,q-1.15)*46)
        if xb<330:glow(im,xb,yb,big*2.2,(20,50,130),.7);put_s(im,AL,big*.92,xb,yb)
    return im
_gr=np.random.default_rng(12)
def path(P,u):u=cl(u)*(len(P)-1);i=min(int(u),len(P)-2);f=u-i;return P[i]*(1-f)+P[i+1]*f
def gut(t,t0):
    """acid comes down from the stomach, alkali in from the side: they meet and vanish into clear water"""
    im=GUB.copy();C_,D_=GUT['C'],GUT['D']
    for i in range(26):
        ph=i*.137;T=t-t0+3;q=(T*.55+ph)%1;off=_gr_off[i];side=i%2
        if side==0:
            u=q/.62
            if u<1:p=path(C_,.10+.42*u);put_s(im,AC,6+i%3,p[0]+off[0]*(1-u*.6),p[1]+off[1]*.4)
        else:
            u=q/.62
            if u<1:p=path(D_,u);put_s(im,AL,6+i%3,p[0]+off[0]*.15*(1-u),p[1]+off[1]*.15*(1-u))
        z=(q-.62)/.38;m=path(C_,.52)
        if z>0:
            p=path(C_,.52+.42*z);
            if side==0:spr(im,WA[4+i%2],p[0]+off[0]*z,p[1]+off[1]*.3)
            if z<.5 and side==0:spark_(im,m[0]+off[0]*.4,m[1]+off[1]*.4,z*2,(230,250,255),8,20)
    return im
_gr_off=[(_gr.uniform(-34,34),_gr.uniform(-20,20)) for _ in range(26)]
_av=np.random.default_rng(3);AVP=[(_av.uniform(-1,1),_av.uniform(),_av.uniform(.6,1.1),int(_av.integers(5,9))) for _ in range(70)]
def vessel(t,al=0.,dr=0.,kk=0.,sp=70.):
    """her blood: al = how many alkali beads stay behind, dr = clear fluid coming in, kk = potassium"""
    im=VEB.copy();k=_v&(RIM<.55*al);im[k]=np.clip(im[k]*.6+np.array([30,44,150])*.45,0,255).astype(np.uint8)
    for x0,q,s,ph,i in VC:y=(q*600+t*sp*s*(1.2-.5*x0*x0))%600-40;spr(im,RCB[i%5==0][(ph+int(t*3+i))%8],150+74*x0+3*math.sin(t*2+i),y)
    for i in range(int(len(AVP)*al)):x0,q,s,r=AVP[i];y=(q*600+t*sp*.45*s)%600-40;put_s(im,AL,r,150+80*x0+2*math.sin(t*1.7+i),y)
    for i in range(int(34*dr)):x0,q,s,r=AVP[-1-i];y=(q*600+t*sp*1.6*s)%600-40;put_s(im,WA if i%3 else SA_,r-2,150+80*x0,y)
    for i in range(int(16*kk)):x0,q,s,r=AVP[(i*7+3)%70];y=(q*600+t*sp*1.3*s+90)%600-40;put_s(im,KA,7,150+76*x0,y)
    return im
def tubule(t,sw=1.,kk=0.):
    """salt and water are pulled back into the blood; potassium is pushed out"""
    im=TUBB.copy();xs=TUB['xs'];gy=TUB['gy']
    for i in range(22):q=(i*.171+t*.16*(1+i%3*.2))%1;x=xs[0]+34*math.sin(i*2.4);S=(SA_,WA)[i%2];put_s(im,S,6 if i%2 else 5,x,q*600-40)
    for x0,q,s,ph,i in VC[:26]:y=(q*600-t*48*s)%600-40;spr(im,RB[i%5==0][(ph+int(t*3+i))%8],xs[2]+6+30*x0,y)
    for g,S,n in((0,SA_,5),(1,WA,5)):
        for i in range(int(n*sw)):
            q=(t*.85+i/n)%1;x=lp(xs[0]-8,xs[2]+14,ss(q,0,1));put_s(im,S,8,x,gy[g]+3*math.sin(q*9+i)*(q<.2))
    for i in range(int(5*kk)):
        q=(t*.85+i/5)%1;x=lp(xs[2]+14,xs[0]+6,ss(q,0,.8));y=gy[2]+(170*ss(q,.7,1.)**1.);put_s(im,KA,10,x,y);
    for i in range(int(9*kk)):q=(i*.113+t*.40)%1;put_s(im,KA,9 if i%2 else 8,xs[0]+26*math.sin(i*2.1),lp(gy[2]+20,560,q))
    return im
def garrow(v,p,gi,right,t,col):
    x0,y0=p(TUB['xs'][1],TUB['gy'][gi]);d=1 if right else -1;x0+=int(4*math.sin(t*8))*d;P=np.array([(x0-16*d,y0-26-5),(x0+2*d,y0-31),(x0+2*d,y0-38),(x0+16*d,y0-28),(x0+2*d,y0-18),(x0+2*d,y0-25),(x0-16*d,y0-25)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(14,10,24),1)
def kidneys(t,kk=1.,pulse=0.):
    im=KIB.copy()
    for U in(KID['UL'],KID['UR']):
        for i in range(int(10*kk)):q=(t*.42+i*.1)%1;p=path(U,q);put_s(im,KA,5,p[0],p[1])
    c=KID['bc'];k=kk*ss(t%99,0,1)
    if kk>0:
        for i in range(9):spr(im,KA[4],c[0]+22*math.sin(i*2.2+t*.8),c[1]-1+7*math.cos(i*1.7+t*.6))
    if pulse:
        for U in(KID['UL'],KID['UR']):x,y=U[0];r=int(34+4*math.sin(t*7));cv2.circle(im,(int(x+(12 if x>150 else -10)),int(y)),r,(255,236,150),1)
    return im
def dry(im,t,q):
    """water leaving"""
    for i in range(16):
        u=(q*.8+i*.0625)%1;x=60+(i*47)%190+6*math.sin(t*3+i);put_s(im,WA,(6 if i%3 else 8)*(1-.6*u),x,lp(420,150,u))
    return im
# ---------------------------------------------------------------- props
def P_(im,n,x,y,sc=1.,rot=0.,al=None,tint=None,sh=True):
    o=PR[n];
    if sh:
        z=np.zeros_like(im);k=put(z,o['im'],o['m'],x+9,y+11,sc,rot);im[k]=(im[k]*.55).astype(np.uint8)
    return put(im,o['im'],o['m'],x,y,sc,rot,al,tint)
WALLB=None
def desk(pal='1c0c18 321628 4c2238 683248 844656 9e5c66',wood=True,yb=330,seed=3,gl=(110,180,150)):
    im=bgd(pal,seed,gl)
    if wood:
        k=Y>yb;v=.42+.10*np.sin((X+40*np.sin(Y/60))/3.1+noise(H,W,30,6)*3)*.5+.06*noise(H,W,2,7)-.0006*(Y-yb)+.10*(np.abs((Y-yb)%46)<1)*-1.5;im[k]=ramp(np.clip(v,0,.99),hx('200c06 3a180c 562814 743c1e 925228 ac6a38 c4864e'),.8)[k];im[(Y>=yb)&(Y<yb+3)]=(228,176,120)
    return im
CLOTH=None
def cloth_():
    a=((X+Y)//22%2).astype(int);b=((X-Y)//22%2).astype(int);v=.42+.14*a+.14*b+.05*noise(H,W,1.4,3)+.10*noise(H,W,40,4)-.0004*Y;return ramp(np.clip(v,0,.99),hx('123038 1c4a52 2c6a70 44888a 68a8a6 98c8c2 c8e4dc'),.8)
CLOTH=cloth_();DESK=desk();DESKB=desk('0a1430 122248 1c3464 2a4c82 3c68a0',True,340,5,(150,190,150));DESKG=desk('0e2420 16382f 205042 2e6c58 408a70',True,350,6,(150,200,150));PINK=desk('200a24 3a1440 58225e 7a367c 9a4e98',True,356,7,(150,190,150));TILE=None
def tile():
    u,w=X%52,Y%52;v=.60+.05*noise(H,W,30,5)+.10*(u<3)+.10*(w<3)-.20*(u>49)-.20*(w>49)+.03*noise(H,W,1.5,2);return ramp(np.clip(v,0,.99),hx('3a2438 5a3850 7e546c a07488 c096a4 dcbcc2 f2dede'),.8)
TILE=tile()
def scale_(im,t,a,x=150,y=250,sc=1.,na=5,nb=5,drop=0.):
    """brass balance; + a tips the ALKALI side down"""
    B=PR['bal'];o=B[int(cl(round(a/2.)+8,0,16))];z=np.zeros_like(im);k=put(z,o['im'],o['m'],x+7,y+10,sc);im[k]=(im[k]*.5).astype(np.uint8);put(im,o['im'],o['m'],x,y,sc)
    f=lambda p:((p[0]-150)*sc+x,(p[1]-260)*sc+y);pn=[f(p) for p in o['pn']]
    for (px,py),S,n,s0 in((pn[0],AC,na,1),(pn[1],AL,nb,2)):
        L=[(0,j,4) for j in range(4)]+[(1,j,3) for j in range(3)]+[(2,j,2) for j in range(2)]+[(3,0,1)]
        for row,j,m in L[:n]:put_s(im,S,7.5*sc,px+(j-(m-1)/2)*14*sc,py-(3+row*11)*sc)
    return pn
def lab(im,o_n,x,y,sc,rot,lines,cols):
    """printed words in the middle of a paper label (canvas space)"""
    for (s,dy),c in zip(lines,cols):txt(im,(int(x),int(y+dy)),s,VT(32),c,'mm')
def tag(v,x,y,s,col,ink=(255,255,246)):
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+12;x=int(cl(x-w//2,4,VW-w-4));y=int(y);v[y+3:y+31,x+3:x+w+3]=(8,6,14);v[y:y+28,x:x+w]=col;v[y:y+2,x:x+w]=np.minimum(255,np.array(col)+60);txt(v,(x+w//2+1,y+14),s,VT(32),ink,'mm')
def panel(v,y,h,col):v[y+3:y+h+3,13:261]=(6,6,12);v[y:y+h,10:258]=(14,16,34);v[y:y+2,10:258]=col
def hud(v,t,t0,ph,k=None,y=26):
    """row 1: her blood, normal to alkaline. row 2: potassium"""
    q=ss(t,t0,t0+.18)
    if q<=0:return
    y=int(lp(-80,y,q))
    if y<-6:return
    cc=(110,226,160) if ph<.25 else (150,190,255) if ph<.6 else (110,150,255);h=52 if k is None else 84;panel(v,max(0,y),h,cc);y=max(0,y);txt(v,(17,y+3),'HER BLOOD',VT(32),(238,238,226));txt(v,(252,y+3),'NORMAL' if ph<.25 else 'ALKALINE',VT(32),cc,'ra')
    n=228
    for i in range(0,n,2):u=i/n;c=np.array([84,214,150])*(1-u)+np.array([66,96,250])*u;v[y+34:y+44,18+i:20+i]=c.astype(np.uint8);v[y+34:y+36,18+i:20+i]=np.clip(c+50,0,255).astype(np.uint8)
    x=int(22+(n-10)*ph+1.2*math.sin(t*9));cv2.fillPoly(v,[np.array([(x-8,y+33),(x+8,y+33),(x,y+48)],np.int32)],(10,10,20));cv2.fillPoly(v,[np.array([(x-5,y+35),(x+5,y+35),(x,y+45)],np.int32)],(255,255,240))
    if k is not None:
        low=k<.45;c=(196,110,246) if not low else (240,70,90);txt(v,(17,y+51),'POTASSIUM',VT(32),(238,238,226))
        for i in range(11):x=138+i*10;v[y+58:y+74,x:x+8]=(c if i<round(11*k) else (44,34,60))
def order(v,t,t0,cur,done=0,y=26):
    """three steps"""
    q=ss(t,t0,t0+.16);y=int(lp(-46,y,q))
    if y<0:return
    for i in range(3):
        x=14+i*48;on=i+1==cur;dn=i+1<=done;c=(244,196,60) if on else (40,160,120) if dn else (44,46,70);v[y+3:y+37,x+3:x+43]=(6,6,12);v[y:y+34,x:x+40]=c;v[y:y+2,x:x+40]=np.minimum(255,np.array(c)+60);txt(v,(x+(12 if dn else 21),y+17),str(i+1),VT(32),(20,16,30) if on else (240,240,230),'mm')
        if dn:P=np.array([(x+21,y+17),(x+26,y+23),(x+35,y+10)],np.int32);cv2.polylines(v,[P],False,(10,50,40),5);cv2.polylines(v,[P],False,(220,255,220),2)
BR=asset('brain_side')
def brain(t,risk=0.,feed=0.):
    im=bgd('0a0a24 14143c 201e58 302c76 443e94',13,(150,220,140));d=BR;k=1-.45*risk*(.85+.15*math.sin(t*3));a=np.clip(d['im']*k*np.array([1,1-.06*risk,1+.10*risk]),0,255).astype(np.uint8);z=np.zeros_like(im);m=put(z,a,d['m'],160,262,1.0);s=np.roll(np.roll(m,10,0),8,1);im[s]=(im[s]*.5).astype(np.uint8);im[m]=z[m]
    for i in range(12):                                     # the last thiamine: small amber lights that go out
        x,y=95+(i*53)%130,150+(i*37)%130;u=cl(1-risk*1.5+.4*math.sin(i*3));
        if m[y,x] and u>.05:glow(im,x,y,16*u+4,(200,110,20),.9*u);cv2.circle(im,(x,y),2,(255,220,130),-1)
    return im
