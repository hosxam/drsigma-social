from boy import *
c=fcam(STP,1500,-4,2,(0,.0,0));c2=fcam(STP,880,-10,6,(0,-.05,0))
L=[grab(bshot(STP,c,aon=5)),grab(bshot(STP,c,puff=1.,frown=.6,aon=5)),grab(bshot(STP,c,puff=1.,lid=1.,aon=5)),grab(bshot(dict(STP,neck=(12,0,0)),c2,puff=.6,gaze=(0,-.25),aon=5)),grab(bshot(STP,c2,sm=1.,aon=5))]
sheetim(L,HERE+'t/b0.png');print(time.time()-t0)
