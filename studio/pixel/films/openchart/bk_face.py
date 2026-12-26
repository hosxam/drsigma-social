"""her face close: marigold scarf, white coat; jaw 0..1"""
import sys;sys.path.insert(0,'/home/claude/px/vid/openchart')
from geope import *
import geope,time
T='test' in sys.argv;t0=time.time();BR='/home/claude/px/vid/openchart/'
ex=open('/home/claude/px/vid/turnedpage/bake_face.py').read();exec(ex[ex.index('def jaw('):ex.index("if __name__")])
def tone(p,m):return np.clip(p.astype(float)*np.array(m),0,255).astype(np.uint8)
HJ='3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2';CO='3a4460 5a6480 7a84a0 98a0b8 b6bccc d0d4de e2e5ec f0f2f6 fafbfd ffffff ffffff';TU='0a0e30 141a4c 20286a 303a86 4450a2 5e6abc 7c88d0 9ca6e0 bcc4ee dce0f8 ffffff'
def face(q):
    geope.TUc=hx(TU);sk=tone(P_['skin'],(1.,.98,.96));return fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hx(HJ),'x'),(D+'tunic.glb','.',hx(CO),'skin',lambda v:drape(v))],300,520,ext=.36,cen=(-.004,.690,0),yaw=12,pitch=0,aon=4 if T else 18,deform=lambda v,n:hijab(jaw(v,q,n),n)))
import facepe as FP
o=[]
for q in((0,.6) if T else (0,.35,.7,1.)):d=face(q);o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(q,round(time.time()-t0,1),flush=True)
pickle.dump(o,open(D+'face%s.pkl'%('_t' if T else ''),'wb'),4)
L=[FP.paint(f['im'],f['P'],f['face'],o=1.,smile=s,worry=wr) for f,s,wr in((o[0],0,1.),(o[1],.4,0))];cv2.imwrite(BR+'t/face.png',np.concatenate(L,1)[...,::-1])
