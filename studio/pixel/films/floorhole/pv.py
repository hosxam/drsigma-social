import pickle,numpy as np,cv2,sys
from comp import comp
d=pickle.load(open('/home/claude/px/vid/floorhole/a/%s.pkl'%sys.argv[1],'rb'));o=[]
for s,h in((0,0),(1,0),(1,.5),(1,1)):
    im,f,q=comp(d,s,h,616);im[f]=(40,120,200);o.append(im)
cv2.imwrite('/home/claude/px/vid/floorhole/st.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
