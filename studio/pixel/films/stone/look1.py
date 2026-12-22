import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import numpy as np
for f in('bladder','pelvis','skinm','colon'):
    for n,m in load('hra/%s.glb'%f)[:40]:print(f,n,m.bounds.round(3).tolist(),len(m.faces))
for f in('k1.glb','kr.glb','k3.glb'):
    for n,m in load(f):print(f,n,m.bounds.round(3).tolist(),len(m.faces))
