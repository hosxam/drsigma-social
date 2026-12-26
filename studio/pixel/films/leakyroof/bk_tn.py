import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from bk_body import *
o=[]
for w,ne in((68,6),(71,8),(74,10)):
    p=dict(TIE,waist=(w,0,0),neck=(ne,0,0));q=poser(p)(np.array([[0,.757,.126]]),'h_brow')[0];R=nview(66,4);v=(q-np.array([0,-.36,.17]))@R.T;s=360/1.42;o.append((v[0]*s+165,180-v[1]*s))
print(o);pickle.dump(o,open(P+'a/tnose.pkl','wb'))
