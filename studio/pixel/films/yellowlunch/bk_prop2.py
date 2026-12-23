"""hepatitis A particle (naked, round, 20-sided shell), white cells, his hand and forearm"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
import re
src_=open('/home/claude/px/vid/yellowlunch/hands.py').read().split("if __na"+"me__=='__main__'")[0];exec(src_)
HERE='/home/claude/px/vid/yellowlunch/';o={}
VIO=hx('1a0430 34085a 560e88 7c1cb4 a432d8 c654ee de80f8 f0aefc fad6ff ffffff ffffff');MAG=hx('3a0630 660c50 981872 c42c92 e44eb0 f67eca fdaade ffd2ee ffeef8 ffffff ffffff')
def rm(a,b):return nview(a,b,a*.4)
ico=trimesh.creation.icosahedron();ico.apply_scale(1/np.linalg.norm(ico.vertices[0]))
sp=trimesh.creation.icosphere(subdivisions=5,radius=1.)
def shell_():
    v=sp.vertices.copy();fn=ico.face_normals;h=(v@fn.T).max(1);r=.62/h*1.28;r=.55*r/r.max()*1.0+.45;v5=(v@ico.vertices.T).max(1);b=np.clip((v5-.955)/.045,0,1)**.6;ang=np.arccos(np.clip(v5,-1,1));gr=.05*np.exp(-((ang-.36)/.055)**2);return trimesh.Trimesh(v*(r+.10*b-gr)[:,None],sp.faces,process=False)
def caps():
    """60 surface bumps round the shell"""
    P=[]
    for f in ico.faces:
        t=ico.vertices[f];c=t.mean(0)
        for k in range(3):p=.50*t[k]+.25*t[(k+1)%3]+.25*t[(k+2)%3];P.append(p/np.linalg.norm(p))
    L=[]
    for p in P:
        s=trimesh.creation.icosphere(subdivisions=2,radius=.17);L.append(trimesh.Trimesh(s.vertices+p*.93,s.faces,process=False))
    return trimesh.util.concatenate(L)
A,B_=shell_(),caps()
def vir(n,w,k,aon=10):
    L=[]
    for i in range(k):
        R=rm(i*360/k,18+8*math.sin(i*6.28/k));O._C['va']=[('a',trimesh.Trimesh(A.vertices@R.T,A.faces,process=False))];O._C['vb']=[('b',trimesh.Trimesh(B_.vertices@R.T,B_.faces,process=False))]
        d=sprite([('va','.',VIO,'wet'),('vb','.',MAG,'wet')],w=w,h=w,ext=2.35,cen=(0,0,0),yaw=0,pitch=0,aon=aon,aol=.4,edge=.03);im,m=np.pad(d['im'],((1,1),(1,1),(0,0))),np.pad(d['m'],1);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(24,4,34);L.append((im,m|e))
    o[n]=L
import math
vir('v1',9,6);vir('v2',19,8);vir('v3',34,8);vir('v4',170,16,14)
TC=hx('06122c 0c2450 143c7a 2058a4 3278c8 529ae4 7cbcf6 a8d8fe d2eeff f2fbff ffffff')
m=trimesh.creation.icosphere(subdivisions=5,radius=1.);v=m.vertices;g=np.random.default_rng(0);n=vn(v[None]*1.,2.2,5)[0];C=g.normal(size=(90,3));C/=np.linalg.norm(C,axis=1,keepdims=True);b=np.clip(((v@C.T).max(1)-.972)/.028,0,1)**.7;TM=v*(1+.05*n+.13*b)[:,None]
for nme,w in(('t1',34),('t2',72)):
    L=[]
    for i in range(8):R=nview(i*45,i*15,i*20);O._C['tc']=[('t',trimesh.Trimesh(TM@R.T,m.faces,process=False))];d=sprite([('tc','.',TC,'wet')],w=w,h=w,ext=2.6,cen=(0,0,0),yaw=0,pitch=0,aon=10,aol=.4,edge=.03);L.append((d['im'],d['m']))
    o[nme]=L
BRN=hx('2c140c 50260f 763c1a 9c562a be7440 d6904f e8ac70 f4c896 fbdeb8 fff0d6 fffaf0').astype(np.uint8);SLV=hx('0a1236 121c4e 1c2c6c 283e8c 3852a8 4c6abe 6684d0 86a0de a8bcea ccd8f4 f0f4fc')
s0=sleeve;sleeve=lambda m,y0=-1.75:s0(m,y0)
o['arm']=shot(*OPEN,w=420,h=600,ext=3.6,cen=(0,-.62,0),yaw=0,pitch=0,aon=14)
sleeve=s0;o['palm']=shot(*OPEN,w=300,h=520,ext=3.9,cen=(0,.18,0),aon=14)
pickle.dump(o,open(HERE+'a/prop.pkl','wb'));q=lambda t:dict(im=t[0],m=t[1]);show([q(o['v1'][0]),q(o['v2'][1]),q(o['v3'][2]),q(o['v4'][0]),q(o['v4'][5]),q(o['t1'][0]),q(o['t2'][3]),o['arm'],o['palm']],HERE+'t/prop.png',k=1)
