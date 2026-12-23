"""front view glass man: gullet, modelled stomach, REAL duodenum mesh, pancreas, liver, colon"""
from geo import *
sys.path.insert(0,'/home/claude/px/vid/battery')
import bake_body as BB
SP=CubicSpline(np.array([0,.10,.30,.5,.68,.82,.93,1.]),[(.050,.436,.008),(.058,.424,.012),(.071,.392,.024),(.069,.356,.042),(.050,.328,.058),(.029,.324,.066),(.014,.340,.068),(.003,.351,.066)])
RR=CubicSpline([0,.04,.12,.30,.5,.68,.82,.93,1.],[.003,.014,.0265,.0345,.0315,.0245,.0175,.0125,.0098])
STO=BB.sweep(SP,lambda u:(float(RR(u))*1.0,float(RR(u))*.86),140,40);ES=CubicSpline(np.linspace(0,1,8),[(0,.700,.0135),(-.001,.675,.009),(.001,.61,-.010),(.003,.555,-.028),(-.001,.50,-.024),(.004,.45,-.012),(.022,.412,.006),(.044,.400,.016)])
ESO=BB.sweep(ES,lambda u:(.0075,.0070));O._C['sto']=[('sto',STO)];O._C['eso']=[('eso',ESO)]
if __name__=='__main__':
    K=dict(w=480,h=900,ext=.60,cen=(0,.485,.03),yaw=0,pitch=0);o={}
    o['skin']=sprite([('skinm','.','skin','skin')],aon=6,**K)
    for n,L in dict(lung=[('lung','segment|lobe','lung','lung')],liver=[('liver','lobe|segment','liver','lobe')],colon=[('colon','.','colon','haustra')],jej=[('sbowel','jejun|ileum','gut','tube')],panc=[('pancreas','.','pancreas','lobe')],gut=[('eso','.','gut','wet'),('sto','.','gut','wet'),('sbowel','duoden','inflamed','wet')]).items():o[n]=sprite(L,aon=14,**K)
    road=[np.array(q) for q in((0,.727,.105),(0,.735,.06),(0,.722,.024))]+[ES(u) for u in np.linspace(0,1,40)]+[SP(u) for u in np.linspace(.30,1,40)]+[np.array(q) for q in((-.010,.354,.054),(-.024,.353,.038),(-.036,.348,.030),(-.040,.330,.025),(-.038,.305,.024),(-.02,.286,.026),(.01,.287,.026),(.03,.31,.03))]
    o['road']=np.array([o['gut']['pix'](p) for p in road]);q=[]
    N=dict(w=300,h=520,ext=.235,cen=(.012,.352,.04),yaw=0,pitch=0);o2={}
    for n,L in dict(liver=[('liver','lobe|segment','liver','lobe')],colon=[('colon','.','colon','haustra')],panc=[('pancreas','.','pancreas','lobe')],sto=[('eso','.','gut','wet'),('sto','.','gut','wet')],duo=[('sbowel','duoden','inflamed','wet')],gut=[('eso','.','gut','wet'),('sto','.','gut','wet'),('sbowel','duoden','inflamed','wet')],jej=[('sbowel','jejun','gut','tube')]).items():o2[n]=sprite(L,aon=20,**N)
    o2['road']=np.array([o2['gut']['pix'](p) for p in road])
    f=lambda D:{k:({a:b for a,b in d.items() if a in('im','m','pid','names')} if isinstance(d,dict) else d) for k,d in D.items()}
    pickle.dump(dict(wide=f(o),near=f(o2)),open(A_+'glass.pkl','wb'))
    a=np.zeros((900,480,3),np.uint8)+30
    for k in('skin','lung','colon','panc','liver','gut'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
    for p in o['road']:cv2.circle(a,(int(p[0]),int(p[1])),2,(90,255,90),-1)
    b=np.zeros((520,300,3),np.uint8)+30
    for k in('colon','panc','liver','gut'):b[o2[k]['m']]=o2[k]['im'][o2[k]['m']]
    b=cv2.resize(b,None,fx=1.73,fy=1.73,interpolation=0)[:900];cv2.imwrite(T_+'glass.png',np.concatenate([a,np.pad(b,((0,900-b.shape[0]),(0,0),(0,0)))],1)[...,::-1])
