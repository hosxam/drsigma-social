import pickle,sys,numpy as np,cv2,glob
def d(o,p='',n=0):
    if isinstance(o,np.ndarray):print(p,o.shape,o.dtype)
    elif isinstance(o,dict) and n<3:[d(v,p+'.'+str(k),n+1) for k,v in o.items()]
    elif isinstance(o,(list,tuple)) and n<3:print(p,type(o).__name__,len(o));[d(v,p+'[%d]'%i,n+1) for i,v in enumerate(o[:2])]
    else:print(p,type(o).__name__,str(o)[:60])
for f in sys.argv[1:]:print('##',f);d(pickle.load(open('/home/claude/px/vid/'+f+'.pkl','rb')))
