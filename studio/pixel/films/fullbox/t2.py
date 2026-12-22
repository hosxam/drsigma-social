from scen import *
c=np.full((H,W,3),40,np.uint8);flip(c,20,60,'04:59','05:00',.7,3);flip(c,60,220,'04:59','05:00',.3,2);flip(c,90,360,'11:00','05:00',0,1)
o=[eyecut(1,0)[0],eyecut(1,1)[0],fundus(1,0)[0],fundus(1,1)[0],artery(1,36,60,10,100),artery(1,84,120,60,100),c]
cv2.imwrite('/home/claude/px/vid/fullbox/t/y.png',np.concatenate(o,1)[...,::-1])
