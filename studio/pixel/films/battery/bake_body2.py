from bake_body import *
import time
def tod(v):
    """adult frame -> two-year-old proportions, everything together"""
    v=np.asarray(v,float).copy();x,y,z=v.T;ky=[-.30,-.05,.20,.40,.56,.62,.66,.72,.92];Y2=[-.17,.0,.215,.40,.56,.612,.634,.672,.915]
    sx=np.interp(y,[-.3,.1,.3,.45,.58,.62,.665,.71,.92],[.95,.90,.90,.90,.92,.96,1.12,1.42,1.42]);sz=np.interp(y,[-.3,.1,.3,.45,.6,.665,.71,.92],[1.,1.05,1.02,.98,.98,1.1,1.35,1.35])
    v[:,1]=np.interp(y,ky,Y2);hd=np.clip((y-.66)/.05,0,1);v[:,0]=x*sx;v[:,2]=-.02+(z+.02)*sz-.01*hd
    sh=np.clip((np.abs(v[:,0])-.095)/.12,0,1)*np.clip((v[:,1]-.40)/.14,0,1)*(1-hd);v[:,1]-=.026*sh;v[:,0]-=np.sign(x)*.030*sh   # soft round shoulders
    return v
def tm(ms):q=cat(ms if isinstance(ms,list) else [ms]);return trimesh.Trimesh(tod(q.vertices),q.faces,process=False)
def sm(m,it):
    m=trimesh.Trimesh(m.vertices,m.faces,process=True);trimesh.smoothing.filter_laplacian(m,lamb=.6,iterations=it);return m
if __name__=='__main__':
    t0=time.time();o={}
    s=sm(SK,14);v=np.asarray(s.vertices);b=np.exp(-((v[:,1]-.22)/.13)**2)*np.clip(v[:,2]/.05,0,1)*np.clip(1-(np.abs(v[:,0])/.15)**2,0,1);v=v+np.c_[0*b,0*b,.030*b];s=trimesh.Trimesh(tod(v),s.faces,process=False);s=sm(s,6)
    A=dict(R=nview(0,2),c=np.array([0,.515,0]),ext=.66,w=300,h=520)
    PX=lambda q:(lambda z:(z[...,0]*520/.66+150,260-z[...,1]*520/.66))((tod(np.atleast_2d(q))-A['c'])@A['R'].T)
    sk=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff')
    o['skin']=scene([(s,sk,.05)],**A,aol=.06,aon=24)
    o['lung']=scene([(tm(LUN),P_['lung'],.2)],**A,aol=.03,aon=16)
    o['heart']=scene([(tm(HT),P_['gut'],.3)],**A,aol=.03,aon=16)
    o['air']=scene([(tm(TRC),P_['cart'],.25),(tm(LAR),P_['cart'],.2)],**A,aol=.02,aon=16)
    o['aorta']=scene([(tm(AO),P_['artery'],.3)],**A,aol=.02,aon=16)
    o['eso']=scene([(tm(ESO0),P_['gut'],.4),(tm(STO),P_['gut'],.4)],**A,aol=.03,aon=16)
    o['eso2']=scene([(tm(ESO),P_['gut'],.4),(tm(STO),P_['gut'],.4)],**A,aol=.03,aon=16)
    x,y=PX(ES(np.linspace(0,1,200)));o['path']=np.stack([x,y],1);o['bat']=np.array(PX(BC)).ravel();o['ub']=UB;print(o['bat'],time.time()-t0)
    for k in o:
        if isinstance(o[k],dict):o[k]={a:b for a,b in o[k].items() if a in('im','m','pid')}
    pickle.dump(o,open(D+'body.pkl','wb'));q=[]
    a=np.zeros((520,300,3),np.uint8)+30
    for k in('skin','lung','heart','aorta','eso2','air'):
        a=a.copy();a[o[k]['m']]=o[k]['im'][o[k]['m']];q.append(a)
    cv2.imwrite('/tmp/bt/body.png',cv2.resize(np.concatenate([q[0],q[2],q[4],q[5]],1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
