import sys;sys.path.insert(0,'/home/claude/px/vid/bothnames');sys.path.insert(0,'/home/claude/px/vid/bothnames/mb')
from kit import *
import people as PP
import facep
A='/home/claude/px/vid/bothnames/';ld=lambda n:pickle.load(open(A+n+'.pkl','rb'))
BG=bgd('0a1a5a 102a80 1838a0 2450c0',3);o=[]
m=ld('a/male');im=BG.copy();im[m['bm']]=(m['b'][m['bm']]*.6).astype(np.uint8);im[m['m']]=m['im'][m['m']];o.append(im)
v=ld('a/ovu')
for i in(0,3,5):im=BG.copy();im[v['bm']]=(v['b'][v['bm']]*.6).astype(np.uint8);f=v['f'][i];im[f['m']]=f['im'][f['m']];o.append(im)
print(v['fol'],v['tp'][-1])
f=ld('wf/a/faceA')[0];im=BG.copy();a=facep.paint(f['im'],f['P'],f['face'],.9,.5,(0,0));im[f['m']]=a[f['m']];o.append(im)
M_=PP.Man('bust');im=BG.copy();put(im,M_.face(smile=.5),M_.m,150,280,.8);o.append(im)
cv2.imwrite(A+'t/p4.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.1,fy=1.1,interpolation=0))
