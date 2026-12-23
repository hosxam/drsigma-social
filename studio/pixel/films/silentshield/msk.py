from car import *
o=[];st=[SING(i) for i in range(8)]+[(dict(SITC),dict(lid=-.33,jaw=0.,smile=.75,gaze=(0,.03),red=.45))]
for P,f in st:o.append(render(kidc(P,**f)+harness(P),CW,aon=1)['m']);
dump('msk',o)
