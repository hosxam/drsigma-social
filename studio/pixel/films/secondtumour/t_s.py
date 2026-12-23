import sys;sys.path.insert(0,'/home/claude/px/vid/secondtumour')
import time;a=time.time()
from scen import *
print('load',time.time()-a);print({k:(v['im'].shape,list(v)) for k,v in HP.items()})
I=[hook(.05,0,0),hook(.6,1,1),surg(.5,'sur',2),neck(1,1,1),tissue(1,.0),tissue(1,1.),helix(.3)[0],body(1,60,1,0,.4),body(1,340,1,1,1)]
J=[kidney(1,1),kidney(1,1,leak=1),medulla(1,-1),medulla(1,.9),ring(1,0),ring(1,1),tests(1,1,1,1),leftover(1,.9),doors(1,2,1,0)]
K=[doors(1,6,0,1),tree(1,1,1),kidney(1,1,calm=.8,shut=1)]+[tower(1,430,-1)[250:770],tower(1,150,.3)[60:580]]
for n,l in(('s1',I),('s2',J),('s3',K)):cv2.imwrite(HERE+'t/%s.png'%n,cv2.resize(np.concatenate(l,1),None,fx=.86,fy=.86,interpolation=cv2.INTER_AREA)[...,::-1])
print(time.time()-a)
