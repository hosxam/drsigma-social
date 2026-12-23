import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes
HERE='/home/claude/px/vid/paperpouch/'
_l=ctypes.CDLL(HERE+'tun.so');FP=ctypes.POINTER(ctypes.c_float);fp=lambda a:a.ctypes.data_as(FP)
_l.render.argtypes=[FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,FP]
def cen(z):return np.array([.42*np.sin(.5*z+.4)+.15*np.sin(1.05*z),.34*np.sin(.4*z+1.7),z])
PAL=hx('16040a 340c14 5e1a22 8c3030 b44c42 d2705c e89a7e f6c0a2 ffe0c8 fff6ec');HOT=hx('1e0206 46060e 780e16 ac1a20 d8342c f25c40 ff8c60 ffb890 ffdcc0 fff4ea');DK=hx('0c0206 1e060c 380e16 561c22 74302e 92483e ae6452 c8846c dea88e f0ccb8')
_n=noise(512,512,2.4,5);_n2=noise(512,512,7,6)
PO=[(3.0,.45,.30),(4.1,2.6,.24),(5.1,.2,.24),(5.6,3.6,.22),(6.4,1.6,.24),(2.6,4.2,.17),(7.3,.6,.24),(7.0,3.2,.26),(8.3,2.2,.24)]
def frame(z0,air=1.,infl=0,look=1.3,off=(0,0),foc=205,po=PO,cyc=250):
    par=np.zeros(40,np.float32);par[0]=air;par[1]=infl;par[2]=len(po);par[3:3+3*len(po)]=np.array(po).ravel()
    c=cen(z0)+[off[0],off[1],0];f=cen(z0+look)-c;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);cm=np.array([*c,*r,*u,*f],np.float32);o=np.zeros((H,W,8),np.float32)
    _l.render(fp(par),fp(cm),W,H,foc,150,cyc,fp(o));t,df,sp,m,z,a,ao=[o[...,i] for i in range(7)]
    from scipy.ndimage import map_coordinates as mc;i=z*70;j=(a/(2*np.pi)+.5)*512;n=mc(_n,[i,j],order=1,mode='grid-wrap');n2=mc(_n2,[i,j],order=1,mode='grid-wrap')
    fall=1/(1+.075*t**2)*np.clip(.20+.42*t,0,1);v=(.13+.86*df)*fall*(.40+.60*ao)+.30*sp*fall+.028*n+.02*n2;v=np.clip(v,0,.99)
    im=ramp(v,PAL,.8).copy();q=ramp(np.clip(v*.62,0,.99),DK,.8);k=(m==1);im[k]=q[k]
    ves=(np.abs(n2+.5*n)<.032*np.clip(t,.6,2))&(mc(_n2,[i*.7+90,j+200],order=1,mode='grid-wrap')>.1)&(m==0)&(t<4.5)&(t>.7);im[ves]=(im[ves]*np.array([.80,.58,.62])).astype(np.uint8)
    if infl:q=ramp(np.clip(v*1.02,0,.99),HOT,.8);im[m==2]=ramp(np.clip(v*.75,0,.99),HOT,.8)[m==2];k=(m==3);im[k]=q[k]
    ed=np.abs(np.diff(t,axis=0,prepend=t[:1]))+np.abs(np.diff(t,axis=1,prepend=t[:,:1]));im[(ed>.12*np.maximum(t,.5))&(t<8)]=(16,3,10);return im.astype(np.uint8)
if __name__=='__main__':
    import time;T=time.time()
    if sys.argv[1]=='t':
        cv2.imwrite(HERE+'t/tun.png',np.concatenate([frame(1.2,0.),frame(1.2,.35),frame(1.2,.7),frame(1.2,1.,1),frame(2.2,1.,1),frame(2.9,1.)],1)[...,::-1]);print(time.time()-T)
    else:
        o=dict(blow=[frame(1.0+.5*k,k**1.1,1) for k in np.linspace(0,1,22)],calm=[frame(z,1.,0) for z in np.linspace(1.0,3.6,50)]);pickle.dump(o,open(HERE+'a/tun.pkl','wb'),4);print(time.time()-T)
