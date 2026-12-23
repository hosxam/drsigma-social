import pickle,numpy as np,cv2,sys
def desc(o,d=0,k=''):
    p='  '*d+str(k)+': '
    if isinstance(o,np.ndarray):print(p,o.shape,o.dtype)
    elif isinstance(o,dict):
        print(p,'dict',len(o))
        if d<3:[desc(v,d+1,q) for q,v in list(o.items())[:14]]
    elif isinstance(o,(list,tuple)):
        print(p,type(o).__name__,len(o))
        if d<3 and len(o):[desc(v,d+1,i) for i,v in enumerate(o[:3])]
    else:print(p,repr(o)[:80])
for f in sys.argv[1:]:
    print('=====',f);desc(pickle.load(open(f,'rb')))
