"""painted close-ups: the join cut open (two edges of bowel wall, one stitch, old edge, cells, new threads) and the closed cut on her skin"""
import sys;sys.path.insert(0,'/home/claude/px/vid/turnedpage')
from kit import *
import kit
_b=kit._b
A_='/home/claude/px/vid/turnedpage/a/';X,Y=X_,Y_
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
n1,n2,n3,n4=noise(H,W,1.6,3),noise(H,W,5,4),noise(H,W,12,5),noise(H,W,2.6,6)
# --------------------------------------------------------------- the two edges
GX=150+5*np.sin(Y/21.)+3*np.sin(Y/9.+1)                       # middle of the gap
HW_=lambda op:12+op*30*np.clip((Y-120)/260,0,1.2)+3*np.sin(Y/6.5)+2*np.sin(Y/3.1)
MUCP=hx('3a0a24 6a1634 962846 be4458 da6a70 ee9490 fabeb0 ffe2d6');SUB=hx('5a2c3a 86484e ae6c66 cc9484 e4b8a2 f4d6c0 fdeede fffaf2');MUS=hx('2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8');SER=hx('7a4a3c b08468 dcb894 f6e2c4 fffaec')
def wallimg():
    d=np.abs(X-GX);y=Y+4*np.sin(X/31.)+2*n2*.6-(18*np.exp(-(d-10)/26))*0;im=np.zeros((H,W,3),np.uint8);sg=np.sign(X-GX)
    lum=ramp(np.clip(.28+.08*n3+.10*np.sin(X/40+Y/30),0,.99),hx('0c0410 1a0a1c 2a122a 3c1e38 503048'),.9);im[:]=lum
    # mucosa: crypts side by side, opening upwards
    top=96+5*np.abs(np.sin(X*np.pi/19))**.5*-1;k=(y>top)&(y<196);u=((X+40*(X>GX))/19.)%1-.5;cr=(np.abs(u)<.13+.05*np.clip((y-96)/90,0,1))&(y>top-2)&(y<180);v=.62-.55*np.abs(np.abs(u)-.31)/.31+.06*n1-.0011*(y-96);q=ramp(np.clip(v,0,.99),MUCP,.7);im[k]=q[k]
    nu=k&(np.abs(np.abs(u)-.33)<.075)&(np.sin(y*.72+np.floor((X+40*(X>GX))/19.)*1.9)>.45);im[nu]=(92,36,110);gb=k&(np.abs(np.abs(u)-.22)<.06)&(np.sin(y*.36+np.floor(X/19.)*2.4)>.72);im[gb]=(196,214,240);c=k&cr;im[c]=lum[c]//2+np.array([24,4,20],np.uint8);im[k&(np.abs(np.abs(u)-.19)<.025)]=(255,214,204)
    k=(y>=196)&(y<204);im[k]=ramp(np.clip(.5+.25*np.sin(X*.5+y)+.05*n1,0,.99),MUS,.7)[k]
    # loose layer with small vessels
    k=(y>=204)&(y<268);f=np.sin(y*.62+3.2*np.sin(X/27.)+1.9*n2)+.6*np.sin(y*.9-X*.16+2*n2);q=ramp(np.clip(.60+.15*f+.05*n1,0,.99),SUB,.8);im[k]=q[k]
    for cx,cy_,r,p in((44,236,13,'4a0a12 8c1a22 c83a38 f07a66 ffc0a8'),(88,246,8,'1a1c4a 303a86 5468b8 8ea4dc d0def6'),(226,232,10,'1a1c4a 303a86 5468b8 8ea4dc d0def6'),(262,244,12,'4a0a12 8c1a22 c83a38 f07a66 ffc0a8')):
        e=np.hypot(X-cx,(Y-cy_)*1.15);q=ramp(np.clip(.75-.5*np.abs(e-r+2)/4+.1*(X<cx),0,.99),hx(p),.6);m=e<r+2;im[m]=q[m];m=e<r-4;im[m]=(60,8,20);im[np.abs(e-r-2)<.8]=(40,6,18)
    # muscle: ring layer cut across, long layer in waves
    k=(y>=268)&(y<330);t,_,_=cells(H,W,15,9,MUS,(40,6,16),7,nuc=(2,1.6,[(70,18,60),(110,36,90),(150,70,130)],.5));im[k]=t[k]
    k=(y>=330)&(y<378);f=np.sin(y*.95+2.0*np.sin(X/23.)+n2);q=ramp(np.clip(.52+.26*f+.05*n1,0,.99),MUS,.7);im[k]=q[k];im[k&(np.sin(X*.15+y*.6)>.93)&(f>.2)]=(80,24,70)
    k=(y>=378)&(y<387);im[k]=ramp(np.clip(.9-.09*(y-378)+.05*n1,0,.99),SER,.6)[k]
    for b in(196,204,268,330,378):im[np.abs(y-b)<.8]=(40,8,20)
    k=y>=387;q=ramp(np.clip(.34+.10*n3-.0009*(y-387)+.14*np.exp(-((X-90)/80)**2),0,.99),hx('0a0a1c 141832 1e284a 2c3c64 40547e 5a7298'),.9);im[k]=q[k];im[np.abs(y-387)<1]=(24,6,18);return im,y
WALL,WY=wallimg();BODY=(WY>90)&(WY<387)
LUMB=ramp(np.clip(.26+.08*n3+.0008*Y,0,.99),hx('0c0410 1a0a1c 2a122a 3c1e38 503048'),.9);CAVB=WALL.copy()
CR_=hx('2a1a1c 4a3230 6c5046 8c7060 a88e78 c4ae94')           # worn-out edge tissue
ETEX=cells(H,W,11,9,CR_,(24,12,16),17,jit=.5)[0].astype(np.uint8)
_r=np.random.default_rng(5)
FIBS=[(y,_r.uniform(-.35,.35),_r.uniform(0,6.3),_r.uniform(.5,1.)) for y in np.linspace(120,376,44)]
CRUMB=[]
for i in range(26):
    s=-1 if i%2 else 1;CRUMB.append((s,118+i*10.0,_r.uniform(0,1),_r.uniform(0,6.3)))
def mk(r,pal,nuc,seed):
    """a scavenger cell: soft wavy outline, folded nucleus, grains"""
    n=2*r+13;y,x=np.mgrid[0:n,0:n]-n//2;o=[]
    for f in range(6):
        a=np.arctan2(y,x);R=r*(1+.13*np.sin(3*a+f*1.047+seed)+.08*np.sin(5*a-f*1.047*2+seed));d=np.hypot(x,y);m=d<R;v=.62-.024*(x+y)*8/r-.25*(d/R)**3+.08*np.sin(x*1.7+seed)*np.sin(y*1.9);b=np.tile(B8,(n//8+1,n//8+1))[:n,:n];p=hx(pal);im=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.7),0,len(p)-1).astype(int)]
        k=np.minimum(np.hypot(x+r*.22,(y+r*.1)*1.1),np.hypot(x-r*.18,(y-r*.12)*1.1))<r*.36;im[k]=nuc[0];k=np.minimum(np.hypot(x+r*.27,(y+r*.17)*1.1),np.hypot(x-r*.14,(y-r*.06)*1.1))<r*.24;im[k]=nuc[1];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(18,6,30);o.append(np.dstack([im,((m|e)*255).astype(np.uint8)]).astype(np.uint8))
    return o
MAC=mk(13,'1e3a5a 2c6484 3e94a8 66c2c4 a4e4d8 e4fbf0',((60,30,110),(108,72,170)),0);NEU=mk(8,'3a2460 5c3a8c 8258b4 aa82d2 d2b4ec f4e6fc',((70,20,90),(130,50,140)),2)
CRB=[]
for i in range(5):
    n=13;y,x=np.mgrid[0:n,0:n]-6;a=np.arctan2(y,x);m=np.hypot(x,y)<4.2*(1+.25*np.sin(3*a+i)+.15*np.sin(5*a+2*i));im=CR_[np.clip((3.2-(x+y)*.35).astype(int),0,5)];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im=im.copy();im[e]=(20,10,14);CRB.append(np.dstack([im,((m|e)*255).astype(np.uint8)]).astype(np.uint8))
def thread(im,op=0.,t=0.):
    """one stitch through both edges, tied on the outside"""
    y0=222;L=[(150-62-op*8,392),(150-60-op*8,300),(150-44-op*6,y0),(150,y0-20+op*16),(150+44+op*6,y0),(150+60+op*8,300),(150+62+op*8,392)];P=bez(L,60)*.0;q=np.array(L,float);u=np.linspace(0,6,90);from_=np.stack([np.interp(u,range(7),q[:,i]) for i in(0,1)],1);k=np.ones(9)/9;P=np.stack([np.convolve(np.pad(from_[:,i],4,mode='edge'),k,'valid') for i in(0,1)],1);P=[P.round().astype(np.int32)]
    B=[np.round(bez([(150-62-op*8,392),(110,412),(150,404)],20)).astype(np.int32),np.round(bez([(150+62+op*8,392),(190,412),(150,404)],20)).astype(np.int32),np.round(bez([(150,404),(132,424),(120+3*math.sin(t*2),446)],14)).astype(np.int32),np.round(bez([(150,404),(166,422),(184+3*math.sin(t*2+1),440)],14)).astype(np.int32)]
    for w,c in((8,(14,8,30)),(5,(56,60,170)),(2,(130,150,250))):
        cv2.polylines(im,P,False,c,w)
        for b in B:cv2.polylines(im,[b],False,c,w)
    _b(im,150,404,7,hx('1c1c5a 3a40a0 6474dc a4b4fa e8f0ff'),(12,8,28))
def joinscene(t,clear=0.,grow=0.,op=0.,fluid=0.):
    """clear 0..1 old edge carried away; grow 0..1 thin new threads; op 0..1 the gap pulls open"""
    hw=HW_(op);d=np.abs(X-GX);im=WALL.copy();gap=BODY&(d<hw+16*clear);g=ramp(np.clip(.30+.08*n2+.10*np.exp(-(d/12)**2),0,.99),hx('1a0614 30101e 4a1c2a 662c38 844450'),.9);im[gap]=g[gap]
    old=BODY&(d>=hw+0)&(d<hw+16)                             # worn edge, eaten from the gap outward
    w=hw+16*clear+5*np.sin(Y/4.7)*clear*(1-clear)*2;k=BODY&(d>=w)&(d<hw+18+2*n4);im[k]=ETEX[k]
    rim=BODY&(np.abs(d-np.maximum(w,hw))<1.2);im[rim]=(250,206,170) if clear<.98 else (255,170,150);im[BODY&(np.abs(d-hw-18-2*n4)<.8)]=(60,14,24)
    if op<.35:thread(im,op,t)
    # new threads: thin, few, trembling
    if grow>0:
        for i,(y,sl,ph,l) in enumerate(FIBS):
            q=cl(grow*1.9-(i*7%44)/44*.9)*(1-cl(op*4-(i%5)*.3))
            if q<=0:continue
            c=150+5*math.sin(y/21)+3*math.sin(y/9+1);h=12+op*30*cl((y-120)/260)+15*clear+4;x0,x1=c-h,c+h;yy=lambda u:y+sl*(u-.5)*2*h+1.8*math.sin(t*3.2+ph+u*4)+5*math.sin(math.pi*u)*(1 if i%2 else -1)*.6
            for a,b in((0,q*.5),(1,1-q*.5)):
                U=np.linspace(a,b,9);p=[np.array([(lp(x0,x1,u),yy(u)) for u in U]).round().astype(np.int32)];cv2.polylines(im,p,False,(70,20,30),2);cv2.polylines(im,p,False,(255,226,176) if i%3 else (244,186,168),1)
    # scavengers
    if op<.5:
        for i,(s,y,p0,ph) in enumerate(CRUMB):
            u=(t*.42+p0)%1;out=ss(u,.42,.95);x=GXl(y)+s*(HWl(y,op)+16*clear*.8+4)-s*out*0+s*lp(0,0,out);yy=y+3*math.sin(t*3+ph)
            x=x-s*lp(6,12,out)+2*math.sin(t*2.3+ph);yy=yy-out*70*(1 if i%3 else -1)*.6
            if clear<.04:continue
            big=i%3==0;sp=(MAC if big else NEU)[int(t*5+ph)%6]
            if yy<104 or yy>384:continue
            M.spr(im,sp,x,yy)
            if u>.30:M.spr(im,CRB[i%5],x-s*3,yy+(3 if i%2 else -4))
    if fluid>0:leakcol(im,t,fluid,op)
    return im
GXl=lambda y:150+5*math.sin(y/21)+3*math.sin(y/9+1)
HWl=lambda y,op:12+op*30*cl((y-120)/260)
CLD=hx('5e5026 7c6c36 9c8a4c b8a866 cebf84 e0d4a2 efe7c4 fcf8e2')
FL_=[(_r.uniform(-1,1),_r.uniform(0,1),_r.uniform(2.5,7),_r.uniform(0,6.3)) for _ in range(150)]
def goo(im,m,t):
    """cloudy fluid: shade a mask"""
    dd=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);z=cv2.GaussianBlur(np.minimum(dd,8).astype(np.float32),(5,5),0);gy,gx=np.gradient(z);j=int(t*9)%H;z2=cv2.GaussianBlur(np.minimum(dd,14).astype(np.float32),(11,11),0);gy,gx=np.gradient(z2);v=.46+.30*(gx+gy)+.10*np.roll(n2,j,0)+.05*np.roll(n4,-j,1);q=ramp(np.clip(v,0,.99),CLD,.8);im[m]=(q[m]*.74+im[m]*.26).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(im[e]*.45+np.array([40,28,16])).astype(np.uint8);hl=m&(dd>2)&(dd<4)&(gx+gy>.95);im[hl]=(248,240,208)
def leakcol(im,t,f,op):
    m=np.zeros((H,W),np.uint8)
    for a,p,r,ph in FL_:
        u=(p+t*.55)%1;yy=lp(70,500,u)
        if yy>70+f*430:continue
        w=HWl(yy,op) if yy<387 else 24+(yy-387)*.9;cv2.circle(m,(int(GXl(min(yy,387))+a*max(3,w-3)),int(yy)),int(r+(2 if yy<387 else 5)),1,-1)
    goo(im,cv2.GaussianBlur(m*255,(11,11),0)>104,t)
# --------------------------------------------------------------- the skin, closed and perfect
SKP=hx('5e2a1c 86432a aa6040 c67e58 dc9c74 ecb894 f8d2b4 fee8d2')
def _skin():
    v=.60+.05*n3+.035*n1+.10*np.exp(-(((X-110)/130)**2+((Y-200)/190)**2))-.0005*Y;im=ramp(np.clip(v,0,.99),SKP,.8);c=np.random.default_rng(4)
    for i in range(420):x,y=c.integers(4,296),c.integers(4,516);im[y,x]=(im[y,x]*.80).astype(np.uint8);im[y-1,x]=np.minimum(255,im[y-1,x].astype(int)+16)
    f=np.abs(np.sin(X*.21+Y*.05+1.6*n3))<.035;im[f&(n2>.2)]=(im[f&(n2>.2)]*.90).astype(np.uint8)
    cxx=150+2.5*np.sin(Y/47.);d=X-cxx;k=(Y>128)&(Y<364);r=k&(np.abs(d)<5);im[r]=(im[r]*np.array([1.,.86,.82])).astype(np.uint8);im[k&(np.abs(d)<1.3)]=(150,62,58);im[k&(np.abs(d+2)<.9)]=(255,226,206)
    for y in range(140,360,17):
        x=150+2.5*math.sin(y/47);
        for w,cc in((5,(60,24,30)),(3,(40,48,140)),(1,(136,156,248))):cv2.line(im,(int(x-11),y-1),(int(x+11),y+1),cc,w)
        for s in(-1,1):cv2.circle(im,(int(x+s*12),y+s),2,(108,44,44),-1);
        cv2.circle(im,(int(x+7),y),3,(20,24,80),-1);cv2.circle(im,(int(x+6),y-1),1,(150,168,250),-1)
    # sterile drape, square window
    dr=np.maximum(np.abs(X-150)/104,np.abs(Y-246)/158)+.012*n3+.006*np.sin(X/7+Y/9);k=dr>1;f=np.sin((X*.6+Y)/13+1.7*n3)+.5*np.sin((X-Y*.7)/9+n3);q=ramp(np.clip(.46+.15*f+.03*n1,0,.99),hx('06242c 0a3a44 10525c 1a6c74 28888c 3ea2a0 60bab2 8ad0c4'),.8);im[k]=q[k];im[(dr>1)&(dr<1.022)]=(168,226,216);s=(dr<=1)&(dr>.955);im[s]=(im[s]*.62).astype(np.uint8);im[np.abs(dr-1)<.006]=(6,20,30);return im
SKIN=_skin()
if __name__=='__main__':
    G=[joinscene(1,0,0),joinscene(1.3,.5,.2),joinscene(2,1,.8),joinscene(2.5,1,1,.6,1.),SKIN]
    cv2.imwrite('/home/claude/px/vid/turnedpage/t/s.png',cv2.resize(np.concatenate(G,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
