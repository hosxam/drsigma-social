import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from thr import *
o={}
for j,s in enumerate((0.,.8,-.8)):
    d=march(0.,1.,s,S=6.6,cx=1.5,cy=0.);o[j]={q:(v.astype(np.float32) if v.dtype==np.float64 else v) for q,v in d.items()}
pickle.dump(o,open(D_+'a/thr.pkl','wb'));cv2.imwrite(D_+'t/thr.png',shade(prep(o[0]),lx=8,red=(.2,.2),amb=.45)[...,::-1])
