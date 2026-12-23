import sys;sys.path.insert(0,'/home/claude/px/vid/quietsmile')
import baby as B,numpy as np,cv2,time
t=time.time()
B.PAL[B.SUIT]=B.hx('0c1440 16246a 223a96 3354be 4c74da 74a0ee a8c8f8 dcecff');B.PAL[B.TRIM]=B.hx('6a5a20 a89040 e0c860 fbe890 fff6c8 ffffff')
o=[]
for sm,j in((0,0),(.5,.0),(1,.30),(1,.5)):
    B.SMILE=sm;B.JAW=j;d=B.shade(B.scene(0,.03*sm,0,.2,1.,3,0,0),122,(0,6.75),aon=8);im=B.color(d['pid'],d['v']/255.,B.PAL);im[d['pid']==255]=(240,170,150);o.append(im);print(time.time()-t)
cv2.imwrite('/home/claude/px/vid/quietsmile/t/b.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
