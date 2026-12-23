"""glass head seen from HIS RIGHT (face to the viewer's right), right carotid tree with moving blood"""
import sys,re;sys.path[:0]=['/home/claude/px/vid/crumb','/home/claude/px']
from kit import *
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
AD='/home/claude/px/vid/crumb/a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
def noise(h,w,s,seed=0,ax=1.):
    g=gf(np.random.default_rng(seed).standard_normal((h,w)),s if isinstance(s,tuple) else (s,s*ax),mode="wrap");return g/g.std()
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
ARTP=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6')
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def mk(n):
    D=pk(n);S=D['skin'];m=S['m'];h,w=m.shape;s=D['s'];z=np.where(m,S['z'],S['z'][m].min());zf=gf(z,1.2 if n=='wide' else 3.)
    gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*s**2);YY,XX=np.mgrid[0:h,0:w];k=w/300.
    bg=ramp(np.clip(.26+.10*noise(h,w,26*k**.5,4)+.35*np.exp(-(((XX/w-.62)/.42)**2+((YY/h-.36)/.30)**2)),0,.99),hx('07060f 0e0b1c 17122c 221a3e 30244e'),.9).astype(np.uint8)
    lx=np.clip((-gx*.6*s-gy*.7*s)*nz,-1,1)
    v=np.clip((1-nz)**1.3*.62+.13+.12*lx+.035*noise(h,w,3,8),0,.99);g=ramp(v,hx('0c1830 12264a 1b3a66 2a5486 3f78a8 6aa8cc a8dcec'),.9);im=bg.copy();im[m]=g[m]
    e=m&~er(m,3);im[e]=(130,214,232)
    def lay(d,k,t):
        q=d['m'];im[q]=np.clip(d['im'][q]*k+np.array(t)*(1-k),0,255).astype(np.uint8)
    Q=D['lar'];bad=[i for i,k in enumerate(Q['names']) if re.search('epigl|cornic|aryt',k)];Q['m']=Q['m']&~np.isin(Q['pid'],bad);lay(Q,.34,(22,54,90));lay(D['brain'],.80,(60,30,80));
    D['eyeim']=D['eye'];lay(D['eye'],1.,(0,0,0));
    return D,im
class Glass:
    def __init__(s,n):
        s.D,s.base=mk(n);D=s.D;s.n=n;s.h,s.w=s.base.shape[:2];s.px=D['px'];s.rad=D['rad'];V=D['ves'];s.ves=V['m'];s.nm=V['names']
        # main road: neck -> eye, neck -> brain
        ica=s.px['ica'];j=int(np.argmin(np.hypot(*(ica-s.px['oph'][0]).T)));s.j=j
        # hide the origin stub of the ECA behind; road polylines
        s.eye_=np.concatenate([s.px['cca'][:-3],ica[2:j],s.px['oph'][2:]]);s.brain_=np.concatenate([s.px['cca'][:-3],ica[2:],s.px['mca'][2:]])
        s.im=s.base.copy();q=dil(s.ves,3)&~s.ves;s.im[q]=(16,6,18);s.im[s.ves]=V['im'][s.ves]
        # optic nerve hint is left out: only the artery matters
        r=np.random.default_rng(3);s.cel=[]
        for k,nn in(('eye_',26 if n=='near' else 16),('brain_',46 if n=='near' else 30),('eca',14),('m1',5),('m2',5),('m3',4),('m4',5),('m5',5),('fac',4),('max',3)):
            P=getattr(s,k) if k.endswith('_') else s.px[k];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
            for i in range(nn):s.cel.append((k,P,L,r.uniform(),r.uniform(-1,1),r.integers(8)))
        s.seg={k:(getattr(s,k),) for k in('eye_','brain_')}
        d=np.zeros((s.h,s.w))
        # lumen: a darker window inside the tube so that the blood can be seen moving
        dd=edt(s.ves);s.lum=(dd>(3.2 if n=='near' else 1.6));
        q=s.lum;vv=np.clip(.30+.022*dd*(1 if n=='near' else 2)+.10*noise(s.h,s.w,2,3),0,.99);s.lim=ramp(vv,hx('2a0612 4a0a1a 6e1220 921c28 b02c32'),.8).astype(np.uint8);s.im[q]=s.lim[q]
    def at(s,k,u):
        P=getattr(s,k);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return np.interp(u*L[-1],L,P[:,0]),np.interp(u*L[-1],L,P[:,1])
    def ufork(s,k):
        P=getattr(s,k);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return L[len(s.px['cca'])-3]/L[-1]
    def frame(s,t,back=False,eyeflow=1.,hot=None,hotk=1.,dark=0.):
        """hot: 'eye_' or 'brain_' road glows; dark: eye grey"""
        im=s.im.copy();sp=(150 if s.n=='near' else 62)*(-1 if back else 1)
        for k,P,L,u,o,j in s.cel:
            q=(u*L[-1]+t*sp*(1 if k in('eye_','brain_') else .8))%L[-1];i=min(len(P)-2,int(np.searchsorted(L,q))-1) if q>0 else 0;i=max(i,0);f=(q-L[i])/(L[i+1]-L[i]+1e-6);x,y=P[i]*(1-f)+P[i+1]*f;dx,dy=P[i+1]-P[i];n_=math.hypot(dx,dy)+1e-6
            if k=='eye_' and q>L[-1]*.70 and eyeflow<.5:continue
            rr=5 if s.n=='near' else 2;ix,iy=int(x),int(y)
            if not(0<=iy<s.h and 0<=ix<s.w):continue
            R=0
            while R<14 and s.lum[min(s.h-1,max(0,int(y+dx/n_*R))),min(s.w-1,max(0,int(x-dy/n_*R)))]:R+=1
            of=o*max(0,R-rr);x+=-dy/n_*of;y+=dx/n_*of
            if s.n=='near':
                big=R>8;rr=5 if big else 3
                cv2.ellipse(im,(int(x),int(y)),(rr,max(2,int(rr*(.62+.3*math.sin(t*4+j))))),math.degrees(math.atan2(dy,dx))+j*20,0,360,(90,8,18),-1);cv2.ellipse(im,(int(x),int(y)),(rr-1,max(1,int((rr-1)*(.62+.3*math.sin(t*4+j))))),math.degrees(math.atan2(dy,dx))+j*20,0,360,(236,62,58),-1);im[max(0,int(y)-1),max(0,int(x)-1)]=(255,170,140)
            else:im[iy:iy+2,ix:ix+2]=(255,96,84)
        if hot:
            P=getattr(s,hot).round().astype(np.int32)
            q=np.zeros((s.h,s.w),np.uint8);cv2.polylines(q,[P],False,1,26 if s.n=='near' else 11);q=(q>0)&s.ves;a=q&(BB(s.h,s.w)<.55*hotk);im[a]=np.clip(im[a]*.6+np.array([255,190,90])*.5,0,255).astype(np.uint8)
        if dark>0:
            e=s.D['eye']['m'];a=e&(BB(s.h,s.w)<dark);im[a]=(im[a]*.28+np.array([10,8,20])).astype(np.uint8)
        return im
