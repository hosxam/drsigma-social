"""five faceted gallstones, each with 24 tumbling poses"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from geo_liv import *
Q='/home/claude/px/vid/quietstones/'
P1=[hx('2a1a10 4e3420 785434 a07a4e c49e6c dcbe8c ecd8ae f6eacc fdf8e6 ffffff'),hx('241c14 463a2a 6c5c44 948264 b8a686 d2c4a6 e6dcc4 f2ecda fcf9f0 ffffff'),hx('2c160c 542c18 804a28 a86c3c cc9458 e2b67e f0d2a4 f8e8c8 fef8e8 ffffff')]
GOLD_=hx('3a1404 6e2c06 a64e0c d67a18 f2a42c fcc650 fee088 fff2be fffbe6 ffffff')
R=[17,16,14.5,13,11.5]
def rock(seed):
    r=np.random.default_rng(seed);p=r.standard_normal((26,3));p/=np.linalg.norm(p,axis=1)[:,None]
    for _ in range(60):
        d=p[:,None]-p[None];n=np.linalg.norm(d,axis=-1)+np.eye(26)*9;p=p+(d/n[...,None]**3).sum(1)*.02;p/=np.linalg.norm(p,axis=1)[:,None]
    m=trimesh.Trimesh(p*r.uniform(.94,1.05,(26,1)),process=False).convex_hull
    m=trimesh.Trimesh(m.vertices[m.faces].reshape(-1,3),np.arange(len(m.faces)*3).reshape(-1,3),process=False)   # hard facets
    return m
def fac(k,r,pal,n=24,big=False):
    m=rock(k+3);o=[];w=int(2*r+8)|1
    for i in range(n):
        a=2*np.pi*i/n;T=trimesh.transformations.rotation_matrix(-a,[.25,.15,1]);v=trimesh.transform_points(m.vertices,T);O._C['st']=[('s',trimesh.Trimesh(v,m.faces,process=False))]
        d=sprite([('st','.',pal,'bone')],w=w,h=w,ext=w/r,cen=(0,0,0),yaw=0,pitch=0,aon=4,aol=.3,edge=.02,gain=1.02);im,mm=d['im'],d['m']
        q=np.pad(mm,1);e=(cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0)&~q;I=np.pad(im,((1,1),(1,1),(0,0)));I[e]=(24,8,8);o.append((I,q|e))
    return o
o=dict(R=R,s=[fac(k,R[k],P1[k%3]) for k in range(4)]+[fac(4,R[4],GOLD_)],big=[fac(k,21,P1[k%3],8) for k in range(8)]+[fac(k,21,GOLD_,8) for k in(8,9)])
pickle.dump(o,open(Q+'a/stone.pkl','wb'))
c=[np.full((60,60,3),(60,70,30),np.uint8) for _ in range(20)]
for i,L in enumerate(o['s']*2+o['big']):
    a,m=L[(i*5)%len(L)];h=len(a);c[i][2:2+h,2:2+h][m]=a[m]
cv2.imwrite(Q+'t/stone.png',cv2.resize(np.concatenate([np.concatenate(c[:10],1),np.concatenate(c[10:],1)]),None,fx=3,fy=3,interpolation=0)[...,::-1])
