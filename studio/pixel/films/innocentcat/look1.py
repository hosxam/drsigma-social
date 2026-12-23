import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from r3 import *
f=pickle.load(open('/home/claude/px/vid/twodates/a/fet.pkl','rb'))
print([x[1] for x in f['big'][:2]],f['SZ'])
g=[f['big'][0][0],f['big'][4][0],f['row'][4][0][0] if f['row'][4][0][0].ndim==3 else f['big'][1][0],f['late'][0][0]]
for x in f['row'][0][0]:print(getattr(x,'shape',x))
A=[]
for n in('brain_side','brain_front','eye'):
    d=pickle.load(open(f'/home/claude/px/assets/{n}.pkl','rb'));print(n,d['im'].shape,d.keys(),len(d['names']),d['names'][:6]);A.append(rgba(d['im'],d['m']))
w=pickle.load(open('/home/claude/px/vid/latedip/a/womb.pkl','rb'))['far2'];A.append(rgba(*w['f']['im'][0]))
show(g,D+'t/l1.png',k=1.2);show(A,D+'t/l2.png',k=1.2)
