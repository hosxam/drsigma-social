import sys;sys.path[:0]=['/home/claude/px/vid/thumbhose','/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import kit,warp
from warp import MID,S_
import oldman,facea as FA
_b=kit._b;ME='/home/claude/px/vid/thumbhose/';VV='/home/claude/px/vid/'
A_=lambda f:pickle.load(open(f,'rb'))
TL=np.tile(B8+.5,(66,38))[:H,:W];TLS=np.tile(B8+.5,(60,34))[:VH,:VW]
INK=(24,18,30);CRM=(243,234,212);AMB=(255,196,84);MINT=(92,224,170);RD=(255,84,84)
# ------------------------------------------------ places
def clinic(seed=0):
    """saffron wall, green curtain, soft window light; out of focus"""
    n=noise(H,W,30,4+seed);im=ramp(np.clip(.60+.05*n-.0006*(Y_-60)+.20*np.exp(-(((X_-40)/90)**2+((Y_-90)/130)**2)),0,.99),hx('5a2c08 7c420e a05e18 bc7c26 d49a3c e8b85a f4d284 fbe8b4'),.9).astype(np.uint8)
    k=X_>214+5*np.sin(Y_/38.);f=.40+.22*np.sin((X_-214)*.36+.6*np.sin(Y_/60.))-.0004*Y_;im[k]=ramp(np.clip(f,0,.99),hx('06201a 0c3228 14483a 1e604c 2e7a60 48967a 74b49a'),.9)[k]
    k=(Y_>396)&~k;im[k]=ramp(np.clip(.40+.05*n-.001*(Y_-396),0,.99),hx('06201a 0c3228 14483a 1e604c 2e7a60'),.9)[k];im[394:397,:214]=(40,20,10)
    for x0,y0,x1,y1 in((22,62,78,132),(100,74,150,120)):
        im[y0-4:y1+4,x0-4:x1+4]=(96,54,18);im[y0:y1,x0:x1]=(240,226,190);yy,xx=np.mgrid[y0:y1,x0:x1];q=(yy-y0)/(y1-y0)>.55+.12*np.sin(xx*.13);im[y0:y1,x0:x1][q]=(58,128,108)
    return cv2.GaussianBlur(im,(0,0),1.3)
CLIN=clinic()
BGI=bgd('04140f 08221a 0e3428 164a38 225f49',7,(170,250,150)).astype(np.uint8)
for i in range(7):                                                   # faint ribs behind the heart
    y=40+i*74;P_=[(-20,y+30),(60,y-6),(150,y+6),(240,y-6),(320,y+30)];q=np.zeros((H,W),np.uint8);cv2.polylines(q,[np.round(bez(P_,40)).astype(np.int32)],False,1,17);k=(q>0)&(TL<.42);BGI[k]=np.clip(BGI[k].astype(int)+[12,26,20],0,255).astype(np.uint8)
# ------------------------------------------------ him, his doctor
HIM_=oldman.Man('bust');CH=A_(ME+'a/chest.pkl')
FA.PAL['K']=dict(SK=hx('1c0c08 34180e 502818 6e3c24 8c5232 a66a44 be845a d29e74 e4ba94 f2d6b8'),LIP=hx('240c0c 48201c 6e3630 8e4e42 a8685a c2887a dcaea0'),IR=hx('0a0604 1a0e08 2e1a0e 462a16 604024 7e5a38 a68460'),BR=hx('060508 0e0c12 1a1820 2c2a34 484652'))
_l=FA.LA;FA.LA=VV+'leaningpipe/a/';DOC_=FA.Man('bust','K');FA.LA=_l
def _coat():
    k=DOC_.m&(DOC_.im[...,1]>DOC_.im[...,0]*1.25)&(DOC_.im[...,1]>60);DOC_.im[k]=np.clip(DOC_.im[k][:,[1,0,2]]*np.array([.72,.62,.92]),0,255).astype(np.uint8)
_coat()
def bust(im,m,a,x,y,sc):
    h,w=m.m.shape;o=cv2.dilate(m.m.astype(np.uint8),np.ones((3,3)))>0;d=a.copy();d[~m.m]=(14,8,18);put(im,d,o,x,y,sc)
blink=lambda t,per=3.1,o=0.:1-max(0,1-abs(((t+o)%per)-.12)/.10)
def breathchest(t):i=int(t*4.2)%6;return CH[i]
def chestim(t,jolt=0.):
    im=CLIN.copy();d=breathchest(t);a,m=d['im'],d['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;j=int(round(jolt));o=np.roll(o,j,0);im[o]=(14,10,30);m=np.roll(m,j,0);im[m]=np.roll(a,j,0)[m];return im
STEEL=hx('2a3444 465468 6e7e94 9caabc c8d2dc eef4f8')
def ST_(im,x,y,col,press=1.,sc=1.):
    """chest piece with its tube, coming from the upper right"""
    P=bez([(x+4,y-20),(x+20,y-86),(x+104,y-60),(x+130,y-140),(x+190,y-230)],36);q=[np.round(P).astype(np.int32)];dk=tuple(int(c*.45) for c in col);li=tuple(min(255,int(c*1.5+40)) for c in col)
    s=[q[0]+[9,12]];k=np.zeros((H,W),np.uint8);cv2.polylines(k,s,False,1,13);k=(k>0);im[k]=(im[k]*.62).astype(np.uint8)
    cv2.polylines(im,q,False,(12,10,22),16);cv2.polylines(im,q,False,dk,12);cv2.polylines(im,[q[0]-[1,1]],False,col,8);cv2.polylines(im,[q[0]-[3,2]],False,li,2)
    R=33*sc;d=np.hypot(X_-x,Y_-y);h=10-7*press;sh=np.hypot(X_-x-h,Y_-y-h*1.2)<R+3;im[sh]=(im[sh]*.45).astype(np.uint8);l=((X_-x)*-.55+(Y_-y)*-.83)/R
    k=(np.abs(X_-x-3)<9)&(Y_>y-R-13)&(Y_<y-R+8);im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=(12,10,22);im[k]=ramp(np.clip(.55-.35*(X_-x-3)/9,0,.99),STEEL,.8)[k]
    im[d<R+1.6]=(12,10,22);k=d<R;im[k]=ramp(np.clip(.52+.42*l,0,.99),STEEL,.8)[k];k=d<R-6;im[k]=ramp(np.clip(.50-.30*l,0,.99),STEEL,.8)[k];k=d<R-8;im[k]=ramp(np.clip(.36+.26*l+.05*np.sin(d*1.3),0,.99),hx('10241e 1c3c32 2e5a4a 4a7c68 78a692 b4d4c4'),.8)[k];k=(d<R-11)&(np.abs((X_-x)+(Y_-y)*.6+8)<3);im[k]=(236,250,244)
AREA=(120,196)                                                       # right second rib space: where this murmur is loudest
def rings(im,x,y,q,amp,col=AMB,n=4,gap=.11,spd=330,wob=0.):
    """rough sound: broken rings; amp sets reach, weight and number"""
    a=np.arctan2(Y_-y,X_-x);d=np.hypot(X_-x,Y_-y)+wob*4*np.sin(a*9+q*20)+wob*2.5*np.sin(a*17-q*31);R=40+amp*230
    for i in range(n):
        p=q-i*gap
        if p<=0 or i>=max(1,round(n*amp+.4)):continue
        r=34+p*spd*(.35+.65*amp)
        if r>R+30:continue
        w=1.+4.2*amp*max(0,1-r/(R+30))+.6;f=np.clip(1.25-r/(R+30),0,1);k=(np.abs(d-r)<w+1.6)&(TL<f+.2);im[k]=(im[k]*.40).astype(np.uint8);k=(np.abs(d-r)<w)&(TL<f+.15);im[k]=col
# ------------------------------------------------ inside
C8=hx('4a0610 8e1420 d0303a f4685c ffa88e ffe0cc')
def rbc(im,x,y,r=4,k=0,al=1.):
    if not(-8<x<W+8 and -8<y<H+8):return
    x,y=int(round(x)),int(round(y))
    if al<1 and ((x*7+y*13+k*5)%16)/16.>al:return
    cv2.circle(im,(x,y),r+1,(28,2,10),-1);cv2.circle(im,(x,y),r,(208,38,46),-1);cv2.circle(im,(x-1,y-1),max(1,r-2),(250,104,88),-1)
    if r>2:cv2.circle(im,(x,y),max(1,r//3),(150,16,32),-1)
    im[max(0,min(H-1,y-r+1)),max(0,min(W-1,x-1))]=(255,226,204)
def _fixhole(d,box):
    """the shared mesh has a hole high in the aortic wall: close it with its own colour"""
    im=d['im'];x0,y0,x1,y1=box;k=np.zeros((H,W),np.uint8);s=im[y0:y1,x0:x1].astype(int);q=(s[...,2]>s[...,0]*.95)&(s.sum(-1)>40);k[y0:y1,x0:x1]=q;k=cv2.dilate(k,np.ones((5,5)));z=cv2.inpaint(im,k,5,cv2.INPAINT_TELEA);r=np.random.default_rng(2).normal(0,13,(H,W,1));m=k>0;im[m]=np.clip(z+r,0,255).astype(np.uint8)[m]
for i in range(3):_fixhole(S_[('near',i)],(164,12,244,52));_fixhole(S_[('mid',i)],(124,84,154,106))
def _pale(d):
    im=d['im'];ct=d['cut'];kd=d['kind'];k=((ct==0)|((kd==0)&(ct<0))|(kd==3)|(ct==3));g=(im@np.array([.3,.59,.11]))[...,None]*np.array([1.02,.86,1.06])+np.array([10,2,16]);return k,np.clip(im*.35+g*.65,0,255).astype(np.uint8)
PALE={k:_pale(S_[k]) for k in S_ if isinstance(k,tuple)}
SL=S_['mid']['slit'];NSL=S_['near']['slit']
def base(nm,i,tired):
    d=S_[(nm,i)];im=BGI.copy();im[d['m']]=d['im'][d['m']]
    if tired>0:k,p=PALE[(nm,i)];q=k&(TL<tired*1.02);im[q]=p[q]
    return im
_r=np.random.default_rng(12);NB=34
CAV_=[]
_dm=S_[('mid',2)];_cv=((_dm['kind']==0)|(_dm['kind']==3))&(_dm['cut']<0)&(MID.A>70)&(MID.A<MID.L*.94)&(np.abs(MID.R)<MID.en-7)
_ys,_xs=np.nonzero(_cv)
for i in range(NB):j=_r.integers(len(_ys));CAV_.append((_xs[j],_ys[j]))
JX=_r.uniform(-1,1,(NB,2))
def mid(t,ph,Q,sq,fe,push,thick=0.,tired=0.,ncell=34):
    """whole left heart, opened. sq squeeze, Q blood that has left, fe flow now 0..1"""
    i=0 if fe<.04 else 1 if fe<.35 else 2;q=thick+sq;im=MID(base('mid',i,tired),q)
    if fe>.02 or sq>.12:                                        # the inlet valve is shut while he squeezes
        P=[np.round(bez([(89,276),(84,290),(70,296),(56,297)],12)).astype(np.int32)];cv2.polylines(im,P,False,(18,3,10),8);cv2.polylines(im,P,False,(214,176,156),5);cv2.polylines(im,[P[0]-[1,1]],False,(250,236,214),2)
    # jet above the slit
    if fe>.05:
        g=fe*push;L_=30+70*g;ux,uy=(136-122)/66.,-65/66.;x0,y0=SL
        dx,dy=X_-x0,Y_-y0;al=dx*ux+dy*uy;pr=np.abs(-dx*uy+dy*ux);k=(al>-6)&(al<L_)&(pr<2.6+np.maximum(al,0)*.13)&(TL<1.05-al/L_*.9);im[k]=np.clip(im[k]*.35+np.array([255,150,120])*.72,0,255).astype(np.uint8);k=(al>-6)&(al<L_*.55)&(pr<1.4);im[k]=(255,236,214)
    n=ncell
    for j in range(n):
        u=(j/n+Q*.42)%1;cx,cy=MID.move(*CAV_[j],q)
        if u<.52:
            k=u/.52;k2=k**1.7;m=np.array([112+6*JX[j,0],232.]);p=(1-k2)**2*np.array([cx,cy])+2*k2*(1-k2)*m+k2*k2*np.array(SL);x,y=p;al=min(1,k*5)
        else:
            k=(u-.52)/.48;x=SL[0]+k*38+JX[j,0]*13*min(1,k*4)*(1-.3*k);y=SL[1]-k*96+JX[j,1]*5;x+=(k>.75)*(k-.75)*60;al=min(1,(1-k)*4)
        rbc(im,x,y,4,j,al)
    r=np.random.default_rng(5)
    for j in range(9):                                            # waiting in the atrium
        x=46+30*math.sin(j*2.1+t*.5)+r.uniform(-8,8);y=238+48*math.sin(j*1.3+t*.4)+r.uniform(-6,6);rbc(im,x,y,4)
    return im
EDD=[(112,190,36,1),(212,186,31,-1),(134,104,38,1),(226,104,27,-1)]
def near(t,ph,Q,fe,push,tired=0.,snd=1.):
    """the slit, the jet, the rough blood"""
    i=0 if fe<.04 else 1 if fe<.30 else 2;im=base('near',i,tired);x0,y0=NSL;ux,uy=(187.4-148.2),(86.3-268.5);l=math.hypot(ux,uy);ux/=l;uy/=l;J=push*(.42+.58*fe)
    for n_,(ex,ey,R,sg) in enumerate(EDD):                        # eddies: broken spirals
        e=J*(1.0 if n_<2 else .86);
        if e<.24:continue
        d=np.hypot(X_-ex,Y_-ey);a=np.arctan2(Y_-ey,X_-ex)*sg;f=np.sin(3*a-d*.42-Q*19*1.2)
        rr=R*(.45+.62*e);k=(d<rr)&(d>3)&(f<-.25)&(TL<.9*e);im[k]=(im[k]*.42+np.array([96,4,22])*.5).astype(np.uint8);k=(d<rr)&(d>3)&(f>.45)&(TL<.40+.85*e-.35*d/rr);im[np.roll(k,1,0)&~k]=(60,6,20);im[k]=(255,176,150);im[k&(f>.86)]=(255,232,214)
        for j in range(int(round(5*e))):a_=j*1.26+Q*17*sg+n_;q=rr*(.55+.35*((j*.37)%1));rbc(im,ex+q*math.cos(a_),ey+q*math.sin(a_),4,j)
    dx,dy=X_-x0,Y_-y0;al=dx*ux+dy*uy;pr=-dx*uy+dy*ux;pw=pr+2.8*np.sin(al*.13-Q*40)*np.clip(al/70,0,1);L_=36+190*J*min(1,fe*2+.25)
    if fe>.04:
        wd=3.8+np.maximum(al,0)*.15;k=(al>-14)&(al<L_)&(np.abs(pw)<wd)&(TL<1.12-np.clip(al/L_,0,1)**2);v=.80-.55*np.abs(pw)/wd-.25*np.clip(al/L_,0,1)+.16*np.sin(al*.34-Q*70+np.abs(pw)*.4);im[k]=ramp(np.clip(v,0,.99),hx('8e1420 c42c34 ec5a50 ff9478 ffc8ac fff2e2'),.9)[k]
    n=int(round(12+30*min(1,push*1.1)))
    for j in range(n):
        u=(j*.618+Q*.42)%1;a,b=JX[j%NB]
        if u<.46:k=(u/.46)**1.5;p=(1-k)**2*np.array([150+34*a,540.])+2*k*(1-k)*np.array([146+26*a,360])+k*k*np.array([x0,y0]);x,y=p
        else:
            k=(u-.46)/.54;s=k**.8*250;side=1 if j%2 else -1;w=side*min(1,k*2)*(10+34*abs(a))+12*J*math.sin(k*15+j);x=x0+ux*s-uy*w;y=y0+uy*s+ux*w
        rbc(im,x,y,5,j)
    return im
# ------------------------------------------------ the valve seen from above, in the aorta
ENF=A_(ME+'a/enf.pkl')
def enface(kind,i,fe=0.,Q=0.,seed=1,wide=False):
    d=ENF[kind][i];im=np.zeros((H,W,3),np.uint8);k=~d['m'];im[k]=ramp(np.clip(.34-.0024*np.hypot(X_-150,Y_-255)+.05*np.sin(X_*.3+Y_*.2),0,.99),hx('10020a 22040e 3c0816 5a1020 7c1a2a'),.9)[k]
    n=16 if wide else 7
    if fe>.03:                                                   # cells come up through the gap, towards us
        r=np.random.default_rng(seed)
        for j in range(n):
            u=(Q*(1.1 if wide else 1.3)+j/n)%1;a=r.uniform(0,6.28);b=r.uniform(.1,1.)
            R=(6+(78 if wide else 14)*b*(.35+.65*u));x,y=151+R*math.cos(a),252+R*math.sin(a)
            if k[int(y),int(x)] or u>.6:rbc(im,x,y,int(2+(7 if wide else 5)*u),j)
    im[d['m']]=np.where((im[d['m']]>0).any(-1)[:,None]&False,im[d['m']],d['im'][d['m']]);
    if fe>.03:
        r=np.random.default_rng(seed)
        for j in range(n):
            u=(Q*(1.1 if wide else 1.3)+j/n)%1;a=r.uniform(0,6.28);b=r.uniform(.1,1.);R=(6+(78 if wide else 14)*b*(.35+.65*u))+(0 if u<.6 else (u-.6)*(120 if wide else 90));x,y=151+R*math.cos(a),252+R*math.sin(a)
            if u>.6:rbc(im,x,y,int(2+(7 if wide else 5)*u),j,min(1,(1-u)*5))
    return im
# ------------------------------------------------ the glass man: shirt, ribs, heart
CG=A_(VV+'rvspray/a/torso.pkl')['cage'];HB_=A_(VV+'sofastairs/a/heart.pkl')['beat']
def _ghost():
    im=BGI.copy();d=CH[0];g=(d['im']@np.array([.3,.59,.11]))/255.;q=ramp(np.clip(g*.72,0,.99),hx('04181a 08302e 0e4c44 1a6a5c 308a76 5cae96 a0d6c0'),.9);k=d['m'];o=(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0)&~k;im[o]=(150,240,206);im[k]=q[k]
    t=im.copy();a=CG['im'];c=ramp(np.clip((a@np.array([.3,.59,.11]))/255.*.95,0,.99),hx('0a3c38 1a5e54 3a8676 6cb09c a4d6c2 dcf6ea'),.9);put(t,c,CG['m'],160+(150-160)*1.025,245+(260-253.6)*1.025,1.025);k=(TL<.60)&d['m'];im[k]=t[k];return im
GH=_ghost();ROOT_=(148,214)
def heartat(im,i,x,y,sc,gray=0.):
    a,m=HB_[i%16][:2]
    if gray>0:g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.94,.82,1.04])+np.array([6,2,14]);a=np.clip(a*(1-gray)+g*gray,0,255).astype(np.uint8)
    if sc<1:
        w,h=int(270*sc),int(420*sc);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);m=cv2.resize(m.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.5;sc=1.
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;b=a.copy();b[~m]=(10,6,16);put(im,b,o,x,y,sc)
def ghost(t,ph,gray=0.):im=GH.copy();heartat(im,int(ph*16),160,249,.49,gray);return im
# ------------------------------------------------ garden hose, thumb, tap
def _garden():
    r=np.random.default_rng(3);im=ramp(np.clip(.42+.05*noise(H,W,24,5)-.0005*Y_,0,.99),hx('08241e 0e362c 164c3c 22644e 347e62 4c987a'),.9).astype(np.uint8);S=[]
    for i in range(230):S.append((r.uniform(0,1),r.uniform(-10,W+10),r.uniform(-10,H+10),r.uniform(0,6.28),r.uniform(9,24)))
    for z,x,y,a,l in sorted(S):
        c,s=math.cos(a),math.sin(a);u=(X_-x)*c+(Y_-y)*s;v=-(X_-x)*s+(Y_-y)*c;k=(np.abs(u)<l)&(np.abs(v)<l*.36*(1-(u/l)**2))
        if not k.any():continue
        o=(np.abs(u)<l+1.5)&(np.abs(v)<l*.36*(1-(u/(l+1.5))**2)+1.4);im[o]=(4,20,18);f=.18+.52*z-.30*v/(l*.36)*(c>0)+.05*np.sin(u*1.1)-.0004*y;im[k]=ramp(np.clip(f,0,.99),hx('0a3024 124a32 1e6a40 38904e 6cb660 b0dc80'),.9)[k];im[k&(np.abs(v)<.7)]=(150,206,120) if z>.5 else (30,90,60)
    im=cv2.GaussianBlur(im,(0,0),.9)
    k=X_<44;im[k]=ramp(np.clip(.55+.05*noise(H,W,3,9)-.10*(((Y_%26)<2)|(((X_+13*((Y_//26)%2))%30)<2))-.006*X_,0,.99),hx('5a2c08 8a4c12 b47222 d49a3c ecc066 f8e0a0'),.9)[k];im[:,44:47]=(30,16,10);return im
GAR=_garden();THP=A_(VV+'leaningpipe/a/hands.pkl')['pt']
def _thumb():
    a,m=THP['im'],THP['m'].copy();yy,xx=np.mgrid[0:520,0:300];a=cv2.rotate(a,cv2.ROTATE_90_COUNTERCLOCKWISE);m=cv2.rotate(m.astype(np.uint8),cv2.ROTATE_90_COUNTERCLOCKWISE)>0;return a,m
TH_=_thumb()
MOUTH=(168,236)
BR_=hx('2a1406 4c280c 7a4c18 a87428 d0a044 ecc872 fbe8ac')
def hose(t,p,thumb=1.):
    """p water pressure 0..1. the thumb never moves"""
    im=GAR.copy();mx,my=MOUTH;P=bez([(92,330),(90,470),(170,505),(mx,430),(mx,my+34)],50);q=[np.round(P).astype(np.int32)]
    for w,c in((50,(10,20,14)),(45,(20,92,66)),(34,(34,136,92)),(18,(70,178,120)),(5,(150,226,166))):cv2.polylines(im,[q[0]-[int((45-w)*.10),0]],False,c,w)
    for i in range(3,48,2):                                         # ribs of the hose
        d=P[i+1]-P[i-1];n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);cv2.line(im,tuple(int(v) for v in P[i]-n*21),tuple(int(v) for v in P[i]+n*21),(16,84,60),1)
    # brass end
    k=(np.abs(X_-mx)<30)&(Y_>my)&(Y_<my+52);o=(np.abs(X_-mx)<32)&(Y_>my-2)&(Y_<my+54);im[o]=(20,10,8);im[k]=ramp(np.clip(.62-.012*(X_-mx+10)-.10*((Y_-my)%10<2)+.20*np.exp(-((X_-mx+13)/5)**2),0,.99),BR_,.85)[k]
    e=((X_-mx)/30)**2+((Y_-my)/9)**2;im[e<1.15]=(20,10,8);im[e<1]=ramp(np.clip(.8-.004*(X_-mx),0,.99),BR_,.85)[e<1];im[e<.70]=(12,30,40)
    # tap
    def bx(x0,y0,x1,y1,v=.6,pl=BR_):
        k=(X_>x0)&(X_<x1)&(Y_>y0)&(Y_<y1);o=(X_>x0-2)&(X_<x1+2)&(Y_>y0-2)&(Y_<y1+2);im[o]=(20,10,8);im[k]=ramp(np.clip(v+.25*np.sin((Y_-y0)/(y1-y0)*3.1+.3)-.2*(Y_-y0)/(y1-y0),0,.99),pl,.85)[k]
    bx(44,276,86,300);bx(78,270,106,336,.5);bx(72,322,112,342,.6);bx(86,244,97,272,.55);a0=-p*5.2
    cv2.ellipse(im,(91,240),(33,13),0,0,360,(40,4,10),-1);cv2.ellipse(im,(91,238),(31,11),0,0,360,(206,40,44),5);cv2.ellipse(im,(91,237),(31,11),0,180,350,(255,132,110),2)
    for i in range(3):a=a0+i*2.094;cv2.line(im,(91,238),(int(91+29*math.cos(a)),int(238+10*math.sin(a))),(20,4,8),6);cv2.line(im,(91,238),(int(91+29*math.cos(a)),int(238+10*math.sin(a))),(226,60,56),4)
    cv2.circle(im,(91,236),6,(20,4,8),-1);cv2.circle(im,(91,236),4,(252,190,120),-1)
    # water: same gap on the left of the thumb
    gx,gy=mx-22,my-4;r=np.random.default_rng(9);N_=int(30+230*p)
    if p>.45:
        ln=70+190*p;al=(gy-Y_).clip(0);wd=3.4+al*.07;c_=gx-al*.10+2*np.sin(al*.09-t*26);k=(al>0)&(al<ln)&(np.abs(X_-c_)<wd)&(TL<1.1-(al/ln)**1.5);v=.72-.4*np.abs(X_-c_)/np.maximum(wd,1)+.2*np.sin(al*.25-t*60);im[k]=ramp(np.clip(v,0,.99),hx('1c5a8e 3488be 62b4de a2dcf2 e2f8ff ffffff'),.9)[k]
    for j in range(N_):
        s,a,b=r.random(3);u=(t*(1.0+.9*s)+a)%1
        if p>.45:v0=(330+190*s)*p;an=-1.68+(b-.5)*.95;x=gx+math.cos(an)*v0*u*.75;y=gy+math.sin(an)*v0*u*.75+190*u*u
        else:x=gx-7-5*math.sin(u*5+j)*u-12*u*b;y=gy-9*math.sin(min(1,u*3)*3.14)*b+260*u*u
        x,y=int(x),int(y)
        if 1<x<W-2 and 1<y<H-3:im[y:y+(3 if p>.45 else 4),x:x+2]=(214,242,252) if j%3 else (120,196,232)
    if p<=.45:P2=np.array([(gx+2,gy+4),(gx-9,gy+5),(gx-13,gy+30),(gx-12,gy+120),(gx-15,gy+300)],np.int32);cv2.polylines(im,[P2],False,(28,96,140),7);cv2.polylines(im,[P2],False,(98,184,222),4);cv2.polylines(im,[P2-[1,0]],False,(220,246,252),1)
    # thumb: comes from the right, stays put
    a,m=TH_;h,w=m.shape;ys,xs=np.nonzero(m);tip=xs.min();ty=int(np.median(ys[xs<tip+12]));sc=1.0;x0,y0=int(mx-15-tip),int(my-13-ty)
    yy=np.arange(H)[:,None]-y0;xx=np.arange(W)[None]-x0;ok=(yy>=0)&(yy<h)&(xx>=0)&(xx<w);YY,XX=np.broadcast_to(np.clip(yy,0,h-1),(H,W)),np.broadcast_to(np.clip(xx,0,w-1),(H,W));M_=m[YY,XX]&ok;o=cv2.dilate(M_.astype(np.uint8),np.ones((3,3)))>0;s=np.roll(o,(8,-2),(0,1))&~o;im[s]=(im[s]*.55).astype(np.uint8);im[o]=(24,8,12);im[M_]=a[YY,XX][M_]
    return im
# ------------------------------------------------ instruments on the screen
def paper(v,t,loud,beatph,y=24,h=40,name='SOUND',x0=14,w=242,a0=None):
    """chart recorder: two heart sounds and the rough noise between them. loud(t) 0..1, beatph(t) phase"""
    if y+h<0:return
    ya=max(0,y);v[max(0,y+3):y+h+3,x0+3:x0+w+3]=(6,6,10);v[max(0,y-2):y+h+2,x0-2:x0+w+2]=INK;v[ya:y+h,x0:x0+w]=CRM;o=int(t*60)
    for i in range(w):
        if (i+o)%10==0:v[ya:y+h,x0+i]=(232,196,176)
    v[max(0,y+h//2):y+h//2+1,x0:x0+w]=(232,196,176);cy=y+h//2;pen=x0+w-16
    for i in range(0,w-18,1):
        tt=t-(w-18-i)/78.
        if a0 is not None and tt<a0:continue
        ph=beatph(tt);a=.6
        if ph<.045:a=h*.30
        elif .055<ph<.36:e=math.sin(math.pi*(ph-.055)/.305);a=max(.6,e*loud(tt)*h*.47*(.55+.45*abs(math.sin(i*2.4))))
        elif .40<ph<.435:a=h*.16
        a=int(round(a));v[max(0,cy-a):cy+a+1,x0+i]=(176,30,44) if .055<ph<.36 and a>1 else INK
    v[max(0,cy-1):cy+2,pen:pen+15]=(60,60,76);cv2.circle(v,(pen,cy),2,(230,50,50),-1)
    v[ya:max(0,y+11),x0:x0+7*len(name)+6]=INK;txt(v,(x0+4,y+2),name,SK,(243,234,212))
def gauges(v,t,push,g0,p0,y=70):
    """PUSH falls. GAP never changes."""
    def box(x,w,u,c):
        yy=int(lp(-40,y,u));
        if yy<0:return None
        v[yy+3:yy+31,x+3:x+w+3]=(6,6,10);v[yy-2:yy+30,x-2:x+w+2]=INK;v[yy:yy+28,x:x+w]=(10,40,32);v[yy:yy+2,x:x+w]=c;return yy
    u=ss(t,p0,p0+.16)
    if t>=p0:
        n=int(round(push*7));c=MINT if n>4 else AMB if n>2 else RD;yy=box(14,134,u,c)
        if yy is not None:
            txt(v,(20,yy-1),'PUSH',VT(32),c)
            for i in range(7):
                x=78+i*10;v[yy+6:yy+23,x:x+7]=c if i<n else (26,64,52)
                if i<n:v[yy+6:yy+9,x:x+7]=tuple(min(255,q+70) for q in c)
    if t>=g0:
        yy=box(156,100,ss(t,g0,g0+.16),CRM)
        if yy is not None:
            txt(v,(162,yy-1),'GAP',VT(32),CRM);cy=yy+15
            for s in(-1,1):cv2.fillPoly(v,[np.array([(228+s*24,cy+7),(228+s*3,cy-4),(228+s*3,cy),(228+s*24,cy+12)],np.int32)],(240,214,170));v[cy-9:cy-6,228+s*3-(s>0):228+s*3+1+(s<0)]=(255,120,110)
            v[cy-9:cy-8,226:231]=(255,120,110)
def dial(v,t,q,x=196,y=112,r=40,name='SPEED'):
    for R,c in((r+7,INK),(r+5,(176,186,196)),(r+2,INK),(r,(12,34,30))):cv2.circle(v,(x,y),R,c,-1)
    for i in range(13):
        a=math.radians(200-i*18.3);c=MINT if i<5 else AMB if i<9 else RD;cv2.line(v,(int(x+(r-3)*math.cos(a)),int(y-(r-3)*math.sin(a))),(int(x+(r-10)*math.cos(a)),int(y-(r-10)*math.sin(a))),c,3)
    a=math.radians(200-220*q);e=(int(x+(r-9)*math.cos(a)),int(y-(r-9)*math.sin(a)));cv2.line(v,(x,y),e,(60,10,14),5);cv2.line(v,(x,y),e,(255,240,220),3);cv2.circle(v,(x,y),5,(255,240,220),-1);txt(v,(x,y+22),name,SK,(200,230,216),'mm')
# ------------------------------------------------ ultrasound picture: apex down, so the aorta stays on top as before
def echo(t,fe,Q,cal=0.):
    d=S_[('near',0 if fe<.04 else 1 if fe<.3 else 2)];im=np.zeros((H,W,3),np.uint8);im[:]=(4,8,8);ax,ay=158,560;a=np.arctan2(X_-ax,ay-Y_);D=np.hypot(X_-ax,Y_-ay);sec=(np.abs(a)<.44)&(D<520)&(D>40)
    g=(d['im']@np.array([.3,.59,.11]))/255.;ct=d['cut'];kd=d['kind'];wall=(ct>=0)|d['wall'];chalk=np.isin(ct,(10,11))|(kd==11);n=np.random.default_rng(int(t*12)).random((H//2+1,W//2+1)).repeat(2,0).repeat(2,1)[:H,:W];n=n*.7+.3*np.random.default_rng(int(t*12)+1).random((H,W))
    v=np.where(wall,.46+.42*n,.05+.16*n);v=np.where(chalk,.80+.25*n,v)*(1-.10*np.sin(D*.5));k=sec;q=ramp(np.clip(v,0,.99),hx('040808 101a1a 263434 44585a 6e8484 9cb2b0 cadad6 f8fffc'),.8);im[k]=q[k]
    if fe>.03:                                                   # colour Doppler: a fast rough jet turns to mosaic
        x0,y0=NSL;ux,uy=(187.4-148.2),(86.3-268.5);l=math.hypot(ux,uy);ux/=l;uy/=l;dx,dy=X_-x0,Y_-y0;al=dx*ux+dy*uy;pr=np.abs(-dx*uy+dy*ux);L_=60+150*fe;k=sec&(al>-26)&(al<L_)&(pr<5+np.maximum(al,0)*.16)&~wall;m=(np.sin(al*.30-t*30+n*3)+np.sin(pr*.9+n*4));c=ramp(np.clip(.5+.25*m,0,.99),hx('1230a0 2a6ae0 40c0f0 f8f080 ff9a30 e83020'),.9);im[k]=c[k]
    if cal>0:
        for s in(-1,1):
            x=int(NSL[0]+s*(5+22*(1-cal)));y=int(NSL[1]+1);cv2.line(im,(x-5,y),(x+5,y),(255,236,90),2);cv2.line(im,(x,y-5),(x,y+5),(255,236,90),2)
        for q in range(-4,5,3):im[int(NSL[1])+1,int(NSL[0])+q]=(255,236,90)
    e=sec&~(cv2.erode(sec.astype(np.uint8),np.ones((3,3)))>0);im[e]=(40,80,72);return im
PRB=A_(VV+'coveredexit/a/props.pkl')['probe']
def probe(im,x,y,rot=196):
    a,m=PRB[0][...,:3],PRB[1]>0;ys,xs=np.nonzero(m);cx,cy=(xs[ys<ys.min()+14]).mean(),ys.min();sc=1.0;R=cv2.getRotationMatrix2D((float(cx),float(cy)),rot,sc);R[0,2]+=x-cx;R[1,2]+=y-cy;b=cv2.warpAffine(a,R,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),R,(W,H),flags=0)>0;s=np.roll(k,(9,8),(0,1))&~k;im[s]=(im[s]*.55).astype(np.uint8);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,10,20);im[k]=b[k]
# ------------------------------------------------ treadmill
def _tread():
    im=CLIN.copy();k=Y_>330;im[k]=ramp(np.clip(.45+.04*noise(H,W,20,3)-.0012*(Y_-330),0,.99),hx('06201a 0c3228 14483a 1e604c 2e7a60 48967a'),.9)[k];im[328:331]=(20,14,14);return im
TRB=_tread()
def treadmill(t):
    im=TRB.copy();q=((X_-150)/125)**2+((Y_-404)/16)**2<1;k=q&(TL<.7);im[k]=(im[k]*.45).astype(np.uint8)
    P=np.array([(46,372),(212,352),(262,384),(84,410)],np.int32);cv2.fillPoly(im,[P+[0,12]],(14,10,20));cv2.fillPoly(im,[P+[0,8]],(70,84,100));cv2.fillPoly(im,[P],(150,164,180));B=np.array([(62,374),(208,356),(246,382),(90,404)],float);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[B.astype(np.int32)],1);b=k>0;s=(X_+.13*(Y_-370)+t*150)%26;im[b]=ramp(np.clip(.32+.10*(s<3)+.0016*(X_-60),0,.99),hx('0c0c16 1c1c2a 303044 50506a 7c7c9a'),.9)[b];cv2.polylines(im,[P],True,(14,10,20),2)
    for a,b_ in(((206,354),(236,196)),((258,384),(270,212))):
        for w,c in((13,(14,10,20)),(9,(92,108,126)),(3,(190,204,216))):cv2.line(im,a,b_,c,w)
    for a,b_ in(((236,214),(176,232)),((270,232),(206,256))):
        for w,c in((11,(14,10,20)),(7,(40,40,56)),(2,(120,124,150))):cv2.line(im,a,b_,c,w)
    Q=np.array([(226,152),(276,164),(282,214),(230,202)],np.int32);cv2.fillPoly(im,[Q],(58,70,88));cv2.polylines(im,[Q],True,(14,10,20),3);R=np.array([(233,161),(270,170),(274,196),(236,188)],np.int32);cv2.fillPoly(im,[R],(8,40,34))
    p=[(236+i,int(180+i*.22-9*(1 if (i+int(t*60))%19<2 else 0)+4*((i+int(t*60))%19==3))) for i in range(36)];cv2.polylines(im,[np.array(p,np.int32)],False,MINT,1);return im
CL=A_(ME+'a/climb.pkl') if os.path.exists(ME+'a/climb.pkl') else None
def calendar(v,t,t0,x=196,y=112,rate=9.):
    """pages fly: years"""
    q=(t-t0)*rate;k=q%1;w,h=54,58;v[y+4:y+h+4,x+4:x+w+4]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=CRM;v[y:y+13,x:x+w]=(206,52,52);txt(v,(x+w//2,y+7),'YEARS',SK,(255,240,220),'mm')
    for i in range(12):
        cx,cy=x+8+(i%4)*11,y+21+(i//4)*12;v[cy:cy+7,cx:cx+7]=(206,52,52) if i==int(q)%12 else (200,188,166)
    a=int(k*70);P=np.array([(x+4+a//2,y+15-a),(x+w-4+a//2,y+10-a),(x+w-10+a//2,y+44-a),(x+a//2,y+48-a)],np.int32)
    if k<.75:cv2.fillPoly(v,[P],(252,246,230));cv2.polylines(v,[P],True,INK,2)
