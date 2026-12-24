"""our man in his forties: warm light-brown skin, short greying hair, clean shaven, blue shirt, plum scarf. jaw drop baked in steps"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
import bm
from bm import *
import organ as O
SK=hx('341610 5a2a1c 824630 a66444 c4825a d89e76 e8b894 f3ceae fbe2ca fff2e4')
SH_=hx('0c1636 14224e 1e326a 2a4688 385ca4 4c76bc 6892ce 8aaede b0cbec d6e5f7 f4f9ff')
HRP=hx('0c090c 141014 1e181c 2a2327 383034 48404a 5c545c 746c72 90888a aea6a4 d0cac4')
SCF=hx('1e0826 341040 4e1c5c 6a2c78 864092 a058aa b878c0 ce9ad4 e2bee6 f2def4 fdf4fe')
bm.HAIR=HRP
def jaw(v,o):
    if o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.02)/.05,0,1);w=np.clip((.7275-y)/.003,0,1)*np.clip((y-.650)/.045,0,1)*f*np.exp(-(np.abs(x)/.060)**4);v[:,1]-=.024*o*w;v[:,2]-=.005*o*w;return v
def slim(v):   # a lighter, younger jaw and neck
    v=v.copy();x,y,z=v.T;w=np.clip((.765-y)/.05,0,1)*np.clip((y-.60)/.05,0,1);v[:,0]=x*(1-.075*w);return v
def scarf():
    """two turns round the neck and one end hanging down"""
    from geo import loft
    import trimesh
    th=np.linspace(0,2*np.pi,110,endpoint=False);P=[]
    for k,(y0,rx,rz,t,h,tilt) in enumerate(((.652,.072,.078,.022,.030,.012),(.616,.094,.102,.027,.032,-.014))):
        R=[]
        for q in np.linspace(0,2*np.pi,34):
            w=1+.055*np.sin(th*3+k*2+q*2)+.030*np.sin(th*7-q*3);rr=t*np.cos(q)*w;yy=h*np.sin(q)*(1+.06*np.sin(th*5+k))
            R.append(np.stack([(rx+rr)*np.sin(th),y0+yy+tilt*np.sin(th)-.018*np.cos(th),(rz+rr)*np.cos(th)-.012],1))
        P.append(loft(R))
    R=[]
    for y in np.linspace(.615,.30,40):
        u=np.linspace(0,2*np.pi,40,endpoint=False);w=.040+.012*(.585-y)/.28;R.append(np.stack([.048+w*np.cos(u)+.004*np.sin(y*60),np.full(40,y),np.interp(y,[.30,.545,.575,.615],[.142,.136,.120,.085])+.016*np.sin(u)+.005*np.sin(u*3+y*40)+.02*(.585-y)],1))
    P.append(loft(R));m=trimesh.util.concatenate(P);m.fix_normals();return m
O._C['scf']=[('scf',scarf())]
def bust(o,**kw):
    df=lambda v,n:slim(jaw(v,o)) if 'skin' in n.lower() else (np.array([0,.80,-.02])+(v-np.array([0,.80,-.02]))*np.array([1.03,1.075,1.05]))
    LY=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')];d=sprite(LY,deform=df,**kw);d['bald']=sprite(LY[:1],deform=df,**kw);P=d['bald']['P'].copy();s_=sprite(LY[:1]+[('scf','.',SCF,'haustra')],deform=df,**kw);d=finish(d,True,HRP,SH_);k=(s_['pid']==1);Ps=s_['P'];l_=(s_['im']@np.array([.3,.59,.11]))/255.;an=np.arctan2(Ps[...,0],Ps[...,2]);kn=np.sin(an*70+np.sin(Ps[...,1]*900)*1.1)*.5+.5*np.sin(Ps[...,1]*1500+an*8);vv=np.clip(.10+.72*np.minimum(l_,.72)+.055*kn,0,.86);h_,w_=vv.shape;s_['im']=SCF[np.clip(np.floor(vv*11+bb(h_,w_)*.75),0,10).astype(int)].astype(np.uint8);sh=np.roll(np.roll(k,5,0),3,1)&~k&d['m'];d['im'][sh]=(d['im'][sh]*.6).astype(np.uint8);d['im'][k]=s_['im'][k];d['m']|=k;ed=k&(np.roll(~k,1,0)|np.roll(~k,-1,0)|np.roll(~k,1,1)|np.roll(~k,-1,1));d['im'][ed]=(18,6,26);d['scf']=k;d['Pb']=P;return d
KW=dict(w=330,h=560,ext=560/1560.,cen=(0,.745,0.),yaw=0,pitch=0,aon=20)
out=[]
for o in(0,.2,.4):
    d=bust(o,**KW);out.append({k:d[k] for k in('im','m','view','scf')});print(o,flush=True)
pickle.dump(out,open(L+'face.pkl','wb'));show(out,L+'../t/face.png',bg=(120,190,200),k=1)
