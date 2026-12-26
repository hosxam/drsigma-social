"""small ray-marched sculpting kit for the soapbubbles film"""
import os;os.chdir('/home/claude/px')
import sys;sys.path.insert(0,'/home/claude/px')
import numpy as np,ctypes,math,cv2,pickle
from art import hx,B8,bez,noise
from scipy.ndimage import gaussian_filter
D='/home/claude/px/vid/sleepybreath/';AD=D+'a/'
lib=ctypes.CDLL(D+'r.so');_F=np.ctypeslib.ndpointer(np.float32,flags='C');lib.render.argtypes=[_F]+[ctypes.c_int]*3+[ctypes.c_float]*5+[_F]
def rotm(rx=0,ry=0,rz=0):
    a,b,c=np.radians([rx,ry,rz]);X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Y=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return Z@Y@X
I3=np.eye(3)
class S:
    """list of primitives; every add takes the current transform (R,T)"""
    def __init__(s):s.p=[];s.R=I3;s.T=np.zeros(3)
    def at(s,R=I3,T=(0,0,0)):s.R=R;s.T=np.array(T,float);return s
    def cone(s,a,b,ra,rb,mat=1,g=0,k=0.,op=0):a=s.R@np.array(a,float)+s.T;b=s.R@np.array(b,float)+s.T;s.p.append([0,*a,*b,ra,rb,mat,g,k,op,*I3.ravel()])
    def chain(s,pts,rs,mat=1,g=0,k=0.):
        for i in range(len(pts)-1):s.cone(pts[i],pts[i+1],rs[i],rs[i+1],mat,g,k)
    def ell(s,c,r,mat=1,g=0,k=0.,op=0,rot=(0,0,0)):Q=s.R@rotm(*rot);s.p.append([1,*(s.R@np.array(c,float)+s.T),*r,0,0,mat,g,k,op,*Q.T.ravel()])
    def box(s,c,r,rd=.05,mat=1,g=0,k=0.,op=0,rot=(0,0,0)):Q=s.R@rotm(*rot);s.p.append([2,*(s.R@np.array(c,float)+s.T),*r,rd,0,mat,g,k,op,*Q.T.ravel()])
    def render(s,w,h,cx,cy,sc,zt=6.,aol=.5):
        a=np.array(sorted(s.p,key=lambda q:q[10]),np.float32);o=np.zeros((h,w,8),np.float32);lib.render(a,len(a),w,h,cx,cy,sc,zt,aol,o);return dict(m=o[...,0].astype(int),N=o[...,1:4].astype(float),P=o[...,4:7].astype(float),ao=o[...,7].astype(float),sc=sc)
LK=np.array([-.48,.60,.64]);LK/=np.linalg.norm(LK);HK=LK+[0,0,1];HK/=np.linalg.norm(HK)
def shade(o,mats,ol=(20,3,10),dz=.7,edge=.10,bump=None,tint=None,rim=.18):
    """mats {id:(palette,gloss,gain)} -> rgb, mask. bump = height field (world units), tint = added value"""
    m=o['m'];H=m>0;N=o['N'].copy();h,w=m.shape
    if bump is not None:gy,gx=np.gradient(bump);N[...,0]-=gx*o['sc'];N[...,1]+=gy*o['sc'];N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    df=np.clip(N@LK,0,1);sp=np.clip(N@HK,0,1);ac=np.clip(o['ao'],0,1);rm=np.clip(1-N[...,2],0,1)**2.2*np.clip(N@np.array([.85,-.1,-.2])+.25,0,1)
    v=.07+.58*df*(.30+.70*ac)+.13*ac+rim*rm;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    if tint is not None:v=v+tint
    for i,(p,gl,ga) in mats.items():
        k=m==i
        if k.any():vv=np.clip((v+gl*sp**50+.15*gl*sp**10)*ga,0,.999);im[k]=p[np.clip(np.floor(vv*len(p)+bb*dz),0,len(p)-1).astype(int)][k]
    z=np.where(H,o['P'][...,2],-99);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=H&(np.roll(z,(dy,dx),(0,1))-z>edge)
    q=H&~(cv2.erode(H.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8),borderValue=1)>0);im[e|q]=ol
    return np.clip(im,0,255).astype(np.uint8),H
def rgba(im,m):return np.dstack([im,(m*255).astype(np.uint8)]).astype(np.uint8)
def show(ims,f='/home/claude/px/vid/sleepybreath/t/rh.png',k=2,bg=(30,40,52),cols=99):
    o=[]
    for a in ims:
        a=a.copy();
        if a.shape[2]==4:q=a[...,3]>0;b=a[...,:3].copy();b[~q]=bg;a=b
        o.append(a)
    h=max(a.shape[0] for a in o);w=max(a.shape[1] for a in o);o=[np.pad(a,((0,h-a.shape[0]),(0,w-a.shape[1]+3),(0,0))) for a in o];R=[]
    for i in range(0,len(o),cols):r=o[i:i+cols];r+=[r[0]*0]*(min(cols,len(o))-len(r));R.append(np.concatenate(r,1))
    cv2.imwrite(f,cv2.resize(np.concatenate(R,0)[...,::-1],None,fx=k,fy=k,interpolation=0))
