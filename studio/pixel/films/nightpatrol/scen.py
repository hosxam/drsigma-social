"""everything we travel through: bedroom, throat, windpipe, the hair carpet, the air sacs, the chest, and small props"""
import sys;sys.path[:0]=['/home/claude/px/vid/nightpatrol','/home/claude/px']
from kit import *
import kit,npeople
from npeople import Man as BedMan
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
X,Y=X_,Y_;A_='/home/claude/px/vid/nightpatrol/a/';BT=np.tile(B8+.5,(H//8+2,W//8+2))[:H,:W]
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
bt=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def rp(v,p,d=.8,b=None):
    p=hx(p) if isinstance(p,str) else p;b=bt(*v.shape) if b is None else b;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def pl(im,P,c,w=1,cl_=False):cv2.polylines(im,[np.round(np.array(P,float)).astype(np.int32)],cl_,c,w)
def fp(im,P,c,ol=None):
    q=[np.round(np.array(P,float)).astype(np.int32)];cv2.fillPoly(im,q,c)
    if ol:cv2.polylines(im,q,True,ol,1)
# ------------------------------------------------ night: everything outside the lamp light goes blue
_i=np.arange(256.)
DK=np.stack([np.clip(_i*k+o,0,255) for k,o in((.27,5),(.33,8),(.56,22))],-1).astype(np.uint8)[None]
DM_=np.stack([np.clip(_i*k+o,0,255) for k,o in((.52,3),(.60,6),(.84,16))],-1).astype(np.uint8)[None]
WM=np.stack([np.clip(_i*k+o,0,255) for k,o in((1.10,12),(1.02,6),(.80,0))],-1).astype(np.uint8)[None]
def night(im,L=(),amb=0.,warm=True,al=1.):
    """L: [(x,y,r)] lamps; amb 0 = deep night, 1 = day"""
    h,w=im.shape[:2];f=np.full((h,w),amb,np.float32)
    for x,y,r in L:
        x0,x1,y0,y1=max(0,int(x-r*1.5)),min(w,int(x+r*1.5)+1),max(0,int(y-r*1.5)),min(h,int(y+r*1.5)+1)
        if x1<=x0 or y1<=y0:continue
        d=np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y)/r;f[y0:y1,x0:x1]=np.maximum(f[y0:y1,x0:x1],np.clip(1.45-d,0,1.25))
    b=BT[:h,:w];o=cv2.LUT(im,DK);k=f*1.6>b*.8+.1;o[k]=cv2.LUT(im,DM_)[k];k=f>b*.85+.15;o[k]=im[k]
    if warm and L:
        g=np.zeros((h,w),bool)
        for x,y,r in L:g|=np.hypot(X[:h,:w]-x,Y[:h,:w]-y)<r*(.62+.35*b)
        o[g]=cv2.LUT(im,WM)[g]
    return o
# ------------------------------------------------ lantern
def _lan(on):
    a=np.zeros((46,30,3),np.uint8);a[:]=(1,2,3);ol=(24,12,10);br=(214,150,60) if on else (92,92,112);hi=(255,226,140) if on else (150,152,170);sh=(130,78,32) if on else (52,52,70)
    cv2.ellipse(a,(15,9),(7,7),0,180,360,ol,3);cv2.ellipse(a,(15,9),(7,7),0,180,360,br,1)
    fp(a,[(8,14),(11,8),(19,8),(22,14)],br,ol);a[9:13,12:14]=hi;cv2.rectangle(a,(6,14),(24,17),br,-1);cv2.rectangle(a,(6,14),(24,17),ol,1)
    g=a[18:36,8:23];y,x=np.mgrid[0:18,0:15];v=np.clip(1.05-np.hypot((x-7)/9.,(y-10)/12.)*.75,0,.99) if on else .25+.02*(14-x);g[:]=rp(v,'a83c0c e07818 ffb838 ffe078 fff8c8 ffffff' if on else '10121e 1c2030 2c3246 444c64 6a7490',.8)
    if on:fp(a,[(15,20),(18,27),(15,32),(12,27)],(255,255,240))
    else:cv2.line(a,(11,20),(11,30),(120,130,156),1)
    for x_ in(7,15,23):cv2.line(a,(x_,18),(x_,36),ol if x_!=15 else br,1)
    cv2.rectangle(a,(5,36),(25,41),br,-1);a[37:38,6:25]=hi;a[40:41,6:25]=sh;cv2.rectangle(a,(5,36),(25,41),ol,1);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
LANT={0:_lan(0),1:_lan(1)}
def lantern(im,x,y,on=1,sc=1.,sw=0.):
    s=LANT[1 if on else 0]
    if sc!=1. or sw:
        h,w=s.shape[:2];n=int(max(h,w)*sc*1.25)|1;A=cv2.getRotationMatrix2D((15,2),sw,sc);A[0,2]+=n/2-15;A[1,2]+=4-2;s=cv2.warpAffine(s,A,(n,n),flags=0);M.spr(im,s,x,y+n/2-4);return
    M.spr(im,s,x,y+21)
def glow(im,x,y,r,c=(255,196,90),k=.5):
    """dithered halo"""
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)+1),max(0,int(y-r)),min(h,int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y)/r;m=(1-d)*k*1.6>BT[y0:y1,x0:x1];p=im[y0:y1,x0:x1];p[m]=np.clip(p[m]*.62+np.array(c)*.42,0,255).astype(np.uint8)
# ------------------------------------------------ germ: pairs of cocci in a capsule (pneumococcus); and the drop that carries them
GP=hx('3c0630 6e0e50 a81e70 dc3c8c ff70a8 ffb0c8 ffecf0')
def _germ(r):
    n=int(r*6)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);c=n//2
    M.blob(a,c-r*.82,c,r*1.06,r*.88,GP,(40,4,34));M.blob(a,c+r*.82,c,r*1.06,r*.88,GP,(40,4,34));k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
GERMS={r:[cv2.warpAffine(_germ(r),cv2.getRotationMatrix2D(((int(r*6)|1)//2,(int(r*6)|1)//2),q*22.5,1),((int(r*6)|1),)*2,flags=0) for q in range(8)] for r in(2.4,3.4,4.6,6.2,8.5,12.)}
def germ(im,x,y,r=4.6,rot=0.,halo=True):
    k=min(GERMS,key=lambda q:abs(q-r))
    if halo and r>3:cv2.ellipse(im,(int(round(x)),int(round(y))),(int(k*2.3),int(k*1.6)),-math.degrees(rot)*1.,0,360,(255,150,200),1)
    M.spr(im,GERMS[k][int(round(rot/(math.pi/8)))%8],x,y)
def _dropm(n,sq=1.):
    y,x=np.mgrid[0:n,0:n].astype(float);c=n/2-.5;return (x-c)/(n*.44),(y-c)/(n*.44)
def dropl(im,x,y,r,t,ng=3,st=0.,ang=0.):
    """clear droplet r px, stretched by st along ang, germs tumble inside"""
    n=int(r*2.9)|1;x0,y0=int(round(x))-n//2,int(round(y))-n//2;xa,xb,ya,yb=max(0,x0),min(im.shape[1],x0+n),max(0,y0),min(im.shape[0],y0+n)
    if xb<=xa or yb<=ya:return
    U,V=X[ya:yb,xa:xb]-x,Y[ya:yb,xa:xb]-y;c,s=math.cos(ang),math.sin(ang);u=(U*c+V*s)/(r*(1+st));v=(-U*s+V*c)/(r*(1-.45*st));w=1+.05*np.sin(np.arctan2(v,u)*3+t*6);d=np.hypot(u,v)/w;p=im[ya:yb,xa:xb]
    if d.size==0:return
    k=d<1;q=.36+.42*np.clip(d,0,1)**3-.20*(-U*.5-V*.8)/r+.0;col=rp(np.clip(q,0,.99),'0c3468 1c64a4 3c9cd4 7cd0f0 c4f2ff ffffff',.7,BT[ya:yb,xa:xb]);p[k]=(p[k]*.30+col[k]*.70).astype(np.uint8);p[(d>=1)&(d<1+1.5/r)]=(8,22,52);p[(d>.88)&(d<1)&((-U-V)>0)]=(214,248,255)
    for i in range(ng):
        a=i*2.1+t*1.3;ro=.42*r if ng>1 else 0;gr=max(2.4,r*.21) if ng>1 else r*.3;germ(im,x+ro*math.cos(a)*(1+st*.5),y+ro*math.sin(a*1.1),gr,a+t,False)
    cv2.ellipse(im,(int(x-r*.42),int(y-r*.46)),(max(1,int(r*.20)),max(1,int(r*.11))),-35,0,360,(255,255,255),-1)
# ------------------------------------------------ bedroom
_bd=pk('bed');BY=[BedMan(_bd['Y0']),BedMan(_bd['Y1'])];BO=[BedMan(_bd['O0']),BedMan(_bd['O1'])]
def _beard(s,d):
    P=d['P'].astype(float)*1000;ok=s.m&~d['hr']&(P[...,2]>-12);XX,YY=np.where(ok,P[...,0],9e3),np.where(ok,P[...,1],9e3);ax=np.abs(XX);b=bt(s.h,s.w);yaw=np.arctan2(ax,P[...,2]+15)
    hr=np.sin(XX*1.9+P[...,2]*1.1+np.sign(XX)*(745-YY)*.35+1.3*np.sin(YY*.55+XX*.12));n=noise(s.h,s.w,1.1,8);top=np.interp(ax,[0,12,24,30,40,50,60,68,76],[748,746.5,741,734,737,745,757,772,796]);low=690+24*np.clip((85-P[...,2])/70,0,1.2)**1.6
    mo=(ax/27.)**2+((YY-729)/8.5)**2<1;q=np.clip(np.minimum((top-YY)/5.,(YY-low)/3.),0,1)*np.clip((P[...,2]+10)/10,0,1);k=ok&~mo&(q>.04)&(q*1.25+.16*n+.12*hr>b);v=np.clip(.44+.17*hr+.09*n+.10*(YY-705)/40-.0045*np.maximum(0,ax-30)+.06,0,.99);return k,rp(v,'2a2830 45434d 62606c 827f8c a3a0ac c6c3cd e6e4ea',.75)
OB=[_beard(m,_bd[k]) for m,k in zip(BO,('O0','O1'))]
def _room(old):
    """dark wall, big window with the moon, picture or shelf"""
    a='060818 0c1030 141a46 1e285c 2c3a74 40528e' if not old else '0c0a14 181424 262036 362e48 4a405c 645872';st=((X+6)//18%2)*.05;im=rp(.42+st+.09*noise(H,W,26,4+old)+.014*noise(H,W,1.1,5)-.0006*Y+.22*np.exp(-(((X-80)/90)**2+((Y-120)/110)**2)),a)
    x0,x1,y0,y1=(22,130,62,172);s=rp(.12+.34*(Y-y0)/110+.5*np.exp(-(((X-84)**2+(Y-104)**2)/(2*28**2))),'040820 0a1238 122454 1e3e7a 3a68a4 78a8d4');im[y0:y1,x0:x1]=s[y0:y1,x0:x1];r=np.random.default_rng(2+old)
    for i in range(26):im[int(r.integers(y0+3,y1-20)),int(r.integers(x0+3,x1-3))]=(230,238,255)
    k=np.hypot(X-84,Y-104)<20
    if old:k&=np.hypot(X-94,Y-98)>17
    im[k]=rp(.80-.010*(X-74)-.006*(Y-102)+.07*noise(H,W,4,9),'6a7ca4 a4b4cc d8e0e4 f8f8ec ffffff')[k];k=(Y>150+6*np.sin(X*.09)+4*np.sin(X*.23))&(Y<y1)&(X>=x0)&(X<x1);im[k]=(8,12,30)
    fr=(150,164,196) if not old else (120,100,96)
    for q in((x0-6,y0-6,x1+6,y0),(x0-6,y1,x1+6,y1+8),(x0-6,y0-6,x0,y1+8),(x1,y0-6,x1+6,y1+8),(74,y0,78,y1),(x0,132,x1,136)):cv2.rectangle(im,q[:2],q[2:],fr,-1);cv2.rectangle(im,q[:2],q[2:],(14,12,28),1)
    k=(np.abs(X-146)<15+3*np.sin(Y*.03))&(Y>2)&(Y<206);im[k]=rp(.46+.30*np.sin((X-146)*.46+np.sin(Y*.02)*1.5)-.0008*Y,'0c2a40 144a5c 24707c 48989c 88c4bc' if not old else '2a1a14 4a2e20 6e4830 94683e bc9058')[k];im[(np.abs(np.abs(X-146)-15-3*np.sin(Y*.03))<.9)&(Y>2)&(Y<206)]=(8,8,22)
    if not old:
        for i,(x,y) in enumerate(((196,84),(232,110),(268,80),(214,146),(262,152))):   # paper stars on the wall
            p=[(x+(9 if j%2==0 else 4)*math.sin(j*math.pi/5),y-(9 if j%2==0 else 4)*math.cos(j*math.pi/5)) for j in range(10)];fp(im,p,(244,208,110),(60,40,40))
    else:
        cv2.rectangle(im,(196,80),(276,148),(110,76,48),-1);cv2.rectangle(im,(202,86),(270,142),(40,50,62),-1);fp(im,[(202,142),(202,124),(222,104),(238,122),(250,112),(270,130),(270,142)],(74,84,84));cv2.circle(im,(256,98),5,(200,190,150),-1);cv2.rectangle(im,(196,80),(276,148),(18,10,16),1)
    return im
def _dawn(im):
    im=im.copy();x0,x1,y0,y1=(22,130,62,172);s=rp(.30+.62*(Y-y0)/106-.10*np.exp(-((X-60)/40)**2),'4a86c8 7ab0de b4d4e8 fce0b0 ffd070 fff0b8');k=(Y>=y0)&(Y<y1)&(X>=x0)&(X<x1);hl=(Y>150+6*np.sin(X*.09)+4*np.sin(X*.23))&k;fr=((X>=74)&(X<=78))|((Y>=132)&(Y<=136));q=k&~fr;im[q]=s[q];im[hl&~fr]=(70,120,104);d=k&~fr&(np.hypot(X-104,Y-146)<14)&~hl;im[d]=(255,250,214)
    g=~k&(im.sum(-1)<330);im[g]=np.clip(im[g]*1.0+np.array([92,84,70]),0,255).astype(np.uint8);r=((X*.55+Y*1.0)%1000>150)&((X*1.0-Y*.62)>-20)&((X*1.0-Y*.62)<70)&(Y>150)&(Y<330)&(BT<.35);im[r]=np.clip(im[r].astype(int)+[60,46,14],0,255).astype(np.uint8);return im
ROOM_=[_room(0),_room(1)];ROOM_.append(_dawn(ROOM_[0]));_NB=noise(H,W,26,9);_N1=noise(H,W,1,5);_N16=noise(H,W,16,6)
PILL=hx('242a5a 424c86 6e7cb2 a4b2d6 d4def2 f8fbff');DUV_=[hx('0e2a34 164650 226a70 389490 66bcac a4dccc e0f8e8'),hx('241a10 443220 6a5030 927244 b8965c d8bc84 f2e0b4')]
def _front():
    im=np.zeros((H,W,3),np.uint8);m=np.zeros((H,W),bool);e=350+4*np.sin(X*.03+1);k=Y>e;im[k]=rp(.52+.10*_N16+.02*_N1-.0022*(Y-e),PILL)[k];m|=k
    q=np.abs((X-96)/124.)**3.4+np.abs((Y-334)/(40+5*np.sin(X*.05)))**3.0;k=q<1;v=.66-.0028*(X-60)-.0050*(Y-312)+.09*np.sin(X*.10+Y*.13+_N16)-.30*np.exp(-(((X-104)/74)**2+((Y-306)/15)**2));im[k]=rp(v,PILL)[k];im[(np.abs(q-1)<.05)]=(16,16,40);m|=q<1.05;return im,m
FRI,FRM=_front()
def bed(t,old=0,turn=0,face=None,day=0.,br=None):
    """asleep on the back (turn 0) or turned to us (1)"""
    im=ROOM_[2 if day and not old else old].copy();im[FRM]=FRI[FRM];m=(BO if old else BY)[turn];b=1.6*math.sin(t*1.7) if br is None else br
    kw=dict(open=(0.,0.));kw.update(face or {});a=m.face(**kw)
    if old:k,c=OB[turn];a=a.copy();a[k]=c[k]
    x,y=192,int(round(280+(4 if turn else 0)));put(im,a,m.m,x,y)
    lip=(np.abs((X-110)/124.)**3.4+np.abs((Y-352)/24.)**3<1)&(Y>347+3*np.sin(X*.07));im[lip]=FRI[lip];im[(np.abs(Y-(347+3*np.sin(X*.07)))<.8)&(X<222)]=(60,66,110)
    e=(250 if turn else 246)+(Y-262)*(-.14)+6*np.sin(Y*.05+1)+b;top=(214 if turn else 240)+(300-X)*(-.06)+3*np.sin(X*.09)-b;k_=((X>e)&(Y>top))|(Y>368+5*np.sin(X*.04));v=.52+.15*np.sin(X*.06+Y*.045+_NB*.35)+.08*np.sin(X*.03-Y*.09)-.0011*(Y-212)+.012*b
    D=DUV_[old]
    if old:v=v-.12*(((X//17+Y//17)%2)<1)
    else:v=v+.30*((((X+Y*.5)%46-23)**2+((Y-X*.2)%46-23)**2)<14)
    im[k_]=rp(v,D)[k_];ed=k_&~cv2.erode(k_.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im[ed]=(16,12,22);r2=k_&~cv2.erode(k_.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)&~ed;im[r2]=rp(v+.22,D)[r2]
    return im
# night table with ashtray
def ashtray(im,x,y,t,lit=1.,crush=0.,sc=1.):
    """glass ashtray, stubs, one burning cigarette; crush 0..1 presses it out"""
    S=lambda a,b:(int(round(x+a*sc)),int(round(y+b*sc)));ol=(14,12,22)
    cv2.ellipse(im,S(0,10),(int(66*sc),int(19*sc)),0,0,360,(10,8,16),-1)
    cv2.ellipse(im,S(0,6),(int(60*sc),int(20*sc)),0,0,360,(58,86,106),-1);cv2.ellipse(im,S(0,0),(int(60*sc),int(20*sc)),0,0,360,(126,168,184),-1);cv2.ellipse(im,S(0,0),(int(60*sc),int(20*sc)),0,0,360,ol,1);cv2.ellipse(im,S(0,1),(int(48*sc),int(14*sc)),0,0,360,(44,58,76),-1);cv2.ellipse(im,S(0,3),(int(42*sc),int(10*sc)),0,0,360,(92,90,98),-1)
    r=np.random.default_rng(4)
    for i in range(int(70*sc)):a,b=r.uniform(0,6.28),r.uniform(0,1)**.5;p=S(40*b*math.cos(a),3+9*b*math.sin(a));im[min(im.shape[0]-1,p[1]),min(im.shape[1]-1,max(0,p[0]))]=(168,166,172) if i%2 else (50,48,56)
    cv2.ellipse(im,S(0,0),(int(56*sc),int(17*sc)),0,190,262,(236,250,255),max(1,int(sc)))
    def cig(a,b,ang,L,fil=.45,ash=True):
        c,s=math.cos(ang),math.sin(ang);w=5.2*sc;n=np.array([-s,c])*w;P0=np.array(S(a,b),float);P1=P0+np.array([c,s])*L*sc;Pm=P0+(P1-P0)*fil
        fp(im,[P0-n,P1-n,P1+n,P0+n],(238,234,224),ol);fp(im,[P0-n,Pm-n,Pm+n,P0+n],(214,140,66),ol);pl(im,[P0-n*.5,Pm-n*.5],(246,190,120));pl(im,[Pm-n*.5,P1-n*.5],(255,255,255))
        if ash:pl(im,[P1-n*.8,P1+n*.8],(70,66,74),max(1,int(3*sc)))
        return P1,n
    cig(-34,-2,.55,24,.7);cig(20,4,2.7,22,.75);cig(-10,7,-.15,20,.8)
    if crush<=0:
        P1,n=cig(-58,-20,.42,78,.34,False);pl(im,[P1-n,P1+n],(255,120,40),max(2,int(4*sc)));pl(im,[P1-n*.6,P1+n*.6],(255,230,140),max(1,int(2*sc)));return P1
    a=lp(.42,1.25,ss(crush,0,.4));L=lp(78,34,ss(crush,.3,1.));P1,n=cig(lp(-58,-6,ss(crush,0,.4)),lp(-20,-34,ss(crush,0,.4)),a,L,min(.8,.34*78/L),False);o=1-ss(crush,.5,.9);pl(im,[P1-n,P1+n],(int(lp(60,255,o)),int(lp(56,120,o)),int(lp(64,40,o))),max(2,int(4*sc)));return P1
def smoke(im,x,y,t,n=26,h=190,al=1.,c=(176,190,214),wd=1.):
    for i in range(n):
        u=((i/n)+t*.16)%1;a=al*(1-u)**.8;xx=x+wd*(14*u*math.sin(u*9-t*1.6)+10*math.sin(t*.7+u*4)*u);yy=y-u*h;r=2+12*u*wd;x0,x1,y0,y1=max(0,int(xx-r)),min(im.shape[1],int(xx+r)+1),max(0,int(yy-r)),min(im.shape[0],int(yy+r)+1)
        if x1<=x0 or y1<=y0:continue
        d=np.hypot(X[y0:y1,x0:x1]-xx,Y[y0:y1,x0:x1]-yy)/r;k=(d<1)&(BT[y0:y1,x0:x1]<.55*a*(1.1-d*.6));p=im[y0:y1,x0:x1];p[k]=(p[k]*.35+np.array(c)*.65).astype(np.uint8)
# ------------------------------------------------ throat section
SEC=pk('sec')
def sp(k,u,v):up,S_,x0,y0=SEC[dict(lens='V1',big='V2',shut='V0',cough='V0')[k]];return x0-v*S_,y0-u*S_
THR=[(17,46),(8.5,33),(3.5,20),(2.2,6),(3.2,-14),(5.5,-30),(9.5,-37),(10.5,-46),(9.0,-60),(8.6,-90),(8.6,-130)]   # way of a drop: soft palate, back wall, voice box, back of the windpipe
_tl=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(THR,float),axis=0).T))];_tl/=_tl[-1]
def thr(k,u):a=np.array(THR,float);return sp(k,np.interp(u,_tl,a[:,0]),np.interp(u,_tl,a[:,1]))
def thrdir(k,u):a,b=thr(k,max(0,u-.02)),thr(k,min(1,u+.02));return math.atan2(b[1]-a[1],b[0]-a[0])
# ------------------------------------------------ windpipe ride (inside view)
CX,CY=150.,236.
def tunnel(t,z,bend=(0.,0.),sick=0.):
    """looking down the windpipe, z = distance travelled; cartilage hoops, flat muscle at the back (bottom), cilia fur glints, moonlight from behind"""
    dx,dy=X-CX,Y-CY;r0=np.hypot(dx,dy)+1e-3;d=np.clip(118/r0,0,9);k=np.exp(-r0/62);dx,dy=dx-bend[0]*k,dy-bend[1]*k;r=np.hypot(dx,dy)+1e-3;th=np.arctan2(dy,dx);D=np.clip(150/r,0,14)
    back=np.clip((np.sin(th)-.74)/.14,0,1);s=(D*.86+z);ph=(s%1);hoop=np.clip((.36-np.abs(ph-.5))/.07,0,1)*(1-back);T_=((th+math.pi)*40.6).astype(int)%256;n=_TN[(s*60).astype(int)%256,T_];n2=_TN2[(s*24).astype(int)%256,T_]
    e=np.clip((ph-.5)/.36,-1,1)*hoop;fur=np.sin(th*150+n2*2+np.floor(s*14)*2.4)*.5
    v=.60-.075*D+.13*hoop-.17*e+.028*n+.055*n2+.07*back*np.sin(th*34+n2)+.03*fur+.15*np.clip(-np.cos(th-.7),0,1)-.06*np.clip(np.sin(th),0,1)
    im=rp(np.clip(v,.0,.99),_TP if not sick else _TS,.8);k=(np.abs(np.abs(ph-.5)-.37)<.020)&(back<.4)&(D<6);im[k]=_TP[1] if not sick else _TS[1];k=(np.abs(ph-.20)<.022)&(hoop>.4)&(BT<.75)&(D<5);im[k]=(255,226,232) if not sick else (226,206,160);im[r<16]=(6,6,18);return im
_TP=hx('080616 140e2c 261a48 3e2a66 5e3c80 844f92 ac6a9c d08cac ecb8c4 fce6e4');_TS=hx('0c0808 1c1210 302018 483222 64482e 80603c 9c7c50 b89a6c d2ba90 ecdcbc')
_TN=noise(256,256,(1.0,2.2) if 0 else 1.3,3);_TN2=noise(256,256,6,4)
