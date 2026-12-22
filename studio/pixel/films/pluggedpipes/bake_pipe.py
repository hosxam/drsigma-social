from pipe import *
import time
t=time.time();K=dict(scale=1.2,cy=292);L=np.linspace;o={}
def P(*a,**k):r=march(*a,**k);r.pop('f');return r
o['asth']=[P(s,0,0,**K) for s in L(0,1,11)]
o['swell']=[P(0,0,0,peel=e,**K) for e in L(.08,.4,5)]+[P(0,w,0,peel=.4,**K) for w in L(.14,1,8)]
o['plug']=[P(0,1,p,peel=.4,**K) for p in(.03,.08,.15,.25,.36,.50,.65,.82,1.)]
print(time.time()-t,flush=True)
o['clear']=[P(0,float(1-.85*u),float(max(.02,1-1.0*u)),peel=float(.4-.33*u),gap=float(1+2.2*u),**K) for u in L(.1,1,9)]
o['clear'].append(P(0,.05,0,peel=.03,**K))
D=dict(scale=.66,cy=300,W=150)
o['dA']=[P(s,0,0,**D) for s in L(0,1,8)];o['dB']=[P(0,1,1.,peel=.4,**D)]
pickle.dump(o,open(OUT+'pipe.pkl','wb'));print(time.time()-t)
