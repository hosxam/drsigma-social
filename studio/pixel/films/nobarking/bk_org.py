"""real meshes: pelvis and spine with the marrow lit inside; bowel"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import pickle,time;t0=time.time();A_='/home/claude/px/vid/nobarking/a/'
BON=hx('2c1e2e 4a3440 6e5254 947468 b89a80 d6bc9a ecd9b8 faefd6 fffdf0');o={}
print({n:names(n)[:6] for n in('pelvis','sbowel','colon')})
o['pel']=sprite([('pelvis','.',BON,'bone')],300,520,ext=.50,cen=(0,.02,0),aon=16)
o['mar']=sprite([('pelvis','spongy','inflamed','bone')],300,520,ext=.50,cen=(0,.02,0),aon=10)
o['gut']=sprite([('sbowel','.','gut','lobe'),('colon','.','colon' if 'colon' in P_ else 'liver','lobe')],300,520,ext=.56,cen=(0,.06,.02),aon=16)
o={k:dict(im=v['im'],m=v['m']) for k,v in o.items()};pickle.dump(o,open(A_+'org.pkl','wb'));print(list(P_),time.time()-t0)
cv2.imwrite('/home/claude/px/vid/nobarking/t/org.png',np.concatenate([np.where(v['m'][...,None],v['im'],40) for v in o.values()],1)[...,::-1].astype(np.uint8))
