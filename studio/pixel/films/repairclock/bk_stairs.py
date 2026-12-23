"""him on the stairs; the risers get lower under his feet, step by step"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from world import *
import world,time
t0=time.time();P=world.P2
P['shirt'][:]=hx('081222 0e1d36 16304e 204468 2e5a82 40729a 588cb0 78a6c4 a0c2d6 cadde8 f2f8fa');P['wall'][:]=hx('0e1420 1a2434 28384a 3a5060 4e6876 64808a 7e989e 9cb2b4 bccccc dae4e2 f4f8f6');P['walnut'][:]=hx('1a0c06 32180a 502810 703a18 905024 ae6a34 c8864a dca468 ecc490 f8e0be fff6e6')
P['trou'][:]=hx('0c0a10 18141e 26202e 362e40 483e54 5c5068 72667e 8c8096 aa9eb0 cac0cc eae4ec')
world.HAIRS[:]=hx('0c0a0e 16131a 221e28 322d38 454049 5a555e 726c74 8e888e aca6aa cac6c8 eceaea')
SL=[n for n in STL if n not in('t_frame','t_pic')];N=14;o=[]
for i in range(N):
    q=i/N*2.;world.RI=lp_(.205,.085,i/(N-1));stairs(-9,9,True);p=climb(q);r=p['root'];cm=dict(CSW,ext=2.35,cen=(SX+(q+.35)*TR,r[1]+.18,-.42))
    d=shot(p,cm,SL,open=.9,mouth=.0,brow=.2,aon=10);o.append(dict(im=d['im'],m=d['m']));print(i,round(time.time()-t0),flush=True)
pickle.dump(o,open('/home/claude/px/vid/repairclock/a/stairs.pkl','wb'));cv2.imwrite('/home/claude/px/vid/repairclock/t/stairs.png',np.concatenate([d['im'] for d in o[::3]],1)[...,::-1])
