from body import *
from scipy.optimize import minimize
def fit(tg,s=1,x0=(-10,0,-62,-55),pal=None):
    v=np.asarray(SKN.vertices);k=(v[:,0]*s>0)&(np.abs(v[:,0])>armb(v[:,1]))&(v[:,1]>-.10)&(v[:,1]<.03);V=v[k][::7]
    sd='L' if s>0 else 'R'
    def f(q):
        g=poser({'sh'+sd:(q[0],0,q[1]*s),'el'+sd:(q[2],q[3]*s,0)});p=g(V,'h_skinc');c=p.mean(0);n=np.abs(p[:,2]-tg[2]-.012).mean()
        return ((c-np.array(tg))**2).sum()*100+n*2+.00002*((np.array(q)-x0)**2).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=400));return r.x,r.fun
if __name__=='__main__':
    print(fit((.035,.275,.135),1));print(fit((-.030,.325,.140),-1))
