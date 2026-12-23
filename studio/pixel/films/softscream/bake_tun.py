"""down the aorta, then the turn into the artery of the gut; it narrows (ray marched)"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import time
from scipy.ndimage import map_coordinates,gaussian_filter1d
A_='/home/claude/px/vid/softscream/a/'
# centre line of the way we take: straight down the aorta, then up and away through the branch
S=np.linspace(0,14,561)
def _path():
    ang=np.radians(46)*np.clip((S-4.0)/1.5,0,1);ang=ang*1.;yaw=.16*np.sin(S*.55)*np.clip((S-5.6)/2,0,1)
    d=np.stack([np.sin(yaw),-np.sin(ang),np.cos(ang)],1);d/=np.linalg.norm(d,axis=1,keepdims=True);p=np.cumsum(d,0)*(S[1]-S[0]);return p-p[0]
PA=_path();RAD=lambda s:np.interp(s,[0,3.6,4.6,5.4,7.0,8.4,9.6,10.6,14],[1.0,1.0,.80,.60,.55,.46,.39,.34,.30])
AXZ=np.array([0,0,1.])
# side branches : start on the path (or in the aorta), direction, radius
FK=[((0,0,1.7),(.95,-.1,.45),.30),((0,0,2.7),(-.95,.15,.4),.26)]
for s0,dr,r in((7.2,(.9,.25,.55),.26),(7.9,(-.9,.1,.6),.24),(9.0,(.8,-.5,.6),.20),(9.4,(-.8,.45,.6),.18)):
    i=int(s0/14*560);FK.append((tuple(PA[i]),dr,r))
def G(p,near):
    """>0 inside. near : indices of path samples to test"""
    q=PA[near];r=RAD(S[near]);a=q[:-1];b=q[1:];g=np.full(len(p),-9.)
    ab=b-a;L=(ab*ab).sum(1)
    for i in range(len(a)):u=np.clip(((p-a[i])@ab[i])/L[i],0,1);g=np.maximum(g,(r[i]*(1-u)+r[i+1]*u)-np.linalg.norm(p-a[i]-u[:,None]*ab[i],axis=1))
    def un(g,h,k):m=np.clip(.5+.5*(h-g)/k,0,1);return g*(1-m)+h*m+k*m*(1-m)
    g=un(g,.98-np.hypot(p[:,0],p[:,1])-9.*(p[:,2]<-1),.12)                          # the aorta goes on
    for a0,dr,r in FK:
        v=np.array(dr,float);v/=np.linalg.norm(v);q=p-np.array(a0);u=np.clip(q@v,0,5);g=un(g,r*(1-.05*u)-np.linalg.norm(q-u[:,None]*v,axis=1),.09)
    return g
X=(X_-150)/200;Y=(Y_-250)/200
PAL=hx('10040a 2a0a18 541426 8a2432 bc4440 de6e58 f49c78 ffcca4 fff0da')
n1=noise(256,512,3,4);n2=noise(256,512,1.3,7);n3=noise(256,512,8,2);tx=lambda n,a,b:map_coordinates(n,[a%256,b%512],order=1,mode='wrap')
def cam(s0):
    at=lambda s:np.array([np.interp(s,S,PA[:,i]) for i in range(3)]);c=at(s0);l=at(s0+1.25)-c;f=l/np.linalg.norm(l);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);return c,r,u,f
def frame(s0):
    c,r,u,f=cam(s0);rd=X[...,None]*r+Y[...,None]*u+f;rd/=np.linalg.norm(rd,axis=-1,keepdims=True);R=rd.reshape(-1,3);i0=max(0,int((s0-.6)*40));near=np.arange(i0,min(561,i0+300),14);t=np.full(len(R),.02);act=np.arange(len(R))
    for i in range(46):
        if not len(act):break
        g=G(c+R[act]*t[act][:,None],near);t[act]+=np.clip(g*.85,0,.9);act=act[(g>.006)&(t[act]<9)]
    p=c+R*t[:,None];e=.012;n=np.stack([G(p+np.array(d)*e,near)-G(p-np.array(d)*e,near) for d in((1,0,0),(0,1,0),(0,0,1))],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    ds=((p[:,None]-PA[near][None])**2).sum(-1);j=ds.argmin(1);sp_=S[near][j]+((p-PA[near][j])*np.stack([np.gradient(PA[near][:,k])/ (14/40) for k in range(3)],1)[j]).sum(1);ax=PA[near][j];q=p-ax;a=np.arctan2(q[:,1],q[:,0]);ah=a/(2*np.pi)*512
    z=sp_;rip=np.sin(z*26+1.2*tx(n1,z*40,ah))*.5+np.sin(ah*.32+2*tx(n3,z*20,ah))*.5
    L=-R*.8+np.array([-.45,-.60,-.15]);L/=np.linalg.norm(L,axis=-1,keepdims=True);n=n+(.13*rip*np.clip(1.6/(t+.4),0,1))[:,None]*R;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;df=np.clip((n*L).sum(-1),0,1);sp=df**26;fall=1/(1+.13*t**2)*np.clip(.24+.60*t,.36,1)
    v=(.10+.80*df)*fall+.075*np.sin(z*11+.8*tx(n3,z*20,ah))*fall+.20*sp*fall+.03*tx(n2,z*60,ah)*fall+.02
    v=v.reshape(H,W);T=t.reshape(H,W);im=ramp(np.clip(v,0,.99),PAL,.75);ed=np.abs(np.diff(T,axis=0,prepend=T[:1]))+np.abs(np.diff(T,axis=1,prepend=T[:,:1]));im[(ed>.16*np.maximum(T,.4))&(T<7)]=(10,3,10);return im.astype(np.uint8)
if __name__=='__main__':
    T0=time.time()
    if sys.argv[1]=='t':cv2.imwrite(A_+'../t/tun.png',np.concatenate([frame(z) for z in(.2,2.6,3.9,5.2,7.,9.)],1)[...,::-1]);print(time.time()-T0)
    else:
        o=[];zs=np.linspace(.1,9.3,72)
        for z in zs:o.append(frame(z))
        pickle.dump(dict(im=o,z=zs),open(A_+'tun.pkl','wb'),4);print(time.time()-T0)
