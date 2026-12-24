"""gloved hand (real hand mesh) on the roller clamp; thumb slides through 5 positions"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thirstycells')
import tchands as HN
from tchands import *
HERE='/home/claude/px/vid/thirstycells/'
GL=hx('04201e 083a36 0e5a52 188074 2aa594 4cc4ae 7cdcc6 aceedd d2f8ee ecfffa ffffff');CO=hx('3a4668 566488 7484a6 94a2be b0bcd2 c8d2e2 dce4ee ecf1f6 f8fafc ffffff ffffff')
HN.BRN=GL;HN.SLV=CO
_s=O.vn
def PINC(q):return ({2:(44,40,22),3:(50,44,24),4:(56,46,26),5:(60,46,26),1:(14+10*q,10+16*q,6+22*q)},{2:3,3:0,4:-3,5:-6,1:-4})
def gl(*a,**k):
    d=shot(*a,**k);return d
if 'q' in sys.argv:
    T=[(y,p,r) for y in(180,120,60,0,-60,-120) for p,r in((0,50),(30,60))]
    o=[gl(*PINC(.5),yaw=y,pitch=p,roll=r,aon=4,w=230,h=250,ext=3.2,cen=(0,.3,0)) for y,p,r in T]
    a=[]
    for d in o:b=d['im'].copy();b[~d['m']]=(90,50,40);J=d['J'];cv2.circle(b,tuple(int(v) for v in J[1][3]),3,(255,0,0),-1);cv2.circle(b,tuple(int(v) for v in J[2][3]),3,(255,255,0),-1);a.append(b)
    cv2.imwrite(HERE+'t/h.png',np.concatenate([np.concatenate(a[i:i+6],1) for i in(0,6)],0)[...,::-1])
def P2(th,sp=-4,ix=0):return ({2:(40+ix,38,20),3:(48,42,24),4:(54,44,26),5:(60,46,26),1:th},{2:4,3:0,4:-3,5:-6,1:sp})
if 'r' in sys.argv:
    T=[((14,10,6),-4),((24,18,10),-4),((34,24,14),-4),((24,18,10),10),((24,18,10),-20),((44,10,0),-4)]
    o=[gl(*P2(th,s),yaw=y,pitch=30,roll=62,aon=4,w=230,h=250,ext=2.8,cen=(0,.35,0)) for y in(120,150) for th,s in T]
    a=[]
    for d in o:b=d['im'].copy();b[~d['m']]=(90,50,40);a.append(b)
    cv2.imwrite(HERE+'t/h.png',np.concatenate([np.concatenate(a[i:i+6],1) for i in(0,6)],0)[...,::-1])
if 'go' in sys.argv:
    o=[]
    for q in np.linspace(0,1,6):
        d=gl(*P2((14-20*q,8-12*q,6-10*q),-4-8*q,8*q),yaw=120,pitch=30,roll=62,aon=16,w=420,h=380,ext=3.1,cen=(.25,.25,0))
        yy,xx=np.mgrid[0:380,0:420];P=np.array(d['J'][1]);D=np.full((380,420),1e9)
        for a,b in zip(P[1:-1],P[2:]):
            u=b-a;k=np.clip(((xx-a[0])*u[0]+(yy-a[1])*u[1])/(u@u),0,1);D=np.minimum(D,np.hypot(xx-a[0]-k*u[0],yy-a[1]-k*u[1]))
        o.append(dict(im=d['im'],m=d['m'],th=d['m']&(D<17),tt=d['J'][1][3],it=d['J'][2][3]));print(o[-1]['tt'],o[-1]['it'],flush=True)
    pickle.dump(o,open(HERE+'a/hand.pkl','wb'));a=[]
    for d in o[::2]:b=d['im'].copy();b[~d['m']]=(150,80,50);b[d['th']]=b[d['th']]//2+[60,0,0];a.append(b)
    cv2.imwrite(HERE+'t/h.png',np.concatenate(a,1)[...,::-1])
