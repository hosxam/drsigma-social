from geo import *
import json
def pr(C,q):
    d=hrt and organ.nview(C['yaw'],C['pitch']);q=(np.asarray(q,float)-np.array(C['cen']))@d.T;s=C['h']/C['ext'];return np.stack([q[...,0]*s+C['w']/2,C['h']/2-q[...,1]*s],-1)
L=dict(w=300,h=520,ext=.46,cen=(-.052,.49,-.041),yaw=52,pitch=0);G=dict(w=270,h=420,ext=.2367,cen=(.008,.4877,.03),yaw=-8,pitch=4);N=dict(w=300,h=520,ext=.40,cen=(0,.70,0),yaw=22,pitch=0)
o={}
R={i:ribc(i) for i in range(1,11)}
for i in R:o[f'rib{i}']=pr(L,R[i][0]).round(1).tolist();P,th=R[i];k_=(th>1.30)&(th<2.35);o[f'lat{i}']=pr(L,P[k_]).round(1).tolist();o[f'mal{i}']=pr(L,P[np.argmin(np.abs(th-1.68))]).round(1).tolist();o[f'cw{i}']=pr(CC,P[np.argmin(np.abs(th-1.57))]).round(1).tolist();print(i,P[np.argmin(np.abs(th-1.57))].round(3),o[f'mal{i}'],o[f'cw{i}'])
H0=np.array([[-.098,.500,.030]]);H0=LV[cKDTree(LV).query(H0)[1]]
o['hC']=[pr(CC,rlung(H0,k,.5))[0].round(1).tolist() for k in np.linspace(0,1,9)];o['hP']=[pr(CP,rlung(H0,k,.5))[0].round(1).tolist() for k in np.linspace(0,1,9)]
V=hrt.V0;ids=np.unique(hrt.F0[hrt.M0==4]);v=V[ids]
def path(f,ys):
    q=v[f(v)];return np.array([q[np.abs(q[:,1]-y)<.006].mean(0) for y in ys])
svc=path(lambda v:(v[:,0]<-.008)&(v[:,0]>-.042),np.linspace(.565,.505,8));ivc=path(lambda v:v[:,0]<-.002,np.linspace(.385,.452,8));al=hrt.V0[np.unique(hrt.F0[hrt.M0==3])];ao=np.array([al[(np.abs(al[:,1]-y)<.005)&(al[:,2]>.012)&(al[:,0]<.013)].mean(0) for y in np.linspace(.505,.560,7)])
for k,p in(('svc',svc),('ivc',ivc),('ao',ao)):o[k]=pr(G,p).round(1).tolist();o[k+'C']=pr(CC,p).round(1).tolist();print(k,o[k])
o['jugN']=[pr(N,j[::3]).round(1).tolist() for j in JC];o['mouthP']=pr(CP,[0,LY,.09]).tolist()
print(o['hC'],o['jugN'],o['mouthP']);json.dump(o,open(D_+'pts.json','w'))
