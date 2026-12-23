"""our man: 50s, dark hair going grey, plum henley. lump = firm node high on HIS left neck (viewer right). hand layers in the same body frame"""
import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from bm import *
import organ as O,hgeo as G,time
SK=hx('2a0f0e 4e2018 763828 9a5438 b87048 d08c60 e2a87e f0c29c f9dabc feeccf fffaf0')
HA=hx('0c0a0e 16131a 221e26 322c36 463f48 5c545c 767076 928c90 b2adae d0cccc ece8e6')
SH_=hx('1a0a1e 2c1230 421c44 5a2a58 733a6c 8c4e80 a56694 bc82aa d2a2c2 e6c6da f6e6f0')
HRP=hx('0a0a10 15141c 23212b 35323d 4c4854 67626e 86818c a7a3ab c6c3c8 dddbdf f0eff2')
LC=np.array([.0635,.685,.004])                   # node: under the jaw angle, in front of the big neck muscle
def lump(v,g=1.):
    d=v-LC;r=np.linalg.norm(d*np.array([1.,.86,.9])/.0160,axis=1);w=np.exp(-r**3*.95)*g*(v[:,0]>.02);out=np.array([.80,-.02,.60]);out/=np.linalg.norm(out);return v+out*(.0195*w)[:,None]
def jaw(v,o):
    if o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.02)/.05,0,1);w=np.clip((.7275-y)/.003,0,1)*np.clip((y-.660)/.03,0,1)*f*np.exp(-(np.abs(x)/.058)**4);v[:,1]-=.020*o*w;v[:,2]-=.004*o*w;return v
NK=.024;_ya=np.linspace(-1,1.2,4401);_yb=_ya+NK*np.clip((_ya-.632)/.060,0,1)
def neck(v):v=v.copy();v[:,1]=np.interp(v[:,1],_ya,_yb);return v
def unneck(P):P=P.copy();P[...,1]=np.interp(P[...,1],_yb,_ya);return P
def bust(o=0.,g=1.,**kw):
    df=lambda v,n:neck(jaw(lump(v,g),o) if 'skin' in n.lower() else v)
    LY=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')];d=sprite(LY,deform=df,**kw);d['bald']=sprite(LY[:1],deform=df,**kw);d['P']=unneck(d['P']);d['bald']['P']=unneck(d['bald']['P']);P=d['bald']['P'].copy();d=finish(d,True,HRP,SH_);d['Pb']=P;return d
FRONT=dict(w=340,h=560,ext=560/1500.,cen=(.004,.752,0.),yaw=0,pitch=0)
if __name__=='__main__':
    t=time.time();o=[bust(**FRONT)];print(time.time()-t)
    for y in(-25,-40,-55):o.append(bust(w=340,h=560,ext=560/2400.,cen=(.02,.71,0.),yaw=y,pitch=0))
    Pq=o[2]['Pb'];[print((x,y),Pq[y,x].round(4)) for x,y in((200,230),(230,230),(260,230),(230,250),(230,270),(260,250),(290,230))]
    print([o[0]['names']]);show(o,'/home/claude/px/vid/filter/t/m.png',bg=(60,90,90),k=1)
