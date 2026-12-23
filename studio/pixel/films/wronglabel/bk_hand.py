import sys;sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
import hands as HN
from hands import *
HERE='/home/claude/px/vid/wronglabel/'
HN.BRN=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff');HN.SLV=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff')
PIN=({2:(48,26,14),3:(52,28,16),4:(56,30,18),5:(60,32,18),1:(16,18,14)},{2:3,3:1,4:-2,5:-5,1:-6})
T=[(180,0,0),(180,0,60),(180,40,30),(120,10,40),(240,10,40),(0,0,40),(60,20,50),(-60,20,50)]
if 'q' in sys.argv:o=[shot(*PIN,yaw=y,pitch=p,roll=r,aon=5,w=260,h=300) for y,p,r in T];show(o,HERE+'t/hand.png',bg=(60,60,100),k=1)
if 'go' in sys.argv:
    d=shot(*PIN,yaw=-60,pitch=20,roll=50,aon=20,w=340,h=360,ext=3.0,cen=(0,.35,0));pickle.dump(dict(im=d['im'],m=d['m'],J=d['J']),open(HERE+'a/hand.pkl','wb'));print(d['J'][1][-1],d['J'][2][-1]);show([d],HERE+'t/hand.png',bg=(60,60,100),k=1)
