from stw import *
from scipy.optimize import minimize
import json
v=np.asarray(O._C['h_skinc'][0][1].vertices);k=isarm(v)&(v[:,0]>0)&(v[:,1]<.09);q=v[k];c=q.mean(0);tip=q[np.argsort(q[:,1])[:20]].mean(0);f=(tip-c)/np.linalg.norm(tip-c)
# palm on the rail. resting palm faces the thigh (-x side); back of hand = +x
P=lift(0.);tx=SX+.02;tgt=np.array([tx,RAILY(tx)+.035,RZ]);Q=np.array([c,c+np.array([.03,0,0]),c+f*.08])
def e(a):
    p=dict(P);p['shL'],p['elL'],p['twL']=a[:3],a[3:6],a[6];o=poser(p)(Q,'h_skinc');u=(o[2]-o[0])/.08;return 80*((o[0]-tgt)**2).sum()+.12*((u-np.array([.93,-.25,0]))**2).sum()+3e-5*(max(0,abs(a[1])-30)**2+max(0,abs(a[4])-30)**2+max(0,a[3]+5)**2+max(0,abs(a[5])-35)**2+max(0,abs(a[6])-90)**2)+1e-6*(np.array(a)**2).sum()
b=None
for d in range(5):
    r=np.random.default_rng(d);m=minimize(e,np.array([-20,0,-10,-50,0,0,60])+r.normal(0,12,7)*(d>0),method='Powell',options=dict(maxiter=6000,xtol=1e-3,ftol=1e-7));b=m if b is None or m.fun<b.fun else b
a=b.x;p=dict(P);p['shL'],p['elL'],p['twL']=a[:3],a[3:6],a[6];print(b.fun,poser(p)(Q,'h_skinc'),tgt,a.round(1));json.dump(dict(shL=list(a[:3]),elL=list(a[3:6]),twL=float(a[6])),open(HERE+'a/arm.json','w'))
