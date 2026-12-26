"""plump brain cells under the skull bone beside a blood vessel, 13 states from shrivelled (-1) to swollen (+1). 2-D cut-away, painted"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
O_='/home/claude/px/vid/saltbrake/'
MEMB=hx('3c0a24 6e1a3c a83454 d85a6c f48a88 ffc0ac ffeede');CYT=hx('0a1c4a 123272 1c54a2 2c7cc8 4ca4e2 86ccf4 c4ecff');DRY=hx('1c1236 2e2050 46366e 645290 8672b0 aa9acc d2c8e8')
NUC=hx('3c1404 6e2a08 a84c14 dc7a24 f8a846 ffd488 fff4d0');BG=hx('050c1c 0a1830 102646 18365c 224a74');BON=hx('2a2018 4e3e2c 7c6648 a48c66 c8b088 e2d0aa f4e8cc fffaea')
nzz={k:noise(H,W,s,k) for k,s in((1,30),(2,7),(3,3),(4,14))}
def skull(im,top):
    """bone across the top: outer table, spongy middle, inner table, dura"""
    y0=top+.0009*(X_-150)**2;d=Y_-y0;m=d<0;v=.60+.13*nzz[3]+.10*nzz[2];sp=(d<-13)&(d>-52);a=ramp(np.clip(v+.10*(d>-6)-.10*(np.abs(d+7)<3),0,.99),BON,.8);h=sp&((nzz[2]*.7+nzz[4]*.5)<-.35);im[m]=a[m];im[h]=ramp(np.clip(.25+.12*nzz[3],0,.99),hx('3c140c 64281a 8c4028 b45c3c'),.8)[h];e=sp&~h&((np.roll(nzz[2]*.7+nzz[4]*.5,2,0))<-.35);im[e]=(250,236,204);k=np.abs(d+1)<1.3;im[k]=(30,14,16);k=(d>0)&(d<5);im[k]=ramp(np.clip(.55+.1*nzz[3]-.05*d,0,.99),hx('6a4a5c 9c7484 cca4ac ecd0cc'),.8)[k];k=np.abs(d-6)<.9;im[k]=(26,10,22);return m|((d>=0)&(d<6))
def vessel(im,xr):
    """vertical vessel at the left, lumen to xr, thin wall of flat cells"""
    x=xr+4*np.sin(Y_*.021)+2*np.sin(Y_*.05);d=X_-x;m=d<0;u=np.clip((X_+30)/(x+30),0,1);im[m]=ramp(np.clip(.62-.55*u**3+.07*nzz[4]+.05*nzz[2],0,.99),hx('30040e 540a18 7c1222 a41e2c c8323a'),.9)[m]
    w=(d>=0)&(d<11);c=(Y_+13)%74;v=.62-.045*np.abs(d-4)+.06*nzz[3];im[w]=ramp(np.clip(v,0,.99),hx('4a1428 7c2a3c ac4a52 d87468 f4a488 ffd4b8'),.8)[w];n=((d-5)/4.2)**2+((c-37)/13)**2<1;im[n&w]=(96,40,112);n2=((d-4)/2.4)**2+((c-34)/8)**2<1;im[n2&w]=(150,84,164);j=w&(c<1.6);im[j]=(50,12,30);k=(np.abs(d)<.9)|(np.abs(d-11)<.9);im[k]=(28,6,20);return m
def cell(im,c,s,skm):
    cx,cy,r0,seed,arms=c;r=np.random.default_rng(seed);f=1+(.26*s if s>0 else .36*s);R=r0*f;sh=max(0,-s);w=int(r0*2.3);x0,x1,y0,y1=max(0,int(cx-w)),min(W,int(cx+w)),max(0,int(cy-w)),min(H,int(cy+w));X=X_[y0:y1,x0:x1]-cx;Y=Y_[y0:y1,x0:x1]-cy;th=np.arctan2(Y,X);q=np.hypot(X,Y);p=r.uniform(0,6.28,4)
    rad=R*(1+.035*np.sin(3*th+p[0])+.025*np.sin(5*th+p[1])-sh*(.10*np.abs(np.sin(5.5*th+p[2]))+.06*np.sin(13*th+p[3])));d=q-rad
    for a,L in arms:
        a=np.radians(a);e=np.array([np.cos(a),np.sin(a)]);n_=np.array([-e[1],e[0]]);u=X*e[0]+Y*e[1];v=X*n_[0]+Y*n_[1]+5*np.sin(u*.07+p[0]);LL=r0*L;t=np.clip(u/LL,0,1);wd=(r0*.27*(1-t)**1.3+2.6)*(1-.35*sh+.25*max(0,s));da=np.where(u<0,99,np.hypot(np.maximum(0,u-LL),v)-wd);k=r0*.30*(1-.4*sh);h_=np.clip(.5+.5*(da-d)/k,0,1);d=da*(1-h_)+d*h_-k*h_*(1-h_)
    if skm is not None:d=np.maximum(d,np.where(skm[y0:y1,x0:x1],9.,-99.))
    sub=im[y0:y1,x0:x1];o=(d<2.2);sub[o]=(16,4,20);m=(d<.6);N=nzz[2][y0:y1,x0:x1];N3=nzz[3][y0:y1,x0:x1];gy,gx=np.gradient(d);lt=-(.6*gx+.75*gy);dep=np.clip(-d/(r0*.55),0,1)
    v=.30+.34*dep+.20*lt*(1-dep)+.05*N+.04*N3+.08*max(0,s);wat=ramp(np.clip(v,0,.99),CYT,.9);dr=ramp(np.clip(v-.06*sh+.10*np.sin(d*.9)*sh*(1-dep),0,.99),DRY,.9);k=(B8[(Y_[y0:y1,x0:x1].astype(int))%8,(X_[y0:y1,x0:x1].astype(int))%8]+.5)<np.clip(sh*1.35-.1,0,1);col=np.where(k[...,None],dr,wat);sub[m]=col[m]
    e=m&(d>-4.6);v=.50+.42*lt+.05*N3-.1*sh;sub[e]=ramp(np.clip(v,0,.99),MEMB,.8)[e];e=(d<-4.6)&(d>-5.7);sub[e]=(20,10,46)
    for i in range(6):
        a=r.uniform(0,6.28);b=R*r.uniform(.60,.76)*(1-.12*sh);mx,my=b*np.cos(a),b*np.sin(a);an=r.uniform(0,3.1);U=(X-mx)*np.cos(an)+(Y-my)*np.sin(an);V_=-(X-mx)*np.sin(an)+(Y-my)*np.cos(an);k=(U/(r0*.15))**2+(V_/(r0*.072))**2;o=(k<1.25)&(d<-7);sub[o]=(60,14,30);o=(k<1)&(d<-7);sub[o]=ramp(np.clip(.62-.22*V_/(r0*.07)+.2*np.sin(U*1.5),0,.99),hx('8c2430 c44a40 ec8058 ffbe8c'),.6)[o]
    rn=r0*.36*(1-.20*sh+.05*max(0,s));k=(np.hypot(X+2,Y+1)/rn)*(1+sh*.09*np.sin(7*th+p[1]));o=(k<1.07)&(d<-6);sub[o]=(44,14,6);o=(k<1)&(d<-6);sub[o]=ramp(np.clip(.60-.30*(X+Y*1.1)/rn/1.6+.09*N3-.22*k**4,0,.99),NUC,.8)[o];o=np.hypot(X-3,Y-2)<rn*.27;sub[o]=(120,44,16);o=np.hypot(X-2,Y)<rn*.13;sub[o]=(236,150,70)
def base(top,xr):
    im=ramp(np.clip(.42+.14*nzz[1]+.10*nzz[4]+.07*nzz[3],0,.99),BG,.9)
    r=np.random.default_rng(4)
    for i in range(46):
        p=np.array([r.uniform(60,300),r.uniform(60,520)]);a=r.uniform(0,6.28);P=[p.copy()]
        for _ in range(9):a+=r.normal(0,.35);p=p+9*np.array([np.cos(a),np.sin(a)]);P.append(p.copy())
        cv2.polylines(im,[np.int32(P)],False,[(28,64,96),(40,52,100),(22,78,100)][i%3],r.integers(1,4))
    v=vessel(im,xr) if xr else np.zeros((H,W),bool);k=skull(im,top) if top else None;return im,v,k
# wide: seven cells under bone, vessel at left; near: one big cell and the vessel
C_W=[(140,152,45,1,((200,1.7),(75,1.6),(320,1.7))),(240,150,47,2,((20,1.6),(120,1.7),(250,1.5))),(150,262,47,3,((180,1.6),(40,1.7),(290,1.6))),(250,268,45,4,((0,1.6),(200,1.7),(90,1.6))),(142,374,45,5,((190,1.6),(330,1.7),(100,1.6))),(244,384,47,6,((10,1.6),(150,1.7),(270,1.5))),(170,482,46,7,((190,1.6),(300,1.7),(20,1.6)))]
C_N=[(182,250,84,11,((205,1.5),(152,1.45),(320,1.7),(45,1.7),(262,1.75),(100,1.8)))]
if __name__=='__main__':
    o={}
    for n,(top,xr,C) in dict(wide=(92,66,C_W),near=(None,50,C_N)).items():
        b,v,k=base(top,xr);F=[]
        for s in np.linspace(-1,1,13):
            im=b.copy()
            for c in C:cell(im,c,float(s),k)
            if k is not None:q=b.copy();im[k]=q[k]
            F.append(im)
        o[n]=dict(F=F,ves=v,C=[c[:3] for c in C],xr=xr)
    pickle.dump(o,open(O_+'a/cells.pkl','wb'));r=[o[n]['F'][i] for n in o for i in(0,3,6,12)];cv2.imwrite(O_+'t/cells.png',np.concatenate(r,1)[...,::-1])
