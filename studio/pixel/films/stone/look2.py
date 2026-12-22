import sys;sys.path.insert(0,'/home/claude/px/vid/stone')
from kitchen import *
t0=time.time()
def shot(P,L=KIT+MAN,cm=CK,f=warm,**k):
    g,W_=place(P);d=sprite(L,deform=g,aol=.10,aon=10,**cm);paintface(d,W_,**k);d['im']=f(d);print(time.time()-t0,flush=True);return d
A=dict(C0,lay=(-78,0,0),at=(0,.55))
B=dict(C0,waist=(4,0,0),neck=(-14,0,0),hipL=(-70,0,-8),hipR=(-40,0,8),knL=(100,0,0),knR=(70,0,0),lay=(0,0,0),at=(0,.45))
E_=dict(C0,lay=(78,0,0),at=(0,.55))
show([shot(A),shot(B),shot(E_)],'/home/claude/px/vid/stone/p2.png',k=2)
