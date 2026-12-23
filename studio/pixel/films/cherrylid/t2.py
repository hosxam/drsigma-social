import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
M=dict(__import__('organ')._load('larynx'))
e=M['VH_M_epiglottic_cartilage'];v=np.asarray(e.vertices)
for y in np.linspace(.665,.70,9):
    k=np.abs(v[:,1]-y)<.0025;print(round(y,4),'x',v[k,0].min().round(4),v[k,0].max().round(4),'z',v[k,2].min().round(4),v[k,2].max().round(4),'midz',v[k&(np.abs(v[:,0]+.0035)<.003),2].round(4)[:8])
L=[('larynx','thyroid|cricoid','cart','cartilage'),('larynx','aryt|cornic','bone','cartilage'),('larynx','epigl','inflamed','wet'),('trachea','.','cart','cartilage')]
L2=[('trachea','VH_M_trachea$|carina','lung','wet'),('trachea','cartilage','cart','cartilage')]
o=[sprite(L,w=300,h=420,ext=.11,cen=(-.003,.66,.035),yaw=y,pitch=p,aon=14,aol=.02) for y,p in((90,0),(35,15),(180,30),(0,45))]
o.append(sprite(L2,w=300,h=420,ext=.16,cen=(-.003,.61,.02),yaw=90,pitch=0,aon=10,aol=.02))
show(o,'/home/claude/px/vid/cherrylid/ref/l.png',1.3)
