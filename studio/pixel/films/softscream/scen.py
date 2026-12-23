"""the places: bay, heart, body, tunnel, bowel, wall section, scan"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/softscream']
from kit import *
import hsec as HS
import bake_tun as BT_
from facepe import paint,LP
from scipy.ndimage import gaussian_filter as _g
A_='/home/claude/px/vid/softscream/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
RT_=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
RIM=RT_(H,W);RED_=(255,74,88)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ---------------------------------------------------------------- an irregular pulse (atrial fibrillation: no regular gap, no P wave)
_r=np.random.default_rng(11);_gaps=[.46,.71,.39,.83,.52,.44,.77,.36,.62,.90,.41,.55];BT=[0.]
while BT[-1]<70:BT.append(BT[-1]+_gaps[len(BT)%12]*_r.uniform(.92,1.08))
BT=np.array(BT)
def since(t):i=max(0,int(np.searchsorted(BT,t,'right'))-1);return t-BT[i]
def af(T):
    q=T-BT;q=q[np.abs(q)<.5];G=lambda c,w,a:float((a*np.exp(-((q-c)**2)/(2*w*w))).sum());return G(.0,.011,1.)+G(-.022,.010,-.14)+G(.028,.012,-.26)+G(.20,.040,.20)+.05*math.sin(T*41)+.035*math.sin(T*57+2*math.sin(T*3))
def afline(v,t,x0,y0,x1,y1,amp,col=(70,240,170),span=2.6):
    w=x1-x0;p=np.array([(x0+i,int(np.clip((y0+y1)/2+amp*.28-amp*af(t-(w-i)/w*span),y0,y1))) for i in range(w)],np.int32);cv2.polylines(v,[p],False,tuple(int(c*.4) for c in col),3);cv2.polylines(v,[p],False,col,1);v[p[-1][1]-1:p[-1][1]+2,x1-2:x1+1]=(255,255,240)
def ecgbox(v,t,x,y,w=150,h=50,name='PULSE',col=(70,240,170)):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(6,18,22);v[y:y+h:9,x:x+w]=(10,38,42);v[y:y+h,x:x+w:9]=(10,38,42);txt(v,(x+5,y+3),name,SK,(150,200,200));afline(v,t,x+3,y+9,x+w-4,y+h-3,h*.60,col)
# ---------------------------------------------------------------- the emergency bay
MID,DOC,REL=pk('mid'),pk('doc'),pk('relax')
def flatv(o,red=0.):return np.clip(o['f'].astype(np.int16)+(o['s']*.62).astype(np.int16)+(o['r']*red).astype(np.int16),0,255).astype(np.uint8)
_fl={}
def fv(o,red=0.):
    k=(id(o),round(red*6))
    if k not in _fl:_fl[k]=flatv(o,k[1]/6)
    return _fl[k].copy()
def monitor(im,o,t):
    """live tracing on the wall screen"""
    s=np.zeros((60,96,3),np.uint8);s[:]=(6,16,24);s[::10]=(10,34,40);s[:,::12]=(10,34,40);afline(s,t,2,6,94,40,26);p=np.array([(4+i,52-int(4*abs(math.sin((t*1.1+i*.05))))) for i in range(88)],np.int32);cv2.polylines(s,[p],False,(90,190,255),1);q=o['lcd'].astype(np.float32);A=cv2.getPerspectiveTransform(np.array([(0,0),(96,0),(96,60),(0,60)],np.float32),q);a=cv2.warpPerspective(s,A,(W,H),flags=0);im[o['mlcd']]=a[o['mlcd']]
def bay(o,t,red=0.):im=fv(o,red);monitor(im,o,t);return im
def screamlines(v,x,y,t,n=9,col=(255,236,200)):
    q=(t*2.3)%1
    for i in range(n):
        a=-2.5+i*2.2/(n-1)+.05*math.sin(t*20+i);r0=26+34*q+(i%2)*7;r1=r0+20*(1-q)+8;c=col if i%2 else (255,120,110)
        for th,cc in((6,(30,8,20)),(3,c)):cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),cc,th)
# ---------------------------------------------------------------- the score
def bars(v,t,pain,belly,y=24,t0=-9,clock=None):
    """two rows: how much it hurts / how much the hand can feel"""
    x,w,h=12,246,52;y=int(lp(-64,y,ss(t,t0,t0+.16)))
    if y<1:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(236,220,190) if pain<.95 or int(t*8)%2 else (255,90,90);v[y:y+h,x:x+w]=(16,12,28);j=int(round(1.4*math.sin(t*53)*(pain>.9)))
    for i,(n,q,cs) in enumerate((('PAIN',pain,((196,40,60),(255,84,80),(255,170,140))),('BELLY',belly,((150,90,20),(246,180,60),(255,232,150))))):
        yy=y+3+i*24;txt(v,(x+7,yy-4),n,VT(32),(255,226,214) if i==0 else (255,232,190));xx=x+76+(j if i==0 else 0);m=12
        for k in range(m):
            on=q*m>k+.4;a=xx+k*(13.6);a=int(a);v[yy+2:yy+18,a:a+11]=cs[1] if on else (44,38,62)
            if on:v[yy+2:yy+5,a:a+11]=cs[2];v[yy+15:yy+18,a:a+11]=cs[0]
def clock(v,t,hrs,x=216,y=112,r=25,al=1.):
    if al<=0:return
    r=max(3,int(r*al))
    for rr,c in((r+3,(10,8,18)),(r+1,(236,220,190)),(r-2,(250,246,234))):cv2.circle(v,(x,y),rr,c,-1)
    a1=2*math.pi*hrs/12
    if hrs>.02:
        P=[(x,y)]+[(int(x+(r-4)*math.sin(a)),int(y-(r-4)*math.cos(a))) for a in np.linspace(0,a1,24)];cv2.fillPoly(v,[np.array(P,np.int32)],(246,170,60) if hrs<5.9 else (232,60,72))
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+(r-5)*math.sin(a)),int(y-(r-5)*math.cos(a))),(int(x+(r-3)*math.sin(a)),int(y-(r-3)*math.cos(a))),(40,30,50),1)
    cv2.line(v,(x,y),(int(x+r*.52*math.sin(a1)),int(y-r*.52*math.cos(a1))),(24,18,36),3);m=2*math.pi*((hrs*1.)%1);cv2.line(v,(x,y),(int(x+r*.75*math.sin(m)),int(y-r*.75*math.cos(m))),(24,18,36),1);cv2.circle(v,(x,y),2,(24,18,36),-1)
# ---------------------------------------------------------------- her face
FACE=pk('face')
def _fbg():
    c=MID[2];im=cv2.resize(flatv(c)[60:220,120:212],(W,H),interpolation=0);im=cv2.GaussianBlur(im,(0,0),9).astype(float)/255;v=im.mean(-1);return ramp(np.clip(.10+v*.95+.05*noise(H,W,20,4),0,.99),hx('0e0c22 1c1838 2c2652 3e366c 544a88 7066a6'),.9).astype(np.uint8)
FBG=_fbg()
def face(t,o=0.,eye=1.,worry=1.,gaze=(0,0),pale=.45,dy=0,bg=None):
    i=int(round(cl(o)*5));d=FACE[i];P=d['P'];im=(FBG if bg is None else bg).copy();a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,0.,0.,0.,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    # sixty-odd years: lines on the forehead, round the mouth and at the corners of the eyes, grey brows
    def ln(k,f=.70):a[k&sk]=(a[k&sk]*f).astype(np.uint8)
    for j,yy in enumerate((.7955,.8035,.8110)):ln((np.abs(y-yy-.0016*np.cos((x+.004)*120+j)-.10*(x+.004)**2*-9)<.00055)&(np.abs(x+.004)<.030-.004*j),.74)
    for s,ex in((-1,-.0425),(1,.0305)):
        xx=(x-mx)*s;yy=np.clip((.7225-y)/.030,0,1);ln((np.abs(xx-(.0185+.0135*yy**.8))<.00075)&(y<.7225)&(y>.6935),.74);ln((np.abs(xx-(.0195+.0135*yy**.8))<.0008)&(y<.7215)&(y>.6945),1.10 if 0 else .86)
        q=(x-ex)*s-.0195
        for k in(-1,0,1):ln((q>0)&(q<.0095)&(np.abs(y-.7625-k*(.0030+q*.35)+.1*q)<.00055),.70)
        ln((np.abs(y-(.7500-.0035*np.clip(1-((x-ex)/.0150)**2,0,1)))<.00065)&(np.abs(x-ex)<.0135),.72)
        bu=(x-ex)/.0172*s+.10;by=.86+.10*worry*(1-bu)-.30*np.clip(bu,0,2)**2+.18*worry*np.clip(-bu,0,1);br=sk&(bu>-1.02)&(bu<1.18)&(np.abs((y-.7640)/.0172-by)<.13*np.clip(1.25-np.abs(bu)*.75,.25,1));n=((x*3000).astype(int)+(y*1900).astype(int))%3;a[br]=np.where((n[br]==0)[:,None],(96,82,84),np.where((n[br]==1)[:,None],(164,152,152),(126,112,114)))
    if i>0:
        q=i/5.;bot=my-.0004-.0182*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.005*q)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if i>2 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218);a[z&(y>my-tq)&(np.abs(u)<.72)&(((x*2600).astype(int)%14)==0)]=(180,164,160);e=sk&(np.abs(u)<1)&(np.abs(y-bot)<.0007);a[e]=(58,10,20)
    # sweat and a tear
    for j,(sx,sy) in enumerate(((-.030,.800),(.020,.805),(.036,.788),(-.048,.752),(.044,.735))):
        yy=sy-.010*((t*.5+j*.37)%1);e=((x-sx)/(.0024-.10*np.clip(y-yy,0,.004)))**2+((y-yy)/.0040)**2;a[sk&(e<1.9)]=(110,70,72);a[sk&(e<1)]=(150,196,226);a[sk&(((x-sx+.0006)/.0011)**2+((y-yy-.0004)/.0018)**2<1)]=(246,252,255)
    m=d['m'];s=np.roll(m,dy,0) if dy else m;a=np.roll(a,dy,0) if dy else a;ol=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(12,6,18);im[s]=a[s];return im
# ---------------------------------------------------------------- the opened heart (world 360 wide)
HW=360;_RIH=RT_(H,HW);_XH,_YH=np.meshgrid(np.arange(HW,dtype=float),np.arange(H,dtype=float))
CLT=hx('14020a 2c0410 4a0a18 6c121e 8e1c26 ae3230 cc5846 e89474');_t0,_,_=cells(H,HW,10,9,CLT,(34,4,14),8,jit=.45);_n=noise(H,HW,5,21);_n2=noise(H,HW,11,22);_n1=noise(H,HW,1.6,23)
CT=ramp(np.clip(.36+.10*_n+.10*_n2+.10*_n1,0,.99),CLT,.8);CT=np.where((_RIH<.52)[...,None],_t0,CT).astype(np.uint8);_z=np.abs(_n+.4*_n2);CT[_z<.13]=(226,164,136);CT[(np.roll(_z,1,0)<.13)&(_z>=.13)]=(40,6,16)
def shade(im,m,tex):
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);t=tex.astype(int);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(d,9).astype(np.float32),(5,5),0));l=np.clip((gx+gy)*70,-60,60);t=t+(l*(d<9))[...,None].astype(int)*[1,.62,.55];im[m]=np.clip(t,0,255).astype(np.uint8)[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(16,2,8)
_PC=cv2.erode(HS.PC.astype(np.uint8),np.ones((3,3)))>0;_PD=np.minimum(np.hypot(_XH-322,_YH-192),np.hypot(_XH-334,_YH-170)*1.0+14)+4*_n2*.7+1.5*_n
SMALL=[[cv2.resize(q,(s,s),interpolation=0) for q in RB[0]] for s in(8,10,12)]
WAY=np.array([(252,170),(236,196),(222,226),(212,262),(206,304),(196,342),(180,330),(166,290),(156,248),(151,208),(149,160),(146,110),(142,50),(138,-30)],float)
def _smooth(P,n=400,s=5.):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);return np.stack([_g(np.interp(u,L,P[:,i]),s,mode='nearest') for i in(0,1)],1)
WAY=_smooth(WAY);WLK=_smooth(np.array([(320,186),(332,166),(326,142),(300,134),(270,150),(250,172)],float),100,3.)
FULLWAY=_smooth(np.concatenate([WLK,WAY[14:]]),500,3.);FL_=np.r_[0,np.cumsum(np.hypot(*np.diff(FULLWAY,axis=0).T))]
def hway(u):d=cl(u)*FL_[-1];return np.interp(d,FL_,FULLWAY[:,0]),np.interp(d,FL_,FULLWAY[:,1])
_r=np.random.default_rng(8);HC=[(_r.uniform(0,1),_r.uniform(-1,1),int(_r.integers(8)),int(_r.integers(3)),_r.uniform(0,6.3)) for _ in range(84)]
LAC=[(_r.uniform(.25,1.),_r.uniform(0,6.3),int(_r.integers(8)),_r.uniform(.5,1.2)) for _ in range(30)];PCC=[(_r.uniform(0,1),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.3)) for _ in range(16)]
_qw=np.exp(-(((_XH-278)/74.)**2+((_YH-160)/62.)**2)**1.5).astype(np.float32)
def heartin(t,clotg=0.,quiver=1.,slow=0.,cells_=True):
    q=since(t);sy=math.sin(math.pi*cl(q/.34))**1.2 if q<.34 else 0.;ao=1. if .05<q<.30 else 0.;mo=0. if q<.33 else 1.
    im=HS.wall(sy,0,0).copy();HS.valve(im,sy,0,0,mo,0,ao)
    if cells_:
        adv=float(np.searchsorted(BT,t))+cl(q/.34)
        for i,(u0,s_,k,sz,ph) in enumerate(HC):
            u=(u0+adv*.085)%1;j=int(u*399);x,y=WAY[j];nx=lp(16,12,ss(u,.3,.6));wd=(20 if u<.22 else 26 if .3<u<.55 else 13);x+=s_*wd;y+=6*math.sin(ph+t*2)
            if y>-10:M.spr(im,SMALL[sz][(k+int(t*3))%8],x,y)
        for i,(r_,ph,k,sp) in enumerate(LAC):              # going nowhere fast: a lazy whirl in the top chamber
            a=ph+t*sp*1.1;x=240+30*r_*math.cos(a)+1.6*math.sin(t*31+i);y=178+27*r_*math.sin(a)+1.6*math.cos(t*37+i);M.spr(im,SMALL[1][(k+int(t*2))%8],x,y)
        for i,(u,s_,k,ph) in enumerate(PCC):               # almost still in the side pocket
            j=int(np.clip(u*70,0,99));x,y=WLK[j];x+=s_*6+1.2*math.sin(t*(1.5-1.2*slow)+ph);y+=s_*4+1.2*math.cos(t*(1.3-slow)+ph)
            if clotg>0 and _PD[int(cl(y,0,H-1)),int(cl(x,0,HW-1))]<clotg:continue
            M.spr(im,SMALL[1][(k+int(t*.6))%8],x,y)
    if clotg>0:shade(im,_PC&(_PD<clotg),CT)
    if quiver>0:
        a=1.7*quiver;gx=(_XH+a*_qw*np.sin(_YH*.21+t*43)+a*.6*_qw*np.sin(_YH*.33-t*61)).astype(np.float32);gy=(_YH+a*_qw*np.sin(_XH*.19+t*51)).astype(np.float32);im=cv2.remap(im,gx,gy,0)
    return im
CLO=pk('clot')
def clot(v,x,y,s,rot,k,glow=0.):
    a,m=CLO[int(k)%16];sc=s/150.;h_,w_=v.shape[:2]
    if glow>0:
        d=np.hypot(np.arange(w_)[None]-x,np.arange(h_)[:,None]-y);q=RT_(h_,w_)<glow*np.exp(-(d/min(46,s*.75))**2);v[q]=(v[q]*.45+np.array([255,170,120])*.55).astype(np.uint8)
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;mm=cv2.warpAffine(m.astype(np.uint8),A,(w_,h_),flags=0)>0;aa=cv2.warpAffine(a,A,(w_,h_),flags=0);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;v[o]=(255,224,196) if glow>.6 else (14,2,8);v[mm]=aa[mm]
# ---------------------------------------------------------------- the clothed glass body
LO=pk('long');LV=LO['skin']['view'];LH,LW=LO['skin']['m'].shape
def lpix(q):q=np.asarray(q,float)-LV['c'];return np.stack([q[...,0]*LV['s']+LV['w']/2,LV['h']/2-q[...,1]*LV['s']],-1)
def _long():
    n=noise(LH,LW,28,4);bg=ramp(np.clip(.30+.10*n,0,.99),hx('050c0c 08181a 0e262a 16363c'),.9).astype(np.uint8);S_=LO['skin'];z,m=S_['z'].astype(float),S_['m'];zf=_g(np.where(m,z,z[m].min()),1.2);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*LV['s']**2);v=np.clip((1-nz)**1.3*.95+.12+.04*noise(LH,LW,3,8),0,.99);k=ramp(v,hx('08181c 0e282e 164048 206068 38898c 6cbcb4 b8ecdc'),.9);im=bg.copy();im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(130,220,206)
    dz=np.abs(z-np.roll(z,1,0))+np.abs(z-np.roll(z,1,1));im[m&(dz>.012)]=(110,200,190)
    for n_,k in(('bone',.42),('gut',.46)):
        d=LO[n_];q=d['m'];im[q]=(d['im'][q]*k+np.array([10,34,38])*(1-k)).astype(np.uint8)
    d=LO['aorta'];q=d['m'];o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,12);im[q]=d['im'][q];return im
LONG=_long()
AOP=lpix(np.array([(-.004,.505,.03),(-.009,.530,.034),(-.004,.553,.026),(.006,.561,.008),(.014,.552,-.012),(.017,.530,-.024),(.017,.49,-.028),(.016,.43,-.026),(.013,.37,-.008),(.011,.338,.004),(.010,.326,.018),(.010,.314,.030),(.013,.302,.044),(.013,.288,.050)]));AOP=_smooth(AOP,300,3.);AL_=np.r_[0,np.cumsum(np.hypot(*np.diff(AOP,axis=0).T))];AL_/=AL_[-1]
def aop(u):u=cl(u);return np.interp(u,AL_,AOP[:,0]),np.interp(u,AL_,AOP[:,1])
def longb(t):
    im=LONG.copy();q=since(t);y,x,a,m=LO['heart'][int(cl(q/.5)*5.9)];s=im[y:y+a.shape[0],x:x+a.shape[1]];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s[o]=(12,6,12);s[m]=a[m];return im
# ---------------------------------------------------------------- tunnel
TUN=pk('tun');TCS=[[cv2.resize(q,(s,s),interpolation=0) for q in RB[0]] for s in(10,14,20,30,44,64)];_r=np.random.default_rng(12);TC=[(_r.uniform(0,6.28),_r.uniform(.42,.90),_r.uniform(0,1),int(_r.integers(8))) for _ in range(46)]
def at(s):return np.array([np.interp(s,BT_.S,BT_.PA[:,i]) for i in range(3)])
def tunride(t,k,stopped,tm):
    n=len(TUN['z'])-1;im=TUN['im'][int(cl(k)*n)].copy();s0=float(np.interp(cl(k)*n,range(n+1),TUN['z']));c,r,u,f=BT_.cam(s0)
    def pr(p):q=np.asarray(p)-c;d=max(.05,q@f);return 150+200*(q@r)/d,250+200*(q@u)/d,q@f
    far=[];near=[]
    for i,(an,rr,w,kk) in enumerate(TC):
        zz=((w*5.4+1.5*min(t,tm))%5.4)+.25
        if stopped is not None:
            zz=zz+(min(zz,1.30-.25*(i%4)/4)-zz)*ss(stopped,0,.12);rr=max(rr,.80)
        sc=min(13.6,s0+zz);R=float(BT_.RAD(sc))*rr*.86;q=at(sc);g=at(sc+.05)-q;g/=np.linalg.norm(g);e1=np.cross([0,1,0],g);e1/=np.linalg.norm(e1);e2=np.cross(g,e1);a=an+.3*math.sin(t+i);p=q+R*(math.cos(a)*e1+math.sin(a)*e2);x,y,d=pr(p)
        if d<.2:continue
        s=200*.075*2/d;j=int(np.argmin([abs(s-a_[0].shape[0]) for a_ in TCS]));(far if zz>1.45 else near).append((d,x,y,TCS[j][int(kk+t*3)%8]))
    for d,x,y,s in sorted(far,key=lambda q:-q[0]):M.spr(im,s,x,y)
    x,y,d=pr(at(s0+1.55));wob=1 if stopped is None else math.exp(-stopped*3);x+=9*math.sin(t*3.1)*wob*(1-.7*k);y+=8*math.cos(t*2.6)*wob*(1-.7*k);s=lp(96,128,k) if stopped is None else 128+44*ss(stopped,0,.09)+3*max(0,math.sin(stopped*10.5))**3
    pc=(x,y);clot(im,x,y,s,(t*70)%360 if stopped is None else (tm*70)%360+3*math.sin(stopped*10),t*9 if stopped is None else 9*tm,0)
    for d,x,y,s in sorted(near,key=lambda q:-q[0]):M.spr(im,s,x,y)
    return im,pc
# ---------------------------------------------------------------- the real bowel, its artery painted on
_G=pk('gut');GU=_G['gut'];GV=GU['view'];gm=GU['m']
def gpix(q):q=(np.asarray(q,float)-GV['c'])@GV['R'].T;return np.stack([q[...,0]*GV['s']+GV['w']/2,GV['h']/2-q[...,1]*GV['s']],-1)
def _gut():
    fat=cells(H,W,15,12,hx('4a2606 7c4a10 ae7a22 d4a43c eec860 fae49a'),(48,22,8),21,jit=.45)[0].astype(np.uint8);bg=np.clip(fat*np.array([.50,.36,.40]),0,255).astype(np.uint8)
    q=bg.copy();s=np.roll(np.roll(gm,8,0),5,1);q[s]=(q[s]*.45).astype(np.uint8);I=GU['im'].astype(float);lum=(I@np.array([.3,.59,.11]))/255.
    pink=I.copy();pale=I*.40+np.stack([lum*232+16,lum*206+10,lum*204+14],-1)*.60;dk=ramp(np.clip(lum*.92+.02,0,.99),hx('120a18 22142c 362040 4c2e52 654062 80566f 9c7482 b8969a d2b8b4 e8d8d0'),.8).astype(float)
    o=[]
    for a in(pink,pale,dk):b=q.copy();b[gm]=np.clip(a,0,255).astype(np.uint8)[gm];o.append(b)
    # curtain of omental fat over the top edge
    d=Y-(np.interp(X,[0,60,110,170,230,300],[196,186,120,26,34,120])+7*np.sin(X/13.)+4*np.sin(X/5.3+1));k=d<0;f=np.clip(fat*(np.clip(1.02+d/170.,.55,1.02)[...,None]),0,255).astype(np.uint8);sh=(d>=0)&(d<9)
    for b in o:b[sh]=(b[sh]*.5).astype(np.uint8);b[k]=f[k];b[(d<0)&(d>-2.2)]=(56,26,8);b[(d<=-2.2)&(d>-4.5)]=(255,238,170)
    return o,k|sh
(GPINK,GPALE,GDUSK),GFAT=_gut()
_P=GU['P'];_nm=np.array(GU['names']+['']);_part=_nm[GU['pid']]
CLP=np.array([.0085,.283,.05])                              # where the clot sits: past the first branches
_dc=np.hypot((_P[...,0]-CLP[0])*1.,(_P[...,1]-CLP[1]));SUP=gm&~GFAT&(np.char.find(_part.astype(str),'descending')<0)&(np.char.find(_part.astype(str),'sigmoid')<0)&~((_P[...,1]>.262+.02*np.sin(_P[...,0]*60))&(_P[...,0]>.0))   # territory beyond it
GF=np.where(SUP,.10+.62*np.clip(_dc/.17,0,1)+.13*noise(H,W,16,5)+.05*noise(H,W,5,6),9.)
def tree():
    """trunk and fan, body coordinates -> pixels; (points, width, beyond the clot, order)"""
    f=lambda P,n=26:_smooth(gpix(np.array([(a,b,.06) for a,b in P])),n,1.2);T=[]
    root=[(.0085,.345),(.0090,.318),(.0088,.300),(.0085,.283)];tr=[(.0085,.283),(.003,.255),(-.006,.226),(-.018,.198),(-.030,.172),(-.034,.150)];T.append((f(root),8.5,0,0));T.append((f(tr,60),7.2,1,0));tp=f(tr,60)
    T.append((f([(.0088,.305),(-.012,.318),(-.038,.322),(-.060,.312)]),4.2,0,1));T.append((f([(.0090,.312),(.030,.314),(.052,.308)]),4.,0,1));T.append((f([(.0088,.297),(.034,.292),(.064,.292),(.086,.282)]),4.,0,1))
    tg=[(.02,(.088,.252)),(.16,(.078,.222)),(.32,(.066,.190)),(.48,(.046,.160)),(.62,(.028,.134)),(.78,(.004,.116)),(.92,(-.020,.112))];ends=[]
    s2b=lambda p:((p[0]-GV['w']/2)/GV['s']+GV['c'][0],GV['c'][1]+(GV['h']/2-p[1])/GV['s'])
    for u,e in tg:
        a=s2b(tp[int(u*59)]);m=((a[0]+e[0])/2+.004,(a[1]+e[1])/2+.010);T.append((f([a,m,e]),4.4,1,1));ends.append((a,m,e))
    for u,m,e in((.22,(-.040,.262),(-.078,.250)),(.55,(-.044,.206),(-.076,.190)),(.80,(-.050,.166),(-.074,.146)),(.99,(-.036,.140),(-.052,.120))):a=s2b(tp[int(u*59)]);T.append((f([a,m,e]),4.4,1,1));ends.append((a,m,e))
    for a,m,e in ends:                                      # each splits in two, and once more
        d=np.array(e)-np.array(m);L=np.linalg.norm(d);d/=L;n=np.array([-d[1],d[0]]);b=np.array(m)*.45+np.array(e)*.55
        for s in(-1,1):
            c=b+d*L*.55+n*s*.0135;T.append((f([b,b+d*L*.25+n*s*.007,c],14),2.6,1,2))
            for s2 in(-1,1):T.append((f([c-d*.006-n*s*.004,c+n*s2*.004,c+d*.010+n*s2*.0085],9),1.6,1,3))
    for (a0,m0,e0),(a1,m1,e1) in zip(ends[:7],ends[1:7]):   # arcades: arches from one branch to the next
        p=np.array(m0)*.5+np.array(e0)*.5;q=np.array(m1)*.5+np.array(e1)*.5;c=(p+q)/2;o=c-np.array([-.006,.226]);o/=np.linalg.norm(o);T.append((f([tuple(p),tuple(c+o*.008),tuple(q)],16),2.4,1,2))
    return T
TREE=tree();CLQ=gpix(CLP)
def gutscene(t,pale=0.,dusk=0.,flow=1.,jam=True,wig=1.):
    im=GPINK.copy();k=(GF<pale*1.05+(RIM-.5)*.16)&SUP;im[k]=GPALE[k];k=(GF<dusk*1.05+(RIM-.5)*.16)&SUP;im[k]=GDUSK[k]
    dead=1-flow;q=since(t);pu=math.exp(-q*6)
    for ps in range(3):
        for P,w,by,o in TREE:
            z=dead if by else 0.;w_=w*(1-.42*z)+(.8*pu if not (by and z>.5) else 0);Q=[P.round().astype(np.int32)]
            if ps==0:cv2.polylines(im,Q,False,(26,6,14),max(2,int(round(w_+2.4))))
            elif ps==1:c=np.array((222,44,46))*(1-z)+np.array((104,74,96))*z;cv2.polylines(im,Q,False,tuple(int(a) for a in c),max(1,int(round(w_))))
            elif w_>2:c=np.array((255,150,124))*(1-z)+np.array((160,132,146))*z;cv2.polylines(im,[Q[0]-np.array([1,1])],False,tuple(int(a) for a in c),max(1,int(w_*.3)))
    for i,(P,w,by,o) in enumerate(TREE):                    # blood running outwards
        if w<2.3 or (by and flow<.35):continue
        for j in range(2 if o else 4):
            u=(t*(.9 if o==0 else .8)+j/(2 if o else 4)+i*.23)%1;x,y=P[int(u*(len(P)-1))];cv2.circle(im,(int(x),int(y)),1,(255,236,214),-1)
    if wig>0:                                               # living loops squirm, starving ones stop
        a=1.5*wig*np.where(SUP,1-min(1,pale*1.1),1.).astype(np.float32)*(~GFAT);im=cv2.remap(im,(X+a*np.sin(Y*.09+t*2.3+X*.03)).astype(np.float32),(Y+a*np.sin(X*.08-t*1.9)).astype(np.float32),0)
    if jam:clot(im,CLQ[0]+.8*math.sin(t*9)*pu,CLQ[1]+pu*1.2,30,8,3,.35+.25*pu)
    return im
# ---------------------------------------------------------------- hand, belly wall, bowel wall : cut through
HND=pk('hand');SURF=150
def _strip():
    """the layers of the belly wall, flat; row = depth"""
    h=120;D=np.arange(h)[:,None]+0*X[:h];XX=X[:h];n=noise(h,W,2,3);n3=noise(h,W,9,4);im=np.zeros((h,W,3),np.uint8)
    k=D<9;v=.42+.10*np.sin(XX*.9+D*1.4)*np.sin(XX*.9-D*1.4)+.20*np.exp(-D/3.)+.04*n;im[k]=ramp(np.clip(v,0,.99),hx('2c0a1c 60193c 98365f c66e8c eabec8'),.7)[k]
    k=(D>=9)&(D<19);v=.70-.05*(D-9)+.05*n;im[k]=ramp(np.clip(v,0,.99),hx('5e2220 aa553c de9068 f8c69e ffeeda'),.7)[k];im[(D>=9)&(D<10)]=(60,16,24)
    fat=cells(h,W,13,11,hx('8a5410 c08a24 e6b840 f8dc78 fff2b4'),(96,52,14),5,jit=.45)[0].astype(np.uint8);k=(D>=19)&(D<56);im[k]=fat[k];im[(D>=18)&(D<19)]=(90,30,26)
    v=.44+.26*np.sin(D*1.05+1.6*np.sin(XX*.045)+n3)+.07*n;mu=ramp(np.clip(v,0,.99),hx('2c0612 5e1620 9c2c32 cc4c48 ee8068 ffc0a0'),.7).astype(np.uint8);k=(D>=56)&(D<92);im[k]=mu[k];nn=k&(np.sin(XX*.14+D*.8)>.93);im[nn]=(86,24,70);im[(D>=55)&(D<57)]=(250,226,204);im[(D>=91)&(D<92)]=(70,14,26)
    k=(D>=92)&(D<99);v=.86-.07*(D-92)+.04*n;im[k]=ramp(np.clip(v,0,.99),hx('a05a64 d89a98 f6cfc4 fff0e6'),.6)[k];im[(D>=99)&(D<100)]=(40,8,20);return im
STRIP=_strip();CXB,CYB=150.,398.
def _loops():
    im=cells(H,W,64,50,hx('200812 3a1020 58182c 78283a 963e4a'),(12,3,10),14,jit=.4)[0].astype(np.uint8);return (im*.72).astype(np.uint8)
CAVB=_loops()
_a=np.arctan2(Y-CYB,X-CXB);_e=np.hypot((X-CXB)/122.,(Y-CYB)/100.)+.012*np.sin(_a*3+1)+.008*np.sin(_a*7);_nn=noise(H,W,2,8);_n9=noise(H,W,9,9);_n5=noise(H,W,5,19)
def _ring(pal):
    """cut bowel: lumen, velvet lining, loose layer with vessels, two muscle coats, shiny outer skin"""
    mu,sb,ms,se=pal;im=np.zeros((H,W,3),np.uint8);r=_e
    vil=.50+.075*np.abs(np.sin(_a*23+.6*np.sin(_a*5)))**.7+.03*np.sin(_a*9)
    lum=r<vil;v=.30+.35*(r/.5)+.05*_n9;im[lum]=ramp(np.clip(v*.7,0,.99),hx('0c0510 1c0a1a 301426 482234'),.9)[lum]
    k=(~lum)&(r<.70);ph=np.abs(np.sin(_a*23+.6*np.sin(_a*5)));v=.38+.42*ph**1.5+.10*np.clip((.60-r)/.1,-1,1)+.06*_nn-.22*(r>.67);im[k]=ramp(np.clip(v,0,.99),mu,.7)[k];g=k&(np.sin(_a*92)>.55)&(r>.60);im[g]=(im[g]*.72).astype(np.uint8);e=(~lum)&(r<vil+.016);im[e]=mu[-1]
    k=(r>=.70)&(r<.79);v=.62+.12*_n9+.10*_nn;im[k]=ramp(np.clip(v,0,.99),sb,.7)[k];ves=k&(np.sin(_a*17+1)>.80)&(np.abs(r-.745)<.022);im[ves]=ms[3];im[(np.abs(r-.70)<.008)|(np.abs(r-.79)<.006)]=ms[0]
    k=(r>=.79)&(r<.89);v=.48+.24*np.sin(r*190+1.5*np.sin(_a*9))+.06*_nn;im[k]=ramp(np.clip(v,0,.99),ms,.7)[k];k=(r>=.89)&(r<.955);v=.42+.26*np.abs(np.sin(_a*44))+.05*_nn;im[k]=ramp(np.clip(v,0,.99),ms,.7)[k];im[np.abs(r-.89)<.006]=ms[0]
    k=(r>=.955)&(r<1.);v=.58+.34*np.clip(-np.sin(_a+.7),-.6,1)+.04*_nn;im[k]=ramp(np.clip(v,0,.99),se,.6)[k];im[(r>=1)&(r<1.018)]=(20,4,12);return im
RPINK=_ring((hx('5a1026 962440 cc4a5e ee8088 fcb8b0 ffe4d8'),hx('a86a64 dca49a f6d0c2 fff0e4'),hx('3a0814 70182a a83440 d45a58 f08e7c ffc6ac'),hx('8a2c3c c45c62 ec9c94 ffd6c8 fff6ee')))
RDUSK=_ring((hx('0e0812 1e1222 321e36 48304a 60465e 7a5e72'),hx('2c1e34 46324a 624a60 7e667a'),hx('140a1a 261430 3c2246 54345c 6e4c74 8c6a8c'),hx('2a1a34 46304e 684c6c 8c7088 b4a0ae')))
RFLD=(_e-.50)/.50+.055*_n9+.03*_n5;RIN=_e<1.018
CAVD=np.where(RIN[...,None],RPINK,CAVB).astype(np.uint8);_rs=np.roll(np.roll(RIN,9,0),6,1)&~RIN;CAVB2=CAVB.copy();CAVB2[_rs]=(CAVB2[_rs]*.45).astype(np.uint8)
NRV=[(26,0),(70,1),(112,2),(150,3),(190,4),(232,5),(276,6)]
def section(t,press=0.,front=0.,hard=0.,hx_=150.,hup=0.):
    """press 0..1 how deep the hand goes; front 0..1 how far out the damage has reached; hard 0..1 belly wall in spasm"""
    im=CAVB2.copy();sq=.05*press*(1-hard);R=RPINK.copy();k=RFLD<front+(RIM-.5)*.07;R[k]=RDUSK[k];e=(np.abs(RFLD-front)<.035)&(RIM<.6)&(front>.02)&(front<1.1);R[e]=(255,150,70) if int(t*6)%2 else (255,196,96)
    gy=(CYB+100+(Y-CYB-100)/(1-sq)).astype(np.float32);gx=(CXB+(X-CXB)/(1+sq*.7)).astype(np.float32);m=cv2.remap(RIN.astype(np.uint8),gx,gy,0)>0;R=cv2.remap(R,gx,gy,0);im[m]=R[m]
    x=X[0];dip=46*press*(1-hard)*np.exp(-((x-hx_+8)/62.)**2)+1.0*np.sin(x/31.);tre=(.9*np.sin(x*.55+t*70)*hard);ys=SURF+dip+tre;D=Y-ys[None];k=(D>=0)&(D<100);S_=STRIP[np.clip(D.astype(int),0,119),X.astype(int)]
    im[k]=S_[k]
    if hard>0:                                              # muscle clenches: bright, bulging
        q=(D>=57)&(D<91);b=.5+.5*np.sin(X*.16+np.sin(D*.2));w=q&(RIM<hard*.55*b+.1*hard);im[w]=np.clip(im[w]*1.15+[52,30,22],0,255).astype(np.uint8)
    sh=(D>=100)&(D<108);im[sh]=(im[sh]*.55).astype(np.uint8)
    # empty air above her
    a=D<0;v=.30+.10*noise(H,W,22,6)+.30*np.exp(-((X-150)**2+(Y-40)**2)/16000);bg=ramp(np.clip(v,0,.99),hx('0e0c22 1c1838 2c2652 3e366c 5a5090'),.9).astype(np.uint8);im[a]=bg[a];im[(D>=-1.2)&(D<0)]=(20,4,14)
    # pain nerves of the belly wall end on the inner sheet
    for nx,i in NRV:
        yb=ys[nx]+94;P=bez([(nx,yb),(nx+4*(-1)**i,yb-14),(nx-5,yb-26),(nx+3,yb-37)],10).round().astype(np.int32);on=hard>.2 and (int(t*14)+i)%3<2
        for th,c in((4,(60,36,8)),(2,(255,246,170) if on else (226,180,70))):cv2.polylines(im,[P],False,c,th)
        for d in(-7,0,7):cv2.line(im,(nx,int(yb)-3),(nx+d,int(yb)+3),(255,246,170) if on else (206,158,60),1)
        if on:cv2.circle(im,(nx,int(yb)),5+int(t*20+i)%4,(255,110,80),1)
    # the hand
    yh=float(np.interp(hx_-8,x,ys))-hup;a,m=HND['im'],HND['m'];h,w=m.shape;q_=8+10*press*(1-hard)-4*hard;put(im,a,m,hx_+150*math.cos(math.radians(q_)),yh-41-150*math.sin(math.radians(q_))+(1.4*math.sin(t*60)*hard),1.06,q_);return im,ys
# ---------------------------------------------------------------- CT angiogram
CTA=pk('cta')
def ctscene(t,q,mark=0.,yaw=None):
    """q: contrast running down"""
    i=8+7.5*math.sin(t*1.15) if yaw is None else yaw;a,m,pt,ds=CTA[int(round(cl(i,0,16)))];im=np.full((H,W,3),(5,7,12),np.uint8);v=.30+.10*noise(H,W,30,3);d=np.hypot((X-150)/150.,(Y-270)/330.);b=ramp(np.clip(.7-.5*d+.04*noise(H,W,2,5),0,.99),hx('05070c 0a1018 101a26 182636'),.9);k=d<1;im[k]=b[k];im[m]=a[m]
    ves=m&(a[...,0].astype(int)-a[...,2]>95)&(a[...,0].astype(int)>150)&~((a[...,0].astype(int)-a[...,1]<74)&(a[...,2]>70));y=lp(-30,560,q);k=ves&(Y>y+14*np.sin(X*.2));im[k]=(im[k]@np.array([.12,.2,.1])).astype(np.uint8)[:,None]+np.array([30,34,44],np.uint8)
    if 0<q<1:k=ves&(np.abs(Y-y)<16);im[k]=(255,250,226)
    if mark>0:
        for j in range(len(ds)):
            p=ds[j];n=(pt if j==0 else ds[j-1]);u=np.linspace(0,1,7)
            for w in u[::2]:x,yy=lp(n[0],p[0],w),lp(n[1],p[1],w);cv2.circle(im,(int(x),int(yy)),1,(150,160,190),-1)
    return im,pt
if __name__=='__main__':
    import time
    f='/home/claude/px/vid/softscream/t/';o=[];T=time.time()
    def add(im):
        global T
        if isinstance(im,tuple):im=im[0]
        print(len(o),im.shape,round(time.time()-T,3));o.append(im[:H,:360]);T=time.time()
    add(face(.3,1.,1.2));add(face(.3,.2,.5,.8));add(heartin(3.2,0));add(heartin(3.4,46));add(gutscene(1.));add(gutscene(1.,1.,0,0));add(gutscene(1.,1.,1.,0))
    R1=np.concatenate(o,1);o=[]
    add(section(1.,0,.0));add(section(1.,1,.45));add(section(1.,1,1.15,1.));add(ctscene(1,1.,1));add(tunride(2.,.3,None,9));add(tunride(9.4,1.,.4,9.));v,p=viewL(longb(1.),280,400,.54);add(v)
    R2=np.concatenate([np.pad(a,((0,H-a.shape[0]),(0,0),(0,0))) for a in o],1);w=max(R1.shape[1],R2.shape[1]);cv2.imwrite(f+'sc.png',np.concatenate([np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in(R1,R2)])[...,::-1])
