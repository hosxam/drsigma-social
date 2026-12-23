"""inside of the colon, quiet: C ray marcher + colouring (patch, blue dye, lamp)"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes,time
from scipy.ndimage import map_coordinates
HERE='/home/claude/px/vid/quietpatch/'
L_=ctypes.CDLL(HERE+'tunq.so');FP=np.ctypeslib.ndpointer(np.float32,flags='C');L_.render.argtypes=[FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,FP];L_.cen.argtypes=[ctypes.c_float,FP]
FOC=235.;CX,CY=150.,250.;PZ,PA,PS_=5.08,1.12,1.18
def pars(on=1.,h=.045,lift=0.,hole=0.):
    a=np.zeros(40,np.float32);a[6]=1;a[12:18]=[PS_ if on else 0,PZ,PA,h,lift,hole];return a
def cen(p,z):
    o=np.zeros(24,np.float32);L_.render(p,np.array([0,0,0,1,0,0,0,1,0,0,0,1],np.float32),1,1,FOC,0,0,o);c=np.zeros(2,np.float32);L_.cen(float(z),c);return np.array([c[0],c[1],z],float)
def camera(p,z,ahead=1.3,off=(0,0),tgt=None,roll=0):
    c=cen(p,z)+np.array([*off,0]);q=cen(p,z+ahead) if tgt is None else np.asarray(tgt,float);f=q-c;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);cs,sn=math.cos(roll),math.sin(roll);r,u=r*cs+u*sn,u*cs-r*sn;return c,r,u,f
def proj(cm,q):
    c,r,u,f=cm;d=np.asarray(q,float)-c;z=d@f;return (CX+FOC*(d@r)/z,CY+FOC*(d@u)/z)
def ppos(p,k=1.):return cen(p,PZ)+k*1.06*np.array([math.cos(PA),math.sin(PA),0])
MUC=hx('1c0612 3e0c1c 6a1a2a 96303a be5048 da7660 ee9c80 f8bea0 fcdcc4 fff4e8')
INF=hx('1a0206 40060c 740a14 a4141c cc2a26 e64c36 f4744c fc9e70 ffc8a0 fff0dc')
VIO=hx('14041c 2e0a38 4c1656 6c2874 8c4090 a85ea6 c282ba d8a6cc ecccde fff2f6')
BLU_=hx('040a2c 0a1a54 123480 1c54a8 2e7ac8 509edc 7cbee8 a8d8f0 d2ecf6 f6fcff')
n1=noise(256,512,3,4);n2=noise(256,512,1.2,7);n3=noise(256,512,9,2);n4=noise(256,512,5,12)
tx=lambda n,a,b:map_coordinates(n,[a%256,b%512],order=1,mode='wrap')
def foot(z,a):
    da=(a-PA+np.pi)%(2*np.pi)-np.pi;u=(z-PZ)/(.40*PS_);w=da/(.46*PS_);th=np.arctan2(w,u);return np.hypot(u,w)/(1+.13*np.sin(3*th+.6)+.07*np.sin(5*th+2)),u,w
def shade(o,patch=1.,dye=0.,ir=0.,warm=1.,hole=0.,line=0.,sweep=None):
    t,df,sp,m,z,a,ao,fc=[o[...,i] for i in range(8)];ah=a/(2*np.pi)*512;fall=np.clip(1.25/(1+.10*t**2),0,1)
    v=(.06+.62*df*(.35+.65*ao)+.12*ao)*fall+.30*np.clip(sp,0,1)*fall;v=np.where(v>.55,.55+.40*(1-np.exp(-(v-.55)/.40)),v)
    w=t<6;ve=np.abs(tx(n1,z*42,ah)+.35*tx(n2,z*42,ah));vb=np.abs(tx(n4,z*36+40,ah)+.2*tx(n2,z*36,ah));d,u,wv=foot(z,a);IN=(d<1)&(patch>0)
    # crypt mouths: neat dots on healthy lining, long and disordered ones on the patch
    gz,ga=z*40,ah*.58;j=np.floor(gz);pit=np.hypot((gz-j-.5),((ga+.5*(j%2))%1-.5))<.27
    s1=np.sin(u*17+3.*np.sin(wv*5+1)+1.4*tx(n1,z*60,ah));wild=np.abs(s1)<.30
    near=np.clip((3.2-t)/1.6,0,1)
    vm=v+(.026*tx(n2,z*70,ah)*(.15+.85*near)+.03*tx(n3,z*24,ah))*fall-np.where(IN,0,.12*(ve<.055)+.14*(vb<.035))*w*fall*(1-.6*ir)-.06*(pit&~IN)*near*fall-np.where(IN,.10*wild*near*fall,0)-.03*IN
    vm=vm+ir*(-.06+.10*tx(n2,z*110,ah*1.6))*fall
    im=ramp(np.clip(vm,0,.99),MUC,.75);b=np.tile(B8+.5,(66,38))[:t.shape[0],:t.shape[1]]
    if ir>0:q=ramp(np.clip(vm,0,.99),INF,.8);k=b<ir;im[k]=q[k]
    q=ramp(np.clip(vm,0,.99),VIO,.8);amt=np.clip((1.04-d)/.16,0,1)*patch*(.62+.16*tx(n1,z*50,ah));k=b<amt;im[k]=q[k]
    if dye>0:
        # indigo carmine: washes along the wall, pools in the grooves and pits
        front=(b*.3+.85*(d*0+ (z-(PZ-2.6))/4.2)+.10*tx(n3,z*20,ah)) if sweep is None else sweep
        on=front<dye*1.35;pool=.40+.25*(1-ao)+.10*tx(n3,z*30,ah)+np.where(IN,-.20+.55*wild,.42*pit)*np.clip(near+.35,0,1)+.35*np.exp(-((d-1.03)/.07)**2)*(patch>0)
        q=ramp(np.clip(vm*.92+.02,0,.99),BLU_,.8);k=on&(b<pool);im[k]=q[k]
    e=np.maximum(np.abs(np.diff(t,axis=0,prepend=t[:1])),np.abs(np.diff(t,axis=1,prepend=t[:,:1])));k=(e>.085*np.maximum(t,.8))&(t<8);im[k]=(20,4,12)
    if hole>0:
        k=d<1;q=ramp(np.clip(v*.86+.07*tx(n1,z*46,ah)+.05*tx(n4,z*20,ah)-.16*np.exp(-((d-.93)/.09)**2)-.10*(vb<.05),0,.99),hx('3a2034 5c4460 7c7090 98a0b8 b4c6d4 cfe0e4 e8f2f0 fcfefa'),.8);im[k]=q[k];k=np.abs(d-1)<.028;im[k]=(120,48,72)
    return im.astype(np.uint8),d
def rend(p,cm,w=300,h=520,**k):
    o=np.zeros((h,w,8),np.float32);c=np.concatenate(cm).astype(np.float32);L_.render(p,c,w,h,FOC,CX,CY,o);im,d=shade(o,**k);return im,o,d
P0=pars()
def near(u):
    """approach: from far down the tunnel to above the patch"""
    z=lp(PZ-3.4,PZ-1.0,u);k=ss(u,.15,.9);a=cen(P0,z+1.3);return camera(P0,z,off=(-.16*k,-.30*k),tgt=a*(1-k)+ppos(P0,.95)*k)
def graze(u):
    z=lp(PZ-.92,PZ-.66,u);q=lp(PA+.60,PA+.50,u);o=.62*np.array([math.cos(q),math.sin(q)]);return camera(P0,z,off=o,tgt=ppos(P0,.98)+np.array([0,0,.12]),roll=-.5)
STAT=near(1.)
def job(n):
    if n=='ride':return [rend(P0,camera(P0,z),patch=0)[0] for z in np.linspace(-3.6,1.2,30)]
    if n=='hot':return [rend(P0,camera(P0,z),patch=0,ir=1.)[0] for z in np.linspace(-1.2,.9,10)]
    if n=='near':return [rend(P0,near(u))[0] for u in np.linspace(0,1,24)]
    if n=='graze':return [rend(P0,graze(u))[0] for u in np.linspace(.52,1.05,12)]
    if n=='far':return [rend(P0,camera(P0,z),patch=0)[0] for z in np.linspace(6.6,9.6,18)]
    if n=='dye':
        im,o,d=rend(P0,STAT);pickle.dump(dict(d=d.astype('f4'),o=o[...,:1]),open(HERE+'a/t_foot.pkl','wb'),4);return [shade(o,dye=k)[0] for k in np.linspace(0,1,16)]
    if n=='lift':
        r=[]
        for k in np.linspace(0,1,8):im,o,d=rend(pars(lift=.17*k),STAT,dye=1.,sweep=0.);r.append((im,d.astype('f4')))
        return r
    if n=='hole':im,o,d=rend(pars(on=1,h=0,hole=.03),STAT,patch=0,dye=1.,sweep=0.,hole=1);return [im]
if __name__=='__main__':
    if sys.argv[1]=='t':
        t0=time.time();Z=[rend(P0,graze(.5))[0],rend(P0,graze(0.))[0],rend(P0,near(.45))[0],rend(P0,near(1.))[0],rend(P0,graze(1.))[0],rend(P0,near(1.),dye=1.)[0],rend(pars(lift=.17),near(1.),dye=1.,sweep=0.)[0],rend(pars(h=0,hole=.03),near(1.),patch=0,dye=1.,sweep=0.,hole=1)[0]];print(time.time()-t0);cv2.imwrite(HERE+'t/t.png',np.concatenate([np.concatenate(Z[:4],1),np.concatenate(Z[4:],1)],0)[...,::-1])
    else:
        for n in sys.argv[1:]:pickle.dump(job(n),open(HERE+f'a/t_{n}.pkl','wb'),4);print(n,flush=True)
