from fw import *
from scipy.optimize import minimize
P=SLUMP(neck=14);F=sit(FCH,FAZ,waist=28,neck=4,dz=.08);v=np.asarray(O._C['h_skinc'][0][1].vertices)
k=isarm(v)&(v[:,0]>0)&(v[:,1]<.09);cl_=v[k].mean(0);k=isarm(v)&(v[:,0]<0)&(v[:,1]<.09);c=v[k].mean(0);Q=np.array([c+[0,0,.03],c+[0,0,.06]])
fa=np.array([cl_])                        # his left forearm
T=poser(P)(fa,'h_skinc')[0]+np.array([.045,.05,.0])
def f(a):
    q=dict(F);q['shR']=a[:3];q['elR']=a[3:6];q['twR']=a[6];return poser(q)(Q,'h_skinc')
def e(a):
    o=f(a);return 200*((o[0]-T)**2).sum()+.25*(((o[1]-o[0])/.03-np.array([0,-1,0]))**2).sum()+3e-5*(max(0,abs(a[1])-25)**2+max(0,abs(a[4])-45)**2+max(0,a[3]+5)**2+max(0,-95-a[0])**2+max(0,abs(a[5])-60)**2+max(0,abs(a[6]-60)-110)**2)
b=min((minimize(e,np.array([-50,0,0,-20,0,0,60])+np.random.default_rng(d).normal(0,16,7)*(d>0),method='Powell',options=dict(maxiter=4000,xtol=1e-3,ftol=1e-7)) for d in range(6)),key=lambda m:m.fun);a=b.x;print(b.fun,f(a)[0]-T,a.round(1))
open('/home/claude/px/vid/fadedroom/handp.py','w').write(f"HAND=dict(shR={a[:3].round(1).tolist()},elR={a[3:6].round(1).tolist()},twR={round(float(a[6]),1)})\n")
