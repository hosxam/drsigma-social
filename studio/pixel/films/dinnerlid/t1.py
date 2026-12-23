import sys;sys.path.insert(0,'/home/claude/px/vid/dinnerlid')
from geope import *
G=hx('2c1a3c 4c2c58 744872 9c688a c08c9e dcb0b0 f0d2c8 fcecdc fffaf0 ffffff')
R=[]
for cu in(({2:(8,18,14),3:(8,18,14),4:(10,20,14),5:(12,22,14),1:(0,8,10)},{2:8,3:2,4:-5,5:-12,1:-14}),({2:(26,34,24),3:(26,36,24),4:(28,36,24),5:(30,36,24),1:(18,24,20)},{2:5,3:1,4:-3,5:-8,1:-6})):
    m,I=hand(*cu);m=trimesh.Trimesh(m.vertices+m.vertex_normals*.035,m.faces,process=False);f=frame3(I['u'],-I['n']);v=((m.vertices-I['wr'])@f.T);v=np.stack([v[:,2],v[:,0],v[:,1]],1)
    for bd,yaw,pitch in((0,180,-12),(25,190,-25),(45,190,-35),(45,215,-30),(60,235,-25),(70,255,-20)):
        w=np.clip((v[:,1]+.1)/.35,0,1);a=-np.radians(bd)*w;u=v.copy();y,z=v[:,1],v[:,2]
        u[:,1]=np.where(y>-.1,(y)*np.cos(a)+z*np.sin(a),y);u[:,2]=np.where(y>-.1,y*np.sin(a)*1+z*np.cos(a),z)
        k=u[:,1]>-1.3;q=trimesh.Trimesh(u,m.faces[k[m.faces].all(1)],process=False);O._C['c']=[('c',q)]
        R.append(O.sprite([('c','.',G,'skin')],w=60,h=70,ext=3.0,cen=(0,.1,0),yaw=yaw,pitch=pitch,aon=16,aol=.35,edge=.004))
n=6;show(R[:n],'/home/claude/px/vid/dinnerlid/ref/t1.png',(70,14,30),4);show(R[n:],'/home/claude/px/vid/dinnerlid/ref/t2.png',(70,14,30),4)
import cv2;a=cv2.imread('/home/claude/px/vid/dinnerlid/ref/t1.png');b=cv2.imread('/home/claude/px/vid/dinnerlid/ref/t2.png');cv2.imwrite('/home/claude/px/vid/dinnerlid/ref/t.png',np.concatenate([a,b],0))
