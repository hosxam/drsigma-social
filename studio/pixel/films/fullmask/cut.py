"""flat cut through two corners of the lung: left scalloped sacs that breathe, right one slack space; blood comes up the middle and is shared between them"""
import sys;ME='/home/claude/px/vid/fullmask/'
sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
XX,YY=X_.astype(float),Y_.astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
q_=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(BB-.5)*.8),0,len(p)-1).astype(int)]
def cap(a,b):a,b=np.array(a,float),np.array(b,float);h=np.clip(((XX-a[0])*(b-a)[0]+(YY-a[1])*(b-a)[1])/((b-a)@(b-a)),0,1);return np.hypot(XX-a[0]-(b-a)[0]*h,YY-a[1]-(b-a)[1]*h)
def curve(P,n=160):
    from scipy.interpolate import CubicSpline as CS,PchipInterpolator as PC;P=np.array(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];C=PC(s,P)(np.linspace(0,s[-1],600));C=gf(C,(8,0),mode='nearest');s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];u=np.linspace(0,s[-1],n);return np.stack([np.interp(u,s,C[:,0]),np.interp(u,s,C[:,1])],1)
PL=curve([(150,560),(150,420),(150,350),(136,300),(110,264),(80,257),(48,256),(24,276),(16,330),(16,560)]);PR=curve([(150,560),(150,420),(150,350),(164,300),(190,264),(220,257),(252,256),(276,276),(284,330),(284,560)])
def tubed(P,rad):
    d=np.full((H,W),99.);s=np.zeros((H,W))
    for i,(x,y) in enumerate(P):
        e=np.hypot(XX-x,YY-y)-rad(i/(len(P)-1));k=e<d;d[k]=e[k];s[k]=i/(len(P)-1)
    return d,s
UP=.385                                                   # where the squeeze sits along the right path
def radR(o):return lambda u:(15 if u<.25 else lp(15,12.5,ss(u,.25,.36)))*(1-(1-o)*(.80*math.exp(-((u-UP)/.055)**2)+.34*ss(u,UP,UP+.06)))
radL=lambda u:15 if u<.25 else lp(15,13,ss(u,.25,.36))
LS=[(44,150,25),(38,190,24),(62,216,23),(98,212,24),(118,180,23),(112,146,21),(70,128,22)];RS=[(210,150,36),(236,188,41),(198,198,35),(244,146,29)]
n1,n2=noise(H,W,26,8),noise(H,W,4,9)
TIS=hx('160a2c 24103e 341a52 482466 603078 7c4290');WL=hx('5a1230 8c2848 ba4a62 dc7680 f4a6a4 fccfc6 fff0ea');WG=hx('2e2430 4a3c4a 6a5a66 8c7c84 b0a2a4 d2c8c4 ece6e0');AG=hx('0a2c44 114660 1c6480 3486a0 5cacc0 96d2dc c8eef0');AM=hx('1e1c1e 302c2c 44403c 5a544c 706a5e 888272 a29c8a')
BVN=hx('100a30 1c1450 2e2274 44349a 5c4cba');BRT=hx('3a0412 640a1c 921628 be2a34 de4c48')
def sect(k,o):
    """returns picture, open-air distance, vessel distance"""
    d1=np.full((H,W),99.)
    for x,y,R in LS:d1=np.minimum(d1,np.hypot(XX-x,YY-y)-R*(.86+.15*k))
    d1=np.minimum(d1,cap((95,104),(80,180))-15);dr=np.full((H,W),99.)
    for x,y,R in RS:dr=np.minimum(dr,np.hypot(XX-x,YY-y)-R)
    da=np.minimum(cap((150,-30),(150,52))-17,np.minimum(cap((150,56),(96,106))-12,cap((150,56),(208,112))-11));right=(XX>150)&(dr<da+14)
    d=np.minimum(np.minimum(d1,dr),da)+.8*n2*.6
    # torn walls: short stubs still standing in the slack space
    for a,b in(((176,176),(192,176)),((222,112),(224,132)),((276,172),(258,170)),((228,232),(224,216)),((180,214),(190,206))):s=cap(a,b)-2.6*1;d=np.where(XX>150,np.maximum(d,-s),d)
    g=gf(d,1.2);gy,gx=np.gradient(g);nl=np.hypot(gx,gy)+1e-6;L=(gx*.6+gy*.7)/nl;im=np.zeros((H,W,3),np.uint8);pq=lambda kk,p,v:im.__setitem__(kk,q_(v,p).astype(np.uint8)[kk])
    pq(np.ones((H,W),bool),TIS,.42+.14*n1+.10*n2);air=d<0;v=.40+.10*n1+.26*np.clip(1+d/34,0,1)*(.5+.5*L)+.10*np.clip(-d/40,0,1);rr=(BB<np.clip((XX-160)/34,0,1))&(YY>60);mur=air&rr
    pq(air,AG,v);pq(mur,AM,v+.12*n1);wall=(d>=0)&(d<4.4);pq(wall,WL,.62-.30*L+.10*n1);rr=(XX>184)&(YY>60);pq(wall&rr,WG,.55-.30*L+.10*n2);im[(d>=-1.1)&(d<0)&~rr]=(255,228,216);im[(d>=-1.1)&(d<0)&rr]=(214,206,200);im[(d>=4.4)&(d<5.4)]=(40,8,34)
    nu=(n2>1.5)&wall;im[nu]=(120,50,120)
    # vessels
    dl,sl=tubed(PL,radL);dR,sR=tubed(PR,radR(o));dv=np.minimum(dl,dR);le=dl<dR;s=np.where(le,sl,sR);thick=4.2+np.where(le,0,(1-o)*5.5*np.exp(-((s-UP)/.055)**2)+1.6*np.exp(-((s-UP)/.055)**2));e=dv+.4*n2;gy,gx=np.gradient(gf(dv,1.));nl=np.hypot(gx,gy)+1e-6;Lv=(gx*.6+gy*.7)/nl
    w=(e>=0)&(e<thick);pq(w,hx('4a0c30 74204a a03a62 c85c78 e88c94 f8bcb4 ffe4da'),.60-.28*Lv+.08*n2);mus=w&~le&(np.abs(s-UP)<.075);st=np.abs((s*1000/9)%1-.5)<.16;pq(mus,hx('5a1010 8c2018 bc3a22 e05e34 f68c54 fcc08c'),.60-.28*Lv-.28*st);im[(e>=thick)&(e<thick+1.1)&(d>1)]=(26,6,30)
    lum=e<0;vv=.38+.10*n1+.26*np.clip(-dv/13,0,1)-.10*Lv;im[lum]=q_(vv,BVN).astype(np.uint8)[lum];ox=np.where(le,np.clip((s-.42)/.14,0,1),np.clip((s-.44)/.14,0,1)*np.clip(o*1.4-.2,0,1));k_=lum&(BB<ox);im[k_]=q_(vv,BRT).astype(np.uint8)[k_];im[(e>=-1)&lum]=(24,4,30)
    return im,d,dv
if __name__=='__main__':
    a=[sect(k,0.) for k in np.linspace(0,1,6)];b=[sect(0,o) for o in np.linspace(0,1,9)];pickle.dump(dict(L=[q[0][:,:150] for q in a],R=[q[0][:,150:] for q in b],PL=PL,PR=PR),open(ME+'a/cut.pkl','wb'));o=np.concatenate([a[0][0],b[-1][0]],1);cv2.imwrite(ME+'t/cut.png',cv2.resize(o[...,::-1],None,fx=2,fy=2,interpolation=0))
