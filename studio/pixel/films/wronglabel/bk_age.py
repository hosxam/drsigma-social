"""any age: a girl, a young man, her, an older man with a stick"""
import sys;sys.path.insert(0,'/home/claude/px/vid/wronglabel')
from bk_her import *
a=4 if 'q' in sys.argv else 12
ST2=dict(shL=(-4,0,-12),shR=(-4,0,12),elL=(-14,0,0),elR=(-14,0,0),twL=60.,twR=-60.)
GREY=hx('3a3a44 54545e 70707a 8c8c96 a8a8b0 c0c0c8 d4d4da e4e4ea f0f0f4 fafafc ffffff')
def g():
    P=dict(ST2,root=(-.70,-.345,.10),rroot=(0,14,0));return girl(P)
def m(x,ry,sh,hair,**k):
    P=dict(ST2,root=(x,0,0),rroot=(0,ry,0),sx=.88,sc=k.pop('sc',.97),**k);p=[(lambda t:(trimesh.Trimesh(q[0].vertices,np.asarray(q[0].faces)[np.asarray(q[1])[np.asarray(q[0].faces)][:,:,1].max(1)<.05],process=False),)+q[1:] if q[4]=='h_trou' else q)(0) for q in man(P,'shirt','jean',SKH,hair)];return [(q[0],q[1],sh if q[4]=='h_shirt' else GREY if (hair=='grey' and q[4] in('hair','brow')) else q[2],q[3],q[4]) for q in p],P
Q['grey']=GREY
A1,_=m(-.27,8,PC['red'],'hairp');B_=HER(dict(sc=.95,sx=.78,twL=110.,twR=-110.,**dict(ST,root=(.20,0,.02),rroot=(0,-6,0))),.0)
C1,P=m(.68,-14,PC['teal'],'grey',waist=(9,0,0),neck=(4,0,0),sc=.97);h=hpt(P,'R');cane=[(cat(cyl((h[0],-.90,h[2]+.02),(h[0],h[1]+.02,h[2]+.02),.014),cyl((h[0]-.0,h[1]+.02,h[2]-.05),(h[0],h[1]+.02,h[2]+.09),.018)),None,PC['tyre'],'gloss','cane')]
o=[];cam=camera(0,5,144,(0,-.03,0))
for L in(g(),A1,B_,C1+cane):
    d=render(L,cam,aon=a,aol=.3,edge=.02,pls=KPL);nm=d['names'];w='fskin' if 'fskin' in nm else 'skin';paint(d,o=1.,mouth=0.,brow=.1,bd=w=='skin' and False,gaze=0.,gy=0.,who=w);o.append(litp(d,(.40,.36,.32),(.62,.42,.22),(.56,.52,.62)))
sv('age',o);look(o,'age.png',1.3)
