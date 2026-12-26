import pickle,numpy as np,cv2,sys
V='/home/claude/px/vid/'
L=lambda f:pickle.load(open(V+f,'rb'))
def th(d,h=420):
    if isinstance(d,dict):a=d['im'].copy();a[~d['m']]=(40,60,50) if 'm' in d else 0
    else:a=d
    s=h/a.shape[0];return cv2.resize(a,(int(a.shape[1]*s),h),interpolation=cv2.INTER_AREA)
P=[]
def first(o):
    if isinstance(o,dict) and 'im' in o:return [o]
    if isinstance(o,(list,tuple)):return first(o[-1])
    if isinstance(o,dict):
        r=[]
        for v in o.values():
            if isinstance(v,(dict,list,tuple)):r+=first(v)
        return r[:3]
    return []
rows=[]
for G in [['quietmanager/a/woman.pkl','quietmanager/a/bust.pkl','quietmanager/a/neck.pkl','filter/a/node.pkl','pe/a/fulls.pkl','thinnerblood/a/her.pkl','halfsentence/a/bust.pkl','onedrop/a/her.pkl','quietstones/a/her.pkl','loanedshield/a/her.pkl'],['pe/a/long.pkl','twodates/a/her.pkl','sleeppar/a/bust.pkl','shipyard/a/bustE.pkl','emptystore/a/bustE.pkl','hiddenbump/a/bustH.pkl','burningtoes/a/her.pkl','silentchest/a/her.pkl','movedstart/a/bust.pkl','leakyroof/a/bust.pkl','thinnerblood/a/bone.pkl']]:
    r=[]
    for f in G:
        try:
            o=L(f)
            if f.startswith('pe/a/long'):I=[o[k] for k in('skin','bone','vein','aorta','lung')]
            else:I=first(o)
            print(f,type(o).__name__,list(o)[:12] if isinstance(o,dict) else len(o),[i['im'].shape for i in I])
            r+=[th(i) for i in I[:5]]
        except Exception as e:print(f,'ERR',repr(e)[:90])
    P.append(np.hstack(r))
for i,p in enumerate(P):cv2.imwrite(V+f'twoexits/t/l{i}.png',p[...,::-1]);print(p.shape)
