import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import pickle,time
OUT='/home/claude/px/vid/glaucoma/';t=time.time()
HR=hx('08060a 0c090d 120e14 18131a 201a22 2a232c 362e38 463c48 584c5a 6e6070 8a7c8c');HJ=hx('0c1a2c 122840 1a3854 244c6c 306284 40789a 5690b0 74a8c4 98c2d6 c0dce8 e6f4fa')
BLK=hx('020204 030306 040408 05050a 06060c 08080e 0a0a12 0c0c16 10101c 1a1a28 5a6a8a')
IRB=hx('1a0a06 341408 5a280e 7e3e16 a05a22 c07c34 dca04c f0c470 fce4a0 fff6d4 ffffff')
SR=hx('4a1018 7a1e28 a83440 c8525a de7a7c eca0a0 f6c4c0 fce0dc fff2ee ffffff ffffff')
P=[('eye','VH_M_iris_L$',IRB,'smooth'),('eye','VH_M_pupil_L$',BLK,'x'),('eye','optic_nerve.*L$','nerve','smooth')]
C0=(.0364,.8103,.0835)
def cut(d):return {k:d[k] for k in('im','m','pid','names')}
fr=[]
for i in range(11):
    y=-90*i/10;a=sprite([('eye','VH_M_sclera_L$','sclera','smooth')]+P,cen=C0,ext=.0285,yaw=y,pitch=0,w=290,h=290,aol=.006);b=sprite([('eye','VH_M_cornea_L$','cart','cartilage')],cen=C0,ext=.0285,yaw=y,pitch=0,w=290,h=290,aol=.006);fr.append((cut(a),cut(b)));print(i,round(time.time()-t,1),flush=True)
red=[cut(sprite([('eye','VH_M_sclera_L$',SR,'smooth')]+P,cen=C0,ext=.030,yaw=78,pitch=0,w=110,h=110,aol=.006)),cut(sprite([('eye','VH_M_cornea_L$','cart','cartilage')],cen=C0,ext=.030,yaw=78,pitch=0,w=110,h=110,aol=.006))]
WOMAN=[('skinf','.','skin','skin'),('hijab','.',HJ,'smooth'),('browf','.',HR,'x')]
hd=sprite(WOMAN,cen=(0,.765,-.03),ext=.285,yaw=10,pitch=6,w=300,h=360,aol=.03);HP=hd['pix'](np.array([[.032,.79,.06],[-.032,.79,.06],[0,.735,.07]]));print(np.array(HP));hd=cut(hd)
pickle.dump(dict(globe=fr,red=red,head=hd),open(OUT+'b3d.pkl','wb'))
a=[]
for i in(0,3,6,10):
    x,y=fr[i];q=x['im'].copy();q[~x['m']]=(13,17,25);k=y['m'];q[k]=(q[k]*.7+y['im'][k]*.3).astype(np.uint8);a.append(np.pad(q,((0,70),(0,0),(0,0))))
q=hd['im'].copy();q[~hd['m']]=(13,17,25);a.append(q);q=red[0]['im'].copy();k=red[1]['m'];q[k]=(q[k]*.7+red[1]['im'][k]*.3).astype(np.uint8);a.append(np.pad(q,((0,250),(0,0),(0,0))))
cv2.imwrite('/tmp/gl/g.png',np.concatenate(a,1)[...,::-1])
