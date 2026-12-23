import sys;sys.path.insert(0,'/home/claude/px/vid/woodenbelly')
from hands import *
import hands as HN
HN.SLV[:]=hx('04141c 08242e 0e3844 16505c 226a74 34868c 50a2a2 78bcb6 a4d6cc ceebe2 f0faf6')
GLV=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff')
o=[];R=[]
for k,(yaw,roll,pitch) in enumerate(((-90,102,18),(-90,112,18),(-90,102,-18),(-78,108,24)) if 'try' in sys.argv else (eval(sys.argv[1]),)):
    d=shot(({2:(6,10,7),3:(6,10,7),4:(7,11,8),5:(9,12,8),1:(4,10,8)},{2:6,3:2,4:-3,5:-9,1:2}),yaw=0,w=300,h=300,ext=3.0,cen=(0,.35,0),aon=14) if 0 else shot({2:(6,10,7),3:(6,10,7),4:(7,11,8),5:(9,12,8),1:(4,10,8)},{2:6,3:2,4:-3,5:-9,1:2},yaw=yaw,pitch=pitch,roll=roll,w=380,h=260,ext=2.45,cen=(0,.10,0),aon=14);R.append(d)
pickle.dump(R[0],open(HERE+'a/hand.pkl','wb'));show(R,HERE+'t/h.png',bg=(20,40,48),k=1)
