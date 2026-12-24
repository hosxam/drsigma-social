import sys;sys.path[:0]=['/home/claude/px/vid/loudfilm']
from bk_wire import *
from PIL import Image,ImageDraw,ImageFont
OUT='/home/claude/px/vid/corkedtunnel/'
src=open('/home/claude/px/vid/fourdayskin/bake2.py').read();a=src[src.index('WH=hx'):src.index("o['strong']")]
_r=render
def rv(*b,**k):d=_r(*b,**k);d['v']=(d['im']@np.array([.3,.59,.11]))/255.;return d
ns=dict(globals(),VT=lambda s:ImageFont.truetype('/home/claude/px/vt.ttf',s),ao_=14);ns['render']=rv;exec(a,ns)
CO=hx('3a0a14 621424 8c2034 b83448 d8505c ec7470 f69a88 fcc0a8 fee0d0 fff4ec ffffff')
o=dict(gel=ns['tube_'](CO,CO,('ACNE','GEL'),.062,.170),ret=ns['tube_'](CO,CO,('RETINOID',),.062,.170))
pickle.dump(o,open(OUT+'a/tube.pkl','wb'));cv2.imwrite(OUT+'t/tube.png',np.concatenate([x['im'] for x in o.values()],1)[...,::-1])
