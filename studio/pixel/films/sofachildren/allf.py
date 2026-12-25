import sys;sys.path[:0]=['/home/claude/px/vid/sofachildren','/home/claude/px']
import time,film as F
t=time.time();n=int(F.DUR*30)
for i in range(0,n,3):F.frame(i/30)
print('ok',n,(time.time()-t)/(n/3))
