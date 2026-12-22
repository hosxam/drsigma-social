import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/pe')
from organ import *
import pickle,organ
CL=hx('10020a 220410 3a0814 580c18 78121c 961c22 b22e2c c84a40 de7662 f0aa92 ffe4d4')
def lump():
    m=trimesh.creation.icosphere(subdivisions=6);v=np.asarray(m.vertices).copy();r=1+.11*vn(v,2.4,3)+.06*vn(v,5.5,9)+.022*vn(v,13,4);v*=r[:,None];v*=[.52,1.0,.50];y=v[:,1];v[:,0]+=.13*np.sin(y*2.6+.5);v[:,0]*=1-.18*np.clip(y,0,1);v[:,2]*=1-.18*np.clip(y,0,1);return trimesh.Trimesh(v,m.faces,process=False)
organ._C['clot']=[('clot',lump())]
o=[]
for i in range(16):
    d=sprite([('clot','.',CL,'x')],w=110,h=170,ext=2.45,cen=(0,0,0),yaw=i*22.5,pitch=8,aon=20,aol=.35);P=d['P'];im=d['im'].astype(float);k=d['m']
    n=vn(P*1.,6.,31);n2=vn(P,17.,12);st=k&(np.abs(n)<.09);im[st]=im[st]*.55+np.array([232,170,140])*.40;ro=k&(n2>.42);im[ro]=np.clip(im[ro]*1.25+[26,6,4],0,255);o.append((np.clip(im,0,255).astype(np.uint8),k))
pickle.dump(o,open('/home/claude/px/vid/pe/a/clot.pkl','wb'));show([dict(im=o[i][0],m=o[i][1]) for i in(0,3,7,11)],'/tmp/pe/clot.png',k=2)
