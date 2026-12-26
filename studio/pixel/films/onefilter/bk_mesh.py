"""rib cage fitted round the real lungs, real spleen (tucked behind the left ribs), liver, left kidney -> plain arrays"""
import sys,pickle;sys.path.insert(0,'/home/claude/px/vid/elbowspleen')
from anat import *
o={}
def put(n,L):
    V=[];F=[];k=0
    for m in L:V.append(np.asarray(m.vertices,float));F.append(np.asarray(m.faces)+k);k+=len(m.vertices)
    o[n]=(np.concatenate(V),np.concatenate(F))
put('bone',[m for n,m in EC_ if 'cart' not in n and 'disc' not in n and '-' not in n]);put('cart',[m for n,m in EC_ if ('cart' in n or 'disc' in n) and '-' not in n])
put('spleen',[m for _,m in O._load('spleen')]);o['spleen']=(spd(0.)(o['spleen'][0]),o['spleen'][1]);put('liver',[m for _,m in O._load('liver')])
pickle.dump(o,open('/home/claude/px/vid/onefilter/a/mesh.pkl','wb'));print({k:(v[0].shape,v[0].min(0).round(3),v[0].max(0).round(3)) for k,v in o.items()})
