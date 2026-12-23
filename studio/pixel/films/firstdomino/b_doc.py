import os,sys;sys.dont_write_bytecode=True
os.chdir('/home/claude/px/mesh')
sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import pickle,cv2
ME='/home/claude/px/vid/firstdomino/'
GR=hx('04161a 0a2a30 10424a 185c62 24787c 389698 58b2b0 84cac4 b2e0d8 d8f0ea f6fcfa')
D2=[('h_skinc','.',room.TAN,'skin'),('h_hair','.',BLK,'skin'),('h_brow','.',BLK,'x'),('h_under','.',GR,'smooth'),('h_long','.',GR,'bone'),('h_coat','.',WHT,'bone'),('h_trou','.',GR,'bone')]
W=dict(waist=(10,0,0),neck=(16,-4,0),shR=(-30,0,20),elR=(-68,52,0),shL=(-26,0,-16),elL=(-68,-62,0),hipL=(-85,0,0),hipR=(-85,0,0),knL=(85,0,0),knR=(85,0,0))
U=dict(W,neck=(-2,0,0),waist=(5,0,0))
o={}
o['sit']=[spr(D2,dict(W,waist=(10+a,0,0)),SM=.0,ext=.98,cen=(0,.50,.1),yaw=0,pitch=8,w=300,h=300,open=.55) for a in(0,.8,1.6)]
o['up']=[spr(D2,dict(U,waist=(5+a,0,0)),SM=-.2,ext=.98,cen=(0,.50,.1),yaw=0,pitch=8,w=300,h=300,open=q) for a,q in((0,.95),(1.,.95),(.5,.1))]
o['face']=[spr(D2,dict(U,neck=(n,-14,0)),SM=s,ext=.46,cen=(.0,.745,.05),yaw=0,pitch=4,w=300,h=520,open=q,aon=18) for n,q,s in((0,.95,-.1),(0,.1,-.1),(12,.6,-.1),(0,.95,-.6))]
pickle.dump(o,open(ME+'a/doc.pkl','wb'))
z=[]
for k in o:
    for x in o[k]:
        q=np.where(x['m'][...,None],x['im'],np.uint8([40,60,90]));z.append(np.pad(q,((0,520-q.shape[0]),(0,4),(0,0))))
cv2.imwrite(ME+'t/doc.png',np.concatenate(z,1)[...,::-1])
