import pickle,sys,numpy as np,cv2
def walk(o,p,out,d=0):
    if isinstance(o,np.ndarray):
        out.append((p,o))
    elif isinstance(o,dict) and d<4:
        for k,v in o.items(): walk(v,p+'/'+str(k),out,d+1)
    elif isinstance(o,(list,tuple)) and d<4:
        for i,v in enumerate(o[:3]): walk(v,p+f'[{i}/{len(o)}]',out,d+1)
for f in sys.argv[1:]:
    out=[];walk(pickle.load(open(f,'rb')),'',out)
    print('##',f);
    for p,o in out: print('  ',p,o.shape,o.dtype)
