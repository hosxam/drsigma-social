import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ,time
f=[m for n,m in organ._load('knee') if n=='VH_M_femur_L'][0]
v=np.asarray(f.vertices);print(v.min(0),v.max(0),f.is_watertight,len(v))
# sphere fit of head: most medial-superior points
from scipy.optimize import least_squares
k=(v[:,1]>v[:,1].max()-.05)&(v[:,0]<v[v[:,1]>v[:,1].max()-.05][:,0].min()+.03);p=v[k]
r=least_squares(lambda q:np.linalg.norm(p-q[:3],axis=1)-q[3],[*p.mean(0),.024],loss='soft_l1',f_scale=.0005).x;print('head',r)
for n,m in organ._load('pelvis'):
    if re.search('compact.*L|sacrum',n):print(n,m.vertices.min(0),m.vertices.max(0),m.is_watertight,len(m.vertices))
F=os.path.abspath;os.chdir('/home/claude/px/mesh')
L=[('knee','VH_M_femur_L',P_['bone'],'bone'),('pelvis','compact|sacrum|coccyx',P_['bone'],'bone')]
t=time.time()
ds=[sprite(L,300,520,ext=.30,cen=(.09,-.03,0),yaw=y,pitch=0,aon=8) for y in(0,-25,20)];print(time.time()-t)
show(ds,'/home/claude/px/vid/icecreamhip/t/hip0.png',k=1.6)
