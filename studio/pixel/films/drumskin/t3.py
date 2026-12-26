from boy5 import *
V=K.V0;k=np.isin(np.arange(len(V)),np.unique(K.FB))&(V[:,1]>6.2)&(V[:,0]>0)
for t in(.70,.74,.78,.82,.88,.94,1.0):q=V[k&(V[:,0]>t)];print(t,len(q),q.min(0).round(2),q.max(0).round(2))
