"""real liver (HRA mesh), front view, turning a little: healthy and dying copies of the same pixels"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
OUT='/home/claude/px/vid/silentshield/a/'
SICK=hx('0c0810 1a141e 2c2430 423846 5a4e5c 726572 8c7f88 a69a9e c0b6b6 dcd4d0 ffffff');LV=hx('260a0e 4a1218 6c1e20 8a302a a44434 b85640 ca6e50 dc8c6c eab092 f8dac4 ffffff')
rx='capsule|round|falci|caudate|porta|venosum'
v=np.concatenate([np.asarray(m.vertices) for n,m in O_(1)]) if 0 else np.concatenate([np.asarray(m.vertices) for n,m in load('hra/liver.glb') if re.search(rx,n)]);print(v.min(0),v.max(0));c=(v.min(0)+v.max(0))/2
o=[]
for y in ([0] if len(sys.argv)>1 else np.linspace(-13,13,7)):
    q=[sprite([('liver',rx,p,'lobe')],w=300,h=520,ext=.40,cen=tuple(c),yaw=y,pitch=6,aon=18,gain=.84) for p in(LV,SICK)];o.append(dict(im=q[0]['im'],sick=q[1]['im'],m=q[0]['m'],n=(vn(q[0]['P'],26,4)+.5*vn(q[0]['P'],60,5)).astype(np.float32)));print(y,flush=True)
if len(sys.argv)==1:pickle.dump(o,open(OUT+'liv.pkl','wb'))
cv2.imwrite('/home/claude/px/vid/silentshield/ref/lv.png',np.concatenate([o[0]['im'],o[0]['sick'],o[-1]['im']],1)[...,::-1])
