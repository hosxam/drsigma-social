import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
import bake2 as B2
from bake2 import *
import bake3 as R3
L='/home/claude/px/vid/filter/a/'
def keep(d,p=0):
    o={k:d[k] for k in('im','m','lp','hand','tip') if k in d};v=dict(d['view']);v['c']=np.array(v['c'])-np.array([0,NK,0]);o['view']=v
    if p:o['P']=d['Pb'].astype(np.float16)
    return o
def dump(n,o):pickle.dump(o,open(L+n+'.pkl','wb'));print(n,flush=True)
if __name__=='__main__':
    lp=lambda d:[float(np.ravel(q)[0]) for q in d['pix'](LP[None])]
    a=bust(0,1,aon=28,**FRONT);a['lp']=lp(a);dump('frontW',keep(a,1))
    N=dict(w=320,h=540,ext=540/2150.,cen=(.004,.748,0.),yaw=0,pitch=0);o=[]
    for q in(0,.35,.7,1.):a=bust(q,1,aon=28,**N);a['lp']=lp(a);o.append(keep(a,1))
    dump('near',o)
    r=R3.rz(1,150,20,20,w=420,h=460,ext=3.0,cen=(0,.3,0),aon=24);dump('razor',{k:r[k] for k in('im','m','tip')})
    dump('press',[keep(press(k,aon=22)) for k in(0,.2,.4,.6,.8,.93,1.)])
    o=[]
    for y in(-34,-26,-18):a=bust(0,1,w=320,h=540,ext=540/2700.,cen=(.030,.716,0.),yaw=y,pitch=2,aon=24);a['lp']=lp(a);o.append(keep(a))
    dump('side',o)
    show([pickle.load(open(L+'frontW.pkl','rb')),*pickle.load(open(L+'near.pkl','rb'))[::3],r,pickle.load(open(L+'press.pkl','rb'))[-1]],'/home/claude/px/vid/filter/t/f.png',bg=(60,90,90),k=1)
