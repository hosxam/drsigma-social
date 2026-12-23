"""real brain, stem, head in profile"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietburst')
from body import *
import time;t0=time.time();A_='/home/claude/px/vid/quietburst/a/'
CTX=hx('260a1e 48163a 702a50 984464 ba6276 d6848a eaa8a0 f6c8b8 fce2d2 fff4ea ffffff')
CBL=hx('220a20 40163a 622a50 844262 a45e74 c07e88 d69e9e e8beb6 f4d8ce fdeee6 ffffff')
STM=hx('38181a 5e301e 88502c b07640 cc9a5a e0ba7a eed49c f8e8bc fdf4da fffcee ffffff')
BAD='(?i)^(?!.*(atrium|ventric|aqueduct|canal|white_matter|callosum|fornix|commissure|optic_rad))'
STR='medulla|pons|pontine|midbrain|tegmentum|collicul|peduncle|olive'
def brain(c=CTX):return [('brain',BAD+f'(?=.*({STR})).*',STM,'x'),('brain',BAD+'(?=.*cerebell)(?!.*peduncle).*',CBL,'brain'),('brain',BAD+f'(?!.*({STR}|cerebell)).*',c,'brain')]
sl=lambda d:{k:v for k,v in d.items() if k!='pix'}
def sv(n,d):pickle.dump(d,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
w=sys.argv[1:]
if 'big' in w:d=sl(sprite(brain(),420,520,ext=.170,cen=(0,.853,.018),yaw=90,pitch=0,aon=24,aol=.02,edge=.002));sv('big',d);show([d],HERE+'t/big.png',k=1)
if 'head' in w:
    V=dict(w=400,h=560,ext=.40,cen=(0,.795,.008),yaw=90,pitch=0)
    b=sl(sprite(brain(),aon=24,aol=.02,edge=.0025,**V))
    h=sl(sprite([('h_skinc','.','skin','skin'),('h_hair','.',HAIR,'skin'),('h_shirt','.','bone','bone')],aon=14,aol=.05,edge=.006,**V))
    sv('head',dict(b=b,h=h));show([b,h],HERE+'t/head.png',k=1)
if 'stem' in w:   # from the front: pons, medulla, cerebellum behind
    d=sl(sprite([q for q in brain()][:2],420,520,ext=.095,cen=(0,.785,0),yaw=0,pitch=0,aon=24,aol=.015,edge=.0012));sv('stem',d);show([d],HERE+'t/stem.png',k=1)
