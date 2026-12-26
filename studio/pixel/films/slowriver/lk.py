import sys;sys.path[:0]=['/home/claude/px/vid/slowriver','/home/claude/px']
from kit import *
import glob
for n in ('tray',):pass
def dump(p,d=0):
    o=pickle.load(open(p,'rb'));print(p)
    def f(o,d):
        if d>3:return
        if isinstance(o,dict):
            for k,v in list(o.items())[:30]:print(' '*d*2,k,type(v).__name__,getattr(v,'shape',''),len(v) if isinstance(v,(list,tuple,dict)) else '');f(v,d+1) if isinstance(v,dict) else None
        elif isinstance(o,(list,tuple)):print(' '*d*2,len(o),type(o[0]).__name__,getattr(o[0],'shape',''))
    f(o,1)
for p in sys.argv[1:]:dump(p)
