import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
g=sprite([('sbowel','jejunum|ileum','gut','tube')],w=320,h=240,ext=.105,cen=(.0,.165,.05),yaw=-6,pitch=10,aon=20)
pickle.dump(dict(im=g['im'],m=g['m']),open('/home/claude/px/vid/pinkgush/a/gut.pkl','wb'));cv2.imwrite('/home/claude/px/vid/pinkgush/t/gut.png',g['im'][...,::-1])
