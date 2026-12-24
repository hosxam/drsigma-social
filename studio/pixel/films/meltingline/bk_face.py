"""our man in his thirties: brown skin, short dark hair, emerald shirt. jaw drop baked in six steps"""
import sys;sys.path.insert(0,'/home/claude/px/vid/meltingline')
import bm
from bm import *
SK=hx('260f0a 48201a 6e3828 945238 b66f4c ce8c64 e2a880 f0c49e f8dcc0 feeedc')
SH_=hx('050a2c 0a1448 102068 18308c 2244b0 325cce 4c7ae2 7299ee 9cb8f4 c8d8fa eef4fe')
HRP=hx('0c0a10 16141c 22202a 302e3a 403e4c 545260 6c6a78 888692 a8a6b0 c8c6ce e6e4ea')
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
for o in(0,.2,.4,.6):
    d=bust(o,**KW);out.append({k:d[k] for k in('im','m','view')});print(o,flush=True)
pickle.dump(out,open(L+'face.pkl','wb'));show(out,L+'../t/face.png',bg=(230,180,60),k=1)
