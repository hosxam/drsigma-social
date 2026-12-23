"""places and moving parts for overheard"""
import sys;sys.path.insert(0,"/home/claude/px");sys.path.insert(0,"/home/claude/px/vid/overheard")
from kit import *
import kit
from ofacep import paint
from scipy.ndimage import gaussian_filter
O_='/home/claude/px/vid/overheard/';A_=O_+'a/'
X,Y=X_,Y_;TL=np.tile(B8+.5,(140,70))
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
dz=lambda h,w:TL[:h,:w]
U8=lambda x:np.clip(x,0,255).astype(np.uint8)
def viewT(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,a,m,x0,y0):
    x0,y0=int(x0),int(y0);h,w=m.shape;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0>=a1 or b0>=b1:return
    q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1];q[k]=a[a0:a1,b0:b1][k]
def spr(im,d,x,y,sc=1.,rot=0.,anchor=None,al=None,shade=True):
    a,m=d['im'],d['m'];h,w=m.shape;ax,ay=anchor if anchor else (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay
    aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0
    if al is not None:mm&=dz(H_,W_)<al
    if shade:s=np.roll(np.roll(mm,7,0),6,1)&~mm&(dz(H_,W_)<.7);im[s]=(im[s]*.5).astype(np.uint8)
    im[mm]=aa[mm];return mm
def ball(r,pal,line):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx(pal),line);return q,(q!=(1,2,3)).any(-1)
BP={k:{r:ball(r,p,l) for r in(2.2,2.8,3.4,4.2,5.4)} for k,p,l in(('gold','7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff',(60,24,4)),('prl','a03a5c d86a86 f29cae ffd0d4 ffeef0 ffffff',(74,12,40)),('tsh','0a4a52 14807e 2cb4a6 7ce4d0 d6fff4 ffffff',(2,28,36)),('milk','8c88a8 bcb8d0 e2deec f6f4fa ffffff ffffff',(40,36,66)))}
def bead(im,x,y,k='gold',r=3.4):q,m=BP[k][r];paste(im,q,m,int(x)-m.shape[1]//2,int(y)-m.shape[0]//2)
def along(P,u):j=cl(u,0,.9999)*(len(P)-1);k=int(j);return P[k]*(1-j+k)+P[min(k+1,len(P)-1)]*(j-k)
# ------------------------------------------------------------------ cloth, a drop
def _cloth():
    a=math.radians(17);u=X*math.cos(a)+Y*math.sin(a);w=-X*math.sin(a)+Y*math.cos(a);n1,n2=noise(H,W,26,3),noise(H,W,60,4)
    over=((u//4)+(w//4))%2;th=np.where(over>0,np.sin((w%4)/4*np.pi),np.sin((u%4)/4*np.pi));fold=.17*np.sin((X*.8+Y*.34+18*n2)/34.)+.05*n1
    v=.33+.20*th+fold+.10*(1-Y/H);im=ramp(np.clip(v,0,.99),hx('081038 0e1c58 163080 2248a8 3a68c8 6490dc 9cbcee d4e4fa'),.55).astype(np.uint8)
    # hem with stitches, then the wooden table
    e=w-262-10*np.sin(u/60);k=np.abs(e+17)<1.3;im[k]=(im[k]*.55).astype(np.uint8);st=(np.abs(e+13)<1.4)&((u%11)<6.5);im[st]=(214,228,250);k=(e>-3)&(e<=1);im[k]=(8,12,40);t_=e>1
    g=.44+.08*np.sin((Y*.9-X*.2+14*n1)/7.)+.05*noise(H,W,(1.),8)-.32*np.exp(-np.clip(e-1,0,99)/14.);tb=ramp(np.clip(g,0,.99),hx('2a1010 4e2018 743420 9a5030 be7444 dc9c64 f2c690'),.8).astype(np.uint8);im[t_]=tb[t_];k=t_&(((Y*.96-X*.28)%74)<1.6);im[k]=(36,14,14)
    q=noise(H,W,9,12)*.10+noise(H,W,3,13)*.05;return im,q,t_
CLO,CNZ,CTB=_cloth();CWET=U8(CLO*np.array([.40,.44,.62])+np.array([2,2,12]))
DPX=(146,214)
def drop_(im,x,y,s=1.,st=0.):
    """falling milk drop"""
    d=np.hypot((X-x)/(1-.18*st),(Y-y)/(1+.35*st)+0);k0=np.zeros((H,W),bool);r=8.5*s;tp=(Y<y)&(np.abs(X-x)<r*np.clip(1-(y-Y)/(r*(2.0+st)),0,1)**.75*.93)
    m=(d<r)|tp;e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=(24,28,70);v=.80-.30*((X-x)+(Y-y))/(2*r);w=ramp(np.clip(v,0,.99),hx('7c86b8 a8b2d8 d2d8f0 eef0fa ffffff ffffff'),.6);im[m]=w[m]
def cloth(t,hits,wetk=1.,form=0.):
    """hits: times the drops land"""
    im=CLO.copy();D=np.hypot(X-DPX[0],(Y-DPX[1])*1.08)
    R=0.;last=None
    for h in hits:
        if t>h:R=max(R,0)+ (42 if h==hits[0] else 22)*ss(t,h,h+.45)+9*cl((t-h)/2.);last=h
    if R>0:
        k=(D*(1+CNZ)<R)&~CTB;im[k]=CWET[k];k=(np.abs(D*(1+CNZ)-R)<1.6)&~CTB;im[k]=(14,20,58);k=(np.abs(D*(1+CNZ)-R*.8)<2)&(TL[:H,:W]<.25)&~CTB;im[k]=(120,150,214)
        q=t-last;r=20*(1-ss(q,.05,.9))
        if r>1.5:k=np.hypot((X-DPX[0]),(Y-DPX[1])*1.25)<r;w=ramp(np.clip(.85-.02*((X-DPX[0])+(Y-DPX[1])),0,.99),hx('a8b2d8 d2d8f0 eef0fa ffffff ffffff'),.6);k2=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[k2]=(60,72,130);im[k]=w[k]
        for i in range(18):          # splash
            a=i*2*np.pi/18+.2;v0=130+52*((i*7)%5);z=q*(230-30*(i%3))-620*q*q
            if z>-4 and q<.5:x,y=DPX[0]+math.cos(a)*v0*q*1.15,DPX[1]+math.sin(a)*v0*q*.75-z;bead(im,x,y,'milk',(2.2,2.8,3.4,4.2)[i%4])
        if q<.22:cv2.ellipse(im,DPX,(int(10+260*q),int(8+205*q)),0,0,360,(226,234,252),2)
    for h in hits:
        if h-.30<t<=h:u=(t-h+.30)/.30;drop_(im,DPX[0],lp(8,DPX[1]-6,u**1.35),1.,1)
    if form>0:drop_(im,DPX[0],lp(20,54,form),.5+.5*form,.2)
    return im
# ------------------------------------------------------------------ the empty cot by moonlight
COT=pk('cot')
def _nur():
    n=noise(H,W,20,5);v=.30+.05*n+.42*np.exp(-(((X-70)/120)**2+((Y-120)/150)**2));im=ramp(np.clip(v,0,.99),hx('0c1230 141e48 203066 304886 4a68a4 7492c2 a8c0de'),.9).astype(np.uint8);k=(((X+(Y//26%2)*13)%26-13)**2+((Y%26)-13)**2<3.4)&(Y<360);im[k]=(120,146,200)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rectangle((14,46,96,182),fill=(10,12,34));d.rectangle((19,51,91,177),fill=(26,40,96))
    r=np.random.default_rng(2)
    for _ in range(26):x,y=r.integers(20,90),r.integers(52,176);d.point((x,y),fill=(220,230,255))
    d.ellipse((44,72,74,102),fill=(250,244,214));d.ellipse((54,68,82,96),fill=(26,40,96));d.rectangle((53,51,57,177),fill=(10,12,34));d.rectangle((19,112,91,116),fill=(10,12,34));d.rectangle((9,180,101,190),fill=(70,92,146),outline=(10,12,34));im=np.array(I)
    k=Y>372;fl=ramp(np.clip(.34+.10*np.sin((X*.2+Y*2.4+8*n)/6)+.18*np.exp(-(((X-120)/90)**2+((Y-430)/60)**2)),0,.99),hx('160e26 2a1a3c 442c56 624474 866496 b090ba'),.9);im[k]=fl[k];k=(Y>366)&(Y<=372);im[k]=(70,92,146);k=(np.abs(((X-(Y-372)*.0)%58)-1)<1)&(Y>372);im[k]=(20,12,34)
    k=((X-152)/128)**2+((Y-446)/40)**2;rg_=k<1;rr=ramp(np.clip(.6+.18*np.sin(np.sqrt(k)*16),0,.99),hx('1c3050 2a4c74 44709a 78a2c2 b4d0e2'),.9);im[rg_]=rr[rg_];im[(k>=1)&(k<1.05)]=(12,16,36);return im
NUR=_nur()
def cot(t):
    im=NUR.copy();d=COT[int(t*7)%8];s=np.zeros((H,W),bool);paste(im,d['im'],d['m'],0,68)
    b=((X-Y*.55-20+4*math.sin(t))%400<46)&(Y>120)&(Y<470)&(TL[:H,:W]<.20);im[b]=U8(im[b]*.7+np.array([170,190,230])*.3);return im
# ------------------------------------------------------------------ the test on the table
TST=pk('test');TST['im']=TST['im'].copy()
def table(t,k):
    im=np.roll(CLO[:, ::-1],0,0)*0+TBL;return im
def _tbl():
    n1,n2=noise(H,W,(22),41),noise(H,W,50,42);g=.50+.10*np.sin((X*.12+Y*1.0+22*n2)/6.5)+.05*n1+.10*(1-(X+Y)/(H+W))-.1*(((Y+6*n2)%104)<3);im=ramp(np.clip(g,0,.99),hx('30201c 50362c 765442 9c765a c09a78 dcbe9a f2dfc0'),.85).astype(np.uint8);k=((Y)%104<1.6);im[k]=(44,26,24);return im
TBL=_tbl()
def test(t,q):
    im=TBL.copy();a=TST['im'].copy();x,y=[int(v) for v in TST['line']];k=ss(q,.18,.42)
    if k>0:a[y-7:y+8,x-1:x+3]=U8(np.array([250,249,244])*(1-k)+np.array([206,34,92])*k)
    d=dict(im=a,m=TST['m']);dy=lp(-150,0,ss(q,-.14,.10));spr(im,d,150,232+dy,1.12,-14+4*math.exp(-9*max(0,q-.1))*math.sin(40*max(0,q-.1)));return im
def rotp(x,y,cx,cy,sc,rot,w,h):a=math.radians(rot);dx,dy=(x-w/2)*sc,(y-h/2)*sc;return cx+dx*math.cos(a)+dy*math.sin(a),cy-dx*math.sin(a)+dy*math.cos(a)
# ------------------------------------------------------------------ her, the clinic, the mirror
BU=pk('bust');OWN=pk('own');PNT=pk('point');PNT['m'][:62,165:200]=False
def _clin():
    n=noise(H,W,24,61);v=.52+.05*n-.16*Y/H+.18*np.exp(-(((X-60)/120)**2+((Y-120)/170)**2));im=ramp(np.clip(v,0,.99),hx('4a1c1c 7a3428 a8543a cc7a52 e6a274 f6c8a0 fde6cc'),.9).astype(np.uint8);I=Image.fromarray(im);d=ImageDraw.Draw(I)
    d.rectangle((196,20,300,214),fill=(40,22,34));d.rectangle((201,25,300,209),fill=(150,206,220))
    for y in range(27,209,9):d.rectangle((201,y,300,y+5),fill=(236,244,240));d.line((201,y+6,300,y+6),fill=(84,120,140))
    d.line((222,25,222,209),fill=(120,150,164));d.rectangle((190,208,300,220),fill=(226,214,196),outline=(40,22,34))
    d.rectangle((0,30,34,150),fill=(248,244,232),outline=(40,22,34));
    for i in range(6):d.line((4,44+i*16,28,44+i*16),fill=(150,160,176),width=2)
    return np.array(I)
CLN=_clin();FC={}
def face(d,key,o,gaze,worry,smile=0.,pale=.10):
    k=(key,o>.5,round(gaze[0]*6),round(gaze[1]*6),round(worry*3),round(smile*4))
    if k not in FC:
        if len(FC)>50:FC.clear()
        FC[k]=paint(d['im'],d['P'],d['face'],o=o,worry=worry,gaze=gaze,smile=smile,pale=pale)
    return FC[k]
NK=BU['neck']
def clinic(t,q):
    """q: seconds since the question"""
    im=CLN.copy();gz=(-.02,-.05) if q<.25 else (.12,-.24);bl=q>1.0 and q<1.12;a=face(BU,'b',.10 if bl else 1.08,gz,.75);m=BU['m'];y=int(round(1.1*math.sin(t*2.2)));m=np.roll(m,y,0);a=np.roll(a,y,0);s=np.roll(np.roll(m,8,0),12,1)&~m;im[s]=(im[s]*.55).astype(np.uint8);im[m]=a[m]
    if y>0:im[-y:]=im[-y-1]
    tx,ty=NK[0]+16,NK[1]-24
    if q>.3:
        for i in range(2):
            u=((q-.3)*1.3+i*.5)%1;cv2.ellipse(im,(int(tx-10),int(ty)),(int(8+30*u),int(6+22*u)),0,0,360,(230,70,50) if u<.6 else (240,170,120),2)
    x=lp(330,tx+3*math.sin(q*9)*(q>.4),ss(q,.0,.30));spr(im,PNT,x,ty+lp(40,0,ss(q,0,.3)),.82,-3+2*math.sin(q*6),PNT['tip']);return im,(tx-10,ty)
def _mir():
    n=noise(H,W,20,71);v=.44+.05*n+.14*np.sin(X/300*np.pi)-.14*Y/H;im=ramp(np.clip(v,0,.99),hx('0a2420 123c34 1e5a4c 327c68 549c84 86bea4 c0decc'),.9).astype(np.uint8)
    q=((X+(Y//44%2)*22)%44-22);p=(Y%44)-22;k=(np.abs(q)/9+np.abs(p)/14<1)&(np.abs(q)/9+np.abs(p)/14>.72);im[k]=(130,190,160)
    e=np.hypot((X-150)/122.,(Y-246)/186.);d=np.hypot((X-150)/109.,(Y-246)/173.);fr=(e<1)&(d>=1);f=(1-e)/(1-.0)*8;w=ramp(np.clip(.62-.0022*((X-150)+(Y-246))+.22*np.sin((e-.9)/.1*np.pi),0,.99),hx('2a1206 54280e 86481a b46e2c d89a4c f2c880 fff0c8'),.8);im[fr]=w[fr];im[(np.abs(e-1)<.012)|(np.abs(d-1)<.011)]=(24,10,8);return im,d<1
MIR,MIN_=_mir();SHD=np.roll(np.roll(MIN_,0,0),0,1)
RMB=ramp(np.clip(.58+.05*noise(H,W,30,81)-.2*Y/H+.2*np.exp(-(((X-230)/80)**2+((Y-120)/120)**2)),0,.99),hx('3a2c5c 58467e 7c68a0 a490c0 ccbcdc ecE4f2'.lower()),.9).astype(np.uint8)
def mirror(t,k,q,smile=0.):
    im=MIR.copy();r=RMB.copy();sc=.80;d=OWN[int(round(cl(k)*7))];bl=1.55<q%2.3<1.66;a=face(d,('o',int(round(cl(k)*7))),.10 if bl else 1.08,(0,-.04 if k<.5 else -.02),.45*(1-smile)+.05,smile,.0);A=np.float32([[sc,0,150-150*sc],[0,sc,70+1.1*math.sin(t*2.)]]);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;a=cv2.warpAffine(a,A,(W,H),flags=0);s=np.roll(np.roll(m,8,0),12,1)&~m;r[s]=(r[s]*.6).astype(np.uint8);r[m]=a[m]
    g=(np.abs((X+Y*.7+ -90-60*math.sin(t*.5))%330-20)<16)|(np.abs((X+Y*.7-90-60*math.sin(t*.5))%330-52)<5);g&=(TL[:H,:W]<.16);r[g]=U8(r[g]*.5+128);im[MIN_]=r[MIN_];return im
# ------------------------------------------------------------------ calendar
def _page(marks):
    h,w=250,216;a=np.zeros((h,w,3),np.uint8);a[:]=ramp(np.full((h,w),.6)+.05*noise(h,w,14,3+marks),hx('d8d0bc eae4d2 f8f4e8'),.8);I=Image.fromarray(a);d=ImageDraw.Draw(I);d.rectangle((0,0,w,46),fill=(120,56,150));d.rectangle((0,42,w,46),fill=(78,30,104))
    for i in range(7):
        for j in range(6):
            x,y=6+i*29,54+j*32;d.rectangle((x,y,x+26,y+28),outline=(170,160,150))
            if marks and j==1 and 1<=i<=5:d.ellipse((x+4,y+5,x+22,y+23),fill=(210,38,62),outline=(100,8,26))
    d.rectangle((0,0,w-1,h-1),outline=(24,14,30),width=2);return np.array(I)
PG=[_page(1),_page(0)]
def calendar(q):
    """marks on the first page; then pages with none"""
    im=np.zeros((H,W,3),np.uint8);im[:]=MIR[(Y_.astype(int)*1)%44+0,(X_.astype(int)%44)] if 0 else CWALL;n=0;T_=(.42,.72,1.0);x0,y0=42,120;im[y0+8:y0+258,x0+8:x0+224]=(im[y0+8:y0+258,x0+8:x0+224]*.45).astype(np.uint8);im[y0:y0+250,x0:x0+216]=PG[0 if q<T_[0] else 1]
    for i,tt in enumerate(T_):
        u=(q-tt)/.22
        if 0<=u<1:
            pg=PG[0 if i==0 else 1];hh=max(4,int(250*abs(math.cos(u*math.pi*.72))));b=cv2.resize(pg,(216,hh),interpolation=0);up=u*.72>.5
            if up:b=(b[::-1]*0+np.array([226,218,200])).astype(np.uint8)
            y=y0-(hh if up else 0);y=max(0,y);hh=min(hh,H-y);im[y:y+hh,x0:x0+216]=b[:hh];im[y+hh-3 if not up else y:(y+hh if not up else y+3),x0:x0+216]=(24,14,30)
    for i in range(9):x=x0+14+i*23;cv2.ellipse(im,(x,y0),(4,9),0,0,360,(24,14,30),4);cv2.ellipse(im,(x,y0),(4,9),0,0,360,(206,212,226),2)
    return im
CWALL=CLN[::-1].copy();CWALL[:]=ramp(np.clip(.50+.05*noise(H,W,24,62)+.2*np.exp(-(((X-90)/130)**2+((Y-140)/170)**2))-.12*Y/H,0,.99),hx('4a1c1c 7a3428 a8543a cc7a52 e6a274 f6c8a0 fde6cc'),.9)
# ------------------------------------------------------------------ inside a vessel
def _ves(h,w,y0,y1,seed=3):
    y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,18,seed);im=ramp(np.clip(.36+.06*n+.30*np.cos((y-(y0+y1)/2)/(y1-y0)*np.pi)*.9,0,.99),hx('200410 3c0818 5e0f24 841a30 a82c3c c64a50'),.9).astype(np.uint8)
    w_,_,g=cells(h,w,26,11,hx('4a1024 7a2034 a83a48 cc5e60 e88e80 fab8a0'),(46,6,20),seed,warp=5*np.sin(x/40.),nuc=(5,2.4,hx('3a0e40 5e2464 9a5a9c'),.9));e0=y0+3*np.sin(x/33.);e1=y1+3*np.sin(x/29.+1);k=(y<e0)|(y>e1);im[k]=w_[k];k=(np.abs(y-e0)<1.6)|(np.abs(y-e1)<1.6);im[k]=(255,196,170);k=(np.abs(y-e0-2.5)<1)|(np.abs(y-e1+2.5)<1);im[k]=(40,4,18);return im
VES=_ves(H,W,96,424);_r=np.random.default_rng(8);VR=_r.random((60,5))
def vessel(t,q,n):
    im=VES.copy()
    for i in range(34):
        x=(VR[i,0]*360+t*(70+50*VR[i,1]))%360-30;y=112+VR[i,2]*296;M.spr(im,RB[0][int(t*3*(.5+VR[i,3])+i)%8],x,y+3*math.sin(t*2+i))
    for i in range(int(n)):
        j=i%60;x=(VR[j,3]*360+t*(120+60*VR[j,4]))%360-30;y=110+((VR[j,1]*300+i*37)%300);bead(im,x,y+4*math.sin(t*3+i),'prl',(3.4,4.2,5.4)[i%3])
    return im
# ------------------------------------------------------------------ her head as glass
HD=pk('head');GHP=hx('08142c 0e2648 184070 2a629c 4a8cc4 7cb8e0 bce2f6 f4fcff')
def glass(d,g=.62):
    a=d['im'];h,w=d['m'].shape;l=(a.astype(float)@np.array([.3,.59,.11]))/255.;z=GHP[np.clip(np.floor(np.clip(l*g,0,.99)*8+(dz(h,w)-.5)*.8),0,7).astype(int)].astype(np.uint8);m=d['m'];z[m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0)]=(176,240,255);return z
_A=np.float32([[.82,0,34],[0,.82,46]])
for _q in('g','b'):HD[_q]['im']=cv2.warpAffine(HD[_q]['im'],_A,(W,H),flags=0);HD[_q]['m']=cv2.warpAffine(HD[_q]['m'].astype(np.uint8),_A,(W,H),flags=0)>0
HD['pt']=(HD['pt'][0]*.82+34,HD['pt'][1]*.82+46)
HGL=glass(HD['g']);HBG=ramp(np.clip(.26+.08*noise(H,W,24,91)+.35*np.exp(-(((X-150)/110)**2+((Y-210)/150)**2)),0,.99),hx('120a24 20123a 341e56 503278 7450a0'),.9).astype(np.uint8);HP_=HD['pt']
def head(t,glow):
    im=HBG.copy();m=HD['g']['m'];im[m]=HGL[m];b=HD['b'];im[b['m']]=b['im'][b['m']];x,y=HP_;p=.5+.5*math.sin(t*8);dd=np.hypot(X-x,Y-y);k=(dd<34)&(TL[:H,:W]<glow*.85*(1-dd/34)*(.6+.4*p));im[k]=U8(im[k]*.35+np.array([255,196,90])*.65)
    cv2.line(im,(int(x)-1,int(y)-10),(int(x),int(y)-4),(226,170,120),3);M.blob(im,x,y,6.5,5.2,hx('8a2a3a b4464a d0685e f2ae94 ffe6d6'),(46,8,20));return im
# ------------------------------------------------------------------ the world: brain, stalk, office, bloodstream
WW,WH,OY=460,900,215;YW,XW=np.mgrid[0:WH,0:WW].astype(float);TW_=TL[:WH,:WW]
RM=pk('room');CE=pk('cells');BS=pk('base');MG=pk('mega');PT={k:(v[0],v[1]+OY) for k,v in RM['pt'].items()};CHP=[p+np.array([0,OY]) for p in RM['chP']]
def _wld():
    v=.22+.07*noise(WH,WW,26,31)+.30*np.exp(-(((XW-230)/170)**2+((YW-540)/190)**2));im=ramp(np.clip(v,0,.99),hx('061420 0a2230 123848 1e5464 34788a 5a9cac'),.9).astype(np.uint8)
    a,m=BS['b']['im'],BS['b']['m'];f=np.clip((300-YW[:420])/110+.10,0,1);sh=(.40+.62*np.exp(-(((XW[:420]-285)/130)**2+((YW[:420]-205)/110)**2)))[...,None];k=m&(TW_[:420]<np.clip(f+.0,0,1));q=im[:420];q[k]=U8(a*sh+np.array([10,16,40])*(1-sh))[k]
    nm=np.array(BS['b']['names']+[''])[BS['b']['pid']];h=np.isin(nm,[n for n in BS['b']['names'] if 'HTH' in n])
    vs=_ves(140,WW,34,112,5);s=np.clip((np.arange(140)-0)/12.,0,1)[:,None];y0=WH-140;k=TW_[y0:]<s;im[y0:][k]=vs[k]
    r=im[OY:OY+600];k=RM['m']&(np.arange(600)[:,None]<592);sd=np.roll(np.roll(k,10,0),9,1)&~k&(dz(600,WW)<.7);r[sd]=(r[sd]*.5).astype(np.uint8);r[k]=RM['im'][k];return im,h
WLD,HTH=_wld();INS=np.zeros((WH,WW),bool);INS[OY:OY+600]=RM['m']&~RM['ed']&(((np.mgrid[0:600,0:WW][1]-230)/188.)**2+((np.mgrid[0:600,0:WW][0]-330)/140.)**2<1)
WALL=INS.copy();WALL[OY:OY+600]&=~(np.isin(np.array(RM['names']+[''])[RM['pid']],[n for n in RM['names'] if n not in('gl','sh','gt','gm')]))
def nmk(n):z=np.zeros((WH,WW),bool);z[OY:OY+600]=RM['nmk'][n];return z
LMP={k:nmk('lamp'+k) for k in'TM'};DLT=np.exp(-(((XW-PT['T'][0]-8)/62)**2+((YW-PT['T'][1]-26)/72)**2));DLM=np.exp(-(((XW-PT['M'][0]+8)/62)**2+((YW-PT['M'][1]-26)/72)**2))
_e=lambda a:np.clip(a,0,1)
SPL=np.array(bez([(285,254),(281,300),(268,370),(256,440)],40),float)      # course of the shout
def office(t,T='idle',Mm='sleep',lT=1.,lM=0.,amb=.30,shout=0.,prl=0.,tsh=0.,mega=1.,raise_=1.,front=0.,trace=0.):
    """one frame of the whole world. shout 0..1 rings; prl/tsh bead flow; raise_ megaphone up"""
    im=WLD.copy()
    occ=WALL.copy()
    # workers, depth tested against the furniture
    for L,st in(('T',T),('M',Mm)):
        if st=='work':n=('w1','w3','w2','w3')[int(t*9+(L=='M')*1.5)%4]
        else:n=st
        c=CE[L+n];x,y=c['o'];dy=int(round(1.2*math.sin(t*2.4+(L=='M')))) if st in('idle','sleep') else (int(round(-1.5*abs(math.sin(t*14)))) if st=='work' else -1);y+=dy;h,w=c['m'].shape;q=np.s_[OY+y:OY+y+h,x:x+w];rz=RM['z'][y:y+h,x:x+w];rm=RM['m'][y:y+h,x:x+w];a=c['m']&((c['z']>rz)|~rm);im[q][a]=c['im'][a];occ[q][a]=False
    # light
    fl=lambda s:1. if s>=1 else s
    S_=np.s_[OY+175:OY+445];L=amb+.95*lT*DLT[S_]+.95*lM*DLM[S_];k=INS[S_]&(TW_[S_]>L);v=im[S_];v[k]=U8(v[k]*np.array([.30,.32,.52])+np.array([4,6,20]));
    for l,d,K in((lT,DLT,'T'),(lM,DLM,'M')):
        if l>.3:
            k=INS[S_]&(TW_[S_]<.34*l*d[S_]);v[k]=U8(v[k]*.72+np.array([255,206,120])*.30);k=LMP[K][S_];v[k]=U8(v[k].astype(int)+int(46*l))
    # megaphone at the lower brain
    if mega>0:
        sh=shout*(.5+.5*math.sin(t*44));x,y=286+2*shout*math.sin(t*51),lp(206,196,raise_)+2*shout*math.cos(t*43);spr_c(im,MG,x+lp(34,0,raise_),y+lp(-26,0,raise_),.58+.05*sh,lp(38,-84,raise_),MG['back'],dim=1 if raise_>.5 else .72)
    if shout>0:
        for i in range(5):                   # down the stalk
            u=(t*1.5+i/5)%1;p=along(SPL,u);g=along(SPL,min(1,u+.03))-p;an=math.degrees(math.atan2(g[1],g[0])) if u<.97 else 100;r=int(lp(15,20,u))
            for wd,cc in((5,(50,6,20)),(3,(255,84,84) if i%2 else (255,226,170))):cv2.ellipse(im,(int(p[0]-g[0]*2),int(p[1]-g[1]*2-8)),(r,max(4,r*2//3)),0,an-52,an+52,cc,wd)
        mx,my=PT['mouth'][0],PT['mouth'][1]+2;D=np.hypot(XW[S_]-mx,(YW[S_]-my))
        for i in range(4):
            r=((t*1.15+i/4)%1)*235+8;w=3.2*(1-r/300);k=occ[S_]&(np.abs(D-r)<w+1.6)&(TW_[S_]<shout*1.3*(1-r/330));v[k]=(56,8,24);k=occ[S_]&(np.abs(D-r)<w)&(TW_[S_]<shout*1.3*(1-r/330));v[k]=(255,96,92) if i%2 else (255,228,176)
    if trace>0:
        P=bez([PT['mouth'],(230,OY+262),(180,OY+262),(PT['M'][0]+10,PT['M'][1]-34)],40);n=int(40*trace)
        for j in range(0,n,2):x,y=[int(a) for a in P[j]];im[y-2:y+3,x-2:x+3]=(40,6,20);im[y-1:y+2,x-1:x+2]=(255,226,90)
        if trace>=1:
            x,y=[int(a) for a in P[-1]];p=np.array([(x-7,y-6),(x+7,y-7),(x-1,y+6)],np.int32);cv2.fillPoly(im,[p],(255,226,90));cv2.polylines(im,[p],True,(40,6,20),1)
    # blood below, then beads out of the chutes
    for i in range(26):
        x=(VR[i,0]*520+t*(50+40*VR[i,1]))%520-30;y=WH-100+VR[i,2]*62;spr_rb(im,int(t*3*(.5+VR[i,3])+i)%8,x,y)
    for kind,a,P,tr_,s in(('tsh',tsh,CHP[0],PT['trT'],1),('prl',prl,CHP[1],PT['trM'],-1)):
        if a<=0:continue
        n=int(34*a)
        for i in range(n):
            u=(VR[i%60,0]+i*.173+t*.62)%1.;f0=PT['T' if s>0 else 'M']
            if u<.22:q=u/.22;p0=np.array([f0[0]+s*8,f0[1]+26]);p=p0*(1-q)+P[0]*q+np.array([0,-46*q*(1-q)*2]);x,y=p
            elif u<.55:x,y=along(P,(u-.22)/.33);x+=(VR[i%60,1]-.5)*8
            else:q=(u-.55)/.45;x=P[-1][0]+q*300*(1 if s<0 else .6)+(VR[i%60,2]-.5)*20;y=P[-1][1]+4+min(1,q*5)*(6+44*VR[i%60,3])
            bead(im,x,y+1.5*math.sin(t*6+i),kind,(2.8,3.4,4.2)[i%3])
    if False:pass
    # chutes stay in front inside the walls
    return im
def spr_c(im,d,x,y,sc,rot,anchor,dim=1):
    r=150;x0,y0=int(max(0,x-r)),int(max(0,y-r));q=im[y0:y0+2*r,x0:x0+2*r].copy();dd=d if dim==1 else dict(im=(d['im']*dim).astype(np.uint8),m=d['m']);spr(q,dd,x-x0,y-y0,sc,rot,anchor);im[y0:y0+2*r,x0:x0+2*r]=q
def spr_rb(im,f,x,y):M.spr(im,RB[0][f],x,y)
def sign(v,p,L,s,col,on=1.):
    x,y=p(PT['desk'+L][0],PT['desk'+L][1]+14);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;x0=int(x-w//2);y0=int(y-13)
    if x0<-w or x0>VW or y0<4 or y0>VH-40:return
    x0=int(cl(x0,3,VW-w-3));v[y0+3:y0+31,x0+3:x0+w+3]=(8,8,14);v[y0-1:y0+29,x0-1:x0+w+1]=(18,12,24);v[y0:y0+28,x0:x0+w]=col if on>.5 else tuple(int(c*.45) for c in col);txt(v,(x0+w//2+1,y0+14),s,VT(32),(255,255,250) if on>.5 else (170,170,180),'mm')
# ------------------------------------------------------------------ the neck
NE=pk('neck');NNM=np.array(NE['names']+[''])[NE['pid']];THM=np.isin(NNM,['thy']);THA=np.isin(NNM,['thy','tve','tar'])
NBG=ramp(np.clip(.24+.08*noise(H,W,26,33)+.36*np.exp(-(((X-150)/110)**2+((Y-270)/150)**2)),0,.99),hx('061a1c 0a2c2e 124446 206466 3c8a88'),.9).astype(np.uint8)
_g=(NE['im'].astype(float)@np.array([.3,.59,.11]))[...,None];NSL=U8(_g*np.array([.62,.60,.80])*.86+np.array([10,8,26]))
NL=[np.array(bez(p,60),float) for p in([(182,256),(212,250),(224,190),(224,90),(222,-14)],[(196,300),(224,290),(228,200),(226,80),(222,-14)],[(96,270),(56,258),(30,200),(24,90),(22,-14)],[(110,310),(60,310),(30,230),(24,90),(22,-14)])]
_dt=cv2.distanceTransform((~THA).astype(np.uint8),cv2.DIST_L2,5);THC=tuple(np.array(np.nonzero(THM))[::-1].mean(1))
def neck(t,slow,n,ph,glow=0.,extra=None):
    """slow 0..1 colour drains; n beads; ph work-pulse phase"""
    im=NBG.copy();z=1+.022*(1-slow*.75)*max(0,math.sin(ph))**2
    r=np.random.default_rng(4)
    for i in range(24):x,y=int((r.uniform(0,W)+5*math.sin(t*.8+i))%W),int((r.uniform(0,H)-t*9*r.uniform(.4,1.3))%H);im[y:y+2,x:x+1+i%2]=(70,130,130)
    a=NE['im'];m=NE['m'];s=np.roll(np.roll(m,9,0),8,1)&~m&(TL[:H,:W]<.7);im[s]=(im[s]*.5).astype(np.uint8);im[m]=a[m];k=THA&(TL[:H,:W]<slow);im[k]=NSL[k]
    if z>1.002:
        A=cv2.getRotationMatrix2D(THC,0,z);b=cv2.warpAffine(im,A,(W,H),flags=0);mm=cv2.warpAffine(THA.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=b[mm]
    g=max(glow,.6*(1-slow)*max(0,math.sin(ph))**2);k=(_dt>0)&(_dt<15)&(TL[:H,:W]<g*(1-_dt/16));im[k]=U8(im[k]*.4+np.array([255,200,90])*.6)
    for i in range(int(math.ceil(n))):
        j=i%60;L=NL[i%4];u=(VR[j,0]+i*.21+t*(.34+.12*VR[j,1]))%1;x,y=along(L,u);bead(im,x+(VR[j,2]-.5)*13,y+(VR[j,3]-.5)*8,'gold',(2.8,3.4,3.4,4.2)[i%4])
    return im
# ------------------------------------------------------------------ milk gland tree and ovaries
LB_=pk('lob');LBG=ramp(np.clip(.26+.08*noise(H,W,26,43)+.40*np.exp(-(((X-150)/110)**2+((Y-200)/130)**2)),0,.99),hx('1c1038 2c1a54 442c78 6448a0 8c70c4'),.9).astype(np.uint8);LP=[np.array(p,float) for p in LB_['pa']];LMN=np.array(LB_['main'],float);LAL=np.array(LB_['names']+[''])[LB_['pid']]=='al'
def lobule(t,q):
    im=LBG.copy();m=LB_['m'];s=np.roll(np.roll(m,9,0),8,1)&~m&(TL[:H,:W]<.7);im[s]=(im[s]*.5).astype(np.uint8);im[m]=LB_['im'][m];k=LAL&(TL[:H,:W]<.55*ss(q,.05,.4)*(.7+.3*math.sin(t*9)));im[k]=U8(im[k]*.55+np.array([255,250,250])*.45)
    for i in range(26):
        P=LP[i%7];e=P[-1];a=VR[i,0]*6.28;u=(q*1.5+VR[i,1])%1;d=lp(120,20,u);
        if u<.95:bead(im,e[0]+math.cos(a)*d,e[1]+math.sin(a)*d,'prl',(2.8,3.4)[i%2])
    for i in range(46):
        P=LP[i%7];u=(q*1.7+VR[i,2])*1.;u=u%1 if q>.12 else -1
        if u<0:continue
        if u<.4:x,y=along(P[::-1],u/.4)
        else:x,y=along(LMN,(u-.4)/.6)
        bead(im,x+(VR[i,3]-.5)*5,y,'milk',(2.8,3.4,4.2)[i%3] if u>.4 else 2.8)
    return im
PV=pk('pelv');PNM=np.array(PV['names']+[''])[PV['pid']];OVM=np.isin(PNM,['ovL','ovR']);PBG=ramp(np.clip(.26+.08*noise(H,W,26,53)+.34*np.exp(-(((X-150)/130)**2+((Y-240)/130)**2)),0,.99),hx('0a0e2c 121a46 1e2c68 304690 4c68b6'),.9).astype(np.uint8);_dv=cv2.distanceTransform((~OVM).astype(np.uint8),cv2.DIST_L2,5)
def ovaries(t,q):
    im=PBG.copy();b=PV['b'];k=b['m']&(TL[:H,:W]<.5);im[k]=U8(b['im'][k]*.45+np.array([10,16,50]));m=PV['m'];s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=PV['im'][m];d=ss(q,.30,.95);w=(1-d)*(.7+.3*math.sin(t*10));k=(_dv<18)&~OVM&(TL[:H,:W]<w*(1-_dv/19));im[k]=U8(im[k]*.35+np.array([255,206,110])*.65);k=OVM&(TL[:H,:W]<d);g=(im@np.array([.3,.59,.11]))[...,None];im[k]=U8(g*np.array([.36,.42,.66])+np.array([6,8,30]))[k];return im
TAB=pk('tab')
# ------------------------------------------------------------------ blood tube
TB=pk('tube')
def tube_(v,x,y,f,sc=1.,rot=0.,t=0.):
    a=TB['im'].copy();m=TB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];pid=TB['pid'];top=float(TB['top'][1])+26;bot=float(TB['bot'][1]);cap=m&(yy<88);g=(a@np.array([.3,.59,.11]))/255.;a[cap]=ramp(np.clip(g*.95,0,.99),hx('2a1804 5c380a 966414 cc9426 f0c048 fce08c fff6d0'),.7)[cap]
    lv=lp(bot,top,f)+2.5*np.sin(xx/9.+t*7);gl=m&(yy>=88);k=gl&(yy>lv);a[k]=ramp(np.clip(1.0-1.05*np.abs((xx-w/2+7)/38.)**1.6*.75-.12,0,.99),hx('2a0208 54060e 82101a b01e26 d2403c ee7c68 ffc4b0'),.7)[k];a[k&(yy<lv+3)]=(255,140,120);z=k&(xx>w*.27)&(xx<w*.32);a[z]=(255,214,204)
    z=gl&(yy>h*.46)&(yy<h*.72)&(xx>12)&(xx<w-13);a[z]=ramp(np.clip(.95-.9*np.abs((xx-w*.42)/w)**1.2,0,.99),hx('8c8478 b8b0a0 dcd4c0 f2ecd8 fffaf0'),.5)[z];I=Image.fromarray(a);d=ImageDraw.Draw(I);d.fontmode='1';fo=VT(48);d.text((w//2-d.textlength('TSH',font=fo)//2+1,int(h*.50)),'TSH',font=fo,fill=(22,18,30));d.line((w*.22,h*.655,w*.78,h*.655),fill=(20,150,138),width=3);return spr(v,dict(im=np.array(I),m=m),x,y,sc,rot)
RACK=ramp(np.clip(.28+.08*noise(H,W,26,63)+.40*np.exp(-(((X-110)/110)**2+((Y-200)/170)**2)),0,.99),hx('0a2430 123c4a 1e5a6a 347e8e 5aa4b0 92ccd0'),.9).astype(np.uint8)
