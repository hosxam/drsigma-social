"""the doctor's gloved hand (real hand mesh, white sleeve): pushing flat, pinching the tube"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
import tchands as HN
from tchands import *
GL=hx('081a3a 0e2a58 184078 285c9c 3e7cbc 5c9cd4 80b8e4 a6d2f0 cae6f8 e8f6fd ffffff');CO=hx('3a4668 566488 7484a6 94a2be b0bcd2 c8d2e2 dce4ee ecf1f6 f8fafc ffffff ffffff')
HN.BRN=GL;HN.SLV=CO
FLAT=({2:(16,16,10),3:(16,18,10),4:(18,20,12),5:(22,22,14),1:(4,14,16)},{2:4,3:1,4:-3,5:-7,1:0})
PIN=({2:(44,40,22),3:(50,44,24),4:(56,46,26),5:(60,46,26),1:(14,10,8)},{2:3,3:0,4:-3,5:-6,1:-4})
if 'q' in sys.argv:
    a=[]
    for C in(FLAT,PIN):
        for y,p,r in((180,20,90),(180,20,-90),(120,20,90),(60,20,90),(0,20,90),(120,30,62),(150,30,40),(60,30,-62)):
            d=shot(*C,yaw=y,pitch=p,roll=r,aon=3,w=230,h=230,ext=3.6,cen=(0,.1,0));b=d['im'].copy();b[~d['m']]=(120,90,60);J=d['J'];cv2.circle(b,tuple(int(v) for v in J[1][3]),3,(255,0,0),-1);cv2.circle(b,tuple(int(v) for v in J[2][3]),3,(255,255,0),-1);a.append(b)
    cv2.imwrite(HERE+'t/h.png',np.concatenate([np.concatenate(a[i:i+8],1) for i in(0,8)],0)[...,::-1])

if 'go' in sys.argv:
    o={}
    o['push']=shot(*FLAT,yaw=180,pitch=20,roll=90,aon=16,w=460,h=300,ext=3.0,cen=(-.75,.0,0));o['pin']=shot(*PIN,yaw=120,pitch=30,roll=62,aon=16,w=420,h=380,ext=3.1,cen=(.25,.25,0))
    for k,d in o.items():print(k,d['J'][1][3],d['J'][2][3],d['J'][3][3])
    pickle.dump(o,open(HERE+'a/hand.pkl','wb'));show([dict(im=np.pad(d['im'],((0,380-d['im'].shape[0]),(0,0),(0,0))),m=np.pad(d['m'],((0,380-d['im'].shape[0]),(0,0)))) for d in o.values()],HERE+'t/h.png',bg=(120,90,60),k=1)
