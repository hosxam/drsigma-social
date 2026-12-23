import sys;sys.argv,A=[sys.argv[0]],sys.argv[1:]
from film import *
import film
L=[float(x) for x in A[1:]];n=(len(L)+1)//2
for i,q in enumerate((L[:n],L[n:])):
    if q:kit.sheet(frame,q,HERE+'t/%s%d.png'%(A[0],i),6)
