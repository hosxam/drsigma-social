import sys;sys.path.insert(0,'/home/claude/px/vid/stone')
from bakeit import *
g,_=place(dict(RG));V=SKN.vertices;F=np.array([[.135,.29,0],[0,.24,.10],[0,.5,.1],[0,.1,.1]])
a=g(V,'h_skinc')
for q in F:
    i=np.argmin(((V-q)**2).sum(1));print(q,V[i],a[i],g(V[i:i+1],'h_skinc'),g(q[None],'h_skinc'))
