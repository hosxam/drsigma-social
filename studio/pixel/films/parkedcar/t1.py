from pset import *
CAM=camera(-22,11,150,(0,.10,0))
FOB=dict(shL=(-6,0,-13),elL=(-62,0,0),shR=(-58,0,14),elR=(-46,0,0),neck=(-4,0,0))
STB=dict(shL=(0,0,-13),elL=(-12,0,0),shR=(-52,0,14),elR=(-48,0,0),neck=(2,0,0))
a,Pa=woman('A',dict(root=(0,-.03,0)),);a,Pa=woman('A',dict(FOB,root=(0,-.05,0)))
b,Pb=woman('B',dict(STB,root=(0,-.09,0)))
s,Ps=woman('B',dict(root=(0,-.42,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(84,0,0),knR=(82,0,0),waist=(8,0,0),neck=(8,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0)),sit=True)
w,_=woman('A',dict(root=(0,-.05,0),rroot=(0,70,0),shL=(10,0,-13),shR=(-20,0,13),elL=(-62,0,0),elR=(-20,0,0)),.25,.9)
F=[('fskin',{})]
o=[people([q],CAM,F) for q in(a,b,s,w)];print(time.time()-t0)
showim(o,'t/t1.png')
cp=[render(car(PC['red'],0,0,0,k),camera(y,14,64,(0,-.2,0)),aon=8,aol=.5,edge=.05,pls=PLS,h=300) for k,y in((0,-28),(1,-28),(0,-100))]
showim([lit(d,None) for d in cp],'t/t2.png',2);print(time.time()-t0)
