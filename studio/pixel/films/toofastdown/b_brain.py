"""his brain with its arteries, seen from his right, then turning to the back. edges between artery areas come from the real named gyri"""
import sys;sys.path[:0]=['/home/claude/px/mesh']
import organ as O
from organ import *
import time;from scipy.spatial import cKDTree;from scipy.interpolate import splprep,splev
T0=time.time();ME='/home/claude/px/vid/toofastdown/';PPM=1500.
BR=[(n,m) for n,m in O._load('brain') if not re.search('ventricle|aqueduct|atrium',n)]
O._C['br']=BR
V={n:np.asarray(m.vertices) for n,m in BR};ctx=lambda rx:np.concatenate([v for n,v in V.items() if re.search(rx,n)])
CB=ctx('gyrus|gyri|pole|cuneus|lobule|operculum|plan');CB=CB[CB[:,0]<0]
PCA_=ctx('occipital|cuneus_|lingual|fusiform|inferior_temporal');PCA_=PCA_[(PCA_[:,0]<0)]
pre=ctx('precuneus');PCA_=PCA_[cKDTree(pre).query(PCA_)[0]>1e-6]
ACA_=ctx('superior_frontal|precuneus|supraparietal|frontal_pole');ACA_=ACA_[(ACA_[:,0]<0)&((ACA_[:,0]>-.026))]
al=np.concatenate([PCA_,ACA_]);MCA_=CB[cKDTree(al).query(CB)[0]>.0015]
kP,kA,kM=map(cKDTree,(PCA_,ACA_,MCA_));kS=cKDTree(CB)
print('bounds',CB.min(0).round(3),CB.max(0).round(3),len(PCA_),len(ACA_),len(MCA_))
# outer hull points, to lay arteries on the surface seen from outside
c0=np.array([-.012,.835,-.012])
def snap(p,lift=.0012):
    """push a rough point out along its ray from the middle of the hemisphere until it lies on the outer surface"""
    d=np.array(p)-c0;d/=np.linalg.norm(d);q=CB-c0;t=q@d;r=np.linalg.norm(q-t[:,None]*d,axis=1);k=(r<.0045)&(t>0);return c0+d*((np.quantile(t[k],.9) if k.any() else np.linalg.norm(np.array(p)-c0))+lift)
def spl(p,n=60,s=0):
    p=np.array(p,float);t,_=splprep(p.T,s=s,k=min(3,len(p)-1));return np.stack(splev(np.linspace(0,1,n),t),-1)
def tube(P,r,k=10):
    n=len(P);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.cross(T[0],[1,.1,.2]);W=[]
    for i in range(n):
        u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);a=np.linspace(0,2*np.pi,k,endpoint=False);W.append(P[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    F=[]
    for i in range(n-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[(a,b,a+k),(b,b+k,a+k)]
    return trimesh.Trimesh(np.concatenate(W),np.array(F),process=False)
def on(ps,n=60):
    """(z,y) list on the side of the hemisphere"""
    q=spl([(-.05,y,z) for z,y in ps],n);w=.0009*np.sin(np.linspace(0,1,n)*17+len(ps)+q[0,2]*300);q[:,1]+=w;s=np.array([snap(a) for a in q]);return gaussian_filter(s,(2.,0),mode='nearest')
R={}
R['ica']=(spl([(-.031,.694,.020),(-.034,.712,.012),(-.034,.735,.006),(-.030,.770,.002),(-.020,.790,.010),(-.014,.800,.026),(-.015,.812,.026)],70),[.0044,.0036,.0033])
R['mca']=(np.concatenate([spl([(-.015,.812,.026),(-.030,.817,.026),(-.047,.822,.022)],20)[:-1],on([(.022,.823),(.010,.829),(-.008,.837),(-.024,.846)],40)]),[.0030,.0026,.0020])
R['m1']=(on([(.018,.826),(.026,.842),(.030,.858),(.026,.874)]),[.0019,.0013,.0006]);R['m2']=(on([(.010,.829),(.010,.848),(.004,.866),(.002,.882)]),[.0019,.0013,.0006])
R['m3']=(on([(-.006,.836),(-.014,.854),(-.022,.870),(-.024,.884)]),[.0019,.0013,.0006]);R['m4']=(on([(-.022,.845),(-.034,.856),(-.046,.866),(-.052,.876)]),[.0018,.0012,.0006])
R['m5']=(on([(-.022,.845),(-.036,.843),(-.050,.842),(-.064,.844)]),[.0018,.0012,.0006]);R['m6']=(on([(.004,.832),(-.010,.822),(-.026,.818),(-.044,.822),(-.056,.826)]),[.0018,.0013,.0006])
R['m7']=(on([(.020,.825),(.036,.834),(.046,.846)]),[.0016,.0010,.0005]);R['m8']=(on([(.018,.822),(.006,.812),(-.008,.804)]),[.0016,.0010,.0005])
# behind: the posterior artery comes round from below; above: the anterior one comes over the edge
R['p1']=(on([(-.030,.790),(-.046,.795),(-.062,.804),(-.074,.816)]),[.0020,.0014,.0006]);R['p2']=(on([(-.046,.795),(-.056,.808),(-.064,.820),(-.070,.832)]),[.0014,.0010,.0005])
R['p3']=(on([(-.046,.795),(-.060,.797),(-.074,.802),(-.081,.808)]),[.0014,.0010,.0005])
ov=lambda z,n=30:np.array([snap((x,.90,z+(.006*u))) for u,x in zip(np.linspace(0,1,n),np.linspace(-.002,-.030,n))])
for i,z in enumerate((.040,.016,-.010,-.036)):R['a%d'%i]=(gaussian_filter(ov(z),(1.5,0),mode='nearest'),[.0015,.0011,.0005])
O._C['ves']=[(k,tube(*v)) for k,v in R.items()]+[('L'+k,tube(v[0]*np.array([-1,1,1]),v[1])) for k,v in R.items()]
E=[]
for n,m in O._load('eye'):
    if re.search('(?i)sclera_|cornea_|iris_|pupil_',n):
        q=m.copy();q.vertices=np.asarray(m.vertices)*[-1,1,1];q.faces=np.asarray(m.faces)[:,::-1];E.append((n,q))
O._C['eyeR']=E;print([n for n,_ in E])
nv=spl([(-.0345,.809,.0735),(-.030,.8075,.055),(-.018,.806,.034),(-.004,.806,.014)],40);O._C['onv']=[('onv',tube(nv,[.0022,.0022,.0020]))]
BRP=hx('26121c 482434 6c3a4c 8e525e b0707a cc9292 e2b2aa f0cec2 fae6da fff6ee ffffff')
kw=dict(cen=(0,.822,.004),w=300,h=380,ext=380/PPM,pitch=0)
def shot_(yaw,aon=14,pitch=0):
    k=dict(kw,yaw=yaw,pitch=pitch);b=sprite([('br','.',BRP,'brain')],aon=aon,aol=.012,edge=.0018,**k);g=sprite([('ves','.','artery','smooth')],aon=2,edge=.004,**k)
    nm=b['names'];P=b['P'];m=b['m'].copy();br=b['m'].copy();RR=nview(yaw,pitch);C0=np.array(kw['cen']);zb=np.where(m,(P-C0)@RR.T[:,2],-9);zg=np.where(g['m'],(g['P']-C0)@RR.T[:,2],-99);vi=g['m']&(zg>zb-.0075);ed=(cv2.dilate(vi.astype(np.uint8),np.ones((3,3)))>0)&~vi&br;b['im'][ed]=(b['im'][ed]*.42).astype(np.uint8);b['im'][vi]=g['im'][vi];m|=vi;X=P.copy();X[...,0]=-np.abs(X[...,0]);Q=X[br]
    dp,da,dm=kP.query(Q)[0],kA.query(Q)[0],kM.query(Q)[0];cbl=np.array([bool(re.search('cerebell|vermis|peduncle|pons|medulla|midbrain|cord',n)) for n in nm]+[False])[b['pid']]
    e=np.minimum(np.maximum(dp,dm),np.maximum(da,dm));z=np.zeros(m.shape,np.float32);z[br]=np.clip(1-(e-.004)/.011,0,1);z[cbl]=0;    # what stands next to an artery on the picture gets the value of its neighbours
    zz=cv2.dilate(z,np.ones((5,5)));z=np.where(vi,z*.9,z)
    oc=np.zeros(m.shape,np.float32);d=np.zeros(m.shape,np.float32);d[br]=np.linalg.norm(Q-np.array([-.022,.822,-.083]),axis=1);oc[br]=np.clip(1-(d[br]-.020)/.016,0,1);oc[cbl]=0
    f=b['pix'];px={}
    for n,(p,r) in R.items():
        x,y=f(p);dz=(p-np.array(kw['cen']))@RR.T[:,2];ix=np.clip(x.astype(int),0,299);iy=np.clip(y.astype(int),0,379);px[n]=np.stack([x,y,(dz>zb[iy,ix]-.0075)],1).astype(np.float32)
    print(yaw,round(time.time()-T0,1),flush=True);return dict(im=b['im'],m=m,ves=vi,zone=(z*255).astype(np.uint8),occ=(oc*255).astype(np.uint8),cbl=cbl&m,px=px,ter=None)
if __name__=='__main__' and 'eye' in sys.argv:
    D=pickle.load(open(ME+'a/brain.pkl','rb'));ey=sprite([('eyeR','.','sclera','smooth'),('onv','.','nerve','smooth')],aon=10,aol=.01,edge=.002,yaw=90,**kw);D['eye'].update(im=ey['im'],m=ey['m']);pickle.dump(D,open(ME+'a/brain.pkl','wb'),4);sys.exit()
if __name__=='__main__':
    Q_='q' in sys.argv
    if Q_:ys=[90,150]
    else:ys=list(np.linspace(90,152,16))
    F=[shot_(y,4 if Q_ else 14) for y in ys]
    sk=sprite([('skinm','.','skin','skin')],aon=2,yaw=90,**kw);ey=sprite([('eyeR','.','sclera','smooth'),('onv','.','nerve','smooth')],aon=10,aol=.01,edge=.002,yaw=90,**kw);RR=nview(90,0)
    D=dict(rot=F,skin=dict(m=sk['m'],z=np.where(sk['m'],(sk['P']-np.array(kw['cen']))@RR.T[:,2],-1).astype(np.float32)),eye=dict(im=ey['im'],m=ey['m'],c=np.ravel(np.stack(ey['pix'](np.array([[-.0365,.810,.083]])),-1)),disc=np.ravel(np.stack(ey['pix'](np.array([[-.033,.808,.058]])),-1))),yaws=ys)
    pickle.dump(D,open(ME+'a/brain%s.pkl'%('_t' if Q_ else ''),'wb'),4)
    o=[]
    for f in F[::1 if Q_ else 5]:
        a=f['im'].copy();a[~f['m']]=(20,24,60);b=a.copy();k=f['zone']>120;b[k]=(b[k]*.35+np.array([20,60,120])).astype(np.uint8);k=f['occ']>120;b[k]=(b[k]*.5+np.array([120,90,0])).astype(np.uint8);o+=[a,b]
    a=ey['im'].copy();a[~ey['m']]=(20,24,60);o.append(a);cv2.imwrite(ME+'t/brain.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
