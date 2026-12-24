"""small extras: the gullet with its growth beside the windpipe; food stuck in the gullet"""
from bk import *
R=nview(-58,4);A=dict(R=R,c=(.006,.585,-.006),ext=.105,w=230,h=300)
P=[(cat(TRC),PL['trc'],.25),(cat(TRR),PL['ring'],.3),(TUM,PL['eso'],.35)];d=scene(P,R,np.array(A['c']),A['ext'],230,300,aol=.02,aon=14,edge=.005,shadow=False,tex=ttex([2]))
q=proj(**A)(TC)[0];o=dict(pipe=dict(im=d['im'],m=d['m'],tum=q))
s=pickle.load(open('/home/claude/px/vid/steaksoup/a/sec.pkl','rb'));f=s['stuck'];o['stuck']=[a[0] for a in f];print(len(f),f[-1][0].shape);pickle.dump(o,open(OUT+'x.pkl','wb'),4)
a=d['im'].copy();a[~d['m']]=(60,30,70);b=cv2.resize(o['stuck'][-1],None,fx=.6,fy=.6)[:300];cv2.imwrite(TT+'x.png',np.concatenate([a,np.pad(b,((0,300-b.shape[0]),(0,0),(0,0)))],1)[...,::-1])
