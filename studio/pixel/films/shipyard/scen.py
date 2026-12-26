import sys;sys.path[:0]=['/home/claude/px/vid/shipyard','/home/claude/px']
from kit import *
import kit,os
os.chdir('/home/claude/px')
from scipy.ndimage import gaussian_filter as _gf
def noise(h,w,s,seed=0):g=_gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
_b=kit._b;D_='/home/claude/px/vid/shipyard/';LA=D_+'a/'
def ld(n):return pickle.load(open(LA+n+'.pkl','rb'))
TB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BW=TB(H,W);BV=TB(VH,VW)
cl8=lambda a:np.clip(a,0,255).astype(np.uint8)
INK=(14,8,20);STL=(96,150,176);AMB=(232,150,40);RST=(214,92,44);TEA=(24,150,140)
def paste(im,s,m,x,y):
    """top left corner at x,y"""
    x,y=int(round(x)),int(round(y));h,w=m.shape;x0,y0=max(0,x),max(0,y);x1,y1=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    k=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][k]=s[y0-y:y1-y,x0-x:x1-x][k]
# ------------------------------------------------ the quay
HULLP=hx('1c0a0c 34120f 541d12 782c16 9c401c bc5826 d87638 ec9a58 f8c088');HULLD=hx('0a1018 121c28 1c2a3a 283c50 385068 4c6880 68849a 8ca4b4')
def _hull():
    w,h=420,560;y,x=np.mgrid[0:h,0:w].astype(float)
    # bow seen three-quarter: stem line leans, plates curve away from it
    st=120-.20*(h-y)*.55+34*((y/h)**2)*1.;top=26+.10*np.maximum(0,x-60)*.35;m=(x>st)&(y>top);d=(x-st);n=noise(h,w,14,3);n2=noise(h,w,(9,.8),5);n3=noise(h,w,1.2,6)
    v=.30+.42*np.exp(-((d-52)/64)**2)-.0007*d+.045*n+.02*n3;sx=(d+.10*y)%84;sy=(y+.10*d)%46
    v-=.16*((sx<1.6)|(sy<1.6));v+=.10*(((sx>=1.6)&(sx<3))|((sy>=1.6)&(sy<3)));riv=(np.hypot((sx-7)%7-3.5,sy-6)<1.2)|(np.hypot(sx-6,(sy-6)%7-3.5)<1.2);v+=.14*riv
    wl=300+.06*d;red=y>wl;stk=np.clip(n2*.6+.4*n,0,2);a=ramp(np.clip(v+.02,0,.99),HULLD,.85);b=ramp(np.clip(v+.10,0,.99),HULLP,.85);rs=(stk*.5+.2*(y<wl)-.25>BW[0:1,0:1]*0+TB(h,w))&~red;im=np.where((red|rs)[...,None],b,a);im[(np.abs(y-wl)<3)&m]=(226,222,206)
    # anchor and hawse pipe
    im=im.astype(np.uint8);cv2.ellipse(im,(196,150),(13,16),0,0,360,(8,10,16),-1);cv2.ellipse(im,(196,150),(13,16),0,150,330,(150,170,186),2)
    for th,c in((9,(12,12,18)),(5,(92,104,118)),(1,(170,184,196))):cv2.line(im,(196,152),(196,196),c,th);cv2.ellipse(im,(196,182),(22,18),0,10,170,c,th)
    e=m&~(cv2.erode(m.astype(np.uint8),np.ones((5,5)))>0);im[e]=(14,12,20);r=m&(y<top+7)&(y>top+2);im[r]=(206,214,214);return im,m
HU,HUM=_hull()
def crane(im,x,y,s,c,c2,f=1):
    P=lambda a,b:(int(x+a*s*f),int(y-b*s))
    for th,k in((3,c2),(1,c)):
        cv2.line(im,P(-12,0),P(-7,120),k,th);cv2.line(im,P(12,0),P(7,120),k,th)
        for j in range(8):cv2.line(im,P(-12+.6*j,15*j),P(12-.6*(j+1),15*(j+1)),k,th);cv2.line(im,P(12-.6*j,15*j),P(-12+.6*(j+1),15*(j+1)),k,th)
        cv2.line(im,P(-46,126),P(110,150),k,th);cv2.line(im,P(-46,120),P(110,146),k,th);cv2.line(im,P(0,120),P(0,176),k,th);cv2.line(im,P(0,176),P(110,148),k,th);cv2.line(im,P(0,176),P(-46,124),k,th)
        for j in range(12):cv2.line(im,P(j*9,132+1.6*j),P(j*9+5,128+1.6*j+5),k,th)
        cv2.line(im,P(86,144),P(86,84),k,th)
    cv2.rectangle(im,P(-46,128),P(-30,108),c2,-1);cv2.rectangle(im,P(80,84),P(92,72),c,-1)
def _quay():
    v=.95-.58*(Y_/400)+.03*noise(H,W,(5,40),2)+.03*noise(H,W,30,9);im=ramp(np.clip(1-v,0,.99),hx('5c94a4 82b0b2 a8c8bc ccdcc4 ecdcb8 f8cf9c f8b884'),.95).astype(np.uint8)
    s=noise(H,W,(7,38),12)>.95;im[s&(Y_<330)]=cl8(im[s&(Y_<330)]*.4+np.array([255,244,224])*.6)
    crane(im,60,400,1.55,(120,140,146),(96,122,132));crane(im,268,400,1.15,(150,160,158),(124,146,150),-1)
    b=(Y_>372+10*(np.floor(X_/23)%3))&(Y_<420);im[b]=(104,126,134);return im
QU=_quay();_gn=noise(H,900,(2.4,12),21);_gn2=noise(H,900,(1.0,3.),22)
def ground(im,y0,ox):
    """wet concrete quay"""
    r=slice(int(y0),H);h=H-int(y0);yy=np.arange(h)[:,None]/60.;xs=(np.arange(W)+int(ox))%900;v=.34+.13*_gn[r][:,xs]+.05*_gn2[r][:,xs]+.10*np.exp(-yy*4);im[r]=ramp(np.clip(v,0,.99),hx('1c222c 2e3844 444f5c 5e6a74 7e8a90 a4acaa ccccc0'),.9);im[int(y0):int(y0)+3]=(20,20,28)
ST_=ld('street');OFFX=78;SG=ST_['sgn']-[OFFX,0]
def sign(im,q,on=1.):
    a=np.zeros((40,120,3),np.uint8);a[:]=(250,184,52);txt(a,(60,21),'TAXI',VT(48),(40,22,14),'mm');A=cv2.getPerspectiveTransform(np.float32([(0,0),(120,0),(120,40),(0,40)]),np.float32(q));w=cv2.warpPerspective(a,A,(im.shape[1],im.shape[0]),flags=0);k=w.any(-1);return w,k
SG=np.array(SG,float);SG[1]=SG[0]+(SG[1]-SG[0])*.36;SG[2]=SG[3]+(SG[2]-SG[3])*.36
_sw,_sk=sign(QU,SG)
def street(t,car=3,man=None,rise=0.,dx=0,dy=0):
    im=QU.copy();hy=lp(330,-30,rise)
    if rise>0:
        paste(im,HU,HUM,-118-14*rise,hy)
    g=im[380:420];ground(im,452,0);s=ST_['man'][man] if (man is not None and car==3) else ST_['cars'][car];m=s['m'];S=s['im']
    # soft shadow, then car and man
    k=(np.abs(Y_-496)<14)&(BW<.62);im[k]=cl8(im[k]*.4);tmp=np.zeros((H,W),bool);paste(im,S,m,-OFFX+dx,dy)
    if man is not None and car<3:q=ST_['man'][man];paste(im,q['im'],q['man'],-OFFX+dx,dy)
    kk=_sk.copy()
    if man is not None:h_=ST_['man'][man]['man'][:, OFFX:OFFX+W];kk&=~h_
    im[kk]=_sw[kk];return im
# ------------------------------------------------ rivets, plates, the portholes
def _plate():
    v=.42+.06*noise(H,W,22,31)+.03*noise(H,W,1.1,32);sx=(X_+6)%96;sy=(Y_+30)%128;v-=.18*((sx<2)|(sy<2));v+=.10*(((sx>=2)&(sx<4))|((sy>=2)&(sy<4)));r=lambda a,b:np.hypot(a,b)
    riv=np.minimum(r((sy)%12-6,sx-9),r((sx)%12-6,sy-9));v+=np.where(riv<2.6,.22*(1-riv/2.6)+.06,0)-.20*((riv>=2.6)&(riv<3.6));n=noise(H,W,(16,1.6),33)+.7*noise(H,W,12,34);im=ramp(np.clip(v,0,.99),hx('0c1620 16242f 223642 304a58 42606e 587a86 7698a2 9cb8be c8dadc'),.85);b=ramp(np.clip(v,0,.99),HULLP,.85);k=n*.45-.28>BW;return np.where(k[...,None],b,im).astype(np.uint8)
PLT=_plate();BRS=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff4d0')
def porthole(im,cx,cy,R,inner,t=0.):
    """inner: canvas picture shown behind the glass"""
    d=np.hypot(X_-cx,Y_-cy);a=np.arctan2(Y_-cy,X_-cx);k=d<R;im[k]=inner[k];q=(d-R)/22.;ring=(q>=0)&(q<1);v=.50+.40*np.cos(a+2.35)*np.where(q<.5,1,-.25)+.22*np.exp(-((q-.30)/.12)**2)-.18*((q<.07)|(q>.93));b=(a/(2*np.pi)*12)%1;rv=np.hypot((b-.5)*2*np.pi/12*(R+11),d-R-11);v=np.where(rv<5,.55+.32*np.cos(a*0+np.arctan2(Y_-cy-(R+11)*np.sin((np.floor(a/(2*np.pi)*12)+.5)/12*2*np.pi),X_-cx-(R+11)*np.cos((np.floor(a/(2*np.pi)*12)+.5)/12*2*np.pi))+2.35),v);v=np.where((rv>=5)&(rv<6.4),.08,v);im[ring]=ramp(np.clip(v,0,.99),BRS,.8).astype(np.uint8)[ring]
    s=(d>=R+22)&(d<R+30)&(X_+Y_>cx+cy-10)&(BW<.7);im[s]=cl8(im[s]*.45);im[(np.abs(d-R)<1.3)|(np.abs(d-R-22)<1.3)]=INK;g=k&(np.abs((X_-cx)+(Y_-cy)+R*.95)<9)&(BW<.30);im[g]=cl8(im[g]*.6+100)
# ------------------------------------------------ lungs
OR=ld('org');LU=OR['lung'];LM=np.zeros((H,W),bool);LI=np.zeros((H,W,3),np.uint8);LS=np.zeros((H,W));LN=np.full((H,W),9.);LL=np.zeros((H,W));_o=20
LM[_o:_o+440]=LU['m'];LI[_o:_o+440]=LU['im'];LS[_o:_o+440]=LU['scar'];LN[_o:_o+440]=LU['net'];LL[_o:_o+440]=LU['lum'];TI_=np.zeros((H,W,3),np.uint8);TM=np.zeros((H,W),bool);TI_[_o:_o+440]=OR['tree']['im'];TM[_o:_o+440]=OR['tree']['m']
SCR=hx('4a3426 76583e a08058 c4a67a dec69c f0e0c0 fcf4e2')
def lungs(im,t,scar=0.,ghost=0.,br=.012,red=0.,tree=0.):
    """scar 0..1 grows from the low outer edges inward, both sides"""
    a=LI.copy();
    if scar>0:
        th=1-.80*scar;k=LM&(LS>th)&(LN<.04+.17*np.clip((LS-th)/.4,0,1)*(.6+.6*scar));a[k]=ramp(np.clip(LL*.75+.28,0,.99),SCR,.8).astype(np.uint8)[k];g=LM&(LS>th)&~k&(BW<.55*np.clip((LS-th)/.3,0,1));a[g]=cl8(a[g]*.55+np.array([96,84,80])*.42)
    if red>0:k=LM&(BW<red);a[k]=cl8(a[k]*.6+np.array([210,30,40])*.45)
    if tree>0:
        k=LM&(BW<tree);a[k]=cl8(a[k]*.38+np.array([10,30,44])*.5);k=TM;a[k]=cl8(TI_[k]*1.)
    m=LM|(TM if tree>0 else False);s=1+br*math.sin(t*2.1);A=np.float32([[s,0,150*(1-s)],[0,1+(s-1)*1.4,240*(1-(1+(s-1)*1.4))]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[m]=a[m]
# ------------------------------------------------ needles
def needle(im,x,y,ang,L,w=2.,al=1.,split=True):
    """a long thin mineral fibre, frayed at one end"""
    c,s=math.cos(ang),math.sin(ang);p=lambda u,o=0:(int(round((x+c*u-s*o)*8)),int(round((y+s*u+c*o)*8)));w=max(1,int(round(w)))
    a,b=p(-L/2),p(L/2);cv2.line(im,a,b,(14,18,34),w+2,8,3);cv2.line(im,a,b,(138,176,196),w,8,3);cv2.line(im,p(-L/2,-w*.25),p(L/2,-w*.25),(236,248,250),max(1,w//2),8,3)
    if split and L>26:
        for o in(-1,1):cv2.line(im,p(L*.32),p(L*.53,o*(2+w)),(14,18,34),3,8,3);cv2.line(im,p(L*.32),p(L*.53,o*(2+w)),(214,234,240),1,8,3)
# ------------------------------------------------ the wall between air and blood
def wn(h,w,s,seed):return noise(h,w,s,seed)
YS=220+5*np.sin(np.arange(W)/47.+.6)+2*np.sin(np.arange(W)/17.)
AIRP=hx('06121c 0a2030 103248 18485e 246476 368690 5aaaac 8ccac4');EPI=hx('30080e 5a141c 8a2a2c b4483c d46c50 ea9470 f8bc98 fee0c8');MTX=hx('200a1e 38122e 541e3e 742e4e 944460 b06078 c88494');BLD=hx('10020c 22061a 380c28 521638 70264a')
def _air():
    v=.24+.05*noise(H,W,20,41);v+=.20*np.exp(-((X_-70)**2+(Y_-40)**2)/(2*110**2));im=ramp(np.clip(v,0,.99),AIRP,.95).astype(np.uint8)
    # neighbouring air sacs deep behind: rounded chambers with lit rims
    r=np.random.default_rng(5)
    for cx,cy,R in((40,54,56),(146,34,62),(252,66,58),(92,140,46),(206,146,50),(300,160,44),(4,150,40)):
        d=np.hypot((X_-cx),(Y_-cy)*1.05);a=np.arctan2(Y_-cy,X_-cx);k=np.abs(d-R)<7;v=.40+.22*np.cos(a-.9)+.10*np.sin(a*9+cx)*(np.abs(d-R)<4);c=ramp(np.clip(v,0,.99),hx('0c2434 143a4c 205466 327482 4a929a 6cb0b0'),.9);im[k]=c[k].astype(np.uint8);e=(np.abs(d-R-7)<1)|(np.abs(d-R+7)<1);im[e]=(8,20,32)
    return im
AIR=_air();NW=20;TMAX=80.
_mt=wn(H,W,3.,51);_mt2=wn(H,W,9,52)
def _strands():
    """cream collagen ropes, born in order; layer k holds everything born so far"""
    r=np.random.default_rng(8);out=[];a=np.zeros((130,W,3),np.uint8);m=np.zeros((130,W),bool)
    for k in range(NW+1):
        T=TMAX*k/NW
        for j in range(0 if k==0 else 9):
            y=r.uniform(0,T+4) if j<5 else r.uniform(max(0,T-9),T+5);x0=r.uniform(-60,240);L=r.uniform(60,190);ph=r.uniform(0,6);am=r.uniform(1.5,5);u=np.linspace(0,1,26);p=np.stack([x0+L*u,y+am*np.sin(u*r.uniform(4,10)+ph)+r.uniform(-9,9)*(u-.5)],1);q=[np.round(p*4).astype(np.int32)];w=int(r.integers(3,7))
            sh=r.uniform(.82,1.04)
            for off,th,c in((0,w+2,(46,22,28)),(0,w,(188,156,116)),(-1,max(1,w-2),(226,200,160)),(-1.4,1,(252,240,214))):cv2.polylines(a,[q[0]+np.array([0,int(off*4)])],False,tuple(int(min(255,z*sh)) for z in c),th,8,2);
            t_=np.zeros((130,W),np.uint8);cv2.polylines(t_,q,False,1,w+2,8,2);m|=t_>0
        out.append((a.copy(),m.copy()))
    return out
STRS=_strands()
def _walls():
    o=[];yr=Y_-YS[None]
    for k in range(NW+1):
        T=9+TMAX*k/NW;im=AIR.copy();E=13.
        # lining cells: flat with a bulge at each nucleus
        cx=(X_+20)%74-37;bul=6*np.exp(-(cx/13.)**2);ye=yr+bul;ep=(ye>=0)&(yr<E)
        v=.72-.045*ye+.05*_mt+.12*(ye<2.5)-.30*(np.abs(cx)>35.6);im[ep]=ramp(np.clip(v,0,.99),EPI,.85).astype(np.uint8)[ep];nu=((cx/10.)**2+((yr-3)/4.6)**2)<1;nv=.55-.05*(yr-2)-.02*cx;im[nu]=ramp(np.clip(nv,0,.99),hx('1e0a34 38185a 583084 7c4cac a478cc ccaae6'),.8).astype(np.uint8)[nu];ne=np.abs(np.sqrt((cx/10.)**2+((yr-3)/4.6)**2)-1)<.12;im[ne]=(30,8,30)
        im[(np.abs(ye)<.9)]=(26,6,14);im[(ye>=.9)&(ye<2.2)&(yr<E)]=(255,226,204);im[np.abs(yr-E)<.8]=(40,10,24)
        mt=(yr>=E+.8)&(yr<E+T);im[mt]=ramp(np.clip(.46+.08*_mt+.10*_mt2-.10*((yr-E)<4),0,.99),MTX,.9).astype(np.uint8)[mt]
        if k:
            a,m=STRS[k];yy=np.clip((yr-E-1).astype(int),0,129);xx=X_.astype(int);kk=mt&m[yy,xx];im[kk]=a[yy,xx][kk]
        y2=yr-E-T;en=(y2>=0)&(y2<7);im[en]=ramp(np.clip(.66-.06*y2+.05*_mt-.3*((X_+9)%58<1.2),0,.99),hx('2a0616 4e1024 7c2036 a83a4a cc5e62 e88c84 f8bcae'),.85).astype(np.uint8)[en];im[(np.abs(y2)<.8)|(np.abs(y2-7)<.8)]=(28,4,16);im[(y2>=1)&(y2<2.2)]=(250,176,160)
        LH=70;lu=(y2>=7.8)&(y2<7+LH);im[lu]=ramp(np.clip(.30+.08*_mt2+.35*np.exp(-((y2-7-LH/2)/20)**2),0,.99),BLD,.9).astype(np.uint8)[lu];y3=y2-7-LH;en=(y3>=0)&(y3<8);im[en]=ramp(np.clip(.50-.05*y3+.05*_mt-.3*((X_+39)%58<1.2),0,.99),hx('2a0616 4e1024 7c2036 a83a4a cc5e62 e88c84 f8bcae'),.85).astype(np.uint8)[en];im[(np.abs(y3)<.8)|(np.abs(y3-8)<.8)]=(28,4,16)
        be=y3>=8.8;im[be]=ramp(np.clip(.36+.09*_mt2+.05*_mt-.10*(np.abs(_mt2)<.08),0,.99),MTX,.9).astype(np.uint8)[be];o.append((im,T+E))
    return o
def cached(n,f):
    p=LA+n+'.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    o=f();pickle.dump(o,open(p,'wb'));return o
WL=cached('walls',_walls)
_rr=np.random.default_rng(12);RC=[(_rr.uniform(0,W+40),_rr.uniform(-20,20),_rr.uniform(0,8),_rr.uniform(.85,1.15)) for _ in range(17)]
OXB=[_rr.uniform(0,1,4) for _ in range(34)]
_bs=np.zeros((H,W,3),np.uint8);_bs[:]=(1,2,3);_b(_bs,100,100,4,OX,(6,26,52));_bs=_bs[92:109,92:109].copy();_bm=(_bs!=(1,2,3)).any(-1)
def bead(im,x,y,r=4):paste(im,_bs,_bm,x-8,y-8)
def wall(t,w,ox=None,flow=1.):
    """w 0..1 scar; ox = seconds one bead needs to cross"""
    k=w*NW;i=int(k+.5);im,Tt=WL[min(NW,max(0,i))];im=im.copy();yl=Tt+7+35
    for a,b,p,s in RC:
        x=(a+t*42*s*flow)%(W+40)-20;M.spr(im,RB[0 if s>1. else 1][int(p*3+t*2)%8 if s>1. else int(p)%8],x,YS[int(cl(x,0,W-1))]+yl+b+1.5*math.sin(t*2+p))
    if ox:
        for a,b,c,d in OXB:
            P=1.5+ox;u=((t/P+b)%1)*P;x=12+a*(W-24)+4*math.sin(t*1.7+c*9);xs=int(cl(x,0,W-1));y0=YS[xs]
            if u<.9:y=lp(20+100*c,y0-7,(u/.9)**1.3)
            elif u<.9+ox:q=(u-.9)/ox;y=lp(y0-7,y0+Tt+12,q);x+=3*math.sin(q*14*(1 if ox>1 else 0))
            else:y=y0+Tt+12+30*(u-.9-ox)/.6;x+=60*(u-.9-ox)
            bead(im,x,y)
    return im,Tt
FIBP=hx('04201e 0a3a36 125a52 208074 3aa694 68c8b0 a4e4cc dcf8ea')
def fibro(im,x,y,rot,t,s=1.):
    """a scar-making cell: long spindle"""
    L,B=46*s,11*s;R=int(L+6);x0,y0=int(x),int(y);ys=slice(max(0,y0-R),min(H,y0+R));xs=slice(max(0,x0-R),min(W,x0+R));X,Y=X_[ys,xs]-x,Y_[ys,xs]-y;c,q=math.cos(rot),math.sin(rot);u=(X*c+Y*q)/L;v=(-X*q+Y*c)-3*np.sin(u*3+t*2);h=B*np.clip(1-np.abs(u),0,1)**1.25+1.;m=(np.abs(u)<1)&(np.abs(v)<h);bb=BW[ys,xs];o=(np.abs(u)<1.03)&(np.abs(v)<h+1.6)&~m;I=im[ys,xs];I[o]=(4,18,22);val=.58-.38*v/np.maximum(h,1)+.06*np.sin(u*22);I[m]=ramp(np.clip(np.pad(val,((0,0),(0,0))),0,.99),FIBP,.0).astype(np.uint8)[m];n=((u/.20)**2+(v/(B*.36))**2)<1;I[n]=(28,60,104);n=((u+.04)/.10)**2+((v+B*.15)/(B*.24))**2<1;I[n]=(96,150,190)
def mac(im,x,y,i,rot=0.,sc=1.,glow=0.):
    s=OR['mac'][int(cl(i,0,13))];return put(im,s['im'],s['m'],x,y,sc,rot,None,((255,226,150),glow) if glow>0 else None)
# ------------------------------------------------ riding down the airway
_tn=noise(400,400,3,61);_tn2=noise(400,400,11,62)
def tunnel(t,q):
    """q 0..1 along the way; rings of cartilage under a coral lining"""
    cx=150+34*math.sin(q*5+.4);cy=236+26*math.cos(q*4);z=np.full((H,W),4.);tw=.4*q
    for _ in range(3):
        ex=cx+46*np.sin(z*.30+q*3)*(z/8);ey=cy-40*np.cos(z*.26+q*2)*(z/8);r=np.hypot(X_-ex,Y_-ey)+1e-3;z=np.clip(235/r,.8,16)
    a=np.arctan2(Y_-ey,X_-ex)+tw;s=z+q*17;rg=np.cos(s*4.2);T=_tn[(s*36).astype(int)%400,(a*63.6).astype(int)%400];T2=_tn2[(s*24).astype(int)%400,(a*63.6).astype(int)%400];f=np.clip(1.25-z/11,0,1)
    v=(.40+.20*rg*np.clip(1.6-z/6,0,1)+.05*T+.07*T2+.20*np.cos(a-tw+2.2))*f**1.2+.03;v-=.10*(np.abs(T2)<.06)*f;im=ramp(np.clip(v,0,.99),hx('12040e 300a1c 581a2c 883440 b45654 d8806c f0ae90 fcd8bc'),.85).astype(np.uint8);k=z>13.5;im[k]=(20,70,86);return im
# ------------------------------------------------ score plate
def score(v,t,yr,w,a=0.,x=12,y=26):
    u=ss(t,a,a+.18);y=int(lp(-60,y,u));X0,X1=x,VW-x;h=42
    if y<0:return
    v[y+3:y+h+3,X0+3:X1+3]=(6,6,12);v[y-2:y+h+2,X0-2:X1+2]=INK;v[y:y+h,X0:X1]=ramp(np.clip(.42+.05*_tn[:h,:X1-X0]-.10*np.linspace(-1,1,h)[:,None],0,.99),hx('16242f 223642 304a58 42606e 587a86'),.8);v[y,X0:X1]=(150,178,186)
    for px in(X0+5,X1-6):
        for py in(y+5,y+h-6):cv2.circle(v,(px,py),2,(18,26,34),-1);v[py-1,px-1]=(200,216,220)
    txt(v,(X0+14,y+4),'YEAR',VT(32),(206,222,224));b=X0+68;v[y+7:y+h-7,b:b+34]=(10,14,18);txt(v,(b+18,y+h//2),str(int(yr)),VT(32),(255,206,96),'mm')
    b+=42;txt(v,(b,y+4),'WALL',VT(32),(206,222,224));b+=54;n=8;ww=(X1-14-b)//n;f=w*(n-1)+1
    for i in range(n):
        x0=b+i*ww;v[y+9:y+h-9,x0:x0+ww-2]=(10,14,18)
        if i<f-.05:v[y+10:y+h-10,x0+1:x0+ww-3]=((116,214,190),(116,214,190),(214,214,130),(246,196,92),(246,160,70),(240,116,60),(232,76,60),(226,52,60))[i]
# ------------------------------------------------ x-ray with fluid round one lung
def _xr():
    d=pickle.load(open('/home/claude/px/vid/loudfilm/a/xrayv.pkl','rb'));a=d['clear'].astype(float);y0,y1=d['rows'];y,x=np.mgrid[0:520,0:300].astype(float);n=noise(520,300,1.6,71);n2=noise(520,300,2.6,72);low=np.clip((y-lp(y0,y1,.55))/((y1-y0)*.35),0,1);inl=np.clip((.42-a)/.2,0,1);out=np.clip((np.abs(x-150)-40)/45,0,1);a=a+.13*np.exp(-(n2/.28)**2)*low*(.3+.7*out)*inl+.02*n*low*inl;return a,y0,y1
XA,XY0,XY1=_xr();XPAL=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc');_n7=noise(520,300,18,73)
def xray(t,f):
    """f 0..1 fluid gathers on his left side (viewer's right), climbing at the edge"""
    a=XA.copy()
    if f>0:
        lvl=lp(XY1+4,XY0+(XY1-XY0)*.36,f)+1.4*math.sin(t*2);e=np.clip((X_-172)/66,0,1);top=lvl-40*f*e**2.4;k=np.clip((Y_-top)/7,0,1)*(X_>166)*(X_<262)*(Y_<XY1+26);a=np.maximum(a,k*(.74+.03*_n7))
    return ramp(np.clip(a,0,.99),XPAL,.9).astype(np.uint8)
