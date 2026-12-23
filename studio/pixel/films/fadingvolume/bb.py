"""the boy of two: sitting on the rug in hoodie and long trousers"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
from boy import *
sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
import boy,cot,kid as K,time,tod
K.WHO='boy'
PAL.update({HOOD:hx('0a1440 14246a 1e3a96 2c56c0 4678dc 6c9eee 9cc4f8 cce2fe f0f8ff'),HTR:hx('5a4a3a 8c765c baa486 dcc8a8 f2e4c8 fffaea'),SHO:hx('3a2008 6a3c0c 9a5c14 c68026 e6a840 f8ca6a fee6a4 fff8dc')})
PAL[HAIR]=hx('080406 120a0c 20130f 32201a 48302200'[:41]+' 48302a 664636 88624a')
PAL[SK]=PAL[SK]*.72+hx('5a3226 8a4a38 b87258 d89878 eeb896 f8d0b0 fde2c8 fff0dc fffaf0')*.28
def scb(b,l=1.,r=1.):
    s=b.split('.')[0]
    if s.startswith('upperleg'):l_,r_=.50,.70
    elif s.startswith('lowerleg'):l_,r_=.50,.72
    elif s.startswith('upperarm'):l_,r_=.58,.70
    elif s.startswith('lowerarm'):l_,r_=.58,.74
    elif s.startswith(('spine','root')):return np.diag([.78,.68,.86])
    elif s.startswith('pelvis'):return np.diag([.80,.76,.88])
    elif s.startswith(('clavicle','shoulder')):return np.eye(3)*.74
    elif s.startswith(('foot','toe')):return np.eye(3)*.66
    elif s.startswith(('wrist','metac','finger')):return np.eye(3)*.66
    elif s.startswith('neck'):return np.diag([.86,.5,.86])
    else:return np.eye(3)*HSC2
    d=DIRS[b][:,None];return r_*np.eye(3)+(l_-r_)*(d@d.T)
HSC2=1.26;boy.scb=scb;tod.HSC=HSC2
_hm=K.hairmesh
def hb(V):K.WHO='boy';return _hm(V)
boy.hairb=hb
SIT=dict(uaL=(.42,-.80,.42),laL=(-.15,-.45,.88),haL=((-.25,-.35,.9),(.5,.8,.2)),uaR=(-.42,-.80,.42),laR=(.15,-.45,.88),haR=((.25,-.35,.9),(-.5,.8,.2)),curlL=26,curlR=26,
 ulL=(.52,-.16,.84),llL=(.16,-.30,.94),ulR=(-.52,-.16,.84),llR=(-.16,-.30,.94),ftL=((.30,.72,.62),(-.1,.62,-.75)),ftR=((-.30,.72,.62),(.1,.62,-.75)),head=(0,10,0),spine=(8,0,0))
def shot(P,R,scale,c,w,h,aon,lid=0.,smile=0.,extra=None,gaze=(0,0),cry=0.):
    S,I=kid(P,lid=lid,smile=smile,rolled=.0,cry=cry)
    if extra:extra(S,I)
    d,q=shotB(S,scale,c,w=w,h=h,R=R,aon=aon,lid=lid,smile=smile,gaze=gaze,cry=cry);a=rgb(d);a['A']=q['A'].astype(np.float16);a['q']=q;return a
if __name__=='__main__' and 1:
    q=int(sys.argv[1]) if len(sys.argv)>1 else 12;t=time.time();o=[]
    for nm,R,hd in(('back',rot(172,8),(0,10,0)),('back2',rot(172,8),(-95,2,0)),('fr',rot(-24,8),(0,6,0)),('side',rot(-88,4),(0,4,0))):
        P=dict(SIT);P['head']=hd;a=shot(P,R,36,(0,2.4,.8),300,300,q,smile=.2);o.append(np.where(a['m'][...,None],a['im'],110));print(nm,time.time()-t,flush=True)
    cv2.imwrite('/home/claude/px/vid/fadingvolume/p.png',cv2.resize(np.concatenate([np.concatenate(o[:2],1),np.concatenate(o[2:],1)],0)[...,::-1].astype(np.uint8),None,fx=2,fy=2,interpolation=0))
