import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/vertigo']
from kit import *
from lab import *
import time
o=[]
UPR=np.eye(3)
B=Rx(-110)
def cam(el,az):return Rx(el)@Ry(90+az)
poses=[('up',np.eye(3)),('up45',Ry(-45)),('DH',B@Ry(-45)),('left',B@Ry(45)),('roll',B@Ry(135)),('sit',Ry(90)@Rx(20))]
def path(t):
    K=[p for _,p in poses[1:]];i=int(min(t//2,3));u=min(1,(t-2*i)/.6);return slerp(K[i],K[i+1],u) if t>0 else K[0]
S0=[SEND-.2*i for i in range(9)]
f=simulate(lambda t:path(t-1),0,9.5,S0,mob=9)
for tt in(.9,2.9,4.9,6.9,9.4):print(tt,(f(tt)).round(1),'of',round(SL,1),round(SEND,1))
el,az=[float(q) for q in sys.argv[1:3]]
t0=time.time()
for i,(n,R) in enumerate(poses):
    im=bgd('0a0c18 121830 1c2646 2a3a62',3)[:300,:300].copy();S=f([.9,.9,2.9,4.9,6.9,9.4][i]);draw(im,cam(el,az)@R,22,150,150,S=S,ghost=.6*(i>0))
    txt(im,(10,10),n,VT(32),(255,255,255));o.append(im)
print((time.time()-t0)/6)
cv2.imwrite('/tmp/vt_lab.png',np.concatenate([np.concatenate(o[:3],1),np.concatenate(o[3:],1)],0)[...,::-1])
