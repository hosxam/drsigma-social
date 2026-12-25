"""lungs + airway in the same frame as the bust; close-up of the right apex"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
L='/home/claude/px/vid/lastone/a/'
print(names('lung'),names('trachea'),names('bronchus')[:4])
RO=hx('240a10 44141c 6c222a 96363a b84e4c d06a62 e28a7c eeaa98 f6c8b6 fde4d6 ffffff')
ly=[('lung','.',RO,'lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')]
def sv(n,d):pickle.dump({k:d[k] for k in('im','m','pid','P','view','names')},open(L+n+'.pkl','wb'))
a=sprite(ly,w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0);sv('lungW',a)
X=a['P'][a['pid']==a['names'].index('VH_M_right_apical_bronchopulmonary_segment')];top=X[X[:,1].argmax()];print('right apex',top,X.mean(0))
c=(top[0]-.012,top[1]-.075,.02)
b=sprite(ly,w=360,h=620,ext=.235,cen=c,yaw=0,pitch=0);sv('lungC',b)
show([a,b],'/home/claude/px/vid/lastone/t/lung.png',k=1)
