"""the sensing cells: one inner row, three outer rows, bundles of tiny hairs. two states: awake, faded"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
from rend import *
import time
q=int(sys.argv[1]);t=time.time();NC=7
def scene(fade,sway=0.):
    S=Scene();fl=np.array([1,-1,1]);rg=np.random.default_rng(3);cid=0
    # top plate of the sheet, gentle bumps, pits between the rows
    nx,nz=220,220;X=np.linspace(-6.5,6.5,nx);Z=np.linspace(-6,5.5,nz);G=np.zeros((nx,nz,3));G[...,0]=X[:,None];G[...,2]=Z[None];G[...,1]=.10*vn(np.stack([G[...,0],0*G[...,0],G[...,2]],-1)+20,1.1,4)-.35*np.exp(-((G[...,2]-1.35)/.55)**2)-.03*(G[...,2]-0)
    S.grid(G*fl,np.concatenate([G,np.full((nx,nz,1),-1.)],-1),1)
    for r,(z0,kind) in enumerate(((3.1,0),(-.35,1),(-2.3,1),(-4.2,1))):
        for i in range(-4,5):
            x0=i*1.55+(.78 if r%2 else 0);cid=r*20+i+5
            e=trimesh.creation.icosphere(4);v=np.asarray(e.vertices)*np.array([.68,.24,.80 if kind else .62])+np.array([x0,.06-.03*z0,z0]);S.add(v*fl,e.faces,np.c_[v-[x0,0,z0],np.full(len(v),cid)],2)
            n=11 if kind else 13
            for row in range(3):
                for j in range(n):
                    u=(j-(n-1)/2)/((n-1)/2)
                    if kind:dx=.52*u;dz=.30-.46*abs(u)-.15*row*0+.17*row      # W / V shape, tallest at the outer side
                    else:dx=.58*u;dz=.05*u*u+.17*row
                    h=(1.55,1.12,.72)[row]*(1 if kind else 1.12)*(1-.10*abs(u))
                    if fade:
                        if rg.random()<.38:continue
                        h*=rg.uniform(.45,.85)
                    b=np.array([x0+dx,.24-.03*z0,z0+dz-.1]);le=(rg.normal(0,.34),rg.normal(.1,.30)) if fade else (.10*u+sway,-.06*(1-row*.3)+sway*.3)
                    k=np.linspace(0,1,7)[:,None];C=b+k*np.array([0,h,0])+(k**1.8)*np.array([le[0],-.25*abs(le[0])*fade,le[1]])*h
                    S.tube(C*fl,np.array([.045,.062,.068,.07,.07,.066,.03])*1.15,3,at=cid,k=7)
    return S
def fixat(S):
    for A,M in zip(S.A,S.M):
        if M[0]==3:A[:,3]=A[:,2]
R=rot(-16,40);SC=47;o={}
for n,f,sw in(('a0',0,0),('a1',0,.22),('a2',0,-.2),('f',1,0)):
    S=scene(f,sw);fixat(S);b=S.cast(R=R,c=(0,-.3,-.35),w=300,h=520,aon=q,aol=SC*1.2,scale=SC);pt=b['part'];A=b['A'];nn=vn(A[...,:3]*1.+30,6.,5);v=light(b['N'],b['ao'],.03*SC*nn*(pt==2)+.05*SC*vn(A[...,:3]+30,3.,6)*(pt==1),.35,.22,.60);ed=edges(b['P'],b['m'],.22*SC)
    ci=np.where(pt>=2,np.round(A[...,3]),-1).astype(np.int16)
    # tubes only touch their own cell: heal ids blended by interpolation
    o[n]=dict(v=v.astype(np.float32),pt=pt.astype(np.int8),id=ci,ed=ed,L=(A[...,0]*(pt==3)).astype(np.float32));print(n,round(time.time()-t,1),flush=True)
pickle.dump(o,open(OUT+'a/hair.pkl','wb'))
P1=hx('2a1030 4a1c4c 743068 a04c84 c8749c e6a4b8 fad4d4');P2=hx('4a1c08 8a3c10 c46a1c ec9c34 fcc864 ffe8a4 fffbe4');G2=hx('201c28 38343f 565260 767284 9894a2 bab6be dcd8da')
def col(d,p2):
    im=color(np.where(d['pt']==1,0,np.where(d['pt']==2,1,np.where(d['pt']==3,2,255))),d['v'],{0:P1,1:p2,2:p2});im[d['ed']]=(24,8,24);return im
cv2.imwrite(OUT+'p3.png',cv2.resize(np.concatenate([col(o['a0'],P2),col(o['a1'],P2),col(o['f'],G2)],1),None,fx=2,fy=2,interpolation=0)[...,::-1])
