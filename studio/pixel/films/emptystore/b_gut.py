import sys;sys.dont_write_bytecode=True
exec(open('/home/claude/px/vid/battery/bake_body.py').read().split('RB=.0165')[0].split('def sweep')[0]) if False else None
sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,math
from scipy.interpolate import CubicSpline
src=open('/home/claude/px/vid/battery/bake_body.py').read();i=src.index('def sweep');exec(src[i:src.index('RB=.0165')])
HERE='/home/claude/px/vid/emptystore/'
SP=CubicSpline(np.array([0,.10,.30,.5,.68,.82,.93,1.]),[(.050,.436,.008),(.058,.424,.012),(.071,.392,.024),(.069,.356,.042),(.050,.328,.058),(.029,.324,.066),(.014,.340,.068),(.003,.351,.066)])
RR=CubicSpline([0,.04,.12,.30,.5,.68,.82,.93,1.],[.003,.014,.0265,.0345,.0315,.0245,.0175,.0125,.0098])
O._C['sto']=[('sto',sweep(SP,lambda u:(float(RR(u)),float(RR(u))*.86),140,40))];E2=CubicSpline(np.linspace(0,1,8),[(0,.700,.0135),(-.001,.675,.009),(.001,.61,-.010),(.003,.555,-.028),(-.001,.50,-.024),(.004,.45,-.012),(.022,.412,.006),(.044,.400,.016)]);O._C['eso']=[('eso',sweep(E2,lambda u:(.0085,.0080)))]
s=.505/.70;K=dict(w=300,h=520,ext=.70,cen=(.012,.31,.03),yaw=-4,pitch=2)
D={n:sprite(L,aon=20,**K) for n,L in dict(up=[('eso','.','gut','wet'),('sto','.','gut','wet'),('sbowel','duoden','gut','wet')],lo=[('colon','.','colon','haustra')],sb=[('sbowel','jejunum|ileum','gut','tube')]).items()}
C=pickle.load(open('/home/claude/px/vid/hiddenbump/a/colon.pkl','rb'))['line'];C2=np.stack([150+(C[:,0]-150)*s,260+(C[:,1]-260)*s+.12*520/.70],1)
px=D['up']['pix'];U=np.array([px(E2(u)) for u in np.linspace(0,1,40)]+[px(SP(u)) for u in np.linspace(.12,.97,50)]);U=np.stack([U[:,0],U[:,1]],1)
o={k:(d['im'],d['m']) for k,d in D.items()};o['lo_line']=C2;o['up_line']=U;pickle.dump(o,open(HERE+'a/gut.pkl','wb'))
a=np.zeros((520,300,3),np.uint8)+30
for k in('sb','up','lo'):a[o[k][1]]=o[k][0][o[k][1]]
for p in list(C2[::3])+list(U[::3]):cv2.circle(a,(int(p[0]),int(p[1])),1,(255,255,0),-1)
cv2.imwrite(HERE+'t/gut.png',a[...,::-1])
