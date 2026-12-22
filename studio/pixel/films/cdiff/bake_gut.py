import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/cdiff/assets_local/'
X,Y=X_,Y_
sm=lambda a,b,k:np.log(np.exp(np.clip(a/k,-60,60))+np.exp(np.clip(b/k,-60,60)))*k
floor_=Y-(304+5*np.sin(X/31+.6)+2.5*np.sin(X/13))
right=X-(266+9*np.sin(Y/26)-34*np.exp(-((Y-176)/34)**2))
top=(66+6*np.sin(X/27+2))-Y
left=(10+16*np.exp(-((Y-150)/40)**2))-X
S0=sm(sm(floor_,right,5),sm(top,left,5),5)   # >0 solid
base=S0<0
D0=edt(~base)
cs,_=cv2.findContours(base.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=len)[:,0].astype(float)
n=len(c);cs_=np.stack([gf(c[:,0],9,mode='wrap'),gf(c[:,1],9,mode='wrap')],1);tg=np.roll(cs_,-4,0)-np.roll(cs_,4,0);L=np.r_[0,np.cumsum(np.hypot(*np.diff(cs_,axis=0).T))]
lum=base.copy();CR=[]
gx=gf(S0,6,order=(0,1));gy=gf(S0,6,order=(1,0))
r=np.random.default_rng(4);s=20.
while s<L[-1]-24:
    i=int(np.searchsorted(L,s));x,y=c[i];ix,iy=int(np.clip(x,0,W-1)),int(np.clip(y,0,H-1));g=np.array([gx[iy,ix],gy[iy,ix]]);g/=np.hypot(*g)+1e-9
    if max(abs(g))<.80:s+=6;continue
    g=np.array([np.sign(g[0]) if abs(g[0])>.8 else g[0]*.25,np.sign(g[1]) if abs(g[1])>.8 else g[1]*.25])
    if CR and np.hypot(CR[-1][0]-x,CR[-1][1]-y)<36:s+=5;continue
    if 3<x<W-3:
        dep=r.uniform(56,70);p=np.array([x,y]);pts=[p-g*6,p+g*dep*.5+np.array([-g[1],g[0]])*r.uniform(-3,3),p+g*dep];d,u=polyd(X,Y,pts);lum|=d<(2.6+1.6*u+3.4*np.clip(1-u*5,0,1));CR.append((x,y,g[0],g[1],dep))
    s+=43+r.uniform(-2,3)
d,ind=edt(~lum,return_indices=True)
cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
arc=np.zeros((H,W));own=np.zeros((H,W),int)
off=0
for q in cs:
    q=q[:,0].astype(float);a=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0],2,mode='wrap'),gf(q[:,1],2,mode='wrap')],1),axis=0).T))]
    for (x,y),v in zip(q.astype(int),a):arc[y,x]=v+off
    off+=a[-1]+50
# lumen pixel nearest: map to arc by nearest contour pixel
m=arc>0;_,i2=edt(~m,return_indices=True);A=arc[i2[0],i2[1]];A=A[ind[0],ind[1]]
def wall(sick):
    TH=14.;cw=7.6;k=np.floor(A/cw).astype(int);f=A/cw-k;rr=np.random.default_rng(7);nn=k.max()+2;gob=rr.random(nn)<.42;ton=rr.uniform(-.08,.08,nn);jd=rr.uniform(-1.3,1.3,nn);gone=(rr.random(nn)<.26) if sick else np.zeros(nn,bool)
    gyy,gxx=np.gradient(gf(d,1.));lt=-(gxx*.5+gyy*.8)   # surface facing up-left is lit
    # lamina propria
    lam,_,_=cells(H,W,10,7,hx('2a0a22 461334 662048 8c3258 b04c68 cc6e7c') if not sick else hx('30060e 580c18 861a22 b42e2e d6503c f08058'),(34,6,22) if not sick else (40,4,8),seed=3,jit=.46,nuc=(2.6,2.,hx('1c0a3a 3a1c64 6a48a0') if not sick else hx('2a0a30 5a2a58 a07098'),.6),tone=.10*noise(H,W,14,3)-.0012*np.clip(D0-20,0,200))
    im=lam
    # muscularis mucosae + submucosa
    q=D0+3*np.sin(X/19)+2*np.sin(X/7+Y/11);mm=(q>84);mp=hx('3a0c22 641c34 94364a c05a62 e08a80 f6bca4') if not sick else hx('3a0810 701420 a83030 d05844 ee8a66 fcc09a')
    im[mm]=ramp(np.clip(.42+.32*np.sin(q*1.25)+.1*noise(H,W,1.6,5,4),0,.99),mp,.7)[mm]
    sb=q>104;im[sb]=ramp(np.clip(.34+.10*noise(H,W,1.6,8,4)+.16*np.sin(q*.55+noise(H,W,8,2)*1.6)+.06*noise(H,W,9,3),0,.99),hx('200a24 3a1638 5a2850 7e4068 a86484 cc92a0') if not sick else hx('2a0818 501228 7c2438 a84450 cc7070 e8a490'),.8)[sb]
    e=(np.abs(q-84)<1.2)|(np.abs(q-104)<1.2);im[e]=(30,6,20)
    # capillaries in lamina propria : loops between crypts
    for x,y,gx_,gy_,dep in CR:
        nx,ny=-gy_,gx_;ox,oy=x+nx*21.5,y+ny*21.5;P=[(ox+gx_*80,oy+gy_*80),(ox+gx_*48+nx*3,oy+gy_*48+ny*3),(ox+gx_*21,oy+gy_*21)];dd,_=polyd(X,Y,P);rad=2.6 if not sick else 3.8;kk=(dd<rad+1.2)&(d>TH+1);im[kk]=(40,4,14);kk=(dd<rad)&(d>TH+1);im[kk]=ramp(np.clip(.75-dd/rad*.5+.18*noise(H,W,1.5,4),0,.99),hx('6a0c18 a81c28 dc3c3c ff7a68'),.6)[kk]
    # epithelium
    ep=(~lum)&(d<=TH+jd[k]*.4);pal=hx('5c1a36 8c3050 b84e68 dc7a84 f4a8a0 ffd4c0 fff0e0') if not sick else hx('4c0e1a 7e1c26 b03632 d45c46 ec8c66 f8b88c ffe0ba')
    v=.62+ton[k]+.26*lt-.030*d-.55*np.clip(np.abs(f-.5)*2-.55,0,1)**1.4+.05*noise(H,W,1,6);im[ep]=ramp(np.clip(v,0,.99),pal,.6)[ep]
    seam=ep&((f<.13));im[seam]=(92,24,50) if not sick else (90,14,18)
    # goblet vacuoles (mucus) and nuclei
    g=ep&gob[k]&(((f-.55)/.36)**2+((d-5.2)/4.1)**2<1);gp=hx('3c7c9c 62acc4 98d8e0 d2f6f2 ffffff') if not sick else hx('7c6a5c a8947c ccb898 e6d8b8 fff6dc');im[g]=ramp(np.clip(.95-.09*d-.3*(f-.3)+.1*lt,0,.99),gp,.6)[g]
    u=((f-.55)/.30)**2+((d-10.6-jd[k])/2.6)**2;nu=ep&(u<1);im[nu]=(44,20,86) if not sick else (66,18,60);nu=ep&(u<.45);im[nu]=(104,70,168) if not sick else (140,64,120)
    b=(~lum)&(d<2.1);im[b]=np.where((np.floor(A/1.5).astype(int)%2==0)[...,None],np.array([255,236,214]),np.array([240,176,168]))[b] if not sick else np.where((np.floor(A/2).astype(int)%2==0)[...,None],np.array([250,190,150]),np.array([214,110,90]))[b]
    b=(~lum)&(d<=TH+2)&(d>TH+.6);im[b]=(52,8,36) if not sick else (56,6,10)
    if sick:
        z=ep&gone[k]&(d<TH);im[z]=ramp(np.clip(.25+.2*noise(H,W,1.5,9),0,.99),hx('3a0408 6a0c12 a01c1c d03c2c'),.7)[z];z=ep&gone[k]&(d<1.5);im[z]=(255,120,90)
        # neutrophils streaming up through the lamina propria
        for i in range(150):
            x,y=int(rr.uniform(4,W-4)),int(rr.uniform(20,H-10))
            if d[y,x]>TH+3 and D0[y,x]<82:
                M.blob(im,x,y,3.4,3.4,hx('8a7a5a c8b88c f0e6c0 fffbe6'),(60,20,20));im[y:y+2,x-1:x+1]=(96,60,130);im[y-1,x+1]=(96,60,130)
    im[(~lum)&(d<1.1)]=(60,10,34) if not sick else (70,6,10)
    return im
# lumen backdrop: far wall with folds (haustra) in dim light
def back(pal,seed=5):
    v=.40+.05*noise(H,W,20,seed)
    for y0,am,ph in((104,16,.4),(176,20,2.0),(254,18,3.4)):
        yy=Y-(y0+am*np.sin(X/70+ph));v+=.26*np.exp(-np.clip(-yy,0,99)/9)*(yy<0)-.24*np.exp(-np.clip(yy,0,99)/17)*(yy>=0)
    v-=.30*np.clip(1-edt(lum&base)/30,0,1);v+=.12*np.exp(-((X-105)**2+(Y-165)**2)/(2*75**2));v+=.035*noise(H,W,2,8)
    return ramp(np.clip(v,0,.99),hx(pal),.9)
o=dict(wall=wall(False),sick=wall(True),lum=lum,base=base,D0=D0.astype('f2'),d=d.astype('f2'),CR=CR,din=edt(base).astype('f2'),back=back('0b0716 160d26 241638 36224c 4c3060 664074'),backsick=back('140610 260a16 40101e 5e1a26 802a2e a2423a'),backclean=back('07101c 0c1a2c 14283e 1e3a52 2c5068 406a80'))
pickle.dump(o,open(OUT+'gut.pkl','wb'))
a=[]
for w,b in((o['wall'],o['back']),(o['sick'],o['backsick']),(o['wall'],o['backclean'])):i=w.copy();i[lum]=b[lum];a.append(i)
cv2.imwrite('/tmp/cd/gut.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
