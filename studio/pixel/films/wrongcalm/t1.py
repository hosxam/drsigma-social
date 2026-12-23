from ward import *
import time;t=time.time()
PS=POSES();pickle.dump(PS,open(OUT+'poses.pkl','wb'));o=[]
for cm in(CWA,CWM):
    for n in('L1','L2','L3','Q') if cm is CWM else('L1','Q'):
        o.append(rend(ROOM_+BED+BLN+him(),PS[n],cm,mouth=.8 if n[0]=='L' else 0,open=1. if n[0]=='L' else 0));print(time.time()-t)
o.append(rend(ROOM_+BED+BLN+him(),PS['Q'],CWF))
show_(o,HERE+'tmp/t1.png')
