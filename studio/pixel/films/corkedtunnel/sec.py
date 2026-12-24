"""one pore in cut skin: a tunnel, an oil gland at its side, a cork. baked in swell steps, everything else live"""
from kit import *
import kit
A_='/home/claude/px/vid/corkedtunnel/a/'
FH=640;SY=170;XC=138
yy,xx=np.mgrid[0:FH,0:W].astype(float);RM=np.tile(B8+.5,(FH//8+1,W//8+1))[:FH,:W];DI=RM-.5
def rp(v,p,d=.8):
    h_,w_=v.shape;n=len(p);b=np.tile(B8,(h_//8+1,w_//8+1))[:h_,:w_];return p[np.clip(np.floor(np.clip(v,0,.999)*n+b*d),0,n-1).astype(int)]
AIR=hx('1a2258 26327a 34489c 4a66ba 6c8cd2 98b4e6');DER=hx('1a103c 281a56 3c2a72 533c90 6e56aa 8e78c2 b4a2d8');EPI=hx('8a2c34 b24a42 d06e54 e6946e f4b890 fcd8b4 fff0d8')
COR=hx('a86c3c c89458 e2ba80 f4dcaa fff4d6');GL=hx('b06a22 d4983c ecc060 f8dc8c fdeeb8 fffae2');OIL=hx('8a4a04 b87008 dc9a14 f4c030 fee068 fff6b0');LUMP=hx('10061c 1c0c2a 2c143a 40204c');INK=(26,8,22)
GX,GY=232,SY+212                       # oil gland
DUCT=[(GX-12,GY-4),(206,GY-14),(184,GY-20),(150,GY-14)]
VES=bez([(306,600),(262,540),(296,430),(284,330),(306,250)],60)
VES2=bez([(-6,560),(40,520),(20,420),(52,330),(30,250)],60)
def surf(x,s):return SY+3*np.sin(x/37.)+1.5*np.sin(x/14.+1)-40*s*np.exp(-((x-XC)/66)**2)
def axis(y):return XC+4*np.sin((y-SY)/70.)
def half(y,s,mode=0):
    """tunnel half-width. mode 0 normal mouth, 1 closed whitehead, 2 open blackhead"""
    u=y-SY+40*s;q=y-SY;m=(13*np.exp(-np.clip(u,0,999)/15.),0,20*np.exp(-np.clip(u,0,999)/26.))[mode]
    w=11.5+m+s*46*np.exp(-((q-92)/52.)**2)+s*9*np.exp(-((q-185)/60.)**2);w=np.where(q>250,w-7*np.clip((q-250)/60,0,1),w)
    if mode==1:w=w*np.clip((u-9)/16.,0,1)**.5
    return np.where(q>388,w*np.clip((404-q)/16,0,1)**.5,w)
def _derm():
    n1=noise(FH,W,1.2,3);n2=noise(FH,W,5,4);n3=noise(FH,W,20,5)
    v=.46+.21*np.sin((yy+10*np.sin(xx/30.+n3)+xx*.3)/5.0+1.7*n3)+.09*n2+.05*n1-.10*np.clip((yy-SY-120)/420,0,1);im=rp(v,DER)
    r=np.random.default_rng(6)
    for i in range(110):
        a,b=int(r.integers(4,W-4)),int(r.integers(SY+80,FH-20));cv2.ellipse(im,(a,b),(5,2),int(r.integers(-25,25)),0,360,(30,12,56),-1);cv2.line(im,(a-2,b-1),(a+1,b-1),(150,130,214),1)
    # fat at the bottom
    fl=600+7*np.sin(xx/22.)+4*np.sin(xx/9.);F,_,_g=cells(FH,W,30,26,hx('8a5a14 b47e22 d8a43a eec45e f8dc8a fdeeb8'),(80,40,30),7,jit=.36,lw=1.5);k=yy>fl;im[k]=F[k];im[np.abs(yy-fl)<1.6]=INK
    def ves(P,w,c):
        P=[np.array(P).round().astype(np.int32)]
        for a,cc in((w+4,INK),(w,c[0]),(max(1,w-4),c[1])):cv2.polylines(im,P,False,cc,a)
        cv2.polylines(im,[P[0]-np.array([2,0])],False,c[2],1)
    AR=((140,20,40),(206,48,58),(255,160,140));ves(VES,13,AR);ves(VES2,9,AR);ves(bez([(52,330),(70,300),(60,268),(30,250)],20),5,AR);ves(bez([(286,340),(262,300),(270,262),(306,250)],20),5,AR)
    return im
def bake(s,mode):
    D=_D();sf=surf(xx,s);d0=yy-sf;w=half(yy,s,mode);ax=axis(yy);dx=xx-ax;e=np.abs(dx)-w;g=np.gradient(w,axis=0);e=e/np.sqrt(1+g*g);n1=noise(FH,W,1.2,13);n2=noise(FH,W,5,14)
    # dermis is pushed aside by the bulge
    push=(half(yy,s,mode)-half(yy,0,mode))*np.exp(-np.clip(e,0,999)/55.);sx=np.clip(xx-np.sign(dx)*push,0,W-1);sy=np.clip(yy+40*s*np.exp(-((xx-XC)/66)**2)*np.exp(-np.clip(d0,0,999)/90),0,FH-1);im=cv2.remap(D,sx.astype(np.float32),sy.astype(np.float32),0)
    du,_=polyd(xx,yy,DUCT);du-=6.5
    # gland lobes
    LO=[(GX+2,GY-20,24),(GX+22,GY+6,22),(GX+4,GY+30,25),(GX-18,GY+16,20),(GX+24,GY+36,17),(GX+28,GY-22,15)]
    ld=np.min([np.hypot(xx-a,(yy-b)*1.04)-r for a,b,r in LO],0)
    k=ld<3.4;im[k]=INK;C,_i,gp=cells(FH,W,9,9,GL,(150,92,40),21,jit=.42,nuc=(2.2,2.,((110,56,40),(156,88,60),(220,170,120)),.9));sh=(.5-.012*(xx-GX)-.010*(yy-GY));k=ld<1.6;im[k]=C[k];kk=k&(ld>-5);q=((xx+yy*.7)/6.)%1;im[kk]=rp(.45+.3*np.sin(q*6.28),hx('8a4a2c b4703c d89a58 f0c888'))[kk]
    k=(ld<1.6)&(sh<.30+DI*.2);im[k]=(im[k]*.72).astype(np.uint8)
    for a,b,r in LO:
        t=np.hypot(xx-a,(yy-b)*1.04)-r;z=(np.abs(t)<1.0)&(ld>-7);im[z]=(110,56,30)
    cen=np.hypot((xx-GX-1)/15.,(yy-GY-4)/17.)-1;cen*=12
    LU=np.minimum(np.minimum(e,du),cen);LU=np.where((d0<-1)|((mode==1)&(d0<10)),9e3,LU)
    # epidermis: also runs down the tunnel as its lining
    rete=36+8*np.sin(xx/13.)+4*np.sin(xx/6.1+2)+1.5*n2;rete=np.where(np.abs(dx)<w+30,np.maximum(rete,30),rete);wl=9+5*np.clip((SY+290-yy)/70,0,1)
    inn=(d0>=0)&((d0<rete)|(e<wl)|((du<7)&(ld>0)));dep=np.maximum(rete-d0,np.maximum(wl-e,np.where(ld>0,7-du,-9)))
    k=(d0>=0)&(dep>-2)&~inn;im[k]=INK
    E,_i,_g=cells(FH,W,11,10,EPI,(120,34,44),9,jit=.42,nuc=(2.6,2.3,((40,30,96),(70,64,150),(150,150,220)),.95));im[inn]=E[inn]
    k=inn&(dep<8);p=(((xx+yy)*.72)/6.2)%1;q=rp(.60-1.0*np.abs(p-.5)+.06*n1,hx('5a1636 84284a b04862 d87c80'));im[k]=q[k];k=inn&(dep<1.3);im[k]=INK
    cor=(d0>=0)&(d0<10)&(LU>0);q=rp(.55+.32*np.sin(d0*1.7+1.2*np.sin(xx/17.)+n2)+.06*n1,COR);im[cor]=q[cor]
    k=(LU>0)&(LU<4.2)&(d0>8)&(yy-SY<235);q=rp(.60+.26*np.sin(yy*.9)+.06*n1,COR);im[k]=q[k]          # flat top cells line the tunnel too
    k=(LU>0)&(LU<1.5);im[k]=INK
    k=(np.abs(d0)<1.3)&(LU>0);im[k]=(255,250,232)
    lum=LU<=0;v=.45-.02*dx/np.maximum(w,6)*6+.12*n2;im[lum]=rp(v,LUMP)[lum]
    # bulb of the fine hair
    b=np.hypot((xx-axis(566.))/15.,(yy-566)/19.);k=(b<1.18);im[k]=INK;C2,_i,_g=cells(FH,W,8,8,hx('6e2438 98404c c46c64 e49c84 f8ccac'),(90,24,44),31,jit=.42,nuc=(2.,1.7,((50,20,80),(90,50,130),(170,130,200)),.9));k=b<1.06;im[k]=C2[k];b=np.hypot((xx-axis(566.))/6.,(yy-574)/11.);k=b<1.2;im[k]=INK;k=b<1;im[k]=(214,70,70)
    k=d0<-1.2;im[k]=0
    red=np.clip(1.15-LU/62.,0,1)*(LU>0)*(d0>=0)*np.clip((SY+255-yy)/110,0,1)**.7;red=np.where(d0<0,0,red)
    return dict(im=im,air=d0<-1.2,lum=lum,red=(red*255).astype(np.uint8),sf=surf(np.arange(W),s),w=half(np.arange(FH).astype(float),s,mode),s=s,mode=mode,e=np.clip(LU,-60,60).astype(np.float32))
_dc=[]
def _D():
    if not _dc:_dc.append(_derm())
    return _dc[0]
NS=13
def _all():return dict(n=[bake(i/(NS-1),0) for i in range(NS)],w=bake(.62,1),b=bake(.40,2))
def cache(f,fn):
    p=A_+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
B=cache('sec',_all)
_v=.40+.35*np.exp(-((xx-70)**2+(yy-70)**2)/9000)+.05*noise(FH,W,26,8)-.0010*yy;SKY=rp(np.clip(_v,0,.99),AIR,.9)
# ---------------------------------------------------------------- small things, cached
_bc={}
def ball(im,x,y,r,pal,line=INK):
    k=(round(r*2),pal)
    if k not in _bc:
        r_=k[0]/2;n=int(r_*2+7)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r_,hx(pal),line);_bc[k]=np.dstack([q,(q!=(1,2,3)).any(-1)*255]).astype(np.uint8)
    M.spr(im,_bc[k],x,y)
PH='5a0c3c 96205c cc3c80 f070a4 ffb4d0 ffffff';PO='9a5406 c8800c eeb01e ffd850 fff4b0 ffffff';PF='7c9cd0 a8c4ec cfe2fa eef8ff ffffff';PB='0a5c86 1690b8 46c0dc 9ae8f2 ffffff';PV='3a1478 5c2cb0 8a58dc bc94f6 f0e0ff'
def foamb(im,x,y,r):ball(im,x,y,r,PF,(96,120,176))
def _rod():
    o=[]
    for a in range(24):
        q=np.zeros((29,29,3),np.uint8);th=a*math.pi/12;c,s=math.cos(th),math.sin(th);P=np.array([(14+c*u-s*2.2*math.sin(u*.22)*.6,14+s*u+c*2.2*math.sin(u*.22)*.6) for u in np.linspace(-8,8,9)]).round().astype(np.int32)
        for w,col in((10,(4,40,36)),(7,(24,140,104)),(5,(66,196,136))):cv2.polylines(q,[P],False,col,w)
        cv2.polylines(q,[P[1:8]-np.array([1,1])],False,(196,255,206),1);cv2.circle(q,tuple(int(i) for i in P[2]),1,(12,92,78),-1);cv2.circle(q,tuple(int(i) for i in P[6]),1,(12,92,78),-1);o.append(np.dstack([q,q.any(-1)*255]).astype(np.uint8))
    return o
ROD=_rod()
def rod(im,x,y,a,dead=0.):
    q=ROD[int(round(a/(math.pi/12)))%24]
    if dead>0:
        q=q.copy();g=(q[...,:3]@np.array([.3,.59,.11]))[...,None];q[...,:3]=(q[...,:3]*(1-dead)+(g*.7+60)*dead).astype(np.uint8);q[...,3]=np.where(np.tile(B8+.5,(4,4))[:29,:29]<1.35-dead*1.3,q[...,3],0)
    M.spr(im,q,x,y)
FPAL=[((226,182,122),(255,236,190),(150,96,54)),((240,204,148),(255,246,212),(166,112,66)),((206,156,100),(246,216,166),(130,78,44))];FBLK=[((58,36,36),(110,78,70),(16,8,14)),((78,48,42),(140,100,84),(22,10,16)),((44,28,32),(92,64,62),(12,6,12))]
def flake(im,x,y,l,h,a,i,blk=False):
    c,hi,ln=(FBLK if blk else FPAL)[i%3];p=(int(round(x)),int(round(y)));cv2.ellipse(im,p,(int(l+1.5),int(h+1.5)),a,0,360,ln,-1);cv2.ellipse(im,p,(int(l),int(h)),a,0,360,c,-1);cv2.ellipse(im,(p[0],p[1]-1),(max(1,int(l-3)),max(1,int(h-1))),a,190,350,hi,1)
_r=np.random.default_rng(12)
ROWS=[(j,i,_r.uniform(-.15,.15),_r.uniform(-9,9),_r.uniform(.82,1.1),_r.uniform(0,6.28)) for j in range(9) for i in range(3)]
def cork(im,b,t,k=1.,loose=0.,blk=False,press=0.):
    """k 0..1 the flakes arrive bottom row last; loose 0..1 they let go and float out; press nudges it up"""
    s=b['s'];top=SY-40*s;n=len(ROWS)
    for idx,(j,i,ox,an,sc,ph) in enumerate(ROWS):
        y=top+7+j*6.2-press;w=b['w'][int(cl(y,0,FH-1))];x=axis(y)+(i-1+ox)*w*.62;l=max(7,w*.55*sc);q=cl((k*1.25-idx/n)/.25)
        if q<=0:continue
        if q<1:
            u=1-q;y+=u*u*120+3*math.sin(t*3+ph);x=axis(y)+(i-1+ox)*b['w'][int(cl(y,0,FH-1))]*.62;an=an+u*70*math.sin(ph+t*2)
        z=cl((loose*1.5-(j*3+i)/n)/.5)
        if z>0:
            y-=z*z*(170+20*j);x+=z*26*math.sin(ph+z*4)+(i-1)*16*z;an+=z*90*math.sin(ph)
            if y<SY-150:continue
        flake(im,x,y,l,3.6,an,idx,blk and j<4)
def hair(im,b,t,out=1.):
    s=b['s'];P=[(axis(y)+2.5*math.sin(y/40.),y) for y in np.linspace(556,SY-40*s,24)]
    if out:e=P[-1];P+=[tuple(p) for p in bez([e,(e[0]-4,e[1]-26),(e[0]-22+2*math.sin(t*1.4),e[1]-52),(e[0]-52+4*math.sin(t*1.4),e[1]-70)],14)]
    P=[np.array(P).round().astype(np.int32)];cv2.polylines(im,P,False,(24,8,14),5);cv2.polylines(im,P,False,(112,62,44),3);cv2.polylines(im,[P[0]-np.array([1,0])],False,(196,136,96),1)
def oil(im,b,t,level,duct=1.,film=0.):
    """gold fills the lumen from below up to y=level; film = thin coat creeping up the wall"""
    y0,y1,x0,x1=SY-44,SY+404,56,262;S_=np.s_[y0:y1,x0:x1];L=b['lum'][S_];Y_s,X_s=yy[S_],xx[S_];lv=level+1.6*np.sin(X_s/7.+t*4)
    side=(X_s>axis(GY-15.)+16)&(Y_s>GY-40)
    k=L&(((Y_s>lv)&~side)|(side&((duct>0)|(X_s>GX-15))))
    if film>0:k|=L&(b['e'][S_]>-3.2)&(((Y_s*.03-t*0)%1)<9)&(Y_s<GY)&(Y_s>GY-GY*film)
    v=.52+.16*np.sin(X_s/8.+np.sin(Y_s/17.+t*2.2)*1.7+t*.8)+.12*np.sin(Y_s/9.+t*3.0)+.018*b['e'][S_]*-1*.6-.10*(b['e'][S_]>-3);o=rp(np.clip(v,0,.99),OIL,.7);q=im[S_];q[k]=o[k];z=L&(np.abs(Y_s-lv)<1.6)&~side;q[z]=(255,250,206)
def redden(im,b,k,t=0.):
    if k<=0:return
    r=b['red']/255.*k;m=(RM<r*1.15);a=im[m].astype(int);im[m]=np.clip(a*.50+np.array([236,34,44])*.52,0,255).astype(np.uint8)
def tap(im,k,t,hot=0.):
    """brass tap on the duct; k 0 shut .. 1 open"""
    x,y=196,GY-18;cv2.rectangle(im,(x-11,y-13),(x+11,y+11),INK,-1);cv2.rectangle(im,(x-9,y-11),(x+9,y+9),(170,112,30),-1);cv2.rectangle(im,(x-9,y-11),(x+9,y-7),(255,226,130),-1);cv2.rectangle(im,(x-9,y+5),(x+9,y+9),(112,66,20),-1)
    cv2.rectangle(im,(x-4,y-34),(x+4,y-12),INK,-1);cv2.rectangle(im,(x-2,y-34),(x+2,y-13),(214,160,56),-1)
    cx,cy=x,y-40-int(5*k);a=k*5.4;c=(206,54,70)
    cv2.ellipse(im,(cx,cy),(24,11),0,0,360,INK,8);cv2.ellipse(im,(cx,cy),(24,11),0,0,360,c,5);cv2.ellipse(im,(cx,cy-1),(24,11),0,190,320,(255,150,140),2)
    for i in range(4):q=a+i*math.pi/2;e=(int(cx+22*math.cos(q)),int(cy+9.5*math.sin(q)));cv2.line(im,(cx,cy),e,INK,5);cv2.line(im,(cx,cy),e,(236,96,96),3)
    cv2.circle(im,(cx,cy),5,INK,-1);cv2.circle(im,(cx,cy),3,(255,220,130),-1);return cx,cy
_vp=np.array(VES)
def hormones(im,t,k,dock=0.):
    """pink beads ride the vessel, then hop to the wheel"""
    for i in range(int(14*k)):
        u=((t*.22+i/14)%1)*(len(_vp)-1);j=int(u);p=_vp[j]*(1-u+j)+_vp[min(len(_vp)-1,j+1)]*(u-j);ball(im,p[0]+2*math.sin(i*3+t*3),p[1],4.5,PH)
    for i in range(7):
        q=cl(dock*2.0-i*.14)
        if q>0:
            a=i*.9+t*.8;e=(196+26*math.cos(a),GY-62+12*math.sin(a));s=(284,366);x=lp(s[0],e[0],q);y=lp(s[1],e[1],q)-36*math.sin(q*math.pi);ball(im,x,y,4.5,PH)
def base(s,red=0.,t=0.,b=None):
    b=B['n'][int(round(cl(s)*(NS-1)))] if b is None else b;im=b['im'].copy();a=b['air'];im[a]=SKY[a];return im,b
def viewT(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
_g=np.random.default_rng(5);GERM=[(52+(i*37%26)*3.9,((i*0.618)%1)*1.9-.95,_g.uniform(0,6.28),_g.uniform(.5,1.2),_g.uniform(0,1)) for i in range(26)]
def germs(im,b,t,k=1.,dead=0.):
    """k arrival 0..1: they slip past the cork; dead 0..1 one by one"""
    n=len(GERM)
    for i,(u,v,a,sp,o) in enumerate(GERM):
        q=cl((k*1.6-i/n)/.6)
        if q<=0:continue
        y=SY+u+4*math.sin(t*sp*1.7+a);w=max(2,b['w'][int(y)]-9);x=axis(y)+v*w+3*math.sin(t*sp*1.3+a*2);an=a+.5*math.sin(t*sp+a)
        if q<1:
            z=q*q*(3-2*q);top=SY-40*b['s'];side=1 if i%2 else -1;P=bez([(XC+side*(70+20*o),top-10),(XC+side*20,top-8),(axis(top+30)+side*b['w'][int(top+30)]*.8,top+34),(x,y)],20);j=z*19;m=int(j);p=P[m]*(1-j+m)+P[min(19,m+1)]*(j-m);x,y=p;an=a+t*3
        d=cl((dead*1.5-i/n)/.4)
        if d>=1:continue
        rod(im,x,y+0*d,an,d)
        if 0<d<.8:cv2.circle(im,(int(x),int(y)),int(6+10*d),(220,250,255),1)
def foamline(im,b,t,x0,n=34,seed=3,fall=0.):
    """a raft of foam sitting on the skin around x0"""
    r=np.random.default_rng(seed)
    for i in range(n):
        dx=r.normal(0,34);x=x0+dx;ra=r.uniform(4,10)*(1-.25*abs(dx)/60);h=r.uniform(0,1)**1.4*24*math.exp(-(dx/42)**2)
        if -12<x<W+12:foamb(im,x,b['sf'][int(cl(x,0,W-1))]-ra*.8-h+1.2*math.sin(t*5+i),max(2.5,ra))
def film(im,b,t,x0):
    """thin gold oil film on the surface to the right of x0"""
    d=yy[SY-60:SY+16]-b['sf'][None];q=im[SY-60:SY+16];k=(d<0)&(d>-5-1.2*np.sin(xx[SY-60:SY+16]/9.+t*2))&(xx[SY-60:SY+16]>x0);o=rp(.55+.3*np.sin(xx[SY-60:SY+16]/6.+t*3),OIL);q[k]=o[k];z=(np.abs(d+5+1.2*np.sin(xx[SY-60:SY+16]/9.+t*2))<.8)&(xx[SY-60:SY+16]>x0);q[z]=(120,60,6)
def gauge(v,t,p,x=16,y=24,tag='PRESSURE'):
    """the score: pressure behind the cork"""
    w,h=238,30;v[y+3:y+h+3,x+3:x+w+3]=(8,6,16);v[y-1:y+h+1,x-1:x+w+1]=INK;v[y:y+h,x:x+w]=(26,20,54);v[y:y+2,x:x+w]=(120,104,196);txt(v,(x+7,y+3),tag,VT(32),(238,230,255));n=11;x0=x+118
    f=p*n+(.25*math.sin(t*9) if p>.6 else 0)
    for i in range(n):
        c=(60,206,150) if i<4 else (250,190,50) if i<7 else (240,64,70);on=i+.5<f;a=x0+i*10+2;v[y+8:y+23,a:a+8]=c if on else (52,44,84)
        if on:v[y+8:y+10,a:a+8]=tuple(min(255,int(q*.5+128)) for q in c)
if __name__=='__main__':
    o=[]
    for a in((0,0,0,0,560),(.35,0,.7,.4,SY+30),(1,1,1,1,SY-10)):
        s,r,k,g,l=a;im,b=base(s);redden(im,b,r);oil(im,b,1.,l if l else 560);hair(im,b,1.);germs(im,b,1.,g);cork(im,b,1.,k);tap(im,k,1.);hormones(im,1.,1,k);film(im,b,1.,150);foamline(im,b,1.,90)if s==0 else 0;o.append(im[:600])
    for m,bk in(('w',0),('b',1)):
        im,b=base(0,b=B[m]);oil(im,b,1.,SY-20);
        if m=='b':hair(im,b,1.)
        cork(im,b,1.,1,blk=bk);o.append(im[:600])
    cv2.imwrite('/home/claude/px/vid/corkedtunnel/t/sec.png',np.concatenate(o,1)[...,::-1])
    import time;t0=time.time()
    for i in range(10):im,b=base(1);redden(im,b,.6);oil(im,b,1.,200);hair(im,b,1.);germs(im,b,1.);cork(im,b,1.);viewT(im,150,250,1.2)
    print('ms',(time.time()-t0)*100)
