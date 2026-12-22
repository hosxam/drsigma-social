"""stomach wall cut across: acid | mucus | lining with pits and glands | muscularis mucosae | submucosa | muscle ; and the ulcer eating down"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/pylori/assets_local/';X,Y=X_,Y_
r=np.random.default_rng(5);n1=noise(H,W,1.1,2);n2=noise(H,W,4,5);n3=noise(H,W,12,6)
SF=226+4*np.sin(X/29+.5)+2*np.sin(X/11)
lum=Y<SF;pits=[]
x=14.
while x<W+10:
    y0=226+4*math.sin(x/29+.5)+2*math.sin(x/11);dep=r.uniform(27,34);p=[(x,y0-6),(x+r.uniform(-2,2),y0+dep*.5),(x+r.uniform(-3,3),y0+dep)];d,u=polyd(X,Y,p);lum|=d<(3.4+4.4*np.clip(1-u*2.6,0,1)**1.3+.6*np.sin(u*3));pits.append(p[-1]);x+=36+r.uniform(-2,2)
def arcmap(mask):
    cs,_=cv2.findContours(mask.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((H,W));off=1.
    for q in cs:
        q=q[:,0];s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0].astype(float),2,mode='wrap'),gf(q[:,1].astype(float),2,mode='wrap')],1),axis=0).T))]
        for (a,b),z in zip(q,s):arc[b,a]=z+off
        off+=s[-1]+40
    d,ii=edt(~mask,return_indices=True);_,i2=edt(arc==0,return_indices=True);A=arc[i2[0],i2[1]];return d,A[ii[0],ii[1]]
d,A=arcmap(lum)
# lamina propria
im,_,_=cells(H,W,9,7,hx('3c1014 5e1e20 86342e ac5040 cc7458 e89c78'),(48,12,18),seed=3,jit=.46,nuc=(2.4,1.9,hx('341038 5c2a60 9060a0'),.55),tone=.07*n3)
# glands: coiled tubes under every pit
gl=np.zeros((H,W),bool)
for i,(x,y) in enumerate(pits):
    for s_ in(-1,1):
        P=bez([(x,y-2),(x+s_*9,y+14),(x+s_*(7+3*math.sin(i)),y+36),(x+s_*(10+2*math.cos(i*2)),y+54)],14);P[:,0]+=2.2*np.sin(np.arange(14)*.9+i);dd,_=polyd(X,Y,P);gl|=dd<1.1
gd,gA=arcmap(gl);k=(gd<8.6)&(d>13)
cw=6.4;ci=np.floor(gA/cw).astype(int);f=gA/cw-ci;rr=np.random.default_rng(8);nn=ci.max()+2;ty=rr.random(nn)<np.clip(.55,0,1);ton=rr.uniform(-.08,.08,nn)
gy,gx=np.gradient(gf(gd,1.));lt=-(gx*.5+gy*.8);v=.60+ton[ci]+.24*lt-.5*np.clip(np.abs(f-.5)*2-.5,0,1)**1.4+.05*n1-.02*gd
a=ramp(np.clip(v,0,.99),hx('5a1626 8e2c3c c04c50 e47c68 f8b08c ffdcb8'),.6);b=ramp(np.clip(v,0,.99),hx('2c1a4a 4a3070 704e98 9a78bc c4a6dc ecd8f6'),.6);im[k]=np.where(ty[ci][...,None],a,b)[k]
q=k&(((f-.5)/.30)**2+((gd-5.2)/1.9)**2<1);im[q]=(48,18,72);q=k&(f<.14);im[q]=(96,30,54);q=(gd<1.)&(d>13);im[q]=(250,206,190);q=(gd>=8.6)&(gd<9.9)&(d>13);im[q]=(48,8,24)
# surface lining: tall mucus cells
TH=13.;cw=6.6;ci=np.floor(A/cw).astype(int);f=A/cw-ci;nn=ci.max()+2;ton=rr.uniform(-.07,.07,nn);jd=rr.uniform(-1,1,nn);gy,gx=np.gradient(gf(d,1.));lt=-(gx*.5+gy*.8)
ep=(~lum)&(d<=TH);v=.60+ton[ci]+.26*lt-.022*d-.5*np.clip(np.abs(f-.5)*2-.55,0,1)**1.4+.05*n1;im[ep]=ramp(np.clip(v,0,.99),hx('6a1c1c 9c342a c8583c e88858 fab884 ffdcb0 fff2d8'),.6)[ep]
g=ep&(((f-.55)/.38)**2+((d-4.4)/4.0)**2<1);im[g]=ramp(np.clip(.95-.10*d-.3*(f-.3)+.1*lt,0,.99),hx('2c7c78 54b0a4 90dccc ccf8ea ffffff'),.6)[g]
nu=ep&(((f-.55)/.30)**2+((d-10.2-jd[ci]*.6)/2.0)**2<1);im[nu]=(70,20,62);nu=ep&(((f-.5)/.16)**2+((d-9.8-jd[ci]*.6)/1.1)**2<1);im[nu]=(150,80,140)
im[ep&(f<.13)]=(110,30,26);im[(~lum)&(d<1.2)]=(74,14,20);im[(~lum)&(d>TH)&(d<TH+1.5)]=(66,10,24)
# muscularis mucosae, submucosa, muscle
yy=Y+2.5*np.sin(X/23)+1.5*np.sin(X/9);k=yy>322;im[k]=ramp(np.clip(.46+.30*np.sin(yy*1.3+.6*np.sin(X/14))+.08*n1,0,.99),hx('3c0a12 6a161c 9c2e2c c84e42 e88064 fab890'),.7)[k]
sub=yy>336;v=.52+.16*np.sin(yy*.5+n2*1.7+np.sin(X/21)*2)+.08*n1+.05*n3;im[sub]=ramp(np.clip(v,0,.99),hx('6a3a26 966040 bc8a5c dab484 f0d6ac fcecd0'),.8)[sub]
for i in range(9):
    x0=16+i*35;y0=368+14*math.sin(i*2.1);R=6+(i%3)*2.;dd=np.hypot((X-x0)*.9,(Y-y0)*1.15);c=((50,6,14),(190,36,38),(248,116,94)) if i%2 else ((14,16,50),(66,80,158),(140,158,222));im[dd<R+2.4]=c[0];im[dd<R]=c[1];im[(dd<R*.7)&(X+Y<x0+y0)]=c[2]
mu=yy>404;a,_,_=cells(H,W,26,7,hx('30060c 560e16 842020 b03a30 d2604a ec9470'),(34,4,10),seed=9,warp=5*np.sin(X/40),jit=.4);im[mu]=a[mu]
for z in(322,336,404):im[np.abs(yy-z)<1]=(50,8,18)
o=dict(im=im,lum=lum,SF=SF.astype('f4'))
# mucus texture (full canvas) and acid loop
G=gf(np.random.default_rng(1).standard_normal((H,W)),(3,9),mode='wrap');G/=G.std();v=.50+.12*G+.10*np.sin(Y*.23+1.8*np.sin(X/34)+n3)+.03*n1
MU=ramp(np.clip(v,0,.99),hx('0c3c44 146068 22888a 48b4ac 86dccc c4f6e6'),.9);k=(np.random.default_rng(2).random((H,W))<.0022);k=cv2.dilate(k.astype(np.uint8),np.ones((2,2)))>0;MU[k]=(224,255,246);o['mu']=MU
AC=[]
for i in range(12):
    p=i/12*2*math.pi;v=.46+.10*np.sin(X/19+1.7*np.sin(Y/27+p)+p)+.09*np.sin(Y/13+1.4*np.sin(X/23-p)-p)+.04*n1-.0004*(Y-120);c=np.sin(X/14+2*np.sin(Y/18+p))*np.sin(Y/11+2*np.sin(X/21-p));v+=.20*(c>.90);AC.append(ramp(np.clip(v,0,.99),hx('1c3004 345408 588410 88b81c bce43c e8fc88 fbffd8'),.9))
o['ac']=AC
# the ulcer: 20 stages
ST=[];CX=152.
for j in range(20):
    q=j/19;w=16+50*q**.7;dep=118*q**1.15;pf=np.exp(-np.abs((X-CX)/w)**(2.2+2.4*q))*dep;edge=1.8*np.sin(X/4.7+j*.0)+2.2*n2*.6+1.2*n1*.4;flo=SF-2+pf+edge*np.clip(pf/14,0,1);gone=(Y<flo)&(pf>1.5)
    z=im.copy();solid=~(lum|gone);D=edt(~gone) if gone.any() else np.full((H,W),99.);near=solid
    big=min(1,q*2.4);b1=1.5+8*big;b2=b1+4+9*big;b3=b2+26*big
    k=near&(D<b3)&(D>=b2)&(BM<1.1*(1-(D-b2)/(b3-b2+.1)));z[k]=np.clip(z[k]*.42+np.array([226,40,30])*.58,0,255).astype(np.uint8)
    v=.62+.2*n1*.5+.12*n2-.30*(D-b1)/(b2-b1);k=near&(D>=b1)&(D<b2);z[k]=ramp(np.clip(v,0,.99),hx('4a060c 7c0f14 b0221e dc4430 f67a50 ffb080'),.7)[k]
    v=.74+.12*n1*.6+.14*n2*.7-.25*D/b1;k=near&(D<b1);z[k]=ramp(np.clip(v,0,.99),hx('6a5426 9c8444 c8b46c e8d89c f8f0cc ffffee'),.7)[k]
    k=near&((np.abs(D-b1)<.9)|(D<1.3));z[k]=(92,40,22)
    ST.append((z,(lum|gone)))
o['st']=ST;pickle.dump(o,open(OUT+'wall.pkl','wb'))
def comp(z,op,mt):
    a=AC[3].copy();k=(Y>mt)&op;a[k]=MU[k];a[~op]=z[~op];return a
cv2.imwrite('/tmp/py/wall.png',cv2.resize(np.concatenate([comp(im,lum,120),comp(*ST[8],205),comp(*ST[19],222)],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
