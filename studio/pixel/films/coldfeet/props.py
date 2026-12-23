"""saline bag, measuring cylinder, one kilo weight"""
from cot import *
import time
def cyl(rs,ys,cx=0,cz=0,n=48):
    th=np.linspace(0,2*np.pi,n+1);P=np.stack([np.stack([cx+r*np.sin(th),np.full(n+1,y),cz+r*np.cos(th)],1) for r,y in zip(rs,ys)]);return P
def rend(S,R,sc,c=(0,0,0),aon=14):
    setdim(300,520);q=S.cast(R=R,c=c,aon=aon,aol=.8*sc,scale=sc);b=light(q['N'],q['ao'],None,.55,.18,.56);e=edges(q['P'],q['m'],.09*sc);return dict(part=q['part'].astype(np.int8),v=(np.clip(b,0,1)*255).astype(np.uint8),e=e,A=q['A'].astype(np.float32),m=q['m'])
fl=np.array([1,-1,1]);o={}
S=Scene();v,f=sbox((0,0,0),(1.02,1.62,.40),n=3.6);v[:,0]*=1-.10*np.clip(v[:,1]/1.6,-1,0)**2;v[:,2]*=1+.12*np.sin(v[:,0]*3+v[:,1]*2);addw(S,v,f,1)
for x,r in((-.34,.12),(.30,.14)):S.tube(np.array([[x,-1.45,0],[x,-1.75,0],[x,-2.05,0]])*fl,[r,r*.9,r],2,k=16)
v,f=sbox((0,1.66,0),(.62,.16,.10),n=5,sub_=4);addw(S,v,f,2);S.tube(np.array([[0,1.7,.0],[0,2.0,.0],[.12,2.2,0],[.30,2.12,0],[.32,1.95,0]])*fl,.05,3,k=10)
S.tube(np.array([[.30,-2.0,0],[.30,-2.25,0],[.30,-2.35,0],[.30,-3.05,0],[.30,-3.15,0],[.30,-3.3,0]])*fl,[.09,.10,.21,.21,.10,.08],4,k=20);S.tube(np.array([[.30,-3.25,0],[.30,-4.4,0]])*fl,.06,5,k=12)
o['bag']=rend(S,rot(-16,4),98,(0,.55,0))
S=Scene();th=48
P=cyl([.62,.62,.60,.56,.40,.24,.20,.34,.40,.34,.0],[0,.9,.98,1.02,1.04,1.08,1.22,1.32,1.45,1.58,1.62],-.95,0);S.grid(P*fl,np.concatenate([P,np.zeros(P.shape[:2]+(1,))],-1),1)
P=cyl([.62,.62,.52,.40,.40,.43,.40],[0,.07,.10,.12,2.50,2.54,2.56],.90,.1);A=np.concatenate([P,np.zeros(P.shape[:2]+(1,))],-1);S.grid(P*fl,A,2)
v,f=sbox((0,-.35,0),(3.2,.35,2.0),n=9);addw(S,v,f,3)
o['kg']=rend(S,rot(-10,14),84,(0,-1.35,0))
pickle.dump(o,open(OUT+'a/props.pkl','wb'))
r=[]
for d in(o['bag'],o['kg']):r.append(np.where(d['m'],d['v']*(~d['e']),40))
cv2.imwrite('a/t8.png',cv2.resize(np.concatenate(r,1).astype(np.uint8),None,fx=1.6,fy=1.6,interpolation=0))
