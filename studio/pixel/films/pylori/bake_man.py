import sys;sys.path.insert(0,'/home/claude/px/vid/vertigo')
from body import *
import pickle
SH=hx('080a18 10142c 1a2244 28345e 3a4a7a 506496 6c82b0 90a4c8 b8c6de dce4f0 ffffff');HR=hx('07070a 0e0e14 191920 27272f 393942 50505a 6c6c76 8c8c94 b0b0b6 d0d0d4 f0f0f2')
o={}
o['front']=person(E3,E3,E3,300,520,.80,(0,.535,0),aon=14,pal=SH,hair=HR)
o['prof']=person(E3,E3,Ry(90),300,520,.46,tuple(NK+[.045,.035,0]),aon=14,pal=SH,hair=HR)
pickle.dump(o,open('/home/claude/px/vid/pylori/assets_local/man.pkl','wb'));q=[]
for k in o:a=o[k]['im'].copy();a[~o[k]['m']]=(40,44,60);q.append(a);print({a:getattr(b,'shape',b) for a,b in o[k].items()})
cv2.imwrite('/tmp/py/man.png',np.concatenate(q,1)[...,::-1])
