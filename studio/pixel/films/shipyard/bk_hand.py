"""his left hand, palm to us, counting: fist, one, two, three"""
import re
s=open('/home/claude/px/vid/thirdtablet/handrig.py').read().replace('/vid/thirdtablet/','/vid/shipyard/');exec(s)
SK=hx('200c10 3c1a1a 5c2c26 7c4432 9a5e42 b47a56 ca966e dcb088 eccaa6 f6dfc4');RD=hx('240c12 441a1c 682e28 8a4836 a86248 c07e5c d69a76 e6b490 f2ceae fae2ca')
OP={2:(3,8,5),3:(3,9,6),4:(5,11,7),5:(9,13,7),1:(-4,4,8)};FI={2:(80,98,62),3:(82,100,64),4:(84,100,64),5:(86,98,62),1:(20,44,50)};SO={2:7,3:1,4:-5,5:-7,1:0};L=[]
for a,b,c in((0,0,0),(.5,0,0),(1,0,0),(1,.5,0),(1,1,0),(1,1,.5),(1,1,1)):
    K={2:1-a,3:1-b,4:1-c,5:1,1:1};cu={f:tuple(x*(1-K[f])+y*K[f] for x,y in zip(OP[f],FI[f])) for f in OP};sp={f:SO[f]*(1-K[f]) for f in SO}
    o=shot(Rv(u+lat*.10,n*1.+lat*.16),wr+u*.42,3.05,300,460,aon=14,curl=cu,spr=sp,op=(44,-10),flex=-4);im=view(o);L.append(dict(im=im,m=o['m'],tip={f:np.array(o['jp'][f][3]) for f in o['jp']}));print(len(L),flush=True)
pickle.dump(L,open(OUT+'a/hand.pkl','wb'));I=[]
for d in L:x=d['im'].copy();x[~d['m']]=(90,130,150);I.append(x)
cv2.imwrite(OUT+'t/hand.png',np.concatenate(I,1)[...,::-1])
