"""a small islet inside the pancreas ; one beta cell with a button on top, a gate below and a small blood vessel under it"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
HERE='/home/claude/px/vid/mondaytablet/';X,Y=X_,Y_
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
AP=hx('3a1420 6a2a30 9a4a42 c87258 e49874 f4ba92 fcd8b4 ffeed8');AC=hx('1c0c08 34180c 4e2812 6c3c1a 8a5226 a86c36 c48c50');NU=((44,18,70),(96,58,150),(150,112,206))
CAPP=hx('1a0410 34081a 560e24 7a1a2e 9a2c3a')
# ---------- islet, seen in the tissue
wob=8*np.sin(np.arctan2(Y-250,X-150)*5+1)+6*np.sin(np.arctan2(Y-250,X-150)*3);D=np.hypot(X-150,(Y-250)*.92)-124-wob;IN=D<0
a,_,_=cells(H,W,25,24,AP,(66,20,34),seed=4,nuc=(6.2,6.2,NU,1.),jit=.36,lw=1.1);b,_,_=cells(H,W,15,14,AC,(18,6,6),seed=9,nuc=(3.4,3.4,((40,14,40),(78,40,96),(110,70,130)),.8),jit=.4)
r=np.random.default_rng(3);im=b.copy();cl_=np.stack([r.uniform(-10,310,90),r.uniform(-10,530,90)],1);d=np.sort(np.stack([np.hypot(X-x,Y-y) for x,y in cl_]),0);g=(d[1]-d[0])<2.6;im[g]=(20,7,10)       # acini: packets of digestive cells
lum=d[0]<3;im[lum]=(232,196,120);im=(im*np.clip(.80+.38*np.clip(D/60,0,1)*0+.12*noise(H,W,20,3),.4,1)[...,None]).astype(np.uint8);im[IN]=a[IN]
CAPS=[bez([(-10,150),(60,190),(90,120),(150,180),(190,260),(250,250),(310,330)],60),bez([(-20,470),(60,350),(60,260),(130,300),(180,330),(230,350),(310,420)],60),bez([(150,180),(200,150),(230,110),(310,80)],40)]
for P in CAPS:
    q,_=polyd(X,Y,P);im[q<9.5]=(48,8,20);k=q<8;im[k]=(236,150,132);k=q<6.4;im[k]=ramp(np.clip(.6-.07*q+.05*noise(H,W,2,5),0,.99),CAPP,.8)[k]
rim=np.abs(D)<1.6;im[rim]=(36,10,20);k=(D>1.6)&(D<5);im[k]=(214,160,130);k=(D>5)&(D<6.4);im[k]=(30,8,12)
lt=np.clip(1.08-.0011*(X-150)-.0009*(Y-250),.8,1.2)[...,None];im=np.clip(im*lt,0,255).astype(np.uint8);im=np.where((IN|(D<6.4))[...,None],im,(im*np.array([.80,.72,.80])).astype(np.uint8))
o=dict(islet=im,caps=CAPS,isin=IN)
# ---------- one beta cell
bg=ramp(np.clip(.34+.10*noise(H,W,8,4,2.7)+.05*noise(H,W,3,5),0,.99),hx('0a0a22 141236 201c4c 2e2a64 403c80 58549c'),.9).astype(np.uint8)
for i in range(16):
    y0=r.uniform(20,140);P=bez([(-10,y0),(80,y0+r.uniform(-40,40)),(200,y0+r.uniform(-40,40)),(310,y0+r.uniform(-30,30))],30);q=[P.astype(np.int32)];cv2.polylines(bg,q,False,(20,18,52),3);cv2.polylines(bg,q,False,(92,84,150),1)
im=bg
def shape(cx,cy,rx,ry,p=3.2,s=0):
    an=np.arctan2(Y-cy,X-cx);u=(np.abs((X-cx)/rx)**p+np.abs((Y-cy)/ry)**p)**(1/p);return (u-1)*min(rx,ry)-2.2*np.sin(an*7+s)-1.4*np.sin(an*11+2*s)
def body(im,S,pal,dim=1.,seed=0):
    k=S<0;gy,gx=np.gradient(gf(np.minimum(-S,34),3));n1=noise(H,W,5,seed);n2=noise(H,W,1.3,seed+1);hh=gf(np.random.default_rng(seed+2).standard_normal((H,W)),(2,7));hh/=hh.std()
    v=.50+.26*(gx*.6+gy*.9)*-1*-1*0+.22*(gx*.6+gy*.85)+.06*n1+.035*n2+.05*np.sin(hh*2.4);im[(S<3.4)&~k]=(24,8,24);k2=(S<2)&(S>=0);im[k2]=(250,206,164);im[k]=ramp(np.clip(v*dim,0,.99),pal,.8)[k];k=(S<0)&(S>-1.4);im[k]=(126,44,50);k=(S<-1.4)&(S>-3.6);im[k]=(255,226,186)
    k=(S<-3.6)&(S>-4.8);im[k]=(150,62,60)
def mito(im,x,y,a,L=13,R=6):
    c,s=math.cos(a),math.sin(a);u=(X-x)*c+(Y-y)*s;v=-(X-x)*s+(Y-y)*c;d=np.hypot(np.maximum(np.abs(u)-L,0),v);im[d<R+1.5]=(70,18,30);k=d<R;im[k]=ramp(np.clip(.72-.05*(v+R)-.10*(np.abs(np.sin(u*.62+.5*np.sin(v)))<.35),0,.99),hx('7a2030 b03c3c dc6a50 f49a70 ffcca0'),.7)[k]
def nucl(im,x,y,rx,ry):
    d=np.hypot((X-x)/rx,(Y-y)/ry);im[d<1.08]=(30,10,48);k=d<1;v=.66-.24*((X-x)/rx*.6+(Y-y)/ry*.8)+.10*noise(H,W,2.2,8)-.12*d;im[k]=ramp(np.clip(v,0,.99),hx('2e1654 482676 663c9c 8a5cc0 b08ae0 dcc4fa'),.8)[k];k=np.hypot(X-x-5,Y-y-2)<rx*.26;im[k]=(58,24,92);im[(np.abs(d-.93)<.03)&(np.sin(np.arctan2(Y-y,X-x)*22)>.4)]=(230,206,255)
DIM=(AP*np.array([.66,.60,.78])).astype(np.uint8)
for cx,sd in((-86,3),(386,5)):body(im,shape(cx,224,108,64,3.4,sd),DIM,.95,sd);nucl(im,cx+(62 if cx<0 else -62),226,19,20)
S=shape(150,222,112,65,3.4,1);body(im,S,AP,1.,11);nucl(im,84,226,25,26)
for x,y,a in((206,184,.5),(236,228,1.4),(112,272,.15),(214,268,-.35),(62,186,-.7)):mito(im,x,y,a)
for i in range(26):                                # folded membrane beside the nucleus
    a=-1.1+i*.085
for j in range(3):
    P=np.array([(84+(35+j*6)*math.cos(a),226+(36+j*6)*math.sin(a)) for a in np.linspace(-1.0,.95,30)]);q=[P.astype(np.int32)];cv2.polylines(im,q,False,(120,40,60),4);cv2.polylines(im,q,False,(250,196,170),1)
# small vessel below, thin wall of flat cells
V0,V1=304,360;wv=3*np.sin(X*.045+1);T0,T1=Y-(V0+wv),(V1+wv)-Y;L=(T0>0)&(T1>0);im[(T0>-9)&(T1>-9)]=(30,6,20)
k=L;im[k]=ramp(np.clip(.36+.30*np.sin(np.pi*np.clip(T0/60,0,1))+.06*noise(H,W,2,6,4.5),0,.99),hx('24040f 430a1a 6a1426 902432 b23c40'),.9)[k]
for T in(T0,T1):
    k=(T<=0)&(T>-7);im[k]=ramp(np.clip(.62+.10*np.sin(X*.10)+.07*T*(1 if T is T0 else -.6),0,.99),hx('7a1e34 a83c48 d06058 ee9078 fcc4a4'),.8)[k];im[(T<=0)&(T>-7)&(np.abs((X+20)%74-37)<.9)]=(60,10,26)
    for x in range(17,320,74):y=(V0-3.5 if T is T0 else V1+3.5)+3*math.sin(x*.045+1);cv2.ellipse(im,(x,int(y)),(11,3),0,0,360,(52,20,84),-1);cv2.ellipse(im,(x-1,int(y)-1),(8,1),0,0,360,(136,96,190),-1)
b2,_,_=cells(H,W,58,44,DIM,(40,12,30),seed=12,nuc=(12,12,NU,1.),jit=.3,lw=1.8);k=T1<-8;im[k]=(b2[k]*.72).astype(np.uint8)
o.update(cell=im,S=S.astype('f4'),lum=L);pickle.dump(o,open(HERE+'a/islet.pkl','wb'));cv2.imwrite(HERE+'t/i.png',cv2.resize(np.concatenate([o['islet'],o['cell']],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
