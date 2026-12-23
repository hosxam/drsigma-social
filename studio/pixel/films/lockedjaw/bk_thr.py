import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
from thr import *
import os
K=[(round(i/10,2),.15,0.) for i in range(11)]+[(0.,1.,0.),(0.,1.,.8),(0.,1.,-.8)]
f=D_+'a/thr.pkl';o=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
for k in K:
    if k in o:continue
    d=march(*k);o[k]={q:d[q].astype(np.float16) if q in 'ZNAQ' else d[q] for q in d};pickle.dump(o,open(f+'.tmp','wb'),4);os.replace(f+'.tmp',f);print(k,flush=True)
