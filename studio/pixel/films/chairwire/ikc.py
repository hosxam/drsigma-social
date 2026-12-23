import body as B
from room import *
from scipy.optimize import minimize
v=np.asarray(RAW['h_skinc'].vertices,float);ej=np.array([.295,.31,-.03]);ax=np.array([.11,-.24,0]);ax/=np.linalg.norm(ax)
k=(v[:,0]>.2)&(v[:,1]<.35);w=v[k];u=(w-ej)@ax;um=u.max()
h=0
for q in np.arange(0,um,.02):
    z=w[np.abs(u-q)<.01];c=z.mean(0);r=z-c;r=r-np.outer(r@ax,ax);s=np.linalg.svd(r,full_matrices=False);print(round(q,3),len(z),(s[1]/np.sqrt(len(z))).round(4),s[2][1].round(2))
tip=w[u>um-.03].mean(0);pm=w[(u>um-.13)&(u<um-.08)];pc=pm.mean(0);print('um',um,'thin',np.linalg.svd(pm-pc)[2][2],'thumbside z?')
