import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/cdiff')
from bake_bugs import *
pickle.dump(bake('cdn',52),open(OUT+'cdn.pkl','wb'))
