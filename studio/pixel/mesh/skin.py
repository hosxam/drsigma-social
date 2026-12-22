import sys;sys.path.insert(0,'..');sys.path.insert(0,'mesh')
from hand import *
from scipy.ndimage import gaussian_filter
import os
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
def vn(p,f,seed=0):  # cheap 3d value noise
    r=np.random.default_rng(seed);T=r.random((32,32,32));q=p*f;i=np.floor(q).astype(int);u=q-i;u=u*u*(3-2*u);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+T[(i[...,0]+a)%32,(i[...,1]+b)%32,(i[...,2]+c)%32]*np.where(a,u[...,0],1-u[...,0])*np.where(b,u[...,1],1-u[...,1])*np.where(c,u[...,2],1-u[...,2])
    return o*2-1
def hand_sprite(w=300,h=300,ang=30,ext=2.55,off=(-.20,.08)):
    """fingers toward upper-left, dorsum to camera, forearm leaving lower right"""
    m,r,I=build();n=-I['n'];u=I['u'];R=np.stack([-u,np.cross(n,-u),n]);a=np.radians(-ang);Z=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);tilt=np.radians(-14);X=np.array([[1,0,0],[0,np.cos(tilt),-np.sin(tilt)],[0,np.sin(tilt),np.cos(tilt)]]);R=Z@X@R;c=I['wr']+u*.12
    Q,t,N,P=cast(m,R,c,ext,w,h) if False else cast(m,R,c-R.T@np.array([-off[0],off[1],0]),ext,w,h);cc=c-R.T@np.array([-off[0],off[1],0])
    M=t>=0;p=P@R+cc;A=ao(Q,t,N,P,.6,40);s=h/ext;T=lambda q:((np.asarray(q)-cc)@R.T)
    pix=lambda q:(T(q)[0]*s+w/2,-T(q)[1]*s+h/2)
    # bump: creases, veins, pores
    bump=.0016*vn(p,30,1)+.0012*vn(p,70,2);red=np.zeros((h,w));cre=np.zeros((h,w));nail=np.zeros((h,w));lun=np.zeros((h,w));ne=np.zeros((h,w))
    J=I['jp']
    for f in range(1,6):
        q=J[f]
        for j in((1,2) if f>1 else (1,2)):
            d=q[min(3,j+1)]-q[j-1];d=d/np.linalg.norm(d);x=p-q[j];al=x@d;rr=np.linalg.norm(x-al[...,None]*d,axis=-1);k=(rr<.16)
            for o_ in(-.030,-.012,.008,.026) if j==1 else(-.012,.008):
                side=np.cross(d,-I['n']);e=x@side;cre+=k*np.exp(-((al-o_-.22*e*e*(1 if o_>0 else -1)*4)/.0062)**2)*np.exp(-(e/.075)**2)*(1. if j==1 else .7)
            red+=k*np.exp(-(al/.07)**2)*.5
        d=q[3]-q[2];L=np.linalg.norm(d);d/=L;D=-I['nd'][f] if f>1 else None
        if f==1:
            D=-(I['n']*.72+I['lat']*(-.69));D-=d*(D@d);D/=np.linalg.norm(D)
        else:D-=d*(D@d);D/=np.linalg.norm(D)
        S=np.cross(d,D);x=p-q[2];al=x@d;e=x@S;up=x@D;W=.058 if f in(2,3,4) else .046 if f==5 else .070
        a0,a1=L*.22,L*.80;ca=(al-(a0+a1)/2)/((a1-a0)/2);ce=e/W;k=(np.abs(ca)**3.2+np.abs(ce)**2.6)**(1/2.9);reg=(up>.008)&(al>0)&(np.linalg.norm(x,axis=-1)<L*1.5)
        nail=np.where(reg&(k<1),f,nail);ne=np.where(reg&(k>=1)&(k<1.22),1,ne);lun=np.where(reg&(k<1)&(((ca+1.0)/.62)**2+(ce/.8)**2<1),1,np.where(reg&(k<1)&(ca>.80),2,lun))
        red+=(np.linalg.norm(p-q[3],axis=-1)<.12)*.35
        kq=np.linalg.norm(p-q[0],axis=-1);red+=np.exp(-(kq/.13)**2)*.45
    kn=I['kn'];wr=I['wr'];U,LA=I['u'],I['lat'];vein=np.zeros((h,w));x=p-wr;a_=x@U;b_=x@LA
    def poly(pts,wd,am):
        nonlocal vein
        for _ in range(3):
            q_=np.array(pts);pts=[tuple(q_[0])]+[tuple(z) for a,b in zip(q_,q_[1:]) for z in(a*.75+b*.25,a*.25+b*.75)]+[tuple(q_[-1])]
        for (a0,b0),(a1,b1) in zip(pts,pts[1:]):
            vx,vy=a1-a0,b1-b0;q=np.clip(((a_-a0)*vx+(b_-b0)*vy)/(vx*vx+vy*vy),0,1);d=np.hypot(a_-a0-vx*q,b_-b0-vy*q);vein=np.maximum(vein,am*np.exp(-(d/wd)**2))
    from numpy import interp
    G=lambda l:[tuple(np.array(v)) for v in l]
    poly([(.60,-.10),(.50,-.07),(.40,-.09),(.30,-.03),(.18,-.02),(.05,.03),(-.12,.02),(-.35,.07),(-.7,.05),(-1.2,.10)],.013,1.);poly([(.62,.07),(.52,.05),(.42,.08),(.32,.03),(.30,-.03)],.011,.8);poly([(.58,-.22),(.44,-.18),(.30,-.03)],.011,.7);poly([(.10,-.16),(-.1,-.14),(-.3,-.05),(-.5,-.10),(-.9,-.09),(-1.3,-.12)],.012,.8);poly([(.42,.08),(.2,.13),(0.,.13),(-.2,.12),(-.35,.07)],.010,.6)
    vein*=(N@np.array([0,0,1.])>.35)
    ht=bump+.009*vein-.016*np.clip(cre,0,1)+.012*(nail>0);ht=np.where(M,ht,0);gy,gx=np.gradient(gaussian_filter(ht,.55));N2=N.copy();N2[...,0]-=gx*s*.9;N2[...,1]+=gy*s*.9;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=np.array([-.45,.62,.64]);Lk/=np.linalg.norm(Lk);dif=np.clip(N2@Lk,-.2,1);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);sp=np.clip(N2@Hh,0,1)
    v=.10+.62*np.clip(dif*.85+.15,0,1)*(.35+.65*A)+.16*A+.10*np.clip(N2@np.array([.8,-.3,.3]),0,1)+.13*sp**22-.10*np.clip(cre,0,1)
    v+=.022*vn(p,6,5);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    base=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda');rd=hx('43101a 6e1f28 983638 ba4f49 d66c5e e98a76 f4a78e fac3a8 fedbc4 ffeee0');ve=hx('2c1624 40283c 58404e 745a62 8d7472 a88c80 bfa28e d3b89c e6cfb2 f8e4cc')
    n_=len(base);ix=np.clip(np.floor(np.clip(v,0,.999)*n_+bb*.62),0,n_-1).astype(int);im=base[ix]
    rm=np.clip(red,0,1)*.9+.18*vn(p,9,8);im=np.where((rm+bb*.7>.46)[...,None],rd[ix],im);im=np.where((vein+bb*.45>.50)[...,None],ve[ix],im)
    na=hx('8a3f42 b0605c cf8880 e6aca0 f4c9bc fce0d6 fff4ee ffffff');vi=np.clip(np.floor(np.clip(v*.86-.06+.22*sp**40,0,.999)*8+bb*.4),0,7).astype(int);k=nail>0;im[k]=na[vi][k];k2=lun==1;im[k2]=na[np.clip(vi+1,0,7)][k2];k3=lun==2;im[k3]=(246,226,208);k=(ne>0);im[k]=base[np.clip(ix-2,0,9)][k]
    # silhouettes and self-occlusion lines
    z=np.where(M,P[...,2],-9);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>.055);
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&~np.roll(M,(dy,dx),(0,1))
    im[e]=(52,16,24);return im.astype(np.uint8),M,pix,I
if __name__=='__main__':
    im,M,pix,I=hand_sprite();im[~M]=(12,90,86);cv2.imwrite('p.png',cv2.resize(im[...,::-1],None,fx=4,fy=4,interpolation=0))
