"""real bladder mesh (HRA) morphed from half empty to a tight balloon, cut down the middle (side view, front of the body on the left); real gland outline; front view with real kidneys"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/psacalendar')
from organ import *
import organ as O,time
from anat import gland,PC,loft,curve,sm,PR
HERE='/home/claude/px/vid/strawgland/';S_=2.4;AW,AH_=340,560;OX,OY=170,400           # px per mm; the gland's centre on the canvas
CENV=dict(yaw=-90,pitch=0,w=AW,h=AH_,ext=AH_/S_/1000,cen=(0,PC[1]+(OY-AH_/2)/S_/1000,PC[2]+(OX-AW/2)/S_/1000))
BLP=hx('2a0818 4c1026 741c36 9c3046 c04c58 d86c6c ea9084 f4b4a2 fad4c4 ffeee4 ffffff')
_r=[m for n,m in load('hra/bladder.glb') if 'orifice' not in n];RAWB=trimesh.util.concatenate(_r);RAWB.merge_vertices()
NK=np.array([-.0003,.0104,-.0040]);C0=np.array([-.005,.030,.016])
def morph(s):
    """s 0 = the mesh as it is, 1 = full and round. the neck never moves"""
    v=np.asarray(RAWB.vertices).copy();v[:,0]+=.004;c=C0+[.004,0,0];d=v-c;u=d/np.linalg.norm(d,axis=1,keepdims=True)
    R=np.array([.047,.050,.046]);cf=np.array([0,.0104+.047,.004]);f=cf+u*R
    # funnel towards the neck
    a=np.arccos(np.clip(((f-cf)/R)@np.array([0,-.96,-.17]),-1,1));k=np.exp(-(a/.36)**2)[:,None];f=f*(1-k)+(f*np.array([1,.0,1])*.55+NK*np.array([.45,1.,.45]))*k if 0 else f
    w=np.exp(-(np.linalg.norm(v-NK,axis=1)/.0085)**2)[:,None];p=v*(1-s)+f*s;return p*(1-w)+v*w
def half(v,f,x0=0.):
    c=v[f].mean(1);return trimesh.Trimesh(v,f[c[:,0]<x0],process=False)
def smooth(m,n=6):trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=n,volume_constraint=False);return m
def fillm(m):
    m=m.astype(np.uint8);c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=np.zeros_like(m);cv2.drawContours(o,[max(c,key=len)],-1,1,-1);return o>0
def level(s):
    m=smooth(trimesh.Trimesh(morph(s),RAWB.faces,process=False),4);n=m.vertex_normals;c=m.vertices.mean(0);sg=np.sign(((m.vertices-c)*n).sum(1))[:,None];t=lp_(.0052,.0030,s)
    q=m.vertices-n*sg*t;O._C['bo']=[('bo',half(m.vertices,m.faces))];O._C['bi']=[('bi',half(q,m.faces))]
    a=sprite([('bo','.',BLP,'wet')],aon=2,**CENV);b=sprite([('bi','.',BLP,'wet')],aon=20,aol=.05,**CENV)
    return dict(out=fillm(a['m']),inn=fillm(b['m']),im=b['im'],m=b['m'])
lp_=lambda a,b,k:a+(b-a)*k
def bake(S,w,h,ox,oy,nl,ng,bl=True):
    global CENV
    CENV=dict(yaw=-90,pitch=0,w=w,h=h,ext=h/S/1000,cen=(0,PC[1]+(oy-h/2)/S/1000,PC[2]+(ox-w/2)/S/1000));o=[level(i/(nl-1)) for i in range(nl)];g=[]
    for i in range(ng):m=gland(i/(ng-1));O._C['pro']=[('pro',half(m.vertices,m.faces))];d=sprite([('pro','.',PR,'lobe')],aon=2,**CENV);g.append(fillm(d['m']))
    return dict(bl=o,gl=g,S=S,ox=ox,oy=oy,w=w,h=h)
if __name__=='__main__':
    t=time.time();pickle.dump(bake(2.4,340,560,170,400,22,9),open(HERE+'a/far.pkl','wb'));print(time.time()-t)
    pickle.dump(bake(5.,300,520,150,225,22,13),open(HERE+'a/near.pkl','wb'));print(time.time()-t)
