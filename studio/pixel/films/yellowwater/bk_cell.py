"""a red cell: eight views whole, then swelling, splitting, an empty torn skin; plus the way blood creeps through the water round the brain"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/yellowwater')
from organ import *
import organ as O,math,heapq
A_='/home/claude/px/vid/yellowwater/a/'
RP=hx('2a040a 540a14 80121c a81e26 c83030 e04a40 f06c58 fa9478 ffc0a4 ffe4d2 ffffff');GP=hx('3a1420 5e2632 8a4048 b06262 cc8480 e0a69e eec4ba f8dcd2 fdeee8 ffffff ffffff')
S0=trimesh.creation.icosphere(5,1.);U=np.asarray(S0.vertices);r_=np.hypot(U[:,0],U[:,2])
def disc(k):
    """k 0 = dimpled disc, 1 = tight ball"""
    h=(.16+.62*r_**2-.42*r_**4)*np.sign(U[:,1])*np.sqrt(np.clip(1-r_**2,0,1))**.75*1.05;d=np.stack([U[:,0]*1.12,h,U[:,2]*1.12],1);return d*(1-k)+U*.94*k
def shot(V,F,ry,rx,pal):
    a,b=np.radians([ry,rx]);R=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])@np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);m=trimesh.Trimesh(V@R.T*.05,F,process=False);O._C['C']=[('C',m)];d=sprite([('C','.',pal,'smooth')],w=52,h=52,ext=.13,cen=(0,0,0),yaw=0,pitch=0,aon=12,aol=.03,edge=.01);return d['im'],d['m']
F0=np.asarray(S0.faces);o=dict(whole=[],pop=[])
for i in range(12):o['whole'].append(shot(disc(0),F0,25*math.sin(i*.52+1),20+i*30,RP))
for k in(.25,.5,.75,1.):o['pop'].append(shot(disc(k)*(1+.12*k),F0,20,50-10*k,RP))
c=U[F0].mean(1);ax=np.array([.5,.5,.7]);ax/=np.linalg.norm(ax);rn=np.random.default_rng(3);jag=.10*np.sin(np.arctan2(c[:,0],c[:,1])*7)+.06*np.sin(np.arctan2(c[:,1],c[:,2])*11)
for w in(.93,.72,.45,.15):k=(c@ax)<w+jag;q=1.05-.10*(.93-w);cr=1+.10*np.sin(U[:,0]*9+2)*np.sin(U[:,1]*8)*(1-w);o['pop'].append(shot(U*q*cr[:,None],F0[k],0,0,RP if w>.9 else GP))
pickle.dump(o,open(A_+'cell.pkl','wb'));cv2.imwrite(A_+'../v/cell.png',cv2.resize(np.concatenate([np.where(m[...,None],a,np.uint8([60,130,200])) for a,m in o['whole'][:6]+o['pop']],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
# creeping field on the section (head rows), never into the chambers inside the brain
from comp import comp
L=pickle.load(open(A_+'long.pkl','rb'));HR=360;_,f,_=comp(L,0,0,HR);f=f&~((L['cls'][:HR]==0)&(L['Y'][:HR]>.762));S=L['S'];wx=lambda z,y:(int((z-L['z0'])*S),int((L['yt']-y)*S));ys,xs=np.nonzero(f);t=np.array((343,170));j=np.argmin((xs-t[0])**2+(ys-t[1])**2);src=(int(xs[j]),int(ys[j]));print('source',src)
g=cv2.distanceTransform(f.astype(np.uint8),cv2.DIST_L2,3);D=np.full(f.shape,1e9);D[src[1],src[0]]=0;Q=[(0.,src[1],src[0])];g2=cv2.dilate(f.astype(np.uint8),np.ones((3,3)))>0
while Q:
    d,i,k=heapq.heappop(Q)
    if d>D[i,k]:continue
    for a in(-1,0,1):
        for b in(-1,0,1):
            u,v=i+a,k+b
            if (a or b) and 0<=u<HR and 0<=v<f.shape[1] and g2[u,v]:
                e=d+math.hypot(a,b)*(1. if f[u,v] else 3.)
                if e<D[u,v]:D[u,v]=e;heapq.heappush(Q,(e,u,v))
D[~f]=1e9;print('reach',np.percentile(D[f],[10,50,90,100]),(D[f]>1e8).sum());np.savez(A_+'creep.npz',D=D.astype(np.float32),src=src,f=f)
