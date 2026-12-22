import sys;sys.path.insert(0,'/home/claude/px/vid/epidural');sys.argv=['x']
from sec import *
import pickle
im=Sec('ax',161.,True).render(0.,0,0.);pickle.dump(np.asarray(im),open('/home/claude/px/vid/floorhole/a/ct.pkl','wb'));cv2.imwrite('/home/claude/px/vid/floorhole/st.png',im[...,::-1]);print(im.shape)
