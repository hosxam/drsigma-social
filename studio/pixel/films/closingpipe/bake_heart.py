from heartgeo import *
import pickle,cv2
d=sprite(LAY,300,520,ext=520/S_,cen=cen_(),yaw=YAW,pitch=PIT,aon=22,deform=warp)
pickle.dump(dict(im=d['im'],m=d['m'],pid=d['pid'],names=d['names']),open(D_+'a/hero.pkl','wb'));print(list(enumerate(d['names'])))
