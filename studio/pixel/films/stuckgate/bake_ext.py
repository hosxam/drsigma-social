"""stomach + REAL duodenum from outside, with the olive at the outlet; near (operation) and small (window in the suit)"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px','/home/claude/px/vid/battery']
from organ import *
import organ as O, math
from scipy.interpolate import CubicSpline
import bake_body as BB
A_='/home/claude/px/vid/stuckgate/a/'
SP=CubicSpline(np.array([0,.10,.30,.5,.68,.82,.93,1.]),[(.050,.436,.008),(.058,.424,.012),(.071,.392,.024),(.069,.356,.042),(.050,.328,.058),(.029,.324,.066),(.014,.340,.068),(.003,.351,.066)])
RR=CubicSpline([0,.04,.12,.30,.5,.68,.82,.93,1.],[.003,.014,.0265,.0345,.0315,.0245,.0165,.0115,.0092])
ol=lambda u:.0085*math.exp(-abs((u-.935)/.058)**2.6)
STO=BB.sweep(SP,lambda u:(float(RR(u))+ol(u),float(RR(u))*.86+ol(u)),200,48)
ES=CubicSpline(np.linspace(0,1,8),[(0,.700,.0135),(-.001,.675,.009),(.001,.61,-.010),(.003,.555,-.028),(-.001,.50,-.024),(.004,.45,-.012),(.022,.412,.006),(.044,.400,.016)])
ESO=BB.sweep(ES,lambda u:(.0075,.0070));O._C['sto']=[('sto',STO)];O._C['eso']=[('eso',ESO)]
MUSP=O.hx('2a0810 541018 82202a aa363a cc5450 e07468 f0988a fabcac fedcd0 fff0e8 ffffff')
f=lambda d:{a:b for a,b in d.items() if a in('im','m','pid','names')}
o={}
N=dict(w=300,h=520,ext=.128,cen=(.018,.343,.05),yaw=0,pitch=0,aon=24)
for n,L in dict(liver=[('liver','lobe|segment','liver','lobe')],panc=[('pancreas','.','pancreas','lobe')],gut=[('eso','.','gut','wet'),('sto','.',MUSP,'wet'),('sbowel','duoden','gut','wet')]).items():
    d=sprite(L,**N);o[n]=f(d)
    if n=='gut':o['axis']=np.array([d['pix'](SP(u)) for u in np.linspace(.80,1.,30)])
N=dict(w=200,h=200,ext=.22,cen=(.012,.352,.04),yaw=0,pitch=0,aon=20)
for n,L in dict(sliver=[('liver','lobe|segment','liver','lobe')],sgut=[('eso','.','gut','wet'),('sto','.',MUSP,'wet'),('sbowel','duoden','gut','wet')]).items():o[n]=f(sprite(L,**N))
pickle.dump(o,open(A_+'ext.pkl','wb'));print(o['axis'][[0,15,29]])
a=np.zeros((520,300,3),np.uint8)+30
for k in('panc','liver','gut'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
for p in o['axis'][::4]:cv2.circle(a,(int(p[0]),int(p[1])),2,(90,255,90),-1)
b=np.zeros((520,200,3),np.uint8)+30
for k in('sliver','sgut'):b[:200][o[k]['m']]=o[k]['im'][o[k]['m']]
cv2.imwrite(A_+'../t/ext.png',cv2.resize(np.concatenate([a,b],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
