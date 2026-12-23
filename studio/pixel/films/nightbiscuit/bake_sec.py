"""stomach outlet, pylorus and first bend of the duodenum, cut open from the front. The duodenum's course is taken from the real mesh's
projection (first part to the left, then the descent). Image left = patient's right. 9 stages of the ulcer: 0 healed .. 8 full"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/nightbiscuit/a/';X,Y=X_,Y_
def vtube(pts,rs,n=140):
    t=np.linspace(0,1,len(pts));P=CubicSpline(t,np.array(pts,float))(np.linspace(0,1,n));R=np.maximum(3,CubicSpline(t,np.array(rs,float))(np.linspace(0,1,n)));b=np.full((H,W),1e9);U=np.zeros((H,W))
    for i,(p,r) in enumerate(zip(P,R)):d=np.hypot(X-p[0],Y-p[1])-r;k=d<b;b[k]=d[k];U[k]=i/(n-1)
    return b,U,P,R
smin=lambda a,b,k:-k*np.log(np.exp(-np.clip(a/k,-40,40))+np.exp(-np.clip(b/k,-40,40)))
sto,Us,Ps,Rs=vtube([(322,20),(330,90),(326,160),(300,222),(258,238),(228,216),(208,192)],[56,62,62,56,40,23,8])
duo,Ud,Pd,Rd=vtube([(204,189),(184,181),(150,170),(108,168),(70,184),(50,226),(44,290),(48,364),(60,440),(88,530)],[8,21,36,38,36,33,31,31,32,33])
S=smin(sto,duo,3.);lum=S<0;isd=duo<sto;E=edt(~lum)
dp=np.hypot(X-206,Y-190)
TH=np.where(isd,17.,21.);TH=gf(TH,6)+9*np.exp(-dp**2/(2*24**2))+15*np.exp(-((X-138)/34)**4)*(Y>190)*(Y<245);solid=(~lum)&(E<TH)
im=bgd('0a0812 14101e 201a2e 2e2642 40365a',4,(130,190,150))
# dim neighbours: liver above, pancreas in the curve
n1=noise(H,W,1.4,5);n3=noise(H,W,10,6)
k=(Y<118-.20*X+8*np.sin(X/40.));im[k]=ramp(np.clip(.34-.0016*(118-Y)+.04*n1+.05*n3,0,.99),hx('10060a 220e12 381a1c 502624 6c362e 8c4e40'),.8)[k];im[np.abs(Y-(118-.20*X+8*np.sin(X/40.)))<1.2]=(6,3,6)
a,_,_=cells(H,W,9,8,hx('86602e 9a7240 ac8450 bc9660 caa872'),(112,78,42),seed=5,jit=.45);k=(np.hypot((X-172)/88,(Y-306)/72)+.06*np.sin(X/9.+Y/13.)<1);im[k]=(a[k]*np.array([.66,.60,.56])).astype(np.uint8)
sh=np.roll(np.roll(E<TH,8,0),5,1);im[sh]=(im[sh]*.42).astype(np.uint8)
def lat(U,P,R,n=140):
    q=np.linspace(0,1,n);cx,cy=np.interp(U,q,P[:,0]),np.interp(U,q,P[:,1]);tg=np.gradient(P,axis=0);tx,ty=np.interp(U,q,tg[:,0]),np.interp(U,q,tg[:,1]);return ((X-cx)*(-ty)+(Y-cy)*tx)/np.hypot(tx,ty)/np.interp(U,q,R)
# stomach back wall: long folds running to the outlet ; duodenum: smooth cap, then circular folds
ls=lat(Us,Ps,Rs);ld=lat(Ud,Pd,Rd);w1=noise(H,W,15,11)*.5+.16*noise(H,W,6,3);ph=ls*7.5*np.clip(np.interp(Us,np.linspace(0,1,140),Rs)/50,.4,1.1)+w1*1.5+.4*np.sin(Us*15);hs=np.abs(np.sin(ph))**.55*6+.6*noise(H,W,2.4,7)
ring=np.clip((Ud-.36)/.08,0,1);pr=Ud*92+1.1*ld**2*1.6+.45*noise(H,W,9,8);hd=ring*np.abs(np.sin(pr))**.5*6.5+(1-ring)*1.3*noise(H,W,5,9)+.7*noise(H,W,1.7,3)
def shade(h,ld_,k,fs):
    gy,gx=np.gradient(gf(h,.8));return .46+.17*-(gx*.8+gy)+fs-.32*np.clip(1-(-S)/22,0,1)+.05*noise(H,W,1.3,2)+.10*np.exp(-((X-120)**2+(Y-150)**2)/(2*60**2)),gx+gy
v,g=shade(hs,ls,0,.17*(np.abs(np.sin(ph))**.6-.6));A=ramp(np.clip(v,0,.99),hx('2c0a0c 531614 822a20 b0462e d46a44 ec9466 fabe90 ffe2c0'),.8)
v2,g2=shade(hd,ld,0,.17*ring*(np.abs(np.sin(pr))**.6-.6));B=ramp(np.clip(v2+.03,0,.99),hx('300a1a 5a1830 8a2c48 b84a5e d8707a f09c98 fcc6b8 ffe8dc'),.8)
k=lum&~isd;im[k]=A[k];k=lum&isd;im[k]=B[k];sp=(np.where(isd,g2,g)<-1.35)&lum&(np.random.default_rng(3).random((H,W))<.34);im[sp]=(255,238,222)
# cut edge, layered; thick muscle ring at the outlet
cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((H,W));off=1.
for q in cs:
    q=q[:,0];s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0].astype(float),2,mode='wrap'),gf(q[:,1].astype(float),2,mode='wrap')],1),axis=0).T))]
    for (x,y),z in zip(q,s):arc[y,x]=z+off
    off+=s[-1]+30
_,ii=edt(arc==0,return_indices=True);AR=arc[ii[0],ii[1]];gyy,gxx=np.gradient(gf(S,3));gg=np.hypot(gxx,gyy)+1e-6;lt=-(gxx*.55+gyy*.83)/gg;f=E/TH;m1=np.where(dp<34,.24,.40);m2=np.where(dp<34,.34,.54)
v=np.where(f<m1,.66+.15*np.sin(AR*np.where(isd,1.6,1.15))-.25*f,np.where(f<m2,.80+.08*noise(H,W,1.4,3),.40+.20*np.sin(AR*.55+E*1.4+noise(H,W,3,8))))+.20*lt
for c,p1 in((solid&(f<m1)&~isd,'5a1420 8c2a30 c04e46 e47e62 f8ae8a ffd8b8 fff4e4'),(solid&(f<m1)&isd,'5e1230 943050 c8586c ea8a8c fcb8a8 ffdccc fff4ec'),(solid&(f>=m1)&(f<m2),'7a4a3c b07c62 d8a888 f0ccac fce8d0'),(solid&(f>=m2),'34060e 5a0e18 861e24 b03834 cc5c4c e68c74')):im[c]=ramp(np.clip(v,0,.99),hx(p1),.7)[c]
for z in(m1,m2):im[solid&(np.abs(f-z)<.035)]=(84,20,28)
im[solid&(f>.93)]=(255,214,190);im[(~lum)&(E>=TH)&(E<TH+1.6)]=(12,3,8);im[(~lum)&(E<1.3)]=(40,6,12);im[lum&(edt(lum)<2.2)]=(66,16,26)
# ulcer on the floor of the duodenal cap, just past the outlet
UX=140.;col=np.nonzero(lum[:,int(UX)])[0];col=col[col<260];UY=float(col.max());ST=[]
for j in range(9):
    q=j/8;z=im.copy();L=lum.copy()
    if j:
        r1=25*q**.55;dep=21*q;ed=1.1*np.sin(X*.9)+.8*np.sin(X*.41+2);hole=(np.abs(X-UX)<r1+4)&(Y>UY-9)&(Y<UY-1+dep*np.clip(1-(np.abs(X-UX)/r1)**2.6,0,1)+ed*q*.6)&(np.abs(X-UX)<r1);hole&=~lum;L|=hole;D=edt(~hole);so=~L
        kk=so&(D<19*q+3)&(E<TH-1)&(BM<1.15*(1-D/(19*q+3)));z[kk]=np.clip(z[kk]*.4+np.array([226,44,36])*.6,0,255).astype(np.uint8)
        v=.70+.16*n1*.6+.05*n3-.05*D;kk=so&(D<1.5+2.6*q);z[kk]=ramp(np.clip(v,0,.99),hx('7a5a28 b0924c dcc480 f4e6b0 fffbe0'),.7)[kk]
        kk=so&(np.abs(D-(1.5+2.6*q))<.8);z[kk]=(110,14,24);z[hole]=ramp(np.clip(.34+.10*n1-.012*(Y-UY),0,.99),hx('2c0610 54101c 86202a b83a38'),.8)[hole];kk=hole&(edt(L)<1.6);z[kk]=(70,16,20)
        for s in(-1,1):   # heaped rim
            kk=(np.hypot((X-UX-s*(r1+3))/6,(Y-UY+0)/4.5)<1)&(q>.25);z[kk]=ramp(np.clip(.70-.07*(Y-UY)-.03*(X-UX-s*(r1+3)),0,.99),hx('6a1020 a82c34 dc5c50 f89478 ffd0b0'),.7)[kk]
    else:             # healed: a faint pale scar
        kk=(~lum)&(E<4)&(np.abs(X-UX)<9);z[kk]=np.clip(z[kk]*.6+np.array([255,226,210])*.4,0,255).astype(np.uint8)
    ST.append((z,L))
o=dict(st=ST,lum=lum,isd=isd,din=edt(lum).astype('f4'),u=(UX,UY),py=(206.,190.),Pd=Pd,Ps=Ps,Rd=Rd);pickle.dump(o,open(OUT+'sec.pkl','wb'));print(UX,UY)
cv2.imwrite('/home/claude/px/vid/nightbiscuit/t/sec.png',cv2.resize(np.concatenate([ST[8][0],ST[4][0],ST[0][0]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
