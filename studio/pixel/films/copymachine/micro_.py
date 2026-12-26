"""the marrow, its cells, the bone surface, the tubules: everything drawn by hand on 300x520"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/copymachine']
from kit import *;from kit import _b
from functools import lru_cache
from scipy.spatial import cKDTree
D_='/home/claude/px/vid/copymachine/'
RT=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];RIM=RT(H,W);RV=RT(VH,VW)
N2,N5,N14,N30=[noise(H,W,s,i+3) for i,s in enumerate((2,5,14,30))]
BONE=hx('3a2430 6a4a44 9a7658 c8a678 e6cb9c f6e6c2 fffaec');MARP=hx('1c0412 340a1c 521226 741c30 96303c b64a4a d06e5e')
PUR=hx('1c0632 38105c 5a1e8c 7e34b8 a256d8 c484f0 e2b8ff fbeeff');NOR=hx('16203a 263a5c 3e5a82 5c80a6 82a6c4 aacadc d2e8f0 f6fdff')
INK=(20,3,14)
_b0=_b
@lru_cache(4000)
def _bs(r,pal,shp,line):
    n=int(r*2)+7;n+=1-n%2;c=n//2;a=np.zeros((n,n,3),np.uint8);a[:]=(255,0,254);M.blob(a,c,c,r,r,np.frombuffer(pal,np.uint8).reshape(shp),line);return a,~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==254))
def _b(im,x,y,r,pal,line):a,m=_bs(round(float(r)*2)/2,pal.tobytes(),pal.shape,tuple(line));stamp(im,a,m,x,y)
YC=dict(pur=(196,92,255),teal=(50,220,200),gold=(255,200,50),cor=(255,110,90),grn=(130,225,90),blu=(90,170,255),pnk=(255,140,200))
@lru_cache(200)
def ysp(col,s,rot):
    """one antibody: stem + two arms, paler light chains outside the arms"""
    n=int(s*3)+9;n+=1-n%2;c=n//2;k=4;im=np.zeros((n*k,n*k),np.uint8);R=lambda p:(lambda a:(np.array(p)@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])*s*k+c*k+k/2).round().astype(int))(math.radians(rot))
    im2=im.copy();L=lambda I,a,b,w:cv2.line(I,tuple(int(z) for z in R(a)),tuple(int(z) for z in R(b)),1,max(1,int(w*k)))
    w=max(1.6,s*.24);L(im,(0,.95),(0,0),w*1.25);L(im,(0,0),(-.62,-.75),w);L(im,(0,0),(.62,-.75),w);L(im2,(-.42,-.12),(-.90,-.70),w*.85);L(im2,(.42,-.12),(.90,-.70),w*.85)
    f=lambda I:cv2.resize(I*255,(n,n),interpolation=cv2.INTER_AREA)>110
    a,b=f(im),f(im2);m=a|b;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;r=np.zeros((n,n,3),np.uint8);cc=np.array(col);r[o]=INK;r[a]=cc;r[b]=np.minimum(255,cc*.45+145);yy,xx=np.mgrid[0:n,0:n];hl=a&~np.roll(a,1,1);r[hl]=np.minimum(255,cc*.6+100);return r,m|o
def stamp(im,a,m,x,y,al=1.):
    h,w=m.shape;x0,y0=int(round(x))-w//2,int(round(y))-h//2;a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    q=im[y0+b0:y0+b1,x0+a0:x0+a1];k=m[b0:b1,a0:a1]
    if al<1:k=k&(RT(*m.shape)[b0:b1,a0:a1]<al)
    q[k]=a[b0:b1,a0:a1][k]
def Y(im,x,y,col,s=6,rot=0,al=1.):a,m=ysp(YC[col],s,int(round(rot/15))*15%360);stamp(im,a,m,x,y,al)
def frag(im,x,y,rot=0,s=4,al=1.):
    """a piece of the protein: a free light chain"""
    a,m=_fr(s,int(round(rot/30))*30%360);stamp(im,a,m,x,y,al)
@lru_cache(60)
def _fr(s,rot):
    n=int(s*2.6)+7;c=n/2;k=4;I=np.zeros((n*k,n*k),np.uint8);a=math.radians(rot);d=np.array([math.cos(a),math.sin(a)])*s*.62*k;q=np.array([c,c])*k
    cv2.line(I,tuple((q-d).round().astype(int).tolist()),tuple((q+d).round().astype(int).tolist()),1,int(max(2,s*.62)*k));m=cv2.resize(I*255,(n,n),interpolation=cv2.INTER_AREA)>110;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;r=np.zeros((n,n,3),np.uint8);r[o]=INK;r[m]=(214,140,255);h=m&~np.roll(m,1,0);r[h]=(248,222,255);return r,m|o
@lru_cache(64)
def pcell(r,kind,seed):
    """plasma cell: egg shape, off-centre clock-face nucleus, pale zone beside it"""
    n=int(r*2.7)+7;n+=1-n%2;c=n//2;y,x=np.mgrid[0:n,0:n]-c;y=y.astype(float);x=x.astype(float);an=[-.35,.5,-.9,2.6,3.5,.1][seed%6];u=(x*math.cos(an)+y*math.sin(an))/(r*1.16);v=(-x*math.sin(an)+y*math.cos(an))/(r*.93);th=np.arctan2(v,u);d=np.hypot(u,v)*(1+.035*np.sin(3*th+seed)+.02*np.sin(5*th+seed*2));m=d<1
    g=noise(n,n,1.3,seed+20);P=PUR if kind=='pur' else NOR;L=(-x*.5-y*.75)/r;val=.44+.26*L+.20*np.sqrt(np.clip(1-d*d,0,1))+.06*g-.16*np.clip((d-.8)/.2,0,1)
    im=np.zeros((n,n,3),np.uint8);im[:]=ramp(np.clip(val,0,.99),P,.7);hof=np.hypot((u-.10)/.36,v/.42)<1;im[hof]=ramp(np.clip(val+.20,0,.99),P,.7)[hof]
    nu,nv=(u+.36)/.50,v/.60;nd=np.hypot(nu,nv);na=np.arctan2(nv,nu);nk=nd<1;NP=hx('12041e 260a38 401456 5e2476 804098 a868ba') if kind=='pur' else hx('100a24 201640 34265e 4e3c80 7058a2 9a84c4');cl_=.62-.45*((np.cos(na*8+seed)>.05)&(nd>.52)&(nd<.96))-.35*(nd<.20)+.12*L+.05*g
    im[nk]=ramp(np.clip(cl_,0,.99),NP,.6)[nk];e=(nd>=1)&(nd<1+1.5/(r*.5));im[e&m]=NP[0]
    o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=INK;hl=m&(d>.70)&(d<.84)&(L>.42)&(L<.72);im[hl&(RT(n,n)<.7)]=P[-1];return im,m|o
def cellp(im,x,y,r=20,kind='nor',seed=0,al=1.):a,m=pcell(int(round(r)),kind,seed);stamp(im,a,m,x,y,al)
def struts(paths,w0,seed=0):
    """bone beams: returns image layer, mask, depth"""
    best=np.full((H,W),-9.);v=np.zeros((H,W))
    for j,(P,w) in enumerate(paths):
        d,T=polyd(X_,Y_,bez(P,26));ww=w*(1+.10*np.sin(T*9+j)+.06*N14);k=1-d/ww;gy,gx=np.gradient(d);z=np.sqrt(np.clip(1-(d/ww)**2,0,1));l=.40+.30*(-(gx*.5+gy*.8))*(d/ww)+.24*z+.05*np.sin(d*1.5+N14*2)+.05*N2*.6;u=k>best;best[u]=k[u];v[u]=l[u]
    m=best>0;im=ramp(np.clip(v,0,.99),BONE,.8);r=np.random.default_rng(seed)
    ys,xs=np.nonzero(best>.35)
    for i in r.integers(0,len(ys),70):x,y=xs[i],ys[i];im[y,max(0,x-2):x+3]=(110,74,64);im[max(0,y-1):y+2,x]=(84,50,54)
    im[m&(best<.07)]=INK;return im,m,best
def marrow(paths,seed=1,fat=16):
    v=.34+.11*N14+.10*N5*.6+.07*N2*.5-.10*N30*.5;im=ramp(np.clip(v,0,.99),MARP,.9).astype(np.uint8);r=np.random.default_rng(seed)
    for _ in range(150):
        x,y=r.uniform(0,W),r.uniform(0,H);q=r.integers(3);pal=[hx('3a0a1c 641a30 8c2e42 b44c56 d8787a'),hx('2a1236 482058 6a387a 8e5a9a b488ba'),hx('4a0a10 7c1418 b02a26 d84c3c f48464')][q];_b(im,x,y,r.uniform(3,5.5),pal,INK)
    for _ in range(fat):
        x,y,R=r.uniform(0,W),r.uniform(0,H),r.uniform(11,19);d=np.hypot(X_-x,(Y_-y)*1.05);k=d<R;im[k]=ramp(np.clip(.52+.25*(-(X_-x)*.5-(Y_-y)*.7)/R+.10*(d/R)+.03*N5,0,.99),hx('8a5a3a b88450 dcb072 f2d49a fdecc4 fffaea'),.8)[k];im[(d>=R)&(d<R+1.5)]=(70,24,30)
    s,m,b=struts(paths,0,seed);sh=np.roll(np.roll(m,9,0),6,1);im[sh]=(im[sh]*.45).astype(np.uint8);im[m]=s[m];return im,m
def dim(im,k,c=(.7,.6,.9)):return np.clip(im*(1-k*(1-np.array(c)*.55)),0,255).astype(np.uint8)
def glow(im,x,y,r,col,k):
    d=np.exp(-((X_-x)**2+(Y_-y)**2)/(2*r*r))*k;q=d>RIM*.9+.04;im[q]=np.clip(im[q]*.55+np.array(col)*.5,0,255).astype(np.uint8)
# ------------------------------------------------------------ place A : inside the honeycomb
PA=[([(-20,120),(40,70),(120,58),(180,-20)],15),([(-20,330),(38,390),(58,470),(40,540)],17),([(320,360),(262,420),(180,470),(150,540)],16),([(320,150),(282,120),(270,60),(290,-20)],13)]
MA,MAm=marrow(PA,1,15)
# ------------------------------------------------------------ place B : the bone surface
def boneB(seed=4):
    v=.33+.11*N14+.10*N5*.6+.07*N2*.5-.10*N30*.5;im=ramp(np.clip(v,0,.99),MARP,.9).astype(np.uint8);r=np.random.default_rng(seed)
    for _ in range(90):x,y=r.uniform(0,W),r.uniform(0,300);_b(im,x,y,r.uniform(3,5),[hx('3a0a1c 641a30 8c2e42 b44c56 d8787a'),hx('4a0a10 7c1418 b02a26 d84c3c f48464')][r.integers(2)],INK)
    return im
MB=boneB()
SURF=296+6*np.sin(np.arange(W)*.035+1)+2*np.sin(np.arange(W)*.11)
_vb=.60+.10*np.sin((Y_-SURF[None])*.42+N14*1.3)+.05*N2*.6+.05*N14-.0011*(Y_-300);BB=ramp(np.clip(_vb,0,.99),BONE,.8);_r=np.random.default_rng(9)
for _ in range(90):
    _x,_y=_r.integers(4,W-4),_r.integers(312,H-3);BB[_y,_x-3:_x+4]=(110,74,64);BB[_y-1:_y+2,_x-1:_x+2]=(74,42,50)
def surf(k):
    """bone edge after the eater has worked its way across; k 0..1"""
    s=SURF.copy();x=np.arange(W);xe=lp(64,150,k);dep=62*ss(k,0,.5);a=np.clip((x-(-30))/30,0,1)*np.clip((xe+50-x)/26,0,1);return s+dep*a*a*(3-2*a)*(1+.10*np.sin(x*.25)*a)
def oclast(im,x,y,wake,t):
    """bone-eating cell: big, many nuclei, ruffled underside"""
    im0=im;y0,x0=int(y)-50,max(0,int(x)-66);S=(slice(y0,y0+90),slice(x0,x0+136));im=im[S];X_,Y_,N2,N5=[globals()[k][S] for k in('X_','Y_','N2','N5')]
    dx=X_-x;dy=Y_-y;br=1+.03*wake*math.sin(t*7);th=np.arctan2(dy,dx);R=1+.05*np.sin(th*5+t*2.2*wake)+.03*np.sin(th*9-t*1.7*wake);d=np.hypot(dx/(54*br),np.where(dy<0,dy/(40*br),dy/22))/R;m=d<1
    P=hx('3a1a10 6a2c14 a04a18 d0701e ee9834 fcc468 ffeab4') if wake>.5 else hx('2a1c24 443038 604850 7e646a 9c8488 bca8a8 dccccc');v=.44+.24*(-dx*.4-dy*.8)/46+.14*np.sqrt(np.clip(1-d*d,0,1))+.06*N2*.6+.05*N5;im[m]=ramp(np.clip(v,0,.99),P,.8)[m]
    ruf=m&(dy>8)&(np.sin(dx*.95+np.sin(t*9)*wake*1.2)>.1);im[ruf]=(im[ruf]*.62).astype(np.uint8);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=INK
    im=im0
    for i,(a,b) in enumerate(((-30,-6),(-12,-19),(9,-9),(28,-15),(-6,-1),(33,2))):_b(im,x+a,y+b+.8*math.sin(t*3+i)*wake,7.5,hx('1c0a20 36143a 562458 7c3e78 a86a9c') if wake>.5 else hx('1a1420 2c2434 40364a 584c62 74687e'),INK)
def oblast(im,x,y,on,t,i):
    """bone-building cell"""
    im0=im;y0,x0=int(y)-24,int(x)-20;S=(slice(y0,y0+48),slice(x0,x0+40));im=im[S];X_,Y_,N2=[globals()[k][S] for k in('X_','Y_','N2')]
    P=hx('062a30 0c4a50 147074 249a98 4cc4b8 96e8d6 e2fff4') if on else hx('22222c 34343e 4a4a54 62626c 7e7e88 9c9ca4 bcbcc2');w,h=15,17;dx=X_-x;dy=Y_-y-(math.sin(t*4+i) if on else 2);d=(np.abs(dx/w)**3.4+np.abs(dy/h)**3.4)**(1/3.4);m=d<1;v=.46+.22*(-dx*.4-dy*.7)/14+.08*N2*.6-.12*np.clip((d-.75)/.25,0,1)+.08;im[m]=ramp(np.clip(v,0,.99),P,.8)[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=INK;im=im0;_b(im,x+1,y-4+(math.sin(t*4+i) if on else 2),6,hx('0c1a3a 1a3060 2e4c86 4c70aa 7c9ccc') if on else hx('1c1c26 2c2c38 40404c 565662 70707c'),INK)
# ------------------------------------------------------------ vessel in the marrow
VC=lambda x:258+10*np.sin(x*.022+.6)
def vessel():
    im=MB.copy();c=VC(X_);d=np.abs(Y_-c);r=np.random.default_rng(8)
    k=d<52;im[k]=ramp(np.clip(.30+.10*N14+.18*(1-d/52)+.04*N2,0,.99),hx('1c0408 380810 5a0e18 7c1820 9c2a2c'),.9)[k];w=(d>=52)&(d<61);im[w]=ramp(np.clip(.55+.25*np.where(Y_<c,1,-1)*.5+.10*np.sin(X_*.24)+.05*N2,0,.99),hx('4a1226 7a2238 aa3c50 d46a6e f0a094 fdd6c4'),.8)[w];im[(np.abs(d-52)<1)|(np.abs(d-61.5)<1)]=INK
    for x in range(14,W,44):_b(im,x,VC(x)-57,4,hx('2a1040 4a2068 6e3c92 9a68ba'),INK);_b(im,x+20,VC(x+20)+57,4,hx('2a1040 4a2068 6e3c92 9a68ba'),INK)
    return im
VES=vessel();RBC=RB[0];_rr=np.random.default_rng(12);RC=[(_rr.uniform(0,W+40),_rr.uniform(-40,40),_rr.uniform(26,40),_rr.integers(8),_rr.uniform(0,9),i/30) for i in range(30)]
def redcells(im,t,dens,sp=1.,sc=2):
    for x0,dy,v,k,p,q in RC:
        if q>dens:continue
        x=(x0+v*sp*t)%(W+40)-20;y=VC(x)+dy*.92+2*math.sin(t*1.6+p);a=RBC[(k+int(t*1.3+p))%8];a=np.repeat(np.repeat(a,sc,0),sc,1) if sc>1 else a;stamp(im,a[...,:3],a[...,3]>0,x,y)
# ------------------------------------------------------------ kidney tubules, cut lengthways
TC=[lambda y:88+9*np.sin(y*.018+.3),lambda y:214+8*np.sin(y*.016+2.2)];LUM=25;WAL=50
def _tub():
    v=.30+.10*N14+.08*N5*.5+.05*N2*.5;im=ramp(np.clip(v,0,.99),hx('0a1626 10263a 183a50 245266 346c7c 4c8a94'),.9).astype(np.uint8);lum=np.zeros((H,W),np.int8);wal=lum.copy();r=np.random.default_rng(6)
    for x0,s in((151,1),(18,2),(286,3)):                                       # small vessels between the pipes
        c=x0+7*np.sin(Y_*.03+s);d=np.abs(X_-c);k=d<9;im[k]=ramp(np.clip(.6-.3*(X_-c)/9*.5+.05*N2,0,.99),hx('3a0610 6d0f1c a81e2a d63f3f f07a66'),.8)[k];im[(d>=9)&(d<10.6)]=INK
    for j,f in enumerate(TC):
        c=f(Y_);u=X_-c;d=np.abs(u);sd=(u>0).astype(int);cy=(Y_+13*sd+4*np.sin(d*.2))/27;i=np.floor(cy);fy=cy-i-.5;w=(d>=LUM)&(d<WAL);tone=((i*7+sd*3+j*5)%5)/5*.10
        v=.50+tone+.18*(-fy*1.3)+.10*np.where(u<0,(WAL-d)/25,(d-LUM)/25)-.22*(np.abs(fy)>.42)+.05*N2*.6;im[w]=ramp(np.clip(v,0,.99),hx('4a1a28 74303a 9e4c4c c26e60 de967e f2c0a4 fee6d2'),.8)[w];im[w&(np.abs(fy)>.455)]=(90,30,44)
        nd=np.hypot((d-38)/7.5,fy*27/7.5);k=w&(nd<1);im[k]=ramp(np.clip(.6-.25*fy*2+.1*N2,0,.99),hx('2a1040 48206a 6c3c94 9a68bc c8a0de'),.8)[k];im[w&(nd>=1)&(nd<1.2)]=(48,14,40);b=(d>=LUM)&(d<LUM+3);im[b]=np.where((np.floor(Y_)%2==0)[...,None],(255,226,190),(206,130,110))[b];im[(d>=WAL)&(d<WAL+2)]=INK;im[(d>=WAL+2)&(d<WAL+5)]=(196,170,206)
        lum[d<LUM]=j+1;wal[w]=j+1
    return im,lum,wal
TUB,TL,TW=_tub();PLG=[(322,66),(250,58)]                                         # y centre, half length
_cr=np.abs(noise(H,W,9,31))
def tubules(t,plug,cal=0.,sick=0.,flow=1.):
    """plug 0..1 how much has set in each pipe"""
    im=TUB.copy();YE=hx('5a3a0a 8a6414 b88e24 dcb63c f0d468 fbeca6')
    for j,(yc,hl) in enumerate(PLG):
        k=TL==j+1;c=TC[j](Y_);s=np.sin(Y_*.13-t*7*flow+N14*1.6+np.abs(X_-c)*.05);v=.50+.10*s+.16*(1-np.abs(X_-c)/LUM)+.04*N5;below=Y_>yc+hl*.6;v=v-.30*below*ss(plug,.35,.9)
        im[k]=ramp(np.clip(v,0,.99),YE,.9)[k];p=cl(plug*1.25-j*.18)
        if p>0:
            e=np.abs(Y_-yc)/(hl*p+1)+.05*N5;q=k&(e<1);z=np.sqrt(np.clip(1-((X_-c)/(LUM+2))**2,0,1));vv=.34+.22*z+.16*(-(X_-c)/LUM)*.6+.06*N5+.10*np.sin((Y_-yc)*.35+N14)-.30*(_cr<.07);im[q]=ramp(np.clip(vv,0,.99),PUR,.8)[q];o=k&(e>=1)&(e<1+2.2/(hl*p+1));im[o]=INK
    if sick>0:
        w=TW>0;g=(im[w]@np.array([.3,.59,.11]))[:,None]*np.array([.92,.88,1.02]);near=np.zeros((H,W))
        for j,(yc,hl) in enumerate(PLG):near=np.where(TW==j+1,np.clip(1.4-np.abs(Y_-yc)/(hl*1.5),0,1),near)
        a=(near[w]*sick*.75)[:,None];im[w]=(im[w]*(1-a)+g*.72*a).astype(np.uint8)
    return im
_fr0=np.random.default_rng(21);FRG=[(_fr0.integers(2),_fr0.uniform(-15,15),_fr0.uniform(0,1),_fr0.uniform(.8,1.3),_fr0.uniform(0,360)) for _ in range(34)]
def fragflow(im,t,plug,n=34,kind='frag'):
    for i,(j,dx,p,v,r) in enumerate(FRG[:n]):
        yc,hl=PLG[j];pp=cl(plug*1.25-j*.18);top=yc-hl*pp-5;y=-14+((p+t*.36*v)%1)*(top+30 if pp>.1 else H+30)
        if y>top and pp>.1:continue
        x=TC[j](y)+dx*(.9+.1*math.sin(t*3+i))
        if kind=='frag':frag(im,x,y,r+t*80*v,4.4)
        else:crystal(im,x,y,3+i%2)
def crystal(im,x,y,s=3):
    x,y=int(round(x)),int(round(y))
    if not(6<x<im.shape[1]-6 and 6<y<im.shape[0]-6):return
    q=np.array([(x,y-s-1),(x+s,y),(x,y+s+1),(x-s,y)],np.int32);cv2.fillPoly(im,[q],(190,244,255));cv2.polylines(im,[q],True,(14,40,66),1);im[y-1:y+1,x-1:x+1]=(255,255,255)
if __name__=='__main__':
    a=MA.copy()
    for i,(x,y) in enumerate(((90,160),(200,120),(150,250),(230,260),(80,300),(170,370))):cellp(a,x,y,25,'pur' if i==2 else 'nor',i);Y(a,x,y-44,['teal','gold','pur','cor','grn','blu'][i],12)
    b=MB.copy();s=surf(.7)[None];k=Y_>s;b[k]=BB[k];b[np.abs(Y_-s)<1.2]=INK;oclast(b,118,315,1,0);[oblast(b,196+i*32,275,i<2,0,i) for i in range(4)]
    c_=VES.copy();redcells(c_,1,1.);d=tubules(1,1.,sick=1.);fragflow(d,1.,1.)
    cv2.imwrite(D_+'t/mic.png',cv2.resize(np.concatenate([a,b,c_,d],1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
