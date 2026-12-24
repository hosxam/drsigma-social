"""real eyeball mesh (HRA), cut in half from the side"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,trimesh,cv2,pickle
A='/home/claude/px/vid/thirstyfield/a/';O._load('eye');L=dict(O._C['eye'])
for k,m in L.items():
    if any(q in k for q in('sclera','retina_L','macula','disc','cornea_L','lens_L','iris','vitreous')):print(k,np.round(m.bounds*1000,1).tolist(),len(m.faces))
V=np.concatenate([m.vertices for k,m in L.items() if 'sclera' in k]);c=(V.min(0)+V.max(0))/2;print(c)
def half(m,keep=0.):f=m.vertices[m.faces].mean(1);return trimesh.Trimesh(m.vertices,m.faces[f[:,0]<c[0]+keep],process=False)
FL_=hx('3a100a 6a2410 9a4018 c8602a e88a40 f8b464 ffd890 fff0c4')
K=[('sclera','sclera','bone',1),('optic_choroid','artery','x',1),('retina_L',FL_,'x',1),('ora','nerve','x',1),('ciliary_body','uterus','x',1),('ciliary_proc','uterus','x',1),('iris','iris','x',1),('lens_L','cart','x',0),('optic_disc','nerve','x',0),('macula','colon','x',0),('fovea','inflamed','x',0),('cornea_L','cart','cartilage',1)]
lay=[]
for i,(rx,p,st,h) in enumerate(K):
    ms=[(k,m) for k,m in L.items() if rx in k]
    if h:ms=[(k,half(m)) for k,m in ms]
    O._C['b%d'%i]=ms;lay.append(('b%d'%i,'.',p,st))
o=[]
for yw in(-90,-74,-58):
    d=sprite(lay,w=300,h=300,ext=.030,cen=c,yaw=yw,pitch=6,aon=20,aol=.004,edge=.004);o.append(d)
os.chdir('/home/claude/px/mesh');im=[]
for d in o:a=d['im'].copy();a[~d['m']]=20;im.append(a)
pickle.dump([{k:d[k] for k in('im','m','view')} for d in o],open(A+'ball.pkl','wb'));cv2.imwrite(A+'ball.png',cv2.resize(np.concatenate(im,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
