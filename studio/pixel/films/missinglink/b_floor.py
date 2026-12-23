"""inside the vessel: the inner wall as a floor of flat cells with one hole in it; the clotting crew stand on it. World: x right, y up, z to viewer"""
from byk import *
import time;T0=time.time()
RF=rot(0,38);SC=26.;CF=np.array([0,0,0.]);W2,H2=300,520
HO=np.array([-.2,0,4.3]);HR=1.62      # hole centre and radius
pw=lambda p:((np.asarray(p,float)-CF)@RF.T*SC*[1,-1,1]+[150,250,0])
def hole_r(a):return HR*(1+.10*np.sin(3*a+.6)+.06*np.sin(7*a)+.04*np.sin(11*a+2))
GYf=lambda x:.030*np.asarray(x)**2
def floor():
    # height field: cobbled endothelial cells, lips of the hole curl up, inside of the hole falls away
    xs=np.linspace(-7.2,7.2,420);zs=np.linspace(-15,17,800);X,Z=np.meshgrid(xs,zs,indexing='ij');r=np.random.default_rng(4);P=[]
    for i,z in enumerate(np.arange(-17,19,1.75)):
        for x in np.arange(-9,9.1,1.35):P.append((x+(i%2)*.67+r.normal(0,.16),z+r.normal(0,.2)))
    P=np.array(P);from scipy.spatial import cKDTree;t=cKDTree(P*[1,.72]);d,i=t.query(np.stack([X,Z*.72],-1).reshape(-1,2),k=2);d1=d[:,0].reshape(X.shape);d2=d[:,1].reshape(X.shape);id_=i[:,0].reshape(X.shape);e=d2-d1
    Y=.30*np.clip(e/.55,0,1)**.55+.16*np.exp(-(d1/.33)**2);a=np.arctan2(Z-HO[2],X-HO[0]);rr=np.hypot(X-HO[0],Z-HO[2]);R=hole_r(a);q=rr-R
    Y=Y*ss(q,.0,.7)+.34*np.exp(-((q-.22)/.26)**2);Y=np.where(q<0,.30*np.clip(1+q/.12,0,1)-2.0*np.clip(-q/.40,0,1)-6*np.clip((-q-.40)/.12,0,1),Y);nuc=np.exp(-(d1/.33)**2)
    A=np.stack([nuc,e,id_.astype(float),q],-1);G=np.stack([X,Y+GYf(X),Z],-1);S=Scene();S.grid(G*np.array([1,-1,1]),A,1);return S
FL_=hx('2c0618 560c26 881c36 b43a48 d8625e f0907c fcc0a4 ffe4d0');NUC=hx('3c0a38 6a1a54 9a3470 c65c8c e896b0');
def shade_floor(q):
    A=q['A'];n1=vn(q['P']/SC+60,.6,3);n2=vn(q['P']/SC+60,3.,4);n3=vn(q['P']/SC+60,9.,5);v=light(q['N'],q['ao'],.8*n2+.35*n3,.30,.18,.52)+.05*n1;q_=A[...,3];pid=np.where(q['m'],1,255);pid[(A[...,0]>.52)&(q_>.6)]=2
    c=(np.sin(np.round(A[...,2])*12.9898)*.5+.5);v=v+.08*(c-.5);deep=(q_<-.05)&q['m'];v[deep]=np.clip(.44+.62*q_[deep]+.06*np.sin(q_[deep]*46)+.05*n2[deep],0,.6)
    z=(q['A'][...,1]<.055)&(q_>.4);v[z]*=.55;im=color(pid,np.clip(v,0,.99),{1:FL_,2:NUC});lip=(np.abs(q_)<.05)&q['m'];im[lip]=(255,196,170);k=deep&(q_<-.42);im[k]=(24,3,12);return im
if __name__=='__main__':
    S=floor();setdim(300,520);q=S.cast(R=RF,c=(CF[0],CF[1],CF[2]),w=300,h=540,aon=18,aol=40,scale=SC);im=shade_floor(q);m=q['m'];h=540//2-250;im=im[h:h+520];m=m[h:h+520];hole=(q['A'][...,3]<0)[h:h+520]&m;ys_,xs_=np.mgrid[0:520,0:300];cen=pw(HO);inn=~m&(np.hypot((xs_-cen[0])/50,(ys_-cen[1])/34)<1);im[inn]=(24,3,12);m=m|inn;hole|=inn;top=np.array([np.flatnonzero(m[:,i])[0] if m[:,i].any() else 520 for i in range(300)]);print('hole',pw(HO),'horizon',top.min(),top.max(),time.time()-T0)
    pickle.dump(dict(im=im,m=m,hole=hole),open('a/floor.pkl','wb'));cv2.imwrite('w/t6.png',cv2.resize(np.where(m[...,None],im,40)[...,::-1].astype(np.uint8),None,fx=1.8,fy=1.8,interpolation=0))
