import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import pickle
A=dict(w=300,h=520,ext=.74,cen=(.0,.31,.03),yaw=0,pitch=3,aon=24)
GUT=[('colon','.','colon','haustra'),('sbowel','jejunum|ileum','gut','tube'),('liver','.','liver','lobe')]
LUNG=[('lung','.','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')]
o={}
o['skin']=sprite([('skinm','.','skin','skin'),('hair','.',hx('0c0a10 16131c 221e2a 302a3a 40384c 564c64 6c607c'),'smooth')],**A)
o['gut']=sprite(GUT,**A)
o['lung']=sprite(LUNG,**A)
o['lungsick']=sprite([('lung','.','lungsick','lung')],**A)
for k in o:o[k]={a:b for a,b in o[k].items() if a in('im','m','P','pid','names','view')};o[k]['P']=o[k]['P'].astype('f2')
pickle.dump(o,open('/home/claude/px/vid/cdiff/assets_local/body.pkl','wb'))
show(list(o.values()),'/tmp/cd/body.png',k=1)
