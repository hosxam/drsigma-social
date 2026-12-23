from handrig import *
import time
from scipy.optimize import minimize
OUT='/home/claude/px/vid/chairwire/a/';t0=time.time()
sl=lambda o:{k:v for k,v in o.items() if k not in('line',)}
# side view of the LEFT hand from the thumb side: lift (-) .. drop (+). fingers fall with the wrist
def drop(q):
    """q 0 = lifted, 1 = hanging"""
    f=-24+100*q;c={i:tuple(a*(1-q)+b*q for a,b in zip(CURL[i],z)) for i,z in {2:(30,22,10),3:(34,24,11),4:(36,26,12),5:(38,26,12),1:(4,12,14)}.items()};return dict(flex=f,curl=c)
B_={}
B_['side']=lambda:[sl(shot(Rv(-n,lat),wr+u*.30+n*.80,5.4,300,520,18,**drop(q))) for q in np.linspace(0,1,15)]
B_['dors']=lambda:[sl(shot(Rv(u,-n),wr+u*.62,2.75,300,520,24,curl={k:(tuple(x*.7 for x in v)) for k,v in CURL.items()}))]
# thumb to little finger: the thumb swings across the palm, the little finger bends to meet it
def pose_op(x):
    P=V.copy();return x
def build2(q,x):
    """q 0 open .. 1 touching; x = thumb base swing (about u, about n), curls"""
    return dict(op=(x[0]*q,x[1]*q),curl={**{2:(6,14,8),3:(10+4*q,18+4*q,9),4:(14+14*q,22+12*q,12)},1:(CURL[1][0],4+x[2]*q,8+x[3]*q),5:(14+x[4]*q,20+x[5]*q,10+x[5]*.6*q)},spr={**SPR,5:-7+x[6]*q})
src=open('/home/claude/px/vid/chairwire/handrig.py').read()
def cost(x):
    k=build2(1,x);k={a:k[a] for a in('op','curl','spr')};o=joints(**k);a,b=o[1][2],o[5][2];ta=a[1]*.8+a[0]*.2;tb=b[1]*.8+b[0]*.2;pa=a[2]*.55+0*lat;d=np.linalg.norm(ta-tb)
    return (d-.15)**2*40+1e-5*(x[0]**2*.5+x[1]**2+x[2]**2+x[3]**2+x[4]**2*.6+x[5]**2*.6+x[6]**2)+1e-3*(np.clip(-x[4],0,99)**2+np.clip(-x[5],0,99)**2+np.clip(-x[2],0,99)**2+np.clip(-x[3],0,99)**2+np.clip(x[4]-60,0,99)**2+np.clip(x[5]-55,0,99)**2)
def fit():
    b=min((minimize(cost,np.array(s,float),method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000)) for s in((50,0,20,20,30,30,0),(-50,0,20,20,30,30,0),(40,30,10,20,40,30,5),(40,-30,10,20,40,30,5),(-40,-30,10,20,40,30,0),(-40,30,20,20,40,30,0))),key=lambda r:r.fun);o=joints(**{a:build2(1,b.x)[a] for a in('op','curl','spr')});print(b.fun,b.x.round(1),np.linalg.norm(o[1][2][1]-o[5][2][1]));return b.x
B_['opp']=lambda:(lambda x:[sl(shot(Rv(u,n),wr+u*.45,2.9,300,520,18,**build2(q,x))) for q in np.linspace(0,1,9)])(fit())
if __name__=='__main__':
    for k in sys.argv[1:] or B_:
        o=B_[k]();pickle.dump(o,open(OUT+k+'.pkl','wb'));print(k,len(o),time.time()-t0,flush=True)
        cv2.imwrite(OUT+f'p_{k}.png',np.concatenate([view(x) for x in o[::2]],1)[...,::-1])
