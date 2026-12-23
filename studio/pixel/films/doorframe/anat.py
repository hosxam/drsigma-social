"""eyes, optic nerves, chiasm, tracts (real eye + chiasm + brain meshes, nerve tubes swept between them), skull floor"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/floorhole')
from organ import *
import organ as O
D='/home/claude/px/vid/doorframe/'
S=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
XM=.0008
def cr(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(d/d[-1],P)(np.linspace(0,1,n))
NER=[(.0331,.8100,.0742),(.0305,.8103,.0665),(.0222,.8125,.0520),(.0128,.8145,.0400),(.0062,.8153,.0325),(.0040,.8155,.0290)]
TRA=[(.0036,.8158,.0265),(.0068,.8166,.0205),(.0118,.8176,.0140),(.0180,.8188,.0060),(.0218,.8195,-.0030)]
def tube(P,r,n=22,rx=None):
    P=np.array(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);r=np.broadcast_to(r,len(P));V=[];F=[]
    for i in range(len(P)):
        a=np.cross([0,1,0],T[i]);a/=np.linalg.norm(a);b=np.cross(T[i],a);th=np.linspace(0,2*np.pi,n,endpoint=False);V.append(P[i]+r[i]*(np.outer(np.cos(th),a)+(1 if rx is None else rx)*np.outer(np.sin(th),b)))
    for i in range(len(P)-1):
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;F+=[[p,p+n,q],[q,p+n,q+n]]
    return trimesh.Trimesh(np.concatenate(V),np.array(F),process=False)
mir=lambda P:np.array(P)*np.array([-1,1,1])
sh=lambda v:v-np.array([XM,0,0])
fl=lambda v:v*np.array([-1.,1,1])
O._C['ner']=[('ner_'+s,tube(cr(f(NER)),np.interp(np.linspace(0,1,60),[0,.1,.8,1],[.0016,.0023,.0025,.0026]))) for s,f in(('L',np.array),('R',mir))]
O._C['tra']=[('tra_'+s,tube(cr(f(TRA)),np.interp(np.linspace(0,1,60),[0,.2,1],[.0026,.0023,.0019]),rx=.7)) for s,f in(('L',np.array),('R',mir))]
def cutmesh(m,y):
    """keep the part below y"""
    m=trimesh.Trimesh(m.vertices,m.faces,process=False)
    for _ in range(2):
        v=np.asarray(m.vertices);c=v[np.asarray(m.faces)][...,1];k=(c.min(1)<y)&(c.max(1)>y)
        if k.any():m=m.subdivide(np.flatnonzero(k))
    return trimesh.Trimesh(m.vertices,m.faces[m.triangles_center[:,1]<y],process=False)
def eyecut(y=.8103):
    o=[]
    for n,m in O._load('eye'):
        if re.search('sclera_L$|choroid|retina_L$|cornea_L$|corneo|conjunctiva',n) and not re.search('palpebral',n):
            if 'ora' in n:continue
            o.append((n,cutmesh(m,y)))
        elif re.search('lens_L$',n) and 'susp' not in n:o.append((n,cutmesh(m,y)))
        elif re.search('iris',n):o.append((n,cutmesh(m,y)))
    return o
SCL=hx('4a3a40 746068 9a868a baa8a8 d4c4c0 e6dad4 f2eae4 faf6f2 ffffff ffffff ffffff')
NRV=hx('2a1c1c 4e3630 745448 9a7660 bc987a d6b694 e8d0ae f4e4c8 fcf4e2 ffffff ffffff')
P_.update(scl=SCL,nrv=NRV,ret=hx('38100c 602014 8a341e b04e2c cc6c40 e08c5a eea878 f8c498 fee0bc fff4e0 ffffff'),cor=hx('1c3a4c 2c5a72 447e98 68a2ba 8cc0d2 b0d8e4 cee8ee e6f4f6 fafefe ffffff ffffff'),chor=hx('1a0808 340e10 521618 702022 8e2e2a a84038 c0584a d47a64 e8a088 f6c8b0 ffffff'))
if __name__=='__main__':
    V=dict(w=300,h=520,ext=520/2700,cen=(0,.812,.030),yaw=180,pitch=90,aon=14)
    a=sprite([('ner','.','nrv','smooth'),('tra','.','nrv','smooth'),('brain','chiasm','nrv','smooth',sh),('brain','optic_tract','iris','smooth',sh),('eye','.','scl','smooth'),('eye','.','scl','smooth',fl)],**V)
    O._C['ec']=eyecut()
    print([(n,len(m.faces)) for n,m in O._C['ec']])
    E=[('ec',r,p,'smooth')+x for x in((),(fl,)) for r,p in(('sclera|conj','scl'),('choroid','chor'),('retina','ret'),('cornea|corneo','cor'),('lens','cart'),('iris','iris'))]
    b=sprite([('ner','.','nrv','smooth'),('tra','.','nrv','smooth'),('brain','chiasm','nrv','smooth',sh)]+E,**V)
    import skullbase
    P_['bn']=hx('120c18 201826 302638 44384c 5a4c60 726274 8c7c88 a8989e c6b8b8 e2d8d2 ffffff')
    c=sprite([('base','.','bn','bone'),('ner','.','nrv','smooth'),('tra','.','nrv','smooth'),('brain','chiasm','nrv','smooth',sh)]+E,**V)
    show([a,b,c],D+'t.png')
