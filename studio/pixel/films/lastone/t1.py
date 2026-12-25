from world import *
import time
r=np.random.default_rng(3);S=[]
for j in range(13):
    z=-1.7+j*.235
    for i in range(-7,8):
        x=i*.20+(.10 if j%2 else 0)+r.normal(0,.018)
        if (x/1.36)**2+(z/1.92)**2<.90:S.append((x,z+r.normal(0,.02)))
print(len(S));G=[germ(x,z,h=.42+.04*math.sin(i*7),ph=i*1.3,bend=.03*math.sin(i*3.1),lean=9*abs(math.sin(i*2.3)),dirn=i*77,br=.05*math.sin(i*5),kind=int(i==20)) for i,(x,z) in enumerate(S)]
o=[];t=time.time()
for c in((0,.55,1.95,0,-22,250),(0,.10,1.9,0,-6,250),(.5,-.1,.2,20,-10,300),(0,.9,1.2,0,-50,230)):o.append(draw(c,G)[0]);print(time.time()-t)
o.append(draw((0,.10,1.9,0,-2,230),[])[0]);cv2.imwrite(HERE+'t/w.png',cv2.resize(np.hstack(o),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
