import sys;sys.path.insert(0,'/home/claude/px/vid/loanedshield')
from scen import *
O='/home/claude/px/vid/blindpouch/a/'
import scen as SC,inspect
src=inspect.getsource(SC._herc).replace('0c2622 143e38 1e5a50 307a6a 4e9a84 7ab8a0 acd6c0 dcf0e0 f8fef8','3a2a08 6a4c10 a0761c cc9c30 e8bc54 f6d684 fcecb8 fff8e0 ffffff').replace('2a1430 482250 68346c 8a4e88 aa70a2 c898be e4c4dc f8ecf6','0c1a3c 162c60 244488 3a62ac 5c86c8 8aace0 bcd2f2 e8f2fc')
exec(src);SC.HERI=_herc();f=HER['face']
fr=[]
for o,s in((.8,1.1),(.8,.75),(.8,.4),(.8,.05),(.8,-.35),(.1,-.35)):fr.append(SC._hf(o,s))
m=f['m'];pickle.dump(dict(fr=fr,m=m),open(O+'mum.pkl','wb'))
h=pickle.load(open('/home/claude/px/vid/onedrop/a/hand.pkl','rb'));print(h.keys() if isinstance(h,dict) else type(h))
w=pickle.load(open('/home/claude/px/vid/whitesand/a/phone.pkl','rb'));print(w.keys())
b=h['hand'] if 'hand' in h else h
A=[np.where(m[...,None],q,60) for q in(fr[0],fr[4])];x=np.full((H,W,3),60,np.uint8);x[b['m']]=b['im'][b['m']];A.append(x)
pickle.dump(dict(hand=b,wall=w),open(O+'mis.pkl','wb'));print(HMk.shape,np.argwhere(HMk).min(0),np.argwhere(HMk).max(0))
print('wall',[ (k,v['im'].shape,np.argwhere(v['m']).min(0),np.argwhere(v['m']).max(0)) for k,v in w.items() if isinstance(v,dict)])
q=np.zeros((HA.shape[0],HA.shape[1],3),np.uint8)+60;q[HMk]=HA[HMk];cv2.imwrite('/home/claude/px/vid/blindpouch/t/ha.png',q[...,::-1])
cv2.imwrite('/home/claude/px/vid/blindpouch/t/mis.png',np.concatenate(A[:3],1)[...,::-1])
