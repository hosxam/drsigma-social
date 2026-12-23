"""real colon mesh + way along it (geodesic from the anal end), centre line"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
HERE='/home/claude/px/vid/hiddenbump/'
K=dict(w=300,h=520,ext=.505,cen=(.012,.190,.03),yaw=-4,pitch=2)
o={};d=sprite([('colon','(?<!appendix)$','colon','haustra')],aon=22,**K);a=sprite([('colon','.','colon','haustra')],aon=16,**K)
s=sprite([('sbowel','jejunum|ileum','gut','tube')],aon=14,**K)
def polyd(X,Y,pts):
    b=np.full(X.shape,1e9);T=np.zeros(X.shape);n=len(pts)-1
    for i in range(n):
        (ax,ay),(bx,by)=pts[i],pts[i+1];vx,vy=bx-ax,by-ay;q=np.clip(((X-ax)*vx+(Y-ay)*vy)/(vx*vx+vy*vy+1e-9),0,1);d=np.hypot(X-ax-vx*q,Y-ay-vy*q);u=d<b;b[u]=d[u];T[u]=(i+q[u])/n
    return b,T
PT=[(147,492),(147,460),(147,430),(145,404),(120,388),(103,364),(114,340),(140,336),(150,354),(140,376),(162,366),(196,382),(220,356),(236,306),(248,246),(256,186),(264,126),(262,80),(244,58),(232,84),(204,116),(160,138),(112,160),(72,186),(66,152),(82,118),(66,100),(46,130),(40,190),(44,250),(56,310),(68,346)]
P=np.array(PT,float);
for _ in range(3):P=np.concatenate([P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,2),P[-1:]])
L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=np.linspace(0,L[-1],150);C=np.stack([np.interp(q,L,P[:,i]) for i in(0,1)],1);m=d['m'];yy,xx=np.mgrid[0:520,0:300].astype(float);w=np.where(m,polyd(xx,yy,C)[1],9.)
o=dict(im=a['im'],m=a['m'],cm=m,w=w.astype('f4'),line=C,sb=s['im'],sm=s['m'],full=d['im']);pickle.dump(o,open(HERE+'a/colon.pkl','wb'));A=d['im'].copy();A[~m]=(13,17,25)
for p in np.round(C).astype(int):cv2.circle(A,tuple(int(q) for q in p),1,(255,255,0),-1)
cv2.imwrite(HERE+'t/c.png',A[...,::-1])
