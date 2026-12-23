"""left leg see-through: real skin, pelvis, femur, tibia, fibula; the longest nerve from the low back to the big toe"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ,trimesh
D='/home/claude/px/vid/burningtoes/a/';t0=time.time();gf=gaussian_filter
def rx(a):a=np.radians(a);return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
SK=[m for _,m in organ._load('skinm')][0];sv=np.asarray(SK.vertices)
AN=np.array([.195,-.835,-.075])
ANG=float(58)
def pt(v,n=''):
    """point the left foot down so the top of the foot faces us"""
    v=np.asarray(v,float).copy();k=v[:,0]>0;y=v[:,1];w=np.clip((-.795-y)/.05,0,1);w=w*w*(3-2*w)*k
    a=np.radians(ANG)*w;q=v-AN;c,s=np.cos(a),np.sin(a);yy=q[:,1]*c-q[:,2]*s;zz=q[:,1]*s+q[:,2]*c;v[:,1]=yy+AN[1];v[:,2]=zz+AN[2];return v
if 'info' in sys.argv:
    f=sv[(sv[:,0]>0)&(sv[:,1]<-.80)];print('foot',f.min(0),f.max(0))
    for z in np.arange(-.14,.16,.02):
        q=f[np.abs(f[:,2]-z)<.008]
        if len(q):print(round(z,2),q[:,0].min().round(3),q[:,0].max().round(3),q[:,1].min().round(3),q[:,1].max().round(3))
    for n in('fibula','tibia','femur','patella'):
        for k,m in organ._load('knee'):
            if n+'_L' in k:v=np.asarray(m.vertices);print(k,v[v[:,1].argmax()].round(3),v[v[:,1].argmin()].round(3))
    for k,m in organ._load('pelvis'):
        if 'sacrum' in k:print(k,np.asarray(m.vertices).min(0).round(3),np.asarray(m.vertices).max(0).round(3))
    print([ (n,np.asarray(m.vertices).mean(0).round(3).tolist()) for n,m in organ._load('cage') if 'vert' in n][-7:]) if 'cage' in organ._C else print(list(organ._C))
    d=sprite([('skinm','.','skin','skin')],300,400,ext=.36,cen=(.20,-.85,0),yaw=0,pitch=60,aon=12)
    e=sprite([('skinm','.','skin','skin',pt)],300,400,ext=.36,cen=(.20,-.88,0),aon=12)
    show([d,e],D+'../t/foot.png',k=2)
