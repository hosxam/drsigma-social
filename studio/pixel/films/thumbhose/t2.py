from leaf import *
A=np.array([-.585,.808,-.03]);A/=np.linalg.norm(A)
c=np.array([.0029,.5052,.028]);v=ROOT.vertices-c;z=v@A;r=np.linalg.norm(v-z[:,None]*A,axis=1)
for a in np.arange(-.020,.004,.0015):
    k=(z>=a)&(z<a+.0015)
    if k.any():print(round(a*1000,1),k.sum(),(np.percentile(r[k],[0,15,50,85,100])*1000).round(1))
q=ROOT.vertices[z<-.0145].mean(0) if (z<-.0145).any() else 0;print(q)
m=[m for n,m in organ._load(BV) if n.endswith('ascending_aorta')][0];v=m.vertices-c;z=v@A;r=np.linalg.norm(v-z[:,None]*A,axis=1);print('aorta z',z.min(),z.max())
for a in np.arange(-.006,.035,.004):
    k=(z>=a)&(z<a+.004)
    if k.any():print(round(a*1000,1),k.sum(),(np.percentile(r[k],[0,50,100])*1000).round(1))
