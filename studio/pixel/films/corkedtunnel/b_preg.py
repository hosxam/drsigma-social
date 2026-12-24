import sys;sys.path[:0]=['/home/claude/px/vid/loudfilm']
from bk_her import *
import hbase
OUT='/home/claude/px/vid/corkedtunnel/'
K.HIJ=hx('3a1404 6a2a08 9c4610 cc6a1c ec8e34 faae58 ffca84 ffe0b0 fff0d6 ffffff');K.TUN=hx('06122c 0c1e44 143062 204682 3060a4 4a7ec0 6e9ed6 98bee6 c2daf2 e4f0fa ffffff')
r=RAW['tunl'];v=hbase.bump(np.asarray(r.vertices,float),.125);RAW['tunl']=trimesh.Trimesh(v,r.faces,process=False)
B=dict(root=(0,0,0),rroot=(0,0,0),hipL=(0,0,-2),hipR=(0,0,2),knL=(0,0,0),knR=(0,0,0),anL=(0,0,0),anR=(0,0,0),waist=(-3,0,0),neck=(5,0,0),shL=(14,0,-2),shR=(-18,0,6),elL=(-4,0,0),elR=(-30,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
p=hand(B,'R',(-.125,.17,.235),(.45,-.35,.8),(.85,-.1,-.45),n=6)
d=shotx(her(p),camera(62,3,300,(0,.42,0)),[('fskin',dict(o=.6,brow=.3,mouth=0.))],aon=10,w=240,h=340,pls=PLC);pickle.dump(d,open(OUT+'a/preg.pkl','wb'));b=d['im'].copy();b[~d['m']]=(230,236,250);cv2.imwrite(OUT+'t/preg.png',cv2.resize(b[...,::-1],None,fx=2,fy=2,interpolation=0))
