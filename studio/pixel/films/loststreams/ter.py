"""the liver-cell hillside with its bile streams, ray traced height field. far = many streams, near = one small duct with its lining"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import bez
os.chdir('/home/claude/px/mesh')
from scipy.spatial import cKDTree
import time;t0=time.time();Q='/home/claude/px/vid/loststreams/'
MOSS=hx('04140f 08241a 0d3826 145034 206a40 34864a 54a256 7ebc64 aed47e dcec a8 fafcd8'.replace('ec a8','eca8'))
DULL=hx('120f0c 221c14 342c1c 483e26 5e5232 746640 8a7c50 a09464 b8ae80 d2caa2 ece6cc')
ROSE=hx('2a0a1c 4a1630 702444 963a58 b8566c d47884 e89c9c f6bfb4 fcdccc fff0e4 ffffff')
ASH=hx('14101c 241e2e 383042 4e4558 665c6e 807686 9a909c b4acb2 ccc6c8 e4e0de f8f6f2')
BED=hx('1c0a06 34140a 502210 70341a 904a26 ac6436 c48450 d8a678 e8c8a4 f6e6d0 ffffff')
def pdist(X,Z,P):
    b=np.full(X.shape,1e9);T=np.zeros(X.shape);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(len(P)-1):
        (ax,az),(bx,bz)=P[i],P[i+1];vx,vz=bx-ax,bz-az;q=np.clip(((X-ax)*vx+(Z-az)*vz)/(vx*vx+vz*vz+1e-12),0,1);dx,dz=X-ax-vx*q,Z-az-vz*q;d=np.hypot(dx,dz);u=d<b;b[u]=d[u];T[u]=(L[i]+q[u]*(L[i+1]-L[i]))
    return b,T,L[-1]
# streams: (points source->mouth in x,z ; z grows towards us) radius
def far_net():
    g=np.random.default_rng(8);zz=np.linspace(-6.4,6.6,130);tr=np.stack([.42*np.sin(zz*1.05+.5)+.12*np.sin(zz*2.3),zz],1);S=[(tr,.060,.165)];n=16
    for i,z in enumerate(np.linspace(-5.5,5.6,n)):
        s=-1 if i%2 else 1;m=tr[np.argmin(np.abs(tr[:,1]-z))];r=.060+.016*i/n;x0=s*1.85;z0=z-g.uniform(.75,1.15);z0-=g.uniform(-.2,.55);p=bez([(x0,z0),(x0*.75,z0+g.uniform(.2,.9)),(m[0]+s*g.uniform(.45,.8),z-g.uniform(.4,.9)),tuple(m)],34);w=.075*np.sin(np.linspace(0,9,34)+z)*np.sin(np.linspace(0,np.pi,34));p=p+np.stack([0*w,w],1);S.append((p,r*.66,r))
        for q,L in((9,.62),(17,.55)):   # twigs, from up the slope
            a=p[q];e=(a[0]+s*g.uniform(-.05,.25),a[1]-L*g.uniform(.8,1.1));t=bez([e,(e[0]-.14*s,e[1]+L*.35),(a[0]+.16*s,a[1]-L*.30),tuple(a)],16);S.append((t,.026,.036))
    return S
def height(X,Z,S,cs,r,lin,seed,k=None):
    """cell domes, stream channel, lining cells"""
    g=np.random.default_rng(seed);x0,x1,z0,z1=X.min()-cs,X.max()+cs,Z.min()-cs,Z.max()+cs;u=np.arange(x0,x1,cs);v=np.arange(z0,z1,cs*.87);C=np.array([(a+cs*.5*(j%2)+g.uniform(-.2,.2)*cs,b+g.uniform(-.17,.17)*cs) for j,b in enumerate(v) for a in u])
    D=np.full(X.shape,9.);I=np.zeros(X.shape,int);T=np.zeros(X.shape);RR=np.zeros(X.shape)
    for i,(P,ra,rb) in enumerate(S):
        d,t,L=pdist(X,Z,P);rr=ra+(rb-ra)*t/L;q=d-rr;m=q<D;D[m]=q[m];I[m]=i;T[m]=t[m];RR[m]=rr[m]
    # cells whose centre lies in the channel are pushed out : keep only those outside
    dc=np.full(len(C),9.)
    for P,ra,rb in S:
        d,t,L=pdist(C[:,0],C[:,1],P);dc=np.minimum(dc,d-(ra+(rb-ra)*t/L))
    C=C[dc>lin*1.0+cs*.18];kd=cKDTree(C);dd,ii=kd.query(np.stack([X.ravel(),Z.ravel()],1),k=2);d1,d2=[dd[:,i].reshape(X.shape) for i in(0,1)];cid=ii[:,0].reshape(X.shape);edge=(d2-d1)
    hv=g.uniform(-.10,.16,len(C))[cid]*cs;q=np.clip(edge/(cs*.55),0,1);dome=cs*.36*np.sqrt(1-(1-q)**2)+hv*q
    return D,I,T,RR,d1,cid,edge,dome,C
def build(S,x0,x1,z0,z1,step,cs,lin,ln,seed,depth,nc=0.,relief=0.):
    """returns mesh + per vertex attributes. nc 0..1 = lining destroyed"""
    xs=np.arange(x0,x1,step);zs=np.arange(z0,z1,step);X,Z=np.meshgrid(xs,zs);D,I,T,RR,d1,cid,edge,dome,C=height(X,Z,S,cs,0,lin,seed)
    s=np.clip((D-lin)/(cs*.30),0,1);s=s*s*(3-2*s);H=dome*s
    # lining cells : a row of beads along both banks
    g=np.random.default_rng(seed+9);side=np.zeros(X.shape);
    for i,(P,ra,rb) in enumerate(S):
        m=I==i;tt=np.gradient(P,axis=0);from_=cKDTree(P);_,j=from_.query(np.stack([X[m],Z[m]],1));side[m]=np.sign(tt[j,0]*(Z[m]-P[j,1])-tt[j,1]*(X[m]-P[j,0]))
    lk=(D>-lin*.15)&(D<lin*1.12);bi=np.floor(T/ln+.5*(side>0)).astype(int);key=(I*2+(side>0))*4001+bi;fr=(T/ln+.5*(side>0))%1-.5;al=g.random(4001*2*len(S)+9)[key%(4001*2*len(S))];rowc=(D-lin*.48)/(lin*.60);b=np.sqrt(np.clip(1-(np.abs(fr)*2.0)**2.6-np.abs(rowc)**2.4,0,1));gone=np.clip((nc*1.35-al)/.25,0,1)
    HL=lin*.62*b*(1-gone*.86)-lin*.10*(gone>0)*b;H=np.where(lk,np.maximum(HL,H),H);bed=np.clip(-D/np.maximum(RR,1e-6),0,1);H=np.where(D<=0,np.maximum(H*0+HL*(D>-lin*.15),-depth*np.sqrt(np.clip(1-(1-bed)**2,0,1))),H)
    if nc>0:   # rubble falls into the bed, scar fills it
        n=noise(X.shape[0],X.shape[1],3,3)*.6+noise(X.shape[0],X.shape[1],7,4)*.5;H=np.where(D<=0,H+(nc**1.2)*(depth*.80+lin*.16*n)*np.clip(bed*2.5,0,1),H)
    H=H+relief*np.sin(X*1.7+.6)*np.cos(Z*1.1)
    V=np.stack([X.ravel(),H.ravel(),Z.ravel()],1);n_=len(xs);a=(np.arange(len(zs)-1)[:,None]*n_+np.arange(n_-1)[None]).ravel();F=np.concatenate([np.stack([a,a+n_,a+1],1),np.stack([a+1,a+n_,a+n_+1],1)])
    return trimesh.Trimesh(V,F,process=False),dict(X=X,Z=Z,H=H,D=D,I=I,T=T,R=RR,d1=d1,cid=cid,edge=edge,lk=lk&(HL>=dome*s-1e-6),al=al,side=side,fr=fr),(x0,z0,step)
def noise(h,w,s,seed):r=np.random.default_rng(seed).standard_normal((h,w));g=gaussian_filter(r,s);return g/g.std()
def shot(mesh,A,gr,pitch,w,h,ext,cen,cs,aon=14,yaw=0,nr=.20,lin=.05):
    R=nview(yaw,pitch);c=np.array(cen,float);I,t,N,P=cast(mesh,R,c,ext,w,h);ac=ao(I,t,N,P,cs*1.6,aon);X=P@R+c;x0,z0,st=gr;hit=t>=0
    j=np.clip(np.round((X[...,0]-x0)/st).astype(int),0,A['X'].shape[1]-1);i=np.clip(np.round((X[...,2]-z0)/st).astype(int),0,A['X'].shape[0]-1);q={k:A[k][i,j] for k in A}
    Lk=np.array([-.55,.62,.56]);Lk/=np.linalg.norm(Lk);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);n1=vn(X,26/cs*.22,3);n2=vn(X,60/cs*.22,7);df=np.clip(N@Lk,0,1);sp=np.clip(N@Hh,0,1);v=.05+.60*df*(.30+.70*ac)+.13*ac+.30*sp**40+.022*n1+.014*n2
    ton=np.random.default_rng(2).uniform(-.05,.05,99999)[q['cid']];v=v+np.where(q['lk']|(q['D']<0),0,ton);z=P[...,2];e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=(np.roll(z,(dy,dx),(0,1))-z>cs*.30)
    s=h/ext;nuc=np.hypot(q['d1'],0*q['d1'])<cs*nr;ring=(q['d1']<cs*(nr+.05))&~nuc
    return dict(lin=lin,v=np.clip(v,0,.999).astype(np.float32),e=e|~hit,ac=ac.astype(np.float32),D=q['D'].astype(np.float32),I=q['I'].astype(np.int8),T=q['T'].astype(np.float32),R=q['R'].astype(np.float32),y=X[...,1].astype(np.float32),lk=q['lk'],al=q['al'].astype(np.float32),nuc=nuc&~q['lk']&(q['D']>0),ring=ring&~q['lk']&(q['D']>0),sd=q['side'].astype(np.int8),cid=q['cid'].astype(np.int32),edge=(q['edge']/cs).astype(np.float32),fr=q['fr'].astype(np.float32),s=s,w=w,h=h,Rm=R,c=c)
def pix(o,p):q=(np.asarray(p,float)-o['c'])@o['Rm'].T;return q[...,0]*o['s']+o['w']/2,o['h']/2-q[...,1]*o['s']
def dith(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def pal(v,p,b,a=.75):return p[np.clip(np.floor(v*len(p)+b*a),0,len(p)-1).astype(int)].astype(np.uint8)
def paint(o,sick=0.,dead=0.):
    """static colours: sick 0..1 dulls the liver cells, dead 0..1 greys the lining"""
    h,w=o['v'].shape;b=dith(h,w);v=o['v'];im=pal(v,MOSS,b)
    if sick>0:k=(b+.5)<sick;im[k]=pal(v*.96,DULL,b)[k]
    k=o['ring'];im[k]=(im[k]*.72).astype(np.uint8);k=o['nuc'];im[k]=pal(np.clip(v*.62-.02,0,.99),hx('06101c 0c2030 143448 1e4c5e 2e6a74 4a8c8c 7cb4a8 b8dcc8'),b)[k]
    im[o['lk']]=pal(np.clip(v*1.06,0,.99),ROSE,b)[o['lk']]
    k=(o['D']>=0)&~o['lk']&(o['D']<o['lin']*1.12);im[k]=pal(np.clip(v*.92,0,.99),ROSE if dead<.3 else ASH,b)[k]
    if dead>0:k=o['lk']&(o['al']<dead*1.35);im[k]=pal(v*.85,ASH,b)[k]
    k=(o['D']<0)&~o['lk'];im[k]=pal(np.clip(v,0,.99),BED,b)[k]
    im[o['e']]=(5,8,12);return im
if __name__=='__main__':
    o={}
    if 'far' in sys.argv:
        S=far_net();m,A,g=build(S,-1.75,1.75,-6.3,6.4,.0125,.185,.044,.052,4,.085,relief=.05);print(len(m.faces),time.time()-t0,flush=True)
        for nm,p,hh in(('far',54,1020),):d=shot(m,A,g,p,320,hh,hh/100.,(0,0,0.05),.185,lin=.044);d['S']=S;pickle.dump(d,open(Q+'a/far.pkl','wb'));im=paint(d);cv2.imwrite(Q+'t/far.png',np.concatenate([im[:510],im[510:]],1)[...,::-1])
    if 'near' in sys.argv:
        P=bez([(-.9,-4.3),(-1.6,-2.4),(.95,-1.3),(-.75,.5),(.35,1.7),(.9,4.3)],80);L=[];KS=(0,.2,.4,.6,.8,1.)
        for k in KS:
            S=[(P,.27*(1-.42*k),.30*(1-.42*k))];m,A,g=build(S,-1.75,1.75,-4.1,4.1,.0125,.62,.20,.205,6,.26,nc=k);d=shot(m,A,g,44,330,560,560/112.,(0,0,0),.62,aon=12,nr=.17,lin=.20);L.append(d);print(k,round(time.time()-t0,1),flush=True)
        pickle.dump(dict(L=L,P=P),open(Q+'a/near.pkl','wb'));cv2.imwrite(Q+'t/near.png',np.concatenate([paint(L[i],k,k) for i,k in((0,0.),(2,.3),(5,.9))],1)[...,::-1])
    print(time.time()-t0)
