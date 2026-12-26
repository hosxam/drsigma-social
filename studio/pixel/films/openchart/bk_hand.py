import sys;sys.path.insert(0,'/home/claude/px/vid/openchart')
import hnd
from hnd import *
T='test' in sys.argv;an=4 if T else 16
def g(sk,*a,slv='2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff',**k):hnd.BRN=(P_['skin'].astype(float)*sk+P_['skindark']*(1-sk)).astype(np.uint8);hnd.SLV=hx(slv);return shot(*a,aon=an,**k)
PIN=({2:(38,48,26),3:(46,52,28),4:(52,56,30),5:(56,58,30),1:(-6,26,24)},{2:9,3:2,4:-3,5:-8,1:-32})
kw=dict(mir=-1,yaw=180,w=420,h=380,ext=2.85,cen=(.35,.0,0));o={}
o['pen']=g(.85,*PIN,pitch=30,roll=75,**kw)
k2=dict(w=300,h=420,ext=3.2,cen=(0,.25,0))
o['claw']=[g(.55,*CL(q),mir=1,yaw=y,pitch=p,roll=180,**k2) for q,y,p in(((0,180,0),(.6,120,0),(.6,90,10),(.6,60,0)) if T else ((0,112,0),(.35,112,0),(.7,112,0)))]
PT=({2:(4,6,4),3:(60,80,45),4:(64,82,45),5:(66,82,45),1:(20,34,30)},{2:2,3:1,4:-3,5:-8,1:-6})
o['point']=g(.7,*PT,mir=1,yaw=180,pitch=0,roll=-90,w=420,h=300,ext=2.3,cen=(.0,.35,0),slv='02201a 08362c 0e4e40 166856 22846c 389e84 58b69c 82ccb4 aee0ce d8f2e8 f8fefc')
pickle.dump(o,open(HERE+'a/hand%s.pkl'%('_t' if T else ''),'wb'));print({k:(v['J'][1][-1],v['J'][2][-1]) for k,v in o.items() if k!='claw'},[(v['J'][1][-1],v['J'][2][-1]) for v in o['claw']])
show([o['pen'],*o['claw'],o['point']],HERE+'t/h.png',bg=(20,40,48),k=1)
