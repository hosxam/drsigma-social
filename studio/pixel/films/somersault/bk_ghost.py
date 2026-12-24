import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from fet import *
p=pickle.load(open(AD+'pov.pkl','rb'))['pts'];O=[]
for i in range(17):
    (hx_,hy),(bx,by)=p[i];an=math.degrees(math.atan2(-(hy-by),hx_-bx));f=fetus(0,0,27.,(hx_+bx)/2-3,(hy+by)/2+19,rz=180+an-90);O.append(dict(im=f['im'],m=f['m'],an=an));print(i,round(an),[round(q) for q in(hx_,hy,bx,by)])
pickle.dump(O,open(AD+'ghost.pkl','wb'))
