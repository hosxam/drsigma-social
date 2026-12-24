"""a plain coin, no country and no value: a head on one side, a leaf on the other"""
from kit import *
import functools
AD='/home/claude/px/vid/behindthecup/a/'
BR=hx('1e0c06 3c1c0a 64340f 8c5216 b27622 d09a34 e6bc54 f4d880 fdf0b6 ffffff');GOLDP=hx('4a1e02 7e3c04 b46208 dc8c10 f6b41e ffd23c ffe56c fff29c fffbd0 ffffff');SLT=hx('0c1020 1a2238 2c3854 445474 607494 8296b2 a6b8cc c8d6e2 e8f0f6 ffffff')
N_=256
def _tex():
    y,x=np.mgrid[0:N_,0:N_].astype(float);u=(x+.5)/N_*2-1;v=(y+.5)/N_*2-1;r=np.hypot(u,v);a=np.arctan2(v,u);from scipy.ndimage import gaussian_filter as G
    base=.9*((r>.90)&(r<1.0))+.45*(np.hypot(((a*40/(2*np.pi))%1-.5)*.13,r-.83)<.028)
    d=asset('headm_l');m=d['m'];ys,xs=np.nonzero(m);L=(d['im']@np.array([.3,.59,.11]))/255.;L=np.where(m,L,0)[ys.min():ys.max(),xs.min():xs.max()];mm=m[ys.min():ys.max(),xs.min():xs.max()].astype(np.uint8);h,w=mm.shape;q=1.62*N_/2/max(h,w)*.93
    A=np.float32([[q,0,N_/2-w*q/2],[0,q,N_/2-h*q/2-2]]);M_=cv2.warpAffine(mm,A,(N_,N_),flags=1)>0;M_&=(r<.80);Lh=cv2.warpAffine(L.astype(np.float32),A,(N_,N_),flags=1)
    dist=cv2.distanceTransform(M_.astype(np.uint8),cv2.DIST_L2,5);H1=base+.55*np.clip(dist/14,0,1)**.6+1.3*(Lh*M_)
    # tails: a branch with leaves
    H2=base.copy();s=np.abs(u+.06*np.sin(v*3))<.022;H2+=.6*(s&(np.abs(v)<.68))
    for i in range(6):
        for sd in(-1,1):
            c=np.array([sd*.19,.42-i*.19]);t=np.radians(-38);dx=(u-c[0])*sd;dy=v-c[1];p=dx*np.cos(t)+dy*np.sin(t);o=-dx*np.sin(t)+dy*np.cos(t);w_=.24-.018*i;k=1-(p/w_)**2-(o/(.078*(1-.4*p/w_)))**2;H2+=.75*np.clip(k,0,1)**.5-.25*((np.abs(o)<.010)&(k>0))
    k=1-((u)/.07)**2-((v+.70)/.15)**2;H2+=.75*np.clip(k,0,1)**.5
    return [G(H1,1.1),G(H2,1.1)],r
TX_=_tex()
def coin(R_,n,face=0,ang=0.,pal=BR,th=.12,L=(-.45,-.62,.64),glint=None):
    """R_ radius px, n normal (screen x right, y down, z to us); face 0 heads 1 tails. returns RGBA, centred"""
    n=np.array(n,float);n/=np.linalg.norm(n)
    if n[2]<0:n=-n;face=1-face
    S=int(R_*1.25)+3;yy,xx=np.mgrid[-S:S+1,-S:S+1].astype(float);up=np.array([math.sin(ang),-math.cos(ang),0.]);up-=n*(up@n)
    if np.linalg.norm(up)<1e-3:up=np.array([0,0,1.])
    up/=np.linalg.norm(up);rt=np.cross(n,up)*-1.;rt=rt if rt[0]*math.cos(ang)+rt[1]*math.sin(ang)>=0 else -rt
    nz=max(n[2],.02);z=-(xx*n[0]+yy*n[1])/nz;P=np.stack([xx,yy,z],-1);u=P@rt/R_;v=-(P@up)/R_;inn=np.hypot(u,v)<1
    # rim: the same disc pushed back along -n
    out=np.zeros((2*S+1,2*S+1,4),np.uint8);T=th*R_;ed=np.zeros_like(inn);k_=max(2,int(T)+1)
    for q in np.linspace(0,T,k_+1):
        x2=xx+n[0]*q;y2=yy+n[1]*q;z2=-(x2*n[0]+y2*n[1])/nz;P2_=np.stack([x2,y2,z2],-1);ed|=(np.hypot(P2_@rt,P2_@up)<R_)
    ed&=~inn;b=np.tile(B8,(xx.shape[0]//8+1,xx.shape[1]//8+1))[:xx.shape[0],:xx.shape[1]];L=np.array(L);L=L/np.linalg.norm(L)
    a=np.arctan2(yy,xx);e_=.30+.35*np.clip(-(xx*.6+yy*.8)/R_,-1,1)+.12*(np.sin(a*max(18,R_*1.4))>0);out[ed,:3]=pal[np.clip((np.clip(e_,0,.99)*len(pal)+b*.6).astype(int),0,len(pal)-1)][ed];out[ed,3]=255
    H_=TX_[0][face];gy,gx=np.gradient(H_);iu=np.clip(((u+1)/2*N_).astype(int),0,N_-1);iv=np.clip(((v+1)/2*N_).astype(int),0,N_-1);g=N_/2*.030*1.1;gx,gy=gx[iv,iu]*g*3.2,gy[iv,iu]*g*3.2
    Nn=n-gx[...,None]*rt+gy[...,None]*up;Nn/=np.linalg.norm(Nn,axis=-1,keepdims=True);h=L+np.array([0,0,1]);h/=np.linalg.norm(h);df=np.clip(Nn@L,0,1);sp=np.clip(Nn@h,0,1)**16;v_=.10+.52*df+.36*sp+.05*(H_[iv,iu]-.5)
    if glint is not None:v_=v_+.5*np.exp(-((u*.8+v*.6-glint)/.12)**2)
    out[inn,:3]=pal[np.clip((np.clip(v_,0,.99)*len(pal)+b*.75).astype(int),0,len(pal)-1)][inn];out[inn,3]=255
    al=out[...,3]>0;o=cv2.dilate(al.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0;o&=~al;out[o]=(20,8,10,255);return out
if __name__=='__main__':
    I=[]
    for i in range(12):a=i*math.pi/6+.2;I.append(coin(44,(0,math.sin(a),math.cos(a)),0,.1))
    I+=[coin(44,(0,.0,1),0),coin(44,(0,.1,1),1),coin(44,(.0,.2,1),0,0,GOLDP),coin(20,(0,.3,1)),coin(12,(0,.1,1)),coin(8,(0,0,1))]
    s=max(a.shape[0] for a in I);C_=[]
    for a in I:b=np.zeros((s,s,3),np.uint8)+60;k=a[...,3]>0;b[:a.shape[0],:a.shape[1]][k]=a[...,:3][k];C_.append(b)
    cv2.imwrite('/home/claude/px/vid/behindthecup/t/coin.png',cv2.resize(np.concatenate([np.concatenate(C_[j:j+6],1) for j in(0,6,12)],0)[...,::-1],None,fx=2,fy=2,interpolation=0))
