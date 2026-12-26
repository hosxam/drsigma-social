import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from kit import *
import facepe as FP
from old import Old
HERE='/home/claude/px/vid/halfsentence/'
C,DUR=cues('halfsentence',dict(love=('a lovely',0,-.02),doc=('and a doctor',0,-.08),ic1=('intensive',0,0.),what=('what did',0,-.10),ask=('she asked',0,-.10),addr=('address',0,0.),stop=('he had',0,-.10),air=('for air',0,0.),half=('halfway',0,-.04),street=('street',0,0.),mya=('he has myasthenia',0,-.10),nerv=('his nerves',0,-.10),anti=('but his',0,-.06),wreck=('wrecked',0,0.),musc=('where the muscle',0,-.03),first=('so the first',0,-.10),pull1=('pull is',0,0.),ten=('and the tenth',0,-.05),weak=('weak',0,0.),lids=('first his',0,-.10),now=('now with',0,-.10),inf=('infection',0,-.1),brm=('the muscles that',0,-.05),
 each=('each breath',0,-.10),clip=('but the clip',0,-.10),only=('only sees',0,0.),late=('and oxygen',0,-.10),falls=('falls late',0,0.),bel=('the bellows',0,-.08),light=('and the light',0,-.08),green=('green',0,-.02),meas=('so measure',0,-.08),deep=('one deep',0,-.08),blow=('then blow',0,-.05),rep=('repeat it',0,-.06),fall=('youre looking',0,-.05),u20=('under 20',0,-.06),kilo=('kilo',0,0.),down=('or down',0,-.05),ic2=('intensive',1,-.08),chok=('choking',0,-.08),run=('or running',0,-.06),mid=('mid',0,0.),dont=('dont wait',0,-.06),fin=('97%',1,-.10),now2=('now ask',0,-.02),adr2=('address',1,0.)),tail=1.25)
c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,90))[:H,:720];TW=TL[:,:W];TV=TL[:VH,:VW];XV,YV=X[:VH,:VW],Y[:VH,:VW]
GN=(70,240,150);AM=(255,190,70);RDD=(255,80,84);INK=(14,10,22);CRM=(246,240,222)
def sat(a,k=1.45,g=1.0):
    f=a.astype(np.float32);l=(f@np.array([.3,.59,.11],np.float32))[...,None];return np.clip((l+(f-l)*k)*g,0,255).astype(np.uint8)
WI,MI,BLO,ICU=A('wide'),A('mid'),A('blow'),A('icu');BEL,LUN=A('bel'),A('lun');NM,MUS=A('nmj'),A('mus');CLP=A('clip');DOC=A('doc');OLD=Old()
NA,NB_=sat(NM['A'],1.75,1.08),sat(NM['B'],1.75,1.05);ABS=[dict(im=sat(d['im'],1.3),m=d['m']) for d in NM['ab']]
for d in MUS:d['im']=np.where(d['mus'][...,None],sat(d['im'],1.8,.92),d['im'])
# ------------------------------------------------ helpers
def glow(im,x,y,r,k,col=(255,210,80)):
    if k<=0:return
    h,w=im.shape[:2];a,b,e,f=max(0,int(y-3*r)),min(h,int(y+3*r)+1),max(0,int(x-3*r)),min(w,int(x+3*r)+1)
    if b<=a or f<=e:return
    q=np.exp(-((X_[a:b,e:f]-x)**2+(Y_[a:b,e:f]-y)**2)/(2.*r*r))*k;m=TL[a:b,e:f]*.95<q;s=im[a:b,e:f];s[m]=np.clip(s[m]*.55+np.array(col)*.55,0,255).astype(np.uint8)
def box(v,x0,y0,x1,y1,bg=(10,18,30),top=None):
    v[max(0,y0+3):max(0,y1+3),x0+3:x1+3]=(6,6,10);v[max(0,y0-2):max(0,y1+2),x0-2:x1+2]=(18,16,24);v[max(0,y0):max(0,y1),x0:x1]=bg
    if top is not None and y0>=0:v[y0:y0+2,x0:x1]=top
def motes(im,t,col=(255,224,160),n=16):
    for i in range(n):
        if (t*.6+i*.37)%1<.7:im[int((i*83-t*9)%H),int((i*47+9*math.sin(t*.7+i)+t*6)%W)]=col
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.04,s1,s2,ptr,acc,y)
def warp(im,tex,quad):
    h,w=tex.shape[:2];M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));S=(im.shape[1],im.shape[0]);a=cv2.warpPerspective(tex,M_,S,flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),M_,S,flags=0)>0;im[m]=a[m]
# ------------------------------------------------ breath that shrinks: amplitude 0..1
RATE=.62
def amp(t):return float(np.interp(t,[0,c['each'],c['clip'],c['late'],c['bel'],c['light'],c['meas'],DUR],[1,1,.80,.66,.50,.34,.30,.24]))
def br(t):return (.5-.5*math.cos(2*math.pi*(t-c['now'])*RATE))
# ------------------------------------------------ gauges, side by side from the breathing scenes on
def gauges(v,t,t0):
    u=ss(t,t0,t0+.22)
    if u<=0:return
    y=int(lp(-70,22,u));h=60;a=amp(t);col=GN if a>.7 else AM if a>.42 else RDD
    box(v,8,y,106,y+h,(8,26,26),GN);box(v,112,y,262,y+h,(20,16,34),col)
    if y<6:return
    txt(v,(14,y+4),'OXYGEN',VT(32),(176,226,206));txt(v,(118,y+4),'BREATH SIZE',VT(32),(214,206,236))
    f=8 if (t*1.4)%1<.5 else 7;cv2.circle(v,(22,y+46),f-2,(30,120,80),-1);cv2.circle(v,(22,y+46),f-4,GN,-1);txt(v,(100,y+30),'97%',VT(32),GN,'ra')
    n=12;on=int(round(n*a))
    for i in range(n):x=118+i*11.8;x=int(x);v[y+36:y+54,x:x+9]=col if i<on else (46,38,62)
    if on:x=int(118+(on-1)*11.8);v[y+36:y+38,118:x+9]=tuple(min(255,q+60) for q in col)
# ------------------------------------------------ the clip in the foreground
def clipsp(t,lit=1.,num='97'):
    a=CLP['im'].copy();T_=np.zeros((90,170,3),np.uint8);T_[:]=(6,34,24);T_[:,::6]=(8,42,30)
    if lit>.05:
        g=tuple(int(q*lit) for q in (90,255,165));I=np.zeros((23,42,3),np.uint8);txt(I,(3,-5),num,VT(32),(255,255,255));txt(I,(30,-5),'%',VT(32),(255,255,255)) if 0 else None;k=cv2.resize(I,(168,92),interpolation=0)[:90,:,0]>90;k=np.pad(k,((0,0),(0,2)))
        T_[k]=g;q=(t*1.4)%1;n=int(5*max(0,1-q*1.6))+1
        for i in range(6):T_[76-i*12:84-i*12,146:162]=g if i<n else (12,60,42)
    b=CLP['q'];warp2=a.copy();warp(warp2,T_,b);k=CLP['scr'];a[k]=warp2[k];return a
def fore(v,t,x,y,sc,lit=1.,rot_=0.):
    """paste hand and clip on the screen with a soft green glow"""
    a=clipsp(t,lit);h,w=CLP['m'].shape;M_=cv2.getRotationMatrix2D((w/2,h/2),rot_,sc);M_[0,2]+=x-w/2;M_[1,2]+=y-h/2;aa=cv2.warpAffine(a,M_,(VW,VH),flags=0);mm=cv2.warpAffine(CLP['m'].astype(np.uint8),M_,(VW,VH),flags=0)>0;sh=np.roll(np.roll(mm,10,0),7,1)&~mm;v[sh]=(v[sh]*.55).astype(np.uint8);sx,sy=M_@np.array([*CLP['q'].mean(0),1.]);v[mm]=aa[mm]
    if lit>0:glow(v,sx,sy,34*sc,.30*lit,(60,255,150))
    return sx,sy
# ------------------------------------------------ speech bubble that breaks
def bubble(v,t,x,y,w,h,tail,txts,k=1.,br_=None,seed=1):
    """txts: list of (string typed count) ; br_: seconds since it snapped"""
    if k<=0:return
    lay=np.zeros((VH,VW,3),np.uint8);m=np.zeros((VH,VW),np.uint8);hh=int(h*k);y0=y+(h-hh)//2;P=np.array([(x+w*.30,y0+hh-3),(x+w*.46,y0+hh-3),tail],np.int32) if tail[1]>y0 else np.array([(x+w*.40,y0+3),(x+w*.56,y0+3),tail],np.int32)
    def rr(img,x0,y0_,x1,y1,r,c_):cv2.rectangle(img,(x0+r,y0_),(x1-r,y1),c_,-1);cv2.rectangle(img,(x0,y0_+r),(x1,y1-r),c_,-1);[cv2.circle(img,p,r,c_,-1) for p in((x0+r,y0_+r),(x1-r,y0_+r),(x0+r,y1-r),(x1-r,y1-r))]
    r=min(10,max(2,hh//2-1));o=np.zeros((VH,VW),np.uint8);rr(o,x-3,y0-3,x+w+3,y0+hh+3,r+2,1);cv2.fillPoly(o,[P],1);cv2.polylines(o,[P],True,1,6);rr(m,x,y0,x+w,y0+hh,r,1);cv2.fillPoly(m,[P],1);lay[o>0]=INK;lay[m>0]=(250,248,240);o=o>0
    if k>.9:
        for i,(s,n) in enumerate(txts):txt(lay,(x+10,y0+5+i*26),s[:n],VT(32),(30,26,48))
    if br_ is None or br_<0:v[o]=lay[o];return
    # torn: right half drops away
    cx=x+w*.76+6*np.sign(np.sin(YV*.55))+3*np.sin(YV*.31);L=o&(XV<cx);R=o&(XV>=cx);v[L]=lay[L];e=o&(np.abs(XV-cx)<2.2);v[e]=(226,60,70)
    q=br_;dx,dy=int(10+46*q),int(150*q*q*2.2-14*q)
    if dy<VH and q<1.3:
        M_=cv2.getRotationMatrix2D((x+w*.85,y0+hh/2),-46*q,1);M_[0,2]+=dx;M_[1,2]+=dy;a=cv2.warpAffine(lay,M_,(VW,VH),flags=0);b=cv2.warpAffine((R).astype(np.uint8),M_,(VW,VH),flags=0)>0;v[b]=a[b]
    if q<.35:
        rg=np.random.default_rng(seed)
        for i in range(14):a_=rg.uniform(-1.2,1.2);l=rg.uniform(40,130)*q+4;xx,yy=int(x+w*.62+l*math.cos(a_)),int(y0+hh/2+l*math.sin(a_)+150*q*q);v[max(0,yy-1):max(0,yy+2),max(0,xx-1):max(0,xx+2)]=(250,248,240) if i%3 else (226,60,70)
# ------------------------------------------------ ward pictures
def monitor(im,q,t):
    T_=np.zeros((58,80,3),np.uint8);T_[:]=(6,22,24);x=np.arange(80);yy=(40-14*np.maximum(0,np.sin((x/20.-t*1.4)*2*np.pi))**2).astype(int);T_[yy,x]=GN;T_[np.clip(yy+1,0,57),x]=GN;txt(T_,(40,-4),'97',VT(32),GN);warp(im,T_,q)
def ward(t,op=0,b=None):
    i=int(round(2*(.5-.5*math.cos(t*2.6)))) if b is None else b;im=WI['F'][i][op].copy();monitor(im,WI['mq'],t);motes(im,t);return im
def midw(t,op=0):i=int(round(2*(.5-.5*math.cos(t*3.4))));im=MI['F'][i][op].copy();motes(im,t);return im
BLUR=cv2.resize(cv2.resize(WI['F'][0][0],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_CUBIC);BLUR=np.clip(np.floor(BLUR.astype(float)/18+(TW[...,None]-.5)*.9)*18+6,0,255).astype(np.uint8)
def pillow():
    im=BLUR.copy();q=(np.abs((X-150)/150)**3+np.abs((Y-250)/190)**3);k=q<1;v=.80-.30*q-.10*(X-150)/150+.05*noise(H,W,9,3);im[q<1.05]=(70,56,90);im[k]=ramp(np.clip(v,0,.99),hx('4a3c62 6c5c84 9082a4 b2a6c2 d0c6d8 e8e2ea fbf8f6'),.8)[k];return im
PIL=pillow()
def facec(t,dy=0,**k):
    im=PIL.copy();a=OLD.look(**k);d=int(round(1.6*math.sin(t*3.2)+dy))+6;m=np.roll(OLD.m,d,0);a=np.roll(a,d,0);im[np.roll(np.roll(m,8,1),6,0)&~m]=(96,80,120);im[m]=a[m];im[m]=np.clip(im[m]*np.array([1.03,.97,.94]),0,255).astype(np.uint8);motes(im,t);return im
_dc={}
def doctor(t,who,j,worry=.35,gaze=(0,0)):
    key=(who,j,round(worry,1),gaze,(t%2.9)<.10)
    if key not in _dc:f=DOC[who][j];_dc[key]=(FP.paint(f['im'],f['P'],f['face'],o=.10 if key[-1] else .84,worry=worry,gaze=gaze),f['m'])
    a,m=_dc[key];im=BLUR.copy();d=int(round(1.3*math.sin(t*2.1)))+10;m=np.roll(m,d,0);a=np.roll(a,d,0);im[np.roll(np.roll(m,9,1),6,0)&~m]=(im[np.roll(np.roll(m,9,1),6,0)&~m]*.62).astype(np.uint8);im[m]=a[m];motes(im,t);return im
# ------------------------------------------------ nerve meets muscle
def nbg(p,s,gx,gy):
    v=.26+.10*noise(H,W,18,s)+.05*noise(H,W,3,s+1)+.42*np.exp(-(((X-gx)/120)**2+((Y-gy)/110)**2));im=ramp(np.clip(v,0,.99),hx(p),.85)
    r=np.random.default_rng(s)
    for i in range(9):q=np.array([(r.uniform(0,W)*0+i*36+16*math.sin(j*.8+i),j*30) for j in range(19)]);cv2.polylines(im,[q.astype(np.int32)],False,tuple(int(z) for z in hx(p)[3]),2)
    return im
NBG=nbg('020a12 04141e 08222e 0e3440 164c56 24686e 3e8a8a',4,150,250)
VES=[(x,y) for x,y in np.random.default_rng(3).uniform((40,70),(262,212),(60,2)) if ((x-150)/118)**2+((y-128)/76)**2<1]
def bead(im,x,y,r=4,g=.5):
    x,y=int(round(x)),int(round(y))
    if not(-8<x<W+8 and -8<y<H+8):return
    glow(im,x,y,6,g,(255,196,70));cv2.circle(im,(x,y),r+1,(60,26,6),-1);cv2.circle(im,(x,y),r,(240,160,30),-1);cv2.circle(im,(x-1,y-1),max(1,r-2),(255,222,100),-1);im[max(0,y-2):max(0,y-0),max(0,x-2):max(0,x)]=(255,252,224)
TOP,ACT=NM['top'],NM['act'];NR=len(TOP);ORDB=list(np.random.default_rng(8).permutation(NR));KEEP=set(ORDB[-6:])
def nmj(t,broken=lambda i:0.,shots=(),abk=None,flash_=0.):
    """broken(i) 0..1 ; shots: start times of a volley"""
    im=NBG.copy();gone=np.array([broken(i) for i in range(NR)]);a=NA.copy();rid=NM['rid']
    if gone.max()>0:g=np.append(gone,0.)[rid];k=TW<g;a[k]=NB_[k]
    m=~NM['sky'];im[m]=a[m]
    for j,(x,y) in enumerate(VES):
        x+=2*math.sin(t*1.3+j);y+=2*math.cos(t*1.1+j*2);X0,Y0=int(x),int(y);cv2.circle(im,(X0,Y0),7,(20,26,92),-1);cv2.circle(im,(X0,Y0),6,(150,190,250),1);cv2.circle(im,(X0,Y0),5,(44,58,150),-1)
        for p,q in((-2,0),(1,-2),(1,2)):im[Y0+q-1:Y0+q+1,X0+p-1:X0+p+1]=(255,206,84)
    for s in shots:
        q0=t-s
        if -.35<q0<0:       # the order runs down the nerve
            y=lp(-20,200,(q0+.35)/.35);k=NM['bou']&(np.abs(Y-y)<16)&(TW<.8);im[k]=np.clip(im[k]*.6+np.array([255,236,150])*.55,0,255).astype(np.uint8)
        if not 0<=q0<1.1:continue
        for i in range(NR):
            d=.02*((i*7)%9);q=(q0-d)/.40;ax,ay=ACT[(i*3)%len(ACT)];tx,ty=TOP[i]
            if q<0:continue
            if q<1:x=lp(ax,tx,q)+9*math.sin(q*math.pi)*(1 if i%2 else -1);y=lp(ay,ty,q*q*.5+q*.5);bead(im,x,y,4,.35)
            elif gone[i]<.5 and q<1.9:glow(im,tx,ty+6,13,.85*(1-(q-1)/.9),(150,255,220));bead(im,tx,ty,3,.2) if q<1.5 else None
            elif gone[i]>=.5 and q<2.1:e=q-1;x,y=tx+(22 if i%2 else -22)*e,ty-26*e+44*e*e;im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(200,140,50) if TW[int(y)%H,int(x)%W]>e*.8 else im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]
    if flash_>0:k=NM['mus']&(TW<flash_*(.5+.4*np.sin(Y*.13-t*16)));im[k]=np.clip(im[k]*1.15+np.array([60,40,16]),0,255).astype(np.uint8)
    if abk is not None:
        for n,i in enumerate(ORDB[:-6][:17]):
            q=cl((abk-n*.045)/.55);q=q*q*(3-2*q)
            if q<=0:continue
            r=np.random.default_rng(i);sx=-30 if n%2 else 330;tx,ty=TOP[i];x=lp(sx,tx,q)+6*math.sin(t*5+i)*(1-q);y=lp(r.uniform(150,330),ty-8,q)-24*math.sin(q*math.pi)+.8*math.sin(t*4+i);s=ABS[int(6+(1-q)*t*9+(i%3-1))%12];put(im,s['im'],s['m'],x,y,1.05)
    for i in range(12):x,y=int((i*41+t*8)%W),int((i*67-t*11)%H);im[y,x]=(150,220,220)
    return im
# ------------------------------------------------ one muscle, ten pulls
MBG=nbg('0c0820 140e30 1e1644 2c2160 3e3080 5644a2 7862c4',9,150,230)
def pulls(t):
    """(k, number of the pull)"""
    a,b=c['pull1']-.12,c['ten']+.02
    T0=[c['first']+.18]+list(np.linspace(c['pull1']+.62,c['weak']-.42,8))+[c['weak']-.12];n=0;k=0.
    for i,s in enumerate(T0):
        if t>=s:
            q=t-s;h=.20 if i else .72;d=.09 if 0<i<9 else .20;am=[1,.88,.77,.66,.56,.46,.37,.29,.21,.13][i];n=i+1;k=am*ss(q,0,d)*(1-ss(q,h,h+(.10 if i<9 else 9.)))if i<9 else am*ss(q,0,.2)*(.85+.15*math.sin(t*40))
    return k,max(1,n)
def musc(t):
    k,n=pulls(t);im=MBG.copy();d=MUS[int(round(cl(k)*11))];x0=246
    for i in range(6):y=lp(486,346,i/5) if 0 else int(470-i*26);im[y:y+2,x0:x0+(22 if i%5==0 else 12)]=(190,176,226)
    s=np.roll(np.roll(d['m'],9,0),8,1);im[s]=(im[s]*.5).astype(np.uint8);im[d['m']]=d['im'][d['m']];return im,k,n,d['by']
# ------------------------------------------------ lungs / bellows
LBG=nbg('04081c 081030 0e1c48 162c64 224486 3a68a8 6096c8',12,150,260)
def bel(t,b,plain=False,mixk=1.,sick=0.,hot=0.,tired=0.):
    im=LBG.copy();S=LUN if plain else BEL;d=S[int(round(cl(b)*(len(S)-1)))];a=d['im'];oy=0;a=a.copy()
    if sick>0:
        P=d['P'];nz=noise(H,W,5,4);w=d['lung']&(((P[...,0]+.075)/.05)**2+((P[...,1]-.40-.0)/.055)**2+.35*nz<sick*1.3);a[w]=np.clip(a[w]*np.array([.80,.86,.42])+np.array([44,44,0]),0,255).astype(np.uint8)
    if hot>0:k=d['dia']&(TW<.55*hot*(.6+.4*math.sin(t*7)));a[k]=np.clip(a[k]*1.1+np.array([70,50,20]),0,255).astype(np.uint8)
    if tired>0:g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.92,.74,.86]);k=d['dia']&(TW<tired);a[k]=g[k].astype(np.uint8)
    m=d['m'];s=np.roll(np.roll(m,10,0),8,1);im[s]=(im[s]*.5).astype(np.uint8)
    if not plain and mixk<1:
        d0=LUN[int(round(cl(b)*(len(LUN)-1)))];im[d0['m']]=d0['im'][d0['m']];m=m&(TW<mixk)
    im[m]=a[m];return im,d
def airflow(im,t,db,x=144,y0=30,y1=112,k=1.):
    """dots go down the pipe on the way in, up on the way out"""
    n=int(4+10*k)
    for i in range(n):
        q=(i/n+(t*1.6 if db>0 else -t*1.6))%1;y=lp(y0,y1,q);xx=x+(1-q)*26*math.sin(i*2.4)*(1.2-q);cv2.circle(im,(int(xx),int(y)),3,(20,50,90),-1);cv2.circle(im,(int(xx),int(y)),2,(150,220,255),-1)
# ------------------------------------------------ inside the finger: the light sees only oxygen
FBG=nbg('1c0410 30081a 4a0e24 6a1a30 8c2a3c ae4448 cc6a5c',21,150,260)
def finger(t,q):
    im=FBG.copy()
    for y0,y1,p in((0,96,'702c20 9c4a34 c0684a d88c68 eab08c'),(424,520,'702c20 9c4a34 c0684a d88c68 eab08c')):
        k=(Y>=y0)&(Y<y1);im[k]=ramp(np.clip(.5+.12*noise(H,W,5,y0)+.06*noise(H,W,1,3)-.2*(np.abs(Y-(y1 if y0==0 else y0))<8),0,.99),hx(p),.8)[k]
    im[94:98]=(60,16,20);im[422:426]=(60,16,20)
    # lamp above, eye below
    cv2.rectangle(im,(104,20),(196,70),INK,-1);cv2.rectangle(im,(107,23),(193,67),(66,92,190),-1);cv2.rectangle(im,(107,23),(193,29),(120,150,236),-1);cv2.ellipse(im,(150,70),(20,12),0,0,180,(255,90,80),-1);cv2.ellipse(im,(150,69),(12,7),0,0,180,(255,220,200),-1);cv2.rectangle(im,(104,446),(196,500),INK,-1);cv2.rectangle(im,(107,449),(193,497),(66,92,190),-1);cv2.ellipse(im,(150,448),(24,9),0,180,360,(30,200,130),-1);cv2.ellipse(im,(150,448),(24,9),0,180,360,(190,255,220),1)
    w=16+(Y-80)*.075;k=(Y>80)&(Y<442)&(np.abs(X-150)<w)&(TW<.42+.10*math.sin(t*9));im[k]=np.clip(im[k]*.62+np.array([255,70,64])*.55,0,255).astype(np.uint8)
    r=np.random.default_rng(6);L=[]
    for i in range(30):z=r.uniform(.7,1.2);L.append((z,(r.uniform(0,360)+t*(60+40*z))%370-35,r.uniform(120,402)+5*math.sin(t*2+i),i))
    for z,x,y,i in sorted(L):
        R=int(17*z);lit=abs(x-150)<16+(y-80)*.075;cv2.ellipse(im,(int(x)+2,int(y)+4),(R,int(R*.72)),12*math.sin(t+i),0,360,(50,6,18),-1);cv2.ellipse(im,(int(x),int(y)),(R,int(R*.72)),12*math.sin(t+i),0,360,(30,4,14),-1);cv2.ellipse(im,(int(x),int(y)),(R-1,int(R*.72)-1),12*math.sin(t+i),0,360,(236,64,58) if lit else (196,36,44),-1);cv2.ellipse(im,(int(x),int(y)),(int(R*.55),int(R*.34)),12*math.sin(t+i),0,360,(178,26,38),-1);cv2.ellipse(im,(int(x)-R//3,int(y)-R//3),(R//3,2),-20,0,360,(255,160,140),-1)
        for g in range(3):a=g*2.1+i+t*.6;mol(im,x+R*.62*math.cos(a),y+R*.42*math.sin(a),OX,4,a)
    return im
# ------------------------------------------------ oxygen falls late: two lines
def chart(t,t0):
    im=LBG.copy();v,_=view(im,150,260,1.11);x0,x1,y0,y1=22,250,100,336;box(v,x0-8,y0-8,x1+8,y1+10,(10,16,34),(90,110,170))
    for i in range(1,7):v[y0:y1,x0+i*33]=(22,32,58)
    for i in range(1,6):v[y0+i*40,x0:x1]=(22,32,58)
    q=ss(t,t0+.02,t0+1.25);n=int(lp(2,x1-x0,q));xs=np.arange(n);f=xs/(x1-x0)
    B=y0+66+140*(1-np.exp(-2.1*f))*1.0*np.minimum(1,f*1.6);O_=y0+26+0*f;k=f>.76;O_=O_+np.where(k,180*np.clip((f-.76)/.24,0,1)**1.7,0)
    for P_,col,w in((B,AM,4),(O_,GN,4)):
        p=np.stack([x0+xs,P_],1).round().astype(np.int32);cv2.polylines(v,[p+[1,3]],False,(4,6,14),w+2);cv2.polylines(v,[p],False,col,w);e=p[-1];cv2.circle(v,tuple(int(z) for z in e),6,INK,-1);cv2.circle(v,tuple(int(z) for z in e),4,(255,255,240),-1)
    txt(v,(x0+4,y0-6),'OXYGEN',VT(32),GN);txt(v,(x0+4,y1-34),'BREATH',VT(32),AM);return v
# ------------------------------------------------ three blows
HT=[1.,.80,.58]
def bars(v,t,T0,x=10,y=228,line=None,w=112,h=132):
    u=ss(t,T0[0]-.35,T0[0]-.15);
    if u<=0:return
    X0=int(lp(VW+4,x,u));
    if X0+w>VW-4:return
    box(v,X0,y,X0+w,y+h,(18,18,40),(150,130,230));b0=y+h-8;b1=y+34;txt(v,(X0+7,y+3),'AIR OUT',VT(32),(220,212,246));v[b0:b0+2,X0+6:X0+w-6]=(130,120,170)
    for i,s in enumerate(T0):
        q=ss(t,s,s+.34);xx=X0+9+i*34;v[b1:b0,xx:xx+27]=(36,32,64);hh=int((b0-b1)*HT[i]*q);col=(GN,AM,RDD)[i]
        if hh>1:v[b0-hh:b0,xx:xx+27]=col;v[b0-hh:b0-hh+3,xx:xx+27]=tuple(min(255,z+70) for z in col);v[b0-hh:b0,xx+24:xx+27]=tuple(int(z*.65) for z in col)
    return X0,b0,b1
# ------------------------------------------------ measuring glass for the limit
def tank(t,t0):
    """what he can blow out, against the mark"""
    im=MBG.copy();x0,x1,y0,y1=70,170,110,432;cv2.rectangle(im,(x0-6,y0-6),(x1+6,y1+6),INK,-1);cv2.rectangle(im,(x0-3,y0-3),(x1+3,y1+3),(170,190,230),-1);im[y0:y1,x0:x1]=(24,22,54)
    q=ss(t,t0+.10,t0+1.05);ym=268;top=int(lp(y0+34,ym+36,q)+1.5*math.sin(t*9));v=.62-.0045*(X-x0)+.05*noise(H,W,3,2)+.10*(np.abs(Y-top-6)<3);k=(Y>=top)&(Y<y1)&(X>=x0)&(X<x1);bad=top>ym;im[k]=ramp(np.clip(v,0,.99),hx('5a1220 8c1e2c c03a3c e8645a ffa088 ffd8c4') if bad else hx('0c3a5a 14608a 2a8ebc 58bcde 9ce2f2 e2fafc'),.8)[k]
    r=np.random.default_rng(3)
    for i in range(14):
        yy=y1-((r.uniform(0,300)+t*50)%max(20,y1-top-6));xx=r.uniform(x0+8,x1-8);cv2.circle(im,(int(xx),int(yy)),3,(230,246,255),1)
    im[y0:y1,x0+6:x0+10]=np.clip(im[y0:y1,x0+6:x0+10].astype(int)+46,0,255);
    for i in range(9):y=y0+18+i*36;im[y:y+2,x1-(26 if i%2 else 16):x1]=(206,216,240)
    for x in range(x0-22,x1+76,12):im[ym-2:ym+2,x:x+8]=(255,226,110)
    P=np.array([(x1+80,ym-12),(x1+80,ym+12),(x1+60,ym)],np.int32);cv2.fillPoly(im,[P],(255,226,110));cv2.polylines(im,[P],True,INK,2);return im,ym,top
def drop30(t,t0):
    im=MBG.copy();b0,b1=410,150;H1=b0-b1;q=ss(t,t0+.45,t0+1.05);h2=H1*lp(1,.60,q)
    for x,hh,p in((52,H1,'0c4a30 14784a 22a868 4cd890 a0f4c4 e6fff0'),(166,h2,'5a1220 8c1e2c c03a3c e8645a ffa088 ffd8c4')):
        y=int(b0-hh);cv2.rectangle(im,(x-3,y-3),(x+85,b0+3),INK,-1);k=(X>=x)&(X<x+82)&(Y>=y)&(Y<b0);im[k]=ramp(np.clip(.66-.005*(X-x)+.04*noise(H,W,3,5)+.2*(Y<y+4),0,.99),hx(p),.8)[k]
    y30=int(b0-H1*.70)
    for x in range(36,268,12):im[b1:b1+2,x:x+7]=(190,244,214);im[y30-2:y30+2,x:x+8]=(255,226,110)
    if q>.05:x=207;ya,yb=b1+6,int(b0-h2)-6;cv2.line(im,(x,ya),(x,max(ya,yb-8)),INK,9);cv2.line(im,(x,ya),(x,max(ya,yb-8)),(255,240,220),5);P=np.array([(x-12,yb-12),(x+12,yb-12),(x,yb+3)],np.int32);cv2.fillPoly(im,[P],(255,240,220));cv2.polylines(im,[P],True,INK,2)
    return im,b1,y30
def sign(im):
    T_=np.zeros((26,156,3),np.uint8);T_[:]=(44,60,150);T_[:2]=(110,130,220);txt(T_,(78,13),'INTENSIVE',VT(32),(255,255,255),'mm') if 0 else None;b=np.zeros((30,212,3),np.uint8);b[:]=(44,60,150);txt(b,(106,14),'INTENSIVE CARE',VT(32),(255,255,255),'mm');warp(im,b,ICU['sign'])
def icu(s,t):i=int(cl(s,0,.999)*12);im=ICU['F'][i].copy();sign(im);return im
CUT=['doc','what','ask','stop','mya','nerv','first','lids','now','clip','late','bel','meas','u20','down','ic2','chok','run','dont','fin']
S12=[('12 PALM',7),('STREET',6)]
def talk(t):return 1 if (t*5.2)%1<.55 else 0
def hookpic(t,t0,first):
    """man in bed, clip in front, his sentence snapping in half"""
    q=t-t0;sn=.52 if first else c['adr2']-t0+.18;op=(1 if talk(t) and q<sn else 0) if first else (0 if t<c['adr2']-.6 else 1 if t<c['adr2']+.18 and talk(t) else 0);im=midw(t,2 if q>sn+.1 else op);mx,my=MI['mouth'];sh=shake(q-sn,4)
    v,p=view(im,*[a+b for a,b in zip(keys(q,[(0,(150,262,1.16)),(sn,(152,264,1.20)),(2.4,(152,268,1.27))]),(*sh,0))]);tx,ty=p(mx,my);n=int(max(0,q-(0 if first else c['adr2']-.62-t0))/.045)+(6 if first else 0);on=first or t>c['adr2']-.62
    if on:bubble(v,t,96,92,150,60,(int(tx)+16,int(ty)-12),[('12 PALM',min(7,n)),('STREET',max(0,min(3,n-7)))],1. if first else ss(t,c['adr2']-.62,c['adr2']-.5)*(1-ss(t,DUR-.22,DUR-.05)),q-sn)
    return v
def frame(t):
    t=float(t)
    if t<c['doc']:                                         # 1 the hook
        v=hookpic(t,0.,True);u=1-ss(t,0,.22);lit=ss(t,.16,.32);fore(v,t,112+4*math.sin(t*1.7),lp(384,440,u)+2*math.sin(t*2.3),.80,lit);lb(v,t,.34,c['doc'],'97% OXYGEN','A LOVELY NUMBER',None,GRN,30)
    elif t<c['what']:                                      # 2 the call
        a=c['doc'];j=[0,1,2,1,3,1][int(t*8)%6];im=doctor(t,'ph',j,.45,(.05,0));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['what'],(156,236,1.34))]));lb(v,t,a+.02,c['what'],"SHE'S CALLING",'INTENSIVE CARE',None,RED,372)
        for i in range(3):
            q=(t*1.3+i/3)%1;R=int(14+50*q)
            if q<.8:cv2.ellipse(v,(228,122),(R,R),0,-72,20,INK,4);cv2.ellipse(v,(228,122),(R,R),0,-72,20,(255,240,200),2)
    elif t<c['ask']:                                       # 3 what did she notice
        a=c['what'];im=ward(t,0);v,p=view(im,*keys(t,[(a,(160,262,1.14)),(c['ask'],(166,218,1.42))]));lb(v,t,a+.02,c['ask'],'WHAT DID','SHE NOTICE?',None,GOLD,34)
    elif t<c['stop']:                                      # 4 she asks
        a=c['ask'];im=doctor(t,'li',1 if (t*6)%1<.5 and t<c['addr']+.4 else 0,.2,(-.10,0));v,p=view(im,*keys(t,[(a,(150,240,1.24)),(c['stop'],(146,236,1.38))]));lb(v,t,a+.02,c['stop'],"WHERE'S HOME?" if 0 else 'SHE ASKED FOR','HIS ADDRESS',None,BLU,372)
    elif t<c['mya']:                                       # 5 he runs out of air half way down the street
        a,s=c['stop'],c['half'];go=t<a+.95;m=.75*(.5+.5*math.sin(t*30)) if go else .35*(.5+.5*math.sin((t-a)*7));im=facec(t,dy=0 if go else 3*math.sin((t-a)*7),open=.72 if go else .50,mouth=round(m,1),brow=.4 if go else 1.,pain=0.,pale=.12);q=t-a
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(a+.95,(150,234,1.15)),(c['mya'],(150,252,1.26))]));n=int(q/.075);bubble(v,t,14,372,170,60,(126,338),[('12 PALM',min(7,n)),('STREET',max(0,min(3,n-7)))],ss(q,0,.14),t-(a+.95))
        if t>a+.95:
            for i in range(7):e=(t*1.5+i/7)%1;x,y=p(150+(i-3)*5,268);im_=(210,230,255);yy=int(y+46*e*(1 if 0 else -.2)+10);xx=int(x+(i-3)*16*e);v[yy:yy+2,xx:xx+2]=im_ if TV[yy%VH,xx%VW]>e else v[yy:yy+2,xx:xx+2]
        lb(v,t,c['air']-.35,c['half'],'HE STOPS','FOR AIR',None,RED,30);lb(v,t,c['half'],c['mya'],'HALFWAY DOWN','THE STREET',None,RED,30)
    elif t<c['nerv']:                                      # 6 the name, and in we go
        a=c['mya'];im=facec(t,open=.55,brow=.6,pale=.1);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(a+.75,(150,240,1.32)),(c['nerv'],(150,330,3.0))]));lb(v,t,a+.05,c['nerv'],'HE HAS','MYASTHENIA',None,VIO,34)
    elif t<c['first']:                                     # 7 the gap
        a,b,w=c['nerv'],c['anti'],c['wreck'];bk=lambda i:0. if i in KEEP else ss(t,w-.05+.03*ORDB.index(i),w+.35+.03*ORDB.index(i));S=[a+.45,c['musc']+.12];fl=max(0,1-abs(t-a-1.0)/.35)*.9 if t<b+.2 else 0
        im=nmj(t,bk,S,t-b if t>b else None,fl);v,p=view(im,*keys(t,[(a,(150,140,1.5)),(a+.5,(150,190,1.2)),(b,(150,262,1.12)),(w,(150,318,1.45)),(c['musc']-.05,(150,322,1.55)),(c['musc']+.3,(150,268,1.13)),(c['first'],(150,280,1.2))]))
        lb(v,t,a+.03,b,'THE NERVE STILL','GIVES THE ORDER',None,BLU,36);lb(v,t,b,w,'BUT HIS OWN','ANTIBODIES',None,VIO,36);lb(v,t,w,c['musc'],'WRECK THE PLACE','',None,VIO,36);lb(v,t,c['musc'],c['first'],'WHERE THE MUSCLE','HEARS IT',None,VIO,36)
    elif t<c['lids']:                                      # 8 ten pulls
        a=c['first'];im,k,n,by=musc(t);v,p=view(im,*keys(t,[(a,(150,266,1.02)),(c['ten'],(150,270,1.05)),(c['lids'],(150,274,1.08))]));box(v,188,150,262,214,(24,16,48),(180,150,250));txt(v,(225,164),'PULL',VT(32),(206,194,246),'mm');txt(v,(225,194),str(n),VT(48),(255,255,255) if n<7 else RDD,'mm')
        lb(v,t,a+.02,c['pull1']+.62,'THE FIRST PULL','IS STRONG',None,GRN,30);lb(v,t,c['ten'],c['lids'],'THE TENTH','IS WEAK',None,RED,30)
    elif t<c['now']:                                       # 9 eyelids first
        a=c['lids'];o=lp(.95,.34,ss(t,a+.15,a+1.0));im=facec(t,open=round(o,2),brow=.9*ss(t,a+.3,a+1.),pale=.05);v,p=view(im,*keys(t,[(a,(150,204,1.45)),(c['now'],(150,196,1.95))]));lb(v,t,a+.02,c['now'],'FIRST','HIS EYELIDS',None,GOLD,340)
    elif t<c['each']:                                      # 10 the infection, the breathing muscle
        a,b=c['now'],c['brm'];x=br(t);im,d=bel(t,x*.95,True,sick=ss(t,c['inf']-.35,c['inf']+.4),hot=ss(t,b,b+.2));airflow(im,t,math.sin(2*math.pi*(t-c['now'])*RATE),145,52,122)
        v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['inf'],(116,250,1.42)),(b,(150,270,1.18)),(c['each'],(150,280,1.24))]));lb(v,t,a+.02,b,'NOW A','CHEST INFECTION',None,GOLD);lb(v,t,b,c['each'],'THE MUSCLES','THAT BREATHE',p(150,d['dome'][1]) if t>b+.25 else None);gauges(v,t,b)
    elif t<c['clip']:                                      # 11 each breath smaller
        a=c['each'];x=br(t)*amp(t);im,d=bel(t,x,False,ss(t,a,a+.32));airflow(im,t,math.sin(2*math.pi*(t-c['now'])*RATE),145,50,118,amp(t));v,p=view(im,*keys(t,[(a,(150,268,1.10)),(c['clip'],(150,264,1.0))]));lb(v,t,a+.02,c['clip'],'EACH BREATH GETS','SMALLER',None,GOLD,386);gauges(v,t,0)
    elif t<c['late']:                                      # 12 what the clip sees
        a,b=c['clip'],c['only']-.05
        if t<b:im=BLUR.copy();v,_=view(im,150,260,lp(1.15,1.3,ss(t,a,b)));z=ss(t,a,b);fore(v,t,lp(110,90,z),lp(262,268,z),lp(1.0,1.34,z));lb(v,t,a+.02,b,'THE CLIP','',None,GRN)
        else:im=finger(t,0);v,_=view(im,150,262,lp(1.12,1.2,ss(t,b,c['late'])));lb(v,t,b,c['late'],'ONLY SEES','OXYGEN',None,GRN,340)
        gauges(v,t,0)
    elif t<c['bel']:
        v=chart(t,c['late']);lb(v,t,c['late']+.02,c['bel'],'OXYGEN','FALLS LATE',None,GRN,372);gauges(v,t,0)
    elif t<c['meas']:                                      # 13 bellows giving up, the light still green
        a,l=c['bel'],c['light'];x=br(t*1.25)*amp(t)*.9;im,d=bel(t,x,tired=.75);airflow(im,t,math.sin(2*math.pi*(t*1.25-c['now'])*RATE),145,50,118,.2);v,p=view(im,*keys(t,[(a,(150,264,1.0)),(l,(150,266,1.04)),(l+.3,(150,256,1.0))]))
        if t<l:lb(v,t,a+.02,l,'THE BELLOWS','ARE GIVING UP',None,RED,386)
        u=ss(t,l,l+.25)
        if u>0:fore(v,t,96,lp(560,352,u),.92);b=card(v,t-l-.05,'97%','ALL GOOD',100);cross(v,t-c['green']-.10,*b)
        gauges(v,t,0)
    elif t<c['u20']:                                       # 14 blow
        a,d,b,r=c['meas'],c['deep'],c['blow'],c['rep'];T0=[b+.05,r+.12,c['fall']+.25];k=.3*0
        k=1-ss(t,d,b-.05) if t<b else 0.
        for i,s in enumerate(T0):
            if t>=s:k=ss(t,s,s+.42)*(1-(ss(t,s+.44,(T0+[99])[i+1]-.02) if i<2 else 0))
        im=BLO['F'][int(round(cl(k)*6))].copy();motes(im,t);tx,ty=BLO['tip']
        for s in T0:
            q=t-s
            if 0<=q<.5:
                for i in range(18):e=q*2.4-i*.035;xx=tx-e*120;yy=ty+4+e*22*math.sin(i*2.4);(cv2.circle(im,(int(xx),int(yy)),3,(30,70,110),-1),cv2.circle(im,(int(xx),int(yy)),2,(224,246,255),-1)) if 0<e<1 and xx>2 else None
        v,p=view(im,*keys(t,[(a,(124,262,1.10)),(d,(122,258,1.12)),(c['u20'],(118,262,1.16))]));lb(v,t,a+.02,d,'MEASURE THE','BELLOWS',None,GOLD,386);lb(v,t,d,b,'DEEP BREATH IN','',None,BLU,392);lb(v,t,b,r,'BLOW IT ALL OUT','',None,BLU,392);lb(v,t,r,c['fall'],'REPEAT IT','',None,GOLD,392);lb(v,t,c['fall'],c['u20'],'LOOK FOR','THE FALL',None,RED,386);bars(v,t,T0,150,224);gauges(v,t,0)
    elif t<c['down']:                                      # 15 the limits
        a=c['u20'];im,ym,top=tank(t,a);v,p=view(im,*keys(t,[(a,(150,268,1.11)),(c['down'],(150,280,1.2))]));lb(v,t,a+.02,c['down'],'UNDER 20 ML','PER KILO',None,RED,96 if 0 else 386);gauges(v,t,0)
    elif t<c['ic2']:
        a=c['down'];im,b1,y30=drop30(t,a);v,p=view(im,*keys(t,[(a,(150,268,1.11)),(c['ic2'],(150,276,1.17))]));lb(v,t,a+.02,c['ic2'],'DOWN BY MORE','THAN 30%',None,RED,386);gauges(v,t,0)
    elif t<c['chok']:                                      # 16 through the doors
        a=c['ic2'];im=icu(.85*(t-a)/(c['chok']-a+.05),t);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['chok'],(150,216,1.42))]));lb(v,t,a+.02,c['chok'],'INTENSIVE CARE','',None,RED,392)
    elif t<c['run']:                                       # 17 saliva
        a=c['chok'];cg=[a+.12,a+.62];z=max([math.exp(-9*(t-s)) if t>=s else 0 for s in cg]);im=facec(t,dy=9*z,open=.30,mouth=round(.15+.75*z,1),pain=.15,brow=.9,pale=.15);sh=shake(min([t-s for s in cg if t>=s] or [-1]),4)
        for s in cg:
            q=t-s
            if 0<=q<.45:
                r=np.random.default_rng(int(s*10))
                for i in range(16):b_=r.uniform(-1.,1.);l=q*r.uniform(90,220);cv2.circle(im,(int(150+l*math.sin(b_)*1.1),int(302+l*.35*math.cos(b_)+200*q*q)),2,(214,238,250),-1)
        v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,242,1.22)),(c['run'],(150,252,1.4))]),(*sh,0))]);lb(v,t,a+.02,c['run'],'CHOKING ON','HIS SALIVA',None,RED,366);gauges(v,t,0)
    elif t<c['dont']:                                      # 18 out of air
        a,s=c['run'],c['mid'];im=ward(t,1 if talk(t) and t<s else 0);v,p=view(im,*keys(t,[(a,(140,240,1.35)),(c['dont'],(136,232,1.55))]));tx,ty=p(*WI['mouth']);n=int((t-a)/.055);bubble(v,t,18,100,160,60,(int(tx)-8,int(ty)-16),[('I CAN GO',min(8,n)),('HOME NOW',max(0,min(4,n-8)))],ss(t,a,a+.12),t-s);lb(v,t,a+.02,c['dont'],'OUT OF AIR','MID SENTENCE');gauges(v,t,0)
    elif t<c['fin']:                                       # 19 don't wait
        a=c['dont'];im=icu(.95*(t-a)/(c['fin']-a),t);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['fin'],(150,214,1.5))]));u=ss(t,a+.10,a+.35)-ss(t,c['fin']-1.0,c['fin']-.65)
        fore(v,t,lp(-150,88,u),330,.85) if u>0 else None;lb(v,t,a+.02,c['fin'],"DON'T WAIT FOR",'THE FINGER',None,RED,386);gauges(v,t,0)
    else:                                                  # 20 back to the bed: loop
        a=c['fin'];v=hookpic(t,a,False);e=ss(t,DUR-.30,DUR-.02);fore(v,t,112+4*math.sin(t*1.7),384+2*math.sin(t*2.3)+56*e,.80,1-.95*e);lb(v,t,a+.03,c['now2'],'97%','',None,GRN,30);lb(v,t,c['now2'],DUR-.05,'NOW ASK HIM','HIS ADDRESS',None,RED,30)
    return cuts(v,t,C,CUT)
def dz(t,a):return 14*((t-a)*1.1%1)
VIO=(130,80,210)
if __name__=='__main__':main('halfsentence',frame,DUR,sys.argv)
