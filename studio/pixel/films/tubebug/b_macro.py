"""inside the cut-open tube: plastic trough, round germs in grape clusters, slime growing over them"""
from who import *
from skimage.measure import marching_cubes
Q.update(plas=hx('0c2a4a 134268 1c5e88 2c7ea6 46a0c0 6cbed4 98d8e4 c0ecf0 e0f8f8 f6fefe ffffff'),germ=hx('2a0428 500a48 7c1468 aa2484 d23c98 ec60aa fa8cc0 ffb8d6 ffe0ec ffffff ffffff'),slim=hx('1e2a04 3a4c08 5a7010 7e961c a4ba2c c4d648 dcec74 eef8a4 faffd4 ffffff ffffff'),anti=hx('6a2c04 9c4a08 cc7010 f09820 ffc04a ffdc88 fff0c4 ffffff'))
CAM=dict(R=rot(0,0,-16)@nview(-16,52),c=np.array([0,-.62,0.]),ppm=118.)
W_,H_=300,520
def trough(L=4.2):
    th=np.linspace(-1.75,1.75,60);z=np.linspace(-L,L,40);g=lambda r,fl:trimesh.Trimesh(np.array([[r*math.sin(a),-r*math.cos(a),q] for a in th for q in z]),np.array([f for i in range(59) for j in range(39) for f in ((i*40+j,i*40+j+1,(i+1)*40+j),(i*40+j+1,(i+1)*40+j+1,(i+1)*40+j))]),process=False)
    rim=[]
    for a in(-1.75,1.75):
        A=np.array([[r*math.sin(a),-r*math.cos(a),q] for r in(1.,1.22) for q in z]);rim.append(trimesh.Trimesh(A,np.array([f for j in range(39) for f in((j,j+1,40+j),(j+1,41+j,40+j))]),process=False))
    return [(g(1.,1),None,Q['plas'],'x','in'),(g(1.22,1),None,Q['plas'],'x','out'),(cat(*rim),None,Q['plas'][3:],'gloss','rim')]
r=np.random.default_rng(12);R0=.105
def wallpt(a,z,up=0.):return np.array([(1-up)*math.sin(a),-(1-up)*math.cos(a),z])
def cluster(a0,z0,n):
    P=[]
    for i in range(400):
        if len(P)>=n:break
        s=.10+.028*len(P);a=a0+r.normal(0,s);z=z0+r.normal(0,s);k=0.
        while k<.6:
            p=wallpt(a,z,R0*.92+k)
            if all(np.linalg.norm(p-q)>R0*1.72 for q in P):P.append(p);break
            k+=.02
    return P
CL=[cluster(-.10,.25,13),cluster(.55,-.75,9),cluster(-.62,-.55,9),cluster(.30,1.35,10),cluster(-.45,1.55,8)]
ORD=[]                    # first settlers, then the rest
for j in range(13):
    for c in CL:
        if j<len(c):ORD.append(c[j])
SP=trimesh.creation.icosphere(3)
def germs(n):
    v=[];
    for p in ORD[:n]:v.append(trimesh.Trimesh(SP.vertices*R0*np.array([1,1,1.03])+p,SP.faces,process=False))
    return (cat(*v),None,Q['germ'],'gloss','germ')
def slime(k):
    h=.045;lo=np.array([-1.15,-1.25,-1.7]);n=np.array([52,40,84]);ax=[lo[i]+np.arange(n[i])*h for i in range(3)];X,Y,Z=np.meshgrid(*ax,indexing='ij');f=np.zeros(X.shape)
    for i,p in enumerate(ORD):
        kk=np.clip(k*1.5-.35*(i%5)/5-.15*(i/len(ORD)),0,1);s=R0*(1.1+1.25*kk);f+=kk*np.exp(-((X-p[0])**2+(Y-p[1])**2+(Z-p[2])**2)/(2*(s*.75)**2))
    if f.max()<.5:return None
    f=np.where(np.hypot(X,Y)>1.06,0,f);v,F,_,_=marching_cubes(f,.42,spacing=(h,h,h));m=trimesh.Trimesh(v+lo,F[:,::-1],process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=3);return (m,None,Q['slim'],'gloss','slime')
def g_(d):
    m=d['m'];return dict(im=d['im'],m=m)
if __name__=='__main__':
    o={};T=trough();d=render(T,CAM,aon=16,aol=.9,edge=.05,line=(8,22,44));o['bg']=(d['im'],d['m']);zt=d['z']
    def over(part,al=.6,line=(40,4,40)):
        d=render([part],CAM,aon=12,aol=.35,edge=.05,line=line);m=d['m']&(d['z']>zt-.02);return d['im'],m
    o['g']=[over(germs(n)) for n in(3,5,10,18,30,len(ORD))]
    o['s']=[]
    for k in np.linspace(.15,1,12):
        s=slime(k);o['s'].append(over(s,line=(40,56,8)) if s else None);print(k,time.time()-t0,flush=True)
    o['pts']=proj(CAM,np.array(ORD))[:,:2];o['axis']=proj(CAM,np.array([wallpt(0,z,.45) for z in np.linspace(-3.4,3.4,30)]))[:,:2]
    # one free cluster, 8 turns, and one antibiotic bead
    fr=[];cl=[SP.vertices*R0+np.array(p) for p in((0,0,0),(.17,.06,.02),(.05,.17,.03),(-.12,.10,.05),(.09,.03,.17))]
    for j in range(8):
        a=rot(0,j*45,j*20);m=cat(*[trimesh.Trimesh(v@a.T,SP.faces,process=False) for v in cl]);d=render([(m,None,Q['germ'],'gloss','g')],dict(CAM,c=np.zeros(3)),80,80,aon=10,aol=.3,edge=.05,line=(40,4,40));fr.append(g_(d))
    o['free']=fr;pickle.dump(o,open(ME+'a/macro.pkl','wb'))
    b=np.full((520,300,3),(30,14,36),np.uint8);t=[]
    for gi,si in((1,None),(3,None),(5,3),(5,11)):
        a=b.copy();im,m=o['bg'];a[m]=im[m];im,m=o['g'][gi];a[m]=im[m]
        if si is not None:
            im,m=o['s'][si];q=(np.tile(B8+.5,(66,38))[:520,:300]<.62)|(im.sum(-1)>640);k=m&q;a[k]=im[k]
        t.append(a)
    cv2.imwrite(ME+'t/m.png',np.concatenate(t,1)[...,::-1])
