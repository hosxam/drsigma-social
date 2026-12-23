"""throat sections (normal jaw and coughing mouth), x-ray with the lower right lobe solid"""
import sys,time;sys.path[:0]=['/home/claude/px/vid/nightpatrol','/home/claude/px/mesh']
from qsec import *
import pickle,re,cv2
D='/home/claude/px/vid/nightpatrol/a/';t0=time.time()
o={}
V1=(False,1.50,110,330);V2=(False,1.92,146,300);V0=(False,1.62,98,330)
o['V1'],o['V2'],o['V0']=V1,V2,V0
o['lens']=paint(*V1,4,0);o['big']=paint(*V2,4,0);o['shut']=paint(*V0,4,0);o['cough']=paint(*V0,22,-.7);print(time.time()-t0,flush=True)
pickle.dump(o,open(D+'sec.pkl','wb'))
cv2.imwrite(D+'../t/sec.png',np.concatenate([o[k]['im'] for k in('lens','big','shut','cough')],1)[...,::-1])
