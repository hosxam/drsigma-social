"""the gap in the wall, seen in section: belly above, groin side below. cm units; a = distance out through the wall, b = sideways"""
from rend import *
import time
W_,H_,EXT=300,520,18.6
SM=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def m3(a,b,z):a,b,z=np.broadcast_arrays(np.asarray(a,float),b,z);return np.stack([b,-a,z],-1)
def layer(a0,a1,rh,R=11.,rnd=.35,nr=46,na=44,nx=9,wob=0.):
    """half slab (behind the cut) with a round hole"""
    xs=np.linspace(a0,a1,nx);am=(a0+a1)/2;hw=(a1-a0)/2;ph=np.linspace(-np.pi/2,np.pi/2,na);V=[];F=[]
    prof=[(x,rh(x)) for x in xs];rs=lambda r0:r0+(R-r0)*np.linspace(0,1,nr)[1:]**1.7
    loop=[(a0,r) for r in rs(prof[0][1])[::-1]]+prof+[(a1,r) for r in rs(prof[-1][1])]
    P=np.array([m3(a+wob*np.sin(r*1.3+a),r*np.sin(ph),-r*np.cos(ph)*.9) for a,r in loop]);n,k=P.shape[:2];V=P.reshape(-1,3)
    i,j=np.meshgrid(np.arange(n-1),np.arange(k-1),indexing='ij');q=i*k+j;F=np.concatenate([np.stack([q,q+1,q+k],-1).reshape(-1,3),np.stack([q+1,q+k+1,q+k],-1).reshape(-1,3)])
    # cut faces: fill the profile polygon at both ends
    for e in(0,k-1):
        m=nr-1;idx=np.arange(n)*k+e
        A=idx[:m][::-1];B=idx[-m:]          # left and right face lines, both from the hole outwards
        for u in range(m-1):F=np.concatenate([F,[[A[u],B[u],A[u+1]],[B[u],B[u+1],A[u+1]]]])
        mid=idx[m-1:n-m+1]
        for u in range(1,len(mid)-1):F=np.concatenate([F,[[mid[0],mid[u],mid[u+1]]]])
    return trimesh.Trimesh(V,F,process=False)
def path(s,size=1.,sw=0.,neck=.38,dist=0.,wob=0.):
    """hairpin of bowel: returns arc samples (a,b,z), radius"""
    ro=(.80+.10*(size-1)*2)*size**.35+.42*sw;ri=.80+.42*dist;tip=-2.3+s*(6.3*size+.75*sw);rho=1.75*size**.5+.35*sw
    def sep(a):
        out=(1-np.exp(-np.maximum(a-.25,0)/1.0))*(1.28*size**.8+.62*sw);inn=np.maximum(-1.15-a,0);return neck*1.08+out+1.9*(1-np.exp(-inn/1.7))+.10*inn+dist*.35*SM(inn,.2,2)
    def rad(a):return np.where(a>-.4,neck+(ro-neck)*SM(a,.15,1.75),neck+(ri-neck)*SM(-a,1.0,2.9))
    A=np.concatenate([np.linspace(-9.5,tip-rho,150),tip-rho+rho*np.sin(np.linspace(0,np.pi/2,70))[1:]]);S_=sep(A);k=A>tip-rho;S_[k]=sep(np.full(k.sum(),tip-rho))*np.sqrt(np.clip(1-((A[k]-tip+rho)/rho)**2,0,1));S_[-1]=0
    a=np.concatenate([A,A[::-1][1:]]);b=np.concatenate([S_,-S_[::-1][1:]]);sg=np.sign(b)
    b=b+.55*SM(a,.6,4.5)*np.sin(a*.55+wob)*1.+.0;z=.18*np.sin(a*.8+sg*.9)*(np.abs(a)>1)+.12*sg*SM(a,1,3)+.28*SM(-a,3,8)*sg
    P=np.stack([a,b,z],1);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.arange(0,d[-1],.085);P=np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1);r=rad(P[:,0]);r=r*(1+.045*np.sin(u*5.2)*SM(np.abs(P[:,0]),.5,1.6)+.02*np.sin(u*2.1+1))
    return P,r,dict(tip=tip,rho=rho,sep=sep,ro=ro,rad=rad)
def curve(pts,n=40):
    p=np.array(pts,float)
    for _ in range(3):q=np.empty((2*len(p),3));q[0]=p[0];q[-1]=p[-1];q[1:-1:2]=p[:-1]*.75+p[1:]*.25;q[2::2]=p[:-1]*.25+p[1:]*.75;p=q
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];u=np.linspace(0,d[-1],n);return np.stack([np.interp(u,d,p[:,i]) for i in range(3)],1)
def scene(s,size=1.,sw=0.,rh=.98,neck=.38,dist=0.,sq=0.,cut=False,wob=0.,gap=0.):
    """sq = how far the veins are squeezed at the ring"""
    P,r,I=path(s,size,sw,neck,dist,wob);pt=[];tip,rho,sep=I['tip'],I['rho'],I['sep'];cv=lambda P:m3(P[:,0],P[:,1],P[:,2])
    lip=lambda c,k=.30:(lambda a:rh+.10+.55*((a-c)/.8)**2*k)
    pt.append(('peri',layer(-1.30,-1.14,lambda a:rh+.42+.3*(-1.14-a)),'wet'));pt.append(('musc',layer(-1.14,-.10,lambda a:rh+.12+.42*np.clip((-.3-a)/.84,0,1)**1.6),'musc'));pt.append(('fasc',layer(-.10,.16,lambda a:rh+.10,nx=5),'smooth'))
    ph=np.linspace(-np.pi+gap,np.pi-gap,110);rr_=rh+.13;R_=np.stack([.04+.10*np.sin(ph*0),rr_*np.sin(ph),-rr_*np.cos(ph)*.92],1);pt.append(('ring',tube(cv(R_),.27*(1+.03*np.sin(np.arange(110)*1.1)),18),'smooth'))
    if not cut:pt.append(('bowel',tube(cv(P),r,30),'gut'))
    else:
        # open the front of the feeding (left) limb so the inside can be seen
        i0=np.argmax(P[:,0]>-1.75) if True else 0;L=np.arange(len(P));left=P[:,1]<0;a_=P[:,0];k=np.where(left&(a_<-1.75))[0];k0=k[0];Q,rq=P[k0:],r[k0:];K,rk=P[:k0+2],r[:k0+2]
        pt.append(('bowel',tube(cv(K),rk,30),'gut'))
        for nm,rr in(('bowel',rq),('lumen',rq-.17)):
            m=tube(cv(Q),rr,40,cap=False);c=m.vertices[m.faces].mean(1);cz=np.repeat(cv(Q)[:-1,2],1)
            fi=np.concatenate([np.repeat(np.arange(len(Q)-1),40)]*2);kp=c[:,2]<cv(Q)[fi,2]+.10;pt.append((nm,trimesh.Trimesh(m.vertices,m.faces[kp],process=False),'gut' if nm=='bowel' else 'wet'))
        T=np.gradient(cv(Q),axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N_=np.cross(T,[0,0,1.]);N_/=np.linalg.norm(N_,axis=1)[:,None]
        for sg in(1,-1):pt.append(('rim',tube(cv(Q)+N_*sg*(rq-.085)[:,None]+np.array([0,0,.10]),.11,8),'wet'))
    # mesentery with its vessels
    ttop=tip-.80*I['ro'];aa=np.linspace(-9.5,max(ttop,-8.9),80);hs=np.where(aa>tip-rho,sep(np.full(80,tip-rho))*np.sqrt(np.clip(1-((aa-tip+rho)/rho)**2,0,1)),sep(aa));cb=.55*SM(aa,.6,4.5)*np.sin(aa*.55+wob);nb=14;V=[];hm=np.maximum(hs-I['rad'](aa)*.72,.02)
    for a,h,c in zip(aa,hm,cb):
        t=np.linspace(-1,1,nb);V.append(np.stack([np.full(nb,a),c+h*t,-.16+.05*np.sin(a*4+t*5)+.10*(1-t*t)],1))
    V=np.concatenate(V);i,j=np.meshgrid(np.arange(79),np.arange(nb-1),indexing='ij');q=i*nb+j;pt.append(('mes',trimesh.Trimesh(cv(V),np.concatenate([np.stack([q,q+1,q+nb],-1).reshape(-1,3),np.stack([q+1,q+nb+1,q+nb],-1).reshape(-1,3)]),process=False),'wet'))
    end=tip-rho*.9;VP={}
    for nm,o,r0,z in(('vein',.15,.150,.10),('art',-.15,.115,.13)):
        A=np.linspace(-9,end,70);c=.55*SM(A,.6,4.5)*np.sin(A*.55+wob);nk=np.exp(-((A+.45)/.75)**2);b=c+o*(1.7-.9*nk)*(1+.25*np.sin(A*1.4+o*9));pz=np.full(70,z)+.16*nk;rr=np.full(70,r0)*(1-.35*SM(A,end-1.2,end))
        if nm=='vein':rr=rr*(1+.75*sq*SM(A,-.1,1.0))*(1-.72*sq*nk)
        else:rr=rr*(1-.45*max(0,sq-.6)/.4*nk)
        tr=np.stack([A,b,pz],1);pt.append((nm,tube(cv(tr),rr,12),'wet'));VP[nm]=tr
        for br in np.arange(1.0,end,.95):
            for sd in(1,-1):
                h=float(np.interp(br+.55,aa,hs));c0=float(np.interp(br,A,b));ce=float(np.interp(br+.55,aa,cb));c1=curve([(br,c0,z),(br+.15,c0+(ce+sd*h-c0)*.4,z+.04),(br+.55+.1*(nm=='art'),ce+sd*(h-I['ro']*.55),z+.12),(br+.62,ce+sd*(h-I['ro']*.1),z+.62)],16);pt.append((nm,tube(cv(c1),np.linspace(.085,.04,16)*(1.7 if nm=='vein' and sq>0 else 1)**sq*(1.15 if nm=='vein' else .9),8),'wet'))
    return pt,P,VP
KW=dict(w=W_,h=H_,ext=EXT,cen=(.1,-2.0,0),yaw=0,pitch=14,roll=-9,aol=.9,edge=.006,k3=.011)
def pack(d,P,VP):
    pi=lambda q:np.stack(d['pix'](m3(q[:,0],q[:,1],q[:,2])),1).astype(np.float32)
    nm=d['names'];mu=d['pid']==nm.index('musc');A_,B_=-d['X'][...,1],d['X'][...,0];wv=np.sin((A_+.10*np.sin(B_*1.5))*24+np.sin(B_*2.3)*1.2);br=vn(np.stack([B_*.5,A_*9,A_*0],-1),1.,4);d['v']=np.where(mu,d['v']*(1+.16*wv+.16*br)-.12*(wv<-.86),d['v'])
    code=dict(peri=0,musc=1,fasc=2,ring=3,bowel=4,lumen=5,rim=6,mes=7,vein=8,art=9);lut=np.array([code[n] for n in nm]+[-1]);lo=((np.isin(lut[d['pid']],(4,7,8,9)))&(A_>.15)).astype(np.uint8);el=lambda n:cv2.getStructuringElement(2,(n,n));q_=int(1.05*d['view']['s'])|1;lp_=np.pad(lo,90);c1=cv2.dilate(lp_,el(q_));c1=cv2.morphologyEx(c1,3,el(q_*2+1));c2=(cv2.dilate(c1,el(7))>0)[90:-90,90:-90];c1=c1[90:-90,90:-90]>0;c3=cv2.erode(c1.astype(np.uint8),el(3))>0;sac=np.where(c1,1,0)+np.where(c2&~c1,2,0)
    return dict(sac=sac.astype(np.uint8),wl=pi(np.array([(-.2,-6.,0),(-.2,6.,0)])),v=np.round(np.clip(d['v'],0,.999)*255).astype(np.uint8),pid=lut[d['pid']].astype(np.int8),e=d['e'],a=(-d['X'][...,1]).astype(np.float16),b=d['X'][...,0].astype(np.float16),z=d['X'][...,2].astype(np.float16),path=pi(P),pa=P[:,0],vein=pi(VP['vein']),art=pi(VP['art']),vp=VP['vein'][:,0])
def bake(kw=None,aon=10,**a):
    pt,P,VP=scene(**a);d=raw(pt,aon=aon,**dict(KW,**(kw or {})));return pack(d,P,VP)
