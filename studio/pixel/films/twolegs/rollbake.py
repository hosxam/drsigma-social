from reuse import *
import pickle
P=use('ppl');R=use('props')
from ppl import *
WB=P.hx('3c4668 66749a 929fc0 bcc6de d4dcee e6ebf6 f2f5fb f8fafd ffffff ffffff ffffff')
def st(d):
    X=d['P'];k=d['m']&(np.abs(X[...,2])<.40)&(np.abs(X[...,2]+.02)<.075);L=(d['im'].astype(float)@[.3,.59,.11])/255;B=P.hx('0c1a5a 1a3490 2c56c8 4c80e8 88b0f8');d['im'][k]=B[np.clip((L*4.9).astype(int),0,4)][k];return slim(d)
o=[st(go([],[(R.roll_(),WB,'tube')],cen=(0,0,0),ext=1.25,yaw=y,pitch=p,w=120,h=120,aol=.3,aon=16,edge=.02)) for y,p in((32,12),(20,-60))]
for d in o[:1]:pass
pickle.dump(o,open(ME+'a/roll.pkl','wb'));cv2.imwrite(ME+'a/p2.png',np.concatenate([np.where(d['m'][...,None],d['im'],90).astype(np.uint8) for d in o],1)[...,::-1])
