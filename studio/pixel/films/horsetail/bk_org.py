import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
print(names('bladder'),names('colon'))
o={}
G=hx('3a2206 6a400a a06814 cc9020 ecb834 fcd860 fff0a0 fffbe0 ffffff')
import organ as O
m=trimesh.creation.icosphere(5);v=np.asarray(m.vertices).copy();y=v[:,1];w=np.where(y<0,1-.42*np.clip(-y,0,1)**1.6,1);v=np.stack([v[:,0]*.043*w,y*.038-.012*np.clip(-y-.55,0,1),v[:,2]*.036*w+.004*y],1)
def tb(P,r):
    from scipy.interpolate import CubicSpline as CS
    P=np.array(P);c=CS(np.arange(len(P)),P)(np.linspace(0,len(P)-1,40));return trimesh.util.concatenate([trimesh.creation.capsule(height=np.linalg.norm(b-a),radius=r).apply_transform(trimesh.geometry.align_vectors([0,0,1],b-a)).apply_translation(a) for a,b in zip(c,c[1:])])
n=trimesh.creation.cylinder(radius=.0085,segment=[(0,-.030,0),(0,-.056,.003)],sections=24)
O._C['zb']=[('zb',trimesh.Trimesh(v,m.faces,process=False))];O._C['zn']=[('zn',n)];O._C['zu']=[('zu',trimesh.util.concatenate([tb([(s*.060,.060,-.02),(s*.050,.034,-.026),(s*.040,.008,-.028),(s*.022,-.012,-.026)],.0032) for s in(-1,1)]))]
d=sprite([('zb','.',G,'wet'),('zn','.','uterus','wet'),('zu','.','uterus','wet')],w=260,h=260,ext=.135,cen=(0,.0,0),yaw=8,pitch=8,aon=20);o['bl']=dict(im=d['im'],m=d['m'])
d=sprite([('colon','(?i)sigmoid|rect|anal|descend','colon' if 'colon' in P_ else 'uterus','haustra')],w=260,h=260,ext=.27,cen=(.045,.075,-.02),yaw=10,pitch=6,aon=20);o['bo']=dict(im=d['im'],m=d['m'])
pickle.dump(o,open('/home/claude/px/vid/horsetail/a/org.pkl','wb'));cv2.imwrite('/home/claude/px/vid/horsetail/t/org.png',np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([40,16,40])) for x in o.values()],1)[...,::-1])
