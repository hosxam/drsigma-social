"""the taxi seen from the side with the driver at the wheel, window down"""
import sys
from eng import *
CAM2=camera(-10,6,128,(0,-.12,0));PLS=[((-2.6,2.4,2.6),3.0,.22),((2.6,.3,2.0),2.4,.3)]
q='q' in sys.argv;P=dict(sc=.96,sx=1.,root=(.10,-.50,-.44),rroot=(0,-78,0),waist=(-4,0,0),neck=(4,14,0),hipL=(-88,0,0),hipR=(-88,0,0),knL=(60,0,0),knR=(60,0,0),shL=(-60,0,14),shR=(-52,0,8),elL=(-22,0,0),elR=(-22,0,0));o=[]
for f in([dict()] if q else [dict(o=1.),dict(o=.05,brow=-.3)]):
    T=[p for p in taxi(0) if p[4]!='glassd'];ti=np.asarray([p for p in T if p[4]=='inside'][0][0].vertices)
    T=[p for p in T if p[4]!='inside'];T.append((BX(-.9,.95,-.62,-.02,-CW+.14,-.62),None,RUBB,'x','inside'));T.append((rbox(.24,.40,-.40,.20,-.55,-.14,.05,3),None,TROU,'cloth','seat'));T.append((BX(-.9,.95,-.60,-.12,-.16,-.12),None,RUBB,'x','inside2'))
    d=shot2(driver(P,False)+T,CAM2,PLS,4 if q else 11,w=600,h=300,face=dict(dict(o=1.,mouth=0.,brow=-.1),**f),grey=True);d['sgn']=proj(CAM2,SGN,600,300)[:,:2];d['wh']=[proj(CAM2,np.array([[x*.9,-.585*.9+FL*.1,-.05]]),600,300)[0] for x in WX];o.append({k:d[k] for k in('im','m','sgn','wh')});print(time.time()-t0,flush=True)
pickle.dump(o,open(AA+'drive.pkl','wb'));strip_(o,'drive.png')
