"""spongy bone in 3D: struts along the edges of a stretched cell foam; level 0 healthy .. 1 thin with beams missing. Perspective by warping before the ray caster."""
from geo import *
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
N_=(170,250,130);VX=.05                   # box in strut units: 6 x 9.5 x 7.5
def field(seed=4):
    r=np.random.default_rng(seed);sp=1.05;L=[n*VX for n in N_];g=np.stack(np.meshgrid(*[np.arange(-1,l/sp+1) for l in(L[0],L[1]/1.35,L[2])],indexing='ij'),-1).reshape(-1,3);p=(g+r.uniform(0,1,g.shape))*sp
    T=cKDTree(p);O=[np.empty(N_,np.float32) for _ in range(4)];yy,zz=np.meshgrid((np.arange(N_[1])+.5)*VX/1.35,(np.arange(N_[2])+.5)*VX,indexing='ij')
    for a in range(N_[0]):
        d,i=T.query(np.stack([np.full(yy.size,(a+.5)*VX),yy.ravel(),zz.ravel()],1),k=3);h=np.sort(i,1);pl=np.sort(i[:,:2],1)
        for o,x in zip(O,(d[:,2]-d[:,0],d[:,1]-d[:,0],((h[:,0]*73856093)^(h[:,1]*19349663)^(h[:,2]*83492791))%1009/1009.,((pl[:,0]*73856093)^(pl[:,1]*19349663))%997/997.)):o[a]=x.reshape(yy.shape)
    return O
F_=None
def mesh(lev):
    """struts lose girth with lev, the weak ones (u small) vanish first"""
    global F_
    if F_ is None:F_=field()
    e,w,u,v=F_;th=(.172-.066*lev)*(1+.25*(u-.5));go=np.clip((lev*.50-u)/.10,0,1);f=e-th*(1-go)+go*.10;plate=w-(.045-.07*lev)+np.where(v<.13,0,1.);f=np.minimum(f,plate);f=gaussian_filter(f.astype(np.float32),1.15)
    zl=5.6+1.25*gaussian_filter(np.random.default_rng(3).standard_normal(N_[:2]),9)*9*3.5*.6;zl=np.clip(zl,3.9,6.3);f=np.maximum(f,(((np.arange(N_[2])+.5)*VX)[None,None]-zl[...,None])*.35)
    f[[0,-1]]=1;f[:,[0,-1]]=1;f[:,:,[0,-1]]=1
    f=f.astype(np.float32);V,F,_,_=marching_cubes(f,0.);del f;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc;n=len(V);_,l=cc(coo_matrix((np.ones(len(F)),(F[:,0],F[:,1])),(n,n))+coo_matrix((np.ones(len(F)),(F[:,1],F[:,2])),(n,n)),False);c=np.bincount(l);F=F[c[l[F[:,0]]]>c.max()*.05];return (V+.5)*VX,F
BP=hx('1c0a10 3a1a1c 5e3428 86563a ac7c50 cca26c e2c48e f0dcb0 f9eed0 fffaec ffffff')
import gc
def shot(M,cam,yaw=0.,pitch=0.,f=3.0,sc=290.,w=300,h=520,aon=10,fog=(46,10,26)):
    """cam xyz in the box, looks along -z"""
    V,F=M;R=nview(yaw,pitch);Q=(V-np.array(cam))@R.T;z=-Q[:,2];k=(z>1.5)[F].all(1);k&=(np.abs(Q[:,0])<z*1.2+.6)[F].any(1);F=F[k];zz=np.maximum(z,.4);W_=np.stack([Q[:,0]/zz,Q[:,1]/zz,-np.log(zz)*1.0],1);m=trimesh.Trimesh(W_,F,process=False);m.remove_unreferenced_vertices()
    d=render([(m,None,BP,'skin','b')],dict(R=np.eye(3),c=np.array([0,0,0.]),ppm=sc),w,h,aon=aon,aol=.35,edge=.09,line=(20,3,10));Z=np.exp(-d['z']);return d['im'],d['m'],np.where(d['m'],Z,99).astype(np.float32),d['v'].astype(np.float32),d['e']
def tone(s,glow=(255,190,90)):
    im,m,Z,v,e=s;h,w=m.shape;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];y=np.arange(h)[:,None]/h
    bg=hx('12040e 1e0714 2e0b1c 420f24 5a162a 74202e');n=vn(np.stack([np.arange(w)[None]*np.ones((h,1)),np.arange(h)[:,None]*np.ones((1,w)),np.zeros((h,w))],-1),.02,5);b=bg[np.clip(((.55-.25*y+.10*n)*6+bb*.9-.4),0,5).astype(int)]
    k=np.clip((Z-3.4)/6.2,0,.90);k=np.floor(k*8+bb)/8;fogc=np.array([104,28,44]);a=im*(1-k[...,None])+fogc*k[...,None]*(.55+.6*v[...,None]);o=np.where(m[...,None],a,b);return np.clip(o,0,255).astype(np.uint8)

PK=lambda s:cv2.cvtColor(tone(s),cv2.COLOR_RGB2BGR)
if __name__=='__main__':
    t=time.time();C0=(4.25,6.25);D=dict(aon=9,sc=265.)
    if 'test' in sys.argv:
        M=mesh(0);o=[tone(shot(M,(*C0,12.2),**D)),tone(shot(M,(*C0,9.4),**D)),tone(shot(mesh(1),(*C0,9.4),yaw=-6,**D))];cv2.imwrite(HERE+'t/s.png',np.concatenate(o,1)[...,::-1]);print(time.time()-t);sys.exit()
    o=dict(fly=[],thin=[]);M=mesh(0)
    for i in range(16):k=i/15;o['fly'].append(tone(shot(M,(C0[0]-.5+.5*k,C0[1]+.5-.5*k,lp(12.2,9.4,k**.8)),yaw=8-8*k,**D)));print('f',i,time.time()-t,flush=True)
    for i in range(16):
        k=i/15;s=shot(mesh(.80*k),(*C0,9.4-.5*k),yaw=-7*k,**D);o['thin'].append(tone(s));gc.collect();print('t',i,time.time()-t,flush=True)
        if i in(0,15):o['Z%d'%i]=s[2]
    pickle.dump(o,open(A_+'scaf.pkl','wb'))
