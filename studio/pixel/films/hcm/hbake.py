from hbody import *
import math
import time
def L(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(L(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
V_={n:np.asarray(O._C[n][0][1].vertices,float)[::7] for n in('h_skinc','h_boot','h_shorts','h_shirt','h_hair')}
FL=-.93
def gr(P,up=0.):
    P=dict(P);r=np.array(P.get('root',(0,0,0)),float);f=poser(P);lo=min(f(V_[n],n)[:,1].min() for n in V_);r[1]-=lo-FL-up;P['root']=r;return P
_sp=sprite
def spr(L_,P=None,**k):
    d=face(_sp(L_,deform=poser(P or {}),**k),P or {});q=poser(P or {})(np.array([[.012,.47,.05]]*3),'h_x')[0];v=d['view'];q=(q-v['c'])@v['R'].T;d['hp']=(q[0]*v['s']+v['w']/2,v['h']/2-q[1]*v['s']);return d
# sprint: per-leg joint curves over one stride (phase 0 = that foot strikes under him)
PH=[0,.12,.25,.38,.50,.62,.75,.88,1]
HIP=[-28,0,24,28,2,-42,-72,-58,-28];KNE=[18,22,14,52,112,118,82,26,18];ANK=[-6,-14,26,40,24,4,-8,-8,-6]
from scipy.interpolate import CubicSpline
cs=lambda y:CubicSpline(PH,y,bc_type='periodic');FH,FK,FA=map(cs,(HIP,KNE,ANK))
def run(p):
    a,b=p%1,(p+.5)%1;h=lambda q:float(FH(q));s=math.sin(2*np.pi*(p+.03));aL,aR=(h(b)+18)*.95,(h(a)+18)*.95      # arm mirrors the opposite leg
    P=dict(rroot=(14,0,0),waist=(9,14*s*.8,0),neck=(-14,-9*s,0),hipL=(h(a),0,0),hipR=(h(b),0,0),knL=(float(FK(a)),0,0),knR=(float(FK(b)),0,0),anL=(float(FA(a)),0,0),anR=(float(FA(b)),0,0),shL=(aL,0,-20),shR=(aR,0,20),elL=(-88+.15*aL,0,0),elR=(-88+.15*aR,0,0))
    return gr(P,.055*max(0,math.sin(4*np.pi*(p-.14)))**1.0)
import math
R0=run(.30)
BK=dict(rroot=(16,0,-4),waist=(26,0,-6),neck=(26,0,-8),hipL=(-52,0,0),hipR=(-10,0,0),knL=(74,0,0),knR=(70,0,0),anL=(-16,0,0),anR=(26,0,0),shL=(-26,0,-14),shR=(-10,0,16),elL=(-40,0,0),elR=(-30,0,0))
KD=dict(rroot=(22,0,-4),waist=(30,0,-6),neck=(30,0,-10),hipL=(-34,0,0),hipR=(-18,0,0),knL=(100,0,0),knR=(96,0,0),anL=(40,0,0),anR=(44,0,0),shL=(-20,0,-10),shR=(-8,0,14),elL=(-20,0,0),elR=(-20,0,0))
FF=dict(rroot=(60,0,-4),waist=(14,0,-4),neck=(10,0,-10),hipL=(-26,0,0),hipR=(-8,0,0),knL=(70,0,0),knR=(48,0,0),anL=(40,0,0),anR=(44,0,0),shL=(-46,0,-10),shR=(-6,0,34),elL=(-46,0,0),elR=(-20,0,0))
PR=dict(rroot=(86,0,-3),waist=(3,0,-3),neck=(-4,48,0),hipL=(-22,0,0),hipR=(2,0,0),knL=(44,0,0),knR=(6,0,0),anL=(46,0,0),anR=(50,0,0),shL=(-128,0,-24),shR=(0,0,52),elL=(-52,0,0),elR=(-12,0,0))
VW_=dict(cen=(0,-.02,.10),ext=1.95,w=430,h=370,pitch=5,aol=.1,aon=14)
YR=66
B={}
B['run']=lambda:[spr(KIT,run(i/14),yaw=YR,**VW_) for i in range(14)]
def falls():
    ps=seq([(0,R0),(.22,BK),(.42,KD),(.66,FF),(.86,PR),(.96,dict(PR,rroot=(83,0,-3))),(1.06,PR)],np.linspace(0,1.06,24));o=[]
    for i,p in enumerate(ps):o.append(spr(KIT,gr(p,.055*(1-min(1,i/5)) if i<5 else 0),yaw=66-34*ss_(i/23,.35,.9),**dict(VW_,pitch=5+13*ss_(i/23,.35,.9))))
    return o
B['fall']=falls
B['bust']=lambda:[spr(KIT,dict(run(i/14),root=(0,0,0),rroot=(4,0,0),neck=(-2,-5*math.sin(2*np.pi*i/14),0)),yaw=34,pitch=0,cen=(0,.60,.02),ext=.78,w=300,h=520,aol=.04,aon=14) for i in range(0,14,2)]
B['torso']=lambda:[spr(BARE,dict(shL=(0,0,-12),shR=(0,0,12),waist=(1.5*math.cos(2*np.pi*i/6),0,0),neck=(2,0,2*math.sin(2*np.pi*i/6))),yaw=8,pitch=0,cen=(.0,.56,0),ext=.86,w=300,h=520,aol=.04,aon=14) for i in range(6)]
def test():
    ps=[run(i/14) for i in(0,3,5,7,10,12)]+[gr(p) for p in(BK,KD,FF,PR)];return [spr(KIT,p,yaw=YR,**dict(VW_,aon=4)) for p in ps]
B['test']=test
if __name__=='__main__':
    for k in sys.argv[1:]:
        t=time.time();d=[{a:b for a,b in x.items() if a in('im','m','view','hp')} for x in B[k]()]
        pickle.dump(d,open(HERE+f'a_{k}.pkl','wb'));print(k,len(d),round(time.time()-t,1),flush=True)
        z=[np.where(x['m'][...,None],x['im'],np.uint8([40,110,60])) for x in d];n=5 if z[0].shape[1]>400 else 7
        while len(z)%n:z.append(z[0]*0)
        cv2.imwrite(HERE+f'p_{k}.png',np.concatenate([np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)],0)[...,::-1])
