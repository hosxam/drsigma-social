import sys;sys.path.insert(0,'/home/claude/px/vid/twistedlamp');sys.path.insert(0,'/home/claude/px')
from lamp import *
im=np.zeros((H,W,3),np.uint8);B=Buf();E=(150,190,0);cuff(B,(150,-10,0),1.5);cord(B,(150,-10,0),E,0.,1.6,beads=False);gland(B,E,0.,0.,2.05);m=B.draw(im)
pickle.dump((im,m),open('/home/claude/px/vid/bothnames/a/gland.pkl','wb'));cv2.imwrite('/home/claude/px/vid/bothnames/t/g.png',im[...,::-1]);print(m.sum())
