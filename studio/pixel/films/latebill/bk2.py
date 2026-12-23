"""throat (lockedjaw mesh), kidneys"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
import pickle,numpy as np,cv2
from thr import *
import thr as TH
O_='/home/claude/px/vid/latebill/'
D=pickle.load(open('/home/claude/px/vid/lockedjaw/a/thr.pkl','rb'));o={}
for k,n in(((0.,1.,0.),0),((0.,1.,.8),1),((0.,1.,-.8),2)):
    d=prep({q:(v.astype(np.float32) if v.dtype==np.float16 else v) for q,v in D[k].items()})
    o['r%d'%n]=shade(d,n*.7,2*(n-1),1,1.,33,(1.,1.),.34);o['c%d'%n]=shade(d,n*.7,2*(n-1),1,1.,33,(0.,0.),.40)
o['ton']=[TH.px(s*16.5,3,6.) for s in(-1,1)]
pickle.dump(o,open(O_+'a/thr.pkl','wb'));cv2.imwrite(O_+'t/thr.png',np.concatenate([o['r0'],o['c0'],o['r1']],1)[...,::-1]);print(o['ton'])
