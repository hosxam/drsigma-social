from earb import *
import geo
o=[]
for k in(-1,0,1):
    d=render(parts_ear(k,0,(np.zeros((3,3)),np.array([[0,1,2]])))[1:],ECAM,CW_,CH_,aon=4,aol=.16,edge=.012);o.append((d['im'][30:330,130:430],d['m'][30:330,130:430]))
geo.show(o,HERE+'t/dr.png',2)
