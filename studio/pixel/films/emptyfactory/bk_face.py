"""our man in his thirties: brown skin, short dark hair, emerald shirt. jaw drop baked in six steps"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
import bm
from bm import *
SK=hx('261009 442012 64341e 844c2e a2663e bc8254 d29e70 e4ba90 f2d4b0 fceacf')
SH_=hx('04201a 083428 0e4c3a 16684c 208460 34a078 56ba92 84d2b0 b4e6d0 dcf6ea ffffff')
HRP=hx('050408 0b080e 130f16 1d171e 2a2229 3a3036 4e4248 66585c 84767a a89c9e d0c8c8')
bm.HAIR=HRP
def jaw(v,o):
    if o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.02)/.05,0,1);w=np.clip((.7275-y)/.003,0,1)*np.clip((y-.650)/.045,0,1)*f*np.exp(-(np.abs(x)/.060)**4);v[:,1]-=.024*o*w;v[:,2]-=.005*o*w;return v
def slim(v):   # a lighter, younger jaw and neck
    v=v.copy();x,y,z=v.T;w=np.clip((.765-y)/.05,0,1)*np.clip((y-.60)/.05,0,1);v[:,0]=x*(1-.075*w);return v
def bust(o,**kw):
    df=lambda v,n:slim(jaw(v,o)) if 'skin' in n.lower() else (np.array([0,.80,-.02])+(v-np.array([0,.80,-.02]))*np.array([1.03,1.075,1.05]))
    LY=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')];d=sprite(LY,deform=df,**kw);d['bald']=sprite(LY[:1],deform=df,**kw);P=d['bald']['P'].copy();d=finish(d,True,HRP,SH_);d['Pb']=P;return d
KW=dict(w=330,h=560,ext=560/1560.,cen=(0,.745,0.),yaw=0,pitch=0,aon=20)
out=[]
for o in(0,.2,.4):
    d=bust(o,**KW);out.append({k:d[k] for k in('im','m','view')});print(o,flush=True)
pickle.dump(out,open(L+'face.pkl','wb'));show(out,L+'../t/face.png',bg=(230,180,60),k=1)
