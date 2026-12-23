"""the back of the throat, ray-marched. x + = viewer right = HIS LEFT = the bad side, always"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes
D_='/home/claude/px/vid/emptyfactory/'
_L=ctypes.CDLL(D_+'libthr.bin');_f=np.ctypeslib.ndpointer
def march(p=0.,both=0.,sway=0.,S=5.6,cx=0.,cy=-3.5,w=W,h=H):
    Z=np.zeros(w*h,np.float32);N=np.zeros(w*h*3,np.float32);A=Z.copy();I=np.zeros(w*h,np.int32);Q=N.copy();q=lambda a:a.ctypes.data_as(ctypes.c_void_p);F=ctypes.c_float
    _L.render(w,h,F(S),F(cx),F(cy),F(p),F(both),F(sway),q(Z),q(N),q(A),q(I),q(Q))
    return dict(Z=Z.reshape(h,w),N=N.reshape(h,w,3),A=A.reshape(h,w),I=I.reshape(h,w).astype(np.int8),Q=Q.reshape(h,w,3))
MU=hx('14040e 2c0a1a 4e1224 761e30 a0323e c24e50 dc7266 f09a84 fcc4a8 ffe8d4')
RD_=hx('1a030c 3a0816 640e1e 921a28 bc2c34 da4a46 f0705e fc9c80 ffc8a8 ffeedc')
TG=hx('1c0612 3c1022 642034 8e384a b45a62 d27e7e e8a49c f8c8b8 ffe6d8 fff6ee')
TT=hx('2a2230 5a5260 8c8488 bcb4ac dcd6c6 f0ebdc fbf8ee ffffff')
VE=hx('12040e 2a0a18 4a1020 6e1a2a 942c38 b4444a cc6660 e08c7c f2b8a0 ffe0cc')
def prep(d):
    """fixed parts that do not depend on the torch"""
    N,A,Q,I=d['N'],d['A'],d['Q'],d['I'];h,w=A.shape;gn=lambda s,k:noise(h,w,s,k)
    d['tex']=(.030*gn(1.0,3)+.045*gn(3.2,4)).astype(np.float32)
    x,y,z=Q[...,0],Q[...,1],Q[...,2]
    v=np.abs(np.sin(x*.42+1.4*np.sin(y*.33+.6)+.8*np.sin(x*.9+y*.6)))+np.abs(np.sin(y*.36+1.2*np.sin(x*.31)))*.35  # fine surface vessels
    d['ves']=(v<.055)&np.isin(I,(1,2,4,5,8));Zq=d['Z'];e=np.zeros((h,w),bool)
    for s in((0,1),(1,0),(0,-1),(-1,0)):e|=np.roll(Zq,s,(0,1))-Zq>2.4
    e[0]=e[-1]=0;e[:,0]=e[:,-1]=0;d['e']=e
    if 'red' not in d:d['red']=0
    return d
HB_=np.tile(B8,(66,38))[:H,:W]
def shade(d,t=0.,lx=0.,ly=2.,on=1.,rad=30.,red=(0,1.),amb=.30,cool=.0):
    """torch beam centre lx,ly (mm); red=(his right, his left) redness"""
    N,A,Q,I=d['N'],d['A'],d['Q'],d['I'];x,y,z=Q[...,0],Q[...,1],Q[...,2];L=np.stack([lx-10-x,ly+16-y,75-z],-1);L=L/np.linalg.norm(L,axis=-1,keepdims=True);nl=np.clip((N*L).sum(-1),0,1);Hh=L+np.array([0,0,1.]);Hh/=np.linalg.norm(Hh,axis=-1,keepdims=True);sp=np.clip((N*Hh).sum(-1),0,1)
    r=np.hypot(x-lx,(y-ly)*.92);b=np.clip(1.18-r/rad,0,1);b=b*b*(3-2*b);dep=np.clip((z+34)/46,0.12,1);k=on*b
    v=amb*A*(.35+.65*nl)*(.5+.5*dep)+k*(.12+.62*nl*(.25+.75*A))*(.42+.58*dep)+d['tex']*(.35+.65*k)+.10*(A-.6)*k
    wet=k*(sp**90*.42+.05*sp**16)+on*.05*sp**40;v=np.where(v>.62,.62+(v-.62)*.55,v)+wet
    pal=np.where(I==9,1,0);im=MU[np.clip(np.floor(np.clip(v,0,.999)*10+HB_*.95),0,9).astype(int)]
    ti=TG[np.clip(np.floor(np.clip(v,0,.999)*10+HB_*.95),0,9).astype(int)];im=np.where((I==9)[...,None],ti,im)
    rr=np.where(I==6,red[0],np.where(I==7,red[1],0.));g=lambda s:np.exp(-(((x-s*16)/11)**2+((y-3)/17)**2));rr=np.maximum(rr,.62*red[0]*g(-1)*(I!=9));rr=np.maximum(rr,.74*red[1]*g(1)*(I!=9));rr=np.where(I==5,np.maximum(rr,.9*red[1]),rr)
    ri=RD_[np.clip(np.floor(np.clip(v*.97,0,.999)*10+HB_*.95),0,9).astype(int)];im=np.where((rr>HB_+.5)[...,None],ri,im)
    k2=d['ves']&(v>.16)&(HB_<.28);im[k2]=(im[k2]*.74+np.array([150,16,34])*.16)
    k3=I==11;im[k3]=TT[np.clip(np.floor(np.clip(v*1.05+.12,0,.999)*8+HB_*.95),0,7).astype(int)][k3];im[d['e']]=(22,3,12);return im.clip(0,255).astype(np.uint8)
def px(x,y,z=2.,S=5.6,cx=0.,cy=-3.5):
    """mm to canvas"""
    k=150./(150.-z);tx=x*k;ty=(y+2)*k-2;return (W/2+(tx-cx)*S,H/2-(ty-cy)*S)
if __name__=='__main__':
    import time;t0=time.time();o=[]
    for p,b in((0,0),(0,1),(.5,.3),(1,.3)):d=prep(march(p,b));print(time.time()-t0);o.append(shade(d,red=(b,1 if p else b)))
    cv2.imwrite(D_+'t/thr.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
