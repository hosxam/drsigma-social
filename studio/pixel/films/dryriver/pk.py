import pickle,sys,numpy as np
def d(o,k='',l=0):
    if l>3:return
    if isinstance(o,dict):
        for a,b in list(o.items())[:14]:d(b,k+'.'+str(a),l+1)
    elif isinstance(o,(list,tuple)) and len(o)and not isinstance(o[0],(int,float)):print(k,type(o).__name__,len(o));d(o[0],k+'[0]',l+1)
    elif isinstance(o,np.ndarray):print(k,o.shape,o.dtype)
    else:print(k,str(o)[:60])
for f in sys.argv[1:]:print('##',f);d(pickle.load(open(f,'rb')))
