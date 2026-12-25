from ice import *
h=fist();c=np.array([.78,1.15,.34]);T=lambda v:v*np.array([1,1,1])+c
o=[]
for yw in(30,60,-30,-60,0):
    cam=camera(yw,4,105,(.6,.9,.3));o.append(grab(render([(h,None,SKC,'skin','skin')]+iparts(T,R=.50,L=2.7),cam,aon=8,aol=.5,edge=.05)))
sheetim(o,HERE+'t/ice.png',k=1.)
