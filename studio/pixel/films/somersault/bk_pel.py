import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from geope import *
import pickle
HERE='/home/claude/px/vid/somersault/'
def wd(v,n):v=v.copy();x,y,z=v.T;v[:,0]=x*(1.08+.55*np.clip((.075-y),0,.1)*(z>-.08));return v
BN=hx('241018 42241e 684230 8e6446 b2885e d0aa7c e6c89c f4e0ba fdf2da ffffff ffffff')
d=sprite([('pelvis','compact|sacrum|coccyx',BN,'bone')],300,300,ext=.335,cen=(.004,.070,-.022),yaw=0,pitch=12,aon=20,deform=wd)
pickle.dump(dict(im=d['im'],m=d['m']),open(HERE+'a/pel.pkl','wb'));show([d],HERE+'t/pel.png',k=1,bg=(120,60,40))
