import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
import cells as K,pickle,math,cv2,numpy as np
pi=math.pi
F=lambda f,r:[f(r,i*pi/6,1,i*pi/3) for i in range(12)]
o=dict(ne={r:F(K.neut,r) for r in(5,8,11,15,20,28)},bn={r:F(K.band,r) for r in(8,15)},bl={r:F(K.blast,r) for r in(8,15)},rb={r:[K.rbc(r,.9*abs(math.sin(i*pi/12)),i*pi/9) for i in range(12)] for r in(6,9,14,19)},ba={r:[K.rod(r,i*pi/8) for i in range(16)] for r in(11,17,26)})
pickle.dump(o,open('/home/claude/px/vid/emptyguards/a/cells.pkl','wb'))
c=np.full((70,700,3),(120,160,60),np.uint8);x=2
for s in(o['bl'][15][0],o['bn'][15][0],o['ne'][15][0],o['ne'][28][0],o['ne'][11][0],o['bl'][8][0],o['bn'][8][0],o['ne'][8][0],o['ne'][5][0],o['rb'][19][2],o['ba'][26][1],o['ba'][17][3],o['ba'][11][0]):h,w=s[1].shape;c[:h,x:x+w][s[1]]=s[0][s[1]];x+=w+4
cv2.imwrite('/home/claude/px/vid/emptyguards/t/cells.png',cv2.resize(c[...,::-1],None,fx=2,fy=2,interpolation=0))
