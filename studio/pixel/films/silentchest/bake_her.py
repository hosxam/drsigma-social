import sys;sys.path.insert(0,'/home/claude/px/vid/silentchest')
from hergeo import *
import hergeo as G,time
from scipy.spatial.transform import Rotation as Ro
PV=np.array([0,.60,-.06])
def lean(v,rl,pt,k):
    """head turns about the neck (roll, pitch deg); k 0..1 breath: shoulders and chest rise"""
    v=np.array(v,float);x,y,z=v.T
    b=np.clip((y-.36)/.12,0,1)*np.clip((.665-y)/.07,0,1);v[:,1]+=.020*k*b;v[:,0]*=1+.03*k*b;v[:,2]+=.012*k*b
    w=np.clip((y-.585)/.075,0,1);w=(w*w*(3-2*w))[:,None];R=Ro.from_euler('zx',[rl,pt],degrees=True).as_matrix();h=(v-PV)@R.T+PV+np.array([0,.006*k,0]);return v*(1-w)+h*w,R
def one(rl,pt,k,mo=0,aon=16,**kw):
    q=dict(w=300,h=520,ext=.42,cen=(-.002,.668,0),yaw=8,pitch=0,aol=.03);q.update(kw)
    def df(v,n):
        if n=='VH_F_skin':
            v=lips(v,0,0);x,y,z=v.T;j=np.clip((.700-y)/.03,0,1)*np.clip((y-.62)/.03,0,1)*(z>-.02);v=v.copy();v[:,1]-=.012*mo*j;v=tuck(v)
        elif n=='hijab':v=hijab(v,n)
        else:v=drape(v)
        return lean(v,rl,pt,k)[0]
    d=sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin')],aon=aon,deform=df,**q)
    P=d['P'];R=lean(np.zeros((1,3)),rl,pt,k)[1];Pr=((P-PV-np.array([0,.006*k,0]))@R+PV).astype(np.float32);b=P[...,1]>.60;Pr=np.where(b[...,None],Pr,P)
    P0=d['P'];d['P']=Pr;fix(d);im=d['im'];tn=d['pid']==2;x,y,z=P0[...,0],P0[...,1],P0[...,2]
    g=(im@np.array([.3,.59,.11]))/255.;q=tn&(Pr[...,1]>.612)&(np.abs(Pr[...,0])<.075);im[q]=(im[q]*np.array([.40,.24,.12])).astype(np.uint8)
    u=x/.026;w=y/.026;i=np.floor(w);u=u+.5*(i%2);fu=u-np.floor(u)-.5;fw=w-i-.5;dot=tn&~q&((np.abs(fu)+np.abs(fw))<.20);im[dot]=np.clip(im[dot]*np.array([.42,.52,.72]),0,255).astype(np.uint8)
    return dict(im=d['im'],m=d['m'],face=d['face'],P=Pr,nz=np.zeros(d['m'].shape,np.float32))
if __name__=='__main__':
    t=time.time()
    if 'test' in sys.argv:
        from herface import paint
        R=[]
        for a,kw in(((0,-6,1,.6),dict(o=1.2,worry=1,gap=.7,blue=.3)),((9,12,0,0),dict(o=.3,worry=.3,gap=.2,blue=.8,pale=.6))):
            d=one(*a,aon=8);d['im']=paint(d['im'],d['P'],d['face'],**kw);R.append(d);print(time.time()-t)
        show(R,'/tmp/sil/her.png',k=2)
    else:
        o={}
        o['br']=[one(0,-5*k,k,.7,) for k in np.linspace(0,1,8)];print(time.time()-t,flush=True)       # fighting: mouth open, shoulders heave
        o['nod']=[one(10*k,13*k,.25*(1-k),.35*(1-k)) for k in np.linspace(0,1,9)];print(time.time()-t,flush=True)
        o['ok']=[one(0,-1.5*k,.45*k,0) for k in np.linspace(0,1,5)]
        pickle.dump(o,open(D+'her.pkl','wb'));print(time.time()-t)
