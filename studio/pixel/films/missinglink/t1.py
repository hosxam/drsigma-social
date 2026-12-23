from byk import *
import time;t=time.time();o=[]
for R,sw in((rot(-32,8),0),(rot(-32,8),1.),(rot(-60,8),1.)):
    S,I=boyscene(sitP(),sw);rt=I['HD']['root'];a,q=cam(S,I,27,rt+np.array([0,.2,1.2]),R,300,360,sw);o.append(np.where(a['m'][...,None],a['im'],110));print(time.time()-t,flush=True)
cv2.imwrite('w/t1.png',cv2.resize(np.concatenate(o,1)[...,::-1].astype(np.uint8),None,fx=1.7,fy=1.7,interpolation=0))
