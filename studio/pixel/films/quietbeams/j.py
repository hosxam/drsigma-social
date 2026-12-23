import sys;sys.path.insert(0,'/home/claude/px/vid/quietbeams')
from handrig import *
T=lambda p:np.round(np.array([(p-wr)@lat,(p-wr)@u,-(p-wr)@n])*10,2)
print('el',T(el))
for f in range(1,6):print(f,[T(B[f'finger{f}-{j}.L'][0]).tolist() for j in(1,2,3)],T(B[f'finger{f}-3.L'][1]).tolist())
print(FK.shape);q=np.array([T(p) for p in V[np.unique(FK)]]);print(q.min(0),q.max(0))
for y in(-15,-10,-6,-3,-1,0,2,5,8):
    k=np.abs(q[:,1]-y)<.8;print(y,q[k].min(0),q[k].max(0))
import organ as O
for n,m in O._load('knee')+O._load('pelvis'):print(n,len(m.faces),np.round(m.bounds,3).tolist())
