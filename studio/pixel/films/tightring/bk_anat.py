from anat import *
from pers import dump
import time;t=time.time();o={}
def go(k,L,kw=None):o[k]=[bake(kw,aon=11,**a) for a in L];print(k,round(time.time()-t,1),flush=True)
go('A',[dict(s=x) for x in np.linspace(0,1,10)])
go('B',[dict(s=x,size=1.3,rh=.92,neck=.36) for x in np.linspace(0,1,9)[1:]])
go('C',[dict(s=1.,size=1.3,sw=x,rh=.92-.12*x,neck=.36-.06*x,sq=x,dist=x) for x in np.linspace(0,1,8)])
go('CC',[dict(s=1.,size=1.3,sw=x,rh=.92-.12*x,neck=.36-.06*x,sq=x,dist=x) for x in np.linspace(0,1,8)],dict(ext=11.6,cen=(-.1,-3.0,0)))
go('D',[dict(s=x,size=1.3,sw=.75,rh=1.02,neck=.42,sq=.6,dist=.6) for x in np.linspace(1,0,9)])
go('E',[dict(s=1.,size=1.3,sw=1.,rh=.80,neck=.30,sq=1.,dist=1.,cut=True)],dict(cen=(-1.2,2.2,0),ext=13.5))
go('F',[dict(s=1.,size=1.3,sw=1-.65*x,rh=.80+.60*x,neck=.30+.24*x,sq=1-x,dist=1-.4*x,gap=.12+.85*x) for x in np.linspace(0,1,6)])
dump('anat',o)
