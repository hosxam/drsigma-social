import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
def V(f,r):return np.concatenate([np.asarray(m.vertices) for n,m in O._load(f) if re.search(r,n)])
b=V('bladder','.');r=V('colon','rectum');s=V('skinm','.');s=s[np.abs(s[:,0])<.012];pu=V('pelvis','pubis_comp');pu=pu[np.abs(pu[:,0])<.012];sg=V('colon','sigmoid')
for nm,v,ys in(('blad',b,np.arange(.012,.05,.005)),('rect',r,np.arange(-.036,.114,.01)),('pub',pu,np.arange(-.02,.06,.01)),('skin',s,np.arange(-.02,.30,.02))):
    for y in ys:
        q=v[np.abs(v[:,1]-y)<.004]
        if len(q):print(nm,round(y,3),'x',q[:,0].min().round(3),q[:,0].max().round(3),'z',q[:,2].min().round(3),q[:,2].max().round(3))
LAY=[('pelvis','compact|sacrum|coccyx','bone','bone'),('sbowel','ileum|jejunum','gut','tube'),('colon','caecum|appendix|sigmoid|rectum|ascending','colon','haustra'),('bladder','.','uterus','lobe')]
def cl(v,n):v=v.copy();v[:,0]=np.minimum(v[:,0],0);return v
a=sprite(LAY,w=420,h=600,ext=.34,cen=(0,.10,0),yaw=-90,pitch=0,aon=8,deform=cl)
b=sprite(LAY[1:],w=420,h=600,ext=.34,cen=(0,.10,0),yaw=-90,pitch=0,aon=8)
show([a,b],'/home/claude/px/vid/lowpuddle/t/ex2.png',k=1)
