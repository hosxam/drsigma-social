import sys;sys.path.insert(0,'/home/claude/px/vid/pinkgush')
from hands import *
import hands as HN
HN.SLV[:]=hx('041c1c 082c2c 0e4242 165a58 227470 328e88 4aa8a0 70c0b6 9cd6cc c8eae2 f0faf6')
HN.BRN[:]=np.stack([np.interp(np.linspace(0,1,len(HN.BRN)),np.linspace(0,1,11),hx('1a0e3a 2c1a5a 44307e 5e48a0 7a64be 967fd4 b29ce4 cab8f0 dfd2f8 f0e8fc ffffff').astype(float)[:,i]) for i in range(3)],1).astype(np.uint8)
HN.NWID=1e-6
C=({2:(10,16,9),3:(10,18,10),4:(12,18,10),5:(14,18,10),1:(4,10,8)},{2:7,3:2,4:-4,5:-11,1:6});R=[]
for mir in(1,-1):R.append(shot(*C,mir=mir,yaw=180,pitch=14,w=300,h=460,ext=3.5,cen=(0,.05,0),aon=16))
# steadying grip seen from above, and a pinching one
pickle.dump(R,open(HERE+'a/hands.pkl','wb'));show([(r['im'],r['m']) if 0 else r for r in R],HERE+'t/h.png',bg=(20,40,48),k=1)
