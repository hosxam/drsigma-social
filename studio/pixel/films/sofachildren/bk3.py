"""his head from the side: glass skull line, cortex, brainstem with the dark band (substantia nigra). ventricle pieces left out"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
ME='/home/claude/px/vid/sofachildren/'
CX=hx('2a0c2a 48183e 6c2850 8e3c5e b0566e cc7480 e29896 f2bcae fcdcc8 fff2e2');ST=hx('241a10 483420 6e5232 947248 b8945e d4b27c e8cea0 f4e4c4 fcf4e2 ffffff');CB=hx('1c1436 34225a 503680 6e50a2 8e70be ac92d4 c8b4e6 e0d2f2 f2eafa ffffff');NG=hx('020104 08050a 100a10 1a1218 281c20 3a2a2a 54403a')
CTX='gyrus|gyri|lobule|cuneus|pole|operculum|insul|planum|orbital|rectus|cingul';STM='pons|medulla_obl|peduncle|midbrain_teg|collic|olive|pyramidal';CBL='hemisphere_of_cereb|vermis'
KW=dict(w=300,h=520,ext=520/1330,cen=(0,.775,-.002),yaw=68,pitch=6)
K2=dict(w=300,h=520,ext=520/4600,cen=(0,.800,-.018),yaw=52,pitch=10)
def sp(rx,pal,st='smooth',f='hra/brain',aon=14,**k):
    q=dict(KW);q.update(k);f=f.split('/')[-1];d=sprite([(f,rx,pal,st)],aon=aon,aol=.012,edge=.002,**q);return d
o={}
for k,rx,p,st in(('ctx',CTX,CX,'brain'),('cbl',CBL,CB,'brain'),('stem',STM,ST,'smooth'),('nig','substantia_nigra',NG,'smooth')):
    d=sp(rx,p,st);o[k]=dict(im=d['im'],m=d['m']);print(k,d['m'].sum(),flush=True)
for k,rx,p in(('stem2',STM,ST),('nig2','substantia_nigra',NG),('cbl2',CBL,CB)):
    d=sp(rx,p,'brain' if k=='cbl2' else 'smooth',**K2);o[k]=dict(im=d['im'],m=d['m']);print(k,d['m'].sum(),np.array(np.nonzero(d['m'])).mean(1))
d=sprite([('skinm','.',CX,'smooth')],aon=2,**KW);o['head']=dict(im=d['im'],m=d['m'],n=np.abs(d['N'][...,2]) if 'N' in d else None);print([k for k in d])
pickle.dump(o,open(ME+'a/brain.pkl','wb'),4)
J=[]
for L in(('stem','nig','cbl','ctx'),('stem','nig'),('cbl2','stem2','nig2')):
    j=np.full((520,300,3),(10,40,44),np.uint8)
    if L[0]=='stem':j[o['head']['m']]=(20,70,74)
    for k in L:j[o[k]['m']]=o[k]['im'][o[k]['m']]
    J.append(j)
cv2.imwrite(ME+'t/brain.png',np.concatenate(J,1)[...,::-1])
