"""the same woman at six: honeycrust girl, yellow dress, chickenpox spots"""
import sys,pickle;sys.path[:0]=['/home/claude/px/vid/honeycrust']
import girl as GM
from girl import *
import bake1 as B1
O_='/home/claude/px/vid/halfbelt/';AO=5 if 't' in sys.argv else 14
Q['cobalt']=hx('3a1c02 5c3004 864c08 b06e10 d2921c ecb430 f8cc54 fede82 ffecae fff6d6 ffffff');Q['plum']=hx('04202a 08303c 0c4450 125a66 1c727a 2c8a8e 46a4a2 6cbcb6 98d2ca c4e6de eef8f4')
GM.HON=hx('5a0a14 8c1420 b8242e d83a3c ee5a50 f88070 fcb0a0 ffe0d8')
GM.star=lambda d,*a,**k:None
r=np.random.default_rng(8);SP=[]
while len(SP)<26:
    x,y=r.uniform(-.72,.72),r.uniform(6.15,7.85)
    if any(np.hypot(x-a,y-b)<.20 for a,b,*_ in SP) or (abs(abs(x)-.30)<.22 and abs(y-7.12)<.17) or (abs(x)<.30 and abs(y-6.62)<.13) or (abs(x)<.13 and 6.7<y<7.3):continue
    q=r.uniform(.034,.052);SP.append((x,y,q,q*.95,len(SP)+1))
P=dict(STP,neck=(4,6,-3));c=fcam(P,820,-3,3,(0,-.10,0));o={}
for n,k in dict(s=dict(sm=.2,frown=.5),b=dict(sm=.2,frown=.5,lid=1.),h=dict(sm=1.3),hb=dict(sm=1.3,lid=1.)).items():o[n]=gshot(P,c,aon=AO,spots=SP,**dict(dict(lid=OP),**k))
lashes(o['b'],o['s']);lashes(o['hb'],o['h'])
B1.AO=AO;im,k=B1.wallbg(c,B1.roomp()[:3]);o['bg']=im;pickle.dump(o,open(O_+'a/girl.pkl','wb'));L=[]
for q,key in((o['s'],'ci'),(o['h'],'im')):a=im.copy();y,x=q['o'][1],q['o'][0];h,w=q['m'].shape;a[y:y+h,x:x+w][q['m']]=q[key][q['m']];L.append(a)
cv2.imwrite(O_+'t/girl.png',np.concatenate(L,1)[...,::-1])
