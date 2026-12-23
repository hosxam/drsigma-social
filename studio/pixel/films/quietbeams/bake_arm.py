"""PA views that line up with the x-ray: bones in 3D inside a glass wrist, and the cut face of the lower radius"""
from bones import *
import pickle,time,cv2,sys
from scipy.spatial import cKDTree
OUT='/home/claude/px/vid/quietbeams/'
ry=lambda v,p,di=.8:(lambda h,w:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*di),0,len(p)-1).astype(int)])(*v.shape)
BON=HXB('2a1a1a 4a3230 6e5046 947460 b8987a d4b896 e8d4b0 f4e8cc fcf6e6 ffffff')
SPO=HXB('3a1416 662a22 94502f bc7e48 dcaa6a f0cd92 fae6bc fff6de ffffff')
MRW=HXB('16040c 280814 3e0c1c 581224 741c2c 8e2a34 a83e3c')
MUSC=HXB('1a0610 300a18 4a1220 661c28 822a32 9e3e3e b8584e')
CAR=HXB('1a3440 305868 4e8090 78a8b4 a6cdd2 d0e8e8 f2fcfa')
L=np.array([-.52,.60,.62]);L/=np.linalg.norm(L)
def noise(h,w,s,seed,ay=1.):r=np.random.default_rng(seed);q=gaussian_filter(r.standard_normal((h,w)),(s*ay,s),mode='wrap');return q/q.std()
def grid_(ppm,cx,cy,w=300,h=520):x=(np.arange(w)+.5-w/2)/ppm+cx;y=-(np.arange(h)+.5-h/2)/ppm+cy;return np.meshgrid(x,y)
def shade(z,ppm,bump=None):
    if bump is not None:z=z+bump
    gy,gx=np.gradient(z);n=np.stack([-gx*ppm,gy*ppm,np.ones_like(z)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return n
def bones3(ppm,cx,cy,frac=0.,gap=0.,w=300,h=520):
    X,Y=grid_(ppm,cx,cy,w,h);zs=np.arange(1.0,-1.6,-.07);Zt=np.full((h,w),-9.);pid=np.full((h,w),-1);prev=None
    for zz in zs:
        P=parts(X,Y,zz,frac,gap)
        for i,(nm,d) in enumerate(P):
            hit=(d<0)&(Zt<-5)
            if hit.any():pd=prev[i][1];q=np.where(prev is not None,pd/(pd-d+1e-9),0);Zt[hit]=(zz+.07*(1-q))[hit];pid[hit]=i
        prev=P
    m=pid>=0;nb=noise(h,w,.02*ppm,3,3.);z=np.where(m,Zt,-1.6);z=np.where(m,gaussian_filter(z*m,.7)/np.maximum(gaussian_filter(m*1.,.7),1e-3),z);n=shade(z,ppm,.004*nb*m);df=np.clip(n@L,0,1);sp_=np.clip(n@((L+[0,0,1])/np.linalg.norm(L+[0,0,1])),0,1)**30;v=.12+.72*df+.18*sp_+.02*noise(h,w,2,8);im=ry(v,BON)
    e=np.zeros((h,w),bool)
    for s in((0,1),(1,0),(0,-1),(-1,0)):e|=m&((np.roll(pid,s,(0,1))!=pid)|(np.roll(z,s,(0,1))-z<-.25))
    im[e]=(26,10,18);X2,Y2=distal(X,Y,frac);w_=sm(Y,-5,.5);s=soft(X*(1-w_)+X2*w_,Y*(1-w_)+Y2*w_);return dict(im=im,m=m,s=s,v=v)
GB=HXB('05070f 0a1020 101a32 182848 24406a 3a6490 5c90b4 90c0d4 d0f0f4')
def glass(o,seed=5):
    h,w=o['m'].shape;s=o['s'];bg=.10+.05*noise(h,w,24,seed);rim=np.exp(-(np.abs(s)/.05)**1.)*.9;ins=np.where(s<0,.18+.30*np.exp(-(-s/.45)),0);im=ry(np.clip(bg+ins+rim*(s<.06),0,.99),GB);d=np.roll(np.roll(o['m'],5,0),4,1)&~o['m'];im[d]=im[d]*.5;im[o['m']]=o['im'][o['m']];return im.astype(np.uint8)
def section(ppm,cx,cy,w=300,h=520,frac=0.,gap=0.):
    """everything cut through the middle of the bones: outer shell, spongy inside, red marrow"""
    X,Y=grid_(ppm,cx,cy,w,h);P=parts(X,Y,0*X,frac,gap);im=ry(.36+.10*noise(h,w,1.6,4,9.)+.07*noise(h,w,14,6),MUSC)
    r=np.random.default_rng(6);sp=.145;x0,x1,y0,y1=X.min()-.5,X.max()+.5,Y.min()-.5,Y.max()+.5;gx,gy=np.meshgrid(np.arange(x0,x1,sp),np.arange(y0,y1,sp*1.45));p=np.stack([gx.ravel()+r.uniform(-.48,.48,gx.size)*sp,(gy.ravel()+r.uniform(-.48,.48,gx.size)*sp*1.45)],1);S=np.array([1,1/1.45]);d,i=cKDTree(p*S).query(np.stack([X.ravel(),Y.ravel()],1)*S,k=3);e=(d[:,1]-d[:,0]).reshape(h,w);a=np.minimum(i[:,0],i[:,1])*7919+np.maximum(i[:,0],i[:,1])*104729;u=(a%1013/1013.).reshape(h,w)
    for nm,d in P:
        rad=nm=='radius';dc=D0.get('d',d) if rad else d;k=d<0
        if not k.any():continue
        t=np.where(rad|(nm=='ulna'),.075+.17*sm(-Y,1.6,4.6),.055);cart=(np.abs(dc)<.075)&(dc>0)&((Y>-.75) if rad or nm=='ulna' else True);im[cart]=ry(.62+.09*noise(h,w,2.5,7)-dc*4,CAR)[cart]
        th=.031*(1+.5*(u-.5))*(1+.9*np.exp(dc/.16));th=np.where(u<.10,-1,th);sh=dc>-t;q=np.clip(1-(e/np.maximum(th,1e-3))**2,0,1);ht=np.where(sh,.10,.10*np.sqrt(q))*k;b=k&((e<th)|sh);n=shade(gaussian_filter(ht,.5),ppm);v=.20+.70*np.clip(n@L,0,1)+.05*noise(h,w,1.,9)-.10*np.exp(-np.abs(dc)/.02)*0
        lay=.05*np.sin(dc*95+.6*noise(h,w,6,2))*sh;mr=.46+.12*noise(h,w,2.2,3)+.05*noise(h,w,9,4)-.30*np.exp(-np.abs(e-th)/.018);im=np.where((k&~b)[...,None],ry(mr,MRW),im);im=np.where(b[...,None],ry(v+lay,SPO),im)
        fat=k&~b&(noise(h,w,1.5,12)>1.6);im[fat]=(222,160,84);E=k&(d>-.018);im[E]=(40,12,16);ed=b&(np.roll(~b&k,1,1)|np.roll(~b&k,1,0))&~sh;im[ed]=(110,46,34) 
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    t=time.time();o={};F=dict(frac=.7,gap=.13)
    q=bones3(40,.55,-.4);o['whole']=glass(q);o['whole_m']=q['m'];q=bones3(40,.55,-.4,**F);o['brk']=glass(q);o['brk_m']=q['m'];print(time.time()-t,flush=True)
    o['sec40']=section(40,.55,-.4,**F);o['sec']=section(96,.62,-1.75,**F);o['secok']=section(96,.62,-1.75);print(time.time()-t)
    pickle.dump(o,open(OUT+'a/arm.pkl','wb'));cv2.imwrite(OUT+'t/arm.png',np.concatenate([o[k] for k in('whole','brk','sec40','sec','secok')],1)[...,::-1])
