"""green night nursery, mother and baby, cut-open stomach, ring end-on, blood, scan, operation"""
import sys;sys.path[:0]=['/home/claude/px/vid/stuckgate','/home/claude/px']
from kit import *
import functools
from facep import paint
A_='/home/claude/px/vid/stuckgate/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];spr=M.spr
ker=lambda n:np.ones((n,n),np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),ker(n))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),ker(n))>0
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def star4(im,x,y,r,c=(255,255,255)):
    x,y,r=int(x),int(y),int(r)
    if r<1:return
    cv2.line(im,(x-r,y),(x+r,y),c,1);cv2.line(im,(x,y-r),(x,y+r),c,1)
MILKP=hx('8c8494 b8b0b8 dcd6d6 f2eeea fdfbf8 ffffff');CREAMW=(253,251,247);MDK=(120,112,132)
LIME=(150,190,40);TEAL=(20,150,138)
def ball(r,p,l):
    n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,p,l);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
MB={r:ball(r,MILKP,(70,64,92)) for r in(1.6,2.4,3.4,4.6,6.,8.)};MR=sorted(MB)
AC=[ball(r,hx('7a3a04 c87a0c f8c02c ffe678 fffbd8'),(60,24,4)) for r in(2.2,3.2,4.4)]
def mb(im,x,y,r):spr(im,MB[min(MR,key=lambda q:abs(q-r))],x,y)
# ------------------------------------------------ people
BA=pk('baby');PAL=BA.pop('PAL');TAB=np.zeros((256,16,3));NN=np.ones(256)
for i,p in PAL.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(16),len(p)-1)]
def bcol(d):
    pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BM-.5)*.75),0,n-1).astype(np.intp);return TAB[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()}
def warp(a,m,sx,sy,cx,cy,dx=0,dy=0,rot=0.):
    A=cv2.getRotationMatrix2D((cx,cy),rot,1.);A=np.diag([sx,sy])@A;A[0,2]+=cx*(1-sx)+dx;A[1,2]+=cy*(1-sy)+dy;return cv2.warpAffine(a,A,(W,H),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
def baby(im,kind,i,t,dx=0,dy=0,br=.006,rot=0.,cy=500):
    a,m=BC[kind][i];a,m=warp(a,m,1.,1+br*math.sin(t*3.4),150,cy,dx,dy,rot);sh(im,m,8,7,.62);im[m]=a[m];return m
def bl(t):q=(t+.35)%2.6;return 2 if q<.11 else 1 if q<.17 else 0
MO=pk('mom')
def _fb(d):ys,xs=np.nonzero(d['face']);return max(0,ys.min()-2),ys.max()+3,max(0,xs.min()-2),xs.max()+3
@functools.lru_cache(120)
def _mom(n,o,wo,sm,gx,gy):
    d=MO[n];a,b,c_,e=_fb(d);z=(slice(a,b),slice(c_,e));f=d['face'][z];r=d['im'].copy();q=np.clip(d['im'][z]*1.10+6,0,255);r[z]=np.where(f[...,None],paint(q,d['P'][z],f,o=o,worry=wo,smile=sm,gaze=(gx,gy)),d['im'][z]);return r
def mom(im,n,x,y,rot=0.,o=.8,wo=.4,sm=0.,g=(0,0),sc=1.):
    q=lambda v,k:round(v*k)/k;a=_mom(n,q(o,8),q(wo,5),q(sm,5),q(g[0],10),q(g[1],10));m=MO[n]['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,6,6,.62);im[m]=a[m];return m
_hv=(HA@np.array([.3,.59,.11]))/255.;_hb=np.tile(B8,(HA.shape[0]//8+1,HA.shape[1]//8+1))[:HA.shape[0],:HA.shape[1]]
rampx=lambda v,p,b:p[np.clip((np.clip(v,0,.99)*len(p)+b*.8).astype(int),0,len(p)-1)].astype(np.uint8)
MSK=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e');ROB=hx('06141c 0c222e 143444 1e4a5c 2a6274 3c7c8c 5698a4 7ab4bc a2ced2 cce6e6')
def _mhand():
    h,w=HMk.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);al=(xx-150)*.80+(yy-150)*.52;im=rampx(_hv*.98-.04,MSK,_hb);m=HMk.copy();s=(cv2.dilate(HMk.astype(np.uint8),np.ones((25,25)))>0)&(al>58);nr=(xx-150)*-.52+(yy-150)*.80
    v=.50+.010*nr*-1+.13*np.sin(al/5.2+.05*nr*nr/9)+.06*np.sin(al/2.6+1)-.25*np.exp(-(al-58)/5);im[s]=rampx(v,ROB,_hb)[s];m|=s;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(20,10,24);e=s&(np.abs(al-59)<1.2);im[e]=(224,246,244);return im,m|o
MH=_mhand()
# ------------------------------------------------ the room at night
WX=62
def room():
    n=noise(H,W,2,3);n6=noise(H,W,7,4);im=np.zeros((H,W,3),np.uint8)
    st=(np.sin(X/300*2*np.pi*9)>.0);v=.34+.05*st+.03*n-.05*(Y/520)+.40*np.exp(-(((X-150)/70)**2+((Y-150)/90)**2));P=hx('0a1c1a 10302a 18463c 245e4e 387a62 58987a 88b894 c0d8b0');im[:]=ramp(np.clip(v,0,.99),P,.9)
    r=np.random.default_rng(4)
    for x in range(78,300,33):                            # little leaves on the paper
        for y in range(18+(x//33%2)*22,410,44):
            for s in(-1,1):
                k=((X-x-s*3)*.8+(Y-y)*.6*s)**2/20+((X-x-s*3)*-.6*s+(Y-y)*.8)**2/5<1;im[k]=np.clip(im[k]*1.30+8,0,255).astype(np.uint8)
    # side wall in perspective, the far wall the milk hits
    k=X<WX;v=.26+.03*n+.10*(X/WX)-.04*np.cos((X/WX)**1.4*22);im[k]=ramp(np.clip(v+.05,0,.99),P,.9)[k];im[(np.abs(X-WX)<1)&(Y<402)]=(6,18,18)
    # window with a moon
    x0,x1,y0,y1=92,168,40,150;k=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);v=.25+.35*(Y-y0)/(y1-y0)+.04*n6;im[k]=ramp(np.clip(v,0,.99),hx('0a1236 14205a 243880 3e5ca6 6a8cc8'),.9)[k]
    k2=k&(np.hypot(X-144,Y-70)<14);im[k2]=ramp(np.clip(.8-.02*(X-138)-.01*(Y-64)+.05*n,0,.99),hx('c8b890 e8dcb4 f8f0d0 fffbe8'),.6)[k2]
    for i in range(16):a,b=int(r.integers(x0+4,x1-3)),int(r.integers(y0+4,y1-24));im[b:b+1,a:a+2]=(230,238,255)
    fr=(X>x0-6)&(X<x1+6)&(Y>y0-6)&(Y<y1+6)&(~k|(np.abs(X-130)<2.2)|(np.abs(Y-96)<2.2));im[fr]=ramp(np.clip(.66-.003*(X-130)-.002*(Y-90)+.04*n,0,.99),hx('5a4a34 8a7450 b89c70 e0c898 f8e8c4'),.7)[fr];e=dil(fr)&~fr;im[e]=(10,20,20)
    for x in range(0,3):                                 # curtains
        pass
    for s,xa in((-1,x0-10),(1,x1+10)):
        k=(np.abs(X-xa-s*(4+.05*(Y-30)))<13+2.5*np.sin(Y/23.))&(Y>28)&(Y<176+3*np.sin(X/3.));v=.50+.24*np.sin((X-xa)*.75+Y*.012)+.03*n;im[k]=ramp(np.clip(v,0,.99),hx('5a1e14 8a3420 b85232 da7a4c f2a878 ffd4ac'),.8)[k];im[dil(k)&~k]=(26,8,10)
    cv2.rectangle(im,(68,24),(192,29),(64,38,22),-1);cv2.rectangle(im,(68,24),(192,25),(170,116,70),-1)
    # floor
    k=(Y>402)&(X>=WX)|(X<WX)&(Y>402+(WX-X)*1.15);v=.42+.09*np.sin((X-150)/(1+(Y-380)*.016)*.42)+.05*noise(H,W,34,5)+.03*n-.0010*(Y-402);im[k]=ramp(np.clip(v,0,.99),hx('241008 402010 623818 865426 a87440 c89a64'),.8)[k];e=k&~er(k);im[e]=(230,190,130);
    k=((X-150)/118)**2+((Y-470)/42)**2<1;v=.55+.10*np.sin(np.hypot((X-150)/118,(Y-470)/42)*19)+.04*n;im[k]=ramp(np.clip(v,0,.99),hx('7a3a2a a85a3c d08a5c ecb888 fce4bc'),.7)[k];im[dil(k)&~k]=(24,10,10)
    # cot against the back wall
    def bar(x,y,w,h):
        q=(X>=x)&(X<x+w)&(Y>=y)&(Y<y+h);im[dil(q)&~q]=(26,14,14);v=.68-.10*(X-x)/max(w,1)-.12*(Y-y)/max(h,1)+.03*n;im[q]=ramp(np.clip(v,0,.99),hx('6a5a44 9c8a6c c8b694 ecdcbc fff6e0'),.6)[q]
    q=(X>74)&(X<168)&(Y>330)&(Y<372);im[q]=ramp(np.clip(.6+.10*np.sin(X/7.+Y/9.)+.04*n,0,.99),hx('5a7a9a 8aaac4 bcd4e4 e8f4fa'),.7)[q]
    bar(70,290,102,6);bar(70,372,102,7)
    for x in range(72,170,12):bar(x,296,4,76)
    bar(66,280,6,128);bar(168,280,6,128)
    # framed picture on the side wall, seen at an angle
    p=np.array([(14,96),(46,112),(46,170),(14,166)],np.int32);cv2.fillPoly(im,[p],(60,36,20));cv2.polylines(im,[p],True,(210,160,96),2);p=np.array([(19,104),(41,116),(41,164),(19,159)],np.int32);cv2.fillPoly(im,[p],(236,222,190));cv2.ellipse(im,(30,138),(7,13),0,0,360,(212,120,60),-1);cv2.ellipse(im,(30,122),(5,8),0,0,360,(212,120,60),-1)
    # warm lamp light from the right
    g=np.exp(-(((X-262)/120)**2+((Y-190)/150)**2));k=BM<g*.55;im[k]=np.clip(im[k]*1.18+np.array([26,14,0]),0,255).astype(np.uint8)
    return im
ROOM=room()
def _chair():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,13);m=np.zeros((H,W),bool)
    def pad(cx,cy,rx,ry,p=3.,b=0.):
        q=(np.abs((X-cx)/rx)**p+np.abs((Y-cy)/ry)**p)**(1/p);k=q<1;v=.62-.24*(X-cx)/rx-.26*(Y-cy)/ry-.22*q**4+.05*n+b+.05*np.sin(X/5.);im[k]=ramp(np.clip(v,0,.99),hx('200a1c 3c1430 5c2246 7e345c a04e74 c07290 dca0b0'),.8)[k];e=k&(q>.965);im[e]=(16,4,14);nonlocal m;m|=k
    pad(262,350,50,112);back=(im.copy(),m.copy());im[:]=0;m=np.zeros((H,W),bool)
    pad(244,462,66,26,3.4);pad(276,428,30,28,3.,.04);return back,(im.copy(),m.copy())
CHB,CHF=_chair()
def _lapr():
    n=noise(H,W,2,14);m=((X>150)&(X<292)&(Y>406+.05*(X-150)+2*np.sin(X/17.))&(Y<446))|(np.hypot((X-156)/22,(Y-424)/20)<1)|((X>134+.10*(Y-430)+3*np.sin(Y/9.)*0)&(X<184+.14*(Y-430))&(Y>424)&(Y<494+3*np.sin(X/6.)));im=np.zeros((H,W,3),np.uint8);v=.62-.0085*(Y-406)*(Y<440)+.13*np.sin(X/4.2+Y/40.)*(Y>436)+.05*np.sin(X/8.+Y/7.)+.04*n-.12*(Y>=440)-.003*(X-150)*(Y<440);im[m]=ramp(np.clip(v,0,.99),ROB,.8)[m];im[m&~er(m)]=(6,16,24);return im,m
LPI,LPM=_lapr()
MOUTH=[(104,335),(104,335),(103,335),(101,337),(99,339)]
WALL=(32,290)
def splat(im,k,t,x=WALL[0],y=WALL[1],seed=1):
    """milk on the side wall, running down"""
    if k<=0:return
    r=np.random.default_rng(seed)
    for i in range(int(26*min(1,k*1.5))):
        a=r.uniform(0,6.28);d=r.uniform(4,30)*min(1,k*2)**.5;px,py=x+d*math.cos(a)*.55,y+d*math.sin(a)*1.25;mb(im,px,py,r.choice([1.6,2.4,3.4]))
    q=np.hypot((X-x)/(11*min(1,k*2)+1),(Y-y)/(20*min(1,k*2)+1))+.16*np.sin(np.arctan2(Y-y,X-x)*7+1);m=(q<1)&(X<WX-3)
    for i in range(6):
        L=min(1,max(0,k*1.0-.10*i))*(46+22*((i*37)%5)/2);px=x-10+i*4.1;w=1.7+.5*(i%2);m|=(np.abs(X-px)<w)&(Y>y)&(Y<y+L);m|=np.hypot(X-px,Y-y-L)<w+1.2
    v=.74-.02*(X-x)-.006*(Y-y);im[dil(m)&~m]=(38,60,66);im[m]=ramp(np.clip(v,0,.99),MILKP,.5)[m]
def path(s,x0,y0,x1,y1,hp):return lp(x0,x1,s),lp(y0,y1,s)-4*hp*s*(1-s)
def jet(im,t,t0,dur,p0,p1,hp=92,fl=.26,n=60,sz=1.,seed=3):
    """an arc of milk: leaves p0 from t0 for dur seconds, each drop flies fl seconds"""
    r=np.random.default_rng(seed);q=t-t0
    if q<0 or q>dur+fl+.05:return
    a,b=max(0,(q-dur)/fl),min(1,q/fl)
    if b>a:
        P=[path(u,*p0,*p1,hp+3*math.sin(u*9-t*30)) for u in np.linspace(a,b,26)];P=[np.round(P).astype(np.int32)]
        for w,c in((8,(66,72,96)),(6,(186,184,196)),(4,(236,234,234)),(2,(255,255,255))):cv2.polylines(im,P,False,c,max(1,int(round(w*sz))))
    for i in range(n):
        u=(q-r.uniform(0,dur))/fl;j=r.normal(0,3.2),r.normal(0,3.6);z=r.choice([1.6,2.4,2.4,3.4,4.6])*sz
        if 0<=u<=1:x,y=path(u,*p0,*p1,hp);mb(im,x+j[0]*u*1.6,y+j[1]*u*1.6+5*u*u,z)
        elif 1<u<1.9:                                      # bounces off the wall
            w=(u-1)*fl;x=p1[0]+abs(j[0])*30*w;y=p1[1]+j[1]*34*w+420*w*w;mb(im,x,y,1.6)
def scene(t,puke=0.,lid=1,stain=0.,mo=.8,wo=.6,sm=0.,g=(-.4,-.1),happy=False,jets=(),bot=None,dribble=0.):
    """mother in the chair, baby side on in her lap. puke 0..1"""
    im=ROOM.copy();splat(im,stain,t);im[CHB[1]]=CHB[0][CHB[1]];b=1.2*math.sin(t*1.9);mom(im,'small',252,450+b,-2+.6*math.sin(t*.9),mo,wo,sm,g);sh(im,LPM,6,5,.6);im[LPM]=LPI[LPM]
    i=0 if puke<.08 and not lid else 1 if puke<.08 else 2 if puke<.4 else 3 if puke<.75 else 4;dx=48-4*puke;dy=116+b-2*puke;kind='side'
    if happy:kind='sideH';i=int(lid)
    baby(im,kind,i,t,dx,dy,.004,rot=5*puke);a,m=MH;put(im,a,m,214,412+b,.30,6)
    im[CHF[1]]=CHF[0][CHF[1]]
    for j in jets:jet(im,t,*j)
    # motes
    for j in range(16):x,y=(j*61+t*7*(1+j%3))%300,(j*97-t*5)%400;im[int(y),int(x)]=(255,230,170)
    return im
# ------------------------------------------------ close: lap view
def _lap():
    n=noise(H,W,2,23);w=noise(H,W,34,24);v=.40+.16*np.sin((X*.62+Y*.40)/13+2.6*w)+.07*np.sin((X*.62+Y*.40)/5.+3*w)+.03*n-.24*np.clip(np.hypot((X-150)/210,(Y-240)/330)-.45,0,1);im=ramp(np.clip(v,0,.99),ROB,.8);return im
LAP=_lap()
BO=pickle.load(open('/home/claude/px/vid/saltykiss/assets_local/org.pkl','rb'))['bot'];_bm=BO['m']
def bottle(im,t,lev,dx=0,dy=0,grip=True):
    l,v=BO['l'],BO['v'];c=np.zeros((H,W,3),np.uint8);k=_bm&(l<18);c[k]=ramp(np.clip(v*.9+.12,0,.99),hx('7a4a20 b47c3c e0b06c f8dca4 fff6dc'),.7)[k];k=_bm&(l>=18)&(l<40);c[k]=ramp(np.clip(v+.06*np.sin(BO['nx']*26),0,.99),hx('4c1210 8a2a1e c4523a e88a62 fcc8a0'),.7)[k]
    b=_bm&(l>=40);g=ramp(np.clip(v*.8+.10,0,.99),hx('2c4a6c 5880a4 8cb4d0 c0dcec eaf6fc ffffff'),.7);c[b]=g[b];top_=lp(330,436,1-lev)+2.0*math.sin(t*7);ml=b&(Y>top_+.05*(X-200))&(l<146);w=ramp(np.clip(v*.62+.42,0,.99),MILKP,.7);c[ml]=w[ml];s=b&(np.abs(Y-top_-.05*(X-200))<1.2);c[s]=(255,255,255)
    for q in range(56,140,12):e=b&(np.abs(l-q)<.8)&(BO['nx']>-.1)&(BO['nx']<.45);c[e]=(40,120,150)
    for i in range(7):
        u=(t*1.4+i/7)%1;bx,by=195+22*math.sin(i*2.1)-10*u,lp(404,top_,u)
        if by>top_:cv2.circle(c,(int(bx),int(by)),2,(196,200,220),1)
    c[_bm&BO['e']]=(16,20,44);h=_bm&(BO['nx']<-.50)&(BO['nx']>-.66)&(l>62)&(l<134);c[h]=(255,255,255);A=np.float32([[1,0,dx],[0,1,dy]]);c=cv2.warpAffine(c,A,(W,H),flags=0);m=cv2.warpAffine(_bm.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,7,6,.6);o=dil(m)&~m;im[o]=(16,18,40);im[m]=c[m]
    if grip:a,m=MH;put(im,a,m,268+dx,436+dy,.72,4)
def tears(im,t,x,y,s=1):
    for sd in(-1,1):
        for j in range(2):u=(t*1.1+j*.5+.2*sd)%1;px,py=x+sd*(22+6*u)*s,y+38*u*s;M.blob(im,px,py,2.6,3.6,hx('3a6a9a 7ab4dc bce4f8 f4fdff'),(30,50,90))
# ------------------------------------------------ the stomach, cut open
SE=pk('sec');_mt=np.clip(.66+.10*noise(H,W,9,51)+.05*noise(H,W,2,52),0,.99);MT=ramp(_mt,MILKP,.8);BT_=ramp(np.clip(.50+.13*noise(H,W,7,61)+.05*noise(H,W,2,62),0,.99),hx('16300a 2a5210 4a861a 7cb42c b4da54 e4f69c'),.8)
CU=[(np.random.default_rng(i+5).uniform(0,1,4)) for i in range(44)];CH=SE['wave'][0]['Pc'];GP=(134,275)
YY0=np.arange(H)[:,None]
def sect(t,st,lev=118.,thr=1.,up=0.,flow=0.,bile=1.,sl=1.,acid=0.,glow=0.,wavex=None):
    """st baked state ; lev milk surface y ; thr thread of milk in the channel ; up 0..1 milk shooting up the gullet ; flow 0..1 milk past the gate"""
    im=st['im'].copy();lum,reg=st['lum'],st['reg'];sf=lev-up*(lev-96)*np.exp(-((X-201)/15)**2)+sl*(2.4*np.sin(X/15.+t*4.2)+1.2*np.sin(X/6.3-t*6));o=int(t*26)%H
    k=lum&(reg==0)&(Y>sf);im[k]=np.roll(np.roll(MT,o//2,0),int(6*math.sin(t*2)),1)[k];e=lum&(reg==0)&(np.abs(Y-sf)<1.4);im[e]=(255,255,255);e=k&(Y-sf<5)&(BM<.4);im[e]=(255,255,255);kk=k&~er(lum,5)&(BM<.75);im[kk]=(im[kk]*np.array([.80,.76,.84])).astype(np.uint8)
    for i,(a,b,c_,d) in enumerate(CU):                      # curds and bubbles that swirl
        x,y=lp(166,282,(a+.10*math.sin(t*(.6+c_)+i))%1),lp(lev+8,318,(b+.04*math.sin(t*1.3+i*2)-t*.05*(i%2))%1)
        if 4<x<W-4 and k[int(y),int(x)]:
            if i%3:cv2.circle(im,(int(x),int(y)),1+i%3,(196,188,204),1);im[int(y)-1,int(x)-1]=(255,255,255)
            else:mb(im,x,y,3.4)
    ch=lum&(reg==1)
    if thr>0 or flow>0:
        k=ch;w=(((X*.95+Y*.3+t*(60 if flow>0 else 16))%13)<(13 if flow>0 else 8*thr));kk=k&w;im[kk]=MT[kk]
    if up>0:
        yb=lp(130,-20,up);k=lum&(reg==3)&(Y>yb);im[k]=np.roll(MT,-int(t*330)%H,0)[k];s=k&(((Y+t*330)%19)<3);im[s]=(214,208,222)
        for i in range(10):u=(t*3.1+i/10)%1;y=lp(110,-10,u);x=192+4*math.sin(i*2+t*20)+(8 if y>84 else 0);mb(im,x,y,3.4) if y>yb else None
    if bile>0:
        k=lum&(reg==2)&(Y>398+1.5*np.sin(X/4.+t*5));im[k]=np.roll(BT_,int(t*46)%H,0)[k]
        for i in range(5):u=(t*.8+i/5)%1;x,y=lp(58,46,u),lp(400,500,u**1.2);spr(im,GRB[i%2],x,y)
        for i in range(4):u=(t*.7+i/4)%1;q=bez([(116,318),(114,340),(110,372),(92,390),(70,396)],12)[int(u*11)];im[int(q[1])-1:int(q[1])+2,int(q[0])-1:int(q[0])+2]=(236,250,170)
    if flow>0:
        rw=lp(8,41,flow);yb=ROADP[min(39,int(rw))][1]+6 if rw>21 else 270;k=lum&(reg==2)&(PU+1.2*np.sin(X/4.+t*20)<rw);g=k&(Y>398)&(BM<cl((398+60-396)/90));w=np.roll(MT,int(t*120)%H,0);im[k]=w[k];k2=k&(Y>400);gg=k2&(BM<.45);im[gg]=np.roll(BT_,int(t*46)%H,0)[gg]
        for i in range(12):
            u=(t*1.25+i/12)%1;pts=ROADP;p=pts[int(u*(len(pts)-1))]
            if p[1]<yb:mb(im,p[0]+3*math.sin(i*2.1),p[1]+3*math.cos(i*1.7),[2.4,3.4,4.6][i%3])
    elif thr>0:                                             # a single drop now and then
        u=(t*.55)%1
        if u<.7:x,y=lp(98,60,ss(u,0,.5)),lp(262,250,ss(u,0,.35))+240*max(0,u-.33);mb(im,x,y,2.4)
    if acid>0:
        for i in range(int(16*acid)):
            u=(t*1.5+i/16)%1;y=lp(250,-14,u);x=lp(214,190,ss(u,.3,.6))+9*math.sin(i*2.3+t*3)*(1-.6*u);spr(im,AC[i%3],x,y)
    if glow>0:
        d=st['mus'];k=d&(BM<glow*(.32+.22*math.sin(t*8)));mix(im,k,(255,170,96),.30);e=(dil(d,5)&~dil(d,3)&~lum);im[e]=(255,226,130) if math.sin(t*8)>-.3 else (230,150,60)
    return im
GRB=[ball(r,hx('16380a 387a14 78b428 c4e464 f6ffc0'),(8,24,6)) for r in(2.6,3.6)]
ROADP=np.concatenate([np.linspace((160,281),(100,262),10),bez([(100,262),(76,240),(52,246),(42,290)],12),np.linspace((42,296),(44,500),18)])
PU=np.argmin(np.stack([(X-p[0])**2+(Y-p[1])**2 for p in ROADP]),0)
# ------------------------------------------------ the ring, looked at from inside the stomach
def _ringbg():
    q=np.hypot((X-150),(Y-240)*.94);th=np.arctan2(Y-240,X-150);n=noise(H,W,2,33);w=noise(H,W,22,34);fo=np.sin(th*13+1.6*w+q*.012);v=.50+.20*fo*np.clip(q/170,.2,1)-.0010*(q-120)+.04*n-.12*np.clip((Y-240)/300,-1,1);return ramp(np.clip(v,0,.99),hx('30081a 5a1228 8a2236 b43a46 d65c5c ee8478 fcb09a'),.8)
RBG=_ringbg();RQ=np.hypot(X-150,(Y-240)*.94);RT=np.arctan2(Y-240,X-150);_rn=noise(H,W,2,35);_rw=noise(H,W,9,36)
@functools.lru_cache(40)
def _ring(th,op):
    im=RBG.copy();ro=lerp_(98,128,th)+2.5*np.sin(RT*5+1);rl=max(2.2,lerp_(44,5,th)*(.55+.45*op) if th<.5 else lerp_(44,5,th));mu=rl+lerp_(15,13,th);sm=mu+4
    pl=rl*(1+.16*np.sin(RT*9+.6))+1.5*np.sin(RT*9+.6);k=RQ<ro;sh(im,k,9,7,.5)
    lt=(-(X-150)*.55-(Y-240)*.83)/np.maximum(RQ,1)
    u=(RQ-sm)/np.maximum(ro-sm,1);v=.46+.17*np.sin(RQ*.95+1.6*_rw+.8*np.sin(RT*3))+.07*np.sin(RT*38+RQ*.5)+.06*_rn+.22*lt*np.sin(np.pi*np.clip(u,0,1))-.20*(u-.45)**2*2;im[k]=ramp(np.clip(v,0,.99),hx('34060e 5a0e18 861e24 b03834 cc5c4c e68c74 f8bca0'),.8)[k]
    q=k&(RQ<sm);im[q]=ramp(np.clip(.74+.08*_rn+.2*lt,0,.99),hx('7a4a3c b07c62 d8a888 f0ccac fce8d0'),.7)[q];q=RQ<mu;v=.52+.20*np.cos(RT*9+.6-np.pi)+.20*lt+.05*_rn-.25*np.clip(1-(RQ-pl)/6,0,1);im[q]=ramp(np.clip(v,0,.99),hx('5e1230 943050 c8586c ea8a8c fcb8a8 ffdccc'),.8)[q]
    q=RQ<pl;im[q]=(24,4,18);im[np.abs(RQ-pl)<1.]=(60,8,28);im[np.abs(RQ-sm)<.8]=(84,20,28);im[np.abs(RQ-mu)<.8]=(84,20,28);im[np.abs(RQ-ro)<1.2]=(255,214,190);im[(RQ-ro>=1.2)&(RQ-ro<2.8)]=(12,3,8);return im,pl
lerp_=lambda a,b,k:a+(b-a)*k
def ring(t,th,glow=0.):
    op=round((.5+.5*math.sin(t*5))*6)/6 if th<.5 else 1;im,pl=_ring(round(th*14)/14,op);im=im.copy();k=RQ<pl-1.4;w=np.roll(MT,int(t*90)%H,0);kk=k&(BM<(1.1 if th<.6 else .55));im[kk]=w[kk];s=k&(np.sin(RQ*.6+t*14)>.55);im[s]=(196,190,208)
    if th<.6:
        for i in range(9):
            u=(t*1.3+i/9)%1;a=i*2.4;d=lp(110,4,u**.7);mb(im,150+d*math.cos(a),240+d*math.sin(a),lp(6,2,u))
    else:
        for i in range(12):                              # milk piles up and bounces off
            u=(t*1.0+i/12)%1;a=i*2.4;d=26+80*abs(math.cos(math.pi*u));mb(im,150+d*math.cos(a),240+d*math.sin(a),[3.4,4.6,6.][i%3])
    if glow>0:
        q=np.abs(((RQ-t*0)-(40+70*((t*.9)%1))))<2.2;k=q&(RQ<126)&(RQ>24)&(BM<.7*glow);im[k]=(255,230,150)
    return im
# ------------------------------------------------ meters (screen)
def panel(v,x0,y0,x1,y1,cc,alarm=False):
    v[y0+3:y1+3,x0+3:x1+3]=(4,6,10);v[y0-1:y1+1,x0-1:x1+1]=(130,150,150);v[y0:y1,x0:x1]=(10,24,28) if not alarm else (52,12,18);v[y0:y0+2,x0:x1]=cc
def meter(v,t,t0,val,y=26):
    y=int(lp(-60,y,ss(t,t0,t0+.18)))
    if y<0:return
    cc=(255,84,66) if val<.25 else (255,190,70) if val<.6 else (90,224,160);panel(v,14,y,256,y+48,cc,val<.12 and int(t*5)%2);txt(v,(22,y+1),'MILK THROUGH',VT(32),(240,240,220))
    for i in range(19):xx=22+i*12;on=i<val*19-.01;v[y+32:y+43,xx:xx+9]=cc if on else (32,48,52);v[y+32:y+35,xx:xx+9]=tuple(min(255,q+44) for q in cc) if on else (24,38,42)
def gauge(v,t,t0,val,y=26):
    """his blood: 0 acid .5 right 1 alkaline"""
    y=int(lp(-80,y,ss(t,t0,t0+.18)))
    if y<0:return
    off=abs(val-.5);cc=(90,224,160) if off<.12 else (255,190,70) if off<.28 else (120,130,255);panel(v,14,y,256,y+68,cc,off>.36 and int(t*5)%2);txt(v,(22,y+1),'HIS BLOOD',VT(32),(240,240,220));w='NORMAL' if off<.12 else 'ALKALINE' if val>.5 else 'ACID';txt(v,(248,y+1),w,VT(32),cc,'ra')
    n=226
    for i in range(0,n,2):
        u=i/n;c=np.array([236,120,60])*(1-u*2)+np.array([80,220,150])*u*2 if u<.5 else np.array([80,220,150])*(2-u*2)+np.array([110,100,250])*(u*2-1);v[y+38:y+50,22+i:24+i]=c.astype(np.uint8);v[y+38:y+40,22+i:24+i]=np.clip(c+50,0,255).astype(np.uint8)
    v[y+36:y+52,134:136]=(255,255,255);x=int(22+n*val+1.2*math.sin(t*9));cv2.fillPoly(v,[np.array([(x,y+44),(x-7,y+62),(x+7,y+62)],np.int32)],(10,10,18));cv2.fillPoly(v,[np.array([(x,y+47),(x-5,y+60),(x+5,y+60)],np.int32)],(255,255,240))
# ------------------------------------------------ blood vessel
def _ves():
    n=noise(H,W,2,43);w=noise(H,W,16,44,);u=np.abs(X-150)/104;v=.42-.18*u**2+.09*w+.03*n;im=ramp(np.clip(v,0,.99),hx('26040e 460a18 6c1420 94222a b83a38'),.9);k=np.abs(X-150)>104+3*np.sin(Y/21.);a,_,_=cells(H,W,13,26,hx('6a1a34 8e2c48 b2485e d06c78 e89698'),(48,8,28),seed=8,jit=.4);im[k]=a[k];im[dil(k,5)&~k]=(250,190,170);im[dil(k,7)&~dil(k,5)]=(50,6,22);return im
VES=_ves();_vr=np.random.default_rng(9);VC=[(_vr.uniform(-88,88),_vr.uniform(),_vr.uniform(.7,1.2),int(_vr.integers(8)),i) for i in range(46)]
RCB=[[cv2.resize(q,None,fx=1.7,fy=1.7,interpolation=0) for q in L] for L in RB]
def vessel(t,al=0.,sp=120.,dripk=0.):
    im=VES.copy();k=(np.abs(X-150)<100)&(BM<.55*al);im[k]=np.clip(im[k]*.55+np.array([84,70,210])*.45,0,255).astype(np.uint8)
    for x0,q,s,ph,i in VC:y=(q*600+t*sp*s*(1.15-(x0/110)**2*.5))%600-40;spr(im,RCB[1 if i%5==0 else 0][(ph+int(t*3+i))%8],150+x0+3*math.sin(t*2+i),y)
    for i in range(int(18*(1-al)+3)):u=(t*.45+i*.137)%1;x=150+84*math.sin(i*2.7);y=lp(-10,530,u);spr(im,AC[i%3],x,y)
    if dripk>0:
        for i in range(int(30*dripk)):u=(t*.7+i*.21)%1;x=150+90*math.sin(i*1.9);cv2.circle(im,(int(x),int(lp(-10,530,u))),2+i%3,(180,226,250),1)
    return im
# ------------------------------------------------ ultrasound of the thick muscle
_ur=np.random.default_rng(3)
def _us():
    r=np.hypot(X-150,(Y-20));an=np.arctan2(X-150,Y-20);sec=(np.abs(an)<.66)&(r>58)&(r<452)
    sp=np.abs(noise(H,W,1.5,71)+1j*noise(H,W,1.5,72));sp=sp/sp.mean()
    al=(X-128)*.965+(Y-262)*.26;pe=-(X-128)*.26+(Y-262)*.965;q=np.abs(al)/66;env=np.clip(1-q**4,0,1)**.5
    g=.30+.10*noise(H,W,16,73)+.05*np.sin(Y/9.+noise(H,W,20,74)*3);g=np.where((Y<150),.42+.12*np.sin(Y/5.),g)
    mu=(np.abs(pe)<38*env)&(q<1);g=np.where(mu,.12,g);rim=np.abs(np.abs(pe)-38*env)<2.4;g=np.where(rim&(q<1.0),.72,g);muc=(np.abs(pe)<9*env)&(q<1.04);g=np.where(muc,.62,g);ln=(np.abs(pe)<1.6)&(q<1.1);g=np.where(ln,.98,g)
    d=np.hypot((X-236)/54,(Y-282)/62);g=np.where(d<1,.07+.10*(noise(H,W,3,75)>1.),g);g=np.where((np.abs(d-1)<.06)&~mu,.70,g)
    d=np.hypot((X-48)/24,(Y-238)/22);g=np.where(d<1,.85-.3*d,g);sd=(X<62)&(X>32)&(Y>258);g=np.where(sd,g*.45,g)
    g=g*(1.15-.0011*(Y-60));return g,sp,sec,mu
UG,US,USEC,UMU=_us();UP=hx('04060c 101620 202c3a 3a4c5e 5c7488 86a2b4 b8d0dc f0faff')
def scan(t,hl=0.):
    s=np.roll(np.roll(US,int(t*9)%5,0),int(t*7)%7,1);v=UG*(.45+.62*s);sw=((t*.8)%1)*1.4-.7;an=np.arctan2(X-150,Y-20);v=v+.10*np.exp(-((an-sw)/.05)**2);im=ramp(np.clip(v*USEC,0,.99),UP,.7);im[~USEC]=(4,6,12)
    if hl>0:k=dil(UMU,5)&~er(UMU,3)&(BM<hl*(.75+.2*math.sin(t*8)));im[k]=np.clip(im[k]*.45+np.array([255,170,50])*.6,0,255).astype(np.uint8)
    for y in range(80,470,30):im[y:y+2,286:293]=(120,150,170)
    return im
def _calpt(s):return 128+s*0+.26*0,262
CA=(137.,227.);CB=(130.,253.)
def calip(v,p,q):
    a,b=np.array(p(*CA)),np.array(p(*CB))
    def plus(c,s=8):
        for w,cc in((5,(20,16,6)),(2,(255,228,80))):cv2.line(v,(int(c[0]-s),int(c[1])),(int(c[0]+s),int(c[1])),cc,w);cv2.line(v,(int(c[0]),int(c[1]-s)),(int(c[0]),int(c[1]+s)),cc,w)
    k=ss(q,.12,.5);e=a*(1-k)+b*k
    for i in range(0,int(12*k)+1):z=a+(b-a)*i/12;v[int(z[1])-1:int(z[1])+1,int(z[0])-1:int(z[0])+1]=(255,240,140)
    plus(a);plus(e)
# ------------------------------------------------ the operation
EX=pk('ext');AX=EX['axis']
def _drape(p='06302e 0c4844 14645c 1e8276 34a090 5cbea8 98dcc6',s=5):
    n=noise(H,W,2,s);w=noise(H,W,30,s+1);v=.42+.18*np.sin((X*.5+Y*.7)/24+3*w)+.09*np.sin((X*.9-Y*.4)/11+3*w)+.05*((X.astype(int)+Y.astype(int))%2)+.02*n;return ramp(np.clip(v,0,.99),hx(p),.8)
DRP=_drape()
def _op():
    im=DRP.copy();q=np.hypot((X-146)/150,(Y-250)/212)+.03*np.sin(np.arctan2(Y-250,X-146)*7);hole=q<1;im[(q<1.07)&~hole]=(im[(q<1.07)&~hole]*.55).astype(np.uint8);z=np.zeros_like(im);z[:]=(30,8,18)
    for k,f in(('panc',.62),('liver',.72),('gut',1.)):m=EX[k]['m'];z[m]=(EX[k]['im'][m]*f).astype(np.uint8)
    im[hole]=z[hole];im[(q>.985)&(q<1.015)]=(10,34,34);return im,hole
OPB,OPH=_op();_C=np.array([112.,262.]);_u=np.array([.60,.80]);_u/=np.linalg.norm(_u)   # long axis of the olive on screen
_al=(X-112)*_u[0]+(Y-262)*_u[1];_pe=-(X-112)*_u[1]+(Y-262)*_u[0]+.0032*_al**2-4;_on=noise(H,W,1.6,81);_ow=noise(H,W,8,82)
_om=EX['gut']['m']&(np.hypot(_al/72,_pe/60)<1)
k=_om&(np.sin(_al*.62+.9*_ow)>.72)&(BM<.5);OPB[k]=(OPB[k]*.86).astype(np.uint8)
for s,pts in((1,[(150,214),(136,238),(144,262),(130,286)]),(2,[(170,300),(150,304),(136,322),(116,322)]),(3,[(72,214),(82,236),(74,258),(84,280)])):
    q=[np.round(bez(pts,20)).astype(np.int32)];cv2.polylines(OPB,q,False,(150,30,44),2);cv2.polylines(OPB,[q[0]-1],False,(236,120,110),1)
def op(t,cut,opn,tool=1.):
    """cut 0..1 line drawn along the muscle ; opn 0..1 muscle edges apart, inner lining bulging whole"""
    im=OPB.copy();L=52;a0,a1=-L,-L+2*L*cut;w=1.4+21*opn;e=np.sqrt(np.clip(1-((_al-(a0+a1)/2)/max((a1-a0)/2,1))**2,0,1));hw=w*e;q=np.abs(_pe)/np.maximum(hw,.01);k=(q<1)&(_al>a0)&(_al<a1)
    if cut>.02:
        rim=(np.abs(_pe)<hw+5*opn+1.5)&(_al>a0-3)&(_al<a1+3)&~k;v=.52+.18*np.sin(_al*.9+_ow)+.08*_on-.10*_pe/12;im[rim]=ramp(np.clip(v,0,.99),hx('4a0c16 7c1a22 aa3030 d0564a ee8a72 fcbca0'),.8)[rim]
        im[k]=(60,10,20)
        if opn>.05:
            z=np.sqrt(np.clip(1-q**2,0,1));v=.42+.36*z-.30*_pe/np.maximum(hw,1)*.6-.004*_al+.05*_on+.06*np.sin(_al*.33+t*3);im[k]=ramp(np.clip(v,0,.99),hx('7a2a3c b0506a dc8494 f4b0b0 ffd6cc fff2ea'),.8)[k];g=k&(np.abs(_pe+hw*.38)<1.6)&(np.sin(_al*.16)>-.2);im[g]=(255,255,250);im[(np.abs(q-1)<.10)&(_al>a0)&(_al<a1)]=(58,8,20)
    pos=lambda a,p:(112+a*_u[0]-p*_u[1],262+a*_u[1]+p*_u[0])
    if tool>0:
        if opn<.05:   # fine blade follows the line
            x,y=pos(a1,0);x+=(1-tool)*80;y+=(1-tool)*-80;blade(im,x,y)
        else:
            for s in(-1,1):x,y=pos(2,s*(w-1));spread(im,x,y,s,tool)
    return im
def blade(im,x,y):
    P=lambda L:np.round(np.array([(x+a,y+b) for a,b in L])).astype(np.int32);cv2.fillPoly(im,[P([(0,0),(8,-20),(30,-44),(37,-36),(20,-10)])],(16,22,34));cv2.fillPoly(im,[P([(1,-1),(9,-19),(30,-42),(33,-38),(17,-10)])],(212,226,236));cv2.fillPoly(im,[P([(1,-1),(9,-19),(30,-42),(22,-26)])],(255,255,255))
    cv2.line(im,(int(x+33),int(y-40)),(int(x+170),int(y-180)),(16,22,34),15);cv2.line(im,(int(x+33),int(y-40)),(int(x+170),int(y-180)),(142,160,176),11);cv2.line(im,(int(x+31),int(y-43)),(int(x+168),int(y-183)),(232,242,248),4)
def spread(im,x,y,s,k):
    """blunt spreader tip"""
    d=-s;o=(1-k)*90;x+=d*o;y-=d*o;Q=[(x,y),(x+d*20,y-d*22),(x+d*66,y-d*88),(x+d*150,y-d*190)]
    for w,c in((13,(14,20,32)),(9,(134,152,170)),(3,(236,244,250))):cv2.polylines(im,[np.round(bez(Q,16)).astype(np.int32)],False,c,w)
    cv2.circle(im,(int(x),int(y)),7,(14,20,32),-1);cv2.circle(im,(int(x),int(y)),5,(176,194,208),-1);cv2.circle(im,(int(x)-2,int(y)-2),2,(255,255,255),-1)
# ------------------------------------------------ theatre, drip, spill
def theatre(t,g=0.):
    return THB.copy()
def _thb():
    im=_drape('0a1a3a 10284e 183a66 245082 386c9e 5a8ebc 90b8d8',15);g=np.exp(-(((X-150)/130)**2+((Y-120)/190)**2));k=BM<g*.8;im[k]=np.clip(im[k]*1.25+22,0,255).astype(np.uint8);return im
THB=_thb()
def breathp(v,t,t0,tstop,y=26):
    """breathing trace: waves, then none"""
    y=int(lp(-60,y,ss(t,t0,t0+.18)))
    if y<0:return
    off=t>tstop;cc=(255,84,66) if off else (90,224,160);panel(v,14,y,256,y+58,cc,off and int(t*5)%2);txt(v,(22,y+1),'BREATHING',VT(32),(240,240,220));P=[]
    for i in range(228):
        T=t-(228-i)/80;a=1-ss(T,tstop-.5,tstop+.05);P.append((21+i,int(y+44-9*a*math.sin(T*7.5))))
    cv2.polylines(v,[np.array(P,np.int32)],False,tuple(int(q*.4) for q in cc),4);cv2.polylines(v,[np.array(P,np.int32)],False,cc,2)
def drip(v,t,q):
    """bag over the baby, screen space"""
    y=int(lp(-190,100,ss(q,0,.25)))+int(1.5*math.sin(t*2));I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(14,20,32);x=172;d.line((x+36,0,x+36,y),fill=(150,166,180),width=4);d.rounded_rectangle((x,y,x+72,y+116),10,fill=(214,234,244),outline=ol,width=2);l=y+18+int(6*q);d.rectangle((x+4,l,x+68,y+108),fill=(120,190,228));d.rectangle((x+4,l,x+68,l+2),fill=(240,252,255));d.rectangle((x+8,y+10,x+12,y+104),fill=(250,254,255))
    d.rectangle((x+16,y+44,x+56,y+84),fill=(250,250,244),outline=(90,120,140));d.rectangle((x+20,y+50,x+52,y+53),fill=(80,140,180));d.rectangle((x+20,y+59,x+46,y+61),fill=(150,170,180));d.rectangle((x+20,y+67,x+50,y+69),fill=(150,170,180))
    d.rectangle((x+28,y+116,x+44,y+154),fill=(220,238,246),outline=ol);d.rectangle((x+30,y+140,x+42,y+152),fill=(120,190,228));v[:]=np.array(I);u=(t*2.6)%1;cv2.circle(v,(x+36,int(lp(y+120,y+140,u*u))),3,(40,110,170),-1)
    P=[np.round(bez([(x+36,y+154),(x+40,y+200),(x-10,y+190),(x-30,y+250),(x+30,VH+10)],20)).astype(np.int32)]
    for w,c in((6,(14,20,32)),(4,(170,214,236)),(1,(250,255,255))):cv2.polylines(v,P,False,c,w)

TAB2=TAB.copy();_s=36
for _i,_h in((36,'101c40 1c3468 30569a 5080c4 7ca8e0 a8ccf2 d0e6fa f0f8ff'),(39,'5a2a10 a05a1c d8943c f4c068 fce4a4 fff8dc')):
    _q=hx(_h);TAB2[_i]=_q[np.minimum(np.arange(16)*len(_q)//int(NN[_i]),len(_q)-1)]
def other(d):
    pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BM-.5)*.75),0,n-1).astype(np.intp);return TAB2[pid,l].astype(np.uint8),pid!=255
BC['other']=[other(d) for d in BA['face']]
def dribble(im,q):
    """a small spill over the chin"""
    if q<=0:return
    L=46*ss(q,0,.7);x0,y0=166,287;P=[(x0+2*math.sin(j*.5)+j*.25,y0+j*L/12) for j in range(13)];P=[np.round(P).astype(np.int32)]
    for w,c in((8,(110,84,92)),(6,(214,206,210)),(4,(255,255,252))):cv2.polylines(im,P,False,c,w)
    mb(im,P[0][-1][0],P[0][-1][1]+1,4.6)
    u=max(0,(q-.6))
    if u>0:k=np.hypot((X-172)/(4+20*min(1,u*1.6)),(Y-346)/(3+9*min(1,u*1.6)))+.08*np.sin(X*.7+Y)<1;im[dil(k)&~k]=(110,110,140);im[k]=MT[k]
WOOD=None
def _wood():
    n=noise(H,W,2,91);w=noise(H,W,40,92);v=.40+.10*np.sin(Y*.42+5*w+1.2*np.sin(X/60))+.03*n+.16*np.exp(-(((X-90)/120)**2+((Y-150)/150)**2));im=ramp(np.clip(v,0,.99),hx('1a0c10 34181c 562a26 7c4232 a26044 c88860'),.85)
    for x in(74,150,226):im[:,x:x+2]=(18,8,12);im[:,x+2]=(150,96,70)
    return im
WOOD=_wood()
GRP=hx('1c3c08 3a6a10 62981c 92c430 c4e660 f2ffb8')
def puddle(im,cx,cy,k,t,pal,seed=0):
    if k<=0:return
    th=np.arctan2((Y-cy)/.72,X-cx);r=np.hypot(X-cx,(Y-cy)/.72);R=62*k*(1+.10*np.sin(th*3+seed)+.07*np.sin(th*5+1+seed)+.05*np.sin(th*9+2));m=r<R;sh(im,m,5,4,.55);d=(R-r)/8
    v=.72-.30*np.exp(-d*1.4)*((X-cx)*.4+(Y-cy)*.8>0)+.10*np.exp(-d*1.0)*((X-cx)*.4+(Y-cy)*.8<0)+.05*np.sin(r*.35-t*8)*np.exp(-r/50)+.03*noise(H,W,9,51);im[m]=ramp(np.clip(v,0,.99),pal,.7)[m];im[dil(m)&~m]=tuple(int(q*.5) for q in pal[0]);g=m&(np.hypot((X-cx+24*k)/(17*k+1),(Y-cy+20*k)/(5*k+1))<1);im[g]=(255,255,255)
    for j in range(5):a=j*1.3+seed;x,y=cx+82*k*math.cos(a),cy+60*k*math.sin(a);M.blob(im,x,y,3+j%3*2,2.4+j%3*1.5,pal,tuple(int(q*.5) for q in pal[0]))
def dropin(im,cx,cy,q,pal):
    """a drop falls into the puddle and throws a crown"""
    if q<0:
        y=cy+q*900
        if y>-20:M.blob(im,cx,y,9,13,pal,tuple(int(z*.5) for z in pal[0]))
    elif q<.55:
        for j in range(13):a=-math.pi*j/12;v=70+22*(j%3);x=cx+math.cos(a)*v*q*1.5;y=cy+math.sin(a)*v*q*2.4+480*q*q;M.blob(im,x,y,3+j%2,3+j%2,pal,tuple(int(z*.5) for z in pal[0]))
        cv2.ellipse(im,(int(cx),int(cy)),(int(10+110*q),int(7+76*q)),0,0,360,(255,255,255),2)
# window in the suit onto his stomach
_wm=BC['wide'][1][1]&np.isin(BA['wide'][1]['pid'],(36,39,34));WIN=er(_wm,9)&(np.hypot((X-150)/60,(Y-300)/62)<1.4)
WBG=bgd('080a18 0e1226 161c38 20294c 2c3862',19,(150,300,60))
def windowed(im,k,t,full=1.):
    w=WIN&(np.hypot((X-150)/47,(Y-300)/60)<k)
    if not w.any():return
    J=WBG.copy();put(J,EX['sliver']['im'],EX['sliver']['m'],146,309,.56,0,None,((20,20,50),.45));g=1+.03*math.sin(t*5);put(J,EX['sgut']['im'],EX['sgut']['m'],146,309,.56*g);im[w]=J[w];e=dil(w)&~w;im[e]=(160,236,240);e=dil(w,5)&~dil(w);im[e]=(20,50,70)
