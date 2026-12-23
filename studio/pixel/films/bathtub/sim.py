"""flows, level and the real wave equation on the water surface. everything on screen reads from here"""
import sys;sys.path[:0]=['/home/claude/px/vid/bathtub','/home/claude/px']
from kit import *
from geom import *
from geom import ss_
SPEC=dict(hook=('fewer people caught',0,0),more=('but more people',0,-.05),fail=('did somebody',0,-.05),pic=('picture a bath',0,-.12),run=('the tap is running',0,0),drop=('every drop',0,-.14),water=('the water in',0,-.12),every=('everybody who has',0,-.05),
 year=('this year the',0,-.12),down=('turned down',0,-.12),good=('good',0,-.05),look=('but look at',0,-.06),leave=('people leave',0,-.05),cured=('cured or',0,-.05),die=('they die',0,-.05),
 med=('then came',0,-.12),nocure=('it doesnt cure',0,-.05),but2=('but people who',0,-.12),die2=('die young',0,-.02),old=('now grow old',0,-.02),so=('so the drain',0,-.12),nar=('narrow',0,-.10),slow=('and even with',0,-.10),runs=('more runs in',0,-.06),rises=('the water rises',0,-.14),
 some=('somebody sees',0,-.12),says=('says the epidemic',0,-.05),no=('no those',0,-.03),those=('those are people',0,-.12),alive=('still alive',0,-.05),inc=('the tap is called',0,-.12),incw=('incidence',0,-.05),newc=('new cases over',0,-.05),
 prev=('the bath is called',0,-.12),prevw=('prevalence',0,-.05),evw=('everyone who has',0,-.05),ispre=('is prevention',0,-.12),watch=('watch the tap',0,-.05),clin=('how many clinics',0,-.12),meas=('measure the bath',0,-.08),num=('so when a',0,-.12),up=('goes up',0,0),tapq=('tap or bath',0,-.03),bathq=('or bath',0,.08))
C,DUR=cues('bathtub',SPEC,tail=1.25)
LINE=-.215
def seg(t,P):
    """smooth steps: P=[(t0,t1,value)...] starting value first"""
    v=P[0]
    for a,b,x in P[1:]:v=v+(x-v)*ss(t,a,b)
    return v
def qin(t):
    if t<C['pic']:return seg(t,[1.,(.10,.80,.42)])
    return seg(t,[1.,(C['down']-.05,C['down']+.85,.42)])
def qdie(t):return .62 if t<0 else (.05 if t<C['pic'] else seg(t,[.75,(C['so']+.10,C['nar']+.30,.05)]))
QC=.25
def qcur(t):return QC*(.80 if t<C['pic'] else 1.)
N_=int(DUR*30)+3
def levels():
    L=np.zeros(N_);l=-.330
    for i in range(N_):
        t=i/30
        if abs(t-C['pic'])<.0168:l=-.360
        k=.19 if t<C['pic'] else (.021 if t<C['so'] else ((.021 if t<C['nar']+.25 else .36) if t<C['runs']-.1 else (.80 if t<C["some"] else .036)))
        l+=(qin(t)-qdie(t)-qcur(t))*k/30;L[i]=l
    return L
LV=levels()
def level(t):i=cl(t*30,0,N_-2);j=int(i);return LV[j]+(LV[j+1]-LV[j])*(i-j) if abs(LV[j+1]-LV[j])<.05 else LV[j]
GX,GZ=112,24;DXg=2.24/GX
def waves():
    x=(np.arange(GX)+.5)*DXg-1.12;z=-(np.arange(GZ)+.5)*DXg;X,Z=np.meshgrid(x,z);h=np.zeros((GZ,GX));u=h*0;O=np.zeros((N_,GZ,GX),np.float32);r=np.random.default_rng(2);sub=5;dt=1/30/sub;c2=1.0
    src=np.exp(-((X-MOUTH[0])**2+(Z-MOUTH[2])**2)/(2*.032**2));nz=0;src-=0
    for i in range(N_):
        t=i/30;M=(yin(X,Z)<LV[i]);q=qin(t)
        for s in range(sub):
            T=t+s*dt;nz=.72*nz+.28*r.standard_normal();f=(13*math.sin(T*2*math.pi*4.3)+9*math.sin(T*2*math.pi*7.1+1)+22*nz)*q**.6
            if C['drop']<t<C['water']:f*=.55
            p=np.pad(h,1,mode='edge');m=np.pad(M,1);g=lambda a,b:np.where(m[1+a:1+a+GZ,1+b:1+b+GX],p[1+a:1+a+GZ,1+b:1+b+GX],h)
            lap=(g(-1,0)+g(1,0)+g(0,-1)+g(0,1)-4*h)/DXg**2;u=(u+dt*(c2*lap+src*f-1.1*u))*M;h=(h+dt*u)*M
        h-=(h*M).sum()/max(1,M.sum())*M;O[i]=h
    return O
if __name__=='__main__':
    O=waves();print('wave rms/max',O.std(),np.abs(O).max());pickle.dump(O.astype(np.float16),open('/home/claude/px/vid/bathtub/a/waves.pkl','wb'))
    for k in sorted(C,key=C.get):t=C[k];print(k,round(t,2),'in %.2f out %.2f L %.3f'%(qin(t),qdie(t)+qcur(t),level(t)))
    print(DUR,LV[-3])
