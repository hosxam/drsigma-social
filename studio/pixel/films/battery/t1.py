from rend import *
import time;t=time.time()
o=[battery(R,150) for R in(rx(-20),rx(-55)@rz(20),ry(60),rx(180-25),ry(90),rx(-75)@ry(20))];print((time.time()-t)/6)
show(o,'/tmp/bt/b.png');show([battery(rx(-55)@rz(20),44),battery(ry(50),44),battery(rx(-20),30)],'/tmp/bt/b2.png',k=6)
