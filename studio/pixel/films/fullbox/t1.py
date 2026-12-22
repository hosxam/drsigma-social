import time;t=time.time()
from bedr import *
cam=CB;o=[];LYH.update(neck=(26,0,0),waist=(8,0,0));S2=reach(SITH,(-.012,.806,.098));CL=camera(-10,12,420,(.0,.52,-.4))
for P,e,cam in((LYH,0.,CB),(S2,1.,CB),(S2,1.,CL)):
    ps=room3()+bedp()+herb(P)+quilt1(P,-.42 if e==0 else -.12);d=render(ps,cam,aon=6,aol=.3,edge=.02,pls=PLS);paint(d,o=e,mouth=.1*e,brow=-.6,who='fskin',bd=False);L=layers(d,cam);o+=[np.clip(L['n']*1.+L['d']*1.,0,255),L['m']];print(time.time()-t,flush=True)
cv2.imwrite('/home/claude/px/vid/fullbox/t/b.png',cv2.resize(np.concatenate(o,1).astype(np.uint8)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
