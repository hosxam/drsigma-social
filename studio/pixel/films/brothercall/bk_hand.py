import hnd
from hnd import *
T='test' in sys.argv;an=4 if T else 16
def g(sk,slv,*a,**k):hnd.BRN=(P_['skin'].astype(float)*sk[0]+P_['skindark']*(1-sk[0])).astype(np.uint8);hnd.SLV=hx(slv);return shot(*a,aon=an,**k)
SKY='0a2038 123458 1c4a78 2a6298 3c7cb4 5698ca 78b4de 9ccdec c0e2f6 e0f2fc ffffff';LAV='1a1030 2e1e50 443070 5c4690 7660ae 907cc6 aa9ad8 c4b8e6 dcd4f2 f0ecfa ffffff'
o={}
PIN=({2:(38,48,26),3:(46,52,28),4:(52,56,30),5:(56,58,30),1:(-6,26,24)},{2:9,3:2,4:-3,5:-8,1:-32})
kw=dict(mir=-1,yaw=180,w=420,h=380,ext=2.85,cen=(.35,.0,0))
o['pen']=g((.85,),SKY,*PIN,pitch=30,roll=75,**kw);o['key']=g((.5,),LAV,*PIN,pitch=30,roll=75,**kw)
if 0:o['b']=g((.85,),SKY,*CL(.4),pitch=20,roll=110,**kw);o['c']=g((.85,),SKY,*PIN,pitch=-20,roll=60,**kw)
pickle.dump(o,open(HERE+'a/hand%s.pkl'%('_t' if T else ''),'wb'));print({k:(v['J'][1][-1],v['J'][2][-1]) for k,v in o.items()})
show(list(o.values()),HERE+'t/h.png',bg=(20,40,48),k=1)
