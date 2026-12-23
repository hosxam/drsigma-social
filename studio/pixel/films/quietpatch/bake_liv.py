import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/quietpatch/'
def bz(p,n=60):
    p=np.array(p,float);P=p
    for _ in range(4):P=np.concatenate([P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,3),P[-1:]])
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,L[-1],n);return np.stack([np.interp(q,L,P[:,i]) for i in range(3)],1),L[-1]
def tube(p,r0,r1,bead=0.,ph=0.,rf=None):
    C,Ln=bz(p);n=18;V=[];F=[];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    for i,(c,t) in enumerate(zip(C,T)):
        a=np.cross(t,[0,0,1.]);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a);u=i/(len(C)-1);r=r0+(r1-r0)*u
        if rf is not None:r=rf(u)
        if bead:s=u*Ln/.0125+ph;r*=1-bead*(.5+.5*np.cos(2*np.pi*s))**1.6+bead*.25*(.5-.5*np.cos(2*np.pi*s))
        th=np.linspace(0,2*np.pi,n,endpoint=False);V.append(c+r*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b))
    for j in range(len(C)-1):
        for i in range(n):x,y=j*n+i,j*n+(i+1)%n;F+=[[x,y,x+n],[y,y+n,x+n]]
    return trimesh.Trimesh(np.concatenate(V),np.array(F),process=False)
H_=(-.034,.372,.045)
TR=[([H_,(-.030,.350,.040),(-.022,.330,.034),(-.012,.312,.034)],.0042,.0036),
 ([H_,(-.052,.384,.046),(-.076,.394,.044),(-.098,.392,.040)],.0036,.0020),([(-.070,.392,.045),(-.086,.410,.046),(-.100,.428,.042)],.0024,.0013),([(-.070,.391,.045),(-.088,.374,.048),(-.104,.350,.046)],.0025,.0013),([(-.096,.392,.040),(-.112,.396,.040),(-.122,.386,.036)],.0019,.0010),([(-.089,.372,.048),(-.108,.374,.048),(-.118,.366,.044)],.0016,.0009),([(-.052,.384,.046),(-.056,.406,.050),(-.066,.432,.050)],.0019,.0010),
 ([H_,(-.016,.386,.052),(.006,.398,.056),(.028,.396,.060)],.0034,.0015),([(-.008,.391,.053),(-.004,.412,.056),(-.012,.434,.052)],.0021,.0010),([(.010,.399,.056),(.022,.412,.056),(.036,.418,.054)],.0018,.0009),([(.010,.399,.056),(.022,.384,.066),(.032,.370,.070)],.0017,.0009)]
def tree(b):return trimesh.util.concatenate([tube(p,a,c,b,i*.37) for i,(p,a,c) in enumerate(TR)])
gb=trimesh.util.concatenate([tube([(-.031,.356,.041),(-.044,.352,.048),(-.052,.344,.056)],.0022,.0026),tube([(-.050,.346,.055),(-.060,.332,.064),(-.070,.306,.072)],0,0,rf=lambda u:max(.0002,.0125*np.sin(np.pi*min(1,.10+u*.90))**.62*(.45+.55*u) if u<.99 else .0004))])
K=dict(w=300,h=520,ext=.37,cen=(-.036,.372,.03),yaw=-4,pitch=3)
DU=hx('0a2206 143c0c 225a14 367c1e 52a02c 74c040 9ad85e bcea84 dcf6b4 f4ffe0 ffffff')
out={}
for n,L in dict(liv=[('liver','.','liver','lobe')],pan=[('pancreas','.','pancreas','lobe')]).items():out[n]=sprite(L,aon=16,**K)
for n,b in(('d0',0.),('d1',.62)):
    O._C['duct']=[('duct',tree(b))];O._C['gb']=[('gb',gb)];out[n]=sprite([('duct','.',DU,'wet'),('gb','.',DU,'wet')],aon=14,**K)
pickle.dump({k:dict(im=v['im'],m=v['m']) for k,v in out.items()},open(HERE+'a/liv.pkl','wb'),4);show([out[k] for k in('liv','pan','d0','d1')],HERE+'t/liv.png',k=1)
