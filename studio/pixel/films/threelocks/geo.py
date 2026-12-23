"""one frame for everything: body sagittal plane seen from her right, lying on her back (head left, front up).
u-coordinates = the baby's own frame (1 u = 6.7 cm), pelvis in metres."""
import sys;sys.path.insert(0,'/home/claude/px/vid/threelocks')
from r3 import *
W,H=300,520;U=.067;ROLL=86;TILT=24;ANG=ROLL-TILT;HC=(-.12,-1.44)      # head centre in u
HP=np.array([-.022,.118])                                               # where the stuck head centre sits in the pelvis (z,y metres)
def r2(a):a=math.radians(a);return np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
FAR=dict(px=690.,at=(208.,268.));NEAR=dict(px=1330.,at=(148.,262.))      # px per metre, screen place of the head centre
def u2s(q,V):
    q=np.asarray(q,float);p=(q-np.array(HC))@r2(ANG).T*U*V['px'];return np.stack([V['at'][0]+p[...,0],V['at'][1]-p[...,1]],-1)
def b2s(q,V):
    """(z,y) metres -> screen"""
    p=(np.asarray(q,float)-HP)@r2(ROLL).T*V['px'];return np.stack([V['at'][0]+p[...,0],V['at'][1]-p[...,1]],-1)
