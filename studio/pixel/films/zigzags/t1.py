import time;t0=time.time()
from world import *
print('load',time.time()-t0)
o=[]
def go(f):
    t=time.time();r=f();print(round((time.time()-t)*1000));return r
v,_=view(pov(1.),150,262,1.12);o.append(v);v=v.copy();o.append(go(lambda:aura(v,1.,120,190,70)));w,_=view(pov(2.),150,262,1.12);o.append(aura(w,2.,120,190,150))
go(lambda:pov(1.));o.append(view(go(lambda:face(.5,CAFE,.9,eye=.3,pain=.8)),150,250,1.12)[0]);e=view(eyeclose(1.),150,260,1.12)[0];o.append(e)
o.append(view(go(lambda:xhead(1,.04)),150,240,1.1)[0]);o.append(view(go(lambda:closebrain(1,.06)),150,240,1.1)[0])
for k in 'nfq':
    a=CX[k].copy();rbcs(a,30,1,1.);o.append(view(a,150,262,1.1)[0])
o.append(view(go(lambda:stack(1.,0,None)),150,262,1.1)[0]);o.append(view(stack(1.,0,0,.5),150,262,1.1)[0])
cv2.imwrite('/home/claude/px/vid/zigzags/t/w.png',np.concatenate([np.concatenate(o[:6],1),np.concatenate(o[6:],1)],0)[...,::-1])
