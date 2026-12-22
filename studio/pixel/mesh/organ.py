"""Ray-traced pixel organ sprites in the same look as the approved heart.
sprite([...layers], w,h, ext, cen, yaw,pitch) -> dict(im=uint8 RGB h,w,3; m=bool mask; pid=part index per pixel (-1 none); names=[...]; P=body coords per pixel; pix=fn(body xyz)->pixel)
layer = (file, regex, palette, style[, transform]) ; file in hra/*.glb ; style: smooth, lobe, tube, haustra, bone, brain, skin, wet, cartilage
All HRA male organs share ONE body frame (metres, x left+, y up, z front), so organs line up when drawn together."""
import re,os,sys,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh')
from rt import *
from skin import vn,B8,hx
from scipy.ndimage import gaussian_filter
P_=dict(
 lung=hx('1c0a14 3a1424 5a2234 7c3444 a04e58 c06c70 d88c8a eaaca4 f6cabe ffe4d8 ffffff'),
 lungsick=hx('140c18 281a2e 3e2a42 564058 70586e 8a7284 a48e9a bca9b0 d2c4c6 e8dedc ffffff'),
 gut=hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade ffffff'),
 colon=hx('280a12 4c1622 742a30 9c4440 bc6454 d2866c e4a488 f0c0a4 f8d8c0 ffecdc ffffff'),
 inflamed=hx('30040a 5c0812 8c0e1a b81c22 dc3428 f05a3c fc8258 ffaa80 ffd0a8 ffecd0 ffffff'),
 dead=hx('0a060c 180e1a 281a28 3a2838 4e3848 624c5a 78626e 907a84 a8949c c4b4b8 e4dada'),
 liver=hx('16040a 300a10 4e1218 6e1e20 8c302a a64636 bc6248 d08264 e2a688 f2ccb4 ffffff'),
 spleen=hx('14040e 2c0a1e 481430 642042 803052 9a4664 b26078 c87e90 dca0ac eec6ca ffffff'),
 pancreas=hx('3a1808 663010 8e4c1e b06a32 cc8a4c dfa86a eec48c f8dcb0 ffeed2 fffaee ffffff'),
 brain=hx('2a1018 4e2230 763c48 9c5a62 be7c7e d69c98 e8bab2 f4d4ca fce8de fff6f0 ffffff'),
 nerve=hx('3a2608 644414 8e6824 b48e3c d2b05c e6cc80 f4e2a8 fcf0cc fffaea ffffff ffffff'),
 bone=hx('2e2418 544632 7c6a4e a08e6c beae8a d6c8a6 e8dec2 f4eeda fcf8ec ffffff ffffff'),
 cart=hx('1c2c34 34505a 547680 789aa2 9cbac0 bcd4d6 d6e8e8 eaf6f4 f8fefc ffffff ffffff'),
 artery=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6 ffffff'),
 vein=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff'),
 uterus=hx('240814 461022 6e1e34 963448 b8505e d07076 e29290 f0b4ac fad2c8 ffeae2 ffffff'),
 skin=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff'),
 skindark=hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4 ffffff'),
 sclera=hx('3a2c34 645058 8c7a80 b0a2a4 ccc2c0 e0d8d4 eeeae4 f8f6f2 ffffff ffffff ffffff'),
 iris=hx('1a0e06 341e0c 543414 764e1e 966c2c b48a40 cca65a e0c27c f0dca4 fcf2d2 ffffff'))
def nview(yaw,pitch,roll=0):
    y,p,r=np.radians([yaw,pitch,roll]);return np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]])@np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
_C={}
def _load(f):
    if f not in _C:_C[f]=load('hra/%s.glb'%f if os.path.exists('hra/%s.glb'%f) else f)
    return _C[f]
def names(f):return [n for n,_ in _load(f)]
def sprite(layers,w=270,h=420,ext=.2367,cen=(.008,.4877,.03),yaw=-8,pitch=4,roll=0,aon=24,aol=.03,seed=0,gain=1.,outline=(20,3,10),deform=None,edge=.0045):
    V=[];F=[];M=[];o=0;PL=[];ST=[];NM=[]
    for L in layers:
        f,rx,pal,st=L[:4];tf=L[4] if len(L)>4 else None
        for n,m in _load(f):
            if not re.search(rx,n):continue
            v=np.asarray(m.vertices,float);
            if tf is not None:v=tf(v)
            if deform is not None:v=deform(v,n)
            V.append(v);F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),len(PL)));o+=len(v);PL.append(P_[pal] if isinstance(pal,str) else pal);ST.append(st);NM.append(n)
    assert V,'no parts matched';V=np.concatenate(V);F=np.concatenate(F);M=np.concatenate(M);R=nview(yaw,pitch,roll);c=np.array(cen,float)
    I,t,N,P=cast(trimesh.Trimesh(V,F,process=False),R,c,ext,w,h);H=t>=0;mt=np.where(H,M[t],-1);X=P@R+c;s=h/ext;ac=ao(I,t,N,P,aol,aon,seed)
    nz=vn(X,300,21);n1=vn(X,120,3);n2=vn(X,520,17);ht=np.zeros((h,w));tint=np.zeros((h,w))
    for i,st in enumerate(ST):
        k=mt==i
        if not k.any():continue
        if st=='smooth':q=.00006*nz
        elif st=='wet':q=.00012*nz+.00008*n1
        elif st=='lobe':
            q=.00010*nz+.00006*n2;tint+=k*(.05*n1)
        elif st=='lung':
            a=vn(X,210,5);q=.00012*n2;net=np.abs(a);tint+=k*(-.13*(net<.07)+.03*n1-.05*(vn(X,420,8)>.55))
        elif st=='haustra':q=.00022*np.sin(X[...,1]*330+X[...,0]*330+n1*2)+.0001*nz;tint+=k*.03*n1
        elif st=='tube':q=.00012*np.sin((X[...,0]+X[...,1]*1.2)*520+n1*3)+.0001*nz
        elif st=='brain':q=.00010*n2+.00005*nz;tint+=k*(.03*n1)
        elif st=='bone':q=.00016*n2+.00010*nz;tint+=k*(.03*n1-.05*(n2>.6))
        elif st=='cartilage':q=.00008*nz
        elif st=='skin':q=.00005*n2;tint+=k*.02*n1
        else:q=0*nz
        ht=np.where(k,q,ht)
    gy,gx=np.gradient(gaussian_filter(ht,.45));N2=N.copy();N2[...,0]-=gx*s;N2[...,1]+=gy*s;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);df=np.clip(N2@Lk,0,1);sp=np.clip(N2@Hh,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1)
    v=.07+.56*df*(.30+.70*ac)+.12*ac+.20*rim;gl=np.zeros((h,w));
    for i,st in enumerate(ST):gl=np.where(mt==i,{'bone':.10,'skin':.08,'lung':.16,'cartilage':.22}.get(st,.34)*sp**60+.05*sp**12,gl)
    v=(v+gl+tint)*gain;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    for i,p in enumerate(PL):
        k=mt==i;im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.75),0,len(p)-1).astype(int)][k]
    z=np.where(H,P[...,2],-9);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=H&(np.roll(z,(dy,dx),(0,1))-z>edge*ext/.2367)
    im[e]=outline
    def pix(q):q=(np.asarray(q,float)-c)@R.T;return q[...,0]*s+w/2,h/2-q[...,1]*s
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=H,pid=mt,names=NM,P=X.astype(np.float32),view=dict(R=R,c=c,s=s,w=w,h=h),pix=pix)
def save(name,d):
    d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(f'/home/claude/px/assets/{name}.pkl','wb'))
def show(ds,f='p.png',bg=(13,17,25),k=2):
    o=[]
    for d in ds:a=d['im'].copy();a[~d['m']]=bg;o.append(a)
    H_=max(a.shape[0] for a in o);o=[np.pad(a,((0,H_-a.shape[0]),(0,4),(0,0))) for a in o];cv2.imwrite(f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
