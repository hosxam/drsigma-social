"""real pelvis, turned from the front until we look down through the ring"""
from geo import *
import r3
sys.path.insert(0,'/home/claude/px/mesh');from organ import sprite
def wd(v,n):v=v.copy();x,y,z=v.T;v[:,0]=x*(1.08+.55*np.clip((.075-y),0,.1)*(z>-.08));return v
F=[]
for i in range(14):
    q=i/13;q=q*q*(3-2*q);d=sprite([('pelvis','compact|sacrum|coccyx','bone','bone')],300,300,ext=.335,cen=(.004,.070,-.022),yaw=-26+30*q,pitch=2+50*q,aon=20,deform=wd);m=d['m'];h=(~m).astype(np.uint8);n,l,st,ce=cv2.connectedComponentsWithStats(h,connectivity=4)
    best=0;bi=-1
    for j in range(1,n):
        x,y,w_,h_,a=st[j]
        if x>0 and y>0 and x+w_<300 and y+h_<300 and abs(ce[j][0]-150)<45 and a>best:best,bi=a,j
    F.append((d['im'],m,(l==bi) if bi>0 else m*0>0));print(i,best)
pickle.dump(dict(fr=F),open(AD+'pel.pkl','wb'));L=[]
for a,m,r in F[::3]+[F[-1]]:q=a.copy();q[~m]=(20,30,70);q[r]=(110,220,220);L.append(q)
r3.show(L,D+'tmp/p.png',k=1,cols=3)
