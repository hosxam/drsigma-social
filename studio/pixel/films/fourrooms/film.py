"""Three rooms in her brain are flooded, the fourth is calm: so the pipe between is blocked. Her head opens like a dolls' house."""
import sys;sys.path[:0]=['/home/claude/px/vid/fullbox','/home/claude/px']
from kit import *
import kit;_b=kit._b
from facepe import paint
ME='/home/claude/px/vid/fourrooms/';A=ME+'a/';pk=lambda f:pickle.load(open(f,'rb'))
C,DUR=cues('fourrooms',dict(fourth=('the fourth is',0,-.07),where=('where would',0,-.08),she=('shes',0,-.10),vom=('and vomits',0,-.04),deep=('deep in',0,-.10),made=('made fresh',0,-.04),two=('it starts',0,-.08),drain=('it drains',0,-.05),pipe=('then through',0,-.08),into=('into the',0,-.04),out=('and from there',0,-.06),close=('now close',0,-.08),tap=('the tap',0,-.05),third=('the third',0,-.08),big=('then the two',0,-.06),push=('and they push',0,-.06),some=('someone',0,-.02),shr=('her brain is',0,-.03),but=('but shrinking',0,-.08),hers=('hers is',0,-.08),look=('so look',0,-.08),norm=('its normal',0,-.05),block=('so the block',0,-.06),inp=('in the pipe',0,-.03),name=('this is',0,-.08),hosp=('she needs',0,-.06),scan=('a scan',0,-.08),tube=('and often',0,-.08),lev=('to drain',0,-.05),four=('four rooms',0,-.08),quiet=('the quiet',0,-.05)),1.0)
c=C;LOOP=DUR-.62
D=pk(A+'win.pkl');X=pk(A+'x.pkl');SC=pk(A+'scan.pkl');BED,DAY=pk('/home/claude/px/vid/fullbox/a/bed.pkl'),pk('/home/claude/px/vid/fullbox/a/day.pkl')
BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];Xg,Yg=np.meshgrid(np.arange(W),np.arange(H));BL=(70,176,240);MINT=(86,214,170);AMB=(240,170,50)
CS=hx('02203e 05406e 0a669e 1490c8 2ab6e4 58d2f4 90eafc c0f6ff e8ffff');CM=hx('04302a 0a4c42 146c5c 22907a 3cb49a 66d2b8 98e8d2 c4f6e8 e8fff8')
def mint(a):
    o=a.copy()
    for p,q in zip(CS,CM):o[(a==p.astype(np.uint8)).all(-1)]=q
    return o
for n in D:
    for k in 'LR3p':
        z={}
        D[n]['r'][k]=[z.setdefault(id(r[0]),(r[0],r[1],r[2],mint(r[0]))) for r in D[n]['r'][k]]
# ------------------------------------------------ her head, its door, the wallpaper behind
def wall():
    p=hx('5a2a1c 7a3a24 9a4c2c b86238 d07c48 e49a62');v=.52+.05*noise(H,W,3,4)-.30*((Yg-190)/330.).clip(-1,1)**2-.10*(Xg/W);u=(Xg+20)%40-20;w=(Yg+(((Xg+20)//40)%2)*27)%54-27;r=np.hypot(u,np.minimum(w,0)*1.0);ar=(np.abs(r-13)<1.3)&(w<=0)|((np.abs(np.abs(u)-13)<1.3)&(w>0)&(w<17))|((np.abs(w-17)<1.3)&(np.abs(u)<14));v=v+.15*ar-.06*((np.abs(r)<12)&(w<=0)|((np.abs(u)<12)&(w>0)&(w<16)));return ramp(np.clip(v,0,.99),p,.9).astype(np.uint8)
WALL=wall()
def dusk(p,seed,g):return bgd(p,seed,g)
NB=dusk('14102a 1e1840 2c2458 3e3274 54468e',5,(150,250,150))
wd=D['win'];hd=wd['head'];HF=np.clip(paint(hd['im'],hd['P'],hd['face'],.75,.7,(.1,0),1.,0.,0.,0.,0.,.1),0,255).astype(np.uint8);HF2=np.clip(paint(hd['im'],hd['P'],hd['face'],.05,.7,(.1,0),1.,0.,0.,0.,0.,.1),0,255).astype(np.uint8)
WM=wd['cut'][0][1]&hd['m'];WM&=~(hd['face']&(hd['P'][...,1]<.785));WM=cv2.morphologyEx(WM.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0
RIM=(cv2.dilate(WM.astype(np.uint8),np.ones((5,5),np.uint8))>0)&~WM;RI2=WM&(cv2.erode(WM.astype(np.uint8),np.ones((3,3),np.uint8))==0)
_y,_x=np.where(WM);DX0,DX1=_x.min(),_x.max();DYC=int(_y.mean());WOOD=ramp(np.clip(.42+.10*np.sin(Yg*.55+noise(H,W,5,2)*1.4)+.05*noise(H,W,2,3),0,.99),hx('3a1c10 5a2e18 7c4424 a06034 c08048'),.8).astype(np.uint8)
def door(im,a,hf):
    """the side of her head swings out on its hinge at the back; a in degrees"""
    if a<=0:m=WM;im[m]=hf[m];e=RI2;im[e]=(im[e]*.6).astype(np.uint8);return
    co,si=math.cos(math.radians(a)),math.sin(math.radians(a));w=DX1-DX0
    if abs(co)<.03:im[DYC-70:DYC+70,DX1-1:DX1+3]=(214,150,90);return
    u=(DX1-Xg)/co;s=1+.30*si*np.clip(u/w,0,1);sy=DYC+(Yg-DYC)/s;sx=DX1-u;ok=(u>=0)&(sx>=DX0-2);sxi=np.clip(np.round(sx),0,W-1).astype(int);syi=np.clip(np.round(sy),0,H-1).astype(int);m=ok&WM[syi,sxi]
    q=cv2.dilate(m.astype(np.uint8),np.ones((3,5),np.uint8))>0;im[q]=(34,14,12)
    if co>0:im[m]=np.clip(hf[syi,sxi][m]*(.62+.38*co),0,255).astype(np.uint8)
    else:
        e=m&~(cv2.erode(m.astype(np.uint8),np.ones((9,5),np.uint8))>0);im[m]=WOOD[syi,sxi][m];im[e]=(226,204,160)
LK=lambda a:cv2.addWeighted
def rooms(im,V,i3,il,fl=(1,1,1,1),dark=0.,near=1.,blue=(0,0,0),t=0.,back=None):
    """draw the rooms from far to near. blue: how flooded each looks (L/R, third, pipe); near<1 fades the near one so the pipe shows behind it"""
    r=V['r']
    for k in('L','4','p','3','R'):
        a,m=r[k][il if k in'LR' else i3 if k!='4' else 0][:2]
        if k!='4':
            q=blue[0 if k in 'LR' else 1 if k=='3' else 2];b=a;g=r[k][il if k in'LR' else i3][3];a=b if q>=1 else g if q<=0 else np.where((BB<q)[...,None],b,g)
            if k=='p' and i3>0:a=np.where((r[k][i3][2]<mid[1]-.0006)[...,None],g,a)
        if k=='R' and near<1:
            e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0);im[m]=(im[m]*(1-near)+a[m]*near).astype(np.uint8);im[e]=(150,232,250) if blue[0]>.5 else (150,240,214);continue
        im[m]=a[m]
def pj(K,P):q=(np.asarray(P,float)-K['c'])@K['R'].T;return np.stack([q[...,0]*K['s']+150,260-q[...,1]*K['s']],-1)
AQ=X['AQ'];mid=AQ[5]
def spl(p,n=120):
    from scipy.interpolate import splprep,splev
    k,_=splprep(np.array(p,float).T,s=0,k=3);return np.stack(splev(np.linspace(0,1,n),k),1)
SG=lambda s:spl([(s*.021,.836,-.030),(s*.018,.848,-.015),(s*.010,.850,.006),(s*.008,.845,.020),(s*.004,.836,.016),(0,.830,.010),(0,.827,.0),(0,.824,-.006)])
PTH={'L':SG(-1),'R':SG(1),'H':spl([(.033,.812,.012),(.032,.814,-.006),(.028,.822,-.025),(.020,.838,-.028)],60),'p':np.concatenate([spl([(0,.827,.004)]+[tuple(q) for q in AQ[::-1]],60),spl([tuple(AQ[0]),(-.001,.793,-.018),(-.001,.782,-.017),(-.001,.770,-.012)],50)])}
PTH['o']=spl([(-.001,.774,-.014),(-.002,.763,-.018),(-.003,.760,-.030)]+[tuple(q) for q in X['rim'][::3]],160)
def flow(im,K,ks,t,v=.35,n=9,col=(240,255,255),k1=1.,r=1):
    for j,k in enumerate(ks):
        P=pj(K,PTH[k])
        for i in range(n):
            u=((i+.5*(j%2))/n+t*v)%1
            if u>k1:continue
            x,y=P[int(u*(len(P)-1))];x,y=int(x),int(y)
            if 2<=x<W-3 and 2<=y<H-3:cv2.circle(im,(x,y),r+1,(10,60,96),-1);cv2.circle(im,(x,y),r,col,-1)
def bubbles(im,V,i3,il,t,n=22,ks='LR3',sp=9.):
    for k in ks:
        m=V['r'][k][il if k in'LR' else i3][1];ys,xs=np.where(m)
        if len(ys)<30:continue
        g=np.random.default_rng(ord(k));
        for i in range(n if k!='3' else n//3):
            j=int(g.integers(len(ys)));x=xs[j]+2*math.sin(t*3+i);y=ys[j]-((t*sp*(1+g.random())+g.random()*40)%26);x,y=int(x),int(y)
            if 1<y<H-2 and 1<x<W-2 and m[y,x] and m[y-2,x]:im[y,x]=(255,255,255);im[y-1,x]=(220,250,255);im[y,x-1]=(200,246,255)
def house(t,a,i3=1,il=0,blue=(0,0,0),near=1.,bub=False,fl=None,shut=False):
    im=WALL.copy();e=cv2.dilate(hd['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=(26,10,18);hf=HF2 if (t*.31)%1>.965 else HF;im[hd['m']]=hf[hd['m']]
    if a>0:
        ct,m=wd['cut'][max(i3,il)] ;b=im.copy();b[WM]=ct[WM];rooms(b,wd,i3,il,near=near,blue=blue)
        if bub:bubbles(b,wd,i3,il,t)
        if fl:flow(b,wd['K'],fl,t)
        im[WM]=b[WM];im[RIM]=(20,72,64);s=WM&~np.roll(WM,(3,3),(0,1));im[s]=(im[s]*.45).astype(np.uint8)
    door(im,a,hf);return im
def close(t,i3,il,blue,near=.45,cut=None,bub=0):
    V=D['near'];im=NB.copy();a,m=V['cut'][max(i3,il) if cut is None else cut];im[m]=a[m];rooms(im,V,i3,il,near=near,blue=blue)
    if bub:bubbles(im,V,i3,il,t,30)
    return im
fr=D['front'];_g=fr['head'];_l=(_g['im']@np.array([.3,.59,.11]))/255.;_n=_g['m']&~(cv2.erode(_g['m'].astype(np.uint8),np.ones((3,3)))>0);SIL=ramp(np.clip(.10+.34*np.where(_g['face'],.22,_l),0,.99),hx('120e28 1c1640 2a2258 3c3274 544892 7466ae'),.9).astype(np.uint8);SIL[_n]=(168,150,232)
def front(t,i3,il,blue,cut=None,bub=0,shr=False,wob=0.,near=1.):
    im=NB.copy();im[_g['m']]=SIL[_g['m']]
    if shr:a,m,gap=X['shr'];im[m]=a[m];im[gap]=CM[np.clip(np.floor(3.3+1.2*BB+.8*np.sin(Yg*.2+Xg*.13+t*3)),0,8).astype(int)][gap]
    else:a,m=fr['cut'][max(i3,il) if cut is None else cut];im[m]=a[m]
    rooms(im,fr,i3,il,blue=blue,near=near)
    if bub:bubbles(im,fr,i3,il,t,26)
    return im
# ------------------------------------------------ on-screen instruments
def lamps(v,t,t0,L,x=14,y=26,pul=None):
    """four windows of a little house: L = how flooded left, right, third, fourth"""
    u=ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-90,y,u));o=(26,14,24);P=lambda q,cc:cv2.fillPoly(v,[np.array(q,np.int32)],cc)
    P([(x-6,y+24),(x+33,y-3),(x+72,y+24)],o);P([(x-1,y+22),(x+33,y),(x+67,y+22)],(196,84,56));cv2.rectangle(v,(x,y+22),(x+66,y+92),o,-1);cv2.rectangle(v,(x+2,y+24),(x+64,y+90),(238,214,172),-1)
    for i,(a,b,w,h) in enumerate(((7,28,23,19),(36,28,23,19),(22,50,22,17),(24,73,18,15))):
        a+=x;b+=y;q=cl(L[i]);cv2.rectangle(v,(a-1,b-1),(a+w,b+h),o,-1);v[b:b+h,a:a+w]=(60,150,122) if i==3 else (52,104,100);v[b:b+2,a:a+w]=(130,226,190);n=int(round(h*q))
        if n>0:
            yy=b+h-n;v[yy:b+h,a:a+w]=(44,150,232);v[yy:yy+2,a:a+w]=(214,248,255)
            for j in range(3):
                bx,by=a+3+(j*7+int(t*3))%max(1,w-5),b+h-2-int((t*14+j*6)%max(2,n))
                if by>yy+1:v[by,bx]=(230,250,255)
        if pul==i and (t*1.4)%1<.62:cv2.rectangle(v,(a-3,b-3),(a+w+2,b+h+2),(255,236,120),2)
def dial(v,t,t0,k,x=216,y=66):
    """a plumber's pressure gauge"""
    u=ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-50,y,u));k=cl(k+.012*math.sin(t*17)*(k>.5));cv2.circle(v,(x+2,y+3),35,(8,6,12),-1);cv2.circle(v,(x,y),35,(26,14,20),-1);cv2.circle(v,(x,y),33,(198,140,66),-1);cv2.circle(v,(x,y),29,(26,14,20),-1);cv2.circle(v,(x,y),28,(246,240,224),-1)
    for a,b,cc in((150,250,(70,180,130)),(250,320,(240,178,60)),(320,390,(222,54,60))):cv2.ellipse(v,(x,y),(23,23),0,a,b,cc,5)
    a=math.radians(155+230*k);cv2.line(v,(x,y),(int(x+22*math.cos(a)),int(y+22*math.sin(a))),(24,16,28),3);cv2.circle(v,(x,y),4,(24,16,28),-1)
    x-=2;w=94;v[y+36:y+56,x-w//2:x+w//2]=(26,14,20);txt(v,(x,y+46),'PRESSURE',VT(16) if 0 else VT(32),(255,226,170) if k<.7 else (255,120,104),'mm') if 0 else txt(v,(x+1,y+46),'PRESSURE',VT(32),(255,226,170) if k<.7 else (255,140,120),'mm')
TO,TM=X['torch']
def beam(v,sx,sy,tx,ty,r=34,dim=.34,on=1.):
    """dark everywhere but the torch light; the torch lies at the screen's edge and points where we look"""
    if on<=0:return
    yy,xx=np.mgrid[0:VH,0:VW];d=np.array([tx-sx,ty-sy],float);L=np.hypot(*d);d/=L;a=(xx-sx)*d[0]+(yy-sy)*d[1];b=np.abs(-(xx-sx)*d[1]+(yy-sy)*d[0]);cone=(a>0)&(a<L)&(b<10+(r-10)*a/L);sp=np.hypot(xx-tx,yy-ty);B=BB[:VH,:VW]
    lit=(sp<r+3*(B-.5));g=np.full((VH,VW),1-(1-dim)*on);g[cone]=1-(1-dim-.20)*on;g[(sp<r+9+5*(B-.5))]=1-.22*on;g[lit]=1.
    v[:]=np.clip(v*g[...,None]+(lit[...,None]*np.array([26,22,6])+(cone&~lit)[...,None]*np.array([24,19,6]))*on,0,255).astype(np.uint8)
    an=-math.degrees(math.atan2(d[1],d[0]));put_(v,TO,TM,sx-d[0]*46,sy-d[1]*46,.95,an)
def put_(v,a,m,x,y,sc,rot):
    h,w=m.shape;M_=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M_[0,2]+=x-w/2;M_[1,2]+=y-h/2;aa=cv2.warpAffine(a,M_,(VW,VH),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),M_,(VW,VH),flags=0)>0;v[mm]=aa[mm]
def ring(v,x,y,r,t,t0,col=(255,232,110)):
    q=ss(t,t0,t0+.22)
    if q>0:rr=int(lp(r*2.2,r,q)+1.5*math.sin(t*7));cv2.circle(v,(int(x),int(y)),rr,(24,12,20),5);cv2.circle(v,(int(x),int(y)),rr,col,2)
def arrow(v,x,y,dx,dy,col=(255,214,96),s=1.):
    n=math.hypot(dx,dy);dx,dy=dx/n,dy/n;f=lambda a,b:(int(x+dx*a*s-dy*b*s),int(y+dy*a*s+dx*b*s));p=np.array([f(13,0),f(2,9),f(2,4),f(-11,4),f(-11,-4),f(2,-4),f(2,-9)],np.int32);cv2.polylines(v,[p],True,(26,12,20),4);cv2.fillPoly(v,[p],col)
def pinch(v,q,t,k,s=1.):
    """two brass jaws of a clamp close on the pipe"""
    x,y=q;g=lp(26,7,k)*s
    for d in(-1,1):
        p=np.array([(x+d*g,y),(x+d*(g+9*s),y-7*s),(x+d*(g+26*s),y-7*s),(x+d*(g+26*s),y+7*s),(x+d*(g+9*s),y+7*s)],np.int32);cv2.polylines(v,[p],True,(26,12,20),4);cv2.fillPoly(v,[p],(226,60,62));cv2.line(v,(int(x+d*(g+10*s)),int(y-5*s)),(int(x+d*(g+24*s)),int(y-5*s)),(255,150,130),2)
def splash(im,t,t0,x,y,n=46):
    q=t-t0
    if not 0<q<.9:return
    g=np.random.default_rng(7)
    for i in range(n):
        a=g.uniform(-2.9,-.25);s=g.uniform(90,250);px,py=x+math.cos(a)*s*q,y+math.sin(a)*s*q+300*q*q;r=int(g.integers(1,4));cc=((70,190,240),(150,232,252),(236,254,255))[i%3]
        if 3<px<W-4 and 3<py<H-4:cv2.circle(im,(int(px),int(py)),r+1,(8,50,90),-1);cv2.circle(im,(int(px),int(py)),r,cc,-1)
# ------------------------------------------------ the bedroom at dawn, recoloured
def recol(q,mix):
    im=np.clip(q['n']*mix[0]+q['d']*mix[1]+q['m']*mix[2],0,255).astype(np.uint8);h=cv2.cvtColor(im,cv2.COLOR_RGB2HSV);u,s,l=h[...,0].astype(int),h[...,1],h[...,2];her=q['her']
    hm=cv2.cvtColor(np.clip(q['m'],0,255).astype(np.uint8),cv2.COLOR_RGB2HSV);k=her&(hm[...,0]>=14)&(hm[...,0]<=40)&(hm[...,1]>60);k=cv2.medianBlur(k.astype(np.uint8),3)>0;u2=u.copy();s2=s.copy()
    r=~her&(u>=78)&(u<=128)&(s>50);u2[r]=(u[r]-78)//4+8;s2[r]=np.minimum(s[r],165);g=~her&(u>=40)&(u<78)&(s>50);u2[g]=20
    o=cv2.cvtColor(np.stack([u2.astype(np.uint8),s2,l],-1),cv2.COLOR_HSV2RGB);ly=(im@np.array([.3,.59,.11]))/255.;o[k]=ramp(np.clip(ly*1.5+.06,0,.99),hx('0a2622 103c36 185650 22746a 329488 4eb2a4 74ccbc 9ee2d2'),.9)[k];k=q['sky'];sk=np.clip(1-(Yg/150.),0,1);S=ramp(np.clip(.95-.75*sk+.04*noise(H,W,9,4),0,.99),hx('3a3a78 6a4e92 a8649a e08a8e fab482 ffdc9c'),.9);o[k]=S[k];return o
def glow(v,t,x,y):
    for j in range(3):
        q=(t*1.3+j/3)%1;r=int(20+92*q);cv2.ellipse(v,(int(x),int(y)),(r,int(r*.7)),0,195,345,(255,96,84) if j%2 else (255,214,120),3 if q<.5 else 2)
HOLD=[recol(q,(.7,.65,.25)) for q in BED['close']];SICK=[recol(q,(.4,.5,.55)) for q in DAY['sick']]
def dust(im,t):
    g=np.random.default_rng(6)
    for i in range(26):
        x=(g.uniform(0,W)+t*g.uniform(2,8))%W;y=(g.uniform(0,H)-t*g.uniform(3,9))%H
        if math.sin(t*2+i)>0:im[int(y),int(x)]=np.minimum(255,im[int(y),int(x)]*.5+np.array((255,214,170))*.5)
    return im
# scanner hall
def _hall():
    v=.55-.0006*Yg+.03*noise(H,W,3,8)+.18*np.exp(-((Xg-70)**2+(Yg-90)**2)/9000);im=ramp(np.clip(v,0,.99),hx('4a2c30 6e4240 945c50 b87c66 d8a084 f0c4a4'),.9);g=(Xg%34<1)|(Yg%34<1);im[g&(Yg<372)]=im[g&(Yg<372)]*.8;f=Yg>=372;w=ramp(np.clip(.55-.002*(Yg-372)+.06*np.sin(Yg*.9)*(Yg%9<2)+.04*noise(H,W,2,5),0,.99),hx('241c34 362a4a 4c3c62 66527c 846e98'),.9);im[f]=w[f];im[370:373]=(40,22,34);return im.astype(np.uint8)
HALL=_hall()
def scanner(t,k):
    im=HALL.copy();d=SC[int(round(cl(k)*(len(SC)-1)))];cv2.ellipse(im,(170,452),(150,22),0,0,360,(30,22,44),-1);m=d['m'];im[m]=d['im'][m];return im
RINGC=(225,215);RINGR=(66,88)
# ------------------------------------------------ the drain tube, front view (image left = her right)
_k=fr['K'];TUBE=np.concatenate([pj(_k,[(-.011,.847,.02),(-.024,.872,.02),(-.036,.898,.02)]),np.array([[84,150],[62,176],[50,214],[48,262],[56,310],[70,352],[82,400],[88,460],[90,519]],float)])
from scipy.interpolate import splprep,splev
_s,_=splprep(TUBE.T,s=0,k=3);TUBE=np.stack(splev(np.linspace(0,1,160),_s),1)
def tube(im,t,k):
    n=int(len(TUBE)*k)
    if n<3:return
    p=np.round(TUBE[:n]).astype(np.int32)
    for w,cc in((9,(26,14,30)),(7,(236,240,246)),(3,(70,176,236))):cv2.polylines(im,[p],False,cc,w)
    for i in range(24):
        j=int(((i/24+t*.45)%1)*(n-1));x,y=p[j];cv2.circle(im,(int(x),int(y)),1,(240,255,255),-1)
def st3(t,a,b):return int(round(lp(1,5,ss(t,a,b))))
def stl(t,a,b):return int(round(lp(5,12,ss(t,a,b))))
FL=(1,1,1);NM=(0,0,0)
def L_(v,t,a,b,s1,s2,ptr=None,col=RED,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.04,s1,s2,ptr,col,y)
P4=pj(D['near']['K'],(-.001,.788,-.018));PP=pj(D['near']['K'],mid);P4w=pj(wd['K'],(-.001,.788,-.018));PPw=pj(wd['K'],mid)
def frame(t):
    if t<c['fourth']:                                            # the door flies open, three rooms burst full
        a=112*ss(t,.0,.34)**.8;k=ss(t,.26,.95);i3=int(round(lp(0,5,cl(k*2))));il=int(round(lp(5,12,cl(k*1.4-.3))));im=house(t,a,i3,il if il>5 else i3,FL if t>.3 else NM,bub=t>.4);splash(im,t,.30,*pj(wd['K'],(0,.846,.0)));dx,dy=shake(t-.33,6)
        v,p=view(im,*[q+w for q,w in zip(keys(t,[(0,(150,250,1.12)),(.5,(150,246,1.16)),(c['fourth'],(146,226,1.42))]),(dx,dy,0))]);q=[cl((t-.42-j*.14)/.3) for j in range(3)];lamps(v,t,.22,q+[0]);L_(v,t,.45,'fourth','THREE ROOMS','ARE FLOODED',None,BL)
    elif t<c['where']:
        a=c['fourth'];im=close(t,5,12,FL,.80,bub=1);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.7,(166,322,1.72)),(c['where'],(166,326,1.84))]));x,y=p(*P4);ring(v,x,y,46,t,a+.35);lamps(v,t,-9,[1,1,1,0],pul=3);L_(v,t,'fourth','where','THE FOURTH','IS NORMAL',None,MINT)
    elif t<c['she']:
        a=c['where'];im=house(t,112,5,12,FL,bub=True);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['she'],(150,240,1.24))]));q=(t-a)/(c['she']-a);tx,ty=p(*pj(wd['K'],(0,.836,.02)));ux,uy=p(*pj(wd['K'],(0,.842,-.04)));k=.5+.5*math.sin(q*8.5-1.2);beam(v,236,420,lp(tx,ux,k),lp(ty,uy,k)-14*math.sin(q*5),36,.42,ss(t,a+.05,a+.25));lamps(v,t,-9,[1,1,1,0]);L_(v,t,'where','she','WHERE WOULD YOU','SEND THE PLUMBER?',None,AMB)
    elif t<c['deep']:
        if t<c['vom']:
            a=c['she'];im=dust(HOLD[int(round(1+math.sin(t*8)))].copy(),t);v,p=view(im,*keys(t,[(a,(150,264,1.12)),(c['vom'],(146,250,1.34))]));glow(v,t,*p(142,230));L_(v,t,'she',6.42,"SHE'S 26",'',None,AMB);L_(v,t,6.46,'vom','SHE WAKES','WITH A HEADACHE')
        else:
            a=c['vom'];q=t-a;i=[0,1,2,1,3,1,2,3][int(q*8)%8] if q>.1 else 0;dx,dy=shake(q%.6,2.5);v,p=view(dust(SICK[i].copy(),t),*[x+y for x,y in zip(keys(t,[(a,(140,246,1.14)),(c['deep'],(130,232,1.34))]),(dx,dy,0))]);L_(v,t,'vom','deep','SHE VOMITS','BEFORE BREAKFAST')
    elif t<c['two']:                                             # in every brain: calm clear water
        a=c['deep'];o=112*ss(t,a+.05,a+.6);m=c['made']
        if t<m:im=house(t,o,0,0,NM,fl=('L','R','p') if t>a+.6 else None);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(m,(150,226,1.5))]));L_(v,t,'deep','made','IN EVERY BRAIN','CLEAR WATER',None,MINT)
        else:
            im=close(t,0,0,NM,.85);P=[pj(D['near']['K'],q) for q in((.020,.842,-.026),(.016,.850,-.008),(.008,.829,.006),(.030,.818,-.014))]
            for j,(x,y) in enumerate(P):
                for i in range(5):
                    q=(t*1.1+i/5+j*.13)%1;b=i*1.26+j;_b(im,x+math.cos(b)*(3+15*q),y+math.sin(b)*(2+9*q)+10*q*q,int(round(lp(4,1,q))),hx('0a5a4a 2a9a80 70d8bc c8fff0 ffffff'),(6,50,44))
            v,p=view(im,*keys(t,[(m,(150,236,1.35)),(c['two'],(156,220,1.75))]));L_(v,t,'made','two','MADE FRESH','ALL DAY',None,MINT)
    elif t<c['pipe']:                                            # from the front: left and right, then the middle
        a=c['two'];d=c['drain'];im=front(t,0,0,NM);flow(im,_k,('L','R'),t,.30,10,k1=.62 if t<d else 1.);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(d,(150,212,1.62)),(c['pipe'],(150,232,2.1))]))
        if t<d:
            for s,t1,n in((-1,13.86,'LEFT'),(1,14.24,'RIGHT')):       # her left is on our right
                x,y=p(*pj(_k,(-s*.013,.846,.02)));ring(v,x,y,26,t,12.95 if s<0 else 13.1)
                if t>t1:X0=int(cl(x-s*46,44,VW-44));Y0=max(150,y-52);w=26 if n=='LEFT' else 30;v[Y0-12:Y0+13,X0-w-4:X0+w+4]=(24,14,28);v[Y0-10:Y0+11,X0-w-2:X0+w+2]=CREAM[Y0-10:Y0+11,X0-w-2:X0+w+2];txt(v,(X0,Y0),n,VT(32),(24,16,30),'mm')
        else:x,y=p(*pj(_k,(0,.828,.01)));ring(v,x,y,24,t,d+.45)
        lamps(v,t,a+.1,[0,0,0,0],pul=(0 if (t*2)%1<.5 else 1) if t<d else 2);L_(v,t,'two','drain','IT STARTS IN','TWO BIG ROOMS',None,MINT);L_(v,t,'drain','pipe','THEN A THIRD','IN THE MIDDLE',None,MINT)
    elif t<c['close']:                                           # the thin pipe, the fourth at the back, and out
        a=c['pipe'];b=c['into'];o=c['out']
        if t<o:
            im=close(t,0,0,NM,.30);flow(im,D['near']['K'],('p',),t,.42,12,r=2);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(a+.7,(166,276,2.1)),(b,(166,282,2.2)),(b+.6,(170,322,1.9)),(o,(170,322,2.0))]))
            if t<b:x,y=p(*PP);ring(v,x,y,24,t,a+.45)
            else:x,y=p(*P4);ring(v,x,y,52,t,b+.25)
            lamps(v,t,-9,[0]*4,pul=3 if t>b else None);L_(v,t,'pipe','into','ONE THIN PIPE','',None,MINT);L_(v,t,'into','out','INTO THE FOURTH','AT THE BACK',None,MINT)
        else:
            im=house(t,112,0,0,NM,near=.6);flow(im,wd['K'],('p',),t,.5,8);b_=im.copy();flow(b_,wd['K'],('o',),t,.45,22,k1=ss(t,o,o+.9),r=2);im[WM]=b_[WM];v,p=view(im,*keys(t,[(o,(152,240,1.5)),(c['close'],(152,232,1.62))]));L_(v,t,'out','close','AND FROM THERE','OUT',None,MINT)
    elif t<c['third']:                                           # shut
        a=c['close'];k=ss(t,a+.55,a+.95);im=close(t,1 if k>.6 else 0,1 if k>.6 else 0,(0,0,k),.30);n=D['near']['K'];flow(im,n,('p',),t if k<1 else t,.42,12,r=2,k1=1 if k<.5 else .30);dx,dy=shake(t-a-.95,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(166,280,1.7)),(a+.8,(168,272,2.3)),(c['third'],(166,262,2.0))]),(dx,dy,0))]);x,y=p(*PP);pinch(v,(x,y),t,k,1.2)
        if t>c['tap']:
            for i in range(9):
                q=((t-c['tap'])*1.3+i/9)%1;x,y=p(*(pj(n,(.010,.846,.004))+np.array([8*math.sin(i*2.1),0])));cv2.circle(v,(int(x+12*math.sin(i*1.7)),int(y+q*70)),3,(8,60,90),-1);cv2.circle(v,(int(x+12*math.sin(i*1.7)),int(y+q*70)),2,(190,246,255),-1)
        lamps(v,t,-9,[0]*4);dial(v,t,a+.2,.10);L_(v,t,'close','tap','CLOSE THE PIPE','');L_(v,t,'tap','third',"THE TAP DOESN'T",'STOP',None,BL)
    elif t<c['big']:
        a=c['third'];i=st3(t,a+.1,c['big']-.15);k=ss(t,a,a+.8);im=close(t,i,i,(0,k,1),.24,bub=1);v,p=view(im,*keys(t,[(a,(158,254,1.7)),(c['big'],(150,250,1.9))]));x,y=p(*PP);pinch(v,(x,y),t,1,1.);x,y=p(*pj(D['near']['K'],(0,.826,.006)));ring(v,x,y,62,t,a+.2,(120,220,255));lamps(v,t,-9,[0,0,k,0],pul=2);dial(v,t,-9,lp(.10,.34,k));L_(v,t,'third','big','THE THIRD ROOM','SWELLS',None,BL)
    elif t<c['some']:                                            # from the front: the two big ones, and the push
        a=c['big'];b=c['push'];i=stl(t,a+.1,b+.35);k=ss(t,a,a+.7);im=front(t,5,i,(k,1,1),bub=1);dx=1.2*math.sin(t*38)*ss(t,b,b+.4);v,p=view(im,*keys(t,[(a,(150,244,1.3)),(b,(150+dx,232,1.42)),(c['some'],(150+dx,228,1.5))]))
        if t>b:
            for j,an in enumerate((200,232,308,340)):
                q=((t-b)*1.5+j*.07)%1;r=lp(46,62,q);x,y=p(150,222);an=math.radians(an);arrow(v,x+math.cos(an)*r*1.45,y+math.sin(an)*r*1.25,math.cos(an),math.sin(an),s=1.05)
        x,y=p(*pj(_k,(0,.785,0)));lamps(v,t,-9,[k,k,1,0],pul=3 if t>b else (0 if (t*2)%1<.5 else 1));dial(v,t,-9,lp(.34,.80,ss(t,a,c['some'])));L_(v,t,'big','push','THEN THE TWO','BIG ONES',None,BL);L_(v,t,'push','some','THEY PUSH ON','THE BRAIN')
    elif t<c['look']:                                            # the tempting wrong answer
        a=c['some'];b=c['but'];h=c['hers']
        if t<b:
            im=front(t,5,12,FL,bub=1);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(150,236,1.3))]));L_(v,t,'some',c['shr'],'BIG ROOMS, SO','SOMEONE SAYS',None,AMB);dial(v,t,-9,.80);lamps(v,t,-9,[1,1,1,0])
            if t>c['shr']:card(v,t-c['shr'],'HER BRAIN','IS SHRINKING',330)
        elif t<h:
            im=front(t,3,9,NM,shr=True);v,p=view(im,*keys(t,[(b,(150,240,1.2)),(h,(150,232,1.34))]));lamps(v,t,-9,[0]*4) if 0 else None;dial(v,t,-9,lp(.8,.10,ss(t,b,b+.35)));L_(v,t,b+.0,'hers','SHRINKING ADDS','NO PRESSURE',None,MINT)
        else:
            im=front(t,5,12,FL,bub=1);j=1.4*math.sin(t*40);v,p=view(im,*keys(t,[(h,(150+j,240,1.24)),(c['look'],(150+j,226,1.5))]));dial(v,t,-9,lp(.12,.97,ss(t,h,h+.75)));lamps(v,t,-9,[1,1,1,0]);cross(v,t-h-.12,*card(v,9,'HER BRAIN','IS SHRINKING',330));edge(v,(200,30,44)) if (t-h)>.45 else None
    elif t<c['name']:                                            # torch on the calm room, then up to the pipe
        a=c['look'];n=c['norm'];b=c['block'];q=ss(t,b+.05,b+.65);im=close(t,5,12,FL,.30,bub=1);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(n,(160,300,1.62)),(b,(160,300,1.66)),(b+.7,(160,268,1.80)),(c['name'],(160,264,1.95))]));x,y=p(*P4);u,w=p(*PP);on=ss(t,a+.05,a+.3);s0=ss(t,a+.1,n-.1);tx,ty=lp(lp(60,x,s0),u,q),lp(lp(150,y,s0),w,q)
        if q>.6:pinch(v,(u,w),t,1,1.)
        beam(v,234,424,tx,ty,lp(48,32,q),.40,on)
        if q>=1:ring(v,u,w,34,t,b+.66,(255,110,100))
        elif t>n and q<=0:ring(v,x,y,50,t,n,MINT)
        lamps(v,t,-9,[1,1,1,0],pul=3 if t<b else None);L_(v,t,'look','norm','LOOK AT THE','LAST ROOM',None,AMB);L_(v,t,'norm','block',"IT'S NORMAL",'',None,MINT);L_(v,t,'block','inp','THE BLOCK IS','JUST ABOVE IT',None,RED);L_(v,t,'inp','name','IN THE PIPE','',None,RED)
    elif t<c['hosp']:
        a=c['name'];im=house(t,112,5,12,FL,bub=True,near=.75);v,p=view(im,*keys(t,[(a,(150,226,1.44)),(c['hosp'],(150,240,1.26))]));lamps(v,t,-9,[1,1,1,0]);dial(v,t,-9,.95);L_(v,t,'name','hosp','HYDROCEPHALUS','',None,BL)
    elif t<c['tube']:
        a=c['hosp'];b=c['scan'];im=scanner(t,ss(t,a+.2,b+.8));q=ss(t,b,b+.2)
        if q>0:
            for j in range(3):an=t*300+j*120;cv2.ellipse(im,(228,224),(72,95),-6,an,an+44,(255,226,150),3)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(160,250,1.24)),(c['tube'],(176,240,1.5))]))
        if a+.1<t<b:v[28:62,60:210]=(120,20,30);v[30:60,62:208]=(214,44,52);txt(v,(135,46),'HOSPITAL',VT(32),(255,250,240),'mm')
        L_(v,t,'hosp','scan','SHE NEEDS A','HOSPITAL TODAY');L_(v,t,'scan','tube','A SCAN TO FIND','THE CAUSE',None,AMB)
    elif t<c['four']:                                            # a small drain from her right big room
        a=c['tube'];l=c['lev'];k=ss(t,a+.05,l+.05);q=ss(t,l,c['four']-.1);i=int(round(lp(12,7,q)));i3=int(round(lp(5,3,q)));im=front(t,i3,i,(1,1,1),cut=max(i,2),bub=1);tube(im,t,k);v,p=view(im,*keys(t,[(a,(136,196,1.36)),(l,(140,206,1.26)),(c['four'],(144,216,1.16))]));lamps(v,t,-9,[lp(1,.35,q)]*2+[lp(1,.45,q),0]);dial(v,t,-9,lp(.95,.22,q));L_(v,t,'tube','lev','OFTEN A','SMALL TUBE',None,AMB);L_(v,t,'lev','four','TO DRAIN','THE WATER',None,BL)
    else:                                                        # four rooms; the door shuts; round again
        a=c['four'];b=c['quiet'];o=112*(1-ss(t,LOOP,DUR-.06));im=house(t,o,5,12,FL,bub=True,near=.55);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(152,242,1.4)),(LOOP-.1,(154,240,1.62)),(DUR,(150,250,1.12))]));x,y=p(*P4w);u,w=p(*PPw)
        if t<LOOP:
            ring(v,x,y,27,t,b,MINT) if b<t<44.98 else None
            if t>44.95:ring(v,u,w,17,t,44.95,(255,110,100));ring(v,x,y,27,t,b,MINT)
        z=ss(t,LOOP,LOOP+.3);lamps(v,t,-9,[1-z]*3+[0],pul=3 if t>b and z==0 else None) if t<LOOP+.45 else None;L_(v,t,'four','quiet','FOUR ROOMS','',None,BL);L_(v,t,'quiet',LOOP,'THE QUIET ONE','SHOWS THE BLOCK' if 0 else 'TELLS YOU WHERE',None,MINT)
    return cuts(v,t,C,['fourth','where','she','vom','deep','made','two','pipe','out','close','big','some','but','hers','look','name','hosp','tube','four'])
if __name__=='__main__':main('fourrooms',frame,DUR,sys.argv)
