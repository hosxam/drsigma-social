"""real lungs and diaphragm inside a leather bellows: the floor of the bellows is the diaphragm"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from geochest import *
import organ
from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
HERE='/home/claude/px/vid/halfsentence/';t0=time.time();q_='q' in sys.argv
LNG=hx('300a16 521a28 78303c 9c464e bc605e d47c72 e69a8a f2b8a4 fad2c0 ffe8dc ffffff');DIA=hx('4a0610 6a0c16 8c1820 ac2a2a c84038 de5c4a ee7e64 f8a284 fec8a8 ffe6d2 ffffff')
LEA=hx('1a0a08 30140c 4a2012 662e18 844022 a2562e ba6e3e d08a54 e2aa74 f2cea0 fff0d6');WOOD=hx('24100a 40200e 5e3216 7c4820 9a602e b67a40 cc9456 deae72 ecc694 f6deba fdf2e0');BRS=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff');CART=hx('16303a 28505a 40727a 5e9498 80b2b2 a2cac6 c2ded8 dceeea f0f8f6 ffffff ffffff')
def df(b):
    n,m=diaph(0.,b)[0];v=np.asarray(m.vertices).copy();v[:,1]=v[:,1]+.012-.054*b-.010*b*np.clip((v[:,1]-.33)/.09,0,1)**.8;return trimesh.Trimesh(v,m.faces,process=False)
YT=.618;CZ=-.012
def grid(f,nu,nv):
    V=[f(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);return m
def leather(yb,b):
    """pleats, open in front (cut away); 9 folds between the top board and the floor board"""
    n=9;A0,A1=np.radians(48),np.radians(312)
    def f(u,v):
        a=A0+(A1-A0)*u;y=YT-.012+(yb+.010-YT+.012)*v;p=v*n;tr=1-abs((p%1)*2-1);dep=.026-.006*b;r=1+0*u;rx=.168+dep*(tr-.5)+.010*np.sin(np.pi*v);rz=.126+dep*(tr-.5);s,c=np.sin(a),np.cos(a);e=.80;return (rx*np.sign(s)*abs(s)**e,y,CZ+rz*np.sign(c)*abs(c)**e)
    return grid(f,150,n*8+1)
def board(y,h=.016,x=.188,z=.146):
    m=trimesh.creation.box(bounds=[[-x,y-h/2,CZ-z],[x,y+h/2,CZ+z]])
    for _ in range(5):m=m.subdivide()
    v=np.asarray(m.vertices).copy();r=.06;X=np.clip(np.abs(v[:,0])-(x-r),0,None);Z=np.clip(np.abs(v[:,2]-CZ)-(z-r),0,None);d=np.hypot(X,Z);k=np.where(d>r,r/np.maximum(d,1e-9),1);v[:,0]=np.where(X>0,np.sign(v[:,0])*((x-r)+X*k),v[:,0]);v[:,2]=np.where(Z>0,CZ+np.sign(v[:,2]-CZ)*((z-r)+Z*k),v[:,2]);return trimesh.Trimesh(v,m.faces,process=False)
cyl=lambda a,b,r,s=24:trimesh.creation.cylinder(radius=r,segment=[a,b],sections=s)
LN=[n for n,_ in organ._load('lung')]
def fr(b,aon=14,plain=0):
    D=df(b);yb=.341-.057*b;w_=np.asarray(D.vertices).copy();rim=np.clip((.36-.054*b-w_[:,1])/.05,0,1);w_[:,1]=w_[:,1]*(1-rim)+(yb+.012+np.maximum(w_[:,1]-.30+.054*b,0))*rim;D=trimesh.Trimesh(w_,D.faces,process=False)
    C=organ._C;C['dia']=[('dia',D)];C['lea']=[('lea',leather(yb,b))];C['b0']=[('b0',trimesh.util.concatenate([board(YT)]))];C['b1']=[('b1',board(yb-.002,.018))]
    C['noz']=[('noz',trimesh.util.concatenate([cyl((0,YT+.004,CZ+.01),(0,YT+.022,CZ+.01),.040),cyl((0,YT+.02,CZ+.01),(0,YT+.030,CZ+.01),.032)]))];C['ring']=[('ring',trimesh.util.concatenate([cyl((0,yb-.030,CZ+.150),(0,yb-.004,CZ+.150),.006)]))]
    I1=LinearNDInterpolator(w_[:,[0,2]],w_[:,1]);I2=NearestNDInterpolator(w_[:,[0,2]],w_[:,1])
    def cl(q):
        y=I1(q[:,[0,2]]);y=np.where(np.isnan(y),I2(q[:,[0,2]]),y);q[:,1]=np.maximum(q[:,1],y+.003);return q
    def f(v,n):
        if n in LN:
            k=np.clip((.56-v[:,1])/.18,0,1);s=1+.05*b*k;return cl(np.stack([v[:,0]*s,v[:,1]-.060*b*k,CZ+(v[:,2]-CZ)*(1+.06*b*k)],1))
        return v
    LL=[('lung','.',LNG,'lung'),('trachea','.',CART,'cartilage'),('bronchus','.',CART,'cartilage'),('dia','.',DIA,'tube'),('lea','.',LEA,'skin'),('b0','.',WOOD,'bone'),('b1','.',WOOD,'bone'),('noz','.',BRS,'cartilage')]
    d=organ.sprite(LL[:4] if plain else LL,300,520,ext=.70,cen=(0,.455,.0),yaw=-9,pitch=9,aon=aon,aol=.05,deform=f)
    nm=np.array(d['names']+['']);im=d['im'];X=d['P'];tr=nm[d['pid']]=='lea'
    k=(nm[d['pid']]=='b0')|(nm[d['pid']]=='b1');g=k&(np.sin(X[...,0]*60+9*np.sin(X[...,2]*22))>.86);im[g]=(im[g]*.8).astype(np.uint8)
    return dict(im=im,m=d['m'],dia=nm[d['pid']]=='dia',lung=np.isin(d['pid'],[i for i,n in enumerate(d['names']) if n in LN]),lea=tr,P=X.astype(np.float16),dome=[float(np.ravel(q)[0]) for q in d['pix'](np.array([.0,.375-.05*b,.09]))],floor=[float(np.ravel(q)[0]) for q in d['pix'](np.array([.0,yb,CZ+.15]))])
if __name__=='__main__':
    L=[fr(b,5 if q_ else 12) for b in np.linspace(0,1,2 if q_ else 11)];N=[fr(b,12,1) for b in np.linspace(0,1,1 if q_ else 7)];print(time.time()-t0)
    if not q_:pickle.dump(L,open(HERE+'a/bel.pkl','wb'));pickle.dump(N,open(HERE+'a/lun.pkl','wb'))
    o=[]
    for d in(L[0],L[-1],N[0],N[-1]):a=d['im'].copy();a[~d['m']]=(16,20,44);o.append(a)
    cv2.imwrite(HERE+'t/bel.png',cv2.resize(np.concatenate(o,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
