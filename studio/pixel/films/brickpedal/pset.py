"""worlds and props for brickpedal"""
import sys;sys.path[:0]=['/home/claude/px/vid/brickpedal','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter
from facep import paint
Q_='/home/claude/px/vid/brickpedal/';A_=Q_+'a/';X,Y=X_,Y_;TL=np.tile(B8+.5,(170,140));_b=kit._b
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
def dz(h,w):return TL[:h,:w]
def cache(f,fn):
    p=A_+'c_'+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
TW=lambda x:np.clip(x,0,255).astype(np.uint8)
def tint(im,k,col,a):im[k]=TW(im[k]*(1-a)+np.array(col)*a)
def viewT(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,a,m,x0,y0,al=None):
    x0,y0=int(round(x0)),int(round(y0));h,w=m.shape;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0>=a1 or b0>=b1:return
    q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1]
    if al is not None:k=k&(dz(*k.shape)<al)
    q[k]=a[a0:a1,b0:b1][k]
def spr(im,a,m,x,y,sc=1.,rot=0.,anchor=None,al=None,shade=0.):
    h,w=m.shape;ax,ay=anchor if anchor else (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay
    aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0
    if al is not None:mm&=dz(H_,W_)<al
    if shade:s=np.roll(np.roll(mm,8,0),7,1)&~mm&(dz(H_,W_)<.75);im[s]=TW(im[s]*(1-shade))
    im[mm]=aa[mm];return mm
def ball(r,pal,line):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);_b(q,n//2,n//2,r,hx(pal),line);return q,(q!=(1,2,3)).any(-1)
GOP=('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff',(60,24,4));RCP=('3a0610 7a101c b82028 e2443c fc8a70 ffd0bc',(40,4,14));SWP=('1c5a8c 3c96cc 8ad4f4 d8f6ff ffffff ffffff',(14,40,70));DU=('4a3a34 7a6458 a8907c d0bca4 f0e2cc',(40,28,24))
_BL={}
def bead(im,x,y,r=4.,p=GOP):
    if r<.75:return
    k=(round(r*2)/2,p[0])
    if k not in _BL:_BL[k]=ball(k[0],*p)
    a,m=_BL[k];paste(im,a,m,x-m.shape[1]//2,y-m.shape[0]//2)
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
def glass(a,m,gain=.62):
    h,w=m.shape;g=(a.astype(float)@np.array([.3,.59,.11]))/255.;z=GHP[np.clip(np.floor(np.clip(g*gain,0,.99)*8+(dz(h,w)-.5)*.8),0,7).astype(int)].astype(np.uint8);e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,240,255);return z
# ------------------------------------------------ the woman
WD,MK=pk('wide');CU=pk('cup');FC=pk('face');SCU=pk('sculpt');NK=pk('neck34');TWO=pk('two');HD=pk('head');TB=pk('tube')
def _sky():
    im=ramp(np.clip(.95-.0032*Y+.05*noise(H,W,18,3),0,.99),hx('8a6a7c c88a78 f0ae78 fcd08c ffe8b0 fff6d8'),.9).astype(np.uint8);r=np.random.default_rng(4);x=-4
    while x<W:w,h=int(r.integers(9,20)),int(r.integers(18,90));im[max(0,190-h):,max(0,x):x+w]=(176,120,112);x+=w+int(r.integers(0,4))
    return im
SKY=cache('sky',_sky)
for d in WD+CU+[FC]:d['im'][d['sky']]=SKY[d['sky']]
def _pic(d):          # a road that runs away, for the round frame
    k=d['pic'];ys,xs=np.nonzero(k)
    if not len(ys):return
    y0,y1=ys.min(),ys.max();x0,x1=xs.min(),xs.max();u=(X-x0)/(x1-x0);v=(Y-y0)/(y1-y0);im=ramp(np.clip(.95-.7*v,0,.99),hx('e07848 f0a058 f8c878 fce8b0'),.8);g=v>.52;im[g]=ramp(np.clip(1.1-v*.8,0,.99),hx('6a3c28 98603a c48a4c e0b070'),.8)[g];rd=g&(np.abs(u-.5)<(v-.50)*.62);im[rd]=(66,58,72);im[g&(np.abs(u-.5)<(v-.5)*.04)&((v*14)%1<.6)]=(244,230,200);im[np.hypot(u-.62,v-.34)<.10]=(255,250,220);d['im'][k]=im[k]
for d in WD:_pic(d)
HMS=(int(MK['heart'][0]),int(MK['heart'][1]))
# small beating heart for her chest window
def _minih(sc=.30):
    o=[]
    for a,m in HB:
        ys,xs=np.nonzero(HB[0][1]);cy,cx=ys.mean(),xs.mean();n=int(300*sc);A=np.float32([[sc,0,n/2-cx*sc],[0,sc,n*.62-cy*sc]]);h=int(360*sc);o.append((cv2.warpAffine(a,A,(n,h),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(n,h),flags=0)>0,(n/2,n*.62)))
    return o
MH=cache('minih',_minih)
def chestheart(im,x,y,r,ph,al=1.,hot=0.):
    """round look through dress and ribs at the real heart"""
    R=np.hypot(X-x,Y-y);k=R<r
    im[k]=TW(im[k]*.12+np.array([8,20,48]));z=k&((Y.astype(int)%10==0)|(X.astype(int)%10==0))&(TL[:H,:W]<.4);im[z]=(34,92,134)
    if hot>0:z=k&(TL[:H,:W]<hot*.7*(1-R/r));tint(im,z,(255,70,50),.6)
    a,m,c=MH[int(((ph%1-.15)%1)*24)];q=np.zeros((H,W),bool);ax,ay=int(x-c[0]),int(y-c[1]);h,w=m.shape;q[ay:ay+h,ax:ax+w]=m;q&=k;t_=np.zeros_like(im);t_[ay:ay+h,ax:ax+w]=a;im[q]=t_[q]
    im[np.abs(R-r)<1.5]=(255,214,190) if hot>0 else (200,244,255);im[np.abs(R-r-3)<1.1]=(60,14,30)
# ------------------------------------------------ gauges
def rgauge(v,x,y,r,p,t,val=None,j=0.,name='HEART RATE'):
    """round speedometer"""
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);q=(np.hypot(xx-x-4,yy-y-5)<r+4)&(d>=r+3);v[q]=(v[q]*.4).astype(np.uint8);k=d<r+4;v[k]=ramp(np.clip(.62-.5*((xx-x)+(yy-y))/(2*r+8),0,.99),hx('10141e 3a4a5e 748a9c bccdd4 f6fcfc'),.8)[k] if 0 else MET[np.clip(((.62-.42*((xx[k]-x)+(yy[k]-y))/(r+4)/1.4)*5+TL[:VH,:VW][k]-.5),0,4).astype(int)];v[(d<r+5)&(d>=r+4)]=(10,8,14);v[d<r]=(14,16,28);v[(d<r)&(d>r-1.2)]=(4,4,10)
    a=np.degrees(np.arctan2(xx-x,-(yy-y)));s=(d<r-3)&(d>r-8)&(np.abs(a)<128);u=(a+128)/256;v[s&(u<.5)]=(60,206,150);v[s&(u>=.5)&(u<.72)]=(244,186,60);v[s&(u>=.72)]=(236,58,66);v[s&(((u*12)%1)<.09)]=(14,16,28)
    for i in range(13):g=math.radians(-128+256*i/12);cv2.line(v,(int(x+math.sin(g)*(r-10)),int(y-math.cos(g)*(r-10))),(int(x+math.sin(g)*(r-14)),int(y-math.cos(g)*(r-14))),(210,222,230),1)
    g=math.radians(-128+256*cl(p+j,0,1.03));e=(int(x+math.sin(g)*(r-10)),int(y-math.cos(g)*(r-10)));b=(int(x-math.sin(g)*6),int(y+math.cos(g)*6));cv2.line(v,b,e,(90,10,16),5);cv2.line(v,b,e,(255,84,70),3);cv2.circle(v,(x,y),5,(6,6,12),-1);cv2.circle(v,(x-1,y-1),3,(230,236,240),-1)
    if val is not None:txt(v,(x+1,y+int(r*.56)),val,VT(32),(255,240,214),'mm',(14,16,28))
    txt(v,(x+1,y-int(r*.40)),name[:5],SK,(170,206,214),'mm') if r>38 else None
MET=hx('2a3444 56687a 8ea2b2 c6d4dc f6fcfc').astype(np.uint8)
def hud(v,t,t0,hp,brain,word,col,j=0.,y=24):
    """left: heart rate dial. right: the brain's signal lamp row"""
    y=int(lp(-56,y,ss(t,t0,t0+.18)));h=44
    if y<2:return
    for x0,x1 in((12,152),(158,258)):v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(18,14,20);v[y-1:y+h+1,x0-1:x1+1]=(150,128,104);v[y:y+h,x0:x1]=(20,14,24)
    cx,cy=37,y+31
    for i in range(27):
        a=math.pi*(1-i/26);cc=(60,206,150) if i<13 else (244,186,60) if i<19 else (236,58,66);cv2.line(v,(int(cx+17*math.cos(a)),int(cy-17*math.sin(a))),(int(cx+22*math.cos(a)),int(cy-22*math.sin(a))),cc,2)
    a=math.pi*(1-cl(hp+j,0,1));cv2.line(v,(cx,cy),(int(cx+19*math.cos(a)),int(cy-19*math.sin(a))),(255,240,220),2);cv2.circle(v,(cx,cy),3,(255,240,220),-1);txt(v,(72,y+5),'HEART RATE',SK,(214,190,176));txt(v,(147,y+28),word,VT(32),col,'rm')
    txt(v,(164,y+5),'BRAIN SIGNAL',SK,(176,200,236));n=6
    for i in range(n):
        b=cl(brain*n-i);X0=164+i*15;v[y+17:y+37,X0:X0+12]=(30,36,60)
        if b>.05:hh=int(4+16*b);v[y+37-hh:y+37,X0:X0+12]=(74,154,240);v[y+37-hh:y+39-hh,X0:X0+12]=(190,226,255)
    if brain<.04 and int(t*3)%2==0:v[y+17:y+37,164]=(90,110,160)
# ------------------------------------------------ the tall world: brain on top, pedal on a thyroid cell below
WH=1030;OX=-14;BY=6;PTX,PTY=HD['pt'];OY=int(PTY+BY+10+400);BASE=OY+227
def _tall():
    x,y=np.meshgrid(np.arange(W,dtype=float),np.arange(WH,dtype=float));n1,n2,n3=noise(WH,W,1.2,3),noise(WH,W,5,4),noise(WH,W,26,5)
    v=.24+.09*n3+.03*n2+.22*np.exp(-((x-205)**2+(y-690)**2)/30000)+.20*np.exp(-((x-150)**2+(y-190)**2)/22000);im=ramp(np.clip(v,0,.99),hx('16040c 280814 3e0e1c 581826 762432 94343c b04a48'),.9).astype(np.uint8)
    for i in range(18):       # faint fibres of the blood space
        r=np.random.default_rng(i);p=bez([(r.uniform(-30,330),r.uniform(380,800)) for _ in range(4)],40);cv2.polylines(im,[np.array(p,np.int32)],False,(92,28,40),2);cv2.polylines(im,[np.array(p,np.int32)-1],False,(132,50,56),1)
    # top of the cell sheet, seen a little from above
    S0=BASE-46+3*np.sin(x/23.)+2*np.sin(x/9.);S1=BASE+62+3*np.sin(x/19.+1)
    r=np.random.default_rng(8);pt=[]
    for j in range(8):
        yy=BASE-50+j*8*(1+.18*j);pt+=[(a+r.uniform(-5,5)+(j%2)*(15+j*2),yy+r.uniform(-2,2)) for a in np.arange(-20,340,28+4*j)]
    D=np.stack([np.hypot(x-a,(y-b)*(2.0-.0*b)) for a,b in pt]);o=np.sort(D,0)[:2];e=(o[1]-o[0])/2;k=(y>=S0)&(y<S1);im[k]=ramp(np.clip(.30+.030*np.clip(e,0,12)+.05*n2+.03*n1+.0020*(y-S0),0,.99),hx('4a0e2c 701a3c 98304c c04c5c dc7270 f0a08c fccab0 fff0dc'),.8)[k];im[k&(e<1.3)]=(66,10,36);im[(np.abs(y-S0)<1.2)]=(30,4,18)
    r=np.random.default_rng(12)
    for i in range(240):       # little fingers on the surface
        a,b=int(r.uniform(0,W)),int(r.uniform(BASE-44,BASE+56));im[b-3:b,a:a+1]=(255,206,184);im[b:b+1,a:a+2]=(90,20,44)
    # cut faces with nuclei, then the golden store
    S2=S1+74+5*np.cos((x-14)/38*2*np.pi)+2*n2;k=(y>=S1)&(y<S2);xc=(x-14+4*np.sin(y/22.))/38;f=np.abs(xc-np.round(xc))*38;v=.40+.05*n2+.05*n1+.13*np.exp(-((y-S1)/9)**2)-.004*(y-S1)-.10*np.exp(-(f/4)**2);im[k]=ramp(np.clip(v+.12,0,.99),hx('5a1236 84224a ae3c5c d25e70 ec8c88 fabca6 ffe6d0'),.8)[k];im[k&(f<1.1)]=(66,10,36);im[np.abs(y-S1)<1.3]=(66,10,36)
    ci=np.round(xc-.5)+.5;nx=(xc-ci)*38;ny=y-S1-40-3*np.sin(ci*4);rr=(nx/11.)**2+(ny/13.)**2;q=k&(rr<1);im[q]=ramp(np.clip(.78-.35*(nx/11*.5+ny/13*.5)-.4*rr+.10*n1,0,.99),hx('200a40 3a1668 5a2a92 8048b4 aa78d0 d4b0ea'),.8)[q];im[k&(rr>=1)&(rr<1.25)]=(40,8,46);im[q&(np.hypot(nx+2,ny+2)<3)]=(30,10,56)
    g=y>=S2;im[g]=ramp(np.clip(.44+.10*n2+.10*np.sin(y/5.+n3*3+x/40)+.16*np.exp(-((y-S2)/12)**2),0,.99),hx('5a2404 8a420a bc6a12 e2962a f8c050 ffe08a fff6cc'),.8)[g];im[np.abs(y-S2)<1.3]=(66,14,30)
    b=HD['b'];dx=int(round(OX+150-PTX));m=np.zeros((H,W),bool);a=np.zeros((H,W,3),np.uint8);xs=np.arange(W);j=xs-dx;ok=(j>=0)&(j<W);m[:,ok]=b['m'][:,j[ok]];a[:,ok]=b['im'][:,j[ok]];d=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5);q=im[BY:BY+H];z=(d<9)&~m&(TL[:H,:W]<.8*(1-d/9));q[z]=(250,150,120);q[m]=a[m]
    return im
TALL=cache('tall',_tall);PIT=(OX+150,int(PTY+BY))
SURF=lambda x:BASE-46+3*math.sin(x/23.)+2*math.sin(x/9.)
_r=np.random.default_rng(5);BR=_r.random((260,6))
def cells_(im,t,n=20,y0=430,y1=None,sp=26):
    """red cells drifting in the blood space"""
    y1=y1 or BASE-60
    for i in range(n):
        a,b,c_,d,e,f=BR[i+100];yy=y0+(b*(y1-y0)+t*sp*(.5+c_))%(y1-y0);xx=(a*(W+60)+t*9*(d-.5)*2)%(W+60)-30;sp_=RB if 0 else None;ang=t*(.5+d)*2+i;sx=.35+.65*abs(math.cos(ang));r=9+3*e;cv2.ellipse(im,(int(xx),int(yy)),(int(r+1),max(3,int(r*sx)+1)),f*180,0,360,(44,4,14),-1);cv2.ellipse(im,(int(xx),int(yy)),(int(r),max(2,int(r*sx))),f*180,0,360,(176,32,42),-1);cv2.ellipse(im,(int(xx-1),int(yy-1)),(int(r*.8),max(1,int(r*sx*.75))),f*180,0,360,(212,58,56),-1);cv2.ellipse(im,(int(xx),int(yy)),(int(r*.45),max(1,int(r*sx*.4))),f*180,0,360,(142,20,34),-1)
def hormone(im,t,n,sp=.45,y0=None,x0=None):
    """gold beads that leave the cells and rise into the blood"""
    for i in range(int(n)):
        a,b,c_,d,e,f=BR[i%260];u=(a+t*sp*(.7+.6*b))%1;x=(8+284*c_) if x0 is None else x0[0]+(x0[1]-x0[0])*c_;ys=SURF(x)+6+d*92;y=ys-u*(300+130*e);bead(im,x+7*math.sin(u*7+i),y,(3.,4.,4.,5.,6.5)[i%5]*min(1,u*9))
def rig(im,t,ped,foot=None,lift=0.,brick=None,by=0.,glow=0.,ox=OX,oy=OY,bx=0,rot=0,jx=0):
    """ped 0..1; foot None or on; lift 0..1; brick None or on, by = height above the pad in px"""
    i=int(round(cl(ped)*9));a,m=SCU['ped'][i];b=(X_[:1,:],0)
    ys=np.arange(330)[:,None];sh=np.zeros((330,330),bool);paste(im,a,m,ox+jx,oy)
    if foot:
        if lift>.01:a,m=SCU['lift'][int(round(cl(lift)*6))]
        else:a,m=SCU['foot'][i]
        paste(im,a,m,ox+jx,oy-430)
    if brick:
        a,m=SCU['brick'][i] if by<8 or brick=='flat' else SCU['fall'][min(3,int(cl(1-by/160)*4))]
        paste(im,a,m,ox+jx+bx,oy-by)
def mist(im,x,y,q,n=30,r0=8,col=DU):
    if q<0 or q>.55:return
    for i in range(n):
        a=math.pi*(1+BR[i,3]);d=(24+150*(1-math.exp(-q*6)))*(.45+.75*BR[i,0]);bead(im,x+d*math.cos(a),y+d*.42*math.sin(a)-26*q*BR[i,2],r0*(1-q/.55)*(.25+.9*BR[i,1]**2),col)
# ------------------------------------------------ neck, seen from her left front
def _neckbg():
    v=.26+.10*noise(H,W,26,41)+.03*noise(H,W,3,42)+.30*np.exp(-((X-150)**2+(Y-250)**2)/18000);im=ramp(np.clip(v,0,.99),hx('041a18 08302a 0e4a40 18685a 2c8a76 58ae98'),.9).astype(np.uint8);b=np.abs(X-150)
    r=np.random.default_rng(2)
    for i in range(46):x=r.uniform(-10,310);p=bez([(x,-10),(x+r.uniform(-20,20),160),(x+r.uniform(-20,20),340),(x+r.uniform(-10,10),540)],30);cv2.polylines(im,[np.array(p,np.int32)],False,(8,44,40),3);cv2.polylines(im,[np.array(p,np.int32)-1],False,(38,120,104),1)
    m=NK['m'];s=np.roll(np.roll(m,10,0),12,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=NK['im'][m];return im
NBG=cache('neckbg',_neckbg);_nm=np.array(NK['names']+['']);NTH=np.isin(_nm[NK['pid']],['thy','tar','tve'])
LANE=[np.array(bez(p,60),float) for p in([(190,270),(214,250),(218,160),(222,-20)],[(112,280),(60,270),(44,150),(42,-20)],[(180,300),(208,330),(200,400),(188,540)],[(120,300),(62,330),(50,420),(48,540)])]
def neckbeads(im,t,n,sp=.5):
    for i in range(int(n)):
        a,b,c_,d,e,f=BR[i];P=LANE[i%4];u=(a+t*sp*(.7+.6*b))%1*(len(P)-1);k=int(u);p=P[k]+(P[min(k+1,59)]-P[k])*(u-k);bead(im,p[0]+(c_-.5)*14,p[1]+(d-.5)*8,(3.,3.5,4.5,5.5)[i%4])
# ------------------------------------------------ blood tube
def tubev(v,x,y,lab,sc=1.,rot=0.,t=0.,col=(196,40,48),extra=None):
    a=TB['im'].copy();m=TB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];top=float(TB['top'][1])+36;lv=top+2.5*np.sin(xx/9.+t*7);k=m&(TB['pid']==0)&(yy>lv);BLD=hx('2a0208 54060e 82101a b01e26 d2403c ee7c68 ffc4b0');a[k]=ramp(np.clip(.88-.79*np.abs((xx-w/2+7)/38.)**1.6,0,.99),BLD,.7)[k];a[k&(yy<lv+3)]=(255,140,120);z=k&(xx>w*.27)&(xx<w*.32);a[z]=(255,214,204)
    if extra:extra(a,k)
    z=m&(TB['pid']==0)&(yy>h*.60)&(yy<h*.80)&(xx>9)&(xx<w-10);a[z]=ramp(np.clip(.95-.9*np.abs((xx-w*.42)/w)**1.2,0,.99),hx('8c8478 b8b0a0 dcd4c0 f2ecd8 fffaf0'),.5)[z]
    I=Image.fromarray(a);d=ImageDraw.Draw(I);d.fontmode='1';f_=VT(48 if len(lab)<4 else 32);d.text((w//2-d.textlength(lab,font=f_)//2,int(h*.63)-(0 if len(lab)<4 else -6)),lab,font=f_,fill=(22,18,30));d.line((w*.24,h*.765,w*.74,h*.765),fill=col,width=3);return spr(v,np.array(I),m,x,y,sc,rot,shade=.5)
def tablet(im,x,y,r,tl=.55,rot=0.,p='5c6680 8490a8 a8b4c6 c8d2de e2e8ee f4f6f8 ffffff',line=(26,26,40)):
    hh,ww=im.shape[:2];yy,xx=np.mgrid[0:hh,0:ww].astype(float);th=r*.42*math.sqrt(max(0,1-tl*tl));c,s=math.cos(rot),math.sin(rot);U=(xx-x)*c+(yy-y)*s;V=-(xx-x)*s+(yy-y)*c;ry=max(2,r*tl);e=lambda dv,g:((U/(r+g))**2+((V-dv)/(ry+g))**2)<1
    body=e(0,0)|e(th,0)|((np.abs(U)<r)&(V>0)&(V<th));o=e(0,1.5)|e(th,1.5)|((np.abs(U)<r+1.5)&(V>0)&(V<th));im[o]=line;p=hx(p);R_=lambda v:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(TL[:hh,:ww]-.5)*.7),0,len(p)-1).astype(int)]
    im[body]=R_(.72-.45*(U/r)-.1*(V/r))[body];f=e(0,0);rr=(U/r)**2+(V/ry)**2;v=.80-.16*(U/r)-.16*(V/ry)-.28*((rr>.74)&(rr<.84))+.12*(rr>.86)-.38*(np.abs(U)<max(1.2,r*.05));im[f]=R_(v)[f]
def ringat(v,x,y,r,t,t0,col=(255,214,110)):
    q=t-t0
    if q<0:return
    R=int(r+40*(1-ss(q,0,.3))) if q<.45 else int(r+1.5*math.sin(t*6));cv2.ellipse(v,(int(x),int(y)),(R,R),0,0,360,(20,10,20),5);cv2.ellipse(v,(int(x),int(y)),(R,R),0,0,360,col,2)
def tag(v,x,y,s,col,ink=(255,250,240)):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;x0=int(x-w/2);y=int(y);v[y+3:y+33,x0+3:x0+w+3]=(8,6,12);v[y-2:y+32,x0-2:x0+w+2]=(18,12,20);v[y:y+30,x0:x0+w]=col;v[y:y+2,x0:x0+w]=[min(255,c+50) for c in col];txt(v,(x0+w//2+1,y+16),s,VT(32),ink,'mm')
# ------------------------------------------------ bathroom scale from above
def _scale():
    im=ramp(np.clip(.56+.05*noise(H,W,2,3)+.05*noise(H,W,20,4)-.0004*Y,0,.99),hx('1a3a44 285460 3a707a 56909a 7cb0b4 a8d0ce d4ece6'),.8).astype(np.uint8)
    for a in range(-10,W,52):im[:,max(0,a):max(0,a)+2]=(30,66,74)
    for a in range(16,H,52):im[a:a+2]=(30,66,74)
    d=np.maximum(np.maximum(np.abs(X-150)-112,np.abs(Y-275)-150)+0.,0);rd=np.hypot(np.maximum(np.abs(X-150)-88,0),np.maximum(np.abs(Y-275)-126,0));s=np.hypot(np.maximum(np.abs(X-160)-88,0),np.maximum(np.abs(Y-290)-126,0))<30;im[s]=(im[s]*.45).astype(np.uint8);k=rd<30;im[k]=ramp(np.clip(.86-.0014*(X-150)-.0010*(Y-275)+.03*noise(H,W,1.3,6),0,.99),hx('6a5a56 988680 c0b0a4 e0d4c4 f4ecde fffaf0'),.7)[k];im[k&(rd>28.3)]=(26,16,24);im[k&(rd>25)&(rd<28.3)]=(255,252,244)
    p=(np.abs(X-150)<100)&(Y>225)&(Y<410)&k;rb_=p&((X.astype(int)%9)<2);im[p]=TW(im[p]*.72+np.array([70,20,34])*.28);im[rb_]=(120,70,78)
    c=np.hypot((X-150)/1.,(Y-186)/.72);k=c<62;im[c<66]=(26,16,24);im[k]=(250,244,228);im[k&(Y>196)]=ramp(np.clip(.8-.01*(Y-196),0,.99),hx('8a7a74 b4a69a dccfbe'),.7)[k&(Y>196)]
    for i in range(25):
        a=math.radians(-60+i*5);r1=57;r2=49 if i%4 else 43;cv2.line(im,(int(150+math.sin(a)*r1),int(192-math.cos(a)*r1*.78)),(int(150+math.sin(a)*r2),int(192-math.cos(a)*r2*.78)),(60,40,50),1 if i%4 else 2)
    for sx in(-1,1):         # slippers and the hem of the dress
        fx=150+sx*40;f=((X-fx-sx*4*((Y-330)/60))/25)**2+((Y-338)/66)**2;im[(f<1.10)]=(24,14,30);k=f<1;im[k]=ramp(np.clip(.78-.35*(X-fx)/25-.25*f+.05*noise(H,W,2,9),0,.99),hx('241c44 40386c 665e96 9490bc c2c0dc ecebf8'),.8)[k];k=f<1;e=k&(np.abs(Y-(352-26*(1-((X-fx)/25)**2)))<1.3);im[e]=(60,50,104)
    e=396+9*np.sin(X/13.)+5*np.sin(X/6.);k=Y>e;im[k]=ramp(np.clip(.60+.22*np.sin(X/13.+1)+.10*np.sin(X/5.)-.0014*(Y-400),0,.99),hx('4a2606 6e3c0a 945610 b87418 d49428 e8b244 f6cc6a'),.8)[k];im[np.abs(Y-e)<1.5]=(36,14,10);return im
SCL=cache('scale',_scale)
def scale(t,q):
    im=SCL.copy();a=math.radians(lp(34,-26,q)+1.4*math.sin(t*19));c=(150,196);e=(int(150+math.sin(a)*52),int(196-math.cos(a)*41));cv2.line(im,c,e,(60,8,16),5);cv2.line(im,c,e,(226,40,48),3);cv2.circle(im,c,6,(30,20,30),-1);cv2.circle(im,(149,195),3,(230,220,210),-1);return im
