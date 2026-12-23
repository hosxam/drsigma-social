import time,sys;t=time.process_time();sys.path[:0]=['/home/claude/px/vid/honeycrust']
import film as F;print('load',time.process_time()-t,F.DUR);print(F.C)
for x in [float(a) for a in sys.argv[1:]]:
    t=time.process_time();F.frame(x);print(x,round(time.process_time()-t,3))
