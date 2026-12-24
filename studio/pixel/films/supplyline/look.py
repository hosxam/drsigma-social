from womb import *
import time;t=time.time();b=bgr();w=womb(low=False);print({k:getattr(v,'shape',v) for k,v in w.items()},time.time()-t)
T=[]
for rz,ox,oy in((12,146,196),(8,152,226)):
    F=fetus(0,0,50,ox,oy,rz=rz);print(F['navel'],time.time()-t)
    a=b.copy();lay(a,w['back']);k=F['m']&w['ins'];a[k]=F['im'][k];lay(a,w['pl']);lay(a,w['wall']);T.append(a)
show(T,D+'t/w.png',k=1.5)
