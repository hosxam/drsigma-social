import sys;sys.path.insert(0,'/home/claude/px/vid/plumankle/lib')
from bones import *
o=pickle.load(open(A_+'bones.pkl','rb'))
for n,m in list(o['foot'].items())+[('T',TIB),('F',FIB)]:print(n,m.bounds.round(4).tolist())
for m in(TIB,FIB):
    v=m.vertices;print('lowest',v[v[:,1].argmin()])
    for y in(-.80,-.81,-.82,-.83):
        k=np.abs(v[:,1]-y)<.002
        if k.any():print(y,v[k].min(0).round(4),v[k].max(0).round(4))
