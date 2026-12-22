import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
import anat as A
from anat import *
def lay():
    q=[x for x in (O._C.get('kitU') or [])];L=layers(0.);O._C['kitU']=[x for x in O._C['kitU'] if x[0] not in('ovR','lgR')];return L
o={}
for n,V in dict(med=dict(cen=[-.016,.073,-.03],ext=.150*520/300),wide=dict(cen=[.005,.066,-.03],ext=.335*520/300)).items():
    b=sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],300,520,aon=14,**V,yaw=0,pitch=0);d=sprite(lay(),300,520,aon=16,**V,yaw=0,pitch=0);px=lambda q:[float(x) for x in d['pix'](np.array(q))]
    o[n]=dict(b=(b['im'],b['m']),d=(d['im'],d['m']),ov=px([.005-.0555,.0705,-.026]),lg=px([.005-.018,.078,-.03]),side=px([-.115,.125,-.05]));print(n,o[n]['ov'],o[n]['lg'],o[n]['side'],flush=True)
pickle.dump(o,open('/home/claude/px/vid/lampcord/a/anat.pkl','wb'))
