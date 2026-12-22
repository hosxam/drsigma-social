from kit import *
import kit,functools
from scipy.ndimage import gaussian_filter
AD='/home/claude/px/vid/chalknappy/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
X,Y=X_,Y_;BT=np.tile(B8+.5,(66,38))[:H,:W];BD=BT-.5
BA=_l('baby');PAL=BA.pop('PAL');SE=_l('sec');LI=_l('liver');NZ=SE['nz'];n1,n2,n3,n8=[NZ[k] for k in('n1','n2','n3','n8')]
spr=M.spr;G=(224,150,40);TEAL=(20,170,140);BLUE=(50,130,220);OLV=(150,160,30)
SKT=kit.SK
BILE=hx('1a2606 384a0a 647212 969c20 c4c038 e6de68 fbf6b8 ffffe8');AMB=hx('5a2c04 9a5408 d88c14 f8c030 ffe474 fff8c4');MUST=hx('3a3608 645e10 94881c bca830 d8c450 ecdc7c f8ecb0');CHALK=hx('8a7e6a a89c86 c2b7a2 d4cab6 e2dac8 eee8da f9f6ee')
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def rp(v,p,k,di=.75):
    """ramp only where k"""
    n=len(p);return p[np.clip(np.floor(np.clip(v[k],0,.999)*n+BD[k]*di),0,n-1).astype(int)]
def star4(im,x,y,r,c=(255,255,255)):
    x,y,r=int(x),int(y),int(r)
    if r<1:return
    cv2.line(im,(x-r,y),(x+r,y),c,1);cv2.line(im,(x,y-r),(x,y+r),c,1)
    if r>3:cv2.circle(im,(x,y),1,(255,255,255),-1)
def ball(r,p,l):
    n=int(2*r+5)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n/2,n/2,r,r,p,l);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
GR=[ball(r,AMB,(70,28,4)) for r in(2.2,3.2,4.4,6)];BI=[ball(r,BILE[1:],(22,34,6)) for r in(2.2,3.2,4.4,6)];PH=[ball(r,hx('0c2a8a 2a62e0 6cacff c8ecff ffffff'),(8,16,70)) for r in(2.4,3.4)]
# ------------------------------------------------ the baby ; his skin and the whites of his eyes are a little yellow
YS=hx('43230c 704214 9c661a c48e2a deb044 eccb68 f6de94 fcf0c0 fffae2');BP=dict(PAL);BP[30]=np.clip(PAL[30]*.46+YS*.55,0,255);BP[34]=np.concatenate([PAL[34][:2],PAL[34][2:]*np.array([1.,.97,.78])]);BP[31]=PAL[31]*.8+hx('6a3414 9a5820 c4823c dca058 ecc088 f8e0b4')*.2
def tab(P):
    T=np.zeros((256,16,3));N=np.ones(256)
    for i,p in P.items():N[i]=len(p);T[i]=p[np.minimum(np.arange(16),len(p)-1)]
    return T,N
TB=tab(BP)
def bcol(d):
    T,N=TB;pid,v=d['pid'],d['v'];n=N[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+BD*.75),0,n-1).astype(np.intp);return T[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()}
def baby(im,kind,i,t,dx=0,dy=0,br=.006,rot=0.):
    a,m=BC[kind][i];s=1+br*math.sin(t*3.4);A=cv2.getRotationMatrix2D((150,300),rot,1.);A=np.diag([1.,s])@A;A[0,2]+=dx;A[1,2]+=430*(1-s)+dy
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;sh(im,m,9,8,.58);im[m]=a[m];return m
def blink(t,k=2.6):q=(t+.35)%k;return 1 if q<.12 else 0
# cot sheet : warm sand with tiny moons, soft morning light
def cot():
    v=.50+.09*np.sin((X*.6+Y*.8)/27+2.2*n3)+.04*n2-.15*np.clip(np.hypot((X-120)/230,(Y-210)/330)-.4,0,1.2)+.02*n1;im=ramp(np.clip(v,0,.99),hx('2c2038 4e3a5c 765a80 9e80a2 c4a8c0 e0ccda f4e8ee fffafc'),.85)
    for i,y in enumerate(range(10,530,44)):
        for x in range(-10+(i%2)*26,320,52):
            k=(np.hypot(X-x,Y-y)<5.4)&(np.hypot(X-x-2.8,Y-y+1.8)>4.6);im[k]=(255,238,190)
    for sd in(0,1):    # cot rails
        x=X if sd==0 else W-1-X;k=x<9;v=.35+.5*np.sin(np.clip(x/9,0,1)*np.pi)+.05*n1;im[k]=ramp(np.clip(v,0,.99),hx('4a2614 7c4826 ac7440 d4a064 f0cc94 fff0d0'),.7)[k];im[(x>=9)&(x<11)]=(48,30,60)
    return im
COT=cot()
# ------------------------------------------------ bottle, copied from the salt film
BO=pickle.load(open('/home/claude/px/vid/saltykiss/assets_local/org.pkl','rb'));DOC=BO['doc'];BO=BO['bot']
def _glove():
    a=DOC['im'].copy();g=(a@np.array([.3,.59,.11]))/255.;k=DOC['pid']==0;h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=hx('1c1040 32206a 503a98 7058c0 9480dc b8acf0 dcd6fc fbfaff');a[k&(g>.10)]=p[np.clip((g*1.12*len(p)+b*.7).astype(int),0,len(p)-1)][k&(g>.10)];return a
_bm=BO['m']
def bottle(im,t,lev,dx=0,dy=0):
    l,v=BO['l'],BO['v'];c=np.zeros((H,W,3),np.uint8);k=_bm&(l<18);c[k]=ramp(np.clip(v*.9+.12,0,.99),hx('7a4a20 b47c3c e0b06c f8dca4 fff6dc'),.7)[k];k=_bm&(l>=18)&(l<40);c[k]=ramp(np.clip(v+.06*np.sin(BO['nx']*26),0,.99),hx('0c4a4c 188078 34b0a0 7cdcc8 d4fbee'),.7)[k]
    b=_bm&(l>=40);g=ramp(np.clip(v*.8+.10,0,.99),hx('2c4a6c 5880a4 8cb4d0 c0dcec eaf6fc ffffff'),.7);c[b]=g[b];top_=lp(330,436,1-lev)+2.0*math.sin(t*7);ml=b&(Y>top_+.05*(X-200))&(l<146);w=ramp(np.clip(v*.62+.42,0,.99),hx('b8a48c dccab0 f4ead8 fffaf0 ffffff'),.7);c[ml]=w[ml];s=b&(np.abs(Y-top_-.05*(X-200))<1.2);c[s]=(255,255,255)
    for q in range(56,140,12):e=b&(np.abs(l-q)<.8)&(BO['nx']>-.1)&(BO['nx']<.45);c[e]=(40,120,150)
    for i in range(7):   # bubbles run up when he sucks
        u=(t*1.4+i/7)%1;bx,by=195+22*math.sin(i*2.1)-10*u,lp(404,top_,u)
        if by>top_:cv2.circle(c,(int(bx),int(by)),2,(196,220,232),1)
    c[_bm&BO['e']]=(16,20,44);h=_bm&(BO['nx']<-.50)&(BO['nx']>-.66)&(l>62)&(l<134);c[h]=(255,255,255);A=np.float32([[1,0,dx],[0,1,dy]]);c=cv2.warpAffine(c,A,(W,H),flags=0);m=cv2.warpAffine(_bm.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,7,6,.6);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(16,18,40);im[m]=c[m]
GLV=_glove();PIN=DOC['pinch']
def hand(im,x,y,rot=0.,flip=False,sc=1.2):
    """gloved hand, pinch point lands on x,y"""
    a,m=GLV,DOC['m'];px,py=PIN
    if flip:a,m=a[:,::-1],m[:,::-1];px=m.shape[1]-1-px;rot=-rot
    A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;sh(im,mm,9,5,.6);im[mm]=aa[mm]
# ------------------------------------------------ nappy on the table
NP=SE['nap'];ST_=SE['stool'];CX,CY=150,268
def paste(im,d,c=1.,wide=1.,al=0.):
    """panel folded up (c>0) or down (c<0) about the crotch line"""
    A=np.float32([[wide,0,CX*(1-wide)],[0,c,CY*(1-c)]]);a=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0
    if al:a=np.clip(a*(1-al),0,255).astype(np.uint8)
    return a,m
def strip(im,sd,p):
    """sticky tab ; p 0 stuck on the front, 1 pulled right back"""
    L=52;px=CX+sd*103;y=158;a=math.pi*p;tx=px-sd*L*math.cos(a);lf=.42*L*math.sin(a);q=np.array([(px,y-15),(tx,y-11-lf),(tx,y+11-lf),(px,y+15)],np.int32);s=np.array([(px,y-12),(tx,y-8),(tx,y+16),(px,y+19)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[s],1);k=m>0;im[k]=(im[k]*.62).astype(np.uint8)
    m[:]=0;cv2.fillPoly(m,[q],1);k=m>0;u=np.abs(X-px)/max(6,abs(tx-px));v=.70+.16*math.sin(a)-.16*u+.07*np.sin(Y*1.1)+.03*n1;im[k]=rp(v,hx('5a628a 868eb4 aeb6d2 ced6e6 e6ecf4 f8fafc ffffff'),k)
    kk=k&(u>.62);im[kk]=rp(.5+.20*np.sin(X*1.6)*np.sin(Y*1.6)+.12*(p>.5),hx('0e4a54 1c7078 3a989c 6cbebc a6ded8 dcf6f0') if p<.5 else hx('6a5a80 9484a8 bcb0ca dcd4e4 f4f0f6'),kk);cv2.polylines(im,[q],True,(30,24,50),1);return tx,y-lf
def nappy(t,k=0.,pl=0.,pr=0.,mix=1.,show=True):
    """k flap 0 shut .. 1 laid open ; mix 0 yellow-green stool, 1 chalk. returns canvas and the points a hand can hold"""
    im=SE['table'].copy();c=math.cos(math.pi*k);w=1+.10*math.sin(math.pi*k);L=[paste(im,NP['back'])]
    fr=paste(im,NP['fout'],max(c,.02),w,.25*math.sin(math.pi*k)) if c>=0 else paste(im,NP['fin'],min(c,-.02),w,.12*math.sin(math.pi*k))
    if c<0:L.append(fr)
    al=np.zeros((H,W),bool)
    for a,m in L:al|=m
    sh(im,al,10,8,.52)
    for a,m in L:im[m]=a[m]
    if k>.02 and show:
        for nm,p,sel in(('ok',MUST,BT>=mix),('pale',CHALK,BT<mix)):
            if c>=0:sel=sel&(Y<CY)
            d=ST_[nm]
            if sel.any():
                s_=np.roll(np.roll(d['m'],4,0),3,1)&~d['m']&sel;im[s_]=(im[s_]*.72).astype(np.uint8);z=d['ol']&sel;im[z]=(74,62,40) if nm=='ok' else (84,70,70);z=d['m']&sel;im[z]=rp(d['v'],p,z)
    if c>=0:
        a,m=fr;s_=np.roll(np.roll(m,int(4+16*math.sin(math.pi*k)),0),5,1)&al&~m;im[s_]=(im[s_]*.6).astype(np.uint8);im[m]=a[m]
    A=strip(im,-1,pl);B=strip(im,1,pr);top=(CX,CY-134*c);return im,A,B,top
def chalk(im,x,y,rot,t):
    """a stick of school chalk"""
    c,s=math.cos(rot),math.sin(rot);u=(X-x)*c+(Y-y)*s;w=-(X-x)*s+(Y-y)*c;m=(np.abs(u)<52+1.2*np.sin(w*1.3))&(np.abs(w)<10);sh(im,m,7,6,.55);v=.30+.62*np.sqrt(np.clip(1-((w+2.5)/12.5)**2,0,1))+.05*n1-.10*(u>49);im[m]=rp(v,CHALK,m);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(60,54,70)
# ------------------------------------------------ colour strip : the score
SW=hx('4e3412 5e6218 8e8420 c4a42c e2cc62 dcd2ae ddd5c6 e8e4da f8f6f0')
def strip_hud(v,t,t0,t1,q,x=14,y=24):
    """q 0..8 marker position"""
    if t<t0 or t>t1:return
    y=int(lp(-60,y,ss(t,t0,t0+.16)-ss(t,t1-.12,t1)));w=242;h=46
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(18,24,38);bad=q>4.5;cc=(255,84,92) if bad else (70,230,160);v[y:y+2,x:x+w]=cc;txt(v,(x+8,y+6),'STOOL COLOUR',SKT,(190,210,226));txt(v,(x+w-8,y+6),'TOO PALE' if bad else 'NORMAL',SKT,cc if not bad or int(t*5)%2 else (255,210,210),'ra')
    for i,c in enumerate(SW):
        a=x+8+i*25;v[y+19:y+35,a:a+24]=c.astype(np.uint8);v[y+19:y+21,a:a+24]=np.clip(c*1.18+12,0,255).astype(np.uint8);v[y+33:y+35,a:a+24]=(c*.75).astype(np.uint8)
    v[y+37:y+40,x+8:x+8+5*25-1]=(40,150,110);v[y+37:y+40,x+8+125:x+8+224]=(190,50,62);a=int(x+20+q*25+.8*math.sin(t*9));cv2.rectangle(v,(a-12,y+17),(a+12,y+36),(12,10,20),3);cv2.rectangle(v,(a-12,y+17),(a+12,y+36),(255,255,255),1);cv2.fillPoly(v,[np.array([(a-6,y+44),(a+6,y+44),(a,y+36)],np.int32)],(255,255,255));cv2.polylines(v,[np.array([(a-6,y+44),(a+6,y+44),(a,y+36)],np.int32)],True,(12,10,20),1)
# ------------------------------------------------ doctor
FR=pickle.load(open('/home/claude/px/vid/pe/a/face.pkl','rb'))[0]
sys.path.insert(0,'/home/claude/px/vid/pe')
from facepe import paint
def _dr():
    a=FR['im'].copy();m=FR['m'];g=(a@np.array([.3,.59,.11]))/255.;r,b=a[...,0].astype(int),a[...,2].astype(int);hj=m&~FR['face']&(r>b+4)&(FR['P'][...,1]>.50);tu=m&~FR['face']&(b>=r+4);sk=m&~hj&~tu
    hj&=~((r>b+60)&(a[...,1]>120));d=(~FR['face'])&hj
    a[d]=rp(g*1.05,hx('0a1a2c 12304a 1c4c6a 2a6c88 4490a4 6cb4be a0d6d8 d8f2ee'),d);a[tu]=rp(g*1.0+.03,hx('2a3648 4a5c74 7488a0 9cb0c4 bccddb d6e2ec f0f6fa ffffff'),tu);return a
DR=_dr();DBG=ramp(np.clip(.42+.05*n3+.03*n2+.30*np.exp(-(((X-40)/90)**2+((Y-120)/150)**2)),0,.99),hx('16302e 24504a 3a746a 5e9c8a 90c4ac c8e6cc f4fae4'),.9)
for _x in(236,): 
    k=(X>_x)&(Y>40)&(Y<300);DBG[k]=ramp(np.clip(.55+.05*n1+.12*np.sin(Y/3.4)*(((Y//66)%2)==0),0,.99),hx('5a3420 8a5a34 b88850 deb87c f6e0b0'),.8)[k];DBG[(np.abs(X-_x)<1.5)&(Y>40)&(Y<300)]=(40,24,24)
@functools.lru_cache(64)
def _df(o,w,gx,gy):return paint(np.clip(DR*1.06,0,255),FR['P'],FR['face'],o,w,(gx,gy),1.,0.,0.,0.,0.,0.)
def doctor(t,o,w,gx,gy,dy=0):
    im=DBG.copy();q=lambda v,n:round(v*n)/n;a=_df(q(o,14),q(w,8),q(gx,14),q(gy,14));m=FR['m'];d=int(round(dy+1.2*math.sin(t*2.2)));a=np.roll(a,d,0);m=np.roll(m,d,0)
    if d>0:a[:d]=a[d];m[:d]=m[d]
    elif d<0:a[d:]=a[d-1];m[d:]=m[d-1]
    sh(im,m,6,8,.6);im[m]=a[m];return im
# ------------------------------------------------ liquids in a mask
_t1=gaussian_filter(np.random.default_rng(1).standard_normal((H,W)),(16,5),mode='wrap');_t1/=_t1.std();_t2=gaussian_filter(np.random.default_rng(2).standard_normal((H,W)),(5,2),mode='wrap');_t2/=_t2.std()
def liquid(im,k,t,v,pal,d=None,base=.52,wob=0.):
    o=int(t*v)%H;o2=int(t*v*1.4)%H;q=base+.11*np.roll(_t1,o,0)+.07*np.roll(_t2,o2,0)
    if d is not None:q=q-.34*np.exp(-d/4.)+.10*np.exp(-((X-138)/14)**2)
    im[k]=rp(q,pal,k)
# ------------------------------------------------ the pipe, cut open
CXD=150+9*np.sin(np.arange(H)/74+.4)
_rg=np.random.default_rng(6);GD=[(_rg.uniform(-.8,.8),_rg.uniform(),_rg.uniform(.8,1.25),int(_rg.integers(0,4)),i) for i in range(46)]
def pipe(t,s,flow=1.,press=0.):
    i=int(round(cl(s)*14));d=SE['duct'][i];im=d['im'].copy();k=d['lum'];liquid(im,k,t,120*(1-s) if s<1 else 0,BILE,d['d'],.54 if s<.9 else .46+.03*math.sin(t*5))
    if s>=.9:
        k2=k&(np.roll(_t2,int(6*math.sin(t*2.4)),0)>1.0);im[k2]=np.clip(im[k2].astype(int)+30,0,255).astype(np.uint8)
    for x0,q,sp,z,j in GD:
        if s<.9:
            y=((q*620+t*150*sp*(1-.55*s))%620)-40;yy=int(cl(y,0,H-1));w=d['d'][yy].max()
            if w<5:continue
            x=CXD[yy]+x0*(w-5)
        else:
            u=(q+t*.55*sp)%1;b=abs(math.sin(math.pi*u*1.6+j));y=26+132*b*(.55+.45*q)+4*press*math.sin(t*20+j);yy=int(cl(y,0,H-1));w=d['d'][yy].max()
            if w<5:continue
            x=CXD[yy]+x0*(w-6)+1.4*math.sin(t*5+j)
        spr(im,BI[z if w>12 else 0],x,y)
        if j%7==0 and (t*1.6+q)%1<.2:star4(im,x-1,y-1,3,(255,255,220))
    return im
# ------------------------------------------------ bowel
BW=SE['bowel'];_bt=gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),4,mode='wrap');_bt/=_bt.std();_bf=gaussian_filter(np.random.default_rng(5).standard_normal((H,W)),1.5,mode='wrap');_bf/=_bf.std()
CXB=150+8*np.sin(np.arange(H)/90.);MILK=hx('8c7c6c b8a894 d8ccb8 ece4d4 f8f4ea ffffff')
def bowel(t,bile=1.,col=0.):
    """bile 0..1 stream ; col how far down the colour has got (0..1)"""
    im=BW['im'].copy();o=int(t*46)%H;U=np.abs(X-CXB[:,None]);squ=6*np.sin(Y/26-t*3.2);w=54+squ+3*np.roll(_bt,o,0);k=BW['lum']&(U<w);h=np.roll(_bt,o,0);f=np.roll(_bf,o,0);v=.58+.13*h+.06*f-.38*np.exp(-(w-U)/5.)-.0014*(X-150);front=180+(540-180)*col+14*np.sin(X/11)+8*h
    y=np.clip((front-Y)/70,0,1)*(Y>150)*np.clip((Y-158+.5*(X-90))/46,0,1);g=k&(BT<y);im[k]=rp(v,MILK,k);im[g]=rp(v,MUST,g);e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k&BW['lum'];im[e]=(84,60,40)
    p=BW['pipe']
    if bile>.02:
        liquid(im,p,t,0,BILE,None,.5+.08*math.sin(t*6));P=BW['P'];n=len(P)
        for j in range(16):
            u=(t*1.0+j/16)%1
            if u<.55:q=P[int(u/.55*(n-1))];x,y_=q[0],q[1]+2*math.sin(j*2.3)
            else:a=(u-.55)/.45;x=88+(24+4*(j%7))*a;y_=176+(30+9*(j%5))*a+50*a*a
            if j/16<bile+.05:spr(im,BI[1+j%3],x,y_)
    else:im[p]=rp(.45+.05*n1,hx('4a4048 72666c 9a8e90 beb4b2 d8d0cc ece8e2'),p)
    return im
# ------------------------------------------------ vessel
_rg=np.random.default_rng(31);RC=[(_rg.uniform(-.86,.86),_rg.uniform(),_rg.uniform(.75,1.2),int(_rg.integers(10)),i) for i in range(30)]
CXV=172+7*np.sin(np.arange(H)/80.+1)
def vessel(t,which=0,gold=0.,big=True,skip=None):
    d=SE['ves'][which];im=d['im'].copy();k=d['lum'];o=int(t*70)%H;v=.44+.12*np.roll(_t1,o,0)+.05*np.roll(_t2,o,0)-.0012*(X-172);im[k]=rp(v,hx('26040e 480c1c 741628 9c2834 c04844 dc7860'),k)
    if gold>0:
        g=k&(BT<gold*(.55+.25*np.roll(_t1,o,0))*np.clip(1-(X-104)/190,0,1)*1.3);im[g]=rp(v+.12,AMB,g)
    for x0,q,s,ph,i in RC:
        y=((q*620+t*78*s)%620)-50;x=CXV[int(cl(y,0,H-1))]+x0*48
        if skip and math.hypot(x-skip[0],y-skip[1])<34:continue
        spr(im,SE['rbc'][18 if i%3 else 13][int(ph+t*2.2*s)%10],x,y)
    return im
# ------------------------------------------------ liver views
LBG=bgd('0e0a1c 1a1430 2a2048 3e3064 5a4a86',11,(150,250,120));LBN=bgd('120a16 24142a 3a2240 543458 704a70',12,(150,260,140))
FAR,NEAR=LI['far'],LI['near']
def lay(im,d,al=None,dx=0,dy=0,tint=None):
    m=d['m'];a=d['im']
    if dx or dy:A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if al is not None and al<1:m=m&(BT<al)
    im[m]=a[m];return m
def run(im,pts,t,n,z,sp=1.,S=BI,u0=0.,u1=1.,jit=1.5,ph=0.):
    P=np.array(pts,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];T_=L[-1]
    for j in range(n):
        u=(t*sp+ph+j/n)%1
        if not(u0<=u<=u1):continue
        x,y=np.interp(u*T_,L,P[:,0]),np.interp(u*T_,L,P[:,1]);spr(im,S[(z+j%2) if z<3 else 3],x+jit*math.sin(j*2.1+t*3),y+jit*math.cos(j*1.7))
# ------------------------------------------------ calendar, cup, tubes, lamp, phone
def daycal(v,t,t0,t1,day,x=196,y=24,bad=False):
    if t<t0 or t>t1:return
    y=int(lp(-80,y,ss(t,t0,t0+.15)-ss(t,t1-.12,t1)));w,h=60,58
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,8,14);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(244,238,222);v[y:y+15,x:x+w]=(224,60,70) if bad else (20,150,138);txt(v,(x+w//2,y+8),'DAY',SKT,(255,250,240),'mm');txt(v,(x+w//2+1,y+37),str(day),VT(48),(200,40,54) if bad else (30,26,44),'mm')
    for a in(x+12,x+w-14):v[y-4:y+4,a:a+3]=(150,160,176)
def monthcal(v,t,t0,t1,n,x=14,y=24):
    """thirty boxes ; n is today"""
    if t<t0 or t>t1:return
    y=int(lp(-120,y,ss(t,t0,t0+.18)-ss(t,t1-.12,t1)));w,h=242,88
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,8,14);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(244,238,222);v[y:y+16,x:x+w]=(20,150,138);txt(v,(x+w//2,y+8),'HIS FIRST MONTH',SKT,(255,255,246),'mm')
    for i in range(30):
        a=x+7+(i%10)*23;b=y+20+(i//10)*22;on=(t-t0-.16)*60>i;v[b:b+19,a:a+21]=(150,214,196) if on else (222,214,198);v[b:b+1,a:a+21]=(255,255,250);txt(v,(a+11,b+10),str(i+1),SKT,(16,70,64) if on else (130,120,116),'mm')
        if i<n-1 and on:cv2.line(v,(a+3,b+3),(a+17,b+15),(60,140,126),1)
        if i==n-1 and on:cv2.rectangle(v,(a-1,b-1),(a+21,b+19),(224,60,70),2)
TIL=ramp(np.clip(.50+.03*n1+.05*n3-.12*(((X%46)<1.6)|((Y%46)<1.6))+.05*(((X%46)<4)|((Y%46)<4))+.24*np.exp(-(((X-60)/110)**2+((Y-130)/150)**2)),0,.99),hx('1c2a4a 304a70 4e7096 7a9cba aac6d8 d6e8ee f8fcfc'),.85)
k=Y>404;TIL[k]=ramp(np.clip(.48+.05*n1+.07*n3-.0016*(Y-404)+.16*np.exp(-((Y-409)/4)**2),0,.99),hx('2a3040 48566c 7488a0 a4b6c8 d0dce6 f6fafc'),.8)[k];TIL[(Y>403)&(Y<405)]=(24,30,48)
UR=[hx('8a7420 c0a83c e2d068 f4e89c fcf8cc fffff0'),hx('1c0a04 38180a 5c2c10 86481a b47030 dca462')]
def cup(t,dk,lev=.6):
    im=TIL.copy();x0,yt,yb=150,196,398;hwf=lambda y:lerp_(62,48,(y-yt)/(yb-yt));lerp_=lambda a,b,q:a+(b-a)*q
    w=62+(48-62)*(Y-yt)/(yb-yt);U=X-x0;body=(np.abs(U)<w)&(Y>yt)&(Y<yb+7*np.sqrt(np.clip(1-(U/48)**2,0,1)));sd=np.roll(np.roll(body,10,1),6,0)&~body&(Y>390);im[sd]=(im[sd]*.6).astype(np.uint8);im[body]=np.clip(im[body]*.72+np.array([226,240,248])*.28,0,255).astype(np.uint8)
    yl=yb-(yb-yt)*lev;sur=yl+1.6*np.sin(X/7+t*7)+1.0*np.sin(X/4-t*5);k=body&(Y>sur)&(np.abs(U)<w-3);v=.52-.006*U*.6+.07*np.roll(_t1,int(t*20)%H,0)-.12*((Y-yl)/(yb-yl))+.12*np.exp(-((U+36)/9)**2);f=k&(BT<dk);im[k]=rp(v,UR[0],k);im[f]=rp(v,UR[1],f)
    e=k&(Y<sur+3);im[e]=np.clip(im[e].astype(int)+46,0,255).astype(np.uint8)
    for j in range(9):   # drops falling in
        u=(t*1.5+j*.37)%1.3
        if j<3 and u<.8:
            y=60+(yl-60)*(u/.8)**1.7;r=5.5;kk=(np.hypot(U-[0,-5,6][j],(Y-y)*np.where(Y<y,.55,1.))<r);p=UR[1] if BT[0,0]*0+dk>.45 else UR[0];im[kk]=rp(.62-.05*(U-[0,-5,6][j])-.03*(Y-y),p,kk);o=(cv2.dilate(kk.astype(np.uint8),np.ones((3,3)))>0)&~kk;im[o]=(40,24,20)
        elif j<3:
            q=(u-.8)/.5;cv2.ellipse(im,(150+[0,-5,6][j],int(yl)+1),(int(8+34*q),int(2+5*q)),0,0,360,tuple(int(c) for c in(UR[1] if dk>.45 else UR[0])[-1]),1)
    for q,c in(((np.abs(np.abs(U)-w)<1.4)&(Y>yt)&(Y<yb),(50,70,100)),((np.abs(U+w*.78)<1.6)&(Y>yt+14)&(Y<yb-14),(250,254,255))):im[q]=c
    k=(np.abs(U)<68)&(np.abs(Y-yt)<8);im[k]=rp(.62-.05*(Y-yt)-.002*U+.03*n1,hx('5a6a88 8698b4 b0c0d4 d6e0ea f4f8fb ffffff'),k);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(40,50,76)
    for i in range(5):yy=int(yb-22-i*30);im[yy:yy+2,150+20:150+34]=(70,90,120)
    return im
LAB=ramp(np.clip(.34+.05*n3+.03*n2+.34*np.exp(-(((X-150)/120)**2+((Y-210)/150)**2)),0,.99),hx('0c0c24 181a40 283060 3c4c86 5a74ac 86a4cc bcd4e6'),.9)
_k=Y>420;LAB[_k]=ramp(np.clip(.44+.06*np.sin((Y+2*n3)/2.4)+.04*n1-.0014*(Y-420)+.2*np.exp(-((Y-424)/4)**2),0,.99),hx('241c34 40345a 645484 8e7eac bcb0d0 ece6f4'),.8)[_k];LAB[(Y>418.5)&(Y<420.5)]=(14,12,34)
def tube(im,x,y0,y1,r,lev,pal,cap,t,glow=0.,al=1.):
    U=X-x;yb=y1-r;m=(np.abs(U)<r)&(Y>y0)&((Y<yb)|(np.hypot(U,Y-yb)<r))
    if glow>0:
        g=(np.hypot(np.maximum(np.abs(U)-r,0),np.maximum(np.maximum(y0-Y,Y-y1),0))<16+4*math.sin(t*9))&~m&(BT<.45*glow);im[g]=(im[g]*.4+pal[-2]*.6).astype(np.uint8)
    sd=np.roll(np.roll(m,5,0),7,1)&~m;im[sd]=(im[sd]*.65).astype(np.uint8);im[m]=np.clip(im[m]*.62+np.array([190,214,236])*.30,0,255).astype(np.uint8);yl=y1-4-(y1-y0-8)*lev;k=m&(Y>yl+1.2*np.sin(X/5+t*6))&(np.abs(U)<r-3)&((Y<yb)|(np.hypot(U,Y-yb)<r-3));v=.34+.40*np.sqrt(np.clip(1-((U+r*.28)/(r*1.15))**2,0,1))+.05*np.roll(_t1,int(t*14)%H,0);im[k]=rp(v,pal,k);e=k&(Y<yl+3.5);im[e]=np.clip(im[e].astype(int)+50,0,255).astype(np.uint8)
    im[m&(np.abs(U+r*.62)<1.7)&(Y>y0+18)&(Y<y1-r)]=(250,253,255);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(20,20,48);k=(np.abs(U)<r+4)&(Y>y0-20)&(Y<y0+8);im[k]=rp(.30+.50*np.sqrt(np.clip(1-((U+4)/(r+9))**2,0,1))-.10*(np.abs((X*1.0)%6-3)<1),cap,k);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(20,14,36)
def lamp(v,t,on=1.):
    """a panel of blue lights, drawn on screen"""
    x0,x1,y0,y1=24,246,26,66;v[y0+4:y1+4,x0+4:x1+4]=(6,6,14);v[y0-2:y1+2,x0-2:x1+2]=(16,18,34);v[y0:y1,x0:x1]=(206,218,232);v[y0:y0+3,x0:x1]=(250,252,255);v[y1-5:y1,x0:x1]=(120,136,164);v[y0+9:y1-5,x0+8:x1-8]=(14,30,90)
    for i in range(14):
        for j in range(3):
            x=x0+18+i*14.4;y=y0+14+j*8;f=on*(.8+.2*math.sin(t*17+i*2+j));cv2.circle(v,(int(x),int(y)),3,(int(40+90*f),int(90+140*f),255),-1);v[int(y)-1,int(x)-1]=(240,252,255)
def beams(v,t,yhit,on=1.):
    yy,xx=np.mgrid[0:VH,0:VW];k=(yy>66)&(yy<yhit+(np.abs(xx-135)/34.)**3*30)&(np.abs(xx-135)<112+.16*(yy-66));b=(.30+.14*np.sin(xx/9.+t*3)+.08*np.sin(xx/4.-t*5))*on*np.clip(1.15-(yy-66)/420.,0,1);k&=(BM[:VH,:VW]<b);v[k]=np.clip(v[k]*.35+np.array([70,150,255])*.75,0,255).astype(np.uint8)
def phone(t,q):
    im=LAB.copy();ring=math.sin(t*42)*(1 if (t*1.6)%1<.55 else 0);x0,y0,w,h=78,104,144,268;dx=int(round(1.6*ring));x0+=dx
    for i in range(3):
        r=int(150+((t*1.4+i/3)%1)*70);a=1-((t*1.4+i/3)%1);k=(np.abs(np.hypot((X-150)*1.25,(Y-238)*.80)-r)<2.2)&(BT<a);im[k]=(110,240,190)
    U=np.maximum(np.abs(X-x0-w/2)-w/2+16,0);V=np.maximum(np.abs(Y-y0-h/2)-h/2+16,0);d=np.hypot(U,V);m=d<16;sh(im,m,10,9,.5);im[m]=rp(.45+.3*np.sin((X-x0)/w*3.1)+.02*n1,hx('0a0a18 1c1c34 383a58 6a6e90 a8aeca'),m);s=d<9;v=.40+.06*n3-.0012*(Y-200);im[s]=rp(v,hx('082a30 0e4a4c 18706a 2e988a 5cc2a8'),s)
    cx=int(x0+w/2);k=np.hypot(X-cx,Y-190)<44;im[k]=rp(.6-.004*(X-cx)-.004*(Y-190),hx('6a4a5c a88494 dcc0c4 f8ecea'),k);L=FAR['ok'];a=cv2.resize(L['im'],None,fx=.27,fy=.27,interpolation=0);mm=cv2.resize(L['m'].astype(np.uint8),None,fx=.27,fy=.27,interpolation=0)>0;hh,ww=mm.shape;oy,ox=190-hh//2,cx-ww//2;Z=np.zeros((H,W),bool);Z[oy:oy+hh,ox:ox+ww]=mm;Z&=k;A=np.zeros((H,W,3),np.uint8);A[oy:oy+hh,ox:ox+ww]=a;im[Z]=A[Z];o=(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0)&~k;im[o]=(230,250,240)
    txt(im,(cx,262),'LIVER TEAM',VT(32),(240,255,248),'mm');txt(im,(cx,286),'CALLING'+'.'*(int(t*4)%4),SKT,(170,236,214),'mm')
    for sx,c,p in((-34,(226,60,70),.0),(34,(40,196,130),1.)):
        r=int(17+2*p*math.sin(t*12));cv2.circle(im,(cx+sx,328),r+2,(8,30,34),-1);cv2.circle(im,(cx+sx,328),r,c,-1);cv2.circle(im,(cx+sx-4,322),4,tuple(min(255,int(z*1.35)+30) for z in c),-1);A_=[(-8,3),(-4,-3),(4,-3),(8,3)];cv2.polylines(im,[np.array([(cx+sx+a,328+b*(1 if p==0 else -1)) for a,b in A_],np.int32)],False,(255,255,255),3)
    return im
