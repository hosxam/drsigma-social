"""lining of the upper gut, cut open: villi with their own capillary loop and a nerve running up to the brain"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/buffetclock/a/';X,Y=X_,Y_
r=np.random.default_rng(3);V=[]
xs=[-14,58,133,207,282];hs=[214,178,204,172,206]
solid=Y>(352+4*np.sin(X/23))
for x,h in zip(xs,hs):
    top=h;bend=r.uniform(-9,9);P=bez([(x,372),(x+bend*.4,320),(x+bend,262),(x+bend*1.5,top)],22);d,u=polyd(X,Y,P);R=26-3.0*u+1.4*np.sin(u*17+x);solid|=d<R;V.append((x,h,P))
S=gf(solid.astype(float),1.6)>.5;lum=~S
d,ind=edt(S,return_indices=True)
cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((H,W));off=0
for q in cs:
    q=q[:,0].astype(float);a=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0],2,mode='wrap'),gf(q[:,1],2,mode='wrap')],1),axis=0).T))]
    for (x,y),v in zip(q.astype(int),a):arc[y,x]=v+off
    off+=a[-1]+50
_,i2=edt(~(arc>0),return_indices=True);A=arc[i2[0],i2[1]];A=A[ind[0],ind[1]]
TH=12.;cw=7.4;k=np.floor(A/cw).astype(int);f=A/cw-k;rr=np.random.default_rng(7);nn=k.max()+2;gob=rr.random(nn)<.13;ton=rr.uniform(-.08,.08,nn);jd=rr.uniform(-.8,.8,nn);gyy,gxx=np.gradient(gf(d,1.));lt=-(gxx*.5+gyy*.8)
lam,_,_=cells(H,W,9,6,hx('3a0c1e 5e1a2e 8a3040 b44c50 d87064 f29a80'),(48,8,20),seed=3,jit=.46,nuc=(2.2,2.,hx('2a0c3a 4c1e64 8050a0'),.6),tone=.10*noise(H,W,14,3)-.0016*np.clip(Y-352,0,200));im=lam
q=Y+3*np.sin(X/19)+2*np.sin(X/7+Y/11)-404;mm=q>0;im[mm]=ramp(np.clip(.42+.32*np.sin(q*.75)+.1*noise(H,W,1.6,5,4),0,.99),hx('3a0c22 641c34 94364a c05a62 e08a80 f6bca4'),.7)[mm]
q2=q-46;sb=q2>0;im[sb]=ramp(np.clip(.34+.10*noise(H,W,1.6,8,4)+.16*np.sin(q2*.35+noise(H,W,8,2)*1.6),0,.99),hx('200a24 3a1638 5a2850 7e4068 a86484 cc92a0'),.8)[sb]
for e in((np.abs(q)<1.2),(np.abs(q2)<1.2)):im[e]=(30,6,20)
for x,h,P in V:      # capillary loop + central lacteal
    n=len(P);t=np.gradient(P,axis=0);t/=np.hypot(*t.T)[:,None]+1e-9;nr=np.stack([-t[:,1],t[:,0]],1);L_=P+nr*7.5;R_=P-nr*7.5;cut=n-3
    dd,_=polyd(X,Y,P[:cut-2]);g=(dd<3.4)&(d>TH);im[g]=(70,50,20);g=(dd<2.4)&(d>TH);im[g]=ramp(np.clip(.8-dd/4+.1*noise(H,W,2,4),0,.99),hx('8a6a2a c0a04c ecd890 fff6d0'),.6)[g]
    for Q_,pl in((L_,hx('6a0c18 a81c28 dc3c3c ff7a68')),(R_,hx('2a1050 46247e 6c48b0 a080da'))):
        dd,_=polyd(X,Y,np.vstack([Q_[:cut],P[cut:cut+1]]));g=(dd<3.2)&(d>TH);im[g]=(34,4,18);g=(dd<2.2)&(d>TH);im[g]=ramp(np.clip(.8-dd/1.9*.4+.12*noise(H,W,1.5,4),0,.99),pl,.6)[g]
ep=S&(d<=TH+jd[k]*.4);v=.64+ton[k]+.28*lt-.042*d-.55*np.clip(np.abs(f-.5)*2-.55,0,1)**1.4+.05*noise(H,W,1,6);im[ep]=ramp(np.clip(v,0,.99),hx('6a1c34 a03c4c d0625a ee8c70 fcb48c ffd8b0 fff2dc'),.6)[ep]
im[ep&(f<.16)]=(124,34,50);g=ep&gob[k]&(((f-.55)/.36)**2+((d-4.6)/3.6)**2<1);im[g]=(206,240,240);u=((f-.55)/.32)**2+((d-8.4)/2.1)**2;im[ep&(u<1)]=(70,28,104)
b=S&(d<2.);im[b]=np.where((np.floor(A/1.4).astype(int)%2==0)[...,None],np.array([255,240,214]),np.array([240,170,150]))[b];b=S&(d<=TH+1.6)&(d>TH+.4);im[b]=(56,8,30);im[S&(d<1.05)]=(70,12,34)
# far wall behind: soft rows of villi in shade
vb=.30+.05*noise(H,W,18,5)
for j,(y0,am,pp) in enumerate(((60,.20,26),(120,.30,34),(178,.42,44))):
    h=y0+16*np.abs(np.sin((X+j*13)*math.pi/pp))**.6*-1+16;k2=Y>h;vb=np.where(k2,am*.8+.18*np.clip(1-(Y-h)/9,0,1)+.10*np.sin((X+j*13)*2*math.pi/pp)-.0010*(Y-h),vb)
bk=ramp(np.clip(vb+.03*noise(H,W,2,8)-.18*np.clip(1-edt(lum)/14,0,1),0,.99),hx('1c0c26 38163e 5a2450 823a62 a85472 c87482'),.9)
# nerve in the submucosa, ending as a twig in each villus
NP=[bez([(x+16,441),(x+6,410),(x+15,352),(P[13][0]+12.5,P[13][1]+4)],20) for x,h,P in V[1:4]];MAIN=bez([(320,452),(240,436),(150,448),(60,436),(-20,450)],60)
for Q_,w in [(MAIN,4.2)]+[(np.array(Q0),2.0) for Q0 in NP]:
    dd,uu=polyd(X,Y,Q_);im[(dd<w+1.4)&S]=(52,28,8);g=(dd<w)&S;im[g]=ramp(np.clip(.86-dd/w*.5+.10*np.sin(uu*len(Q_)*2.2),0,.99),hx('6a4410 a8741c dca838 f8d870 fff4c0'),.6)[g]
out=im.copy();out[lum]=bk[lum]
pickle.dump(dict(im=out,lum=lum,d=edt(lum).astype('f2'),V=[(x,h,np.array(P)) for x,h,P in V],nerve=np.array(MAIN),tw=[np.array(q) for q in NP]),open(OUT+'villi.pkl','wb'));cv2.imwrite('/home/claude/px/vid/buffetclock/t/villi.png',cv2.resize(out[...,::-1],None,fx=2,fy=2,interpolation=0))
