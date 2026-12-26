"""close section: womb wall on the left, placenta fixed to it like a tile, honey-gold water on the right. lift is live"""
import sys;sys.path[:0]=['/home/claude/px/vid/loosetile','/home/claude/px']
from kit import *
from tile import tile
from common import arr,tick,ring,rope,spline
from scipy.ndimage import gaussian_filter
import film3 as F3
HERE='/home/claude/px/vid/loosetile/';A_=HERE+'a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
INK=(20,10,30);MINT=(70,220,170);GO=(255,196,80);HOT=(255,92,84);AQ=(120,220,255)
Y0,YA=246.,140.                      # middle and half length of the placenta
y1=np.arange(H).astype(float);q1=(y1-Y0)/YA
xw0=74+30*((y1-Y0)/260)**2          # inside line of the wall
T1=94*np.sqrt(np.clip(1-np.abs(q1)**3.,0,1));b1=np.clip(1-(q1/.80)**2,0,1)**1.5
Lf=lambda L:.86*L*b1
HONEY=hx('5a2c18 8c4c1c b87424 dc9c34 f2bc50 fcd878 fff0b0');MU=hx('2c0a10 541420 802430 aa3a3c cc5848 e67c5e f4a07c fcc4a0 fee2c8');PALE=hx('6a3040 a05c62 cc8c84 eab8a4 fadcc4 fff2e0')
WAT=ramp(np.clip(.50+.10*nz(34,3)+.05*np.sin(X/23.+Y/31.+nz(20,7)*2)+.20*np.exp(-(((X-260)/90)**2+((Y-130)/190)**2)),0,.99),HONEY,.95).astype(np.uint8)
def _wall():
    d=xw0[:,None]-X;v=.50+.13*np.sin(d/4.6+2.*np.sin(Y/29.)+nz(16,7)*1.4)+.07*np.sin(d/1.9+Y/21.)+.05*nz(1.4,5)-.10*np.abs(d-40)/60;im=ramp(np.clip(v,0,.99),MU,.85)
    for i in range(16):                                    # muscle bundles cut across
        cy=16+i*33+6*math.sin(i*2.);cx=xw0[int(min(cy,519))]-(24+30*((i*7)%3)/2.);r=((X-cx)/8.)**2+((Y-cy)/12.)**2;k=(r<1);im[k]=ramp(np.clip(.62-.25*r+.12*np.sin(X*1.4+Y*.8)-.01*(X-cx),0,.99),MU,.8)[k];im[np.abs(r-1.05)<.12]=(84,18,34)
    z=(d>=0)&(d<9);im[z]=ramp(np.clip(.60+.16*np.sin(Y/2.7+d)+.08*nz(1.6,8)-.03*d,0,.99),PALE,.85)[z];im[np.abs(d-9.5)<.7]=(120,34,48);return im.astype(np.uint8)
WALL=_wall()
def _pla(dusk):
    """placenta in rest coordinates: column = distance from the wall"""
    r_=X;T=np.maximum(T1[:,None],.1);f=r_/T;n5=nz(2.4,9);lb=(q1[:,None]*1.02+1)*3.;lo=np.abs((lb%1)-.5);A=hx('2a0614 4c0c1e 78182a a02c38 c44848 e07060 f49c80') if not dusk else hx('100a20 1c1432 2c2048 403060 584678 746292 9484ae')
    im=ramp(np.clip(.36+.14*n5+.18*(.5-lo)-.05*f,0,.99),A,.9).astype(float);rnd=np.random.default_rng(3)
    for i in range(460):                                   # cells of the mother's blood between the trees
        y=rnd.integers(66,446);x=rnd.uniform(4,max(5,T1[y]-9));c=(150,24,38) if not dusk else (62,40,92);cv2.circle(im,(int(x),int(y)),2,c,-1);im[y-1,int(x)-1 if x>1 else 0]=(230,110,92) if not dusk else (120,100,150)
    seg=[]
    def br(x,y,a,l,w):
        if w<1.1 or l<5:return
        P=[(x,y)]
        for _ in range(4):a+=rnd.uniform(-.16,.16);x-=l/4*math.cos(a);y+=l/4*math.sin(a);P.append((x,y))
        if x<3:return seg.append((np.array(P),w))
        seg.append((np.array(P),w))
        for s in(-1,1):br(x,y,a*.6+s*rnd.uniform(.35,.75),l*rnd.uniform(.62,.8),w*.68)
    for j in range(6):
        y=Y0-YA*.98+(j+.5)/3.06*YA;t=T1[int(y)]
        for dy in(-11,11):br(t-6,y+dy,rnd.uniform(-.12,.12),t*.36,6.5)
    seg.sort(key=lambda s:s[1]);V=hx('5a2c50 8c4c70 c07c90 e8b0b0 fcdccc') if not dusk else hx('2c2444 463c64 645a84 867ca4 a8a0c0')
    for P,w in seg:cv2.polylines(im,[P.round().astype(np.int32)],False,(44,6,26) if not dusk else (14,8,28),int(w*1.5)+3)
    for P,w in seg:
        for j,c in enumerate(V[1:]):cv2.polylines(im,[(P-[0,j*.8]).round().astype(np.int32)],False,tuple(float(z) for z in c),max(1,int(w*1.5)-j*2))
    for P,w in seg:
        if w>2:
            for s,c in((-1,(72,104,214)),(1,(230,56,62))):cv2.polylines(im,[(P+[0,s*w*.3]).round().astype(np.int32)],False,c if not dusk else (90,84,130),max(1,int(w*.3)))
    k=(lo>.475)&(f<.62);im[k]=(96,30,44) if not dusk else (40,30,60)
    k=T-r_<9;v=.62+.12*np.sin(Y/5.)+.10*n5-.03*(T-r_);im[k]=ramp(np.clip(v,0,.99),PALE if not dusk else hx('3a3454 5c5478 80789a a49cb8 c8c2d4'),.85)[k]
    for i,c in((0,(206,52,62)),(1,(72,100,206)),(2,(72,100,206))):
        k=(np.abs(T-r_-4.5-2.*np.sin(Y/13.+i*2.1))<1.3)&(np.sin(Y/19.+i*2)>-.5);im[k]=c if not dusk else (98,92,140)
    k=r_<3;im[k]=ramp(np.clip(.6+.2*np.sin(Y/1.8),0,.99),PALE if not dusk else hx('3a3454 5c5478 80789a a49cb8 c8c2d4'),.8)[k];return u8(im)
PLA,PLD=_pla(False),_pla(True)
_bn=[nz(9,21,.5),nz(3.2,22,.6)]
BLD=hx('1c0208 34040e 500816 700e1e 921a28 b42c34 d04a44')
def _rbc():
    o=[]
    for k in range(10):
        a=k/10*math.pi;h=w=21;y,x=np.mgrid[0:h,0:w].astype(float);x-=10;y-=10;sq=.45+.55*abs(math.cos(a));c,s=math.cos(a*2+.4),math.sin(a*2+.4);u,v=x*c+y*s,(-x*s+y*c)/sq;r=np.hypot(u,v)/8.;m=r<1;vv=.66-.30*np.exp(-(r/.42)**2)*(sq>.6)-.026*(x+y)-.25*np.clip(r-.75,0,1);p=hx('4a0814 86141e bc2a2c e44e42 fa8a70 ffd0b8');b=np.tile(B8,(4,4))[:h,:w];im=p[np.clip((np.clip(vv,0,.99)*len(p)+b*.7).astype(int),0,len(p)-1)].astype(np.uint8);e=(r>=1)&(r<1.18);im[e]=(30,2,12);o.append((im,m|e))
    return o
RBCS=_rbc();RBS=[(cv2.resize(a,(13,13),interpolation=0),cv2.resize(m.astype(np.uint8),(13,13),interpolation=0)>0) for a,m in RBCS]
def spr(im,q,x,y,al=1.):
    a,m=q[:2];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]>0
    if al<1:k=k&(BB[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    im[D][k]=a[s][k]
def ball(im,x,y,r,p,l=INK):
    if r+1<x<W-r-1 and r+1<y<H-r-1:M.blob(im,int(round(x)),int(round(y)),r,r,p,l)
YV=248                                                      # the vessel that tears
def _art():
    u=np.linspace(0,1,50);x=lp(-12,xw0[YV]+1,u);y=YV+34*(1-u)+13*np.sin(u*13)*(1-u*.55);return np.stack([x,y],1)
ART=_art();OXY=hx('1c5a9c 3a9adc 90dcff f0fdff')
def section(t,L,tear=0.,flow=0.,oxy=1.,cord=True,ft=None):
    """L lift in px, tear 0..1 the vessel mouth, flow how hard it bleeds, ft flow clock"""
    ft=t if ft is None else ft;im=WAT.copy();r=np.random.default_rng(9)
    for i in range(16):x=205+(r.uniform(0,95)+6*math.sin(t*.8+i))%95;y=(r.uniform(0,H)-t*r.uniform(5,13))%H;im[int(y):int(y)+2,int(x):int(x)+2]=(255,246,206)
    l=Lf(L);br_=1.2*math.sin(t*1.5);xw=xw0-.10*l;R=X-xw[:,None]-l[:,None];Ri=np.floor(R).astype(int);pm=(Ri>=0)&(R<T1[:,None])&(T1[:,None]>2)
    if cord:
        yc=228;xc=xw[yc]+l[yc]+T1[yc]-3;P=spline([(xc,yc),(xc+26,yc+4+br_),(xc+52,yc+34+2*br_),(xc+84,yc+44),(xc+130,yc+14)],30);rope(im,P,10,t*22*oxy,dusk=0.)
    lost=np.clip((l-7)/15,0,1)*(1-.0*oxy);yy,xx=np.nonzero(pm);rr=np.clip(Ri[yy,xx],0,W-1);a=PLA[yy,rr];dk=(BB[yy,xx]<lost[yy]*.96);a[dk]=PLD[yy[dk],rr[dk]];im[yy,xx]=a
    e=pm&(cv2.erode(pm.astype(np.uint8),np.ones((3,3)))==0);im[e]=(34,4,18)
    w=X<xw[:,None];im[w]=WALL[w]
    pk=(X>=xw[:,None])&(R<0)&(l[:,None]>.7)
    if pk.any():
        s1=np.roll(_bn[0],(int(ft*17)%H,int(ft*5)%W),(0,1));s2=np.roll(_bn[1],(-int(ft*23)%H,0),(0,1));v=.40+.13*s1+.07*s2+.22*np.exp(-((Y-YV)/40)**2)*flow-.16*np.exp(-np.abs(R)/4.)-.10*(np.abs(Y-YV)/150);b=ramp(np.clip(v,0,.99),BLD,.9);im[pk]=b[pk]
    e=(np.abs(X-xw[:,None])<.8)&(np.abs(q1)[:,None]<1.);im[e]=(70,10,28)
    # little anchors: hold at the edges, snapped where it has lifted
    for y in range(int(Y0-YA*.97),int(Y0+YA*.97),8):
        a,b=xw[y],xw[y]+l[y];
        if l[y]<13:cv2.line(im,(int(a)-2,y),(int(b)+3,y+(y//9)%3-1),(52,12,34),4);cv2.line(im,(int(a)-2,y),(int(b)+3,y+(y//9)%3-1),(255,226,196) if l[y]<6 else (238,170,140),2)
        else:s=1.6*math.sin(ft*5+y);cv2.line(im,(int(a)-1,y),(int(a)+4,int(y+s)),(244,190,160),2);cv2.line(im,(int(b)+1,y),(int(b)-4,int(y-s)),(220,160,150),2)
    # vessel
    A=ART-np.array([.10*l[YV],0]);q=[A.round().astype(np.int32)]
    for w_,c in((19,(44,6,24)),(16,(236,164,136)),(12,(196,70,66)),(9,(110,10,26))):cv2.polylines(im,q,False,c,w_)
    n=9
    for j in range(n):
        u=(ft*(.55+.5*flow)+j/n)%1;i=int(u*48);spr(im,RBS[(j+int(t*8))%10],*A[i])
    mx=xw[YV]
    if tear<=0:
        cv2.rectangle(im,(int(mx)-2,YV-6),(int(mx)+16,YV+5),(110,10,26),-1);cv2.line(im,(int(mx)-2,YV-8),(int(mx)+16,YV-8),(236,164,136),3);cv2.line(im,(int(mx)-2,YV+7),(int(mx)+16,YV+7),(236,164,136),3)
        for j in range(2):spr(im,RBS[j*3],mx+((ft*22+j*9)%18),YV)
    else:
        for s in(-1,1):
            z=np.array([(mx-5,YV+s*5),(mx+7*tear+1,YV+s*(9+3*math.sin(ft*9))),(mx+2,YV+s*10),(mx+5*tear,YV+s*14),(mx-6,YV+s*11)]).round().astype(np.int32);cv2.fillPoly(im,[z],(240,170,140));cv2.polylines(im,[z],True,(60,8,26),1)
        if flow>0 and l[YV]>9:
            for j in range(34):                             # jet, then round inside the pocket
                u=(ft*.42+j*.6180)%1;s=1 if j%2 else -1;ex=YA*.70*min(1,L/40.);
                if u<.22:k=u/.22;y=YV+s*4*k;x=mx+k*l[YV]*.72
                else:
                    k=(u-.22)/.78;y=YV+s*(4+ex*(1-(1-k)**1.7));yi=int(np.clip(y,0,H-1));g_=(j*.7548)%1;x=xw[yi]+l[yi]*lp(.72,.20+.62*g_,min(1,k*3))+1.5*math.sin(j*2.3+ft*3)
                yi=int(np.clip(y,0,H-1))
                if l[yi]>8:spr(im,RBCS[(j+int(t*6))%10] if l[yi]>19 else RBS[(j+int(t*6))%10],x,y,1 if u<.9 else (1-u)*10)
    # oxygen: from the wall, through what still holds, out along the cord
    if oxy>0:
        for j in range(30):
            y0=Y0+YA*(.86*(((j*.6180)%1)*2-1));yi=int(y0);u=(t*.36+j*.377)%1
            if l[yi]>8 or T1[yi]<20:continue
            t_=T1[yi];yc=228
            if u<.6:k=u/.6;x=xw[yi]+l[yi]-6+k*(t_-2);y=y0+3*math.sin(k*9+j)
            else:k=(u-.6)/.4;x=xw[yi]+l[yi]+t_-8+k*0;y=lp(y0,yc,k);yj=int(y);x=xw[yj]+l[yj]+T1[yj]-6
            ball(im,x,y,3,OXY,(14,30,70))
    return im
if __name__=='__main__':
    import time;a=[]
    for L,te in((0,0),(14,0),(30,1),(62,1)):s=time.time();a.append(section(1.3+L,L,te,te));print(time.time()-s)
    cv2.imwrite(HERE+'t/sec.png',np.concatenate(a,1)[...,::-1])
