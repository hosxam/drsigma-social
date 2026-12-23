import sys;sys.path.insert(0,'/home/claude/px/vid/burningtoes')
from gfoot import *
import json
S=json.load(open('/home/claude/px/mesh/default.mhskel'));print(list(S.keys()));b=S['bones'];J=S['joints'];n=[k for k in b if k.endswith('.L') and('toe' in k or 'foot' in k or 'leg' in k)];print(n)
L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')];V=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v'])
F=[];g=''
for l in L:
    if not l:continue
    if l[0]=='g':g=l[1]
    if l[0]=='f' and g=='body':F+=[int(q.split('/')[0])-1 for q in l[1:]]
sc=1.8/np.ptp(V[np.unique(F),1]);V=V*sc;JP=lambda j:V[J[j]].mean(0)
P={k:(JP(b[k]['head']),JP(b[k]['tail'])) for k in n}
for k in P:print(k,P[k][0].round(3),P[k][1].round(3))
pickle.dump(P,open(D_+'a/toej.pkl','wb'));print('foot',VF.min(0),VF.max(0))
R=cam((0,.55,.83),up=(0,1,0));d=O.sprite
O_=O.nview
def sh(R,**k):O.nview=lambda *a:R;return O.sprite([('foot','.',SKN,'skin')],300,400,aon=14,aol=.05,**k)
show([sh(cam((0,.62,.78),(0,1,0)),ext=.40,cen=(.17,-.85,.06)),sh(cam((-.5,.45,.75),(0,1,0)),ext=.40,cen=(.17,-.85,.06)),sh(cam((0,1,.02),(0,0,-1)),ext=.40,cen=(.17,-.85,.06))],D_+'t/foot.png',k=2)
