from room import *
from scipy.optimize import minimize
v=np.asarray(RAW['h_skinc'].vertices,float);ej=np.array([-.295,.31,-.03]);ax=np.array([-.11,-.24,0]);ax/=np.linalg.norm(ax)
k=(v[:,0]<-.2)&(v[:,1]<.35);w=v[k];u=(w-ej)@ax;print('u',u.min(),u.max())
um=u.max();tip=w[u>um-.03].mean(0);palm=w[(u>um-.13)&(u<um-.08)];wr=w[(u>um-.21)&(u<um-.18)].mean(0);pc=palm.mean(0);_,s,vt=np.linalg.svd(palm-pc);thin=vt[2];print(wr,pc,tip,s,vt)
thin=thin*np.sign(thin@np.array([-1,0,.3]))      # back of the hand looks outwards
def solve(tgt,fd,tw0=60):
    tgt=np.array(tgt);fd=np.array(fd,float);fd/=np.linalg.norm(fd)
    def ev(q):
        f=poser(dict(shR=(q[0],0,q[1]),elR=(q[2],q[3],q[4]),twR=q[5]));return f(np.array([wr,tip,pc,pc+thin*.03]),'h_skinc')
    def L(q):
        a=ev(q);d=a[1]-a[0];d/=np.linalg.norm(d);n=(a[3]-a[2]);n/=np.linalg.norm(n)+1e-9;return ((a[2]-tgt)**2).sum()*60+.03*(1-d@fd)+.03*(1-n@np.array([0,0,1]))+2e-6*(q[1]**2+q[4]**2+q[0]**2)+1e-6*q[5]**2
    b=min((minimize(L,x+(t,),method='Nelder-Mead',options=dict(maxiter=6000,xatol=.01,fatol=1e-9)) for x in((-20,10,-100,60,0),(0,-20,-120,90,0),(-30,-15,-95,90,0)) for t in(-80,0,80)),key=lambda r:r.fun);print(tgt,b.fun,b.x.round(1).tolist(),ev(b.x).round(3).tolist());return b.x
if __name__=='__main__':
    solve((-.0,.46,.150),(.9,.42,0));solve((.02,.42,.150),(.95,.25,0))
