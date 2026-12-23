import sys;sys.path.insert(0,'/home/claude/px/vid/mutedbleed')
import time;t0=time.time()
from world import *
print('load',time.time()-t0)
want=sys.argv[1:]
F=dict(k0=lambda:kitchen(.0,.0),k1=lambda:kitchen(.2,.2),k2=lambda:kitchen(.42,.42,.1,1.,0.,star=.9,pain=1),k3=lambda:kitchen(1.,None,water=1),sis=lambda:kitchen(1.,None,smile=1.,worry=0,sis=True,hand=False),palm=lambda:palm(.5,.5),face=lambda:bigface(1,NIGHT,.4,1,0,pain=.8),
tilt=lambda:tilt(.5,0,1,1),tilt2=lambda:tilt(.5,.3),film=lambda:film_(BASE,.08,1.),mid=lambda:film_(MID,.02,1.),sac=lambda:sac(1.,.3,.008),sac0=lambda:sac(1.,-.1),tyre=lambda:tyre(1,1),
lay=lambda:layers(1,.4,1.),lay2=lambda:layers(1,1.,.1,1.),amp=lambda:amp(1,.9),amp0=lambda:amp(1,.05),cur=lambda:curves(1,.9,.6),cliff=lambda:cliff(1,.8),tub=lambda:tubes(1,1,1),ct=lambda:ctring(1,.6),ct2=lambda:ctslice(1,1,1))
I=[]
for k in(want or F):
    t0=time.time();r=F[k]();r=r[0] if isinstance(r,tuple) else r;print(k,round((time.time()-t0)*1000),end=' ');I.append(r)
n=6
while len(I)%n:I.append(I[0]*0)
for i in range(0,len(I),n):cv2.imwrite(f'/home/claude/px/vid/mutedbleed/v/w{i//n}.png',np.concatenate(I[i:i+n],1)[...,::-1])
