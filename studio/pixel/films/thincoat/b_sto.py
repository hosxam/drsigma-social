"""front view of a stomach cut open (its front wall removed). Image left = patient's right."""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/thincoat/a/';X,Y=X_,Y_
def vtube(pts,rs):
    pts=np.array(pts,float);n=len(pts);t=np.arange(n);from_=np.linspace(0,n-1,90)
    from scipy.interpolate import CubicSpline
    P=CubicSpline(t,pts)(from_);R=np.maximum(3,CubicSpline(t,np.array(rs,float))(from_));b=np.full((H,W),1e9);U=np.zeros((H,W))
    for i,(p,r) in enumerate(zip(P,R)):
        d=np.hypot(X-p[0],Y-p[1])-r;k=d<b;b[k]=d[k];U[k]=i/89
    return b,U,P,R
smin=lambda a,b,k:-k*np.log(np.exp(-np.clip(a/k,-40,40))+np.exp(-np.clip(b/k,-40,40)))
body,U,P,R=vtube([(196,96),(206,140),(206,190),(186,240),(142,272),(94,268),(62,246),(44,232)],[48,60,64,60,46,32,19,8])
duo,_,_,_=vtube([(44,232),(26,224),(8,246),(2,286),(6,330)],[7,19,19,17,17])
eso,_,_,_=vtube([(118,-40),(120,20),(128,66),(152,104)],[13,13,13,15])
S=smin(smin(body,eso,5),duo,3);lum=S<0
TH=17+4*np.exp(-((X-46)**2+(Y-232)**2)/(2*20**2))
E=edt(~lum);solid=(~lum)&(E<TH)
o={}
im=bgd('140a24 1e1236 2c1c4c 3c2a64 523c80',4,(160,190,150))
# neighbours, dim: liver above left, spleen edge right, omentum texture
lv=np.hypot((X-30)/120,(Y-70)/92)+.05*noise(H,W,30,3);k=lv<1;im[k]=ramp(np.clip(.30-.30*(lv-.4)+.16*np.clip((130-X-Y*.6)/160,-1,1)+.03*noise(H,W,2,5),0,.99),hx('12080a 261014 3e1a1c 5a2826 7a3c32 9c5a46'),.8)[k];im[np.abs(lv-1)<.012]=(6,3,6)
cl_=bez([(-30,392),(70,352),(200,402),(330,330)],40);dd,uu=polyd(X,Y,cl_);rad=25+3.5*np.sin(uu*62);k=dd<rad;q=dd/rad;v=.34+.30*np.sqrt(np.clip(1-q*q,0,1))*np.clip(.6-(Y-np.interp(X,cl_[:,0],cl_[:,1]))/rad*.7,0,1.4)-.12*(np.sin(uu*62)<-.75)+.03*noise(H,W,1.6,5)
b=Y>np.interp(X,cl_[:,0],cl_[:,1]);im[b]=ramp(np.clip(.26+.05*noise(H,W,9,8)+.03*noise(H,W,1.5,4)-.0007*(Y-380),0,.99),hx('0a0a08 1a180c 2e2a14 46401e 645a2c'),.9)[b]
im[k]=ramp(np.clip(v,0,.99),hx('0e0608 241012 3c1c1c 5a2e2a 7c463c 9a6250'),.8)[k];im[(dd>=rad)&(dd<rad+1.4)]=(6,3,6)
sh=np.roll(np.roll(E<TH,8,0),5,1);im[sh]=(im[sh]*.42).astype(np.uint8)
# --- the back wall with its folds
flow=np.where(np.isfinite(U),U,0);c=np.stack([np.interp(U,np.linspace(0,1,90),P[:,0]),np.interp(U,np.linspace(0,1,90),P[:,1])]);tg=np.gradient(P,axis=0);tx=np.interp(U,np.linspace(0,1,90),tg[:,0]);ty=np.interp(U,np.linspace(0,1,90),tg[:,1]);nn=np.hypot(tx,ty);lat=((X-c[0])*(-ty)+(Y-c[1])*tx)/nn;rr=np.interp(U,np.linspace(0,1,90),R);lat=lat/rr
warp=noise(H,W,17,11)*.62+.5*np.sin(U*17)+.16*noise(H,W,6,3);ph=lat*7.4*np.clip(rr/50,.45,1.1)+warp*1.5
hgt=np.abs(np.sin(ph))**.55*6+1.0*noise(H,W,2.4,7)*.6
dome=np.sqrt(np.clip(1-np.clip(lat,-1,1)**2,0,1));gy,gx=np.gradient(gf(hgt,.8));v=.44+.17*(gx*.8+gy*1.0)*-1+.17*(np.abs(np.sin(ph))**.6-.6)-.34*np.clip(1-(-S)/26,0,1)+.05*noise(H,W,1.3,2)+.10*np.exp(-((X-180)**2+(Y-130)**2)/(2*70**2))
RP=hx('2c0620 520e38 801e50 ac366a cc5682 e47e9e f6acbc ffdce0');back=ramp(np.clip(v,0,.99),RP,.8);im[lum]=back[lum]
sp=(gx+gy<-1.35)&lum&(np.random.default_rng(3).random((H,W))<.34);im[sp]=(255,236,210)
# --- cut edge, layered
cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((H,W));
for q in cs:
    q=q[:,0];s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0].astype(float),2,mode='wrap'),gf(q[:,1].astype(float),2,mode='wrap')],1),axis=0).T))]
    for (x,y),z in zip(q,s):arc[y,x]=z+1
_,ii=edt(arc==0,return_indices=True);A=arc[ii[0],ii[1]];gyy,gxx=np.gradient(gf(S,3));g=np.hypot(gxx,gyy)+1e-6;lt=-(gxx*.55+gyy*.83)/g;f=E/TH
v=np.where(f<.42,.66+.13*np.sin(A*1.15)-.25*f,np.where(f<.56,.80+.08*noise(H,W,1.4,3),.40+.20*np.sin(A*.55+E*1.4+noise(H,W,3,8))))+.20*lt
k=solid&(f<.42);im[k]=ramp(np.clip(v,0,.99),hx('5a1420 8c2a30 c04e46 e47e62 f8ae8a ffd8b8 fff4e4'),.7)[k]
k=solid&(f>=.42)&(f<.56);im[k]=ramp(np.clip(v,0,.99),hx('7a4a3c b07c62 d8a888 f0ccac fce8d0'),.7)[k]
k=solid&(f>=.56);im[k]=ramp(np.clip(v,0,.99),hx('34060e 5a0e18 861e24 b03834 cc5c4c e68c74'),.7)[k]
for z in(.42,.56):im[solid&(np.abs(f-z)<.035)]=(84,20,28)
k=solid&(f>.93);im[k]=(255,214,190);im[(~lum)&(E>=TH)&(E<TH+1.6)]=(12,3,8);im[(~lum)&(E<1.3)]=(40,6,12)
k=lum&(edt(lum)<2.2);im[k]=(66,16,20)
o['im']=im;o['lum']=lum;o['din']=edt(lum).astype('f2');o['S']=S.astype('f2')
# ---- a crater close view uses its own bake ; ---- pool loop: 12 frames of tint indices
pickle.dump(o,open(OUT+'sto.pkl','wb'));cv2.imwrite('/home/claude/px/vid/thincoat/t/sto.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
