import sys,time;sys.path[:0]=['/home/claude/px/vid/eyelidwire','/home/claude/px']
from film import *
import numpy as np
a=[]
for t in np.arange(.05,DUR,.45):
    q=time.time();frame(t);q=time.time()-q;frame(t+.033);a.append((round(t,1),round(time.time(),1),round(q*1000)))
print([x for _,_,x in a])
