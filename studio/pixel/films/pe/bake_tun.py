"""ride down a branching lung artery that gets narrower (ray marched)"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import time
from scipy.ndimage import map_coordinates,gaussian_filter as gf
PC=lambda z:np.stack([.42*np.sin(.62*z)+.18*np.sin(1.3*z+1),.30*np.sin(.50*z+.8)],-1)
FK=[(2.6,(-.95,.25,.62),.70),(3.0,(.90,.55,.60),.50),(5.0,(.95,-.35,.60),.52),(5.35,(-.8,-.7,.60),.34),(6.9,(-.95,.30,.55),.37),(7.15,(.7,.8,.6),.26),(8.7,(.9,.2,.7),.24),(8.8,(-.8,-.45,.7),.22)]
def RZ(z):s=lambda a,b:np.clip((z-a)/(b-a),0,1)**2*(3-2*np.clip((z-a)/(b-a),0,1));return 1.0-.27*s(2.3,3.3)-.21*s(4.7,5.6)-.15*s(6.6,7.4)-.10*s(8.3,9.2)-.09*s(9.2,10.5)
def G(p):
    z=p[...,2];d=np.linalg.norm(p[...,:2]-PC(z),axis=-1);g=RZ(z)-d
    for zf,dr,r in FK:
        a=np.array([*PC(np.array(zf)),zf]);v=np.array(dr);v=v/np.linalg.norm(v);q=p-a;u=np.clip(q@v,0,5);e=np.linalg.norm(q-u[...,None]*v,axis=-1);h=r*(1-.05*u)-e;k=.10;m=np.clip(.5+.5*(h-g)/k,0,1);g=g*(1-m)+h*m+k*m*(1-m)
    return g
X=(X_-150)/215;Y=(Y_-250)/215
PAL=hx('0c0410 220a1c 48122c 7a1f3a ac3a48 d2645a ee9a7c fccca8 ffeeda')
n1=noise(256,512,3,4);n2=noise(256,512,1.3,7);n3=noise(256,512,8,2);tx=lambda n,a,b:map_coordinates(n,[a%256,b%512],order=1,mode='wrap')
def cam(z0):
    c=np.array([*PC(np.array(z0)),z0]);l=np.array([*PC(np.array(z0+1.5)),z0+1.5])-c;f=l/np.linalg.norm(l);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);return c,r,u,f
def frame(z0):
    c,r,u,f=cam(z0);rd=X[...,None]*r+Y[...,None]*u+f;rd/=np.linalg.norm(rd,axis=-1,keepdims=True);t=np.full(X.shape,.02);act=np.ones(X.shape,bool)
    for i in range(70):
        if not act.any():break
        g=G(c+rd[act]*t[act][:,None]);t[act]+=np.clip(g*.75,.0,.8);ii=np.argwhere(act);dn=(g<.004)|(t[act]>9);act[tuple(ii[dn].T)]=False
    p=c+rd*t[...,None];e=.012;n=-np.stack([G(p+np.array(d)*e)-G(p-np.array(d)*e) for d in((1,0,0),(0,1,0),(0,0,1))],-1)*-1;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    z=p[...,2];q=p[...,:2]-PC(z);a=np.arctan2(q[...,1],q[...,0]);ah=a/(2*np.pi)*512
    rip=np.sin(z*26+1.2*tx(n1,z*40,ah))*.5+np.sin(ah*.32+2*tx(n3,z*20,ah))*.5
    L=-rd*.8+np.array([-.45,-.60,-.15]);L/=np.linalg.norm(L,axis=-1,keepdims=True);n=n+(.13*rip*np.clip(1.6/(t+.4),0,1))[...,None]*rd;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;df=np.clip((n*L).sum(-1),0,1);sp=df**26;fall=1/(1+.13*t**2)*np.clip(.35+.75*t,.45,1)
    v=(.10+.80*df)*fall+.075*np.sin(z*11+.8*tx(n3,z*20,ah))*fall+.24*sp*fall+.03*tx(n2,z*60,ah)*fall+.02;ves=np.abs(tx(n1,z*34,ah)+.3*tx(n2,z*34,ah))<.07;v=v-.10*ves*fall
    im=ramp(np.clip(v,0,.99),PAL,.75);ed=np.abs(np.diff(t,axis=0,prepend=t[:1]))+np.abs(np.diff(t,axis=1,prepend=t[:,:1]));im[(ed>.16*np.maximum(t,.4))&(t<7)]=(10,3,10);return im
if __name__=='__main__':
    T0=time.time()
    if sys.argv[1]=='t':cv2.imwrite('/tmp/pe/t.png',np.concatenate([frame(z) for z in(.2,2.,4.,6.,7.9)],1)[...,::-1]);print(time.time()-T0)
    else:
        n=66;u=np.linspace(0,1,n);zs=.2+7.7*(1-(1-u)**1.55);o=[frame(z) for z in zs];pickle.dump(dict(im=o,z=zs),open('/home/claude/px/vid/pe/a/tun.pkl','wb'),4);print(time.time()-T0)
