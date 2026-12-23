"""close-up of the real sigmoid; little pouches push out in rows; one gets inflamed"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/paperpouch/'
K=dict(w=300,h=520,ext=.245,cen=(.048,.098,.03),yaw=14,pitch=6)
D='sigmoid|descending|rectum'
b=sprite([('colon',D,'colon','haustra')],aon=22,**K);R=b['view']['R'];X,m=b['P'],b['m']
# normals from the position map
P=X.astype(float);gx=np.gradient(gaussian_filter(P,(2,2,0)),axis=1);gy=np.gradient(gaussian_filter(P,(2,2,0)),axis=0);N=np.cross(gx,gy);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12;N=np.where((N@R[2])[...,None]<0,-N,N)
def pick(pts):
    o=[]
    for x,y,r in pts:
        if not m[y,x]:print('off',x,y);continue
        o.append((P[y,x],N[y,x],r))
    return o
if 'see' in sys.argv:
    a=b['im'].copy();a[~m]=(13,17,25)
    for i in range(0,300,50):a[:,i]=(80,80,120)
    for i in range(0,520,50):a[i]=(80,80,120)
    cv2.imwrite(HERE+'t/col.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0));sys.exit()
PTS=eval(open(HERE+'pts.txt').read());Q=pick(PTS)
ico=trimesh.creation.icosphere(subdivisions=4)
from scipy.interpolate import PchipInterpolator as PI
_h=np.array([-.38,-.18,.08,.32,.60,.95,1.30,1.58,1.74,1.80]);_r=np.array([1.12,1.02,.90,.80,.86,1.0,.93,.66,.34,.0]);_u=np.linspace(0,1,10);UU=np.linspace(0,1,34);PH,PR=PI(_u,_h)(UU),PI(_u,_r)(UU)
def pouch(p,n,r,k,sw=1.,seed=0):
    """flared foot that melts into the wall, narrow neck, round bulb; k 0..1 grown"""
    t=np.cross(n,[.3,.9,.2]);t/=np.linalg.norm(t);c=np.cross(n,t);th=np.linspace(0,2*np.pi,40,endpoint=False);V=[];F=[];g=.25+.75*k
    for a,(h,q) in enumerate(zip(PH,PR)):
        hh=h*r*(k if h>0 else 1)*(1+.12*(sw-1)*3);w=q*r*g*(sw if h>.3 else 1);w=w*(1+.05*np.sin(th*3+seed)+.04*np.sin(th*2+seed*2+h*3));V.append(p+n*hh+np.outer(w*np.cos(th),t)+np.outer(w*np.sin(th),c))
        if a:
            for i in range(40):A,B,=(a-1)*40+i,(a-1)*40+(i+1)%40;F+=[[A,B,A+40],[B,B+40,A+40]]
    m=trimesh.Trimesh(np.concatenate(V),np.array(F),process=False);m.fix_normals();return m
def shot(k,infl=0.,sw=1.):
    O._C['po']=[('po%02d'%i,pouch(p,n,r,min(1,max(0,k*1.6-.6*((i*5)%len(Q))/len(Q))),sw if i==0 else 1.,i*1.7)) for i,(p,n,r) in enumerate(Q)]
    L=[('colon',D,'colon','haustra')]
    if k>0:L+=[('po','po(?!00)','colon','wet'),('po','po00','inflamed' if infl else 'colon','wet')]
    d=sprite(L,aon=16,edge=.003,**K);return {a:d[a] for a in('im','m')}
if __name__=='__main__':
    o=dict(grow=[shot(k) for k in np.linspace(0,1,9)],hot=[shot(1,1,s) for s in(1.,1.10,1.22,1.32)],pts=[(x,y) for x,y,_ in PTS]);pickle.dump(o,open(HERE+'a/sig.pkl','wb'));show([o['grow'][4],o['grow'][8],o['hot'][3]],HERE+'t/col.png',k=2)
