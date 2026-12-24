"""inside of the large bowel: C ray marcher + pixel colouring"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes,time
from scipy.ndimage import map_coordinates
HERE='/home/claude/px/vid/typingerror/'
L_=ctypes.CDLL(HERE+'gutc.so');FP=np.ctypeslib.ndpointer(np.float32,flags='C');L_.render.argtypes=[FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,FP];L_.cen.argtypes=[ctypes.c_float,FP]
FOC=235.;CX,CY=150.,250.;PZ=5.35;PA=1.25
K='s ir z a L lift scar pea px pz pr lr lh tilt sr dz'.split()
def pars(**k):
    d=dict(s=.165,ir=0,z=PZ,a=PA,L=.17,lift=0,scar=0,pea=0,px=.0,pz=PZ,pr=.175,lr=0,lh=.12,tilt=-.25,sr=.062,dz=0);d.update(k);p=np.zeros(40,np.float32);p[:len(K)]=[d[q] for q in K];return p
def cen(z):c=np.zeros(2,np.float32);L_.cen(float(z),c);return np.array([c[0],c[1],z],float)
def camera(z,ahead=1.3,off=(0,0),tgt=None,roll=0):
    c=cen(z)+np.array([*off,0]);q=cen(z+ahead) if tgt is None else np.asarray(tgt,float);f=q-c;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);cs,sn=math.cos(roll),math.sin(roll);r,u=r*cs+u*sn,u*cs-r*sn;return c,r,u,f
def proj(cm,q):
    c,r,u,f=cm;d=np.asarray(q,float)-c;z=d@f;return (CX+FOC*(d@r)/z,CY+FOC*(d@u)/z)
def at(h,tn=0,z=PZ,a=PA):
    c=cen(PZ);return np.array([c[0]+(1.195-h)*math.cos(a)-tn*math.sin(a),c[1]+(1.195-h)*math.sin(a)+tn*math.cos(a),z])
MUC=hx('16041a 380a26 681a38 96344c c05664 dc7a7c ee9f94 f9c2b0 ffe2d2 fffaf2')
POL=hx('220410 4e0a1c 821626 b02a34 d24a46 e86f5e f49a80 fcc4a8 ffe6d4 ffffff')
BAD=hx('180210 3a0620 640e30 8c1c3c b03446 cc5452 de7e6c eeaa90 f8d4bc fff4ea')
PEA=hx('0c2408 1a4410 2c661a 418a24 5cab30 7cc842 9fdd5e c4ee8a e6fabc fcffee')
WIR=hx('1a1c28 3c4254 6a7488 9aa6b6 c8d2da eef4f6 ffffff ffffff');SHE=hx('08182c 102e50 1c4c7c 2c70a8 4a98cc 80c2e4 c0e6f6 f4feff')
n1=noise(256,512,3,4);n2=noise(256,512,1.2,7);n3=noise(256,512,9,2);n4=noise(256,512,5,12)
tx=lambda n,a,b:map_coordinates(n,[a%256,b%512],order=1,mode='wrap')
def shade(o,ir=0.):
    t,df,sp,m,z,a,ao,fc=[o[...,i] for i in range(8)];ah=a/(2*np.pi)*512;m=np.round(m).astype(int);fall=np.clip(1.35/(1+.15*t**2),0,1)*(.50+.50*np.clip((t-.35)/1.1,0,1)**.8)
    v=(.06+.62*df*(.35+.65*ao)+.12*ao)*fall+.30*np.clip(sp,0,1)*fall
    v=np.where(v>.55,.55+.40*(1-np.exp(-(v-.55)/.40)),v)
    w=(t<7);ve=np.abs(tx(n1,z*42,ah)+.35*tx(n2,z*42,ah));vb=np.abs(tx(n4,z*36+40,ah)+.2*tx(n2,z*36,ah))
    vm=v+(.022*tx(n2,z*70,ah)+.03*tx(n3,z*24,ah))*fall-(.07*(ve<.05)+.10*(vb<.032))*w*fall
    im=ramp(np.clip(vm,0,.99),MUC,.75)
    k=m==8;q=ramp(np.clip(v+.10,0,.99),MUC,.75);im[k]=q[k]
    k=(m==3);q=ramp(np.clip(v-.02,0,.99),MUC,.75);im[k]=q[k]
    k=(m==4)
    if k.any():
        vp=v+.01+.06*fc*fall;q=ramp(np.clip(vp,0,.99),POL,.8);q2=ramp(np.clip(vp-.05+.08*fc*fall,0,.99),BAD,.9);b=np.tile(B8+.5,(66,38))[:t.shape[0],:t.shape[1]];z_=b*.5+.5*(.5+.4*fc)<ir*1.05;q[z_]=q2[z_];im[k]=q[k]
    for i,pl,g,f in((5,PEA,.05,.8),(6,WIR,.25,.9),(7,SHE,.12,.9)):
        k=m==i
        if k.any():q=ramp(np.clip(v+g,0,.99),pl,f);im[k]=q[k]
    e=np.maximum(np.abs(np.diff(t,axis=0,prepend=t[:1])),np.abs(np.diff(t,axis=1,prepend=t[:,:1])));k=(e>.085*np.maximum(t,.8))&(t<8)&(m!=6);im[k]=(20,3,14)
    mm=np.isin(m,(4,5,7))*m;e2=(np.abs(np.diff(mm,axis=0,prepend=mm[:1]))+np.abs(np.diff(mm,axis=1,prepend=mm[:,:1])))>0;im[e2]=(im[e2]*.35).astype(np.uint8);return im.astype(np.uint8)
def rend(p,cm,ir=0.,w=300,h=520):
    o=np.zeros((h,w,8),np.float32);c=np.concatenate(cm).astype(np.float32);L_.render(p,c,w,h,FOC,CX,CY,o);return shade(o,ir),o
OF=.64;HO=(OF*math.cos(PA)-.10,OF*math.sin(PA));HZ=4.40;TG=at(.50,.13)
HERO=camera(HZ,off=HO,tgt=TG)
PS=dict(L=.24,sr=.060)
def ride(u):
    """round the bend, up to the bump"""
    e=1-(1-u)**2.2;z=lp(2.35,HZ,e);k=ss(e,.35,1);return camera(z,off=(HO[0]*k,HO[1]*k),tgt=cen(z+1.3)*(1-ss(e,.15,.9))+TG*ss(e,.15,.9))
def away(u):
    e=u;z=lp(HZ,7.6,e);k=1-ss(e,0,.35);return camera(z,off=(HO[0]*k,HO[1]*k),tgt=cen(z+1.3)*ss(e,0,.35)+TG*(1-ss(e,0,.35)))
def st(s,ir=0):return dict(s=s,ir=ir,L=.24*ss(s,.05,.165)+.05*ss(s,.2,.4),sr=(.060+.06*ss(s,.18,.4))*ss(s,.03,.09))
def job(n):
    I=lambda p,c,ir=0:rend(p,c,ir)[0]
    if n=='hook':return [I(pars(pea=1,px=lp(1.5,.44,1-(1-cl((i-9)/12))**2),**PS),ride(cl(i/17))) for i in range(22)]
    if n=='grow':return [I(pars(**st(s)),HERO) for s in np.linspace(.0,.165,8)]+[I(pars(**st(lp(.165,.35,k),k**1.3)),HERO,k**1.3) for k in np.linspace(.1,1,10)]
    if n=='loop':
        o=[I(pars(lr=.26,lh=lp(.80,.13,ss(k,.25,1)),dz=lp(.62,0,ss(k,0,.8)),**PS),HERO) for k in np.linspace(0,1,10)]
        o+=[I(pars(lr=lp(.26,.075,k),lh=.13,**PS),HERO) for k in np.linspace(.2,1,5)]
        o+=[I(pars(lr=.05,lh=.13+.15*k,dz=1.5*k*k,lift=.02+1.25*k**1.5,scar=1,**PS),HERO) for k in np.linspace(.0,1,11)]
        return o+[I(pars(s=0,scar=k),HERO) for k in(1,.75,.5,.25,0)]
    if n=='away':return [I(pars(s=0),away(u)) for u in np.linspace(0,1,24)]
if __name__=='__main__':
    for n in sys.argv[1:]:
        t0=time.time();r=job(n);pickle.dump(r,open(HERE+f'a/t_{n}.pkl','wb'),4);k=max(1,len(r)//8);cv2.imwrite(HERE+f't/{n}.png',np.concatenate([x[::2,::2] for x in r[::k]],1)[...,::-1]);print(n,len(r),time.time()-t0,flush=True)
