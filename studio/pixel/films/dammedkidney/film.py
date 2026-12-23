import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/dammedkidney')
from facepe import paint as FP,LP as LPP
from kit import *
import world as WD
from world import WW,HH,URE,iST,STONE,TIPS,MAJ,PV,AN,HERE,rs,BL
from sect import chan,SXC,SYC
import cv2
from kit import _b
C,DUR=cues('dammedkidney',dict(ton=('tonight shes',0,-.10),what=('what changed',0,-.08),kid=('her kidney',0,-.16),runs=('it runs down',0,-.06),wash=('and it washes',0,-.10),but=('but the stone',0,-.12),stuck=('stuck',0,.02),shut=('and the pipe is',0,-.04),river=('so the river',0,-.12),pond=('a pond',0,.0),still=('and in still',0,-.10),grow=('germs grow',0,-.05),pus=('the pond turns',0,-.10),adds=('the kidney keeps',0,-.10),press=('the pressure climbs',0,-.08),noway=('and with no',0,-.06),push=('the germs push',0,-.12),thru=('through the wall',0,-.06),blood=('and into her',0,-.04),shak=('thats the shaking',0,-.12),heart=('her heart races',0,-.10),fall=('her pressure starts',0,-.12),so=('so antibiotics',0,.26),morn=('in the morning',0,0),start=('start them',0,-.12),now=('right now',0,-.04),no=('but no drug',0,-.12),drainw=('drain a blocked',0,0),way=('she needs a',0,-.12),ton2=('tonight a thin',0,-.02),thin=('a thin tube',0,-.14),past=('up past the',0,0),or_=('or one through',0,-.08),strt=('straight into',0,-.04),drains=('it drains',0,-.10),drop=('the pressure drops',0,-.06),stays=('and the stone stays',0,-.12),until=('until the infection',0,-.04),alone=('a stone alone',0,-.12),wait=('can often wait',0,-.02),fev=('a stone with a',0,-.10),cant=('cant',0,-.04)),tail=1.0)
c=C;C['loop']=DUR-.62
pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
WST=pk('world');SEC=pk('sect');GER=SEC['germ'];RBC=SEC['rbc'];STN=pk('stone');GOR=pk('gorge');WIDE,MK=pk('wide');FACE=pk('face');BAG=pk('bag')
B2=np.tile(B8,(H//8+1,W//8+1))[:H,:W];TILE=B2+.5;BF=WD.BB.ravel();X,Y=X_,Y_
AMB=hx('5a2c06 8c5208 bc7c10 e0a424 f4c848 fee486 fffad4');PUS=hx('2a3010 4c501a 727228 989438 bcb452 dcd280 f6f0c0')
for s in WST:s['y'],s['x']=(s['j']//WW).astype(np.int32),(s['j']%WW).astype(np.int32)
NW=noise(HH,WW,7,41).ravel();N0=noise(H,W,9,42);N1=noise(H,W,1.2,43)
sh=lambda t,a:(a*math.sin(t*53)*(.6+.4*math.sin(t*7.3)),a*.6*math.sin(t*71+1))
def halo(im,x,y,r,col,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;b=np.tile(B8+.5,(x1//8+2-0,1))[0:1];bb=B8[yy%8,xx%8]+.5;q=(d<1)&(bb<k*(1-d**1.4));s=im[y0:y1,x0:x1];s[q]=np.clip(s[q]*.45+np.array(col)*.62,0,255).astype(np.uint8)
def along(P,u):u=cl(u)*(len(P)-1);i=int(u);j=min(len(P)-1,i+1);return P[i]*(1-u+i)+P[j]*(u-i)
def germ(im,x,y,a,t,s=1.,tail=True):
    if not(-20<x<W+20 and -20<y<H+20):return
    ca,sa=math.cos(a),math.sin(a)
    if tail:
        for j in(-1,1):p=[np.array([(x-ca*(8+k*3)*s-sa*(2.6*math.sin(k*1.1-t*17+j*2)+j*2)*s,y-sa*(8+k*3)*s+ca*(2.6*math.sin(k*1.1-t*17+j*2)+j*2)*s) for k in range(8)]).round().astype(np.int32)];cv2.polylines(im,p,False,(30,8,56),2);cv2.polylines(im,p,False,(186,140,240),1)
    i=int(round(a/(2*math.pi)*24))%24;put(im,GER[i][0],GER[i][1],x,y,s)
def stone(im,x,y,i=0,sc=1.,rot=0,big='mid',shd=True):
    a,m=STN[big][i%len(STN[big])];r=m.shape[0]*sc*.42
    if shd:
        q=((X-x-5)**2+(Y-y-6)**2<(r*.98)**2)&(TILE<.62);im[q]=(im[q]*.45).astype(np.uint8)
    put(im,a,m,x,y,sc,rot)
# ================================================= the tall world
ART=rs([(474,214),(400,222),(350,232),(306,226)]);
NEPH=rs([(9,1100),(8,700),(9,430),(13,372),(26,350),(60,341),(110,334),(170,328),(222,314),(262,296),(296,280)]);_c=np.array([(296+0+15*math.sin(a),265+15*math.cos(a)) for a in np.linspace(-.1,5.2,26)]);NEPH=np.r_[NEPH,_c]
_off=np.array([-9*math.exp(-((i-iST)/9.)**2) for i in range(len(URE))]);SU=URE+np.stack([_off,0*_off],1);USP=0;_b0=np.array([(290+20*math.cos(a),884-20*math.sin(a)) for a in np.linspace(-4.2,.4,24)]);_k=np.array([(300+14*math.cos(a),264-14*math.sin(a)) for a in np.linspace(0,-5.0,24)]);STENT=np.r_[_b0,SU[::-1][2:],_k];USP=float(np.argmin(np.hypot(*(STENT-STONE).T)))/len(STENT);UN=float(np.argmin(np.hypot(*(NEPH-np.array([10,372])).T)))/len(NEPH)
def tube(im,P,u,ox,oy,t,w=9,col=((8,30,44),(60,190,190),(150,240,228),(240,255,250)),flow=0.,fc=None,u0=0.):
    n=int(len(P)*cl(u));P=P[int(len(P)*u0):n]
    if len(P)<2:return None
    p=(P-np.array([ox,oy])).round().astype(np.int32)
    for k,(ww,cc) in enumerate(((w+3,col[0]),(w,col[1]),(w-4,col[2]))):cv2.polylines(im,[p],False,cc,ww)
    cv2.polylines(im,[p-np.array([1,1])],False,col[3],1)
    if flow>0:
        cv2.polylines(im,[p],False,fc[0],6);cv2.polylines(im,[p],False,fc[2],4)
        d=(-t*(16*flow))
        for j in range(0,int(len(P)/4)+1):
            i=(j*4+d)%(len(P)-1);q=P[int(i)]-np.array([ox,oy]);x,y=int(q[0]),int(q[1])
            if 2<x<W-3 and 2<y<H-3:im[y-1:y+2,x-1:x+2]=fc[0];im[y-1:y+1,x-1:x+1]=fc[1]
    for j in range(3,len(P)-1,7):
        x,y=p[j]
        if 2<x<W-3 and 2<y<H-3 and flow<=0:im[y:y+2,x:x+2]=col[0]
    return p[-1]
_rng=np.random.default_rng(5)
def _ring():
    s=WST[9]['sd'].astype(float);k=(s>5.5)&(s<9)&(WD.Yw<390)&(WD.Yw>110)&(WD.Xw<300);ys,xs=np.nonzero(k);i=_rng.permutation(len(ys))[:90];return np.stack([xs[i],ys[i]],1).astype(float)
RING=_ring()
def world(t,cam,k=None,cloud=0.,flow=1.,ston=True,germs=0,gs=.62,drops=0,beads=0.,stent=0.,neph=0.,nflow=0.,fall=None,wgerm=0,red=0.,hot=0.):
    """k None = open river, else 0..1 swollen; cam = (cx,cy,zoom) in world coordinates"""
    cx,cy,z=cam;ox=int(cl(cx-150,0,WW-W));oy=int(cl(cy-260,0,HH-H));st=WST[0] if k is None else WST[1+int(round(cl(k)*8))]
    im=st['im'][oy:oy+H,ox:ox+W].copy();q=(st['y']>=oy)&(st['y']<oy+H)&(st['x']>=ox)&(st['x']<ox+W);j=st['j'][q];y,x=st['y'][q]-oy,st['x'][q]-ox;S,v,n=st['S'][q],st['v'][q],NW[j]
    bl=st['b'][q]>0
    if flow>0:
        w=np.sin(S*.21-t*11*flow+n*.9);w2=np.sin(S*.083-t*7.*flow+n*1.4);dv=.10*w+.42*(w2>.90)*st['dp'][q];dv=np.where(bl,.05*np.sin(S*.12+t*3)+.03*n,dv)
    else:dv=.07*np.sin(x/11.+t*1.5+n)+.06*np.sin(y/8.-t*1.1+x/17.)
    vv=np.clip(v+dv,0,.99);b=BF[j];cd=np.where(bl,0.,cloud);co=(b+.5)<cd;i=np.clip(np.floor(vv*7+b*.8),0,6).astype(int);im[y,x]=np.where(co[:,None],PUS[i],AMB[i])
    L=lambda p:(p[0]-ox,p[1]-oy)
    if red>0:
        g=im.astype(int);m=(g[...,0]>g[...,2]+26)&(g[...,0]>90)&(TILE<red)&(X+ox>125)&(X+ox<350)&(Y+oy<440);m[y,x]=False;im[m]=np.clip(im[m]*np.array([1.25,.70,.66])+np.array([28,0,4]),0,255).astype(np.uint8)
    for a in range(drops):
        ii=a%7;u=(t*.9+a*.391)%1;an=AN[ii]+.16*math.sin(a*5.);o=np.array([math.cos(an),-math.sin(an)]);p0=TIPS[ii]+o*(74 if ii not in(0,6) else 58);p=p0*(1-u)+TIPS[ii]*u;x_,y_=L(p);_b(im,x_,y_,3.,hx('b87a10 ffd24a fff8c8'),(70,34,4))
    if beads>0:
        for a in range(16):
            u=(t*.85+a/16)%1;p=along(ART,u);x_,y_=L(p);_b(im,x_,y_+2.5*math.sin(a*2.1),4.4,hx('045048 0c9c84 48e0bc c8fff0'),(2,24,28))
        for a in range(int(len(RING)*cl(beads))):
            p=RING[a]+np.array([1.4*math.sin(t*9+a*1.7),1.4*math.cos(t*8+a)]);x_,y_=L(p);_b(im,x_,y_,3.7,hx('045048 0c9c84 48e0bc c8fff0'),(2,24,28))
    if germs:
        m=(st['sd'] if st['sd'] is not None else None);yy,xx=st['y'],st['x'];r=np.random.default_rng(11);kk=np.flatnonzero((yy<300)&(st['dp']>.55))
        for a in range(germs):
            h=kk[r.integers(len(kk))];ph=r.uniform(0,6.28);germ(im,xx[h]-ox+4*math.sin(t*1.4+ph),yy[h]-oy+4*math.cos(t*1.2+ph*2),ph+.5*math.sin(t*2+ph),t+a,gs,False)
    if wgerm:
        for a in range(wgerm):
            u=(t*.42+a/wgerm)%1;i=u*(len(URE)-2);p=along(URE,u);d=along(URE,min(1,u+.02))-p;x_,y_=L(p);germ(im,x_+2*math.sin(t*9+a),y_,math.atan2(d[1],d[0])+.7*math.sin(t*7+a*2),t+a,.52,False)
    if stent>0:
        tube(im,STENT,stent,ox,oy,t,8,flow=0)
    if neph>0:
        tube(im,NEPH,neph,ox,oy,t,10,((40,18,8),(226,150,60),(255,214,130),(255,252,230)) if False else ((8,30,44),(60,190,190),(150,240,228),(240,255,250)),flow=nflow,fc=((70,72,24),(240,234,160),(148,148,54)) if cloud>.4 else ((120,66,8),(255,240,170),(228,168,40)))
    if fall is not None:
        p=along(URE[:iST+1],fall);x_,y_=L(p);stone(im,x_,y_,int(t*22),.92,0,'sml')
    elif ston:
        x_,y_=L(STONE)
        if hot>0:halo(im,x_,y_,34+4*math.sin(t*10),(255,120,60),hot)
        stone(im,x_+(4 if stent>.55 else 0),y_,2,.94,0,'sml')
    v,p=view(im,cx-ox,cy-oy,z);return v,(lambda a:p(a[0]-ox,a[1]-oy)),z
# ================================================= the dam, side view
_CH=[chan(i/4) for i in range(5)]
def dam(t,ts=None,p=0.,lev=1.,cloud=0.,ng=0,jit=0.,grow=0.,big=1.):
    """lev 0..1 water level behind the stone, p stretch"""
    i=int(round(cl(p)*4));a,ch=SEC['dam'][i];im=a.copy();cc,ff=_CH[i];sx=SXC+3*math.sin(t*47)*jit;sy=SYC+2*math.sin(t*61)*jit
    xs=X[0];top=lp(ff[:200].max(),cc[:150].min()-6,lev);wl=top+1.6*np.sin(xs/12+t*3.2)+1.1*np.sin(xs/5.-t*4.4);m=ch&(X<sx-4)&(Y>wl[None])
    u=np.clip((Y-top)/220,0,1);v=.66-.34*u+.06*np.sin(X/16+t*1.3+N0)+.07*np.sin(Y/9.-t*.9+X/23.+N0)+.05*N0-.0006*X;ray=np.sin((X-Y*.55)/19.+.5*math.sin(t))>.72;v=v+.07*ray*(1-u)
    vv=np.clip(np.floor(v*7+B2*.8),0,6).astype(int);k=m&(TILE>=cloud);im[k]=AMB[vv][k] if False else AMB[vv[k]];k=m&(TILE<cloud);im[k]=PUS[vv[k]]
    if cloud>.05:
        r=np.random.default_rng(3)
        for q in range(int(26*cloud)):
            x=(r.uniform(-20,200)+5*math.sin(t*.8+q))%190;y=lp(top+16,ff[int(cl(x,0,199))]-10,(r.uniform()+t*.02)%1);rr=r.uniform(5,13);kk=((X-x)**2+((Y-y)*1.3)**2<rr*rr)&m&(TILE<.55);im[kk]=PUS[5] if q%3 else PUS[4]
    q=ch&(np.abs(Y-wl[None]-1)<1.2)&(X<sx-4);im[q]=(255,250,214)
    r=np.random.default_rng(8)
    for q in range(ng):
        x0,y0=r.uniform(8,168),r.uniform(0,1);ph=r.uniform(0,6.28);sp=r.uniform(.6,1.4);x=x0+7*math.sin(t*sp+ph);yy=lp(top+16,ff[int(x0)]-14,y0)+6*math.cos(t*sp*1.2+ph);age=1. if grow<=0 else 1;germ(im,x,yy,ph+.6*math.sin(t*sp+ph),t+q,.80+.25*r.uniform(),q<16)
    stone(im,sx,sy,0,.70*big,0,'big');return im,(sx,sy),top
# ================================================= kidney wall
WY=6*np.sin(np.arange(W)/38.)+2*np.sin(np.arange(W)/13.);GAP=[(-.3+.5+i)*38-0 for i in range(9)];GX=[38*(i-.3) for i in(2,4,6)]
def wallv(t,pr,leak,fast=1.):
    im=SEC['wall'][0].copy();y=SEC['wall'][1];m=(y<176);v=.52+.10*N0+.08*np.sin(X/17+t*1.2+N0)+.07*np.sin(Y/9-t*1.6+X/21)-.0008*X;vv=np.clip(np.floor(v*7+B2*.8),0,6).astype(int);br=im[:200].max(-1)<5
    k=m|((y<188)&(im.max(-1)<5));im[k]=PUS[vv[k]]
    r=np.random.default_rng(4)
    for i in range(26):       # red cells swept along
        yy=r.uniform(332,508);sp=r.uniform(70,120)*fast;x=(r.uniform(0,380)+t*sp)%380-40;a,mm=RBC[(i+int(t*3+i*.7))%16 if i%3 else i%16];put(im,a,mm,x,yy+5*math.sin(t*2+i),r.uniform(.8,1.05))
    if leak>0:
        for gx in GX:         # the seams open
            w=2+4*cl(leak*3);q=(np.abs(X-gx+1.5*np.sin(Y/7.))<w)&(y>180)&(y<306);im[q]=(24,6,30);q=(np.abs(X-gx+1.5*np.sin(Y/7.))<w-1.6)&(y>180)&(y<306);im[q]=PUS[np.clip(vv-1,0,6)[q]]
    P=[]
    for i in range(20):       # germs press on the wall
        x0=r.uniform(4,296);ph=r.uniform(0,6.28);d=r.uniform(0,1)**1.5*120;yy=164-d-4*abs(math.sin(t*6+ph))*(1+pr);P.append((x0+5*math.sin(t*1.7+ph),yy-WY[int(x0)],1.57+.5*math.sin(t*2.2+ph)))
    for x_,y_,a in P:germ(im,x_,y_,a,t+x_,.95)
    if leak>0:
        for i in range(15):
            q=(t*.62+i/15)%1
            if q>leak*1.15:continue
            gx=GX[i%3]
            if q<.5:x_,y_,a=gx,lp(150,318,q/.5),1.57+.1*math.sin(t*12+i)
            else:u=(q-.5)/.5;x_=gx+210*u**1.5;y_=318+(40+50*(i%4)/3)*(1-(1-u)**2);a=1.57*(1-u)**2
            germ(im,x_,y_-WY[int(cl(x_,0,W-1))]*(q<.5),a,t+i,.95)
    return im
# ================================================= the gorge at night
_MO=(170,62)
def _gsky():
    v=.10+.60*np.clip(Y/200,0,1)+.05*N0;im=ramp(np.clip(v,0,.99),hx('050818 0a1230 121e4c 1e2f6c 30468e 4a66b0'),.9);r=np.random.default_rng(2)
    for i in range(120):x,y=r.integers(2,W-2),r.integers(2,190);im[y,x]=(150,170,220) if i%4 else (255,250,230)
    d=np.hypot(X-_MO[0],Y-_MO[1]);k=(d<44)&(TILE<.55*(1-d/44));im[k]=np.clip(im[k]*.6+np.array([150,170,210])*.5,0,255).astype(np.uint8);k=d<15;vm=.80-.02*(X-_MO[0]+Y-_MO[1])-.12*(np.hypot(X-_MO[0]-4,Y-_MO[1]+3)<4)-.12*(np.hypot(X-_MO[0]+5,Y-_MO[1]-5)<3);im[k]=ramp(np.clip(vm,0,.99),hx('8a90b0 b8bcd0 e0e0e4 fbf6e0 ffffff'),.8)[k];return im
GSKY=_gsky()
def gorge(o,t,run=0.,cloud=0.,shine=1.,trem=0.):
    im=o['im'].copy();k=o['sky'];im[k]=GSKY[k];w=o['wat']&~o['e'];Z=o['X'][...,2];XX=o['X'][...,0]
    if run>0:g=np.sin(Z*9-t*13*run+1.7*np.sin(XX*9)+N0)>.80;q=w&g;im[q]=np.clip(im[q]*1.25+44,0,255).astype(np.uint8);q=w&(np.sin(Z*21-t*20*run+3*np.sin(XX*14))>.93);im[q]=(236,250,255)
    else:g=np.sin(Z*17+t*1.6+1.2*np.sin(XX*7+t))>.86;q=w&g&(TILE<.7);im[q]=np.clip(im[q]*1.12+20,0,255).astype(np.uint8)
    q=w&(np.abs(X-_MO[0]+10*np.sin(Y/4.+t*3)*(Y/300.))<7+Y*.02)&(np.sin(Y*1.1+3*np.sin(t*2+Y/9.))>.1);im[q]=np.clip(im[q]*.6+np.array([150,150,130]),0,255).astype(np.uint8)
    if cloud>0:q=w&(TILE<cloud);g=(im[q]@np.array([.3,.5,.2]))/255.;im[q]=PUS[np.clip((g*8.5).astype(int),0,6)]
    return im
# ================================================= the room
def rsky(im,o,t,dawn=0.):
    k=o['sky'];wx0,wy0=MK['win'][0][0],MK['win'][1][1];u=np.clip((Y-wy0)/180,0,1)
    a=ramp(np.clip(.08+.55*u+.04*N0,0,.99),hx('060a20 0c1638 142652 20396e 34548e 5074ac'),.9);r=np.random.default_rng(6)
    for i in range(46):
        x,y=int(r.uniform(36,164)),int(r.uniform(36,200));a[y:y+1+(i%5==0),x:x+1]=(255,250,226) if (i+int(t*3))%7 else (120,140,200)
    mx,my=72.,88.;d=np.hypot(X-mx,Y-my);q=(d<40)&(TILE<.6*(1-d/40));a[q]=np.clip(a[q]*.6+np.array([160,170,190])*.5,0,255).astype(np.uint8);q=d<16;a[q]=ramp(np.clip(.82-.018*(X-mx+Y-my)-.13*(np.hypot(X-mx-5,Y-my+3)<4)-.10*(np.hypot(X-mx+4,Y-my-6)<3.4),0,.99),hx('8a90b0 b8bcd0 e0e0e4 fbf6e0 ffffff'),.8)[q]
    if dawn>0:
        b=ramp(np.clip(.10+.95*u,0,.99),hx('3a4a94 7a62ac c07aa0 f09a7c fcc070 ffe49a'),.9);d=np.hypot(X-112,Y-lp(250,150,dawn));b[d<20]=(255,246,190);q=(d>=20)&(d<44)&(TILE<.8*(1-(d-20)/24));b[q]=(255,226,140);a=np.where((TILE<dawn*1.05)[...,None],b,a)
    im[k]=a[k];q=k&(Y>190+5*np.sin(X/9)+4*np.sin(X/4.));im[q]=(10,14,34)
_warm=np.exp(-(((X-MK['lant'][0])/120)**2+((Y-MK['lant'][1])/150)**2))
def room(t,i,shiver=0.,dawn=0.,glow=0.,hot=0.,cold=0.):
    o=WIDE[i];im=o['im'].copy();f=o['face'];im[f]=np.clip(im[f]*1.45+10,0,255).astype(np.uint8);k=TILE<.16*(1+.35*math.sin(t*7)+.2*math.sin(t*17))*_warm;im[k]=np.clip(im[k]*1.16+np.array([26,14,0]),0,255).astype(np.uint8);rsky(im,o,t,dawn)
    if dawn>0:k=TILE<dawn*.5;im[k]=np.clip(im[k]*np.array([1.16,1.0,.90])+np.array([22,10,0]),0,255).astype(np.uint8)
    if shiver>0:
        dx=int(round(2.4*shiver*math.sin(t*58)));dy=int(round(1.1*shiver*math.sin(t*83)))
        if dx or dy:
            h=o['her'];b=WIDE[i]['im'];s=np.roll(np.roll(im,dy,0),dx,1);hm=np.roll(np.roll(h,dy,0),dx,1);hole=h&~hm;im[hole]=(im[hole]*.5).astype(np.uint8);im[hm]=s[hm]
    fx,fy=MK['flank']
    if glow>0:
        halo(im,fx,fy,20+3*math.sin(t*5)+14*hot,(255,190,90) if hot<.5 else (255,70,60),.85*glow);stone(im,fx,fy,2,.56*glow,0,'sml',False)
        r=int(12+(t*22)%16);cv2.circle(im,(int(fx),int(fy)),r,(255,226,150) if hot<.5 else (255,130,110),1)
    if shiver>.4:
        for s in(-1,1):       # shiver marks
            for j in range(3):
                x=MK['chest'][0]+s*(66+j*7)+2*math.sin(t*40+j);y=MK['chest'][1]-8+j*5;p=[np.array([(x+s*3*((n%2)*2-1),y+n*8) for n in range(5)]).round().astype(np.int32)];cv2.polylines(im,p,False,(14,10,40),4);cv2.polylines(im,p,False,(178,226,255),2)
    return im
# ================================================= her face, about sixty
_K=[cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0 for d in FACE]
def _fbg():
    v=.34+.07*N0+.30*np.exp(-(((X-292)/90)**2+((Y-90)/130)**2));return ramp(np.clip(v,0,.99),hx('0a1430 122046 1c2f60 28427c 3a5a98 6a74a0 c89a78 f0c070'),.9)
FBG=_fbg()
def _age(a,P,sk):
    """soft lines: forehead, crow's feet, cheek folds, bags"""
    x,y,z=P[...,0],P[...,1],P[...,2];sk=sk&(z>-.045);mx=-.006;u=x-mx;L=np.zeros(x.shape,bool)
    for y0,w in((.8085,.034),(.8155,.030),(.8015,.026)):L|=(np.abs(y-y0-.0022*np.cos(u*95))<.00072)&(np.abs(u)<w)&(np.sin(x*420+y0*900)>-.75)
    for s in(-1,1):
        q=u*s;cx=.0525
        for dy,sl in((.004,.42),(-.001,.05),(-.006,-.35)):L|=(q>cx)&(q<cx+.0095)&(np.abs(y-.764-dy-sl*(q-cx))<.0007)
        f=.0195+.0150*np.clip((.739-y)/.034,0,1)**.65-.0030*np.clip((.712-y)/.012,0,1)**2;L|=(np.abs(q-f)<.00095)&(y>.700)&(y<.735)
        L|=(np.abs(y-(.7485-.0035*np.cos((q-.036)*85)))<.00075)&(np.abs(q-.036)<.014);L|=(np.abs(q-.0285-.10*(.694-y))<.0008)&(y>.678)&(y<.691)
    k=L&sk;a[k]=np.clip(a[k]*np.array([.84,.74,.72]),0,255).astype(np.uint8);k2=np.roll(k,1,0)&sk&~k;a[k2]=np.clip(a[k2]*1.08+6,0,255).astype(np.uint8)
def face(t,o=0.,eye=1.,worry=0.,gaze=(0,0),flush=0.,pale=0.,sweat=0.,dx=0,dy=0):
    i=int(round(cl(o)*5));d=FACE[i];P=d['P'];a=FP(d['im'],P,d['face'],eye,worry,gaze,1.,0.,0.,0.,flush,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    br=sk&(a.max(-1)<90)&(y>.775);a[br]=np.clip(a[br]*.7+np.array([92,88,94]),0,255).astype(np.uint8);_age(a,P,sk)
    if i>0:
        q=i/5.;bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LPP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*q)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if i>2 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218);e=sk&(np.abs(u)<1)&(np.abs(y-bot)<.0007);a[e]=(58,10,20)
    if sweat>0:
        r=np.random.default_rng(4)
        for j in range(18):
            bx,by=r.uniform(-.050,.040),r.uniform(.795,.830)
            if j>12:bx=(-.060 if j%2 else .050)+r.uniform(-.004,.004);by=r.uniform(.70,.77)
            by-=.026*((t*.45+j*.37)%1)*(j%2==0);e=np.hypot(x-bx,(y-by)*.75)<.0019;a[e&sk]=(178,206,226);e=np.hypot(x-bx+.0005,(y-by)*.75-.0005)<.0009;a[e&sk]=(255,255,255)
    im=FBG.copy();rl=lambda q:np.roll(np.roll(q,dy,0),dx,1);m=rl(d['m']);im[rl(_K[i])]=(12,8,24);im[m]=rl(a)[m];return im
blink=lambda t,o:.06 if (t%1.9)>1.80 else o
def shface(t,k=1.):
    ch=.5+.5*math.sin(t*46);return face(t,.18+.30*ch*k,blink(t,.74),1.,(.04*math.sin(t*1.7),-.02),.95,0,1.,int(round(3.2*k*math.sin(t*55))),int(round(2*k*math.sin(t*39))))
# ================================================= instruments
def thermo(v,t,k,x=30,y=36,h=196):
    """glass thermometer on a brass plate"""
    v[y+4:y+h+4,x-15+4:x+17+4]=(v[y+4:y+h+4,x-15+4:x+17+4]*.4).astype(np.uint8);v[y-1:y+h+1,x-16:x+18]=(18,10,20);r=hx('5a3408 8a5a14 bc8628 e2b44c f8dc8c');yy,xx=np.mgrid[0:h,0:32];v[y:y+h,x-15:x+17]=ramp(np.clip(.74-.012*xx-.0012*yy+.05*np.sin(yy*1.7),0,.99),r,.8)
    bx,by=x+1,y+h-22
    for R,col in((12,(18,10,20)),(10,(214,232,240))):cv2.circle(v,(bx,by),R,col,-1);cv2.line(v,(bx,y+14),(bx,by),col,2*R-9)
    top=int(lp(by-26,y+18,cl(k)));hot=(255,60,60) if k>.6 else (232,56,72);cv2.circle(v,(bx,by),7,(150,14,34),-1);cv2.circle(v,(bx,by),6,hot,-1);cv2.line(v,(bx,top),(bx,by),(150,14,34),7);cv2.line(v,(bx,top),(bx,by),hot,5);v[top:by,bx-2:bx-1]=(255,190,180);cv2.circle(v,(bx-3,by-3),2,(255,214,206),-1)
    for i,q in enumerate(range(y+20,by-18,12)):w=8 if i%3==0 else 5;v[q:q+2,bx+7:bx+7+w]=(40,20,14)
    if k>.85 and int(t*9)%2:cv2.rectangle(v,(x-17,y-2),(x+18,y+h+1),(255,80,70),2)
def staff(v,t,p,cloud=0.,t0=None,x=236,y=52,h=226):
    """the depth ruler of the dam: PRESSURE"""
    if t0 is not None:
        if t<t0:return
        x=int(lp(x+60,x,ss(t,t0,t0+.2)))
    if x+20>VW:x=min(x,VW-20);
    x0=x+6;w=17;bad=p>.72;L,R=x0-1,x0+23;R=min(R,VW-3)
    if R-L<12:return
    v[y+3:y+h+6,L+3:R+4]=(6,6,14);v[y-3:y+h+3,L-2:R+2]=(10,10,20);v[y-2:y+h+2,L-1:R+1]=(40,46,76);v[y:y+h,x0+1:x0+12]=(10,12,26)
    for i in range(0,13):
        q=y+1+int(i*(h-3)/12.);col=(255,96,96) if i<4 else (190,204,228);v[q:q+2,x0+13:min(R,x0+(21 if i%3==0 else 17))]=col
    top=int(y+h*(1-cl(p))+1.5*math.sin(t*6));top=min(max(top,y+1),y+h-2);pl=PUS if cloud>.5 else AMB;yy,xx=np.mgrid[top:y+h,x0+1:x0+12];vv=.66-.032*(xx-x0)+.10*np.sin(yy/7.+t*3+xx/5.);v[top:y+h,x0+1:x0+12]=pl[np.clip(np.floor(vv*7+B8[yy%8,xx%8]*.8),0,6).astype(int)];v[top:top+2,x0+1:x0+12]=(255,255,230)
    a=x-32;a=max(a,0);b_=min(a+59,VW-2);v[y-20:y-5,a:b_]=(10,10,20);v[y-19:y-6,a+1:b_-1]=(40,46,76);v[y-19:y-17,a+1:b_-1]=(255,70,70) if bad else (250,206,110)
    if bad and int(t*7)%2:cv2.rectangle(v,(L-3,y-4),(R+2,y+h+3),(255,70,70),2)
    txt(v,((a+b_)//2+1,y-11),'PRESSURE',SK,(255,150,140) if bad else (250,230,180),'mm')
def P_(t):
    for a,b,x,y in((0,c['stuck'],.14,.14),(c['stuck'],c['river'],.14,.24),(c['river'],c['pus'],.26,.40),(c['pus'],c['press'],.40,.60),(c['press'],c['push'],.60,.93),(c['push'],c['drains'],.95,.97),(c['drains'],c['stays'],.97,.16),(c['stays'],DUR,.16,.12)):
        if a<=t<b:return lp(x,y,ss(t,a,b))
    return .12
def panel(v,x,y,w,h,name,acc):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,140,170);v[y:y+h,x:x+w]=(10,14,30);v[y:y+2,x:x+w]=acc;txt(v,(x+6,y+5),name,SK,(180,200,226))
def vit(v,t,t0,rate,bp,x=14,y=26):
    """two boxes: racing trace, falling blood pressure"""
    w=242;panel(v,x,y,w,44,'HEART RATE',(255,80,92));f=lambda T:ecg(T*rate/1.0,'n') if False else (lambda p:(1.0*math.exp(-((p-.30)/.030)**2)-.28*math.exp(-((p-.37)/.03)**2)-.12*math.exp(-((p-.24)/.03)**2)+.20*math.exp(-((p-.60)/.07)**2)))((T*rate)%1)
    p=[np.array([(x+6+i,int(y+37-19*f(t-(w-12-i)/92.))) for i in range(w-12)],np.int32)];cv2.polylines(v,p,False,(110,14,34),3);cv2.polylines(v,p,False,(255,96,104),1)
    if bp is not None:
        y+=52;panel(v,x,y,w,34,'BLOOD PRESSURE',(255,190,80) if bp>.45 else (255,70,70));n=22
        for i in range(n):on=i<bp*n;q=x+7+i*int((w-12)/n);v[y+15:y+28,q:q+7]=((60,210,160) if bp>.66 else (255,186,70) if bp>.42 else (255,74,84)) if on else (34,40,62)
        q=x+7+int(bp*n)*int((w-12)/n);
        if int(t*6)%2:cv2.fillPoly(v,[np.array([(q,y+13),(q+10,y+13),(q+5,y+20)],np.int32)],(255,240,220))
def daynight(v,t,t0,t1,x=14,y=28):
    if not t0<=t<t1:return
    q=(t-t0)*1.15;n=0.5+.5*math.cos(q*2*math.pi);w,h=74,52;yy,xx=np.mgrid[0:h,0:w];u=yy/h;a=ramp(np.clip(.15+.75*u,0,.99)*np.ones((h,w)),hx('2a78c0 58a4dc 98d0ee d8f0f4'),.8);b=ramp(np.clip(.1+.7*u,0,.99)*np.ones((h,w)),hx('080c24 101c46 20336c 3a5490'),.8);bb=B8[yy%8,xx%8]+.5;im=np.where((bb<n)[...,None],b,a)
    an=q*2*math.pi+math.pi/2;
    for s,col in((0,(255,214,70)),(math.pi,(244,242,226))):
        cx,cy=w/2+30*math.cos(an+s)*-1,h+2+38*math.sin(an+s)*(1 if s==0 else 1);d=np.hypot(xx-cx,yy-cy);im[d<10]=(60,40,30) if s==0 else (40,44,80);im[d<8.6]=col
        if s:im[np.hypot(xx-cx-3,yy-cy+2)<2.5]=(200,200,206)
    im[yy>h-9+3*np.sin(xx/7.)]=(20,26,44);v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(250,240,214);v[y:y+h,x:x+w]=im
def tag(v,x,y,s,t,col=(196,30,54)):
    """a luggage tag on a string, hanging to the left"""
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+26;sw=int(3*math.sin(t*3));x1=x-20+sw;y0=y+10;e=(x1-8,y0+15);cv2.line(v,(x,y),e,(20,12,16),4);cv2.line(v,(x,y),e,(240,226,190),2);p=np.array([(x1,y0+15),(x1-12,y0),(x1-w,y0),(x1-w,y0+30),(x1-12,y0+30)],np.int32);cv2.fillPoly(v,[p+np.array([3,3])],(8,8,14));cv2.fillPoly(v,[p],(246,238,214));cv2.polylines(v,[p],True,(30,18,24),2);cv2.circle(v,(x1-9,y0+15),3,(30,18,24),-1);txt(v,(x1-w+7,y0+15),s,VT(32),col,'lm')
def bag(t):
    im=ramp(np.clip(.34+.10*N0+.34*np.exp(-(((X-60)/90)**2+((Y-130)/140)**2)),0,.99),hx('0a1230 14204c 20326c 30488c 4866a8'),.9);sw=2.2*math.sin(t*2.3);a=BAG['im'].copy();lx,ly=BAG['lab'];txt(a,(int(lx)+2,int(ly)-12),'ANTI-',VT(32),(14,96,92),'mm');txt(a,(int(lx)+2,int(ly)+14),'BIOTIC',VT(32),(14,96,92),'mm')
    q=np.zeros((H,W,3),np.uint8);m=put(q,a,BAG['m'],150,268,1.12,sw);s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=q[m];cx,cy=150+(BAG['cham'][0]-150)*1.12,268+(BAG['cham'][1]-260)*1.12
    for j in range(3):
        u=(t*2.2+j/3)%1;_b(im,cx+3+sw*-1,cy-24+46*u*u,3.6,hx('045048 0c9c84 48e0bc c8fff0'),(2,24,28))
    for j in range(9):
        u=(t*.9+j/9)%1;x=cx+4+sw*-1;_b(im,x+6*u,cy+52+150*u,4.,hx('045048 0c9c84 48e0bc c8fff0'),(2,24,28))
    r=np.random.default_rng(3)
    for i in range(12):x,y=95+r.uniform(0,110),250-((r.uniform()+t*.25)%1)*150;cv2.circle(im,(int(x),int(y)),1+i%2,(226,250,250),1)
    return im
def ripple(v,t,a,x,y):
    q=t-a
    if 0<q<.5:
        for r in(int(20+190*q),int(8+150*q)):cv2.circle(v,(int(x),int(y)),r,(255,240,200),2 if q<.2 else 1)
def moonchip(v,t,t0):
    if t<t0:return
    y=int(lp(-50,28,ss(t,t0,t0+.16)));x,w,h=14,142,38
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(250,226,150);v[y:y+h,x:x+w]=(14,20,52);cv2.circle(v,(x+20,y+19),12,(250,240,190),-1);cv2.circle(v,(x+26,y+15),10,(14,20,52),-1);txt(v,(x+40,y+19),'TONIGHT',VT(32),(255,246,214),'lm')
FL_X=MK['flank']
def shroom(t,i=None):return room(t,(3,4,3,5)[int(t*7)%4] if i is None else i,1.,glow=0)
def frame(t):
    if t<c['ton']:                                   # mercury shoots up, she pulls the blanket round her
        k=.12+.86*ss(t,.04,.42);i=int(cl(ss(t,.08,.40)*3.99,0,3));i=i if i<3 else (3,4,3,5)[int(t*7)%4];im=room(t,i,.9*ss(t,.3,.5),glow=ss(t,.55,.8));v,p=view(im,*keys(t,[(0,(146,262,1.24)),(.5,(146,268,1.32)),(c['ton'],(156,290,1.62))]));a=shake(t-.40,5);thermo(v,t,k+.02*math.sin(t*30)*(k>.8));LB(v,t,.12,c['ton']-.05,'FOR WEEKS, JUST','A NUISANCE',p(FL_X[0],FL_X[1]+13) if t>.75 else None,GOLD)
    elif t<c['what']:
        a=c['ton'];im=shface(t);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['what'],(150,230,1.24))]));thermo(v,t,.98+.02*math.sin(t*30));LB(v,t,a+.03,c['what']-.05,'TONIGHT: SHAKING','WITH FEVER')
        if int(t*7)%2:edge(v,(224,30,50))
    elif t<c['kid']:                                 # what changed? into her flank
        a=c['what'];im=room(t,(3,4,3,5)[int(t*7)%4],.8,glow=1.,hot=ss(t,a,a+.4));q=ss(t,a+.25,c['kid']);v,p=view(im,lp(152,FL_X[0],ss(t,a,a+.4)),lp(292,FL_X[1],ss(t,a,a+.4)),lp(1.55,5.0,q**1.7));LB(v,t,a,c['kid']-.04,'WHAT','CHANGED?',None,GOLD)
    elif t<c['runs']:                                # the spring: urine day and night
        a=c['kid'];v,p,z=world(t,keys(t,[(a,(262,250,2.1)),(a+.55,(240,262,1.16)),(c['runs'],(250,270,1.24))]),None,ston=False,drops=26);daynight(v,t,a+.30,c['runs']+.9);LB(v,t,a+.05,c['runs']-.05,'HER KIDNEY MAKES','URINE DAY & NIGHT',None,GOLD)
    elif t<c['but']:                                 # ride the river down
        a=c['runs'];w=c['wash'];cam=keys(t,[(a,(262,280,1.3)),(a+.35,(330,330,1.75)),(w,(344,520,1.75)),(w+.75,(326,770,1.75)),(c['but'],(290,850,1.45))]);v,p,z=world(t,cam,None,ston=False,drops=10,wgerm=22)
        daynight(v,t,c['kid']+.3,a+.25);LB(v,t,a+.02,w-.05,'DOWN A','THIN PIPE',p((350,min(cam[1]+18,640))) if t>a+.4 else None);LB(v,t,w,c['but']-.05,'IT WASHES','THE GERMS OUT',None,GRN)
    elif t<c['river']:                               # the stone comes down and jams
        a=c['but'];j=c['stuck'];q=t-j
        if q<0:
            u=ss(t,a-.1,j)**1.3;y=along(URE[:iST+1],u);v,p,z=world(t,(lp(y[0],345,.7),lp(y[1],460,.35)+8,1.75),None,fall=u,drops=10,wgerm=8)
        elif t<c['shut']:
            dx,dy=shake(q,9);v,p,z=world(t,(345+dx,458+dy,lp(1.75,2.5,ss(t,j,j+.3))),0.,flow=max(0,1-q*3),hot=.9);ripple(v,t,j,*p(STONE))
        else:
            k=ss(t,c['shut'],c['river']);im,(sx,sy),top=dam(t,p=.2,lev=lp(.12,.52,k),jit=.6*math.exp(-6*(t-c['shut'])));v,p=view(im,*keys(t,[(c['shut'],(204,256,1.36)),(c['river'],(182,258,1.16))]))
        LB(v,t,a+.02,c['shut']-.04,'THE STONE','IS STUCK',p(STONE) if q>.12 and t<c['shut'] else None);LB(v,t,c['shut'],c['river']-.05,'THE PIPE','IS SHUT',None)
        if q>0:staff(v,t,P_(t),0,j+.15)
    elif t<c['still']:                               # the same thing in a mountain gorge
        a=c['river'];b=a+.34;q=t-a
        if t<b:i=int(cl((t-a)/.34*3.99,0,3));o=GOR['run'] if i==0 else GOR['fall'][i-1];run=1.
        else:o=GOR['dam'][int(round(ss(t,b,c['still']-.15)*8))];run=0
        im=gorge(o,t,run);dx,dy=shake(t-b,10)
        if 0<=t-b<.5:
            r=np.random.default_rng(3);u=t-b
            for i in range(34):an=r.uniform(-2.8,-.3);s=r.uniform(60,260);x,y=154+math.cos(an)*s*u,250+math.sin(an)*s*u+420*u*u;_b(im,x,y,2+i%3,hx('3a6ab0 8ac8f0 f0fcff'),(8,20,50))
        v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,262,1.12)),(b,(150,262,1.12)),(c['still'],(150,232,1.30))]),(dx,dy,0))]);staff(v,t,P_(t));LB(v,t,a+.03,c['still']-.05,'THE RIVER','BECOMES A POND',None,BLU)
    elif t<c['pus']:                                 # still water: germs multiply
        a=c['still'];g=c['grow'];n=int(3+3*ss(t,a,g)+40*ss(t,g-.15,c['pus']-.05)**1.2);im,s,top=dam(t,p=.35,lev=.72,ng=n,cloud=.25*ss(t,g,c['pus']));v,p=view(im,*keys(t,[(a,(150,258,1.12)),(g,(112,254,1.5)),(c['pus'],(116,254,1.36))]));staff(v,t,P_(t));LB(v,t,a+.02,g-.04,'IN STILL','WATER...',None,BLU);LB(v,t,g,c['pus']-.04,'GERMS','GROW')
    elif t<c['adds']:                                # pus
        a=c['pus'];k=ss(t,a,a+1.1);im,s,top=dam(t,p=.45,lev=.80,ng=34,cloud=.25+.75*k);v,p=view(im,*keys(t,[(a,(124,254,1.36)),(c['adds'],(178,258,1.13))]));staff(v,t,P_(t),k);LB(v,t,a+.03,c['adds']-.04,'THE POND','TURNS TO PUS')
    elif t<c['press']:                               # and the kidney keeps adding
        a=c['adds'];k=lp(.35,.62,ss(t,a,c['press']));v,p,z=world(t,keys(t,[(a,(236,262,1.12)),(c['press'],(246,262,1.22))]),k,1.,0.,drops=30,germs=26,red=.12);staff(v,t,P_(t),1);LB(v,t,a+.03,c['press']-.04,'THE KIDNEY','KEEPS ADDING MORE',None,GOLD)
    elif t<c['push']:                                # pressure
        a=c['press'];n=c['noway'];k=lp(.62,1.,ss(t,a,n+.3))
        if t<n:v,p,z=world(t,keys(t,[(a,(250,262,1.16)),(n,(286,276,1.46))]),k,1.,0.,drops=18,germs=30,red=.4*ss(t,a,n))
        else:im,s,top=dam(t,p=lp(.6,1.,ss(t,n,c['push'])),lev=1.,ng=40,cloud=1.,jit=.8);dx,dy=sh(t,1.2);v,p=view(im,196+dx,256+dy,lp(1.14,1.34,ss(t,n,c['push'])))
        staff(v,t,P_(t),1);LB(v,t,a+.02,n-.04,'THE PRESSURE','CLIMBS');LB(v,t,n,c['push']-.04,'NO WAY','DOWN')
    elif t<c['shak']:                                # through the wall into her blood
        a=c['push'];th=c['thru'];b=c['blood'];im=wallv(t,1.,ss(t,th-.45,th+.9)*1.0 if t>th-.45 else 0,1.);dx,dy=sh(t,.9);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,190,1.16)),(th,(150,212,1.14)),(b,(150,250,1.22)),(c['shak'],(158,330,1.42))]),(dx if t<th+.3 else 0,dy if t<th+.3 else 0,0))]);staff(v,t,P_(t),1);LB(v,t,a+.03,th-.04,'THE GERMS','PUSH BACK');LB(v,t,th,b-.04,'THROUGH THE WALL','OF THE KIDNEY');LB(v,t,b,c['shak']-.04,'INTO','HER BLOOD',None)
        if t>b and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['heart']:                               # that's the shaking
        a=c['shak'];im=shface(t,1.15);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['heart'],(150,232,1.20))]));thermo(v,t,.99);LB(v,t,a+.02,c['heart']-.04,'THAT\'S','THE SHAKING');int(t*7)%2 and edge(v,(224,30,50))
    elif t<c['fall']:                                # heart races
        a=c['heart'];im=CH.copy() if 'CH' in globals() else bgd();heart(im,t*1.75,'beat');v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['fall'],(150,250,1.26))]));vit(v,t,a,2.6,.82);LB(v,t,a+.02,c['fall']-.04,'HER HEART','RACES')
    elif t<c['so']:                                  # pressure falls
        a=c['fall'];im=shroom(t);k=ss(t,a+.1,c['so']-.1);im=np.clip(im*(1-.25*k),0,255).astype(np.uint8);v,p=view(im,*keys(t,[(a,(148,262,1.40)),(c['so'],(148,292,1.22))]));vit(v,t,a,2.7,lp(.80,.30,k));LB(v,t,a+.02,c['so']-.04,'HER PRESSURE','STARTS TO FALL');int(t*7)%2 and edge(v,(224,30,50))
    elif t<c['start']:                               # the tempting plan
        a=c['so'];im=room(t,(3,4,3,5)[int(t*7)%4],.8,dawn=ss(t,a+.9,c['morn']+.3),glow=.9,hot=1.);v,p=view(im,*keys(t,[(a,(140,240,1.16)),(c['start'],(140,232,1.24))]));q=c['morn']+.30;x=card(v,t-a-.02,'ANTIBIOTICS','AND WAIT',330);cross(v,t-q,*x)
        if t>q:flash(v,(t-q)*2+.08) if t-q<.05 else None
    elif t<c['no']:                                  # start them, right now
        a=c['start'];im=bag(t);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['now'],(150,250,1.22)),(c['now']+.12,(150,262,1.32)),(c['no'],(150,280,1.40))]));LB(v,t,a+.02,c['now']-.03,'START THEM?','YES',None,GRN);LB(v,t,c['now'],c['no']-.04,'RIGHT','NOW',None,GRN)
    elif t<c['way']:                                 # no drug drains it
        a=c['no'];b=c['drainw'];v,p,z=world(t,keys(t,[(a,(306,250,1.30)),(b,(232,250,1.26)),(c['way'],(270,300,1.12))]),1.,1.,0.,germs=36,beads=ss(t,a-.2,b+.3),red=.3,hot=.8*ss(t,b,b+.3));staff(v,t,P_(t),1);LB(v,t,a+.03,b-.04,'NO DRUG','CAN DRAIN...',None,(12,156,132));LB(v,t,b,c['way']-.04,'...A BLOCKED','KIDNEY',p(STONE) if t>b+.12 else None)
    elif t<c['thin']:                                # a way out, tonight
        a=c['way'];o=GOR['dam'][8];im=gorge(o,t,0,cloud=.62);dx,dy=sh(t,1.);v,p=view(im,150+dx,lp(236,250,ss(t,a,c['thin']))+dy,lp(1.30,1.14,ss(t,a,c['thin'])));moonchip(v,t,c['ton2']-.10);staff(v,t,P_(t),1);LB(v,t,a+.03,c['thin']-.04,'SHE NEEDS','A WAY OUT',None,GOLD)
    elif t<c['or_']:                                 # a stent, ridden up from the bladder
        a=c['thin'];u=float(np.interp(t,[a-.1,a+.62,a+.95,c['or_']-.32],[0,USP-.03,USP+.05,1]));tip=STENT[int(cl(u)*(len(STENT)-1))];e=ss(t,c['or_']-.45,c['or_']);cam=(lp(lp(tip[0],330,.5),306,e),lp(cl(tip[1],300,900),368,e),lp(1.62,1.18,e));v,p,z=world(t,cam,1.,1.,0.,germs=20,stent=max(.02,u));staff(v,t,P_(t),1);LB(v,t,a+.03,c['or_']-.04,'A THIN TUBE UP','PAST THE STONE',None,GRN)
    elif t<c['drains']:                              # or through her back
        a=c['or_'];b=c['strt'];u=lp(UN,1.,ss(t,a+.05,b+.62));tip=NEPH[int(cl(u)*(len(NEPH)-1))];v,p,z=world(t,keys(t,[(a,(106,316,1.32)),(a+.55,(114,312,1.30)),(b+.1,(200,300,1.24)),(c['drains'],(256,284,1.24))]),1.,1.,0.,germs=24,neph=u,red=.2);staff(v,t,P_(t),1);LB(v,t,a+.03,b-.04,'OR ONE THROUGH','HER BACK',None,GRN);LB(v,t,b,c['drains']-.04,'STRAIGHT INTO','THE POND',p((288,270)) if t>b+.35 else None,GRN)
    elif t<c['stays']:                               # it drains
        a=c['drains'];b=c['drop'];k=lp(1.,.12,ss(t,a+.15,c['stays']-.1));v,p,z=world(t,keys(t,[(a,(256,284,1.24)),(b,(222,292,1.12)),(c['stays'],(244,286,1.16))]),k,1.,0.,germs=int(24*(1-ss(t,a,c['stays']))),neph=1.,nflow=1.9,red=.2*(1-ss(t,a,b)));staff(v,t,P_(t),1);LB(v,t,a+.02,b-.04,'IT','DRAINS',None,GRN);LB(v,t,b,c['stays']-.04,'THE PRESSURE','DROPS',None,GRN)
    elif t<c['alone']:                               # the stone stays for later
        a=c['stays'];b=c['until'];k=.12*(1-ss(t,a,b));cd=1-ss(t,b-.3,c['alone']-.35);v,p,z=world(t,keys(t,[(a,(250,320,1.2)),(a+.6,(330,440,1.9)),(b,(330,440,1.95)),(b+.6,(246,300,1.12)),(c['alone'],(246,290,1.14))]),k,cd,0.,germs=int(10*cd),neph=1.,nflow=1.2,drops=16);staff(v,t,P_(t),cd);x,y=p(STONE);LB(v,t,a+.02,b-.04,'THE STONE','STAYS FOR NOW',None,GOLD);LB(v,t,b,c['alone']-.04,'UNTIL INFECTION','HAS GONE',None,GRN)
        if a+.55<t<b-.05:tag(v,x-8,y+2,'LATER',t)
    elif t<c['fev']:                                 # alone it can often wait
        a=c['alone'];im=room(t,0 if (t%2.2)<2.08 else 6,0.,glow=.75);v,p=view(im,*keys(t,[(a,(150,262,1.22)),(c['fev'],(150,280,1.40))]));thermo(v,t,.14+.01*math.sin(t*3));LB(v,t,a+.02,c['fev']-.04,'A STONE ALONE','CAN OFTEN WAIT',p(FL_X[0],FL_X[1]+13) if t>a+.25 else None,GRN)
    elif t<c['loop']:                                # with a fever it can't
        a=c['fev'];im=shface(t);k=.14+.85*ss(t,a,a+.4);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['loop'],(150,232,1.26))]));thermo(v,t,k);LB(v,t,a+.02,c['loop']-.04,'WITH A FEVER','IT CAN\'T');int(t*7)%2 and edge(v,(224,30,50))
    else:
        im=room(t,0,0.,glow=0);v,p=view(im,*keys(t,[(c['loop'],(146,256,1.17)),(DUR,(146,262,1.24))]));thermo(v,t,.12+.012*math.sin(t*20))
    return cuts(v,t,C,['ton','what','kid','but','shut','river','still','pus','adds','press','noway','push','shak','heart','fall','so','start','no','way','thin','or_','stays','alone','fev','loop'])
if __name__=='__main__':main('dammedkidney',frame,DUR,sys.argv)
