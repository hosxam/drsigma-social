"""glass man: the real windpipe, voice box and lungs in his own body frame"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
L='/home/claude/px/vid/lockedjaw/a/'
KW=dict(w=300,h=520,ext=.60,cen=(0,.62,0),yaw=0,pitch=0,aon=14)
BL=hx('040a1e 08142e 0e2044 163060 20447e 2e5c9e 4078bc 5a98d6 82baea b0d8f6 e0f2fe')
g=lambda d:{k:d[k] for k in('im','m','view')}
o=dict(skin=g(sprite([('skinm','.',BL,'skin')],**KW)),lung=g(sprite([('lung','.','lung','lung')],**KW)),air=g(sprite([('larynx','.','cart','cartilage'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],**KW)))
pickle.dump(o,open(L+'air.pkl','wb'));show(list(o.values()),L+'../t/air.png',k=1)
