from girl import *
t=time.time()
c=fcam(STP,980,-4,3,(0,-.075,0));a=gshot(STP,c,lid=OP,aon=5);print(time.time()-t)
c=fcam(STP,2600,-3,2,(0,-.055,0));b=gshot(STP,c,lid=OP,aon=5);print(time.time()-t)
PD=dict(STP,rroot=(0,150,0),shR=(-95,0,20),elR=(-25,0,0))
ex,tip=crayon(PD);print(tip)
c=camera(0,4,560,(0,.26,0));e=gshot(PD,c,lid=OP,aon=5,extra=ex)
P2=dict(STP,rroot=(0,10,0),shR=(-60,0,20),elR=(-70,0,0));ex,tip=crayon(P2);f=gshot(P2,c,lid=OP,aon=5,extra=ex)
show_([a,b,e,f],'t1');print(time.time()-t)
