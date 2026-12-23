import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
for n,m in O._load('brain') if 0 else load('hra/brain.glb'):
    v=np.asarray(m.vertices);print(n,v.min(0).round(3),v.max(0).round(3))
