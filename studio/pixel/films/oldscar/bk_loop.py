"""the loop, its mesentery and the band : value / id / attribute maps, colour is chosen live"""
import sys,math;sys.path.insert(0,'/home/claude/px/vid/oldscar')
from rend import *
import time
A_='/home/claude/px/vid/oldscar/a/'
YB=262.;XM=158.
GUT,DUM,D2,MES,BAND,NB=1,2,3,4,5,6
def line(yb,neck,dx,hb,h0=52.):
    """centre line of the hanging loop: down the left limb, round the bottom, up the right limb"""
    ya=yb-hb;y=np.linspace(-70,ya,260);w=np.clip((y+70)/(ya+70),0,1)
    h=lerp(h0+6*np.cos(y/60.),hb,ss(y,ya-120,ya))-neck*(h0-27)*np.exp(-((y-YB)/40.)**2)
    xm=XM+dx*ss(y,-60,ya)+9*np.sin(y/62.+.4);th=np.linspace(0,np.pi,150)[1:-1];xb=xm[-1];hb_=h[-1]
    L=np.stack([xm-h,y],1);R=np.stack([xm+h,y],1)[::-1];B=np.stack([xb-hb_*np.cos(th),ya+hb*np.sin(th)],1);P=np.concatenate([L,B,R]);P=np.stack([gf(P[:,i],7,mode='nearest') for i in(0,1)],1)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=520;u=np.linspace(0,d[-1],n);P=np.stack([np.interp(u,d,P[:,i]) for i in(0,1)],1);return P,u,np.arange(n)/(n-1)
lerp=lambda a,b,k:a+(b-a)*k
def shape(yb=215.,neck=0.,dx=0.,hb=50.,under=0.,sw=0.,pin=0.,tr=0.,wave=None,seed=0):
    """yb bottom of the loop centre line; under 0 in front .. 1 behind; sw swelling above / collapse below; pin tightness; tr swelling of the trapped part"""
    P,s,q=line(yb,neck,dx,hb);x,y=P.T;left=q<.5
    below=ss(y,YB-14,YB+14) if yb>YB+20 else 0*y
    rU=lerp(25.,45.,sw);rD=lerp(25.,12.5,sw);rT=lerp(25.,37.,tr);k=ss(q,.46,.54)
    r=np.where(left,rU,rD)*(1-below)+rT*below
    if yb>YB+20:r=r*(1-below*0)-0
    pg=np.exp(-((y-YB)/(15.+6*sw))**2)*pin;r=r*(1-pg)+(12.5-3*(~left))*pg
    if wave is not None:r=r*(1-.42*np.exp(-((s-wave)/17.)**2))
    r=gf(r,3,mode='nearest');r=r*(1+.030*np.sin(s/8.3+1)+.03*np.sin(s/21.))
    z=lerp(6.,-(r+7.),under)-6*(q>.5);z=gf(z,4,mode='nearest');return np.stack([x,y,z],1),r,s,q
def bandline(push=0.,x0=22.,x1=286.):
    x=np.linspace(x0,x1,150);u=(x-x0)/(x1-x0);y=YB-6+16*u+3*np.sin(u*3.1)*(1-min(1,abs(push)*2))+push*14*np.exp(-((x-XM)/60.)**2);z=10*np.sin(np.pi*u);return np.stack([x,y,z],1),u
def one(aon=16,band=True,push=0.,**kw):
    S=Scene();C,r,s,q=shape(**kw);n=len(C);T=np.gradient(C,axis=0);T[:,2]*=.3;T/=np.linalg.norm(T,axis=1,keepdims=True);up=np.array([0,0,1.]);a=np.cross(T,up);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);th=np.linspace(0,2*np.pi,41);cr=1+.035*np.sin(th*2+s[:,None]/30);R_=r[:,None]*cr
    P=C[:,None]+(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])*R_[...,None];A=np.zeros(P.shape[:2]+(4,));A[...,0]=s[:,None];A[...,1]=th;A[...,2]=q[:,None];A[...,3]=C[:,None,1];S.grid(P,A,GUT)
    # mesentery between the limbs
    m=70;h=n//2-6;il=np.linspace(0,h,m).astype(int);ir=n-1-il;U=np.linspace(0,1,25);CL,CR=C[il],C[ir];M=CL[:,None]*(1-U[None,:,None])+CR[:,None]*U[None,:,None];V=np.linspace(0,1,m)
    M[...,2]-=6;M[...,2]+=5*np.sin(U*9+V[:,None]*5)*np.sin(U*np.pi)+4*np.sin(V[:,None]*24+U*4)*np.sin(U*np.pi);AM=np.zeros((m,25,4));AM[...,0]=U;AM[...,1]=V[:,None];AM[...,3]=M[...,1];S.grid(M,AM,MES)
    # neighbours that hold still
    yy=np.linspace(-60,580,200);S.tube(np.stack([302+7*np.sin(yy/50.),yy,-30+0*yy],1),25*(1+.03*np.sin(yy/9.)),NB,k=36)
    if band:
        B,u=bandline(push);fl=np.exp(-u*14)+np.exp(-(1-u)*14)
        for j in range(3):
            ph=j*2.094+u*9;o=2.5+7*fl;S.tube(B+np.stack([0*u,np.cos(ph)*o,np.sin(ph)*o*.8],1),2.9+1.6*fl,BAND,at=j,k=12)
        for e,x0 in((0,22.),(1,286.)):                       # feet: strands that spread into what they hold
            i=0 if e==0 else -1;k0=B[6 if e==0 else -7]
            for j in range(7):
                an=(j-3)*.40;d=np.array([-1 if e==0 else 1,0,0.])*18+np.array([0,1,0])*math.tan(an)*17;w=np.linspace(0,1,16)[:,None];S.tube(k0+d*w+np.array([0,0,-6])*w**2+np.array([0,3,0])*np.sin(w*3),lerp(2.6,1.2,w[:,0]),BAND,at=j,k=8)
    o=S.cast(aon=aon,aol=36);md,p,A=o['m'],o['part'],o['A'];X_=o['P'].copy();pid=np.zeros((H,W),np.uint8);pid[md]=p[md]
    g=p==GUT;n1=vn(np.stack([A[...,0]*.12,np.cos(A[...,1])*4,np.sin(A[...,1])*4],-1),1.,3);n2=vn(X_,.45,5);n0=vn(X_,.16,8)
    ht=np.where(g|(p==NB),.5*n1+.14*n2+.16*np.sin(A[...,0]*.42+n1*2),0);ht=np.where(p==MES,1.6*n0+.8*n2,ht);ht=np.where(p==BAND,.9*np.sin(A[...,0]*.55+A[...,1]*2)+.3*n2,ht)
    gl=np.where(p==MES,.16,np.where(p==BAND,.40,.48));N=o['N'].copy();v=light(N,o['ao'],ht,.45,.13,.60);v=np.where(p==MES,.26+.55*v+.10*n0,v);v=np.where(p==BAND,.22+.9*v,v)+.03*n1*g
    e=edges(o['P'],md,4.);vz=np.zeros((H,W),np.uint8)
    # fine vessels running round the gut
    for j,(off,wd) in enumerate(((0.,.95),(4.6,1.2))):
        g_=(A[...,0]+off+7*np.sin(A[...,1]*1.3+j*.2)+2.2*n1);d=np.abs((g_%36.)-18.);ce=np.floor(g_/36.);rc=np.abs(np.cos(A[...,1]))+.22*np.sin(ce*2.3)-.35;k=(g|(p==NB))&(d<wd*np.clip(.2+rc,0,1.1))&(rc>.08);vz[k]=1+j
    # screen positions of the mesentery grid for the vessels
    return dict(pid=pid,v=(np.clip(v,0,1)*255).astype(np.uint8),q=np.where(g,A[...,2],-1).astype(np.float16),s=np.where(g,A[...,0],0).astype(np.float16),y=np.where(g,A[...,3],0).astype(np.float16),e=e,vz=vz,M=M[...,:2].astype(np.float32),C=C.astype(np.float32),r=r.astype(np.float32),kw=kw,push=push)
PAL={GUT:hx('2a0810 541424 86283a b04450 cc6460 e28676 f0a48c fac4a8 fedcc6 fff0e2 ffffff'),NB:hx('1c0812 3a1022 5c2034 7c3244 984a54 b06664 c68478 daa08e e8bca8 f4d6c4 fff0e4'),MES:hx('5a2814 844420 ac6a30 cc9044 e2b464 f0d088 fae6b0 fff6d8'),BAND:hx('38406a 6a78a4 9caccc c8d4e6 e6ecf4 f8faff ffffff ffffff')}
def quick(d,PL=PAL,bg=(10,24,34)):
    im=color(d['pid'],d['v']/255.,PL);im[d['pid']==0]=bg;im[d['vz']==1]=(206,44,56);im[d['vz']==2]=(86,92,176);im[d['e']]=(20,4,12);return im
if __name__=='__main__':
    t=time.time()
    if sys.argv[1]=='t':
        L=[one(8),one(8,yb=300,under=1.,neck=.5,push=.3),one(8,yb=405,neck=1.,under=1.,hb=58.,pin=1.),one(8,yb=405,neck=1.,under=1.,hb=58.,pin=1.,sw=1.,tr=.5),one(8,yb=410,neck=1.,under=1.,hb=62.,pin=1.,sw=1.,tr=1.)];print(time.time()-t)
        cv2.imwrite(A_+'../t/loop.png',np.concatenate([quick(d) for d in L],1)[...,::-1])
    else:
        o={}
        o['slide']=[one(14,yb=214+5*math.sin(2*math.pi*i/16*2),dx=17*math.sin(2*math.pi*i/16),hb=50) for i in range(16)];print('slide',time.time()-t,flush=True)
        L=[]
        for i in range(16):
            k=i/15;d=ss(k,.10,.95);yb=214-14*math.sin(math.pi*min(1,k/.25))*(k<.25)+d*192;L.append(one(14,yb=yb,hb=50+8*d,under=float(ss(k,.0,.25)),neck=float(ss(k,.35,1)),pin=float(ss(k,.6,1)),push=.9*math.sin(math.pi*k)))
        o['slip']=L;print('slip',time.time()-t,flush=True)
        o['swell']=[one(14,yb=406,hb=58+2*k,neck=1.,under=1.,pin=1.,sw=k,tr=.6*k,push=-.15*k) for k in np.linspace(0,1,10)]
        o['chok']=[one(14,yb=408+3*k,hb=60+2*k,neck=1.,under=1.,pin=1.+.12*k,sw=1.,tr=.6+.4*k,push=-.15) for k in np.linspace(0,1,5)]
        pickle.dump(o,open(A_+'loop.pkl','wb'));print(time.time()-t)
