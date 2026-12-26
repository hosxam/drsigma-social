import sys;sys.path.insert(0,'/home/claude/px/mesh')
import os,pickle;os.chdir('/home/claude/px/mesh')
from kid2 import *
r=kidney2(1.15);print(type(r),[getattr(x,'shape',x) if not isinstance(x,dict) else x.keys() for x in r])
im,m=r[0][:, ::-1].copy(),r[1][:, ::-1].copy()
pickle.dump(dict(im=im,m=m,w=im.shape[1]),open('/home/claude/px/vid/slowriver/a/kcut.pkl','wb'))
