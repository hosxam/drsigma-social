"""drawing for slowwires"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/slowwires']
from field import *
from facepe import paint
BX_,CE_,SY,FC,EV,CL,CA,YO,WK=[pk(n) for n in('box','cells','syn','face','eve','clin','call','young','walk')]
TEAL=(20,150,138);HCB=(94,176,255);APC=(250,180,120)
BLU=hx('0a1a52 14369a 2566d4 4c9cf6 94d0ff e4f8ff');APB=hx('6a2a10 a84c1e e08242 fab274 ffdcb0 fff6e6')
def _ball(r,p,l):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,p,l);return dict(im=q,m=(q!=(1,2,3)).any(-1))
BE={r:_ball(r,BLU,(4,10,40)) for r in(3,4,5,12,14)};AB={r:_ball(r,APB,(60,20,6)) for r in(4,13,17,22)}
RR=np.random.default_rng(11).random((600,6))
def glow(im,x,y,r,k,col=(255,206,96),mx=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def dust(im,t,n=26,col=(190,210,240),vy=5):motes(im,t,n,col)
# ------------------------------------------------ the shelf with the day box
def _shelf():
    n=noise(H,W,1.1,2);b=noise(H,W,16,4);v=.50+.05*n+.10*b;vein=np.abs(np.sin((X*.55+Y*.8+26*b)*.030));v-=.12*(vein<.05);c=ramp(np.clip(v,0,.99),hx('4a2c34 6a444a 8c6262 ac8078 c69e8e dcbaa6 eed6c2 faeade'),.9).astype(float)
    # slanted dawn light through a window
    u=X+.62*Y;w=((u>150)&(u<262)|(u>276)&(u<392)|(u>470)&(u<560));f=np.where(w,1.08,.66);f=np.floor(f*8+DZ*.8)/8;c*=f[...,None]*np.array([1.03,.95,.92]);return u8(c),w
SHELF,_lw=_shelf()
def boxs(t,ang,tab=None,hl=None):
    """ang {n: degrees open}; tab=(cell,height px,spin) one tablet"""
    im=SHELF.copy();b=BX_['box'];m=b['m'];s=np.roll(np.roll(m,12,0),14,1)&(DZ<.8);im[s]=u8(im[s]*.42);im[m]=b['im'][m]
    def lid(n):
        a=ang(n);j=int(np.argmin([abs(a-q) for q in BX_['an']]));d=BX_['lid'][n][j];x,y=BX_['cells'][n-1];paste(im,d['im'],d['m'],int(x-75),int(y-95-.3*61),ctr=False)
    if tab is not None:
        n,hgt,sp=tab;x,y=BX_['cells'][n-1];x0,y0=x-2,y+4
        k=max(0,1-hgt/150);e=(((X-x0-4)/20)**2+((Y-y0-8)/9)**2<1)&(DZ<.3+.5*k);im[e]=u8(im[e]*.4)
    for r in range(7):
        if tab is not None and hgt<34 and (tab[0]-1)%7==r:
            d=BX_['tab'] if sp is None else BX_['spin'][int(sp)%8];spr(im,d,x0,y0-hgt)
        lid(r+1);lid(r+8)
    if tab is not None and hgt>=34:d=BX_['spin'][int(sp or 0)%8];spr(im,d,x0,y0-hgt)
    q=_lw&m&(DZ<.30);im[q]=u8(im[q]*1.08+10);dust(im,t,22,(255,240,214));return im
# ------------------------------------------------ the mirror
def _bath():
    q=30;x=(X+7)%q;y=(Y+4)%q;g=(x<2)|(y<2);r=np.random.default_rng(3).random((30,20))[(Y//q).astype(int),(X//q).astype(int)];v=.50+.10*(r-.5)+.04*noise(H,W,1.2,5)+.10*(x<4)*1.+.08*(y<4)-.10*((x>27)|(y>27))+.12*np.exp(-(((X-150)/130)**2+((Y-40)/90)**2));c=ramp(np.clip(v,0,.99),hx('2a1a24 46303a 684a50 8c686a ae8a84 ccaca0 e4ccbc f6e8da'),.8);c[g]=(74,52,58);return c
BATH=_bath();MX0,MX1,MY0,MY1=30,270,58,418
def _rr(p,r=34):dx=np.maximum(np.maximum(MX0-p+r-X,X-(MX1+p-r)),0);dy=np.maximum(np.maximum(MY0-p+r-Y,Y-(MY1+p-r)),0);return np.hypot(dx,dy)<r
_mi,_mo=_rr(0),_rr(11);_ms=np.roll(np.roll(_mo,8,0),9,1)&~_mo
_v=.42+.10*noise(H,W,30,8)+.18*np.exp(-(((X-90)/90)**2+((Y-120)/120)**2));REF=ramp(np.clip(_v,0,.99),hx('10262c 1a3a40 285256 3c6e6e 588c88 7eaca4 a8ccc2 d4eae0'),.9)
def her(t,im,key='front',eye=.85,worry=.55,gaze=(0,0),smile=0.,tired=.7,y=300,mask=None):
    if (t*.41+.29)%1<.045:eye=.06
    F=FC[key];a=paint(F['im'],F['P'],F['face'],eye,worry,gaze,1.,0.,smile,0.,.05,tired=tired);b=int(round(1.3*math.sin(t*1.9)));o=im.copy();m=F['m'];e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(o,np.full_like(a,18),e,150,y+b);paste(o,u8(a),m,150,y+b)
    if y+b>260:o[y+b+258:]=o[min(H-1,y+b+257)]*0+np.array([70,30,80],np.uint8)
    if mask is None:im[:]=o
    else:im[mask]=o[mask]
def mirror(t,split=0.,**k):
    im=BATH.copy();q=_ms&(DZ<.8);im[q]=u8(im[q]*.45);fr=_mo&~_mi;v=.55+.3*((X-150)/150*-.5+(260-Y)/260*.5)+.05*noise(H,W,2,3);im[fr]=ramp(np.clip(v,0,.99),hx('3a1c10 6a3a1c 9c6230 c88e4c e8bc78 fae2ae'),.8)[fr];im[_mo&~cv2.erode(_mo.astype(np.uint8),np.ones((3,3))).astype(bool)]=(28,14,16);im[cv2.dilate(_mi.astype(np.uint8),np.ones((3,3))).astype(bool)&~_mi]=(30,16,16);im[_mi]=REF[_mi]
    her(t,im,mask=_mi,y=306,**k)
    if split>0:
        x1=int(lp(MX0,150,split));z=_mi&(X<x1);g=im@np.array([.3,.59,.11]);im[z]=u8(g[...,None]*np.array([.98,.92,.80])*.96)[z];w=_mi&(np.abs(X-x1)<=1.5);im[w]=(255,244,214);w=_mi&(np.abs(np.abs(X-x1)-2.5)<=.6);im[w]=(40,20,30)
    s=_mi&(((X+Y*.55)%210<16)|((X+Y*.55+26)%210<5))&(DZ<.16);im[s]=u8(im[s]*.6+100)
    # shelf edge under the mirror
    q=Y>446;v=.62-.25*(Y>458)+.05*noise(H,W,1.4,9);im[q]=ramp(np.clip(v,0,.99),hx('3a2430 5e4048 86625e ac8a7e d0b4a2 f0dcca'),.8)[q];im[(Y>444)&(Y<=446)]=(26,12,20);return im
def tagc(v,x,y,s,col=(232,92,96),w=None,u=1.):
    """little tear-off calendar leaf"""
    w=w or 20+len(s)*13;y=int(lp(-60,y,u));h=38
    if y<-40:return
    a,b=max(0,y),max(0,y+h);v[max(0,y+3):b+3,x+3:x+w+3]=(10,8,16);v[max(0,y-2):b+2,x-2:x+w+2]=(20,16,26);v[a:b,x:x+w]=(248,240,222);v[a:max(0,y+9),x:x+w]=col
    for i in(8,w-10):v[max(0,y-4):max(0,y+4),x+i:x+i+3]=(60,56,70)
    txt(v,(x+w//2,y+23),s,VT(32),(30,22,36),'mm')
# ------------------------------------------------ head, brain
BGH=bgd('070818 0d1130 151c4c 20306e 304a92',6,(160,180,120))
def ghost(t,k,ins=0.):
    """profile as glass, brain inside. k glow of the brain"""
    im=BGH.copy();P=FC['prof'];m=P['m'].copy();m[330:]=False;g=(P['im']@np.array([.3,.59,.11]))/255.;e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);d=cv2.GaussianBlur(m.astype(np.float32),(0,0),9);r=np.clip(1.6-1.6*d,0,1);c=ramp(np.clip(.10+.42*g+.55*r,0,.99),hx('0c1638 14285c 1e4082 2e62ac 4a8cd0 7cbcec bce6fc'),.9);q=m&(DZ<np.clip((332-Y)/60,0,.80));im[q]=c[q];e&=Y<300;im[e]=(150,214,250);B=FC['brain'];bm=B['m'];im[bm]=u8(B['im']*(.78+.22*k)*np.array([1.,.92,1.0]))[bm]
    glow(im,170,190,120,.4*k,(255,200,230),.25);return im,m
def tank(t,lv,shk=0.):
    im,m=BGH.copy(),FC['prof']['m'].copy();m[330:]=False;im=u8(im*.9);e0=cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0;e1=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0
    im[m]=u8(im*.55+np.array([30,44,70])*.5)[m];ys=np.nonzero(m)[0];y0,y1=ys.min(),ys.max();sf=y1-(y1-y0)*lv+3*np.sin(X*.07+t*6)+1.5*np.sin(X*.15-t*9);w=m&(Y>sf);n=.42+.18*(Y-y0)/(y1-y0)*-1+.10*np.sin(X*.05+t*2+Y*.03)+.05*noise(H,W,3,3);im[w]=ramp(np.clip(n+.12,0,.99),hx('0a2268 1440a0 2468d0 449af0 86caff d2f2ff'),.9)[w];s=m&(np.abs(Y-sf)<1.6);im[s]=(226,246,255)
    for a,b,c_,d,f,_ in RR[:60]:
        x=20+a*250+4*math.sin(t*3+d*6);y=y1-((t*(20+40*c_)+b*400)%(y1-y0));xi,yi=int(x),int(y)
        if 3<xi<296 and m[yi,xi] and y>sf[yi,xi]+6:spr(im,BE[3 if c_<.6 else 4],x,y)
    k=e0&~e1;im[k]=(18,30,60);k=e1&~m;im[k]=(178,226,250);h=m&(np.roll(m,-7,1)==False)|(m&~np.roll(m,9,1));im[h&(DZ<.5)]=(206,238,255);return im
def pour(im,t,x,y0,y1):
    for i in range(16):a,b,c_=RR[400+i,:3];q=(t*2.4+a)%1;spr(im,BE[4],x+(b-.5)*16,lp(y0,y1,q*q))
# ------------------------------------------------ two cells
BGC=bgd('06041a 0e0a30 181248 241c62 34307e',9,(150,250,120))
_f=noise(H,W,22,12);BGC=u8(BGC*np.clip(.9+.22*_f,.6,1.3)[...,None])
def cells2(t,u,pulse=None,ring=None,dim=0.):
    im=BGC.copy()
    for i in range(46):
        a,b,c_,d,e,_=RR[100+i];x=int((a*W+t*3*c_)%W);y=int((b*H-t*3*c_)%H);im[y,x]=(90,80,150) if c_<.6 else (150,140,210)
    o=CE_[int(round(cl(u/5)*20))];m=o['m'];s=np.roll(np.roll(m,9,0),7,1)&~m&(DZ<.6);im[s]=u8(im[s]*.5);im[m]=o['im'][m]
    if pulse is not None:     # a spark runs down the axon, then the other cell answers
        A=[o['soma'][0]]+o['ax'];p=pulse
        if p<1:
            j=p*(len(A)-1);i=int(j);f=j-i;q=A[min(i,len(A)-1)];w=A[min(i+1,len(A)-1)];x,y=lp(q[0],w[0],f),lp(q[1],w[1],f);glow(im,x,y,26,1.,(255,240,190),.75);glow(im,x,y,9,1.4,(255,255,255),.9)
        else:
            r=(p-1)*330;g=o['gap'];d=np.hypot(X-g[0],Y-g[1]);k=m&(Y>g[1])&(np.abs(d-r)<26)&(DZ<.62*(1-np.abs(d-r)/26));im[k]=u8(im[k]*.4+np.array([255,236,170])*.62)
    for i,q in enumerate(o['new']):
        k=u-i
        if 0<k<1.25:glow(im,q[0],q[1],24,.9*(1-abs(k-.9)/.9) if k<1.8 else 0,(255,232,150),.6)
        if 1<=k<1.35:cv2.circle(im,(int(q[0]),int(q[1])),int(6+(k-1)*70),(255,240,190),1)
    return im,o['gap']
# ------------------------------------------------ the gap, close
yb=lambda x:214-((x-150)/150)**2*40
yr=lambda x:322+((x-150)/150)**2*34
_vb=yb(X)-Y;_vr=Y-yr(X)
def _mem(im,f,s,pal,line):
    """double layer of lipids along y=f(x); s=+1 heads face down first"""
    xs=np.arange(-4,W+8,6.4)
    for off,c0 in((0,1),(17,0)):
        for x in xs:
            y=f(x)-s*off;y2=f(x)-s*(off+(-7 if off else 7));cv2.line(im,(int(x-1),int(y)),(int(x-1),int(y2)),pal[1],1);cv2.line(im,(int(x+1),int(y)),(int(x+1),int(y2)),pal[1],1)
    for off in(0,17):
        for x in xs:c=(int(round(x)),int(round(f(x)-s*off)));cv2.circle(im,c,4,line,-1);cv2.circle(im,c,3,pal[2],-1);cv2.circle(im,(c[0]-1,c[1]-1),1,pal[3],-1)
def _syn():
    n=noise(H,W,2.2,3);b=noise(H,W,18,4);im=ramp(np.clip(.34+.10*b+.03*n,0,.99),hx('050c22 0a1836 10264e 183868 245082 366c9c'),.9)
    k=_vb>17;d=np.clip(_vb/210,0,1);v=.50+.09*b+.05*n-.22*d+.12*np.exp(-_vb/20.);im[k]=ramp(np.clip(v,0,.99),hx('1a0a34 2a1250 42206e 5c328e 7a4aac 9a6cc6 bc96de'),.9)[k]
    k=_vr>17;d=np.clip(_vr/180,0,1);v=.52+.09*b+.05*n-.22*d-.16*np.exp(-((_vr-30)/9.)**2);im[k]=ramp(np.clip(v,0,.99),hx('30081e 501030 761e42 9c3450 c0525e da7a72 f0a890'),.9)[k]
    k=(_vb>0)&(_vb<=17);im[k]=(44,20,66);k=(_vr>0)&(_vr<=17);im[k]=(70,18,40)
    # threads of the cell skeleton
    for i in range(7):
        a,c_,d=RR[30+i,:3];P=bez([(int(a*300),-10),(int(a*300+40*(c_-.5)),70),(int(150+(a-.5)*200),130),(int(150+(d-.5)*260),186)],20).astype(np.int32);cv2.polylines(im,[P],False,(58,30,100),3);cv2.polylines(im,[P],False,(126,88,178),1)
        P=bez([(int(a*300),530),(int(a*300+40*(c_-.5)),460),(int(150+(a-.5)*200),420),(int(150+(d-.5)*260),366)],20).astype(np.int32);cv2.polylines(im,[P],False,(110,30,56),3);cv2.polylines(im,[P],False,(214,112,110),1)
    # a mitochondrion
    e=((X-54)*.92+(Y-84)*.39)/44;f=(-(X-54)*.39+(Y-84)*.92)/20;r=np.hypot(e,f);k=r<1.12;im[k]=(40,12,30);k=r<1;im[k]=ramp(np.clip(.62-.25*r+.20*np.sin(e*17+1.2*np.sin(f*3))-.1*f,0,.99),hx('3a1010 6a2418 9c4422 cc6e34 eaa054 fcd48c'),.8)[k]
    _mem(im,yb,1,((60,24,90),(150,112,196),(206,170,236),(250,236,255)),(24,8,44));_mem(im,yr,-1,((90,24,50),(206,120,120),(248,190,170),(255,238,226)),(46,8,28));return im
SYN=_syn();RX=(52,96,140,184);PX=236;PY=yb(PX)-4;VX=112
for x in RX:d=SY['rec'];spr(SYN,d,x,yr(x)+4)
def _ves(r):
    im=np.zeros((60,60,3),np.uint8);yy,xx=np.mgrid[0:60,0:60]-30.;d=np.hypot(xx,yy);k=d<r+2;im[k]=(24,8,44);k=d<r;v=.35+.35*((-xx-yy)/r*.4+.4)+.25*(d>r-4);im[k]=ramp(np.clip(v,0,.99),hx('2c1656 482a80 6c48a8 9470ca c0a2e6 ecdcff'),.8)[:60,:60][k] if False else hx('2c1656 482a80 6c48a8 9470ca c0a2e6 ecdcff')[np.clip((v*6).astype(int),0,5)][k];return dict(im=im,m=d<r+2)
VS=_ves(20)
def vesicle(im,x,y,seed,n=9,s=1.):
    spr(im,VS,x,y)
    for i in range(n):a=i*2.4+seed;r=2.6*math.sqrt(i)*1.75;spr(im,BE[4],x+r*math.cos(a),y+r*math.sin(a))
NB=64
def bpos(i,t,rel,pm,blk):
    """serotonin bead i at time t. rel release start, pm pump starts pulling, blk blocked from"""
    a,b,c_,d,e,f=RR[200+i];wave=i//22;t0=rel+wave*.95+.012*(i%22)
    if t<t0:return None
    u=t-t0;k=1-math.exp(-u*4.2);tx=28+a*248;lo,hi=yb(tx)+16,yr(tx)-22;ty=lp(lo,hi,.15+.8*b);x=lp(VX,tx,k)+5*math.sin(t*1.7+d*6);y=lp(yb(VX)+2,ty,k)+4*math.cos(t*1.9+e*6)
    if pm is not None and f<.75:
        tp=max(pm+c_*1.5,t0+.7);w=t-tp
        if w>0 and (blk is None or tp<blk-.3):
            q=ss(w,0,.38);x=lp(x,PX,q);y=lp(y,PY+36,q)
            if w>.38:
                r=cl((w-.38)/.34);x=PX;y=lp(PY+36,PY-40,r)
                if w>.72:r=1-math.exp(-(w-.72)*2.6);x=lp(PX,150+(a-.3)*150,r);y=lp(PY-40,40+120*b,r)
                if w>1.7:return None
    return x,y
def synapse(t,rel,pm=None,blk=None,extra=0):
    im=SYN.copy()
    for i in range(6):x=60+i*34+6*math.sin(t*.9+i*2);y=128+26*math.sin(i*2.1)+5*math.cos(t*1.1+i);vesicle(im,x,y,i+t*.4) if i not in(0,) else None
    # the one that opens
    for w in range(3):
        q=t-(rel+w*.95);y=yb(VX)
        if -.5<q<0:vesicle(im,VX,lp(y-60,y-24,ss(q,-.5,-.05)),w)
        elif 0<=q<.34:
            o=1-q/.34;cv2.ellipse(im,(VX,int(y-8)),(int(17*o+4),int(26*o+2)),0,0,360,(16,30,64),-1);cv2.ellipse(im,(VX,int(y-8)),(int(17*o+5),int(26*o+3)),0,180,360,(206,170,236),2)
    ph=0. if blk is not None or pm is None else ((t-pm)*2.0)%1;k=4 if pm is None else int(round((0 if blk is not None else .5-.5*math.cos(2*math.pi*ph))*8));k=0 if pm is not None and blk is not None else k;hit=0
    P=[]
    for i in range(NB if extra else 44):
        q=bpos(i,t,rel,pm,blk)
        if q:P.append(q)
    front=[]
    for x,y in P:
        if abs(x-PX)<3 and y<PY+30:front.append((x,y));continue
        spr(im,BE[4 if (x*7)%3<2 else 5],x,y);
        if y>yr(x)-30 and min(abs(x-r) for r in RX)<8:hit=1;glow(im,x,yr(x)-4,18,.7,(255,222,130),.5)
    d=SY['pump'][k];spr(im,d,PX,PY)
    for x,y in front:spr(im,BE[4],x,y)
    if blk is not None:spr(im,AB[4],PX,PY+16);spr(im,AB[4],PX,PY+16,1.6)
    return im
# ------------------------------------------------ the pump, very close
def _pbg():
    n=noise(H,W,2.2,5);b=noise(H,W,20,6);im=ramp(np.clip(.30+.10*b+.03*n,0,.99),hx('050c22 0a1836 10264e 183868 245082 366c9c'),.9);k=Y<232;im[k]=ramp(np.clip(.46+.10*b+.05*n-.18*(232-Y)/232,0,.99),hx('1a0a34 2a1250 42206e 5c328e 7a4aac 9a6cc6 bc96de'),.9)[k]
    k=(Y>166)&(Y<304);im[k]=ramp(np.clip(.30+.04*n,0,.99),hx('2a1040 3c1c58 542c74'),.8)[k]
    for x in range(-6,W+12,19):
        for y,s in((172,1),(298,-1)):
            for dx in(-4,4):
                P=np.array([(x+dx,y+s*8),(x+dx+3*math.sin(x+dx),y+s*28),(x+dx-2,y+s*56)],np.int32);cv2.polylines(im,[P],False,(60,26,84),4);cv2.polylines(im,[P],False,(178,140,214),2)
            kit._b(im,x,y,10,hx('3a1c60 6a44a0 9c78cc ccb0ee f4e8ff'),(24,8,44))
    return im
PBG=_pbg()
def pumpc(t,arr,s=0):
    """arr: moment the drug bead seats; before it the pump works"""
    im=PBG.copy();q=t-arr
    for i in range(16):a,b,c_,d,e,_=RR[460+i];x=(a*340-20+t*14*(c_-.5));y=20+b*130+5*math.sin(t*1.4+d*6);spr(im,BE[5],x,y)
    ph=(t*1.45)%1;o=.5-.5*math.cos(2*math.pi*ph) if q<-.16 else 0.;k=int(round(o*12));bl=q>=0
    if q<-.16:       # one bead rides up
        x,y=150,lp(392,60,ph);w=[(x+3*math.sin(t*9),y)]
    else:w=[]
    d=SY['big'][k if not bl else 2];jx=int(round(5*math.exp(-q*9)*math.sin(q*70))) if bl else 0;spr(im,d,150+jx,236)
    for x,y in w:spr(im,BE[14],x,y)
    u=ss(q,-.55,0);x=lp(20,150,u)+jx;y=lp(470,262,u**1.3)
    if q>-.6:
        if bl:glow(im,150,262,76,.55+.15*math.sin(t*9),(255,180,110),.5)
        spr(im,AB[22],x,y)
        if 0<=q<.3:cv2.circle(im,(150,262),int(18+q*330),(255,226,180),2)
    n=26
    for i in range(n):
        a,b,c_,d_,e,f=RR[500+i];x=20+a*262;y=336+b*150+6*math.sin(t*2+d_*6)
        if bl:                       # they come up to the door and turn back
            z=abs(math.sin((t*1.3+f)*math.pi)) if i<9 else 0;x=lp(x,150+(a-.5)*46,z*.8);y=lp(y,308,z*.9)
        if abs(x-150)<16 and y<330 and not bl:continue
        spr(im,BE[12 if c_<.5 else 14],x+5*math.sin(t*1.6+e*6),y)
    return im
def clock(v,x,y,r,t,q,spd=2.6):
    """a wall clock whose hours race"""
    k=ss(q,0,.14);r=int(r*k)
    if r<4:return
    cv2.circle(v,(x+3,y+3),r+4,(8,6,16),-1);cv2.circle(v,(x,y),r+4,(24,16,30),-1);cv2.circle(v,(x,y),r+2,(224,160,90),-1);cv2.circle(v,(x,y),r-1,(250,242,224),-1)
    for i in range(12):a=i*math.pi/6;p=lambda z:(int(x+z*math.sin(a)),int(y-z*math.cos(a)));cv2.line(v,p(r-3),p(r-(8 if i%3==0 else 5)),(60,40,60),2 if i%3==0 else 1)
    a=q*spd*2*math.pi;cv2.line(v,(x,y),(int(x+r*.74*math.sin(a)),int(y-r*.74*math.cos(a))),(40,28,50),2);a/=12;a+=2.2;cv2.line(v,(x,y),(int(x+r*.5*math.sin(a)),int(y-r*.5*math.cos(a))),(214,72,66),3);cv2.circle(v,(x,y),3,(40,28,50),-1)
# ------------------------------------------------ gauges
def hud(v,t,t0,ser,mood,y=26):
    u=ss(t,t0,t0+.16);y=int(lp(-70,y,u));h=60
    if y<-60:return
    a=max(0,y);v[max(0,y+3):max(0,y+h+3),17:259]=(6,6,12);v[max(0,y-2):max(0,y+h+2),12:258]=(18,14,28);v[a:max(0,y+h),14:256]=(14,20,40)
    for i,(n,val,c) in enumerate((('SEROTONIN',ser,HCB),('MOOD',mood,(255,196,92)))):
        yy=y+3+i*28;
        if yy<0:continue
        txt(v,(20,yy-2),n,VT(32),(236,236,246));N=9
        for j in range(N):
            x=146+j*12;v[yy+4:yy+22,x:x+9]=(38,44,72)
            f=cl(val*N-j)
            if f>.02:e=int(round(18*f));v[yy+22-e:yy+22,x:x+9]=c;v[yy+22-e:yy+24-e,x:x+9]=tuple(min(255,q+60) for q in c)
# ------------------------------------------------ evening room
_sk=ramp(np.clip(.30+.40*(1-Y/H)+.06*noise(H,W,14,4),0,.99),hx('0c0c2c 161842 24285c 383c78 545494'),.9)
for a,b,c_,d,e,g in RR[200:280]:_sk[int(b*300),int(a*W)]=(236,236,255)
def _ev(o):b=u8(o['n'].astype(float)*.95+o['m']*.7+o['l']*.95+o['h']*.0);s=_sk.copy();cv2.circle(s,(72,64),12,(250,244,214),-1);cv2.circle(s,(78,60),11,tuple(int(q) for q in _sk[60,78]),-1);b[o['sky']]=s[o['sky']];return b
EVE=[_ev(o) for o in EV['o']]
def evening(t,a):
    i=2 if t-a<.0 else 0
    if (t*.41)%1<.05:i=1
    im=EVE[i].copy();dust(im,t,16,(255,226,170));glow(im,262,250,90,.35+.04*math.sin(t*9),(255,190,110),.3);return im
# ------------------------------------------------ talk, call
def clinic(t,q):
    k=ss(q,.1,.7);i=3 if (t*.41)%1<.05 else int(round(k*2));im=CL[i].copy();dust(im,t,18,(255,240,214));return im
def bubble(v,x,y,q,s='?',w=60,h=44,tail=1,fl=0.):
    u=ss(q,0,.14)
    if u<=0:return
    w,h=int(w*u),int(h*u);x0,y0=x-w//2,y-h//2
    if h<6:return
    P=np.array([(x+tail*6,y0+h-3),(x+tail*20,y0+h-3),(x+tail*26,y0+h+15)],np.int32);cv2.fillPoly(v,[P+np.array([0,2],np.int32)],(20,16,26));cv2.rectangle(v,(x0-2,y0-2),(x0+w+2,y0+h+2),(20,16,26),-1);cv2.rectangle(v,(x0,y0),(x0+w,y0+h),(250,244,228),-1);cv2.fillPoly(v,[P],(250,244,228))
    if u>.95:txt(v,(x,y+1),s,VT(48),(30,110,108),'mm')
_cn=bgd('0a0c24 121840 1c2658 2a3874 3e5090',4,(150,170,120));_cd=bgd('4a2c26 744a3a 9c6c50 c49470 e4bc96 f8e0c0',6,(170,150,120))
def callp(t,q,talk=True):
    """two people, one line: her in the night, the doctor in the day"""
    im=np.zeros((H,W,3),np.uint8);cut_=214-.16*(X-150);T=_cn.copy();B=_cd.copy();m1=int(t*5.2)%3==0;m2=int(t*4.6+1)%3==0;a=ss(q,0,.22);b=ss(q,.55,.80)
    for c in range(0,24):a_,b_=RR[c,:2];T[int(20+b_*160),int(a_*299)]=(220,224,255)
    d=CA['her'][1 if m1 and q<1.4 else 0];spr(T,d,146-(1-a)*160,142+1.2*math.sin(t*2));d=CA['doc'][1 if m2 and q>1.1 else 0];g=np.zeros((H,W),bool);spr(B,d,160+(1-b)*190,312+1.2*math.sin(t*2+1))
    k=Y<cut_;im[k]=T[k];im[~k]=B[~k] if b>0 else u8(B*.45)[~k];im[np.abs(Y-cut_)<4]=(20,14,28);im[np.abs(Y-cut_)<2]=(255,236,196)
    if b>0:                         # the call travels
        for j in range(5):r=(t*1.6+j*.2)%1;x=int(lp(96,214,r));y=int(214-.16*(x-150));cv2.circle(im,(x,y),4,(20,14,28),-1);cv2.circle(im,(x,y),3,(120,240,214),-1)
    return im
def young(t,q):
    im=field(t,3.,0.,'dusk',(),wind=1.6);im=u8(im*.92);d=YO[int(round(.5+.5*math.sin(t*2.2)))];spr(im,d,150,330);return im
def shade_in(v,k,col=(8,8,22)):
    """dark closing in from the edges, dithered"""
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot((xx-VW/2)/150,(yy-190)/250);q=np.clip((d-.95+.75*k)*1.5,0,1)*.9;m=np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW]<q;v[m]=u8(v[m]*.22+np.array(col)*.7);return v
