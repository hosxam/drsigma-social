"""inside of the large bowel: C ray marcher + pixel colouring"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes,time
from scipy.ndimage import map_coordinates
HERE='/home/claude/px/vid/hiddenbump/'
L_=ctypes.CDLL(HERE+'tun.so');FP=np.ctypeslib.ndpointer(np.float32,flags='C');L_.render.argtypes=[FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,FP];L_.cen.argtypes=[ctypes.c_float,FP]
FOC=235.;CX,CY=150.,250.
def pars(bend=1,swell=0,s=0,ir=0,pz=8.3,pa=-2.6,clean=0,pile=1,pilez=1.55,pilea=2.35,sq=0,nf=0):
    a=np.zeros(40,np.float32);a[:12]=[bend,swell,s,ir,pz,pa,clean,pile,pilez,pilea,sq,nf];return a
def cen(p,z):
    o=np.zeros(24,np.float32);L_.render(p,np.array([0,0,0,1,0,0,0,1,0,0,0,1],np.float32),1,1,FOC,0,0,o);c=np.zeros(2,np.float32);L_.cen(float(z),c);return np.array([c[0],c[1],z],float)
def camera(p,z,ahead=1.3,off=(0,0),tgt=None,roll=0):
    c=cen(p,z)+np.array([*off,0]);q=cen(p,z+ahead) if tgt is None else np.asarray(tgt,float);f=q-c;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);cs,sn=math.cos(roll),math.sin(roll);r,u=r*cs+u*sn,u*cs-r*sn;return c,r,u,f
def proj(cm,q):
    c,r,u,f=cm;d=np.asarray(q,float)-c;z=d@f;return (CX+FOC*(d@r)/z,CY+FOC*(d@u)/z)
MUC=hx('16040a 340a14 5c1420 8a2830 b04840 cc6c56 e2927a f2b8a0 fbdac8 fff2ea')
PIL=hx('12041c 2a0a38 481454 682670 883c88 a4569c be78b0 d6a0c6 ecccde fff2f8')
POL=hx('200208 48060e 7a101a a82226 cc4032 e4684c f29470 fabe9c ffe2cc ffffff')
BAD=hx('14020a 340410 5c0a1c 861428 ae2438 cc4048 dc6a64 e69a88 f2cbb4 fff0e4')
n1=noise(256,512,3,4);n2=noise(256,512,1.2,7);n3=noise(256,512,9,2);n4=noise(256,512,5,12)
tx=lambda n,a,b:map_coordinates(n,[a%256,b%512],order=1,mode='wrap')
def shade(o,ir=0.,warm=1.,dark=0.):
    t,df,sp,m,z,a,ao,fc=[o[...,i] for i in range(8)];ah=a/(2*np.pi)*512;m=np.round(m).astype(int);fall=np.clip(1.25/(1+.10*t**2),0,1)
    v=(.05+.62*df*(.35+.65*ao)+.12*ao)*fall+.30*np.clip(sp,0,1)*fall
    v=np.where(v>.55,.55+.40*(1-np.exp(-(v-.55)/.40)),v)
    w=(t<7);ve=np.abs(tx(n1,z*42,ah)+.35*tx(n2,z*42,ah));vb=np.abs(tx(n4,z*36+40,ah*1.)+.2*tx(n2,z*36,ah))
    vm=v+(.028*tx(n2,z*70,ah)+.03*tx(n3,z*24,ah))*fall-(.10*(ve<.055)+.13*(vb<.035))*w*fall
    im=ramp(np.clip(vm,0,.99),MUC,.75)
    k=(m==1)|(m==2);u=tx(n1,z*62,ah*1.6);vp=v*.92+.07*fc*fall+.03*tx(n2,z*90,ah*1.4)*fall-.05*(np.abs(u)<.08)*fall;q=ramp(np.clip(vp,0,.99),PIL,.75);im[k]=q[k]
    k=(m==4);vp=v*.98+.02+.07*fc*fall
    if k.any():
        q=ramp(np.clip(vp-.05*ir,0,.99),POL,.8);q2=ramp(np.clip(vp-.06+.09*fc*fall,0,.99),BAD,.9);b=np.tile(B8+.5,(66,38))[:t.shape[0],:t.shape[1]];z_=b*.5+.5*(.5+.4*fc)<ir*1.05;q[z_]=q2[z_];im[k]=q[k]
    e=np.maximum(np.abs(np.diff(t,axis=0,prepend=t[:1])),np.abs(np.diff(t,axis=1,prepend=t[:,:1])));k=(e>.085*np.maximum(t,.8))&(t<8);im[k]=(18,3,10)
    mm=np.isin(m,(1,2)).astype(int)+2*(m==4);e2=(np.abs(np.diff(mm,axis=0,prepend=mm[:1]))+np.abs(np.diff(mm,axis=1,prepend=mm[:,:1])))>0;im[e2]=(im[e2]*.35).astype(np.uint8);return im.astype(np.uint8)
def rend(p,cm,ir=0.,w=300,h=520):
    o=np.zeros((h,w,8),np.float32);c=np.concatenate(cm).astype(np.float32);L_.render(p,c,w,h,FOC,CX,CY,o);return shade(o,ir),o
OFF0=np.array([.0,.0]);OFF1=np.array([.26,-.26])
def rideframe(u):
    """u 0..1 : past the pile, round the bend, to the wall that matters"""
    p=pars();z=lp(.15,6.55,u);k=ss(u,0,.10)*(1-ss(u,.25,.5));k2=ss(u,.62,1.);q=cen(p,8.3)+np.array([-.25,-.15,0]);a=cen(p,z+1.3);return rend(p,camera(p,z,off=OFF1*k,tgt=a*(1-k2)+q*k2))
def grow(s,ir):p=pars(s=s,ir=ir);return rend(p,camera(p,6.55,tgt=cen(p,8.3)+np.array([-.25,-.15,0])),ir)
def reveal(u):
    p=pars(bend=0,s=.62,ir=1,pz=4.1,pa=2.45,nf=1,pile=1.18);o=np.array([-.02,.02])*(1-u)+np.array([.36,-.40])*u;t=cen(p,2.0+1.8*u)+np.array([-.45,.42,0])*(1-.55*u);return rend(p,camera(p,lp(.02,.25,u),off=o,tgt=t),1)
def job(n):
    I=lambda r:r[0]
    if n=='enter':return [I(rend(pars(),camera(pars(),z))) for z in np.linspace(-1.0,.15,16)]
    if n=='swell':return [I(rend(pars(swell=s),camera(pars(),.15))) for s in np.linspace(0,1.25,8)]
    if n=='ride':return [I(rideframe(u)) for u in np.linspace(0,1,34)]
    if n=='grow':return [I(grow(s,i)) for s,i in [(x,0) for x in np.linspace(0,.24,8)]+[(x,0) for x in np.linspace(.28,.46,6)]+[(lp(.47,.60,k),k) for k in np.linspace(.12,1,8)]]
    if n=='clean':q=pars(clean=1,pile=0);return [I(rend(q,camera(q,z))) for z in np.linspace(.4,7.4,36)]
    if n=='reveal':return [I(reveal(u)) for u in np.linspace(0,1,20)]
if __name__=='__main__':
    if sys.argv[1]=='t':
        cv2.imwrite(HERE+'t/t.png',np.concatenate([rideframe(.12)[0],rideframe(.35)[0],grow(.24,0)[0],grow(.60,1)[0],reveal(0)[0],reveal(1)[0]],1)[...,::-1])
    else:
        for n in sys.argv[1:]:pickle.dump(job(n),open(HERE+f'a/t_{n}.pkl','wb'),4);print(n,flush=True)
