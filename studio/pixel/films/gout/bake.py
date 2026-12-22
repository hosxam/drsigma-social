from foot import *
from foot import _C
import time;T0=time.time();R=cam(VW1);cl=cloth(18);keep=lambda d:(d['im'],d['m'],d['pid'].astype(np.int8))
ED=.02
def sv(n,o):pickle.dump(o,open(D_+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
A=[]
for i in range(18):_C['sh']=[('sh',cm(cl[i]))];A.append(keep(flare(shot(BASE+[('sh','.',SHT,'x')],R,aon=14,aol=.06,deform=swell(1),edge=ED),1)))
sv('fall',A)
cv2.imwrite(D_+'p.png',np.concatenate([np.where(A[i][1][...,None],A[i][0],20) for i in(5,6,7,9,12,17)],1)[...,::-1]);sys.exit() if 'all' not in sys.argv else 0
B=[]
for s in(0,.2,.4,.6,.8,1.,1.12):d=flare(shot(BASE,R,aon=20,aol=.06,deform=swell(s),edge=ED),min(1,s));B.append(keep(d))
v=d['view'];q=(MTP-v['c'])@v['R'].T;print('MTP px',q[0]*v['s']+150,260-q[1]*v['s'])
sv('feet',B) if 'all' in sys.argv else 0
Rz=cam((-1,.55,.12));C=[]
for s in(.95,1.0,1.06):d=flare(shot(BASE[:1],Rz,ext=.21,cen=(.205,-.845,.140),aon=20,aol=.05,deform=swell(s),edge=ED),1);C.append(keep(d))
v=d['view'];q=(MTP-v['c'])@v['R'].T;print('MTP px zoom',q[0]*v['s']+150,260-q[1]*v['s']);sv('footz',C) if 'all' in sys.argv else 0
def mon(L,z=1):
    o=[]
    for d in L:a=d[0].copy();a[~d[1]]=(13,17,25);o.append(a)
    return np.concatenate(o,1)
cv2.imwrite(D_+'p.png',np.concatenate([mon([A[i] for i in(6,7,8,9,12,17)]),mon([B[0],B[2],B[5],C[0],C[1],C[2]])],0)[...,::-1])
