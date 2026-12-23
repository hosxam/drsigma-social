"""sleepers: the young one and the old smoker, on the back and turned to us"""
import sys,time;sys.path[:0]=['/home/claude/px/vid/nightpatrol']
from nbody import *
D='/home/claude/px/vid/nightpatrol/a/'
Y_PJ=hx('081420 0e2436 163a52 20546e 2e7088 468ea2 68acb8 94c8cc bce0de def0ec f8fcfa');Y_H=hx('08060a 100c12 1c141a 2a1e22 3a2a2c 4e3a38 664e48 846a60 a68c80 c8b4a8 e6dcd2')
O_SK=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee');O_H=hx('1e1d24 32313a 4a4852 64626e 7e7c88 9896a2 b2b0ba cac8d0 dedce2 eeecf0 fcfcfe');O_PJ=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea')
SK0=P_['skin'];C0=tuple(NK+[.022,.012,0]);t=time.time();o={}
for who,sk,h,pj in(('Y',SK0,Y_H,Y_PJ),('O',O_SK,O_H,O_PJ)):
    P_['skin']=sk
    for k,a in((0,0),(1,58)):o[who+str(k)]=person(bedR(a*.86),bedR(a),E3,400,300,.36,C0,aon=14,pal=pj,hair=h)
    print(who,time.time()-t,flush=True)
pickle.dump(o,open(D+'bed.pkl','wb'))
q=[]
for i in o:a=o[i]['im'].copy();a[~o[i]['m']]=(30,34,60);q.append(a)
cv2.imwrite(D+'../t/bed.png',np.concatenate([np.concatenate(q[:2],1),np.concatenate(q[2:],1)])[...,::-1])
