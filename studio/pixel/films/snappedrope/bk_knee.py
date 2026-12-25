from kg import *
import time;t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True);pics([x for x in o][:7],'b_'+n+'.png',1)
q=lambda d:dict(im=d['im'],m=d['m'],**({'px':d['px']} if 'px' in d else {}))
C=dict(cen=(-.146,-.417,-.024),ext=.095,aon=12);W=sys.argv[1:]
if 'front' in W:
    o=[]
    for i in range(9):
        y=-20+5*i;_,f,g=scene(78);L,f,g=scene(78,ropes=ropes(f,g,side=False,pcl=True));d=shoot(L,(-.146,-.42,-.02),.17,y,9,aon=12);d['px']={n:tuple(float(v[0]) for v in d['pix'](np.array([p]))) for n,p in dict(a=(f(AF)+AT)/2,p=(f(PF)+PT)/2,th=f(np.array([-.146,-.38,.012])),sh=np.array([-.146,-.47,.0])).items()};o.append(q(d))
    dump('front',o)
if 'slip' in W:   # healthy: shin pushes forward, rope goes tight and holds
    dump('slip',[side(12,0,s,pcl=False,sag=.006*(1-k),aon=12) for k,s in((0,0),(.35,.001),(.7,.0022),(1,.0032))])
    dump('slipp',[side(12,0,0,pcl=True,sag=.006,aon=12)])
if 'twist' in W:dump('twist',[side(10,11*k,.001*k,tw=1.1+1.9*k,r=.0047-.0007*k,sag=.003*(1-k),**C) for k in np.linspace(0,1,9)])
if 'tear' in W:
    dump('fray',[side(10,11,.001+.0055*k,kind='fray',k=.9*k,tw=3.,r=.0040-.0008*k,**C) for k in np.linspace(0,1,7)])
    dump('snap',[side(10,11-9*k,.0065+.0065*k,kind='torn',k=k,tw=2.4-1.0*k,**C) for k in (.08,.3,.6,.85,1.)])
if 'knee' in W:   # wide side views, torn, for bleeding / slipping / test
    E=dict(ext=.235,cen=(-.146,-.415,.000),aon=12)
    dump('torn',[side(12,0,s,kind='torn',k=1.,**E) for s in(.003,.006,.009,.012,.014)])
    dump('new',[side(12,0,.002*(1-k),kind='new',k=k,**E) for k in(.12,.3,.5,.7,.85,1.)])
if 'lach' in W:
    E=dict(ext=.118,cen=(-.146,-.418,-.024),w=300,h=250,aon=12)
    dump('lok',[side(25,0,s,sag=.005*(1-k),**E) for k,s in((0,0),(.35,.001),(.7,.002),(1,.003))])
    dump('lbad',[side(25,0,s,kind='torn',k=1.,**E) for s in np.linspace(0,.014,9)])
if 'top' in W:
    O._C['q_t']=[('q_t',RAWK['tibia'])];O._C['q_m']=[('q_m',RAWK['meniscus'])];O._C['q_f']=[('q_f',RAWK['fibula'])];st=rope(AT,AT+[0,.012,-.012],r=.0045,tw=.5,fray=1.6,t0=0.,t1=1.,seed=4);O._C['q_s']=[('q_s',st)]
    d=shoot([('q_t','.',P2_['bone'],'bone'),('q_m','.',P2_['men'],'cartilage'),('q_f','.',P2_['bone'],'bone'),('q_s','.',P2_['acl'],'wet')],(-.146,-.432,-.020),.17,0,64,aon=16);P=d['P'];pp=np.array(d['names']+[''])[d['pid']];dump('top',[dict(im=d['im'],m=d['m'],men=pp=='q_m',X=P[...,0].astype(np.float32),Z=P[...,2].astype(np.float32))])
if 'pair' in W:
    L,f,g=scene(0,patella=True);d=shoot(L,(-.146,-.41,-.02),.23,0,2,w=270,h=300,aon=14);dump('pair',[q(d)])
