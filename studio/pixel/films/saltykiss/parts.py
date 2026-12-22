import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
AD='/home/claude/px/vid/saltykiss/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
sys.path.insert(0,'/home/claude/px/vid/saltykiss')
from facep import paint
X,Y=X_,Y_;BT=np.tile(B8+.5,(66,38))[:H,:W]
BA=_l('baby');PAL=BA.pop('PAL');MOM=_l('mom')[0];GA=_l('gate');SE=_l('sec');OR=_l('org')
spr=M.spr;G=(224,150,40);TEAL=(20,170,140);BLUE=(50,130,220)
TX=(18,16,24)
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
# ------------------------------------------------ baby maps to colour
TAB=np.zeros((256,16,3));NN=np.ones(256)
for i,p in PAL.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(16),len(p)-1)]
SKP=PAL[30]
def bcol(d):
    pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BT-.5)*.75),0,n-1).astype(np.intp);return TAB[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()}
def warp(a,m,sx,sy,cx,cy,dx=0,dy=0,rot=0.):
    A=cv2.getRotationMatrix2D((cx,cy),rot,1.);A=np.diag([sx,sy])@A;A[0,2]+=cx*(1-sx)+dx;A[1,2]+=cy*(1-sy)+dy
    return cv2.warpAffine(a,A,(W,H),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
def baby(im,kind,i,t,dx=0,dy=0,br=.006,rot=0.):
    a,m=BC[kind][i];s=1+br*math.sin(t*3.4);cy=500 if kind!='face' else 520;a,m=warp(a,m,1.,s,150,cy,dx,dy,rot);sh(im,m,8,7,.62);im[m]=a[m];return m
def blinkidx(t,sleepy=False):
    q=(t+.35)%2.6;return 2 if q<.11 else 1 if q<.17 or sleepy else 0
# ------------------------------------------------ nursery at night
def nursery():
    st=(np.sin(X/300*2*np.pi*11)>.1);v=.30+.05*st+.03*noise(H,W,2,3)-.06*(Y/520)+.52*np.exp(-(((X-26)/84)**2+((Y-196)/120)**2));im=ramp(np.clip(v,0,.99),hx('1c1024 30193a 4a2648 6c384e 965450 c07c56 e4ac6c f8dc9c'),.9)
    for x in range(14,300,27):
        for y in range(18+(x//27%2)*18,520,38):
            k=np.abs(X-x)+np.abs(Y-y)<3.2;im[k]=np.clip(im[k]*1.35+10,0,255).astype(np.uint8)
    # lamp on a little table
    d,u=polyd(X,Y,[(24,262),(24,330)]);k=d<4;im[k]=(120,70,44)
    k=(np.abs(X-24)<18+(Y-186)*.32)&(Y>186)&(Y<262);v=.62+.30*np.exp(-((X-20)/16)**2)-.10*np.abs(X-24)/36+.04*np.sin(X*1.1);im[k]=ramp(np.clip(v,0,.99),hx('a05028 d88440 f4b860 fcdc90 fff4cc fffdf0'),.7)[k];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o&~k]=(46,18,20)
    k=(Y>330);v=.40+.10*np.sin(Y*.5+2*noise(H,W,40,5))-.0008*(Y-330)+.03*noise(H,W,2,7);im[k]=ramp(np.clip(v,0,.99),hx('2a1414 46221c 6a3826 8e5234 b27448 d09a64'),.8)[k];im[(Y>330)&(Y<332)]=(220,160,96)
    return im
NUR=nursery()
def toy(kind,pal,r=9):
    n=2*r+7;c=n//2;y,x=np.mgrid[0:n,0:n]-float(c);th=np.arctan2(y,x);q=np.hypot(x,y)
    if kind==0:R=r*(.62+.38*np.cos(5*(th+math.pi/2))) ;d=q/np.maximum(R,1)
    elif kind==1:d=np.where(np.hypot(x-r*.45,y+r*.1)<r*.78,2,q/r)
    else:d=np.minimum(np.minimum(np.hypot(x+r*.52,y-1)/(r*.5),np.hypot(x-r*.52,y-1)/(r*.5)),np.hypot(x,y+r*.22)/(r*.62));d=np.where(y>r*.32,2,d)
    v=.62-.030*(x+y)*9/r*.8;a=np.zeros((n,n,4),np.uint8);k=d<1;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;a[o]=(34,14,34,255);a[k,:3]=ramp(np.clip(v,0,.99),hx(pal),.6)[k];return a
TOY=[toy(0,'a86a1c e0a030 fcd468 fff4bc',11),toy(1,'5a7ab0 90b0d8 c8dcf0 fbfdff',11),toy(2,'b06a80 dc98a4 f6c8cc fff0ee',12),toy(0,'3a8a80 60b8a4 a0dcc8 e4faf0',9)]
def mobile(im,t):
    cv2.line(im,(70,0),(70,64),(60,34,44),2);w=.10*math.sin(t*1.1)
    ex=[(70+s*44*math.cos(w),64+s*44*math.sin(w)) for s in(-1,1)];cv2.line(im,tuple(int(v) for v in ex[0]),tuple(int(v) for v in ex[1]),(60,30,30),4);cv2.line(im,tuple(int(v) for v in ex[0]),tuple(int(v) for v in ex[1]),(206,150,96),2)
    for i,(k,L) in enumerate(((-1,46),(-.28,70),(.36,36),(1,64))):
        x0,y0=70+k*44*math.cos(w),64+k*44*math.sin(w);a=.13*math.sin(t*1.7+i*1.4);x,y=x0+L*math.sin(a),y0+L*math.cos(a);cv2.line(im,(int(x0),int(y0)),(int(x),int(y)),(214,190,180),1);spr(im,TOY[i],x,y+8)
def star4(im,x,y,r,c=(255,255,255)):
    x,y,r=int(x),int(y),int(r)
    if r<1:return
    cv2.line(im,(x-r,y),(x+r,y),c,1);cv2.line(im,(x,y-r),(x,y+r),c,1)
    if r>3:cv2.circle(im,(x,y),1,(255,255,255),-1)
# ------------------------------------------------ mother
FB=[int(v) for v in (lambda ys,xs:(ys.min()-2,ys.max()+3,xs.min()-2,xs.max()+3))(*np.nonzero(MOM['face']))]
@functools.lru_cache(200)
def _mom(o,wo,sm,gx,gy):
    z=(slice(FB[0],FB[1]),slice(FB[2],FB[3]));f=MOM['face'][z];r=MOM['im'].copy();b=np.clip(MOM['im'][z]*1.10+6,0,255);r[z]=np.where(f[...,None],paint(b,MOM['P'][z],f,o=o,worry=wo,smile=sm,gaze=(gx,gy)),MOM['im'][z]);return r
LIP=(113,249)
def mom(im,x,y,rot=0.,o=.03,wo=0.,sm=.3,g=(0,0)):
    """lips land on x,y"""
    q=lambda v,n:round(v*n)/n;a=_mom(q(o,8),q(wo,5),q(sm,5),q(g[0],10),q(g[1],10));m=MOM['m'];A=cv2.getRotationMatrix2D((250,420),rot,1.);A[0,2]+=x-LIP[0];A[1,2]+=y-LIP[1]
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;sh(im,m,7,-6,.62);im[m]=a[m];return A@np.array([LIP[0]-3,LIP[1],1.])
_hv=(HA@np.array([.3,.59,.11]))/255.;_hb=np.tile(B8,(HA.shape[0]//8+1,HA.shape[1]//8+1))[:HA.shape[0],:HA.shape[1]]
def rampx(v,p,b):return p[np.clip((np.clip(v,0,.99)*len(p)+b*.8).astype(int),0,len(p)-1)].astype(np.uint8)
MSK=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e');ROB=hx('2a0c18 481828 6a2a3c 8c4054 ac5a6c c67a86 da9aa0 e8b8b8 f4d4d0 fceae4')
def _mhand():
    h,w=HMk.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);al=(xx-150)*.80+(yy-150)*.52;im=rampx(_hv*.98-.04,MSK,_hb);m=HMk.copy();s=(cv2.dilate(HMk.astype(np.uint8),np.ones((25,25)))>0)&(al>58);nr=(xx-150)*-.52+(yy-150)*.80
    v=.50-.010*nr*-1*-1+.13*np.sin(al/5.2+.05*nr*nr/9)+.06*np.sin(al/2.6+1)-.25*np.exp(-(al-58)/5);im[s]=rampx(v,ROB,_hb)[s];m|=s;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(34,8,20);e=s&(np.abs(al-59)<1.2);im[e]=(250,226,220);return im,m|o
MH=_mhand()
# ------------------------------------------------ chips
def chip(v,t,t0,t1,st,name,x=14,y=26):
    """which door are we looking at: icon + place"""
    if t<t0 or t>t1:return
    y=int(lp(-50,y,ss(t,t0,t0+.15)-ss(t,t1-.12,t1)));w=54+13*len(name);h=36;col=(70,240,190) if st==1 else (255,96,72)
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(16,22,40);v[y:y+2,x:x+w]=col;v[y+3:y+h-1,x+2:x+36]=(30,40,66)
    s=SE['ico'][.8][st];n=s.shape[0];q=s[(n-32)//2:(n+32)//2];k=q[...,3]>0;z=v[y+2:y+34,x+19-n//2:x+19-n//2+n];z[k]=q[...,:3][k];txt(v,(x+43,y+h//2+2),name,VT(32),col if st!=1 or int(t*4)%2 else (200,255,236),'lm')
def rotico(st,s,q):a=SE['ico'][s][st];return np.rot90(a,q).copy()
# ------------------------------------------------ skin scene
SK=SE['skin'];SC=SK['C'];_a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SC,axis=0),axis=1))]
def cat(l):i=np.searchsorted(_a,l);i=min(i,len(SC)-1);return SC[i]
def drop(im,x,y,r,pal='0c3a70 2470b4 5aaee6 a8e0fc f4fdff'):M.blob(im,x,y,r,r*1.05,hx(pal),(10,24,54))
PORE=(150,88)
def skin(t,salty=0.,pile=0.,sw=1.,fr=.45):
    im=SK['im'].copy();k=SK['cut'];z=(SK['l']-t*62)%30;b=k&(z<5);im[b]=np.clip(im[b]*.55+np.array([190,236,255])*.5,0,255).astype(np.uint8);im[k&(z>=5)&(z<6.5)]=(20,70,140)
    n=int(_a[-1]/30)
    for i in range(n):
        l=(i*30+t*62)%_a[-1];p=cat(l);x,y=int(p[0]),int(p[1]);w=_a[-1]-l
        if not(0<=y<H):continue
        if not k[y,x]:continue
        if w<240 and i%4 and salty<.5:continue       # healthy: most salt has gone back before the pore
        spr(im,SE['salt'][1 if w>110 else 0][(i*3+int(t*5))%8],x+(1.5 if i%2 else -1.5),y)
    # sweat comes out of the pore
    q=(t*.9)%1;r=2+7*ss(q,0,.8);tp=SK['top']
    drop(im,PORE[0]+1,PORE[1]-r*.7,r+.5)
    for j,s in enumerate((-1,1,-1,1)):
        u=(t*.33+j*.25)%1;x=150+s*(8+46*u*(1+.3*j%2));y=tp[60,int(cl(x,2,W-3))] if False else top(x);drop(im,x,y-3*(1-u*.6),5*(1-u)+1.2)
    if pile>0:
        r=np.random.default_rng(6);n=int(46*pile)
        for i in range(n):
            s=(-1)**i;d=4+abs(r.normal(0,46));x=150+s*d;a=cl(pile*46-i,0,1);z_=i%3;sz=2 if i%7==0 else 1 if i%3==0 else 0;y=top(x)-(3+3*sz)-r.uniform(0,9)*math.exp(-d/26)
            if 4<x<W-4:spr(im,SE['crys'][sz][z_] if a>.6 else SE['salt'][2][z_],x,y+lp(-14,0,a) if False else y)
        for i in range(9):
            q=(t*1.3+i*.37)%1.6
            if q<.3:x=150+(-1)**i*(10+13*i%70);star4(im,x,top(x)-10-(i*7)%9,7*math.sin(math.pi*q/.3))
        for i in range(12):   # salt pushed out of the pore
            u=(t*1.15+i/12)%1;an=-math.pi/2+(-1)**i*(.35+.10*(i%5));x=150+math.cos(an)*70*u;y=82+math.sin(an)*58*u+78*u*u;
            if y<top(x):spr(im,SE['salt'][1+(i%2)][(i+int(t*9))%8],x,y)
    return im
def top(x):return 86+4*math.sin(x/23+.6)+2.4*math.sin(x/9.)
# ------------------------------------------------ duct wall
DU=SE['duct'];_w=ramp(np.clip(.40+.10*noise(H,W,9,4,.35)+.05*noise(H,W,2,8)+.14*np.cos((X-138)/40),0,.99),hx('0a1c44 103470 1c5498 3478c0 5ca4dc 98d0f4'),.8)
GY=[(sd,cy) for sd,off in((-1,0),(1,33)) for cy in range(33-off-66*0,560,66)]
_dr=np.random.default_rng(9);DS=[(_dr.uniform(-40,40),_dr.uniform(),_dr.uniform(.8,1.2),int(_dr.integers(8)),int(_dr.integers(1,3)),i) for i in range(64)]
def duct(t,bad=0,v=95.):
    im=DU['im'].copy();o=int(t*v)%H;w=np.roll(_w,-o,0);k=DU['lum'];im[k]=w[k];e=k&(np.abs(X-150)>49.5);im[e]=(16,40,84)
    pul=.5+.5*math.sin(t*9)
    for sd,cy in GY:spr(im,rotico(2 if bad else 1,.8,1 if sd<0 else 3),150+sd*56,cy)
    for x0,q,s,ph,sz,i in DS:
        T_=(q*7.+t*s*.62)%(7. if bad else 4.2);sd=1 if x0>0 else -1;y=540-T_*v*1.5
        g=[c for a,c in GY if a==sd];gy=g[1+i%6];tg=(540-gy)/(v*1.5)
        if bad:
            x=150+x0*.95+3*math.sin(t*3+i);d=T_-tg
            if abs(d)<.34 and i%2:x=150+sd*(38-34*abs(d)/.34*.5);y=gy+(d*v*.7)
            if y<-10:continue
        elif T_<tg-.18:x=150+x0+3*math.sin(t*3+i)
        else:
            u=(T_-tg+.18)/1.15
            if u>1:continue
            k_=ss(u,0,.18);x=lp(150+x0,150+sd*40,k_) if u<.18 else 150+sd*lp(40,150,(u-.18)/.82);y=lp(y if u<.18 else gy,gy,k_)
        spr(im,SE['salt'][sz+(i%5==0)][(ph+int(t*7))%8],x,y)
        if not bad and T_>tg-.05 and T_<tg+.2:star4(im,150+sd*56,gy,5)
    return im
# ------------------------------------------------ the gate, big
def gbg():
    v=.34+.09*noise(H,W,12,5,2)+.04*noise(H,W,2,6)+.22*np.exp(-(((X-150)/80)**2+((Y-90)/110)**2));im=ramp(np.clip(v,0,.99),hx('0a1c44 103470 1c5498 3478c0 5ca4dc 98d0f4'),.8)
    k=Y>232;v=.36+.09*noise(H,W,9,7,2)+.05*noise(H,W,1.6,8)-.0004*(Y-232)+.10*np.exp(-(((X-150)/70)**2+((Y-330)/70)**2));im[k]=ramp(np.clip(v,0,.99),hx('30102c 541c40 7c2e54 a44866 c86e7c e69c98 fccaba'),.9)[k]
    r=np.random.default_rng(4)
    for i in range(26):x0,y0=r.uniform(-60,W),r.uniform(330,H);p=[np.round(bez([(x0,y0),(x0+60,y0+r.uniform(-18,18)),(x0+130,y0+r.uniform(-18,18))],12)).astype(np.int32)];cv2.polylines(im,p,False,(70,18,50),3);cv2.polylines(im,p,False,(230,150,150),1)
    for x,y,a in((40,372,.3),(262,392,-.3),(60,470,.1),(236,474,.2)):M.blob(im,x,y,20,9,hx('6d2a12 97431a c46a28 e6963f f8c56a ffe6a4'),(44,12,14),rot=a,fn=lambda U,V,v:np.where((np.abs(V)<.62)&(((U*7+.35*np.sin(V*5))%1.)<.34)&(np.abs(U)<.84),v-.34,v+.08))
    return im
GBG=gbg();GYO=90     # sprite top row on the canvas; membrane middle at row 124+GYO
_mm=np.zeros((H,W),bool);_mm[GYO:GYO+300]=GA['mem'][1];_mi=np.zeros((H,W,3),np.uint8);_mi[GYO:GYO+300]=GA['mem'][0];GBM=GBG.copy();sh(GBM,_mm,6,4,.6);GBM[_mm]=_mi[_mm]
_vp=(np.abs(X-150)<44)&(Y>GYO+52)&(Y<GYO+190)
GBM[_vp&~_mm]=(GBM[_vp&~_mm]*.45).astype(np.uint8);_pv=ramp(np.clip(.25+.55*np.exp(-((X-150)/16)**2),0,.99),hx('081230 0e2a5c 1c5a9c 48a4dc a8ecff f4ffff'),.8)
_gr=np.random.default_rng(21);GS=[(_gr.uniform(-120,120),_gr.uniform(),_gr.uniform(.8,1.25),int(_gr.integers(8)),i) for i in range(34)]
def gate(t,k,bad=0.,flow=1.,shx=0.,glow=0.):
    """k opening ; bad 0..1 share of the broken look"""
    im=GBM.copy();op=k>.35
    if k>.05:
        w=30*k;m=(np.abs(X-150)<w)&(Y>GYO+50)&(Y<GYO+196);z=np.roll(_pv,0);im[m]=z[m];s=m&(((Y-t*150)%22)<4)&(np.abs(X-150)<w*.42);im[s]=(214,250,255)
    a,m=GA['g'][int(round(cl(k)*7))];h=int(round(shx));M_=np.zeros((H,W),bool);A_=np.zeros((H,W,3),np.uint8)
    def lay(a,m,keep=None):
        mm=np.roll(m,h,1);aa=np.roll(a,h,1)
        if keep is not None:mm=mm&keep
        im[GYO:GYO+300][mm]=aa[mm]
    if bad<1:lay(a,m)
    if bad>0:lay(*GA['bad'],None if bad>=1 else (BT[:300]<bad))
    for x0,q,s,ph,i in GS:
        T_=(q*3+t*s*.8*flow)%3;tx=150+(x0/120)*7
        if op and i%6<4:
            if T_<1.2:u=T_/1.2;x=lp(150+x0,tx,ss(u,.1,1));y=lp(-10,GYO+48,u)
            elif T_<1.9:u=(T_-1.2)/.7;x=tx;y=lp(GYO+48,GYO+205,u)
            else:u=(T_-1.9)/1.1;x=lp(tx,150+x0*1.2,u);y=lp(GYO+205,540,u**.9)
        else:
            u=T_/3;x=150+x0*(1-.75*math.sin(math.pi*u)**2);y=GYO+34-abs(math.cos(math.pi*u*2+i))*130*(.4+.6*q)
            if not op and i%2==0:y=GYO+38-abs(math.sin(t*3.2*s+q*9))*(34+50*q);x=150+x0*.62
        spr(im,SE['salt'][2+(i%3==0)][(ph+int(t*6))%8],x,y)
    if glow>0:
        k_=(BT<glow*(.25+.2*math.sin(t*9)))&(np.hypot((X-150)/75,(Y-GYO-130)/110)<1);mix(im,k_,(255,70,50),.35)
    return im
