import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from bake4 import *
lp=lambda d:[float(np.ravel(q)[0]) for q in d['pix'](LP[None])]
dump('press',[keep(press(k,aon=20)) for k in(0,.35,.7,.9,1.)])
