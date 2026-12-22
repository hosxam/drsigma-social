import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
from scipy.ndimage import gaussian_filter as gf
X=(X_-150)/170;Y=(Y_-225)/170
rd=np.stack([X,Y,np.full(X.shape,1.05)],-1);rd/=np.linalg.norm(rd,axis=-1,keepdims=True)
def cx(z):return .30*np.sin(z*.42)*z/4,.22*np.sin(z*.37+.6)*z/4-.05*z/4*2
r=np.random.default_rng(12)

FZ=np.array([1.55,2.35,3.2,4.1,5.1,6.3,7.6])
def rad(z,a):
    w=1.0+.045*np.sin(3*a+.5)+.03*np.sin(z*2.1+a)
    for i,f in enumerate(FZ):
        g=np.exp(-((z-f-.06*np.sin(3*a+i))/.10)**2);w=w-g*(.30+.13*np.cos(3*a+i*1.1))
    return w
nzA=noise(256,512,3,4);nzB=noise(256,512,1.3,7);nzC=noise(256,512,9,2)
from scipy.ndimage import map_coordinates
def tex(n,z,a):return map_coordinates(n,[(z*60)%256,(a/(2*np.pi)*512)%512],order=1,mode='wrap')
def plaq(z,a,grow):
    h=np.zeros(z.shape);w=1+.13*tex(nzA,z,a)
    for (iy,ix,s,o) in PL:
        k=float(np.clip((grow*1.35-o)/.35,0,1))
        if k<=0:continue
        d=np.linalg.norm(p-p[iy,ix],axis=-1)/(s*k**.6)*w;h=np.maximum(h,np.clip(1-d**3,0,1)**.5*k)
    return h
def plaq_(z,a,grow):
    h=np.zeros(z.shape)
    for i,(pz,pa,s,o) in enumerate(PL):
        k=float(np.clip((grow*1.35-o)/.35,0,1))
        if k<=0:continue
        da=(a-pa+np.pi)%(2*np.pi)-np.pi;d=np.hypot((z-pz),da*.9)/(s*k**.6+1e-6);d=d*(1+.10*tex(nzA,z,a));h=np.maximum(h,np.clip(1-d**3,0,1)**.5*k)
    return h
# march once to the bare wall, plaques shade as bump
t=np.full(X.shape,.35)
for i in range(150):
    p=rd*t[...,None];ox,oy=cx(p[...,2]);qx,qy=p[...,0]-ox,p[...,1]-oy;R=np.hypot(qx,qy);a=np.arctan2(qy,qx)%(2*np.pi);g=rad(p[...,2],a)-R;t=np.where((g>.003)&(t<9),t+np.clip(g*.35,.002,.12),t)
p=rd*t[...,None];z=p[...,2];ox,oy=cx(z);a=np.arctan2(p[...,1]-oy,p[...,0]-ox)%(2*np.pi)
PL=[];tr=0
while len(PL)<95 and tr<4000:
    tr+=1;iy,ix=int(r.integers(4,H-4)),int(r.integers(4,W-4));s=r.uniform(.05,.115)*(.75+.22*z[iy,ix])
    if z[iy,ix]<5.5 and all(np.linalg.norm(p[iy,ix]-p[a_,b_])>.85*(s+s_) for a_,b_,s_,_ in PL):PL.append((iy,ix,s,r.uniform(0,1)))
print(len(PL))
def nrm(P):
    gx=np.gradient(P,axis=1);gy=np.gradient(P,axis=0);n=np.cross(gx,gy);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;s=np.sign((n*rd).sum(-1,keepdims=True));return -n*s
N0=nrm(np.stack([gf(p[...,i],.8) for i in range(3)],-1))
def frame(grow,sick):
    h=plaq(z,a,grow);P=p-rd*0;hh=gf(h,.6)
    gy,gx=np.gradient(hh);n=N0.copy();k=np.clip(3.2/ (z+.6),.4,3);n[...,0]-=gx*k;n[...,1]-=gy*k;n/=np.linalg.norm(n,axis=-1,keepdims=True)
    L=np.array([-.25,-.35,-1.]);l=-rd+np.array([-.30,-.42,-.1]);l/=np.linalg.norm(l,axis=-1,keepdims=True);df=np.clip((n*l).sum(-1),0,1);sp=df**40
    fall=1/(1+.10*z**2)*np.clip(.50+.42*(z-.3),.45,1.)
    e=np.abs(np.gradient(z,axis=0))+np.abs(np.gradient(z,axis=1));crease=np.clip(e*.9,0,1)
    v=(.08+.78*df)*fall+.34*sp*fall+.02*tex(nzB,z,a);v-=.16*np.clip((Y_-330)/190,0,1)
    ves=np.abs(tex(nzA,z*.8,a)+.25*tex(nzB,z,a))<.09
    pal=hx('16040c 360c18 621a28 963640 c65a58 e88a78 fab8a0 ffe6d4') if not sick else hx('16040a 3c0a10 741418 b02a26 d84c38 f07c58 ffb088 ffe4c8')
    w=v-(.09 if not sick else .04)*ves+(.05*tex(nzC,z,a) if sick else .03*tex(nzC,z,a));im=ramp(np.clip(w,0,.99),pal,.75)
    yp=hx('2c1c06 6a4c14 a88428 d8b84a f2dc82 fcf2bc fffdf0');k=h>.03;y=v*.80+.17+.05*tex(nzB,z,a)+.04*tex(nzA,z,a)-.26*np.clip(1-h/.6,0,1)-.10*(gx+gy>.12)+.14*(gx+gy<-.06)*0+.10*np.clip((gx+gy)*3,-.6,1);im[k]=ramp(np.clip(y,0,.99),yp,.7)[k]
    ed=(h<=.03)&(cv2.dilate((h>.03).astype(np.uint8),np.ones((3,3)))>0);im[ed]=(70,8,12)
    im[(crease>.35)&(z>1.2)]=(18,4,10);return im
if __name__=='__main__':
    fr=[frame(0,False)]+[frame(g,True) for g in np.linspace(.12,1,12)]
    pickle.dump(fr,open('/home/claude/px/vid/cdiff/assets_local/tunnel.pkl','wb'))
    cv2.imwrite('/tmp/cd/tun.png',cv2.resize(np.concatenate([fr[0],fr[5],fr[12]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
