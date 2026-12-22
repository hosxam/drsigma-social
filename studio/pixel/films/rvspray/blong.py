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
o['skin']=pk(sprite([('skinm','.','skin','skin')],aon=1,**L));print('skin',time.time()-t0,flush=True)
o['bone']=pk(sprite([('legb','.','bone','bone',lambda v:fit(v,'VH_M')),('pelvis','(?i)compact|sacrum|coccyx','bone','bone'),('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=8,aol=.04,**L));print('bone',time.time()-t0,flush=True)
o['aorta']=pk(sprite([(BV,'descending_aorta','artery','wet')],aon=6,**L))
o['vein']=[]
for k in(0,.0022,.0046,.0072):
    organ._C['lv']=wide(base,k);o['vein'].append(pk(sprite([('lv','.',VEN,'wet',lambda v:fit(v,''))],aon=8,**L)));print('v',time.time()-t0,flush=True)
bv=[(n,m) for n,m in _bv if re.search(V1,n)];o['ivc']=[]
for k in(-.0048,-.0025,0,.0022):organ._C['iv']=wide(bv,k);o['ivc'].append(pk(sprite([('iv','.',VEN,'wet')],aon=8,**L)))
o['lung']=pk(sprite([('lung','(?i)segment','lung','lung')],aon=8,**L));o['heart']=[]
for i in range(6):
    a,m,z=heartim(i/6,0,L,s=0,pin=0,aon=5);ys,xs=np.nonzero(m);s_=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o['heart'].append((ys.min(),xs.min(),a[s_],m[s_]))
o['paths']=dict(FEM=fit(FEM),PT1=fit(PT1),PT2=fit(PT2),SAP=fit(SAP));pickle.dump(o,open(D+'long.pkl','wb'));print('done',time.time()-t0)
R=[]
for k,u in((0,2),(3,0)):
    a=np.full((1300,460,3),(13,17,40),np.uint8);a[o['skin']['m']]=(40,60,110)
    for d in(o['bone'],o['ivc'][u],o['vein'][k]):a[d['m']]=d['im'][d['m']]
    R.append(a)
cv2.imwrite('/tmp/rv/long.png',np.concatenate(R,1)[...,::-1])
