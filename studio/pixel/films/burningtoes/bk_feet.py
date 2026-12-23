"""both bare feet from the front and above, with trouser cuffs; 11 poses: pointed - flat - pulled up"""
import sys;sys.path.insert(0,'/home/claude/px/vid/burningtoes')
from gfoot import *
_C=O._C
import time;t0=time.time();A=D_+'a/';HF=pickle.load(open(A+'toej.pkl','rb'))
AK=np.array([.237,-.815,.0]);DX=.163
def rx(v,c,a):a=np.radians(a)[:,None] if np.ndim(a) else np.radians(a);q=v-c;y,z=q[:,1:2],q[:,2:3];return np.concatenate([q[:,:1],y*np.cos(a)-z*np.sin(a),y*np.sin(a)+z*np.cos(a)],1)+c
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def mk(ank,toe):
    def f(v,n=''):
        v=np.asarray(v,float).copy();zl=.146-.35*np.maximum(0,v[:,0]-.225);w=sm(v[:,2],zl-.012,zl+.012)*(v[:,1]<-.82);c=np.stack([v[:,0]*0,v[:,0]*0-.868,zl],1);a=np.radians(-toe*w);q=v-c;y=q[:,1]*np.cos(a)+q[:,2]*np.sin(a)*1;z=-q[:,1]*np.sin(a)+q[:,2]*np.cos(a);sg=1
        v2=np.stack([v[:,0],y+c[:,1],z+c[:,2]],1);wa=sm(-v2[:,1],.775,.825);v3=rx(v2,AK,wa*ank);v3[:,0]-=DX;return v3
    return f
def cuff():
    ys=np.linspace(-.735,-.30,40);th=np.linspace(0,2*np.pi,64,endpoint=False);R=[]
    v=VF
    for y in ys:
        q=v[np.abs(v[:,1]-y)<.008];x0,x1,z0,z1=q[:,0].min(),q[:,0].max(),q[:,2].min(),q[:,2].max();fl=.016+.010*np.exp(-(y+.735)/.06);w=.0035*np.sin(y*85+2.4*np.sin(th))+.003*np.sin(th*5+y*20);R.append(np.stack([(x0+x1)/2+((x1-x0)/2+fl+w)*np.sin(th),np.full(64,y),(z0+z1)/2+((z1-z0)/2+fl+w)*np.cos(th)],1))
    n=64;V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
C=cuff();hem=trimesh.Trimesh(np.asarray(C.vertices)*np.array([1,1,1]),np.asarray(C.faces)[:64*2*3],process=False);hv=np.asarray(hem.vertices);hc=np.array([hv[:,0].mean(),0,hv[:,2].mean()]);hd=(hv-hc)*np.array([1,0,1]);hem=trimesh.Trimesh(hv+hd/np.linalg.norm(hd,axis=1,keepdims=True)*.0025,hem.faces,process=False)
MI=np.array([-1.,1,1]);mm=lambda m:trimesh.Trimesh(np.asarray(m.vertices),np.asarray(m.faces),process=False)
for k,m in(('foot',FT),('cuff',C),('band',hem)):_C[k]=[(k,m)];_C[k+'m']=[(k+'m',trimesh.Trimesh(np.asarray(m.vertices)*MI,np.asarray(m.faces)[:,::-1],process=False))]
SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
PLM=hx('2a0418 480a2a 6c1240 901e54 b2306a cc4a80 e06a98 ee90b2 f8b8ce fee0ea ffffff');GLD=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
EL=np.array([0,.62,.78]);Rm=cam(EL,(0,1,0));O.nview=lambda *a:Rm
def shotf(ank,toe,w=300,h=520,ppm=810,aon=16):
    f=mk(ank,toe);g=lambda v,n='':(f(np.asarray(v)*MI)*MI if n.endswith('m') else f(v));LY=[]
    for s in('','m'):LY+=[('foot'+s,'.',SKW,'skin'),('cuff'+s,'.',PLM,'skin'),('band'+s,'.',GLD,'x')]
    d=O.sprite(LY,w,h,ext=h/ppm,cen=(0,-.80,.06),aon=aon,aol=.05,deform=g,edge=.012);P=d['P'].astype(float);W_=np.zeros((h,w));B=np.zeros((h,w))
    for m in(0,1):
        for i in range(1,6):
            js=[HF[f'toe{i}-1.L'][0]]+[HF[f'toe{i}-{j}.L'][1] for j in range(1,3 if i==1 else 4)];js=g(np.array(js)*(MI if m else 1),'xm' if m else 'x')
            for a,b in zip(js,js[1:]):
                q=np.clip(((P-a)@(b-a))/((b-a)@(b-a)),0,1);r=np.linalg.norm(P-(a+q[...,None]*(b-a)),axis=-1);W_=np.maximum(W_,np.exp(-(r/(.021 if i>1 else .027))**4))
            r=np.linalg.norm(P-js[0],axis=-1);B=np.maximum(B,np.exp(-(r/.045)**2))
    nm=np.array([n.startswith('foot') for n in d['names']]+[False])[d['pid']];T=np.clip(W_+.45*B,0,1)*nm
    tip=g(np.array([HF['toe1-2.L'][1]]),'x')[0];q=(tip-d['view']['c'])@Rm.T;return dict(im=d['im'],m=d['m'],hot=T.astype(np.float32),foot=nm,tip=(q[0]*ppm+w/2,h/2-q[1]*ppm))
if __name__=='__main__':
    K=[(24,-10),(18,-8),(12,-6),(6,-3),(2,-1),(0,0),(-3,8),(-7,18),(-11,27),(-14,34),(-16,38)]
    if 'q' in sys.argv:K=[K[0],K[5],K[10]]
    o=[shotf(*k) for k in K];print(time.time()-t0,[x['tip'] for x in o]);a=[]
    for x in(o if len(o)<4 else [o[0],o[5],o[10]]):
        b=x['im'].copy();b[~x['m']]=(20,60,70);h=x['hot'][...,None];a.append((b*(1-.6*h)+np.array([255,110,20])*.6*h).astype(np.uint8))
    cv2.imwrite(D_+'t/feet.png',cv2.resize(np.concatenate(a,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
    if 'q' not in sys.argv:pickle.dump(o,open(A+'feet.pkl','wb'))
