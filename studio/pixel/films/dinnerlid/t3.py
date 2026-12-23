import time;t0=time.time()
from scen import *
print('import',time.time()-t0)
def S(fs,n):cv2.imwrite(HERE+'ref/'+n,np.concatenate(fs,1)[...,::-1])
t0=time.time();a=[kitchen(.5,7.5,0,(1,1),smile=.5),kitchen(.5,17.8,1,(1,1),1.),kitchen(1.,19.6,1,(.5,1)),orbit(.3,1),orbit(.5,0)];print((time.time()-t0)/5);S(a,'k.png')
t0=time.time();a=[junction(1.,[(1.-.2,range(9),[])]),junction(1.,[(1.-.45,range(9),[])],flash_=1),junction(1.,[(1.-.5,(1,3,4,5),(0,2,6))],alive=ALIVE,store=.5),junction(1.,[],gone={0:.3,2:.6,6:.8},sick={0:1,2:1})];ygrec(a[3],52,250,.3);ygrec(a[3],150,255,-.3);hud_=0;print((time.time()-t0)/4);S(a,'j.png')
