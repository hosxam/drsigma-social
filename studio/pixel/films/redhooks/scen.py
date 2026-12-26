"""stage pieces: tape of letters, haemoglobin, soft and hooked red cells, the vessel inside bone"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/redhooks','/home/claude/px/vid/dammedkidney']
from kit import *
from functools import lru_cache
import facepe
from facepe import paint as FP,LP as LPP
Q='/home/claude/px/vid/redhooks/';pk=lambda n:pickle.load(open(Q+'a/'+n+'.pkl','rb'))
sin,cos,pi=math.sin,math.cos,math.pi;INK=(14,6,20);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RED,AM,GRN,BLU=(226,34,52),(255,190,60),(60,200,140),(80,190,240)
BT=np.tile(B8+.5,(130,130));bt=lambda h,w,y=0,x=0:BT[y%8:y%8+h,x%8:x%8+w]
rp=lambda v,p:(lambda P:P[np.clip(np.floor(np.clip(v,0,.99)*len(P)+(bt(*v.shape)-.5)*.85),0,len(P)-1).astype(int)].astype(np.uint8))(hx(p) if isinstance(p,str) else p)
key=lambda t,ks:float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
def vE(im,cx,cy,z,sh=(0,0)):
    eh,ew=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx+sh[0],w/2,ew-w/2);cy=cl(cy+sh[1],h/2,eh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,s,x,y,al=1.,sh=0):
    a,m=s;h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));H_,W_=im.shape[:2];X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W_,x0+w),min(H_,y0+h)
    if X1<=X0 or Y1<=Y0:return
    k=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));d=im[Y0:Y1,X0:X1];mm=m[k]
    if al<1:mm=mm&(bt(Y1-Y0,X1-X0,Y0,X0)<al)
    if sh:
        s_=np.zeros_like(mm);s_[sh:,sh:]=mm[:-sh,:-sh];s_&=~mm;d[s_]=(d[s_]*.5).astype(np.uint8)
    d[mm]=a[k][mm]
# ------------------------------------------------ red cells: one shape law from soft disc to folded slipper to hook
HOT='2a040c 5c0a18 941620 c82a2c e84a3c f47858 fcac88 ffdcc4 fff6ee';DRK='12041a 2a0826 4a1030 6e1a3c 942a48 b84656 d4746e eaa896 fbe0d0'
mixp=lambda a,b,k:hx(a)*(1-k)+hx(b)*k
def law(R,hook,fold):
    """half length, half width, bend per px, edge powers"""
    g=max(0,1-hook-fold);A=R*(g+1.30*fold+1.78*hook);wm=R*(g+.42*fold+.40*hook);k=(.02*g+1.25*fold+.80*hook)/R;return A,wm,k,g
def wid(s,A,wm,g,hook,fold):
    u=np.clip(np.abs(s)/A,0,1);return wm*(g*np.sqrt(1-u**2)+fold*np.sqrt(1-u**5)+hook*(1-u**1.7)**.95)
def bendxy(s,n,k):
    r=1/k;return (r+n)*np.cos(s*k)-r,(r+n)*np.sin(s*k)
@lru_cache(3000)
def rbc(R,hook=0,fold=0,rot=0,dark=0,flat=0):
    """hook, fold, dark, flat in 1/16, rot in degrees; the outer curve faces +x at rot 0"""
    hook,fold,dark,fl=hook/16,fold/16,dark/16,flat/16;S=int(R*(2.3+1.6*max(hook,fold*.4)))|1;c=S//2;yy,xx=np.mgrid[:S,:S]-c;a=math.radians(rot);x=xx*cos(a)+yy*sin(a);y=-xx*sin(a)+yy*cos(a)
    A,wm,k,g=law(R,hook,fold);r=1/k;off=R*(.42*fold+.62*hook);x=x-off;q=np.hypot(x+r,y);s=np.arctan2(y,x+r)*r;n=q-r;w=np.maximum(wid(s,A,wm,g,hook,fold),1e-3);m=(np.abs(n)<w)&(np.abs(s)<A)
    t2=np.clip((n/w)**2,0,1);rad=np.clip((s/A)**2*g+t2*(1-g*(s/A)**2),0,1);hgt=np.sqrt(1-np.where(g>.5,rad,t2))*np.minimum(w,.62*R)*1.0
    dm=np.exp(-((s/A)**2+(n/wm)**2)/.20)*(g*.62+fold*.18)*R*.62;hgt=np.where(m,hgt-dm,0);hgt=cv2.GaussianBlur(hgt.astype(np.float32),(0,0),max(.6,R*.045))
    gy,gx=np.gradient(hgt);nz=1/np.sqrt(1+gx*gx+gy*gy);L=(gx*.55+gy*.62+.62)*nz*1.0;v=.34+.50*np.clip(L,0,1.2)-.06;sp=np.clip((gx*.45+gy*.50+.74)*nz,0,1)**26*.45;v=v+sp*(1-fl)
    e=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);v=v+.10*np.exp(-((e-3)/1.6)**2)*(R>14);v=v*(1-.45*fl)+.10*fl+.34*fl*np.exp(-e/(R*.05))
    im=rp(v,mixp(HOT,DRK,dark));o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=INK;im[m&(e<1.5)&(R>14)]=(im[m&(e<1.5)&(R>14)]*.6).astype(np.uint8);return im,o
cell=lambda R,hook=0.,fold=0.,rot=0.,dark=0.,flat=0.:rbc(int(R),int(round(cl(hook)*16)),int(round(cl(fold)*16)),int(round(rot/4)*4)%360,int(round(cl(dark)*16)),int(round(cl(flat)*16)))
# ------------------------------------------------ oxygen
def _o2(r=4.7):
    c=int(r+1.3);w_=int(2*c+1+r*1.3);im=np.zeros((2*c+1,w_,3),np.uint8);m=np.zeros(im.shape[:2],bool);yy,xx=np.mgrid[:2*c+1,:w_]
    for x in(c,w_-1-c):
        d=np.hypot(xx-x,yy-c);k=d<r+.9;im[k]=INK;k=d<r;im[k]=rp(.75-(.42*(xx-x)+.52*(yy-c))/r,'0b4a78 1b8ad0 4fc0f4 a9e8ff f2fcff')[k];m|=d<r+.9
    return im,m
O2=_o2();O2S=_o2(3.1)
def glow(im,x,y,r,k,col):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;d_=im[y0:y1,x0:x1];m=(d<1)&(bt(y1-y0,x1-x0,y0,x0)<k*(1-d**1.4));d_[m]=u8(d_[m]*.45+np.array(col)*.6)
# ------------------------------------------------ haemoglobin: four folded chains made of beads, z-sorted
def _hb():
    r=np.random.default_rng(11);C=np.array([(-1,-1,.35),(1,-1,-.35),(-1,1,-.35),(1,1,.35)],float)*np.array([22,21,17]);B=[]
    for i,c in enumerate(C):
        p=r.normal(0,1,3);p/=np.linalg.norm(p);P=[p*14]
        while len(P)<34:
            q=P[-1]+r.normal(0,9,3);l=np.linalg.norm(q)
            if l>20:q*=20/l
            if min(np.linalg.norm(q-z) for z in P)>6.5 or r.random()<.02:P.append(q)
        B+=[(*(c+q),i) for q in P]
    return np.array(B),C
HBB,HBC=_hb();KNOB=[np.array([43,-30,16.]),np.array([-43,30,16.])]
PC=['2a1206 6a3410 a86020 dc9438 f8c464 fee8a8 fffbe6','04202a 0a4450 147480 2aa6a4 64d0c0 b0eedc effffa'];PCd=['1e0a14 481c22 74382e a05e40 c48a5c e2ba8c f8e6c8','0c1226 1c2a48 30486c 4c6e8e 7698ac a8c0c8 e2ecec']
@lru_cache(700)
def hb(sc=16,yaw=0,ox=16,wrong=0,parts=4,only=-1):
    """sc 1/16 size; yaw degrees; ox 1/16 oxygen aboard (colour + docked pairs); wrong = the sticky bead"""
    s=sc/16;S=int(150*s)|1;c=S/2;a=math.radians(yaw);R=np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]]);im=np.zeros((S,S,3),np.uint8);Z=np.full((S,S),-1e9);O=np.full((S,S),-1);yy,xx=np.mgrid[:S,:S]
    L=[(R@b[:3],8.2,int(b[3]) in(1,2),0) for b in HBB if b[3]<parts and (only<0 or b[3]==only)]
    if wrong:L+=[(R@k,9.5,0,2) for k in KNOB]
    if only<0:L+=[(R@(HBC[i]*1.12+np.array([0,0,24.])),7,0,3) for i in range(parts)]
    for j,(p,r,ch,kd) in enumerate(L):
        d2=(xx-c-p[0]*s)**2+(yy-c-p[1]*s)**2;rr=r*s;k=d2<rr*rr
        if not k.any():continue
        h=np.sqrt(np.maximum(rr*rr-d2,0));z=p[2]*s+h;k&=z>Z;v=.16+.62*np.clip((h/rr)*.55+(-(xx-c-p[0]*s)*.42-(yy-c-p[1]*s)*.55)/rr*.6+.25,0,1.1)+.16*np.clip(p[2]/34,-1,1)
        pal=('3a0610 8a1020 d42834 ff6a50 ffc0a0 fff4e8' if kd==2 else '2a0a24 5a163c 8a2850 b04a68 d88898' if kd==3 else mixp(PCd[ch],PC[ch],ox/16));im[k]=rp(v,pal)[k];Z[k]=z[k];O[k]=j
    m=O>=0;e=np.zeros((S,S),bool)
    for dy,dx in((0,1),(1,0)):e|=(np.roll(O,(dy,dx),(0,1))!=O)&(np.abs(np.roll(Z,(dy,dx),(0,1))-Z)>5*s)
    im[e&m]=(im[e&m]*.45).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=INK;return im,o
HBM=lambda ox,w=1:hb(3,20,int(ox*16),w)
# ------------------------------------------------ the tape of letters
TW,TH=52,46;SEQ='CCTGAGGAGAAG';WR=4
_v=np.random.default_rng(3).normal(0,.03,(TH,TW));PAP=rp(.72+cv2.GaussianBlur(_v,(0,0),1.2)*2+.10*np.linspace(1,-1,TW)[None],'8a7a5c b4a480 d4c6a0 eaddbc f6eed6 fffbee');PAPR=rp(.70+_v+.10*np.linspace(1,-1,TW)[None],'5a0a14 941420 c82832 e84a44 f87a68 ffc0b0')
LC=dict(A=(36,110,70),C=(30,80,160),G=(60,44,110),T=(170,90,20))
@lru_cache(64)
def tile(ch,bad,sq=16):
    im=(PAPR if bad else PAP).copy();im[0]=im[-1]=(im[0]*.45).astype(np.uint8);im[1]=u8(im[1]*1.1+14)
    for x in(3,TW-9):
        for y in(6,20,34):im[y:y+7,x:x+6]=(24,14,30)
    im[:, :1]=im[:,-1:]=(60,40,50);txt(im,(TW//2+1,TH//2+1),ch,VT(48),(255,250,236) if bad else LC[ch],'mm')
    if sq<16:h=max(2,int(TH*sq/16));z=np.zeros_like(im);z[:]=(20,10,26);a=cv2.resize(im,(TW,h),interpolation=0);z[(TH-h)//2:(TH-h)//2+h]=u8(a*(.5+.5*sq/16));im=z
    return im
def tape(v,x,t,tf,y0=172,scroll=0.,glow_=True):
    """vertical tape, the wrong place sits at y0; it flips over at tf"""
    
    if x>=v.shape[1] or x+TW<=0:return
    H_=v.shape[0];n=len(SEQ);base=y0-WR*TH+scroll;i0=int(math.floor(-base/TH))-1;q=(t-tf)/.16;v[:,max(0,x+4):max(0,x+TW+5)]=(v[:,max(0,x+4):max(0,x+TW+5)]*.45).astype(np.uint8)
    for i in range(i0,i0+H_//TH+4):
        y=int(round(base+i*TH));bad=False;sq=16;ch=SEQ[i%n]
        if i==WR:
            if q>=.5:ch,bad='T',True
            if 0<=q<1:sq=max(1,int(16*abs(1-2*q)))
        a=tile(ch,bad,sq);ya,yb=max(0,y),min(H_,y+TH)
        xa,xb=max(0,x),min(v.shape[1],x+TW)
        if yb>ya and xb>xa:v[ya:yb,xa:xb]=a[ya-y:yb-y,xa-x:xb-x]
    if q>=0:
        y=int(y0+scroll);p=.5+.5*sin(t*7)
        for g,c in((0,(255,236,150)),(1,(255,190,60)),(2,INK)):cv2.rectangle(v,(x-2-g,y-2-g),(x+TW+1+g,y+TH+1+g),c,1)
        if glow_:
            for g in range(3):
                if p>.25*g:cv2.rectangle(v,(x-6-3*g,y-6-3*g),(x+TW+5+3*g,y+TH+5+3*g),(255,110,80),1)
# ------------------------------------------------ vessel inside bone
LIVE=hx('3c1420 6c2a34 9c4c48 c47860 e0a480 f0c8a2 fae2c6 fff6e8');DEAD=hx('10141e 222a38 38424f 525e6a 6e7a84 8c969c acb4b6 d2d6d4')
def nz(h,w,s,seed):r=np.random.default_rng(seed).standard_normal((h//s+3,w//s+3)).astype(np.float32);a=cv2.resize(r,((w//s+3)*s,(h//s+3)*s),interpolation=cv2.INTER_CUBIC)[:h,:w];return a
def vessel(w,h,cy,rf,seed=1):
    """cy(x) middle, rf(x) half height -> live, starved picture, lumen mask, distance outside the wall"""
    yy,xx=np.mgrid[:h,:w].astype(np.float32);C=cy(xx);R=rf(xx);dn=np.abs(yy-C)-R;n1,n2,n3=nz(h,w,3,seed),nz(h,w,11,seed+1),nz(h,w,34,seed+2);wt=13
    lum=dn<0;v=.30+.20*np.clip(-dn/60,0,1)+.03*n2+.05*np.sin(yy*.5+n2*2)*(n3>.3);out=rp(v,'0a0420 160834 260f4a 3a1a62 53297a')
    # bone in layers around the pipe, with its living cells in their little caves
    lay=(dn-wt)/15+.22*n3;v=.60+.085*np.sin(lay*2*pi)+.035*n1+.05*n2-.18*np.exp(-np.clip(dn-wt,0,99)/5)-.0006*dn;r=np.random.default_rng(seed+5);dk=np.zeros((h,w),np.float32);nuc=np.zeros((h,w),np.uint8);hal=np.zeros((h,w),np.uint8);P=[]
    for i in range(2600):
        x,y=r.uniform(4,w-4),r.uniform(4,h-4);d=dn[int(y),int(x)]
        if d<wt+13 or any((x-a)**2/900+(y-b)**2/420<1 for a,b in P):continue
        P.append((x,y));sl=math.degrees(math.atan(float(cy(np.float32(x+3))-cy(np.float32(x-3)))/6))
        for j in range(12):
            an=r.uniform(0,2*pi);p=np.array([(x+8*cos(an),y+3*sin(an)),(x+13*cos(an)+r.normal(0,2),y+9*sin(an)+r.normal(0,2)),(x+17*cos(an)+r.normal(0,3),y+15*sin(an)+r.normal(0,3))],np.int32);cv2.polylines(dk,[p],False,.16,1)
        cv2.ellipse(hal,(int(x),int(y)),(10,5),sl,0,360,1,-1);cv2.ellipse(nuc,(int(x),int(y)),(7,3),sl,0,360,1,-1);cv2.circle(nuc,(int(x),int(y)),2,2,-1)
    v=v-dk;A=rp(v,LIVE);B=rp(v-.05,DEAD);h_=hal>0;A[h_]=(74,20,38);B[h_]=(14,18,28);A[nuc==1]=(214,92,120);A[nuc==2]=(96,24,92);B[nuc>0]=(44,50,62)
    # the wall: flat lining cells, each with its bulging nucleus
    u=xx/44+.25*np.sign(yy-C);f=u-np.floor(u);inn=(dn>=0)&(dn<wt);e=(dn/wt);bul=np.exp(-((f-.5)/.16)**2);v=.40+.34*(1-e)+.10*bul-.30*(np.abs(f-.5)>.475)+.03*n1;wa=rp(v,'2c0618 5e1228 942a3c c84c50 ea7c6c fab498 ffe2d0');nu=inn&(((f-.5)/.17)**2+((e-.52)/.30)**2<1);wa[nu]=rp(.75-.5*e+.2*(f<.5),'2a0a3a 56205e 8a3c84 bc6aa6 e8a6cc')[nu]
    wb=u8((wa@np.array([.3,.59,.11]))[...,None]*np.array([.62,.70,.82]));ed=inn&((dn<1.6)|(dn>wt-1.4))
    for S_,W_ in((A,wa),(B,wb)):S_[inn]=W_[inn];S_[ed]=INK;S_[lum]=out[lum]
    return A,B,lum,dn
def _load(n,f):
    p=Q+'a/'+n+'.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
import os
JW=620;jc=lambda x:260+12*np.sin(x/95.);jr=lambda x:70-20*np.exp(-((x-352)/62.)**2)
tc=lambda x:255+20*np.sin(x/88.+.6);tr_=lambda x:21+34*(1/(1+np.exp((x-190)/16.))+1/(1+np.exp((560-x)/16.)))
JAM=_load('jam',lambda:vessel(JW,520,jc,jr,3));TIN=_load('tin',lambda:vessel(760,520,tc,tr_,9))
_g=JAM[3]*0;_yy,_xx=np.mgrid[:520,:JW].astype(np.float32);FR=(400-_xx)*.9+18*nz(520,JW,26,33)+np.clip(JAM[3],0,200)*-.35      # starving starts downstream, far from the pipe first
def bone(k,im=None):
    """k 0 fed .. 1 starved"""
    A,B,l,d=JAM;th=lp(-330,140,k);m=(FR<th+30*(bt(520,JW)-.5)*2)&~l;o=A.copy();o[m]=B[m];return o
# ------------------------------------------------ live face
_s=open('/home/claude/px/vid/dammedkidney/film.py').read();_f=_s[_s.index('def face('):_s.index('blink=')].replace('cl(o)*5)','cl(o)*3)').replace('q=i/5.','q=i/3.').replace(';_age(a,P,sk)','').replace("br=sk&(a.max(-1)<90)&(y>.775);a[br]=np.clip(a[br]*.7+np.array([92,88,94]),0,255).astype(np.uint8)","pass")
ORG=pk('org');FACE=ORG['face'];_K=[cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0 for d in FACE];FBG=rp(np.clip(.34+.05*nz(H,W,20,2)+.30*np.exp(-(((X_-30)/120)**2+((Y_-120)/180)**2)),0,.99),'2a0e14 4a1e1c 702f28 9a4c38 bc6c4c d8946c')
exec(_f)
# ------------------------------------------------ little pictures
def germ(im,x,y,t,s=1.):
    """a pair of round bacteria"""
    a=t*1.3+x*.05
    for q in(-1,1):
        cx,cy=x+q*5*s*cos(a),y+q*5*s*sin(a);cv2.circle(im,(int(cx),int(cy)),int(7*s)+1,(8,40,20),-1);cv2.circle(im,(int(cx),int(cy)),int(6*s),(60,170,70),-1);cv2.circle(im,(int(cx-1),int(cy-1)),int(4*s),(120,220,90),-1);cv2.circle(im,(int(cx-2*s),int(cy-2*s)),max(1,int(1.6*s)),(236,255,200),-1)
def thermo(v,x,y,k,L=150):
    """upright thermometer without numbers; k = how high"""
    cv2.line(v,(x,y),(x,y-L),INK,26);cv2.circle(v,(x,y+8),22,INK,-1);cv2.line(v,(x,y),(x,y-L),(214,230,240),21);cv2.circle(v,(x,y+8),19,(214,230,240),-1);cv2.line(v,(x,y),(x,y-L),(150,176,196),11);cv2.line(v,(x-7,y-4),(x-7,y-L),(255,255,255),2)
    c=(236,44,48);cv2.circle(v,(x,y+8),14,(150,14,30),-1);cv2.circle(v,(x-1,y+7),12,c,-1);cv2.circle(v,(x-5,y+3),4,(255,170,160),-1);cv2.line(v,(x,y),(x,int(y-L*k)),c,7);cv2.line(v,(x-2,y),(x-2,int(y-L*k)),(255,140,130),1)
    for i in range(1,9):cv2.line(v,(x+6,y-int(i*L/9.)),(x+11 if i%2 else x+14,y-int(i*L/9.)),(40,40,64),1)
def bagb(im,x,y,lv,t,name='BLOOD',pal='30040e 6a0c1c a01826 cc2c34 ea5a50 ffa890'):
    """a clear infusion bag; lv = how full"""
    h,w=im.shape[:2];yy,xx=np.mgrid[:h,:w].astype(np.float32);X1=(xx-x)/62;Y1=(yy-y)/92;d=np.abs(X1)**6+np.abs(Y1)**7;m=d<1;o=(np.abs((xx-x)/65)**6+np.abs((yy-y)/95)**7<1)&~m;im[o]=INK
    cv2.line(im,(int(x),0),(int(x),int(y-92)),INK,7);cv2.line(im,(int(x),0),(int(x),int(y-92)),(190,200,214),3)
    top=y-60+130*(1-lv)+2.5*np.sin(xx*.12+t*3);v=.62-.42*X1-.25*Y1-.5*np.clip(np.sqrt(d)-.6,0,1)+.05*np.sin(xx*.2+yy*.06);im[m]=rp(v*.6+.42,'6a7488 98a4b4 c0cad4 e2e8ee f8fbff')[m];f=m&(yy>top);im[f]=rp(v,pal)[f];im[m&(np.abs(yy-top)<1.6)]=(255,190,180);g=m&(np.abs(X1+.74+.04*Y1)<.05)&(np.abs(Y1)<.7);im[g]=(255,236,230)
    a,b,c,e=int(x-44),int(x+44),int(y-26),int(y+34);cv2.rectangle(im,(a-2,c-2),(b+2,e+2),INK,-1);cv2.rectangle(im,(a,c),(b,e),(244,238,222),-1);cv2.rectangle(im,(a,c),(b,c+9),(200,40,52),-1);txt(im,(int(x),(c+e)//2+5),name,VT(32),(30,20,40),'mm')
    for i in(-1,1):cv2.rectangle(im,(int(x+i*22-6),int(y+90)),(int(x+i*22+6),int(y+108)),INK,-1);cv2.rectangle(im,(int(x+i*22-4),int(y+90)),(int(x+i*22+4),int(y+106)),(200,210,220),-1)
def clock(v,x,y,r,k,done_=False):
    """one hour, filled by the sweep of the long hand"""
    cv2.circle(v,(x,y),r+5,INK,-1);cv2.circle(v,(x,y),r+3,(196,206,220),-1);cv2.circle(v,(x,y),r,(250,246,234),-1);c=(60,190,130) if done_ else (250,190,80);cv2.ellipse(v,(x,y),(r-3,r-3),-90,0,360*k,c,-1)
    for i in range(12):a=i*pi/6;cv2.line(v,(int(x+(r-2)*sin(a)),int(y-(r-2)*cos(a))),(int(x+(r-7)*sin(a)),int(y-(r-7)*cos(a))),(40,30,60),2 if i%3==0 else 1)
    a=2*pi*k;cv2.line(v,(x,y),(int(x+(r-8)*sin(a)),int(y-(r-8)*cos(a))),(200,30,50),3);cv2.line(v,(x,y),(int(x+r*.45*sin(a/12+5.2)),int(y-r*.45*cos(a/12+5.2))),(40,30,60),4);cv2.circle(v,(x,y),4,(40,30,60),-1)
def hud(v,t,pain,ox,q=1.):
    y=int(lp(-60,24,q))
    if y<0:return
    x,w=10,250;v[y+3:y+55,x+3:x+w+3]=(6,3,12);v[y-1:y+53,x-1:x+w+1]=INK;v[y:y+52,x:x+w]=(26,14,36);v[y+25:y+27,x+4:x+w-4]=(60,40,76)
    for j,(n,p,bad) in enumerate((('PAIN',pain,pain>.45),('OXYGEN TO BONE',ox,ox<.45))):
        yy=y+j*26;x0=74 if j==0 else 200;N=int((x+w-6-x0)//8);txt(v,(x+6,yy+13),n,VT(32),(255,130,116) if bad else (196,232,220),'lm')
        for i in range(N):on=p*N>i+.3;c=((90,200,110) if not bad else (236,64,60)) if on else (52,38,70);a=x0+i*8;v[yy+6:yy+21,a:a+6]=c;v[yy+6:yy+8,a:a+6]=tuple(min(255,int(z*1.25)) for z in c)
