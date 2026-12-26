"""kidneys with the adrenal caps, big vessels and brain, one camera, to sit inside her glass outline"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fasthair')
from bake_org import *
OUT='/home/claude/px/vid/coldkitchen/a/'
def hd(v,n=''):
    v=np.asarray(v,float).copy();k=np.clip((v[:,1]-.735)/.03,0,1);c=np.array([0,.74,-.008]);return v*(1-k[:,None])+((v-c)*np.array([.96,.86,.93])+c)*k[:,None]
MP=dict(cen=(0,.53,0),ext=520/560.,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=20);o={}
o['org']=slim(sprite(KIDL+[('ur','.',hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff'),'smooth'),('m_ao','.','artery','smooth'),('m_vc','.','vein','smooth')],**MP))
d=sprite([('adL','.',ADR,'lobe'),('adR','.',ADR,'lobe')],**MP);o['ad']=slim(d);o['pt']=[tuple(float(q) for q in d['pix'](p)) for p in(TL+[0,.008,0],TR_+[0,.008,0],np.array([0,.775,.02]))]
o['brain']=slim(sprite([('brain','^(?!.*(atrium|ventricle)).*','brain','brain')],**dict(MP,aol=.02,edge=.0035,deform=lambda v,n:hd(v))))
pickle.dump(o,open(OUT+'org.pkl','wb'));print(o['pt'],time.time()-t0)
