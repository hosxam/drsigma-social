"""axial CT through the real liver, spleen, kidneys and the rib cage, seen from the feet: her left is on the right of the picture"""
import sys;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from anat import *
import cv2
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
Y0=.378;S=815.;CW,CH=300,300;cz=-.0;C_=(150,152)
def polys(f,rx='.'):
    o=[]
    for n,m in organ._load(f):
        if not re.search(rx,n):continue
        m=trimesh.Trimesh(m.vertices,m.faces,process=True);s=m.section(plane_origin=[0,Y0,0],plane_normal=[0,1,0])
        if s is None:continue
        for d in s.discrete:o.append(np.stack([d[:,0]*S+C_[0],-(d[:,2]-cz)*S+C_[1]],1))
    return o
def fill(P,close=0,hull=False):
    m=np.zeros((CH,CW),np.uint8)
    if hull and P:P=[cv2.convexHull(np.concatenate(P).astype(np.float32))[:,0]]
    for p in P:cv2.fillPoly(m,[np.round(p).astype(np.int32)],1)
    if close:m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    return m>0
def seg(f,rx,close=5):
    M=np.zeros((CH,CW),np.uint8);k=0
    for n,m in organ._load(f):
        if not re.search(rx,n):continue
        g=trimesh.intersections.mesh_plane(m,[0,1,0],[0,Y0,0]);k+=len(g)
        for a,b in g:cv2.line(M,(int(round(a[0]*S+C_[0])),int(round(-(a[2]-cz)*S+C_[1]))),(int(round(b[0]*S+C_[0])),int(round(-(b[2]-cz)*S+C_[1]))),1,1)
    M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8));f_=np.zeros((CH+2,CW+2),np.uint8);z=M.copy();cv2.floodFill(z,f_,(0,0),2);print(f[-12:],k);return z!=2
nz=lambda s,k:(lambda g:g/g.std())(gf(np.random.default_rng(k).standard_normal((CH,CW)),s));yy,xx=np.mgrid[0:CH,0:CW].astype(float);n1,n3,n9=nz(.8,1),nz(2.2,2),nz(9,3)
sk=[p for p in polys('skinm') if np.ptp(p[:,0])>150 and np.abs(p[:,0].mean()-150)<30];body=fill(sk);print('skin',len(sk),[np.ptp(p,axis=0) for p in sk]);d=edt(body);g=np.full((CH,CW),.02);g[body]=(.20+.014*n1)[body];g[body&(d<2)]=.5
rib=fill(polys('cage','rib|vert'));cart=fill(polys('cage','cart|disc'));hu=np.argwhere(rib|cart)[:,::-1].astype(np.int32);cav=np.zeros((CH,CW),np.uint8);cv2.fillPoly(cav,[cv2.convexHull(hu)],1);cav=(cav>0)|((edt(body)>24)&(yy<150)&(np.abs(xx-150)<104));w=cav&(edt(cav)<7);g[cav]=(.24+.014*n1)[cav];g[w]=(.50+.03*n3)[w]
bk=body&(np.hypot((np.abs(xx-150)-24)/21,(yy-(np.argwhere(rib&(np.abs(xx-150)<6))[:,0].max()-6))/13)<1);g[bk]=(.50+.03*n3)[bk]
li=seg('liver','segment|lobe',7);sp=seg('spleen','.');print('liver',li.sum(),'spleen',sp.sum());ki=seg('/home/claude/px/mesh/k1.glb','capsule|cortex');kr=seg('/home/claude/px/mesh/kr.glb','capsule|cortex');print('kid',ki.sum(),kr.sum())
an=np.arctan2(yy-108,xx-188);st=(np.hypot((xx-186)/43,(yy-106)/29)/(1+.07*np.sin(an*2+1))<1)&cav&~w&~sp&~li;sr=edt(st);g[st]=np.where(sr<4,.58,.36+.03*n3)[st];air=st&(yy<96+1.2*n9)&(sr>4);g[air]=.03
g[li]=(.60+.018*n1+.012*n3)[li];g[sp]=(.70+.02*n1)[sp]
r=np.random.default_rng(3);
for i in range(26):
    q=np.argwhere(edt(li)>6);y,x=q[r.integers(len(q))];a=r.uniform(0,3.1);cv2.line(g,(x,y),(int(x+9*math.cos(a)) if 0 else int(x+9*np.cos(a)),int(y+9*np.sin(a))),.72,1)
for k in(ki,kr):
    e=edt(k);g[k]=np.where(e<6,.84,.66+.03*n3)[k]
g[cart]=.56;e=edt(rib);g[rib]=np.where(e<2.2,.98,.74+.05*n3)[rib]
vy=np.argwhere(rib&(np.abs(xx-150)<8));vt=vy[:,0].min();can=np.hypot((xx-150)/8,(yy-(vt+37))/6)<1;g[can]=.42
for x,y,q,v in((158,vt-11,9,.93),(128,vt-14,10,.80)):k=np.hypot(xx-x,yy-y)<q;g[k]=v;g[np.abs(np.hypot(xx-x,yy-y)-q)<.8]=.4
g0=g.copy();c=np.argwhere(sp).mean(0)[::-1];print('spleen c',c,np.argwhere(sp).min(0),np.argwhere(sp).max(0))
# the injury: a dark jagged line through the spleen and a grey rim of blood round it
rim=(cv2.dilate(sp.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0)&cav&~sp&~rib&~li&(edt(cav)>3);g[rim&~st]=(.46+.02*n1)[rim&~st]
T_L=np.array([(-20,-9),(-11,-3),(-6,-6),(2,2),(9,1),(17,9)],float)+c;lac=np.zeros((CH,CW),np.uint8);cv2.polylines(lac,[T_L.round().astype(np.int32)],False,1,3);cv2.line(lac,tuple(T_L[3].round().astype(int)),tuple((T_L[3]+[5,-9]).round().astype(int)),1,2);k=(lac>0)&sp;g[k]=(.40+.03*n1)[k]
pickle.dump(dict(v=np.clip(g,0,.99),sp=sp,lac=k,c=c,rim=rim),open(A_+'ct.pkl','wb'));CT=hx('020306 0a0e14 151b24 222a36 323c4a 465262 5e6c7c 7a8898 98a6b4 b6c2cc d4dce2 f4f8fa')
cv2.imwrite(T_+'ct.png',cv2.resize(CT[np.clip(np.floor(np.clip(g,0,.99)*12+np.tile(B8,(38,38))[:CH,:CW]*.7),0,11).astype(int)][...,::-1].astype(np.uint8),None,fx=2,fy=2,interpolation=0))
