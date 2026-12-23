"""glass man from the side, clothed outline only used as a ghost: gullet, stomach, duodenum, brain, brainstem"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery');sys.path.insert(0,'/home/claude/px')
from bake_body import *
import organ as O
from organ import sprite,hx,show
import pickle
A_='/home/claude/px/vid/buffetclock/a/';T_='/home/claude/px/vid/buffetclock/t/'
SP=CubicSpline(np.array([0,.10,.30,.5,.68,.82,.93,1.]),[(.050,.436,.008),(.058,.424,.012),(.071,.392,.024),(.069,.356,.042),(.050,.328,.058),(.029,.324,.066),(.014,.340,.068),(.003,.351,.066)])
RR=CubicSpline([0,.04,.12,.30,.5,.68,.82,.93,1.],[.003,.014,.0265,.0345,.0315,.0245,.0175,.0125,.0098])
ST_=sweep(SP,lambda u:(float(RR(u)),float(RR(u))*.86),140,40);E2=CubicSpline(np.linspace(0,1,8),[(0,.700,.0135),(-.001,.675,.009),(.001,.61,-.010),(.003,.555,-.028),(-.001,.50,-.024),(.004,.45,-.012),(.022,.412,.006),(.044,.400,.016)])
O._C['sto']=[('sto',ST_)];O._C['eso']=[('eso',sweep(E2,lambda u:(.0075,.0070)))]

O._C['br']=[('br_'+n,m) for n,m in O._load('brain')]
K=dict(w=420,h=900,ext=.80,cen=(0,.56,.0),yaw=80,pitch=2);o={}
G_=hx('3a0c22 641c34 8e3448 b45462 d07a80 e6a0a0 f4c4be fce2da fff6f0')
for n,L,a in(('skin',[('skinm','.','skin','skin')],8),('liver',[('liver','.','liver','lobe')],10),('jej',[('sbowel','jejun|ileum','gut','tube')],10),('brain',[('brain','.','brain','smooth')],16),('stem',[('brain','medulla|pons|pontine|midbrain|peduncle|colliculus|olive','nerve','smooth')],14),('cord',[('cord','.','nerve','smooth')],8),('gut',[('eso','.','gut','wet'),('sto','.','gut','wet'),('sbowel','duoden','gut','wet')],16)):
    try:d=sprite(L,aon=a,**K)
    except Exception as e:print(n,e);d=sprite([(L[0][0],L[0][1],'bone','smooth')],aon=a,**K)
    o[n]=d;print(n,flush=True)
px=o['skin']['pix']
P=np.array([(.055,.385,.050),(.035,.415,.018),(.010,.450,-.004),(.004,.50,-.015),(.004,.555,-.018),(.012,.61,-.002),(.022,.655,.004),(.024,.70,.002),(.020,.738,-.004),(.010,.765,-.006),(.004,.772,-.008)])
from scipy.interpolate import CubicSpline as CS
s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];S=CS(s_/s_[-1],P);road=np.array([px(S(u)) for u in np.linspace(0,1,240)])
sw=np.array([px(p) for p in [(0,.727,.105),(0,.735,.06),(0,.722,.024)]+[E2(u) for u in np.linspace(0,1,40)]+[SP(u) for u in np.linspace(.12,.55,20)]])
o={k:{a:b for a,b in d.items() if a in('im','m')} for k,d in o.items()};o['vagus']=road;o['swallow']=sw;pickle.dump(o,open(A_+'side.pkl','wb'))
q=np.zeros((900,420,3),np.uint8)+30;q[o['skin']['m']]=o['skin']['im'][o['skin']['m']]//3
r=q.copy()
for k in('cord','liver','jej','gut','brain'):q[o[k]['m']]=o[k]['im'][o[k]['m']]
for k in('cord','gut','stem'):r[o[k]['m']]=o[k]['im'][o[k]['m']]
for p in road[::3]:cv2.circle(q,(int(p[0]),int(p[1])),1,(255,230,60),-1);cv2.circle(r,(int(p[0]),int(p[1])),1,(255,230,60),-1)
cv2.imwrite(T_+'side.png',np.concatenate([q,r,o['skin']['im']],1)[...,::-1])
