import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
for n,m in O._load('sbowel'):print(n,len(m.vertices),len(m.faces),m.is_watertight,m.bounds.round(3).tolist(),len(m.split(only_watertight=False)))
