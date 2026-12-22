"""long male glass body, veins at several widths"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/rvspray')
from geochest import *
import organ
D='/home/claude/px/vid/rvspray/a/';t0=time.time()
src=open('/home/claude/px/vid/pe/bake_body3.py').read();i=src.index('def curve');j=src.index('def fit(v')
src=src[i:j].replace("fs=lambda v:np.stack([v[:,0]*1.0,v[:,1]*1.045-.005,v[:,2]],1)","fs=lambda v:v").replace("'skinf'","'skinm'")
exec(src)
src=open('/home/claude/px/vid/pe/bake_body3.py').read();i=src.index('def fit(v');j=src.index("if 'long' in sys.argv");exec(src[i:j].replace("(1-.34*q)","(1-.10*q)"))
def wide(L,k):
    """push every vein outward"""
    return [(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*k,m.faces,process=False)) for n,m in L]
# superficial long saphenous vein, both sides
SAP=curve([(.060,.045,.050),(.066,-.02,.052),(.070,-.12,.046),(.078,-.22,.034),(.092,-.32,.010),(.104,-.42,-.022),(.112,-.52,-.030),(.122,-.62,-.034),(.132,-.72,-.032),(.138,-.80,-.030)],90)
S_=[('sapv',tube(SAP,bul(SAP,.0042,12),bul(SAP,.0042,12),10))]
base=legv()+S_;base=base+mir(base)
L=dict(w=460,h=1300,ext=1.46,cen=(.0,-.10,0),yaw=0,pitch=0);o={}

o=pickle.load(open(D+'long.pkl','rb'))
o['bone']=pk(sprite([('legb','^(?!fibula)','bone','bone',lambda v:fit(v,'VH_M')),('pelvis','(?i)compact|sacrum|coccyx','bone','bone'),('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=8,aol=.04,**L));pickle.dump(o,open(D+'long.pkl','wb'));print('ok')
