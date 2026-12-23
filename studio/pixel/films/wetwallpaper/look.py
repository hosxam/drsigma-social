import pickle,sys,numpy as np
def desc(o,p='',d=0):
    if d>3:return
    if isinstance(o,dict):
        for k,v in list(o.items())[:30]:desc(v,p+'/'+str(k),d+1)
    elif isinstance(o,(list,tuple)):
        print(p,type(o).__name__,len(o));[desc(v,p+f'[{i}]',d+1) for i,v in enumerate(o[:2])]
    elif hasattr(o,'shape'):print(p,o.shape,o.dtype)
    else:print(p,str(o)[:60])
for f in sys.argv[1:]:print('==',f);desc(pickle.load(open(f,'rb')))
